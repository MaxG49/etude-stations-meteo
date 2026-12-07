"""Erreur de la prévision sur le RESSENTI au minimum de la nuit (lancé à la main ; pas dans le calcul de nuit, aucun appel Open-Meteo).

Méthode : température opérative standard (Campbell et Norman, An Introduction to Environmental Biophysics, 1998) :
  Tes = Tc - (Tc - Te) * (r_poil + r_calme) / (r_poil + r_vent),   Te = Tair + R_IR / (h_r + h_c)
Réglages : corps 38 °C ; poil d'hiver 0,5 m²·K/W ; tronc = cylindre de 60 cm (convection de Hilpert) ; émissivité du poil 0,95 ;
ciel de Brutsaert corrigé par les nuages (forme linéaire supposée) ; vent à 10 m × 0,67, au moins 0,5 m/s ; nuit : pas de soleil.
Mesuré = température, vent et humidité de la station ; prévu = ceux d'Open-Meteo ; nuages prévus des deux côtés (non mesurés).
"""
import numpy as np, pandas as pd
import analyse as A

SIG, EPS, TC, RP, D, K, NU = 5.67e-8, 0.95, 38.0, 0.5, 0.6, 0.026, 1.5e-5


def h_conv(u):
    re = u * D / NU
    c = np.where(re < 4000, 0.683, 0.193); m = np.where(re < 4000, 0.466, 0.618)
    return c * re ** m * 0.71 ** (1 / 3) * K / D


def ressenti(t, vent_kmh, humidite, nuages):
    tk = t + 273.15
    ea = 6.112 * np.exp(17.62 * t / (243.12 + t)) * np.clip(humidite, 1, 100) / 100
    clair = 1.24 * (ea / tk) ** (1 / 7)
    ciel = clair + (1 - clair) * np.clip(nuages, 0, 100) / 100
    hr = 4 * EPS * SIG * tk ** 3
    r_ir = 0.5 * EPS * SIG * tk ** 4 * (ciel - 1)  # moitié ciel, moitié sol (à la température de l'air)
    u = np.maximum(vent_kmh / 3.6 * 0.67, 0.5)
    hv, hc0 = h_conv(u), h_conv(np.full_like(u, 0.5))
    te = t + r_ir / (hr + hv)
    return TC - (TC - te) * (RP + 1 / (hr + hc0)) / (RP + 1 / (hr + hv))


def main():
    m = A.lire_tous(str(A.D / "mesures_*.csv.gz")).drop_duplicates(["poste", "utc"]).dropna(subset=["vent_mesure"])
    p = A.lire_tous(str(A.D / "cache" / "prevision_*.csv.gz")).rename(columns=A.NOMS).drop_duplicates(["poste", "utc"])
    d = m.merge(p, on=["poste", "utc"]).dropna(subset=["t_mesure", "t_prevue", "vent", "humidite", "nuages"])
    d = d[d.jour == 0].copy()
    d["sm"] = ressenti(d.t_mesure, d.vent_mesure, d.humidite_mesure.fillna(d.humidite), d.nuages)
    d["sp"] = ressenti(d.t_prevue, d.vent, d.humidite, d.nuages)
    d["nuit"] = (d.utc - pd.Timedelta(hours=12)).dt.date
    g = d.groupby(["poste", "nuit"]).agg(tm=("t_mesure", "min"), tp=("t_prevue", "min"), sm=("sm", "min"), sp=("sp", "min"),
                                         nu=("nuages", "mean"), v=("vent", "mean"), k=("utc", "size"))
    g = g[g.k >= 10]; g["eT"] = g.tm - g.tp; g["eS"] = g.sm - g.sp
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
