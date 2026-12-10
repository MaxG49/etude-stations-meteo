"""Correction du minimum appliquée HEURE PAR HEURE, et effet sur les décisions (lancé à la main ; aucun appel Open-Meteo).

Questions (posées le 9 décembre 2026 pour une intégration dans une app de conseil qui raisonne heure par heure) :
1. Effet sur les décisions : avec la prévision brute puis corrigée, combien de fois le ressenti réel du minimum de la nuit
   (cheval sans couverture, poil d'hiver) s'écarte de plus d'une demi-bande (1,25 °C) ou d'une bande (2,5 °C) de ce qui
   était prévu, et combien de fois il passe sous 0 °C alors que la prévision le plaçait au-dessus (et l'inverse).
2. Profil horaire : écart « mesure − prévision » selon l'heure depuis le coucher du soleil (heure 0 = première heure de nuit),
   par type de nuit et par terrain (creux / plat / hauteur) ; la correction « minimum × facteur(heure) » fait-elle mieux
   que la même correction à toutes les heures ?
3. P horaire (nuages et vent de chaque heure) ou P moyen de la nuit dans la formule de correction ?
4. Matin : écart des 1 à 4 premières heures après le lever, et part de la correction de nuit qui reste.
Toute la validation se fait DÉPARTEMENT DE CÔTÉ : les coefficients (et les facteurs horaires) appliqués aux stations d'un
département sont appris sans ce département.
Entrées : les mêmes que correction.py (stations dont tous les hivers sont reçus, hors montagne).
Sorties : resultats/horaire.md et resultats/horaire.json (facteurs horaires et du matin, à recopier).
"""
import json
import numpy as np
import pandas as pd
import analyse as A
import correction as C
import inventaire as inv
from ressenti import ressenti

R = A.R
HMAX = 15          # heures depuis le coucher suivies
MATIN = [1, 2, 3, 4]
DEMI_BANDE, BANDE, SEUIL = 1.25, 2.5, 0.0


def rampe(h):
    """Forme simple à recopier : montée sur les 4 premières heures de nuit (¼, ½, ¾), puis correction entière."""
    return np.minimum(1.0, (np.asarray(h) + 1) / 4)


def p90(v):
    v = np.abs(np.asarray(v, float)); v = v[~np.isnan(v)]
    return round(float(np.quantile(v, 0.9)), 2) if len(v) else None


def rmse(v):
    v = np.asarray(v, float); v = v[~np.isnan(v)]
    return round(float(np.sqrt(np.mean(v ** 2))), 3) if len(v) else None


def coefs_dep(x):
    """Coefficients appris sans chaque département (sur les minima de la nuit, comme correction.py)."""
    X, _ = C.matrice(x)
    y, g = x.e.to_numpy(), x.departement.to_numpy()
    return {k: np.linalg.lstsq(X[g != k], y[g != k], rcond=None)[0] for k in np.unique(g)}


def corr(df, P, co):
    """Correction (°C) pour chaque ligne, avec le potentiel P donné et les coefficients du département mis de côté."""
    out = np.empty(len(df))
    for k, b in co.items():
        m = (df.departement == k).to_numpy()
        if not m.any():
            continue
        s = df[m]
        v = b[0] + b[1] * P[m]
        for i, f in enumerate(C.FACTEURS):
            v = v + s[f].to_numpy(float) * (b[2 + 2 * i] + b[3 + 2 * i] * P[m])
        out[m] = v
    return out


def facteur_dep(e, c, cle, deps):
    """Facteur f(cle) appris sans le département (moindres carrés passant par 0 : e ≈ f·c)."""
    t = pd.DataFrame({"e": e, "c": c, "k": cle, "d": deps}).dropna()
    t["ec"], t["cc"] = t.e * t.c, t.c * t.c
    tot = t.groupby("k")[["ec", "cc"]].sum()
    par = t.groupby(["d", "k"])[["ec", "cc"]].sum()
    f = {}
    for d in t.d.unique():
        r = tot.sub(par.loc[d], fill_value=0)
        f[d] = (r.ec / r.cc).to_dict()
    glob = (tot.ec / tot.cc).to_dict()
    return np.array([f[d].get(k, np.nan) for d, k in zip(deps, cle)]), glob


def main():
    mi, st, t = C.donnees()
    complet = st[st.hivers >= len(inv.HIVERS)]
    x = mi.merge(complet[["departement"]], left_on="poste", right_index=True)
    x = x.merge(t[list(C.FACTEURS) + ["hors_domaine"]], left_on="poste", right_index=True)
    x = x[~x.hors_domaine].dropna(subset=["e", "P"] + list(C.FACTEURS)).reset_index(drop=True)
    co = coefs_dep(x)
    x["C"] = corr(x, x.P.to_numpy(), co)
    postes = set(x.poste)

    # Heures : toutes (nuit et matin), avec vent et humidité mesurés quand la station les a
    _, d, _ = A.charger()
    d = d[d.poste.isin(postes)]
    m = A.lire_tous(str(A.D / "mesures_*.csv.gz")).drop_duplicates(["poste", "utc"])
    d = d.merge(m[["poste", "utc", "vent_mesure", "humidite_mesure"]], on=["poste", "utc"], how="left")
    d["nuit"] = (d.utc - pd.Timedelta(hours=12)).dt.date
    d = d.merge(x[["poste", "nuit", "type", "P", "C", "e", "departement"] + list(C.FACTEURS)], on=["poste", "nuit"])
    n = d[d.jour == 0].copy()
    deb = n.groupby(["poste", "nuit"]).utc.transform("min")
    n["h"] = ((n.utc - deb) / pd.Timedelta(hours=1)).astype(int)
    n = n[n.h <= HMAX].copy()
    n["terrain"] = np.select([n.relief <= -10, n.relief >= 10], ["creux", "hauteur"], "plat")
    n["P_h"] = C.potentiel(n.nuages, n.vent)
    n["C_h"] = corr(n, n.P_h.to_numpy(), co)

    # Matin : heures de jour qui suivent la dernière heure de nuit (même « nuit »)
    fin_n = n.groupby(["poste", "nuit"]).utc.max().rename("fin").reset_index()
    j = d[(d.jour == 1)].merge(fin_n, on=["poste", "nuit"])
    j["m"] = ((j.utc - j.fin) / pd.Timedelta(hours=1)).astype(int)
    j = j[j.m.isin(MATIN)].copy()
    j["terrain"] = np.select([j.relief <= -10, j.relief >= 10], ["creux", "hauteur"], "plat")

    out, md = {"version": pd.Timestamp.today().date().isoformat(), "stations": int(x.poste.nunique()),
               "nuits": int(len(x))}, []

    # --- 2. Profil horaire --------------------------------------------------------------------------------------------
    n["e_h"] = n.t_mesure - n.t_prevue
    prof = n.groupby(["type", "terrain", "h"]).e_h.mean().unstack("h").round(2)
    # Facteur par heure (département de côté), sur toutes les nuits
    n["f"], fglob = facteur_dep(n.e_h.to_numpy(), n.C.to_numpy(), n.h.to_numpy(), n.departement.to_numpy())
    n["f_P"], fglobP = facteur_dep(n.e_h.to_numpy(), n.C_h.to_numpy(), n.h.to_numpy(), n.departement.to_numpy())
    variantes = {
        "sans correction": n.e_h,
        "même correction à chaque heure, P moyen de la nuit": n.e_h - n.C,
        "même correction à chaque heure, P de l'heure": n.e_h - n.C_h,
        "correction × facteur(heure), P moyen": n.e_h - n.f * n.C,
        "correction × rampe (¼, ½, ¾ puis 1), P moyen": n.e_h - rampe(n.h) * n.C,
        "correction × facteur(heure), P de l'heure": n.e_h - n.f_P * n.C_h,
    }
    tab = []
    for nom, r in variantes.items():
        lig = {"variante": nom}
        for ty in C.TYPES + ["toutes"]:
            msk = np.ones(len(n), bool) if ty == "toutes" else (n.type == ty).to_numpy()
            lig[ty] = (rmse(r[msk]), p90(r[msk]))
        tab.append(lig)
    out["erreur_horaire"] = tab
    out["facteur_heure_P_moyen"] = {int(k): round(v, 3) for k, v in sorted(fglob.items())}
    out["facteur_heure_P_heure"] = {int(k): round(v, 3) for k, v in sorted(fglobP.items())}

    # --- 3. Erreur sur le minimum quand la correction est appliquée heure par heure -------------------------------
    n["tp_C"] = n.t_prevue + n.C; n["tp_Ch"] = n.t_prevue + n.C_h
    n["tp_fC"] = n.t_prevue + n.f * n.C; n["tp_fCh"] = n.t_prevue + n.f_P * n.C_h
    n["tp_rC"] = n.t_prevue + rampe(n.h) * n.C
    g = n.groupby(["poste", "nuit"]).agg(tm=("t_mesure", "min"), tp=("t_prevue", "min"), a=("tp_C", "min"), b=("tp_Ch", "min"),
                                        c=("tp_fC", "min"), dd=("tp_fCh", "min"), rr=("tp_rC", "min"), type=("type", "first"))
    mins = {"sans correction": g.tm - g.tp, "même correction, P moyen": g.tm - g.a, "même correction, P de l'heure": g.tm - g.b,
            "× facteur(heure), P moyen": g.tm - g.c, "× facteur(heure), P de l'heure": g.tm - g.dd, "× rampe, P moyen": g.tm - g.rr}
    out["erreur_minimum"] = [{"variante": k, **{ty: p90(v[(g.type == ty) if ty != "toutes" else slice(None)])
                                                 for ty in C.TYPES + ["toutes"]}} for k, v in mins.items()]

    # --- 1. Effet sur les décisions (ressenti du minimum, stations avec vent mesuré, hors vraie pluie) ----------------
    r = n.dropna(subset=["vent_mesure", "humidite", "nuages", "vent"]).copy()
    pl = r.groupby(["poste", "nuit"]).precipitation.transform("max")
    r = r[pl < 2.5]
    r["sm"] = ressenti(r.t_mesure, r.vent_mesure, r.humidite_mesure.fillna(r.humidite), r.nuages, r.precipitation)
    for col, tcol in [("s0", "t_prevue"), ("s1", "tp_C"), ("s2", "tp_rC"), ("s3", "tp_Ch")]:
        r[col] = ressenti(r[tcol], r.vent, r.humidite, r.nuages, r.precipitation)
    gs = r.groupby(["poste", "nuit"]).agg(sm=("sm", "min"), s0=("s0", "min"), s1=("s1", "min"), s2=("s2", "min"),
                                         s3=("s3", "min"), type=("type", "first"))
    dec = []
    for ty in C.TYPES + ["toutes"]:
        z = gs if ty == "toutes" else gs[gs.type == ty]
        lig = {"type": ty, "nuits": int(len(z)), "stations": int(z.index.get_level_values(0).nunique())}
        for nom, col in [("brute", "s0"), ("corrigée (P moyen, même à chaque heure)", "s1"),
                         ("corrigée (P moyen, × rampe)", "s2"), ("corrigée (P de l'heure, même à chaque heure)", "s3")]:
            e = z.sm - z[col]
            proche = (z[col] >= SEUIL) & (z[col] < SEUIL + BANDE)
            lig[nom] = {"p90": p90(e), "hors_demi_bande_%": round(100 * float((e.abs() > DEMI_BANDE).mean()), 1),
                        "hors_bande_%": round(100 * float((e.abs() > BANDE).mean()), 1),
                        "prevu_au_dessus_de_0_reel_dessous_%": round(100 * float(((z[col] >= SEUIL) & (z.sm < SEUIL)).mean()), 1),
                        "prevu_dessous_reel_au_dessus_%": round(100 * float(((z[col] < SEUIL) & (z.sm >= SEUIL)).mean()), 1),
                        "prevu_0_a_2.5_reel_dessous_0_%": round(100 * float((z.sm[proche] < SEUIL).mean()), 1) if proche.any() else None}
        chg = (z.s0 >= SEUIL) != (z.s1 >= SEUIL)
        lig["correction_change_le_cote_de_0_%"] = round(100 * float(chg.mean()), 1)
        lig["dont_a_raison_%"] = round(100 * float(((z.s1 >= SEUIL) == (z.sm >= SEUIL))[chg].mean()), 1) if chg.any() else None
        lig["correction_deplace_plus_d_une_demi_bande_%"] = round(100 * float(((z.s1 - z.s0).abs() > DEMI_BANDE).mean()), 1)
        dec.append(lig)
    out["decisions"] = dec

    # --- 4. Matin -------------------------------------------------------------------------------------------------
    j["e_h"] = j.t_mesure - j.t_prevue
    out["matin_ecart_moyen"] = {f"{ty} / {te}": {int(k): float(v) for k, v in
                                                 j[(j.type == ty) & (j.terrain == te)].groupby("m").e_h.mean().round(2).items()}
                                for ty in C.TYPES for te in ["creux", "plat", "hauteur"]}
    j["fm"], fm = facteur_dep(j.e_h.to_numpy(), j.C.to_numpy(), j.m.to_numpy(), j.departement.to_numpy())
    out["facteur_matin"] = {int(k): round(v, 3) for k, v in sorted(fm.items())}
    mat = []
    for nom, rr in [("sans correction", j.e_h), ("correction de nuit gardée en entier", j.e_h - j.C),
                    ("correction × facteur(heure après le lever)", j.e_h - j.fm * j.C)]:
        lig = {"variante": nom}
        for ty in C.TYPES + ["toutes"]:
            msk = np.ones(len(j), bool) if ty == "toutes" else (j.type == ty).to_numpy()
            lig[ty] = {f"h{k}": p90(rr[msk & (j.m == k).to_numpy()]) for k in MATIN}
        mat.append(lig)
    out["matin_erreur"] = mat

    # --- Sorties ------------------------------------------------------------------------------------------------------
    (R / "horaire.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    md += [f"# Correction heure par heure et effet sur les décisions", "",
           f"Version du {out['version']}. {out['stations']} stations (régions complètes, hors montagne), {out['nuits']} nuits d'hiver. "
           "Tout est mesuré sur des départements mis de côté. Lancé à la main (horaire.py), aucun appel Open-Meteo.", "",
           "## 1. Effet sur les décisions (ressenti du minimum de la nuit, cheval sans couverture)", "",
           "Stations avec vent mesuré, nuits de vraie pluie mises à part. Une « bande » = 2,5 °C (largeur d'une bande de confort de nuit "
           "des seuils de décision d'une app de conseil) ; seuil = 0 °C de ressenti. Correction appliquée à chaque heure de nuit avec le P moyen de la nuit et la rampe (variante retenue) ; les autres variantes sont dans horaire.json (produit à chaque lancement).", "",
           "| Type de nuit | Nuits | Ressenti ±90 % brut → corrigé | Écart > demi-bande (1,25 °C) | Écart > bande (2,5 °C) | Prévu ≥ 0, réel < 0 | Prévu < 0, réel ≥ 0 | Prévu entre 0 et 2,5 → réel < 0 | La correction change le côté de 0 | … et a raison |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for l in dec:
        b, c = l["brute"], l["corrigée (P moyen, × rampe)"]
        md.append(f"| {l['type']} | {l['nuits']} | ±{b['p90']} → ±{c['p90']} | {b['hors_demi_bande_%']} → {c['hors_demi_bande_%']} % | "
                  f"{b['hors_bande_%']} → {c['hors_bande_%']} % | {b['prevu_au_dessus_de_0_reel_dessous_%']} → {c['prevu_au_dessus_de_0_reel_dessous_%']} % | "
                  f"{b['prevu_dessous_reel_au_dessus_%']} → {c['prevu_dessous_reel_au_dessus_%']} % | "
                  f"{b['prevu_0_a_2.5_reel_dessous_0_%']} → {c['prevu_0_a_2.5_reel_dessous_0_%']} % | {l['correction_change_le_cote_de_0_%']} % | {l['dont_a_raison_%']} % |")
    md += ["", "## 2. Profil horaire de l'écart (mesure − prévision, °C), depuis le coucher du soleil", "",
           "| Type / terrain | " + " | ".join(f"h{h}" for h in prof.columns) + " |", "|---|" + "---|" * len(prof.columns)]
    for (ty, te), row in prof.iterrows():
        md.append(f"| {ty} / {te} | " + " | ".join(f"{v:+.1f}" for v in row.values) + " |")
    md += ["", "Terrain : creux = relief à 2 km ≤ −10 m, hauteur ≥ +10 m, plat entre les deux.", "",
           "### Erreur horaire selon la façon d'appliquer la correction (écart type / ±90 %, °C)", "",
           "| Variante | " + " | ".join(C.TYPES + ["toutes"]) + " |", "|---|---|---|---|---|"]
    for l in tab:
        md.append(f"| {l['variante']} | " + " | ".join(f"{l[ty][0]} / ±{l[ty][1]}" for ty in C.TYPES + ["toutes"]) + " |")
    md += ["", "Facteur par heure depuis le coucher (toutes nuits, P de l'heure) : " +
           ", ".join(f"h{k} {v:.2f}" for k, v in out["facteur_heure_P_heure"].items()) + ".",
           "", "Facteur par heure depuis le coucher (P moyen) : " + ", ".join(f"h{k} {v:.2f}" for k, v in out["facteur_heure_P_moyen"].items()) + ".",
           "", "## 3. Erreur sur le minimum de la nuit (±90 %, °C) quand la correction est appliquée heure par heure", "",
           "| Variante | " + " | ".join(C.TYPES + ["toutes"]) + " |", "|---|---|---|---|---|"]
    for l in out["erreur_minimum"]:
        md.append(f"| {l['variante']} | " + " | ".join(f"±{l[ty]}" for ty in C.TYPES + ["toutes"]) + " |")
    md += ["", "## 4. Matin (heures après le lever du soleil)", "", "Écart moyen (°C) :", "",
           "| Nuit précédente / terrain | +1 h | +2 h | +3 h | +4 h |", "|---|---|---|---|---|"]
    for k, v in out["matin_ecart_moyen"].items():
        md.append(f"| {k} | " + " | ".join(f"{v.get(h, float('nan')):+.2f}" for h in MATIN) + " |")
    md += ["", "Part de la correction de nuit qui reste (facteur, toutes nuits) : " +
           ", ".join(f"+{k} h {v:.2f}" for k, v in out["facteur_matin"].items()) + ".", "",
           "Erreur ±90 % (°C) par heure après le lever :", "", "| Variante | Type | +1 h | +2 h | +3 h | +4 h |", "|---|---|---|---|---|---|"]
    for l in mat:
        for ty in C.TYPES + ["toutes"]:
            md.append(f"| {l['variante']} | {ty} | " + " | ".join(f"±{l[ty][f'h{k}']}" for k in MATIN) + " |")
    (R / "horaire.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
