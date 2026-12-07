# Fiabilité de la prévision — minimum de la nuit, en hiver

Mis à jour le 7 décembre 2026, à partir de 549 stations (Pays de la Loire, Bretagne, Centre-Val de Loire, Normandie, Nouvelle-Aquitaine en partie, dont 30 stations des Pyrénées-Atlantiques), hivers 2023-2026. Terrain connu pour 537 d'entre elles.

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

## Ressenti (première estimation, 7 décembre 2026)

Calculé sur les 212 stations qui mesurent le vent : on compare le ressenti calculé avec la température et le vent mesurés au ressenti calculé avec la température et le vent prévus, puis on prend le minimum de la nuit.

| Type de nuit | Température (rappel, ces stations) | Ressenti, prévision brute |
|---|---|---|
| claire et calme | ±2.3 °C | ±3.9 °C (estimé) |
| mi-couverte | ±1.7 °C | ±3.6 °C (estimé) |
| couverte ou ventée | ±1.2 °C | ±3.4 °C (estimé) |
| toutes | ±1.4 °C | ±3.5 °C (estimé) |

- Hypothèse : température opérative standard de la forme Tes = Tb − (1 + 0,26 √u)(Tb − T), Tb = 38 °C, u = vent en m/s. La formule exacte reste à confirmer ; les chiffres bougeront avec elle.
- Le vent prévu est en moyenne un peu plus fort que le vent mesuré (−1 km/h ; 9 fois sur 10 à moins de 3 à 5 km/h). L'erreur sur le vent double à peu près l'erreur sur le ressenti.
- Le vent mesuré par une station (mât dégagé, 10 m) n'est pas celui d'un cheval dans un pré abrité : c'est une limite de plus.

## Limites

- Les stations Météo-France servent au modèle de prévision pour se recaler : loin d'une station, l'erreur est probablement plus grande.
- Les prévisions archivées sont les premières heures de chaque prévision ; une prévision faite la veille est un peu moins juste.
- Montagne : dans les Pyrénées, les fonds de vallée profonds sont PLUS CHAUDS que prévu (au lieu de plus froids en plaine) et les sommets beaucoup plus chauds (inversion) ; la correction de plaine ne s'y applique pas. Méditerranée et Est pas encore étudiés.
