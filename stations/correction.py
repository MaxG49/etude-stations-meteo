"""Moteur de correction de la prévision du minimum de la nuit, appris sur les stations et refait à chaque calcul de nuit.

Principe (depuis le 9 décembre 2026)
------------------------------------
L'écart « mesure − prévision » du minimum de la nuit dépend surtout de deux choses :
- la nuit : par ciel clair et vent faible, le sol perd sa chaleur vers le ciel et l'air froid s'accumule dans les creux ;
  par ciel couvert ou vent, l'air est brassé et le lieu compte peu. On le résume par un « potentiel de refroidissement »
  P = (1 − nuages/100) × max(0, 1 − vent/20 km/h), entre 0 (couvert ou venté) et 1 (clair et calme) ;
- le lieu : quelques facteurs du terrain (relief, forêt…), dont l'effet grandit avec P.

Correction = a + b·P + Σ (c_f + d_f·P) × facteur_f,  à AJOUTER au minimum prévu de la nuit.

Tout ce qui peut changer avec de nouvelles découvertes est réglé ci-dessous (FACTEURS, potentiel, DOMAINE) :
- un nouveau facteur s'ajoute à FACTEURS après avoir prouvé dans analyse.py qu'il réduit l'erreur sur des départements
  mis de côté ;
- la zone d'apprentissage grandit toute seule : toute station dont tous les hivers sont reçus y entre ;
- les lieux hors DOMAINE (montagne pour l'instant) sont exclus de l'apprentissage et signalés « hors domaine ».

Sorties : resultats/correction.json (coefficients, définitions, domaine de validité, fiabilité validée),
resultats/correction.md (lisible) et resultats/correction_historique.csv (une ligne par calcul : l'évolution de la
fiabilité au fil des améliorations).
"""
import csv, datetime, json
import numpy as np
import pandas as pd
import analyse as A
import inventaire as inv

# --- Réglages (c'est ici qu'on fait évoluer le moteur) ------------------------------------------------------------
FACTEURS = {
    # nom : (colonne de terrain, bornes appliquées, définition à reproduire pour un pré quelconque)
    "relief": ("relatif_2000m", (-40, 40),
               "altitude du point − moyenne des altitudes de 16 points répartis sur un cercle de 2 km (m), bornée à ±40 m"),
    "haut1km": ("plus_haut_1000m", (0, 1),
                "part des 16 points du cercle de 1 km plus hauts que le point de plus de 2 m (0 à 1)"),
    "foret": ("foret_1000m_%", (0, 100),
              "part du disque de 1 km de rayon couverte de forêt, bois ou peupleraie (BD TOPO, %)"),
}
VENT_CALME = 20  # km/h : au-delà, le vent brasse l'air et le terrain ne joue plus
DOMAINE = {  # au-delà, la correction de plaine ne s'applique pas (vallées de montagne plus chaudes que prévu, inversions)
    "alti_max": 600,          # m
    "relief_abs_max": 80,     # m (relief à 2 km non borné)
}
TYPES = ["claire et calme", "mi-couverte", "couverte ou ventée"]
# Application heure par heure (mesurée le 10 décembre 2026 par horaire.py, départements de côté ; à refaire à la main
# avec horaire.py quand les données augmentent, puis recopier ici) :
APPLICATION_HORAIRE = {
    "version": "2026-12-17",
    "source": "resultats/horaire.md (horaire.py, lancé à la main)",
    "potentiel": "P calculé avec les nuages et le vent MOYENS des heures de nuit prévues (pas ceux de chaque heure : moins bon)",
    "facteur_heure_depuis_coucher": {"0": 0.25, "1": 0.5, "2": 0.75, "3+": 1.0},
    "heure_0": "première heure sans soleil (is_day = 0) ; « 3+ » = heure 3 et toutes les suivantes",
    "facteur_heure_apres_lever": {"1": 0.6, "2": 0.3, "3+": 0.0},
    "heure_apres_lever_1": "première heure avec soleil (is_day = 1) après la nuit",
    "regle": "correction de l'heure = facteur(heure) × correction de la nuit ; rien en journée au-delà de 2 h après le lever",
    "nuit_couverte_ou_ventee": "aucune correction si nuages moyens prévus de la nuit >= 70 % ou vent moyen prévu >= 20 km/h "
                               "(mesuré le 17 décembre 2026 sur 844 stations : la correction n'y apporte rien et fait rater "
                               "un peu plus de nuits froides, 1,7 -> 1,9 %)",
}
R = A.R


def potentiel(nuages, vent):
    return (1 - np.clip(nuages, 0, 100) / 100) * np.clip(1 - vent / VENT_CALME, 0, 1)


def regions():
    """Département → région, d'après la liste des régions du calcul de nuit."""
    import ast, pathlib
    src = (pathlib.Path(__file__).parent / "nuit.py").read_text(encoding="utf-8")
    debut = src.index("REGIONS = [")
    liste = ast.literal_eval(src[debut + len("REGIONS = "):src.index("]\n", debut) + 1])
    return {d.strip(): nom for nom, deps in liste for d in deps.split(",")}


def donnees():
    st, d, terrain = A.charger()
    d = A.classer(d)
    n = d[d.jour == 0].copy()
    n["nuit"] = (n.utc - pd.Timedelta(hours=12)).dt.date
    mi = n.groupby(["poste", "nuit"]).agg(tm=("t_mesure", "min"), tp=("t_prevue", "min"), nu=("nuages", "mean"),
                                         v=("vent", "mean"), k=("utc", "size")).reset_index()
    mi = mi[mi.k >= 10].copy()
    mi["e"] = mi.tm - mi.tp
    mi["type"] = "mi-couverte"
    mi.loc[(mi.nu < 30) & (mi.v < 10), "type"] = "claire et calme"
    mi.loc[(mi.nu >= 70) | (mi.v >= 20), "type"] = "couverte ou ventée"
    mi["P"] = potentiel(mi.nu, mi.v)
    # Hivers reçus par station : la zone d'apprentissage ne garde que les stations complètes
    hivers = d.assign(h=np.where(d.utc.dt.month >= 11, d.utc.dt.year, d.utc.dt.year - 1)).groupby("poste").h.nunique()
    st = st.copy()
    st["hivers"] = hivers.reindex(st.index).fillna(0).astype(int)
    st["region"] = st.departement.map(regions())
    t = terrain.copy()
    for nom, (col, (lo, hi), _) in FACTEURS.items():
        t[nom] = t[col].clip(lo, hi) if col in t else np.nan
    t["hors_domaine"] = (t.alti_ign > DOMAINE["alti_max"]) | (t.relatif_2000m.abs() > DOMAINE["relief_abs_max"])
    return mi, st, t


def matrice(x):
    cols, noms = [np.ones(len(x)), x.P.to_numpy()], ["constante", "P"]
    for f in FACTEURS:
        cols += [x[f].to_numpy(float), (x[f] * x.P).to_numpy(float)]
        noms += [f, f"{f}×P"]
    return np.column_stack(cols), noms


def validation(x, groupe):
    """Résidus quand chaque groupe (département ou région) est mis de côté à tour de rôle."""
    X, _ = matrice(x)
    y, g = x.e.to_numpy(), x[groupe].to_numpy()
    res = np.full(len(y), np.nan)
    for k in np.unique(g):
        app = g != k
        if app.sum() < 1000:
            continue
        b = np.linalg.lstsq(X[app], y[app], rcond=None)[0]
        res[~app] = y[~app] - X[~app] @ b
    return res


def p90(v):
    v = np.abs(v[~np.isnan(v)])
    return round(float(np.quantile(v, 0.9)), 2) if len(v) else None


def main():
    mi, st, t = donnees()
    complet = st[st.hivers >= len(inv.HIVERS)]
    x = mi.merge(complet[["departement", "region"]], left_on="poste", right_index=True)
    x = x.merge(t[list(FACTEURS) + ["hors_domaine"]], left_on="poste", right_index=True)
    hors = sorted(set(x.loc[x.hors_domaine, "poste"]))
    x = x[~x.hors_domaine].dropna(subset=["e", "P"] + list(FACTEURS)).reset_index(drop=True)

    X, noms = matrice(x)
    coef = np.linalg.lstsq(X, x.e.to_numpy(), rcond=None)[0]
    res_dep, res_reg = validation(x, "departement"), validation(x, "region")
    # Plancher : ce qui reste si l'on connaissait parfaitement le lieu (étalonnage sur place)
    plancher = res_dep - pd.Series(res_dep).groupby([x.poste, x.type]).transform("mean").to_numpy()

    fiab = {}
    for ty in TYPES + ["toutes"]:
        m = np.ones(len(x), bool) if ty == "toutes" else (x.type == ty).to_numpy()
        fiab[ty] = {"nuits": int(m.sum()), "brute": p90(x.e.to_numpy()[m]), "corrigee_departement_de_cote": p90(res_dep[m]),
                    "corrigee_region_de_cote": p90(res_reg[m]), "plancher_etalonnage": p90(plancher[m])}
    rng = {f: [round(float(x[f].quantile(0.01)), 2), round(float(x[f].quantile(0.99)), 2)] for f in FACTEURS}
    aujourdhui = datetime.date.today().isoformat()
    sortie = {
        "version": aujourdhui,
        "quoi": "correction à ajouter au minimum de la nuit prévu (°C), modèle Météo-France combiné d'Open-Meteo, hiver",
        "formule": "correction = constante + P·coef(P) + Σ facteur × (coef(facteur) + P·coef(facteur×P))",
        "potentiel": f"P = (1 − nuages moyens de la nuit / 100) × max(0, 1 − vent moyen de la nuit / {VENT_CALME} km/h)",
        "coefficients": {k: round(float(v), 5) for k, v in zip(noms, coef)},
        "facteurs": {f: {"colonne": c, "bornes": list(b), "definition": dfn} for f, (c, b, dfn) in FACTEURS.items()},
        "domaine": {"regions": sorted(x.region.dropna().unique().tolist()), "departements": sorted(x.departement.unique().tolist()),
                    "stations": int(x.poste.nunique()), "nuits": int(len(x)), "plages_facteurs_1_99": rng, **DOMAINE,
                    "stations_hors_domaine_ecartees": len(hors),
                    "saison": "1er novembre – 31 mars"},
        "fiabilite_9_sur_10": fiab,
        "application_horaire": APPLICATION_HORAIRE,
    }
    (R / "correction.json").write_text(json.dumps(sortie, ensure_ascii=False, indent=1), encoding="utf-8")

    md = ["# Correction du minimum de la nuit — état du moteur", "",
          f"Version du {aujourdhui}. Apprise sur **{sortie['domaine']['stations']} stations** dont tous les hivers sont reçus "
          f"({', '.join(sortie['domaine']['regions'])}), {len(x)} nuits d'hiver. Refaite à chaque calcul de nuit.", "",
          "## Formule", "", "Correction (°C) à ajouter au minimum de la nuit prévu :", "",
          "correction = constante + coef(P) × P + Σ facteur × (coef(facteur) + coef(facteur×P) × P)", "",
          f"- **P**, potentiel de refroidissement de la nuit : {sortie['potentiel']} (1 = nuit claire et calme, 0 = couverte ou ventée).",
          *[f"- **{f}** : {dfn}." for f, (_, _, dfn) in FACTEURS.items()], "",
          "| Terme | Coefficient |", "|---|---|", *[f"| {k} | {v:+.4f} |" for k, v in sortie["coefficients"].items()], "",
          "## Fiabilité (9 fois sur 10, le vrai minimum tombe à moins de… ; mesuré sur des stations mises de côté)", "",
          "| Type de nuit | Nuits | Prévision brute | Corrigée (département de côté) | Corrigée (région de côté) | Au mieux avec un étalonnage sur place |",
          "|---|---|---|---|---|---|",
          *[f"| {ty} | {v['nuits']} | ±{v['brute']} °C | ±{v['corrigee_departement_de_cote']} °C | ±{v['corrigee_region_de_cote']} °C | ±{v['plancher_etalonnage']} °C |"
            for ty, v in fiab.items()], "",
          "## Domaine de validité", "",
          f"- Régions d'apprentissage : {', '.join(sortie['domaine']['regions'])} ; hiver seulement.",
          f"- Lieux exclus (« hors domaine ») : altitude > {DOMAINE['alti_max']} m ou relief à 2 km au-delà de ±{DOMAINE['relief_abs_max']} m "
          f"({len(hors)} station(s) écartée(s)) : en montagne la correction de plaine se trompe de sens.",
          "- Plages des facteurs rencontrées (1 % – 99 %) : " + " ; ".join(f"{f} {a} à {b}" for f, (a, b) in rng.items()) + ".",
          "- Hors de ces plages, ou dans une région pas encore étudiée, la correction est une extrapolation.", "",
          "## Prudence", "",
          "- Les stations Météo-France servent au modèle pour se recaler : loin d'une station, l'erreur brute est probablement plus grande.",
          "- Prévisions archivées = premières heures de chaque prévision ; une prévision faite la veille est un peu moins juste.",
          "- La correction est apprise sur le minimum de la nuit. Pour l'appliquer heure par heure (mesuré dans horaire.md) : "
          "P avec les nuages et le vent moyens de la nuit ; facteur selon l'heure depuis le coucher "
          + ", ".join(f"h{k} ×{v}" for k, v in APPLICATION_HORAIRE["facteur_heure_depuis_coucher"].items())
          + " ; après le lever " + ", ".join(f"+{k} h ×{v}" for k, v in APPLICATION_HORAIRE["facteur_heure_apres_lever"].items()) + ".", ""]
    (R / "correction.md").write_text("\n".join(md), encoding="utf-8")

    hist = R / "correction_historique.csv"
    ligne = {"date": aujourdhui, "stations": sortie["domaine"]["stations"], "nuits": len(x), "facteurs": "+".join(FACTEURS)}
    for ty, v in fiab.items():
        ligne[f"{ty} brute"] = v["brute"]; ligne[f"{ty} corrigée"] = v["corrigee_departement_de_cote"]
    lignes = list(csv.DictReader(hist.open(encoding="utf-8"))) if hist.exists() else []
    lignes = [l for l in lignes if l["date"] != aujourdhui] + [ligne]
    with hist.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(ligne)); w.writeheader()
        for l in lignes:
            w.writerow({k: l.get(k, "") for k in ligne})
    print("\n".join(md))


if __name__ == "__main__":
    main()
