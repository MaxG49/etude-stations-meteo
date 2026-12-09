# Fiabilité de la prévision — minimum de la nuit, en hiver

Mis à jour le 8 décembre 2026, à partir de 549 stations (Pays de la Loire, Bretagne, Centre-Val de Loire, Normandie, Nouvelle-Aquitaine en partie, dont 30 stations des Pyrénées-Atlantiques), hivers 2023-2026. Terrain connu pour 537 d'entre elles.

« ±x °C » veut dire : 9 fois sur 10, la vraie température minimale tombe à moins de x °C de la prévision.

## Température réelle

| Type de nuit | Prévision brute | Avec la meilleure correction validée | Au mieux avec un étalonnage sur place |
|---|---|---|---|
| claire et calme | ±2.4 °C (mesuré) | ±2.0 °C (estimé ; correction relief + « plus haut à 1 km » + forêt) ; ±1.9 °C hors montagne | ±1.5 °C (estimé) |
| mi-couverte | ±1.8 °C (mesuré) | ±1.7 °C (estimé ; relief + « plus haut à 1 km » + eau + sol + forêt) | ±1.5 °C (estimé) |
| couverte ou ventée | ±1.3 °C (mesuré) | pas calculé (presque rien à gagner : l'erreur vient du jour, pas du lieu) | ±1.2 °C (estimé) |
| toutes | ±1.5 °C (mesuré) | — | — |

Comment l'estimé est obtenu : erreur qui change d'un jour à l'autre (écart type « au sein d'une station ») combinée à l'erreur du lieu qui reste après correction (validée en mettant chaque département de côté), × 1,645.

Ce que ça veut dire : la correction par le terrain retire environ un quart de l'erreur propre au lieu (25 % par nuit claire et calme, 30 % par nuit mi-couverte) ; mais l'erreur qui change d'un jour à l'autre (≈ 0,9 °C d'écart type) reste la plus grosse et ne se corrige pas par le terrain.

## Correction validée (9 décembre 2026, moteur resultats/correction.md)

Apprise et vérifiée sur les 4 régions complètes (337 stations, 3 hivers), en mettant de côté chaque département puis chaque région entière. Tout est mesuré, rien n'est estimé :

| Type de nuit | Prévision brute | Corrigée | Au mieux avec un étalonnage sur place |
|---|---|---|---|
| claire et calme | ±2.2 °C | ±1.8 °C | ±1.4 °C |
| mi-couverte | ±1.7 °C | ±1.6 °C | ±1.4 °C |
| couverte ou ventée | ±1.2 °C | ±1.2 °C | ±1.1 °C |
| toutes | ±1.4 °C | ±1.3 °C | ±1.2 °C |

Le tableau ci-dessus (549 stations, avec la Nouvelle-Aquitaine et les Pyrénées) reste l'état brut le plus large ; ce tableau-ci fait foi pour la correction. Son évolution jour après jour : resultats/correction_historique.csv.

## Ressenti (8 décembre 2026, calcul de référence repris à l'identique)

Méthode : température opérative standard (Campbell et Norman, 1998), avec tous les réglages du calcul de référence : corps 38 °C ; poil d'hiver 0,5 m²·K/W (moitié sous une vraie pluie) ; tronc = cylindre de 60 cm, convection de Hilpert ; émissivité du poil 0,95 ; ciel de Brutsaert × (1 − 0,84 c) + 0,84 c ; vent ramené de 10 m à 1,5 m sur prairie (≈ ×0,67, au moins 0,5 m/s). La nuit, pas de soleil. Calcul : stations/ressenti.py.

Contrôle (nuit calme à 2 °C) : 0,9 °C ressentis par ciel couvert, −1,3 °C à moitié couvert, −3,6 °C par ciel clair, conforme aux ordres de grandeur de référence (vers 0, −2, −3,5 à −4 °C).

Sur les 212 stations qui mesurent le vent, on compare le ressenti calculé avec la température, le vent et l'humidité mesurés à celui calculé avec les valeurs prévues, puis on prend le minimum de la nuit. Les nuits de vraie pluie (≥ 2,5 mm/h, 7 % des nuits) sont mises à part : poil mouillé, ressenti très bas et très sensible au vent, mais la pluie impose déjà l'imperméable.

| Type de nuit | Température (ces stations) | Ressenti, prévision brute | Ressenti, au mieux avec un étalonnage sur place |
|---|---|---|---|
| claire et calme | ±2.3 °C | ±2.4 °C (mesuré) | ±1.7 °C (estimé) |
| mi-couverte | ±1.7 °C | ±1.9 °C (mesuré) | ±1.6 °C (estimé) |
| couverte ou ventée | ±1.2 °C | ±1.4 °C (mesuré) | ±1.3 °C (estimé) |
| toutes (hors vraie pluie) | ±1.4 °C | ±1.6 °C (mesuré) | ±1.5 °C (estimé) |

- L'erreur sur le ressenti n'est qu'un peu plus grande que l'erreur sur la température : la nuit, à travers un poil d'hiver sec, une erreur sur le vent change peu le ressenti. (L'estimation du 7 décembre au matin, ±3,5 °C, reposait sur une formule simplifiée : remplacée.)
- Le vent prévu est en moyenne un peu plus fort que le vent mesuré (−1 km/h ; 9 fois sur 10 à moins de 3 à 5 km/h).
- Pas encore pris en compte : l'erreur sur les nuages et sur la pluie (aucune station ne les mesure ici : valeurs prévues des deux côtés), le soleil (journée), les abris du pré. Le vent mesuré par une station (mât dégagé, 10 m) n'est pas celui d'un pré abrité.
- La correction par le terrain (relief, forêt) s'applique aussi au ressenti puisqu'elle corrige la température ; pas encore chiffré.

## Limites

- Les stations Météo-France servent au modèle de prévision pour se recaler : loin d'une station, l'erreur est probablement plus grande.
- Les prévisions archivées sont les premières heures de chaque prévision ; une prévision faite la veille est un peu moins juste.
- Montagne : dans les Pyrénées, les fonds de vallée profonds sont PLUS CHAUDS que prévu (au lieu de plus froids en plaine) et les sommets beaucoup plus chauds (inversion) ; la correction de plaine ne s'y applique pas. Méditerranée et Est pas encore étudiés.
