"""Erreur de la prévision sur le RESSENTI au minimum de la nuit (lancé à la main ; pas dans le calcul de nuit, aucun appel Open-Meteo).

Méthode : température opérative standard (Campbell et Norman, An Introduction to Environmental Biophysics, 1998) :
  Tes = Tc - (Tc - Te) * (r_poil + r_calme) / (r_poil + r_vent),   Te = Tair + R_IR / (h_r + h_c)
Réglages repris à l'identique du calcul de référence : corps 38 °C ; poil d'hiver 0,5 m²·K/W (moitié s'il pleut ≥ 2,5 mm/h) ;
tronc = cylindre de 60 cm (Hilpert, air dont viscosité et conductivité suivent la température) ; émissivité du poil 0,95 ;
ciel de Brutsaert × (1 − 0,84 c) + 0,84 c (c = part de nuages) ; vent à 10 m ramené à 1,5 m sur prairie (rugosité 3 cm), au moins 0,5 m/s ;
nuit : pas de soleil. Mesuré = température, vent et humidité de la station ; prévu = ceux d'Open-Meteo ;
nuages et pluie prévus des deux côtés (non mesurés).
"""
import numpy as np, pandas as pd
import analyse as A

SIG, EPS, TC, RP, D = 5.67e-8, 0.95, 38.0, 0.5, 0.6
VENT_CALME = 0.5  # m/s à hauteur du cheval
PROFIL = np.log(1.5 / 0.03) / np.log(10 / 0.03)  # vent à 10 m → 1,5 m sur prairie (≈ 0,67)


def h_conv(u, t):
    tk = t + 273.15
    nu = 1.32e-5 * (tk / 273.15) ** 1.75; k = 0.0241 * (tk / 273.15) ** 0.81
    re = u * D / nu
    c = np.select([re < 4, re < 40, re < 4000, re < 40000], [0.989, 0.911, 0.683, 0.193], 0.027)
    m = np.select([re < 4, re < 40, re < 4000, re < 40000], [0.33, 0.385, 0.466, 0.618], 0.805)
    return c * re ** m * 0.71 ** (1 / 3) * k / D


def ressenti(t, vent_kmh, humidite, nuages, pluie_mm=0):
    """Cheval au poil d'hiver, sans couverture ni abri, la nuit (pas de soleil)."""
    tk = t + 273.15
    ea = np.clip(humidite, 1, 100) / 100 * 6.108 * np.exp(17.27 * t / (t + 237.3))
    clair = 1.24 * (ea / tk) ** (1 / 7)
    c = np.clip(nuages, 0, 100) / 100
    ciel = np.minimum(1, (1 - 0.84 * c) * clair + 0.84 * c)
    noir = SIG * tk ** 4
    ir = EPS * (0.5 * ciel * noir + 0.5 * noir) - EPS * noir
    hr = 4 * EPS * SIG * tk ** 3
    calme = hr + h_conv(np.full_like(t, VENT_CALME, dtype=float), t)
    ech = hr + h_conv(np.maximum(VENT_CALME, vent_kmh / 3.6 * PROFIL), t)
    te = t + ir / ech
    r = np.where(np.asarray(pluie_mm) >= 2.5, RP * 0.5, RP)  # poil mouillé sous une vraie pluie
    return TC - (TC - te) / (r + 1 / ech) * (RP + 1 / calme)


def main():
    m = A.lire_tous(str(A.D / "mesures_*.csv.gz")).drop_duplicates(["poste", "utc"]).dropna(subset=["vent_mesure"])
    p = A.lire_tous(str(A.D / "cache" / "prevision_*.csv.gz")).rename(columns=A.NOMS).drop_duplicates(["poste", "utc"])
    d = m.merge(p, on=["poste", "utc"]).dropna(subset=["t_mesure", "t_prevue", "vent", "humidite", "nuages"])
    d = d[d.jour == 0].copy()
    d["sm"] = ressenti(d.t_mesure, d.vent_mesure, d.humidite_mesure.fillna(d.humidite), d.nuages, d.precipitation)
    d["sp"] = ressenti(d.t_prevue, d.vent, d.humidite, d.nuages, d.precipitation)
    d["nuit"] = (d.utc - pd.Timedelta(hours=12)).dt.date
    g = d.groupby(["poste", "nuit"]).agg(tm=("t_mesure", "min"), tp=("t_prevue", "min"), sm=("sm", "min"), sp=("sp", "min"),
                                         nu=("nuages", "mean"), v=("vent", "mean"), pl=("precipitation", "max"), k=("utc", "size"))
    g = g[g.k >= 10]; g["eT"] = g.tm - g.tp; g["eS"] = g.sm - g.sp
    # Nuits avec une vraie pluie (≥ 2,5 mm/h) mises à part : poil mouillé, ressenti très bas et très sensible au vent ;
    # l'app n'affiche alors pas de chiffre et la pluie impose déjà l'imperméable.
    print(f"Nuits avec vraie pluie, mises à part : {(g.pl >= 2.5).sum()} sur {len(g)}")
    g = g[g.pl < 2.5]
    g["type"] = "mi-couverte"
    g.loc[(g.nu < 30) & (g.v < 10), "type"] = "claire et calme"
    g.loc[(g.nu >= 70) | (g.v >= 20), "type"] = "couverte ou ventée"
    print(f"Stations avec vent mesuré : {g.index.get_level_values(0).nunique()}")
    print("| Type de nuit | Nuits | Température ±90 % | Ressenti ±90 % | Ressenti, plancher (part du jour) |")
    for ty, x in list(g.groupby("type")) + [("toutes", g)]:
        jour = (x.eS - x.groupby(level=0).eS.transform("mean")).std()
        print(f"| {ty} | {len(x)} | ±{x.eT.abs().quantile(.9):.1f} °C | ±{x.eS.abs().quantile(.9):.1f} °C | ±{1.645 * jour:.1f} °C |")


if __name__ == "__main__":
    main()
