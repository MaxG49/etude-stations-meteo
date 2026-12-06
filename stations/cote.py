"""Étape 3 ter : distance de chaque station à la mer, en km, pour l'analyse.

terrain.py calcule déjà cette distance (colonne dist_mer_m de resultats/terrain.csv), mais ne cherche la côte
qu'à 20 km : au-delà, la case est vide. Une case vide veut donc dire « pas de mer à moins de 20 km » : on la
remplace par 25 km au lieu d'écarter la station (sinon seules les stations côtières étaient testées).
Aucun appel réseau. Sortie : resultats/cote.csv (poste, mer_km), lue par analyse.py.
"""
from pathlib import Path
import pandas as pd

R = Path(__file__).parent / "resultats"


def main():
    t = pd.read_csv(R / "terrain.csv", dtype={"poste": str})
    if "dist_mer_m" not in t:
        print("== terrain.csv n'a pas de colonne dist_mer_m : rien à faire")
        return
    c = t[["poste", "dist_mer_m"]].drop_duplicates("poste").copy()
    c["mer_km"] = (c.dist_mer_m / 1000).fillna(25).clip(upper=25).round(2)
    c[["poste", "mer_km"]].to_csv(R / "cote.csv", index=False)
    print(f"== distance à la mer pour {len(c)} stations (dont {int(c.dist_mer_m.isna().sum())} à plus de 20 km)")


if __name__ == "__main__":
    main()
