"""Étape 3 ter : distance de chaque station à la mer, en km, pour l'analyse.

terrain.py calcule déjà cette distance (colonne dist_mer_m de resultats/terrain.csv) : on la reprend telle quelle,
sans aucun appel réseau (ni IGN, ni Open-Meteo). Sortie : resultats/cote.csv (poste, mer_km), lue par analyse.py.
"""
from pathlib import Path
import pandas as pd

R = Path(__file__).parent / "resultats"


def main():
    t = pd.read_csv(R / "terrain.csv", dtype={"poste": str})
    if "dist_mer_m" not in t:
        print("== terrain.csv n'a pas de colonne dist_mer_m : rien à faire")
        return
    c = t[["poste", "dist_mer_m"]].dropna().drop_duplicates("poste")
    c["mer_km"] = (c.dist_mer_m / 1000).round(2)
    c[["poste", "mer_km"]].to_csv(R / "cote.csv", index=False)
    print(f"== distance à la mer reprise pour {len(c)} stations")


if __name__ == "__main__":
    main()
