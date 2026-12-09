"""Calcul de nuit, lancé automatiquement par GitHub chaque nuit (voir .github/workflows).

1. Avance l'étape « ecarts » sur la zone de zone.txt, en se limitant à 80 demandes Open-Meteo par nuit
   (10 stations × 1 hiver × 8 variables par demande ≈ 86 « appels » au compteur Open-Meteo, soit ~6 900 appels
   sur les 10 000 gratuits par jour), avec 75 s de pause entre deux demandes (~4 100 appels/h, limite 5 000/h).
   « ecarts » a au plus ECARTS_MAX_MINUTES (100) pour laisser du temps au terrain et à l'analyse.
2. Quand la zone est terminée, ajoute la région suivante à zone.txt (jusqu'à toute la métropole). Depuis le
   5 décembre 2026 : s'il reste du budget et du temps, la région suivante est ajoutée et traitée dans la même nuit
   (les petites régions n'utilisent qu'une partie des 80 demandes).
3. Décrit le terrain des nouvelles stations (terrain.py puis terrain2.py, 60 stations au plus par nuit),
   puis leur distance à la mer (cote.py).
4. Refait l'analyse complète sur toutes les données déjà reçues (analyse.py → resultats/analyse.md et analyse.json).
5. Refait le moteur de correction du minimum de la nuit (correction.py → resultats/correction.json, correction.md
   et correction_historique.csv), appris sur les stations dont tous les hivers sont reçus (depuis le 9 décembre 2026).

Garde-temps (ajouté le 4 décembre 2026) : GitHub coupe le travail à 3 h et tout est alors perdu (rien n'est déposé).
On s'arrête donc de soi-même au bout de LIMITE_MINUTES (150 par défaut) : une étape trop longue est interrompue,
on garde ce qui est déjà fait, l'analyse tourne quand même (15 minutes lui sont réservées) et le reste est repris
la nuit suivante. Si « ecarts » a été interrompue, on ne passe pas à la région suivante.
"""
import os
import signal
import time
import traceback
from pathlib import Path

DEBUT = time.time()
os.environ.setdefault("BUDGET_APPELS", "80")  # demandes Open-Meteo par nuit (35 jusqu'au 4 décembre 2026)
os.environ.setdefault("MAX_TERRAIN", "60")
LIMITE = float(os.environ.get("LIMITE_MINUTES", "150")) * 60
RESERVE_ANALYSE = float(os.environ.get("RESERVE_ANALYSE_MINUTES", "15")) * 60
ECARTS_MAX = float(os.environ.get("ECARTS_MAX_MINUTES", "100")) * 60
PAUSE_OPENMETEO = 75  # secondes entre deux demandes (ecarts.py en prévoit 90 par défaut)
# Depuis le 8 décembre 2026 : 3 essais au plus (attentes de 1 puis 5 min, ~15 min au pire) quand Open-Meteo ne répond pas,
# au lieu de 9 essais sur ~65 min : inutile d'insister sur un serveur saturé, le reste de la nuit tourne quand même.
ATTENTES_OPENMETEO = [60, 300]
# Depuis le 9 décembre 2026 : l'archive Open-Meteo est devenue lente (plusieurs minutes pour un hiver, même pour une seule
# station) ; on laisse 7 min à chaque essai au lieu de 3. Au pire ~27 min avant d'abandonner, sans dépense supplémentaire.
DELAI_OPENMETEO = 420
ICI = Path(__file__).parent

REGIONS = [
    ("Pays de la Loire", "44, 49, 53, 72, 85"), ("Bretagne", "22, 29, 35, 56"), ("Centre-Val de Loire", "18, 28, 36, 37, 41, 45"),
    ("Normandie", "14, 27, 50, 61, 76"), ("Nouvelle-Aquitaine", "16, 17, 19, 23, 24, 33, 40, 47, 64, 79, 86, 87"),
    ("Hauts-de-France", "02, 59, 60, 62, 80"), ("Île-de-France", "75, 77, 78, 91, 92, 93, 94, 95"),
    ("Grand Est", "08, 10, 51, 52, 54, 55, 57, 67, 68, 88"), ("Bourgogne-Franche-Comté", "21, 25, 39, 58, 70, 71, 89, 90"),
    ("Auvergne-Rhône-Alpes", "01, 03, 07, 15, 26, 38, 42, 43, 63, 69, 73, 74"),
    ("Occitanie", "09, 11, 12, 30, 31, 32, 34, 46, 48, 65, 66, 81, 82"),
    ("Provence-Alpes-Côte d'Azur", "04, 05, 06, 13, 83, 84"), ("Corse", "2A, 2B"),
]


class TempsEcoule(BaseException):
    """BaseException (et non Exception) : les « except Exception » des étapes ne peuvent pas l'avaler."""


def _alarme(*_):
    raise TempsEcoule()


def zone_terminee():
    ecarts_md = ICI / "resultats" / "ecarts.md"
    return ecarts_md.exists() and not ecarts_md.read_text(encoding="utf-8").startswith("# Calcul incomplet")


def lire_zone():
    texte = (ICI / "zone.txt").read_text(encoding="utf-8")
    return [x.strip().zfill(2) for x in texte.replace("\n", ",").split(",") if x.strip() and not x.strip().startswith("#")]


def region_suivante():
    """Si la zone actuelle est terminée, ajoute la région suivante à zone.txt. Renvoie True si une région a été ajoutée."""
    if not zone_terminee():
        return False
    zone = ICI / "zone.txt"
    texte = zone.read_text(encoding="utf-8")
    deja = {x.strip().zfill(2) for x in texte.replace("\n", ",").split(",") if x.strip() and not x.strip().startswith("#")}
    for nom, deps in REGIONS:
        liste = [d.strip().zfill(2) for d in deps.split(",")]
        if not set(liste) <= deja:
            zone.write_text(texte.rstrip("\n") + f"\n# {nom}\n{deps}\n", encoding="utf-8")
            print(f"== Zone terminée : ajout de la région {nom}")
            return True
    print("== Toute la métropole est dans la zone.")
    return False


def ecarts_et_regions(reste):
    """« ecarts », puis, tant qu'il reste du budget Open-Meteo et du temps, région suivante dans la même nuit."""
    module = __import__("ecarts")
    module.PAUSE = PAUSE_OPENMETEO
    module.ATTENTES = ATTENTES_OPENMETEO
    module.DELAI = DELAI_OPENMETEO
    fin = time.monotonic() + max(60, min(ECARTS_MAX, reste - 120))
    cache = ICI / "donnees" / "cache"
    nb_lots = lambda: len(list(cache.glob("prevision_*.csv.gz"))) if cache.exists() else 0  # un lot = une demande
    budget = int(os.environ["BUDGET_APPELS"])
    for tour in range(len(REGIONS)):
        avant = nb_lots()
        module.inv.DEPARTEMENTS = lire_zone()
        module.BUDGET_APPELS = budget
        module.BUDGET = fin - module.DEBUT  # arrêt propre de « ecarts » (« Calcul incomplet », reprise la nuit suivante)
        module.main()
        budget -= nb_lots() - avant
        print(f"== Demandes Open-Meteo restantes cette nuit : {budget}")
        if not zone_terminee() or budget < 10 or time.monotonic() > fin - 20 * 60:
            return
        if not region_suivante():
            return
        print("== Il reste du budget et du temps : on enchaîne avec la région suivante")


signal.signal(signal.SIGALRM, _alarme)
ecarts_coupe = False
for etape in ("ecarts", "region", "terrain", "terrain2", "cote", "analyse", "correction"):
    ecoule = time.time() - DEBUT
    print(f"\n######## {etape} (après {ecoule / 60:.0f} min)")
    if etape == "region":
        if ecarts_coupe:
            print("== « ecarts » interrompue faute de temps : on garde la même zone cette nuit")
        else:
            try:
                region_suivante()
            except Exception:
                traceback.print_exc()
        continue
    reste = LIMITE - ecoule - (0 if etape in ("analyse", "correction") else RESERVE_ANALYSE)
    if reste < 60:
        print(f"== plus assez de temps : étape {etape} remise à la nuit prochaine")
        continue
    signal.alarm(int(reste))
    try:
        if etape == "ecarts":
            ecarts_et_regions(reste)
        else:
            __import__(etape).main()
    except TempsEcoule:
        print(f"== temps écoulé pendant {etape} : on garde ce qui est déjà fait, la suite reprendra la nuit prochaine")
        ecarts_coupe = ecarts_coupe or etape == "ecarts"
    except Exception:
        traceback.print_exc()
    finally:
        signal.alarm(0)
print(f"\n== Calcul de nuit terminé en {(time.time() - DEBUT) / 60:.0f} min")
