"""Étape 2 de l'étude des stations : écart entre la température mesurée et la prévision.

Pour chaque station des Pays de la Loire qui mesure la température (inventaire, étape 1) :
- relevés horaires Météo-France des hivers étudiés (data.gouv.fr) ;
- prévision Open-Meteo au même endroit et aux mêmes heures (modèles Météo-France, comme l'app) ;
- écart = mesure − prévision, classé par situation (nuit claire et calme, nuit couverte, jour ensoleillé…).

Sorties :
- donnees/mesures_DD.csv.gz et donnees/cache/ : relevés par département et prévisions par lot (reprise possible) ;
- resultats/ecarts.csv et resultats/ecarts.md : écart moyen par station et par situation.
"""
import calendar
import json, os, sys, time, urllib.request, urllib.error
from pathlib import Path
import pandas as pd
import inventaire as inv

sys.stdout.reconfigure(line_buffering=True)  # messages affichés au fur et à mesure dans GitHub Actions


DEBUT = time.monotonic()
BUDGET = 150 * 60  # au-delà de 2 h 30, on s'arrête proprement (GitHub coupe à 3 h) et on garde ce qui est fait


class Injoignable(Exception):
    pass

# Zone étudiée : départements listés dans zone.txt (à côté de ce script), sinon ceux de l'inventaire.
ZONE = Path(__file__).parent / "zone.txt"
if ZONE.exists():
    inv.DEPARTEMENTS = [x.strip().zfill(2) for x in ZONE.read_text().replace("\n", ",").split(",") if x.strip() and not x.strip().startswith("#")]

ICI = Path(__file__).parent
DONNEES, SORTIE = ICI / "donnees", ICI / "resultats"
CHAMPS = ["temperature_2m", "cloud_cover", "wind_speed_10m", "wind_gusts_10m",
          "shortwave_radiation", "precipitation", "relative_humidity_2m", "is_day"]
PAR_APPEL = 5  # stations par lot (depuis le 21 décembre 2026 : 5 stations, demandées mois par mois ; avant : 10 stations, tout l'hiver d'un coup)
ECHECS_MAX = 2  # lots de suite sans réponse avant d'arrêter pour la nuit (un lot sans réponse est sauté, pas toute la nuit)
BUDGET_APPELS = int(os.environ.get("BUDGET_APPELS", "1000000"))  # appels Open-Meteo au plus par lancement (calcul de nuit : voir nuit.py)
PAUSE = 90  # secondes entre deux appels : reste sous la limite horaire gratuite d'Open-Meteo (5 000 « appels » pondérés / h)


LISTES = {}


def mesures(postes, departements=None):
    """Température (et vent, humidité si mesurés) heure par heure, en heure UTC."""
    morceaux = []
    for jeu, slug in inv.JEUX.items():
        if slug not in LISTES:
            LISTES[slug] = inv.ressources(slug)
        liste = LISTES[slug]
        for dep in departements or inv.DEPARTEMENTS:
            for titre, url in inv.fichiers_utiles(liste, dep):
                print(f"  {titre}")
                d = inv.telecharger(url)
                if postes is not None:
                    d = d[d["NUM_POSTE"].isin(postes)]
                if d.empty:
                    continue
                d["utc"] = pd.to_datetime(d["AAAAMMJJHH"], format="%Y%m%d%H", errors="coerce")
                d = d[inv.dans_un_hiver(d["utc"])]
                garde = {"NUM_POSTE": "poste", "utc": "utc", "T": "t_mesure", "FF": "vent_mesure", "U": "humidite_mesure",
                         "NOM_USUEL": "nom", "LAT": "lat", "LON": "lon", "ALTI": "alti"}
                d = d[[c for c in garde if c in d]].rename(columns=garde)
                d["departement"] = dep
                for c in ["t_mesure", "vent_mesure", "humidite_mesure"]:
                    if c in d:
                        d[c] = pd.to_numeric(d[c].str.replace(",", "."), errors="coerce")
                morceaux.append(d)
    if not morceaux:
        return pd.DataFrame(columns=["poste", "utc", "t_mesure", "nom", "lat", "lon", "alti", "departement"])
    m = pd.concat(morceaux).dropna(subset=["t_mesure"])
    if "vent_mesure" in m:
        m["vent_mesure"] *= 3.6  # m/s → km/h
    return m.drop_duplicates(["poste", "utc"])


ATTENTES = [30, 60, 120, 300, 300, 600, 600, 600]  # secondes entre deux essais (le calcul de nuit en met moins : voir nuit.py)
DELAI = 180  # secondes d'attente de la réponse à un essai (le calcul de nuit en laisse plus : voir nuit.py)


def lire(url):
    """Un appel à Open-Meteo, avec patience : un essai, puis un nouvel essai après chaque attente de ATTENTES."""
    for k in range(len(ATTENTES) + 1):
        code = None
        try:
            with urllib.request.urlopen(url, timeout=DELAI) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            code, motif = e.code, f"Open-Meteo {e.code}"
        except Exception as e:
            motif = str(e)
        if k == len(ATTENTES):
            print(f"  {motif}, essai {k + 1} : on abandonne")
            break
        attente = max(ATTENTES[k], 120) if code == 429 else ATTENTES[k]  # trop d'appels : on laisse passer la limite
        print(f"  {motif}, nouvel essai dans {attente} s")
        time.sleep(attente)
    raise Injoignable()


def previsions(stations):
    """Prévisions, lot par lot. Chaque lot est gardé dans donnees/cache : une relance reprend où on s'était arrêté.
    Renvoie (prévisions, complet)."""
    cache = DONNEES / "cache"
    cache.mkdir(exist_ok=True)
    morceaux, complet, appels, arret, echecs = [], True, 0.0, False, 0
    voulues = set(stations.poste)
    for a1, a2 in inv.HIVERS:
        # Lots déjà reçus pour cet hiver (quel que soit leur découpage) : on ne redemande que les stations manquantes.
        faites = set()
        for f in cache.glob(f"prevision_{a1}-{a2}_*.csv.gz"):
            ids = set(f.name[len(f"prevision_{a1}-{a2}_"):-len(".csv.gz")].split("-"))
            if ids & voulues:
                morceaux.append(pd.read_csv(f, dtype={"poste": str}, parse_dates=["utc"]))
                faites |= ids
        reste = stations[~stations.poste.isin(faites)].sort_values(["departement", "poste"])
        for k in range(0, len(reste), PAR_APPEL):
            lot = reste.iloc[k:k + PAR_APPEL]
            fichier = cache / f"prevision_{a1}-{a2}_{'-'.join(lot.poste)}.csv.gz"
            if arret:
                complet = False
                continue
            if appels >= BUDGET_APPELS - 1e-9:
                print(f"  Budget de {BUDGET_APPELS} demandes (équivalent 10 stations × 1 hiver) atteint : la suite au prochain lancement.")
                complet, arret = False, True
                continue
            print(f"  hiver {a1}-{a2}, stations {k + 1} à {k + len(lot)} (mois par mois)")
            parts, rate = [], False
            for an, mois in [(a1, 11), (a1, 12), (a2, 1), (a2, 2), (a2, 3)]:
                if time.monotonic() - DEBUT > BUDGET:
                    print("  Temps écoulé : on s'arrête là, ce qui est fait est gardé. Relancer l'étape pour continuer.")
                    rate = arret = True
                    break
                fin_mois = calendar.monthrange(an, mois)[1]
                url = ("https://historical-forecast-api.open-meteo.com/v1/forecast?"
                       f"latitude={','.join(f'{x:.4f}' for x in lot.lat)}&longitude={','.join(f'{x:.4f}' for x in lot.lon)}"
                       f"&start_date={an}-{mois:02d}-01&end_date={an}-{mois:02d}-{fin_mois}&hourly={','.join(CHAMPS)}"
                       "&models=meteofrance_seamless&timezone=GMT&wind_speed_unit=kmh")
                # Poids d'une demande, en « demandes d'avant » (10 stations × 1 hiver de 151 jours) : même quota au total
                poids = len(lot) / 10 * fin_mois / 151
                appels += poids
                try:
                    rep = lire(url)
                except Injoignable:
                    rate = True
                    break
                rep = rep if isinstance(rep, list) else [rep]
                for poste, r in zip(lot.poste, rep):
                    h = pd.DataFrame(r["hourly"])
                    h["utc"] = pd.to_datetime(h.pop("time"))
                    h["poste"] = poste
                    h["alti_grille"] = r.get("elevation")
                    parts.append(h)
                time.sleep(PAUSE * poids)  # pause proportionnelle au poids : même rythme d'appels pondérés qu'avant
            if rate:
                complet = False
                if not arret:
                    echecs += 1
                    print(f"  Lot sans réponse ({echecs} de suite) : on passe au suivant, il sera redemandé au prochain lancement.")
                    if echecs >= ECHECS_MAX:
                        print(f"  {ECHECS_MAX} lots de suite sans réponse : Open-Meteo semble injoignable, on s'arrête pour cette nuit.")
                        arret = True
                continue
            echecs = 0
            lot_h = pd.concat(parts)
            lot_h.to_csv(fichier, index=False, float_format="%.2f")
            morceaux.append(lot_h)
    if not morceaux:  # rien reçu du tout (Open-Meteo injoignable dès le premier lot)
        return pd.DataFrame(columns=["poste", "utc", "t_prevue"]), False
    p = pd.concat(morceaux)
    p = p[p.poste.isin(voulues)].drop_duplicates(["poste", "utc"])
    return p.rename(columns={"temperature_2m": "t_prevue", "cloud_cover": "nuages", "wind_speed_10m": "vent",
                             "wind_gusts_10m": "rafales", "shortwave_radiation": "rayonnement",
                             "relative_humidity_2m": "humidite", "is_day": "jour"}), complet


def situation(p):
    """Situation prévue à chaque heure (ce que l'app voit)."""
    calme = (p.vent < 10) & (p.rafales < 25)
    s = pd.Series("autre", index=p.index)
    nuit = p.jour == 0
    s[nuit & (p.nuages < 30) & calme] = "nuit claire et calme"
    s[nuit & (p.nuages < 30) & ~calme] = "nuit claire et ventée"
    s[nuit & (p.nuages >= 70) & calme] = "nuit couverte et calme"
    s[nuit & (p.nuages >= 70) & ~calme] = "nuit couverte et ventée"
    s[nuit & s.eq("autre")] = "nuit mi-couverte"
    jour = p.jour == 1
    s[jour & (p.rayonnement >= 250)] = "jour ensoleillé"
    s[jour & (p.rayonnement < 100)] = "jour gris"
    s[jour & s.eq("autre")] = "jour mi-ensoleillé"
    return s


def retenir(m):
    """Stations retenues : température mesurée au moins 80 % des heures d'hiver."""
    heures_hiver = sum(len(pd.date_range(f"{a1}-11-01", f"{a2}-04-01", freq="h", inclusive="left")) for a1, a2 in inv.HIVERS)
    st = m.groupby("poste").agg(nom=("nom", "first"), departement=("departement", "first"), lat=("lat", "first"),
                                lon=("lon", "first"), alti=("alti", "first"), heures=("t_mesure", "size")).reset_index()
    for c in ["lat", "lon"]:
        st[c] = st[c].astype(str).str.replace(",", ".").astype(float)
    st = st[st.heures >= 0.8 * heures_hiver].reset_index(drop=True)
    m = m[m.poste.isin(st.poste)][["poste", "utc"] + [c for c in ["t_mesure", "vent_mesure", "humidite_mesure"] if c in m]]
    return m, st


def mesures_par_departement():
    """Relevés et stations retenues, gardés un fichier par département (donnees/mesures_DD.csv.gz) :
    ajouter une région ne fait télécharger que ses départements."""
    ancien = list(DONNEES.glob("mesures_*-*.csv.gz"))  # ancien fichier commun à plusieurs départements : découpé une fois
    if ancien and (SORTIE / "stations_etudiees.csv").exists():
        st0 = pd.read_csv(SORTIE / "stations_etudiees.csv", dtype={"poste": str, "departement": str})
        for f in ancien:
            m0 = pd.read_csv(f, dtype={"poste": str}, parse_dates=["utc"])
            for dep, sd in st0.groupby("departement"):
                cible = DONNEES / f"mesures_{dep}.csv.gz"
                if not cible.exists():
                    m0[m0.poste.isin(sd.poste)].to_csv(cible, index=False, float_format="%.1f")
                    sd.to_csv(DONNEES / f"stations_{dep}.csv", index=False)
            f.unlink()
    ms, sts = [], []
    for dep in inv.DEPARTEMENTS:
        fm, fs = DONNEES / f"mesures_{dep}.csv.gz", DONNEES / f"stations_{dep}.csv"
        if fm.exists() and fs.exists():
            ms.append(pd.read_csv(fm, dtype={"poste": str}, parse_dates=["utc"]))
            sts.append(pd.read_csv(fs, dtype={"poste": str, "departement": str}))
            continue
        print(f"  département {dep} : téléchargement des relevés")
        m, st = retenir(mesures(None, [dep]))
        m.to_csv(fm, index=False, float_format="%.1f")
        st.to_csv(fs, index=False)
        ms.append(m); sts.append(st)
    m, st = pd.concat(ms), pd.concat(sts).reset_index(drop=True)
    st.to_csv(SORTIE / "stations_etudiees.csv", index=False)
    return m, st


def main():
    DONNEES.mkdir(exist_ok=True); SORTIE.mkdir(exist_ok=True)
    print(f"== Départements : {', '.join(inv.DEPARTEMENTS)}\n== Relevés Météo-France")
    m, st = mesures_par_departement()
    print(f"  {len(st)} stations retenues, {len(m)} heures mesurées\n== Prévisions Open-Meteo (pause de {PAUSE} s entre deux appels)")
    p, complet = previsions(st)
    if not complet:
        (SORTIE / "ecarts.md").write_text("# Calcul incomplet\n\nOpen-Meteo n'a pas répondu jusqu'au bout. "
                                          "Les prévisions déjà reçues sont gardées (donnees/cache) : relancer l'étape « ecarts », "
                                          "elle reprendra où elle s'est arrêtée.\n", encoding="utf-8")
        print("== Calcul incomplet : relancer l'étape plus tard.")
        return
    d = m.merge(p, on=["poste", "utc"]).dropna(subset=["t_mesure", "t_prevue"])
    d["ecart"] = d.t_mesure - d.t_prevue
    d["situation"] = situation(d)
    # (pas de fichier « paires » : à l'échelle de la France il dépasserait la taille permise par GitHub ; analyse.py repart des caches)

    # Minimum de la nuit (ce que retient le moteur la nuit) : nuit rattachée au soir où elle commence.
    nuits = d[d.jour == 0].copy()
    nuits["nuit"] = (nuits.utc - pd.Timedelta(hours=12)).dt.date
    mins = nuits.groupby(["poste", "nuit"]).agg(t_mesure=("t_mesure", "min"), t_prevue=("t_prevue", "min"),
                                                 nuages=("nuages", "mean"), vent=("vent", "mean"), n=("utc", "size"))
    mins = mins[mins.n >= 10]
    mins["ecart"] = mins.t_mesure - mins.t_prevue
    mins["type"] = "nuit mi-couverte"
    mins.loc[(mins.nuages < 30) & (mins.vent < 10), "type"] = "claire et calme"
    mins.loc[(mins.nuages >= 70) | (mins.vent >= 20), "type"] = "couverte ou ventée"

    tab = d.pivot_table(index="poste", columns="situation", values="ecart", aggfunc="mean").round(2)
    tab["min nuit claire et calme"] = mins[mins.type == "claire et calme"].groupby("poste").ecart.mean().round(2)
    tab["min nuit couverte ou ventée"] = mins[mins.type == "couverte ou ventée"].groupby("poste").ecart.mean().round(2)
    tab["nuits claires et calmes"] = mins[mins.type == "claire et calme"].groupby("poste").size()
    tab = st.set_index("poste")[["departement", "nom", "alti", "lat", "lon"]].join(tab)
    tab["alti_grille"] = p.groupby("poste").alti_grille.first()
    tab.reset_index().to_csv(SORTIE / "ecarts.csv", index=False)

    cle = "min nuit claire et calme"
    t = tab.dropna(subset=[cle]).sort_values(cle)
    md = [f"# Écart entre mesure et prévision — départements {', '.join(inv.DEPARTEMENTS)}, hivers 2023-2026", "",
          "Écart = température mesurée − température prévue (négatif : plus froid que prévu).", "",
          f"- Stations comparées : **{len(tab)}**, heures comparées : **{len(d)}**",
          "", "## Écart moyen, toutes stations, par situation", "", "| Situation | Écart moyen | Heures |", "|---|---|---|"]
    for s, g in d.groupby("situation"):
        md.append(f"| {s} | {g.ecart.mean():+.1f} °C | {len(g)} |")
    md += ["", "## Minimum de la nuit (ce que retient l'app)", "", "| Type de nuit | Écart moyen | Nuits |", "|---|---|---|"]
    for s, g in mins.groupby("type"):
        md.append(f"| {s} | {g.ecart.mean():+.1f} °C | {len(g)} |")
    md += ["", "## Stations, de la plus froide à la plus chaude par nuit claire et calme (minimum de la nuit)", "",
           "| Station | Dép. | Alt. | Nuit claire et calme | Nuit couverte ou ventée | Jour ensoleillé |", "|---|---|---|---|---|---|"]
    for _, r in t.iterrows():
        md.append(f"| {r.nom} | {r.departement} | {r.alti} | {r[cle]:+.1f} | {r['min nuit couverte ou ventée']:+.1f} | {r.get('jour ensoleillé', float('nan')):+.1f} |")
    md += ["", "Détail : ecarts.csv. Analyse complète : analyse.md."]
    (SORTIE / "ecarts.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md[:30]))


if __name__ == "__main__":
    main()
