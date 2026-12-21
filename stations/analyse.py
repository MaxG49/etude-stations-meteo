"""Analyse de l'étude des stations, refaite à chaque calcul de nuit sur toutes les données déjà reçues.

Entrées : donnees/mesures_*.csv.gz (relevés), donnees/cache/prevision_*.csv.gz (prévisions),
resultats/stations_etudiees.csv, resultats/terrain.csv, terrain2.csv et cote.csv (s'ils existent).
Sorties (petites, lisibles par la tâche Claude du matin) :
- resultats/analyse.md : le point complet (situations, lieux, relief, eau, sol, mer, fiabilité) ;
- resultats/analyse.json : les chiffres clés (pour suivre l'évolution d'un jour à l'autre).
Règle : chaque facteur n'est retenu que s'il réduit l'erreur sur des stations mises de côté (validation croisée).
Depuis le 4 décembre 2026 : la validation se fait aussi en mettant de côté un DÉPARTEMENT entier à la fois
(les stations voisines ne peuvent plus « souffler » la réponse) ; c'est ce chiffre qui choisit la meilleure correction.
"""
import glob, json, sys
from pathlib import Path
import numpy as np
import pandas as pd

sys.stdout.reconfigure(line_buffering=True)
ICI = Path(__file__).parent
D, R = ICI / "donnees", ICI / "resultats"
NOMS = {"temperature_2m": "t_prevue", "cloud_cover": "nuages", "wind_speed_10m": "vent", "wind_gusts_10m": "rafales",
        "shortwave_radiation": "rayonnement", "relative_humidity_2m": "humidite", "is_day": "jour"}
# Stations retirées de toute l'étude (analyse, correction, horaire), avec la raison :
STATIONS_EXCLUES = {
    "75107005": "Tour Eiffel : capteur à environ 300 m au-dessus du sol, ne représente pas l'air près du sol (retirée le 21 décembre 2026)",
}


def lire_tous(motif):
    """Lit tous les fichiers ; un fichier abîmé (calcul coupé en pleine écriture) est ignoré au lieu de tout bloquer."""
    parts = []
    for f in glob.glob(motif):
        try:
            parts.append(pd.read_csv(f, dtype={"poste": str}, parse_dates=["utc"]))
        except Exception as e:
            print(f"  fichier illisible ignoré : {f} ({str(e)[:80]})")
    return pd.concat(parts)


def charger():
    st = pd.read_csv(R / "stations_etudiees.csv", dtype={"poste": str, "departement": str})
    st = st[~st.poste.isin(STATIONS_EXCLUES)]
    m = lire_tous(str(D / "mesures_*.csv.gz")).drop_duplicates(["poste", "utc"])
    p = lire_tous(str(D / "cache" / "prevision_*.csv.gz")).rename(columns=NOMS).drop_duplicates(["poste", "utc"])
    d = m[["poste", "utc", "t_mesure"]].merge(p, on=["poste", "utc"]).dropna(subset=["t_mesure", "t_prevue"])
    d = d[~d.poste.isin(STATIONS_EXCLUES)]
    d["ecart"] = d.t_mesure - d.t_prevue
    terrain = None
    for f in ("terrain.csv", "terrain2.csv", "cote.csv"):
        if (R / f).exists():
            t = pd.read_csv(R / f, dtype={"poste": str}).drop_duplicates("poste").set_index("poste")
            terrain = t if terrain is None else terrain.join(t, rsuffix="_2")
    return st.set_index("poste"), d, terrain


def classer(d):
    d["moment"] = np.where(d.jour == 1, "jour", "nuit")
    d["ciel"] = np.select([d.nuages < 30, d.nuages >= 70], ["clair", "couvert"], "mi-couvert")
    d["vent_c"] = np.select([d.vent < 10, d.vent < 25], ["calme", "vent modéré"], "vent fort")
    d["pluie"] = np.where(d.precipitation >= 0.5, "pluie", "sec")
    return d


def minima(d):
    n = d[d.jour == 0].copy()
    n["nuit"] = (n.utc - pd.Timedelta(hours=12)).dt.date
    mi = n.groupby(["poste", "nuit"]).agg(tm=("t_mesure", "min"), tp=("t_prevue", "min"), nu=("nuages", "mean"),
                                          v=("vent", "mean"), pl=("precipitation", "sum"), k=("utc", "size"))
    mi = mi[mi.k >= 10]
    mi["e"] = mi.tm - mi.tp
    mi["type"] = "mi-couverte"
    mi.loc[(mi.nu < 30) & (mi.v < 10), "type"] = "claire et calme"
    mi.loc[(mi.nu >= 70) | (mi.v >= 20), "type"] = "couverte ou ventée"
    return mi


def validation(j, cible, feats):
    """Erreur (écart type) sans correction et avec : en laissant chaque station de côté à tour de rôle,
    puis chaque département entier (plus sévère : ses stations voisines ne servent pas à l'apprentissage)."""
    cols = feats + [cible] + (["departement"] if "departement" in j else [])
    x = j[cols].dropna(subset=feats + [cible])
    if len(x) < 20:
        return None
    X = np.column_stack([np.ones(len(x))] + [x[f].to_numpy(float) for f in feats]); Y = x[cible].to_numpy()
    pred = np.empty(len(Y))
    for i in range(len(Y)):
        m = np.ones(len(Y), bool); m[i] = False
        pred[i] = X[i] @ np.linalg.lstsq(X[m], Y[m], rcond=None)[0]
    avec_dep = None
    if "departement" in x and x.departement.nunique() >= 4:
        dep = x.departement.fillna("?").to_numpy()
        pred_d = np.empty(len(Y))
        for k in np.unique(dep):
            m = dep != k
            pred_d[~m] = X[~m] @ np.linalg.lstsq(X[m], Y[m], rcond=None)[0]
        avec_dep = float(np.sqrt(np.mean((Y - pred_d) ** 2)))
    b = np.linalg.lstsq(X, Y, rcond=None)[0]
    return {"stations": len(Y), "sans": float(np.sqrt(np.mean((Y - Y.mean()) ** 2))),
            "avec": float(np.sqrt(np.mean((Y - pred) ** 2))), "avec_dep": avec_dep,
            "coefs": dict(zip(["constante"] + feats, map(float, b))), "residus": pd.Series(Y - pred, index=x.index)}


def main():
    st, d, terrain = charger()
    d = classer(d)
    md, cle = [], {}
    md += ["# Étude des stations — point d'avancement", "",
           f"- Stations avec au moins un hiver complet : **{d.poste.nunique()}** sur {len(st)} retenues ; heures comparées : **{len(d):,}**".replace(",", " "),
           f"- Période : {d.utc.min():%d/%m/%Y} → {d.utc.max():%d/%m/%Y}", ""]
    cle["stations"] = int(d.poste.nunique()); cle["heures"] = int(len(d))

    # 1. Situations, de la plus fréquente à la plus rare, et écart entre lieux
    g = d.groupby(["moment", "ciel", "vent_c", "pluie"])
    t = g.ecart.agg(["size", "mean"])
    t["part"] = 100 * t["size"] / len(d)
    parst = d.groupby(["moment", "ciel", "vent_c", "pluie", "poste"]).ecart.mean().groupby(level=[0, 1, 2, 3])
    t["p10"], t["p90"] = parst.quantile(0.1), parst.quantile(0.9)
    t = t.sort_values("size", ascending=False); t["cumul"] = t.part.cumsum()
    md += ["## 1. Situations courantes (≈ 95 % des heures d'hiver)", "",
           "| Situation | Part | Écart moyen | Lieux : 10 % les plus froids → 10 % les plus chauds |", "|---|---|---|---|"]
    for k, r in t[t.cumul - t.part < 95].iterrows():
        md.append(f"| {' · '.join(k)} | {r.part:.1f} % | {r['mean']:+.1f} °C | {r.p10:+.1f} → {r.p90:+.1f} °C |")
    rares = t[t.cumul - t.part >= 95]
    md += ["", f"Situations rares écartées ({rares.part.sum():.1f} % des heures) : " + ", ".join(" · ".join(k) for k in rares.index[:12]) + ("…" if len(rares) > 12 else ""), ""]

    # 2. Minimum de la nuit : fiabilité de la prévision brute
    mi = minima(d)
    md += ["## 2. Minimum de la nuit (valeur qui décide du conseil la nuit)", "",
           "| Type de nuit | Nuits | Écart moyen | Erreur 9 fois sur 10 | Part propre au lieu (écart type entre stations) | Part du jour (écart type au sein d'une station) |",
           "|---|---|---|---|---|---|"]
    cle["fiabilite_brute"] = {}
    for ty in ["claire et calme", "mi-couverte", "couverte ou ventée"]:
        x = mi[mi.type == ty]
        if x.empty:
            continue
        intra = (x.e - x.groupby("poste").e.transform("mean")).std()
        inter = x.groupby("poste").e.mean().std()
        p90 = x.e.abs().quantile(0.9)
        md.append(f"| {ty} | {len(x)} | {x.e.mean():+.2f} °C | ±{p90:.1f} °C | {inter:.2f} °C | {intra:.2f} °C |")
        cle["fiabilite_brute"][ty] = {"p90": round(float(p90), 2), "inter": round(float(inter), 2), "intra": round(float(intra), 2)}
    x = mi; md += ["", f"Toutes nuits : erreur 9 fois sur 10 ±{x.e.abs().quantile(0.9):.1f} °C.", ""]
    cle["fiabilite_brute"]["toutes"] = {"p90": round(float(x.e.abs().quantile(0.9)), 2)}

    # 3. Terrain : ce qui explique l'écart propre au lieu, par nuit claire et calme puis mi-couverte
    #    (depuis le 7 décembre 2026 : « plus haut à 1 km », nuits mi-couvertes, écart restant par département)
    if terrain is not None:
        garder = [c for c in ("nom", "departement") if c in st]
        juge = lambda v: v["avec_dep"] if v["avec_dep"] is not None else v["avec"]
        cle["modeles"], cle["modeles_mi_couverte"] = [], []
        j = pd.DataFrame()
        for ty, num in (("claire et calme", "3"), ("mi-couverte", "4")):
            cc = mi[mi.type == ty].groupby("poste").e.agg(["mean", "size"]).rename(columns={"mean": "e_cc", "size": "n_cc"})
            jt = terrain.join(cc).join(st[garder])
            jt = jt[jt.n_cc >= 10].copy()
            if "relatif_2000m" in jt:
                jt["relief"] = jt.relatif_2000m.clip(-40, 40)  # borné : en montagne, les vallées profondes ne sont pas plus froides que prévu
            if "plus_haut_1000m" in jt:
                jt["haut1km"] = jt.plus_haut_1000m  # part du terrain à 1 km plus haute que la station (0 à 1)
            if "hauteur_sur_eau_m" in jt:
                jt["hauteur_eau"] = jt.hauteur_sur_eau_m.clip(-5, 60)
                jt["pres_eau"] = (jt.eau_dist_m < 150).astype(float)
            if "sand_0-5cm" in jt:
                jt["sable"] = jt["sand_0-5cm"]
            if "foret_1000m_%" in jt:
                jt["foret"] = jt["foret_1000m_%"]
            if "lande_1000m_%" in jt:
                jt["lande"] = jt["lande_1000m_%"]
            if "mer_km" in jt:
                jt["mer"] = np.log1p(jt.mer_km.clip(0, 25))  # l'effet de la mer s'éteint vite quand on s'éloigne de la côte
                jt["cote"] = (jt.mer_km < 3).astype(float).where(jt.mer_km.notna())
            md += [f"## {num}. Ce qui explique l'écart propre au lieu (nuits « {ty} »)", "",
                   f"Stations avec au moins 10 nuits de ce type : {len(jt)}. Chaque combinaison est vérifiée deux fois : "
                   "en laissant chaque station de côté à tour de rôle, puis chaque département entier (plus sévère, c'est ce chiffre qui décide).", "",
                   "| Facteurs | Stations | Erreur sans correction | Avec (station de côté) | Avec (département de côté) | Gain (département) |",
                   "|---|---|---|---|---|---|"]
            essais = [["relief"], ["relief", "haut1km"], ["relief", "pres_eau"], ["relief", "hauteur_eau"], ["relief", "sable"], ["relief", "foret"],
                      ["relief", "haut1km", "foret"], ["relief", "lande"], ["relief", "mer"], ["relief", "cote"], ["relief", "foret", "mer"],
                      ["relief", "hauteur_eau", "sable", "foret"], ["relief", "haut1km", "hauteur_eau", "sable", "foret"],
                      ["relief", "hauteur_eau", "sable", "foret", "lande"]]
            if ty != "claire et calme":
                essais = [["relief"], ["relief", "haut1km"], ["relief", "foret"], ["relief", "haut1km", "foret"],
                          ["relief", "hauteur_eau", "sable", "foret"], ["relief", "haut1km", "hauteur_eau", "sable", "foret"]]
            liste = cle["modeles"] if ty == "claire et calme" else cle["modeles_mi_couverte"]
            meilleur = None
            for f in essais:
                if not all(c in jt for c in f):
                    continue
                v = validation(jt, "e_cc", f)
                if v is None:
                    continue
                gain = 100 * (1 - juge(v) / v["sans"])
                dep_txt = f"{v['avec_dep']:.2f} °C" if v["avec_dep"] is not None else "—"
                md.append(f"| {', '.join(f)} | {v['stations']} | {v['sans']:.2f} °C | {v['avec']:.2f} °C | {dep_txt} | {gain:.0f} % |")
                liste.append({"facteurs": f, "stations": v["stations"], "sans": round(v["sans"], 3), "avec": round(v["avec"], 3),
                              "avec_dep": None if v["avec_dep"] is None else round(v["avec_dep"], 3),
                              "coefs": {k: round(c, 4) for k, c in v["coefs"].items()}})
                # comparé en part d'erreur restante (les combinaisons n'ont pas toutes le même nombre de stations)
                if meilleur is None or juge(v) / v["sans"] < juge(meilleur[1]) / meilleur[1]["sans"] - 0.01:
                    meilleur = (f, v)
            if not meilleur:
                continue
            f, v = meilleur
            md += ["", f"Meilleure combinaison (département de côté) : **{', '.join(f)}** (coefficients : " + ", ".join(f"{k} {c:+.3f}" for k, c in v["coefs"].items()) + ").", ""]
            res = v["residus"].sort_values()
            md += ["Stations les moins bien expliquées : " + ", ".join(f"{jt.loc[p, 'nom']} ({e:+.1f} °C)" for p, e in list(res.head(4).items()) + list(res.tail(3).items())), ""]
            # Écart restant par département : ceux qui sortent de ±2 erreurs types (≈ 1 sur 20 attendu par hasard)
            if "departement" in jt:
                rd = res.groupby(jt.loc[res.index, "departement"]).agg(["mean", "std", "size"])
                rd = rd[rd["size"] >= 5]
                hors = rd[(rd["mean"].abs() > 2 * rd["std"] / np.sqrt(rd["size"]))]
                md += [f"Départements dont l'écart restant sort de la marge (±2 erreurs types) : {len(hors)} sur {len(rd)} (≈ {len(rd) / 20:.0f} attendu par hasard)"
                       + (" — " + ", ".join(f"{k} {r['mean']:+.2f} °C ({int(r['size'])} st.)" for k, r in hors.sort_values("mean").iterrows()) if len(hors) else "") + ".", ""]
                if ty == "claire et calme":
                    cle["departements_hors_marge"] = {k: round(float(r["mean"]), 2) for k, r in hors.iterrows()}
            intra = cle["fiabilite_brute"][ty]["intra"]
            apres = 1.645 * np.sqrt(intra ** 2 + juge(v) ** 2)
            md += [f"Fiabilité estimée par nuit {ty}, aux stations : ±{cle['fiabilite_brute'][ty]['p90']:.1f} °C brute → ±{apres:.1f} °C avec cette correction "
                   f"(→ ±{1.645 * intra:.1f} °C au mieux avec l'étalonnage du pré).", ""]
            if ty == "claire et calme":
                cle["meilleure_correction"] = f
                cle["fiabilite_corrigee_claire_calme"] = round(float(apres), 2)
                j = jt
            else:
                cle["meilleure_correction_mi_couverte"] = f
                cle["fiabilite_corrigee_mi_couverte"] = round(float(apres), 2)
        # Eau à relief égal
        if "hauteur_eau" in j:
            j["rel_cl"] = pd.cut(j.relatif_2000m, [-200, -10, 0, 10, 200], labels=["fond", "léger contrebas", "léger dessus", "hauteur"])
            j["eau_cl"] = pd.cut(j.hauteur_sur_eau_m, [-50, 3, 10, 25, 500], labels=["0-3 m", "3-10 m", "10-25 m", "> 25 m"])
            pv = j.pivot_table(index="rel_cl", columns="eau_cl", values="e_cc", aggfunc=["mean", "size"], observed=False)
            md += ["### Eau à relief égal : écart moyen selon la hauteur au-dessus du cours d'eau (nombre de stations)", "",
                   "| Position | " + " | ".join(map(str, pv["mean"].columns)) + " |", "|---" * (len(pv["mean"].columns) + 1) + "|"]
            for pos in pv.index:
                md.append(f"| {pos} | " + " | ".join(f"{pv['mean'].loc[pos, c]:+.1f} ({int(pv['size'].loc[pos, c])})" if pv["size"].loc[pos, c] > 0 else "—" for c in pv["mean"].columns) + " |")
            md.append("")
        # Mer à relief égal
        if "mer_km" in j and j.mer_km.notna().sum() >= 20:
            j["mer_cl"] = pd.cut(j.mer_km, [-1, 1, 3, 10, 25, 1000], labels=["< 1 km", "1-3 km", "3-10 km", "10-25 km", "> 25 km"])
            j["rel2"] = pd.cut(j.relatif_2000m, [-200, 0, 200], labels=["en creux", "en hauteur"])
            pv = j.pivot_table(index="rel2", columns="mer_cl", values="e_cc", aggfunc=["mean", "size"], observed=False)
            md += ["### Mer à relief égal : écart moyen selon la distance à la côte (nombre de stations)", "",
                   "| Position | " + " | ".join(map(str, pv["mean"].columns)) + " |", "|---" * (len(pv["mean"].columns) + 1) + "|"]
            for pos in pv.index:
                md.append(f"| {pos} | " + " | ".join(f"{pv['mean'].loc[pos, c]:+.1f} ({int(pv['size'].loc[pos, c])})" if pv["size"].loc[pos, c] > 0 else "—" for c in pv["mean"].columns) + " |")
            md.append("")
    md += ["## Prudence", "", "- Les stations Météo-France servent au modèle de prévision pour se recaler : l'erreur à un endroit sans station est probablement plus grande.",
           "- Les prévisions archivées sont les premières heures de chaque prévision ; l'app utilise une prévision faite la veille, un peu moins juste.",
           "- Les groupes de moins de 10 stations sont des pistes, pas des conclusions.", ""]
    (R / "analyse.md").write_text("\n".join(md), encoding="utf-8")
    (R / "analyse.json").write_text(json.dumps(cle, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
