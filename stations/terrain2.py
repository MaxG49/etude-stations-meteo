"""Étape 3 bis : compléments sur le terrain (eau et sol), pour séparer l'effet de l'eau de celui du relief.

Pour chaque station étudiée :
- eau (BD TOPO + altimétrie IGN) : distance au cours d'eau le plus proche, sa nature, et surtout la HAUTEUR
  DE LA STATION AU-DESSUS DE CE COURS D'EAU (un pré en fond de vallée au bord de l'eau et un pré à 300 m de l'eau
  mais 30 m plus haut ne sont pas dans la même situation) ; surface d'eau (étangs, lacs) dans 1 km, découpée au cercle ;
- végétation (BD TOPO, zones de végétation) : part de forêt, de lande et de haies dans 500 m et 1 km, découpée au cercle ;
- sol (SoilGrids, ISRIC) : part de sable, d'argile et de carbone en surface (les sols sableux perdent vite leur chaleur la nuit).

Aucun quota Open-Meteo. Sortie : resultats/terrain2.csv, gardée au fur et à mesure (une relance reprend).
"""
import json, math, os, re, subprocess, sys, time, urllib.parse, urllib.request
from pathlib import Path

subprocess.run([sys.executable, "-m", "pip", "install", "-q", "shapely"], check=False)
import pandas as pd
from shapely.geometry import Point, shape
from shapely.ops import transform

sys.stdout.reconfigure(line_buffering=True)
ICI = Path(__file__).parent
SORTIE = ICI / "resultats"
ALTI = "https://data.geopf.fr/altimetrie/1.0/calcul/alti/rest/elevation.json"
WFS = "https://data.geopf.fr/wfs/ows"
SOILGRIDS = "https://rest.isric.org/soilgrids/v2.0/properties/query"


def lire(url, essais=4, attente=5):
    for k in range(essais):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                texte = r.read().decode("utf-8", "replace")
            return json.loads(texte)
        except ValueError:
            print(f"    réponse inattendue : {texte[:150]!r}"); return None
        except Exception as e:
            print(f"    {str(e)[:120]}, nouvel essai"); time.sleep(attente * (k + 1))
    return None


def metres(lat0, lon0):
    """Passage lon/lat → mètres locaux autour de la station (suffisant à quelques km)."""
    kx = 111_320 * math.cos(math.radians(lat0))
    return lambda x, y, z=None: ((x - lon0) * kx, (y - lat0) * 111_320)


def objets(couche, lat, lon, rayon):
    dlat, dlon = rayon / 111_320, rayon / (111_320 * math.cos(math.radians(lat)))
    p = {"SERVICE": "WFS", "VERSION": "2.0.0", "REQUEST": "GetFeature", "TYPENAMES": couche, "COUNT": "3000",
         "BBOX": f"{lat - dlat},{lon - dlon},{lat + dlat},{lon + dlon},urn:ogc:def:crs:EPSG::4326",
         "OUTPUTFORMAT": "application/json", "SRSNAME": "EPSG:4326"}
    r = lire(f"{WFS}?{urllib.parse.urlencode(p)}")
    return None if r is None else r.get("features", [])


def altitude(lat, lon):
    q = urllib.parse.urlencode({"lon": f"{lon:.6f}", "lat": f"{lat:.6f}", "resource": "ign_rge_alti_wld", "zonly": "true"})
    r = lire(f"{ALTI}?{q}")
    z = (r or {}).get("elevations", [None])[0]
    return None if z is None or z < -1000 else z


def eau(s, out):
    vers_m = metres(s.lat, s.lon)
    inv = lambda x, y, z=None: (s.lon + x / (111_320 * math.cos(math.radians(s.lat))), s.lat + y / 111_320)
    ici = Point(0, 0)
    cours = objets("BDTOPO_V3:troncon_hydrographique", s.lat, s.lon, 3000)
    if cours is None:
        return
    meilleur = None
    for f in cours:
        if not f.get("geometry"):
            continue
        g = transform(vers_m, shape(f["geometry"]))
        d = g.distance(ici)
        if meilleur is None or d < meilleur[0]:
            meilleur = (d, g, f.get("properties", {}))
    if meilleur:
        d, g, props = meilleur
        out["eau_dist_m"] = round(d)
        out["eau_nature"] = props.get("nature")
        out["eau_largeur"] = props.get("largeur") or props.get("classe_de_largeur")
        proche = g.interpolate(g.project(ici))  # point du cours d'eau le plus proche
        lon_e, lat_e = inv(proche.x, proche.y)
        z_e, z_s = altitude(lat_e, lon_e), altitude(s.lat, s.lon)
        if z_e is not None and z_s is not None:
            out["hauteur_sur_eau_m"] = round(z_s - z_e, 1)
    plans = objets("BDTOPO_V3:plan_d_eau", s.lat, s.lon, 1000)
    if plans is not None:
        cercle = ici.buffer(1000)
        out["plans_eau_1km_%"] = round(100 * sum(transform(vers_m, shape(f["geometry"])).intersection(cercle).area
                                               for f in plans if f.get("geometry")) / cercle.area, 2)


def vegetation(s, out):
    vers_m = metres(s.lat, s.lon)
    zones = objets("BDTOPO_V3:zone_de_vegetation", s.lat, s.lon, 1000)
    if zones is None:
        return
    for rayon in (500, 1000):
        cercle = Point(0, 0).buffer(rayon)
        parts = {}
        for f in zones:
            if not f.get("geometry"):
                continue
            nature = (f.get("properties", {}).get("nature") or "autre").lower()
            cle = "foret" if ("forêt" in nature or "bois" in nature or "peupleraie" in nature) else \
                  "lande" if "lande" in nature else "haie" if "haie" in nature else "autre_veg"
            a = transform(vers_m, shape(f["geometry"])).intersection(cercle).area
            parts[cle] = parts.get(cle, 0) + a
        for cle in ("foret", "lande", "haie", "autre_veg"):
            out[f"{cle}_{rayon}m_%"] = round(100 * parts.get(cle, 0) / cercle.area, 1)


def sol(s, out):
    q = urllib.parse.urlencode([("lon", f"{s.lon:.5f}"), ("lat", f"{s.lat:.5f}"), ("property", "sand"), ("property", "clay"),
                                ("property", "soc"), ("depth", "0-5cm"), ("depth", "5-15cm"), ("value", "mean")])
    r = lire(f"{SOILGRIDS}?{q}", attente=20)
    time.sleep(13)  # SoilGrids : environ 5 demandes par minute au plus
    for couche in (r or {}).get("properties", {}).get("layers", []):
        f = couche.get("unit_measure", {}).get("d_factor", 1) or 1
        for p in couche.get("depths", []):
            v = p.get("values", {}).get("mean")
            if v is not None:
                out[f"{couche['name']}_{p['label']}"] = round(v / f, 1)  # sable, argile : % ; carbone : g/kg


def main():
    st = pd.read_csv(SORTIE / "stations_etudiees.csv", dtype={"poste": str})
    fichier = SORTIE / "terrain2.csv"
    fait = pd.read_csv(fichier, dtype={"poste": str}) if fichier.exists() else pd.DataFrame(columns=["poste"])
    lignes = fait.to_dict("records")
    a_faire = st[~st.poste.isin(set(fait.poste))].head(int(os.environ.get("MAX_TERRAIN", "100000")))  # calcul de nuit : un nombre limité par nuit
    print(f"== {len(st)} stations, {len(a_faire)} à compléter (environ 20 s par station)")
    for i, s in enumerate(a_faire.itertuples(), 1):
        print(f"  {i}/{len(a_faire)} {s.nom}")
        out = {"poste": s.poste}
        for etape in (eau, vegetation, sol):
            try:
                etape(s, out)
            except Exception as e:
                print(f"    {etape.__name__} : erreur {e}")
        lignes.append(out)
        if i % 10 == 0 or i == len(a_faire):
            pd.DataFrame(lignes).to_csv(fichier, index=False)
    print(pd.DataFrame(lignes).describe().T.round(1).to_string())


if __name__ == "__main__":
    main()
