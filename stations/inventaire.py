"""Étape 1 de l'étude des stations : inventaire des stations météo des Pays de la Loire.

Télécharge les relevés horaires Météo-France (data.gouv.fr, stations principales et
complémentaires) des départements choisis, et dit pour chaque station ce qu'elle mesure
sur les hivers étudiés (novembre à mars). Rien n'est gardé des relevés eux-mêmes :
seulement l'inventaire (resultats/inventaire.csv) et un résumé lisible (resultats/inventaire.md).
"""
import gzip, io, json, re, sys, time, urllib.request
from pathlib import Path
import pandas as pd

DEPARTEMENTS = ["44", "49", "53", "72", "85"]  # Pays de la Loire
HIVERS = [(2023, 2024), (2024, 2025), (2025, 2026)]  # novembre de la 1re année à mars de la 2de
JEUX = {
    "principales": "donnees-climatologiques-de-base-horaires",
    "complementaires": "donnees-climatologiques-de-base-horaires-stations-complementaires",
}
# Ce qui nous intéresse dans les relevés (noms de colonnes Météo-France)
MESURES = {"T": "température", "FF": "vent moyen", "FXI": "rafales", "U": "humidité",
           "N": "nébulosité", "GLO": "rayonnement", "RR1": "pluie"}
SORTIE = Path(__file__).parent / "resultats"


def lire_json(url, essais=4):
    for k in range(essais):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                return json.load(r)
        except Exception as e:
            if k == essais - 1:
                raise
            print(f"  nouvel essai ({e})"); time.sleep(5 * (k + 1))


def ressources(slug):
    """Toutes les ressources d'un jeu de données data.gouv.fr (titre, url)."""
    jeu = lire_json(f"https://www.data.gouv.fr/api/1/datasets/{slug}/")
    res, page = [], 1
    while True:
        d = lire_json(f"https://www.data.gouv.fr/api/2/datasets/{jeu['id']}/resources/?page={page}&page_size=100")
        res += [(r["title"], r["url"]) for r in d["data"]]
        if not d.get("next_page"):
            return res
        page += 1


def fichiers_utiles(liste, dep):
    """Fichiers du département dont la période recouvre les hivers étudiés."""
    debut, fin = HIVERS[0][0], HIVERS[-1][1]
    out = []
    for titre, url in liste:
        if not re.search(rf"departement_{dep}(?!\d)", titre):
            continue
        p = re.search(r"(\d{4})-(\d{4})", titre)
        if p and (int(p.group(2)) < debut or int(p.group(1)) > fin):
            continue
        out.append((titre, url))
    return out


def telecharger(url):
    for k in range(4):
        try:
            with urllib.request.urlopen(url, timeout=300) as r:
                brut = r.read()
            break
        except Exception as e:
            if k == 3:
                raise
            print(f"  nouvel essai ({e})"); time.sleep(10 * (k + 1))
    if brut[:2] == b"\x1f\x8b":
        brut = gzip.decompress(brut)
    return pd.read_csv(io.BytesIO(brut), sep=";", dtype=str, low_memory=False)


def dans_un_hiver(dates):
    m, a = dates.dt.month, dates.dt.year
    masque = pd.Series(False, index=dates.index)
    for a1, a2 in HIVERS:
        masque |= ((a == a1) & (m >= 11)) | ((a == a2) & (m <= 3))
    return masque


def main():
    SORTIE.mkdir(exist_ok=True)
    heures_hiver = sum(len(pd.date_range(f"{a1}-11-01", f"{a2}-04-01", freq="h", inclusive="left")) for a1, a2 in HIVERS)
    lignes = []
    for jeu, slug in JEUX.items():
        print(f"== Stations {jeu}")
        liste = ressources(slug)
        print(f"  {len(liste)} fichiers dans le jeu de données")
        for dep in DEPARTEMENTS:
            for titre, url in fichiers_utiles(liste, dep):
                print(f"  {titre}")
                d = telecharger(url)
                d["date"] = pd.to_datetime(d["AAAAMMJJHH"], format="%Y%m%d%H", errors="coerce")
                d = d[dans_un_hiver(d["date"])]
                if d.empty:
                    continue
                for poste, g in d.groupby("NUM_POSTE"):
                    ligne = {
                        "jeu": jeu, "departement": dep, "poste": poste,
                        "nom": g["NOM_USUEL"].iloc[0],
                        "lat": float(str(g["LAT"].iloc[0]).replace(",", ".")),
                        "lon": float(str(g["LON"].iloc[0]).replace(",", ".")),
                        "alti": g["ALTI"].iloc[0],
                        "premiere": g["date"].min(), "derniere": g["date"].max(),
                    }
                    for col in MESURES:
                        ligne[col] = g[col].notna().sum() if col in g else 0
                    lignes.append(ligne)
    inv = pd.DataFrame(lignes)
    if inv.empty:
        sys.exit("Aucune station trouvée : vérifier les noms de fichiers sur data.gouv.fr")
    # Une station peut apparaître dans deux fichiers de période : on additionne.
    agg = {c: "sum" for c in MESURES} | {k: "first" for k in ["jeu", "departement", "nom", "lat", "lon", "alti"]} | {"premiere": "min", "derniere": "max"}
    inv = inv.groupby("poste", as_index=False).agg(agg)
    for col in MESURES:
        inv[f"{col}_%"] = (100 * inv[col] / heures_hiver).round(0).astype(int)
    inv = inv.sort_values(["departement", "nom"])
    inv.to_csv(SORTIE / "inventaire.csv", index=False)

    ok = inv[inv["T_%"] >= 80]
    complet = ok[(ok["FF_%"] >= 80) & (ok["U_%"] >= 80)]
    md = [f"# Inventaire des stations — Pays de la Loire, hivers {HIVERS[0][0]}-{HIVERS[-1][1]}", "",
          f"Hivers étudiés : novembre à mars, {len(HIVERS)} hivers ({heures_hiver} heures).", "",
          f"- Stations trouvées : **{len(inv)}**",
          f"- Avec la température au moins 80 % du temps : **{len(ok)}**",
          f"- Avec en plus le vent et l'humidité au moins 80 % du temps : **{len(complet)}**",
          f"- Avec la nébulosité : {int((ok['N_%'] >= 50).sum())} ; avec le rayonnement : {int((ok['GLO_%'] >= 50).sum())}", "",
          "| Département | Stations | Température ≥ 80 % | + vent et humidité |", "|---|---|---|---|"]
    for dep in DEPARTEMENTS:
        md.append(f"| {dep} | {(inv.departement == dep).sum()} | {(ok.departement == dep).sum()} | {(complet.departement == dep).sum()} |")
    md += ["", "Détail station par station : inventaire.csv (pourcentage d'heures mesurées pour chaque grandeur)."]
    (SORTIE / "inventaire.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
