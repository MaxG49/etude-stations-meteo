"""Étape 3 de l'étude des stations : décrire le terrain autour de chaque station (données IGN).

Pour chaque station étudiée (resultats/stations_etudiees.csv) :
- relief (Géoplateforme IGN, altimétrie RGE ALTI) : altitude sur des cercles de 100 m à 2 km autour de la station,
  d'où la position dans le relief (creux, versant, sommet), la pente, l'orientation, l'encaissement ;
- eau (BD TOPO, cours d'eau et plans d'eau) : distance au plus proche ;
- végétation et bâti (BD TOPO) : part de bois autour, densité de bâtiments ;
- mer (BD TOPO, limite terre-mer) : distance à la côte, jusqu'à 20 km.

Aucun quota Open-Meteo. Sortie : resultats/terrain.csv (une ligne par station), gardée au fur et à mesure.
"""
import json, math, os, re, sys, time, urllib.parse, urllib.request
from pathlib import Path
import pandas as pd

sys.stdout.reconfigure(line_buffering=True)
ICI = Path(__file__).parent
SORTIE = ICI / "resultats"
ALTI = "https://data.geopf.fr/altimetrie/1.0/calcul/alti/rest/elevation.json"
WFS = "https://data.geopf.fr/wfs/ows"
RAYONS = [100, 250, 500, 1000, 2000]  # m
DIRECTIONS = 16


def lire(url, essais=4, brut=False):
    """Réponse JSON (ou texte brut). Un refus du service (réponse qui n'est pas du JSON) n'est pas réessayé."""
    for k in range(essais):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                texte = r.read().decode("utf-8", "replace")
        except Exception as e:
            print(f"    {str(e)[:120]}, nouvel essai"); time.sleep(5 * (k + 1)); continue
        if brut:
            return texte
        try:
            return json.loads(texte)
        except ValueError:
            print(f"    réponse inattendue : {texte[:200]!r}")
            return None
    return None


def decaler(lat, lon, dist, angle):
    """Point à dist mètres dans la direction angle (degrés, 0 = nord)."""
    dlat = dist * math.cos(math.radians(angle)) / 111_320
    dlon = dist * math.sin(math.radians(angle)) / (111_320 * math.cos(math.radians(lat)))
    return lat + dlat, lon + dlon


def altitudes(points):
    """Altitudes IGN d'une liste de (lat, lon), par paquets."""
    out = []
    for k in range(0, len(points), 80):
        lot = points[k:k + 80]
        q = urllib.parse.urlencode({"lon": "|".join(f"{p[1]:.6f}" for p in lot), "lat": "|".join(f"{p[0]:.6f}" for p in lot),
                                    "resource": "ign_rge_alti_wld", "zonly": "true", "delimiter": "|"})
        r = lire(f"{ALTI}?{q}")
        z = (r or {}).get("elevations", [None] * len(lot))
        out += [None if (v is None or v < -1000) else v for v in z]
    return out


def objets(couche, lat, lon, rayon, nombre=False):
    """Objets BD TOPO dans un carré de ±rayon m (GeoJSON), ou leur nombre."""
    la1, lo1 = decaler(lat, lon, rayon, 180)[0], decaler(lat, lon, rayon, 270)[1]
    la2, lo2 = decaler(lat, lon, rayon, 0)[0], decaler(lat, lon, rayon, 90)[1]
    p = {"SERVICE": "WFS", "VERSION": "2.0.0", "REQUEST": "GetFeature", "TYPENAMES": couche,
         "BBOX": f"{la1},{lo1},{la2},{lo2},urn:ogc:def:crs:EPSG::4326", "OUTPUTFORMAT": "application/json", "SRSNAME": "EPSG:4326"}
    if nombre:  # nombre d'objets seulement : réponse XML avec numberMatched="…"
        p["RESULTTYPE"] = "hits"; del p["OUTPUTFORMAT"]
        t = lire(f"{WFS}?{urllib.parse.urlencode(p)}", brut=True)
        n = re.search(r'numberMatched="(\d+)"', t or "")
        return int(n.group(1)) if n else None
    p["COUNT"] = "2000"
    r = lire(f"{WFS}?{urllib.parse.urlencode(p)}")
    return None if r is None else r.get("features", [])


def coords(geom):
    """Tous les sommets d'une géométrie GeoJSON."""
    t, c = geom["type"], geom["coordinates"]
    if t == "Point": return [c]
    if t in ("LineString", "MultiPoint"): return c
    if t in ("Polygon", "MultiLineString"): return [p for anneau in c for p in anneau]
    if t == "MultiPolygon": return [p for poly in c for anneau in poly for p in anneau]
    return []


def lignes_de(geom):
    """Suites de sommets (lignes et contours) d'une géométrie GeoJSON."""
    t, c = geom["type"], geom["coordinates"]
    if t == "Point": return [[c]]
    if t == "MultiPoint": return [[p] for p in c]
    if t == "LineString": return [c]
    if t in ("Polygon", "MultiLineString"): return c
    if t == "MultiPolygon": return [anneau for poly in c for anneau in poly]
    return []


def distance_min(lat, lon, features):
    """Distance (m) au trait le plus proche (segments, coordonnées locales en mètres)."""
    kx = 111_320 * math.cos(math.radians(lat))
    best = None
    for f in features or []:
        if not f.get("geometry"):
            continue
        for ligne in lignes_de(f["geometry"]):
            pts = [((q[0] - lon) * kx, (q[1] - lat) * 111_320) for q in ligne]  # la 3e valeur (altitude) est ignorée
            segs = zip(pts, pts[1:]) if len(pts) > 1 else [(pts[0], pts[0])]
            for (x1, y1), (x2, y2) in segs:
                dx, dy = x2 - x1, y2 - y1
                t = 0 if dx == dy == 0 else max(0, min(1, -(x1 * dx + y1 * dy) / (dx * dx + dy * dy)))
                d = math.hypot(x1 + t * dx, y1 + t * dy)
                best = d if best is None or d < best else best
    return best


def surface(features):
    """Surface approximative (m²) de polygones GeoJSON (formule du lacet, coordonnées locales)."""
    tot = 0.0
    for f in features or []:
        g = f.get("geometry") or {}
        polys = [g["coordinates"]] if g.get("type") == "Polygon" else g.get("coordinates", []) if g.get("type") == "MultiPolygon" else []
        for poly in polys:
            for i, anneau in enumerate(poly):
                lat0 = anneau[0][1]
                xs = [q[0] * 111_320 * math.cos(math.radians(lat0)) for q in anneau]; ys = [q[1] * 111_320 for q in anneau]
                a = abs(sum(xs[j] * ys[j + 1] - xs[j + 1] * ys[j] for j in range(len(xs) - 1))) / 2
                tot += a if i == 0 else -a
    return tot


def decrire(s):
    pts = [(s.lat, s.lon)] + [decaler(s.lat, s.lon, r, a * 360 / DIRECTIONS) for r in RAYONS for a in range(DIRECTIONS)]
    z = altitudes(pts)
    z0 = z[0]
    out = {"poste": s.poste, "alti_ign": z0}
    if z0 is not None:
        k = 1
        for r in RAYONS:
            cercle = [v for v in z[k:k + DIRECTIONS] if v is not None]; k += DIRECTIONS
            if cercle:
                out[f"relatif_{r}m"] = round(z0 - sum(cercle) / len(cercle), 1)  # < 0 : creux ; > 0 : bosse
                out[f"plus_haut_{r}m"] = round(sum(v > z0 + 2 for v in cercle) / len(cercle), 2)  # part des directions plus hautes
                out[f"rebord_{r}m"] = round(max(cercle) - z0, 1)
        c100 = z[1:1 + DIRECTIONS]
        if None not in c100:
            gx = sum(v * math.sin(math.radians(a * 360 / DIRECTIONS)) for a, v in enumerate(c100)) * 2 / DIRECTIONS
            gy = sum(v * math.cos(math.radians(a * 360 / DIRECTIONS)) for a, v in enumerate(c100)) * 2 / DIRECTIONS
            out["pente_%"] = round(100 * math.hypot(gx, gy) / 100, 1)
            out["orientation"] = round((math.degrees(math.atan2(-gx, -gy)) + 360) % 360)  # direction où le terrain descend
    eau = (objets("BDTOPO_V3:troncon_hydrographique", s.lat, s.lon, 2000) or []) + (objets("BDTOPO_V3:plan_d_eau", s.lat, s.lon, 2000) or [])
    out["dist_eau_m"] = distance_min(s.lat, s.lon, eau)
    plan = objets("BDTOPO_V3:plan_d_eau", s.lat, s.lon, 1000)
    out["plans_eau_1km_m2"] = round(surface(plan)) if plan is not None else None
    bois = objets("BDTOPO_V3:zone_de_vegetation", s.lat, s.lon, 500)
    out["vegetation_500m_m2"] = round(surface(bois)) if bois is not None else None
    out["batiments_500m"] = objets("BDTOPO_V3:batiment", s.lat, s.lon, 500, nombre=True)
    mer = objets("BDTOPO_V3:limite_terre_mer", s.lat, s.lon, 20000)
    out["dist_mer_m"] = distance_min(s.lat, s.lon, mer) if mer else None
    return out


def main():
    st = pd.read_csv(SORTIE / "stations_etudiees.csv", dtype={"poste": str})
    fichier = SORTIE / "terrain.csv"
    fait = pd.read_csv(fichier, dtype={"poste": str}) if fichier.exists() else pd.DataFrame(columns=["poste"])
    lignes = fait.to_dict("records")
    a_faire = st[~st.poste.isin(set(fait.poste))].head(int(os.environ.get("MAX_TERRAIN", "100000")))  # calcul de nuit : un nombre limité par nuit
    print(f"== {len(st)} stations, {len(a_faire)} à décrire")
    for i, s in enumerate(a_faire.itertuples(), 1):
        print(f"  {i}/{len(a_faire)} {s.nom}")
        try:
            lignes.append(decrire(s))
        except Exception as e:
            print(f"    erreur : {e}")
        if i % 10 == 0 or i == len(a_faire):
            pd.DataFrame(lignes).to_csv(fichier, index=False)
    t = pd.DataFrame(lignes)
    print(t.describe().T.round(1).to_string())


if __name__ == "__main__":
    main()
