# Étude des stations — point d'avancement

- Stations avec au moins un hiver complet : **1343** sur 1343 retenues ; heures comparées : **12 851 135**
- Période : 01/11/2023 → 31/03/2026

## 1. Situations courantes (≈ 95 % des heures d'hiver)

| Situation | Part | Écart moyen | Lieux : 10 % les plus froids → 10 % les plus chauds |
|---|---|---|---|
| nuit · couvert · calme · sec | 18.1 % | +0.1 °C | -0.5 → +0.7 °C |
| nuit · couvert · vent modéré · sec | 17.7 % | +0.2 °C | -0.2 → +0.4 °C |
| jour · couvert · vent modéré · sec | 14.0 % | +0.1 °C | -0.1 → +0.3 °C |
| jour · couvert · calme · sec | 10.2 % | +0.1 °C | -0.2 → +0.4 °C |
| nuit · clair · calme · sec | 7.4 % | -0.2 °C | -1.3 → +1.1 °C |
| nuit · clair · vent modéré · sec | 4.4 % | +0.2 °C | -0.5 → +0.6 °C |
| jour · clair · calme · sec | 4.0 % | +0.1 °C | -0.3 → +0.7 °C |
| jour · clair · vent modéré · sec | 3.6 % | +0.3 °C | -0.0 → +0.5 °C |
| nuit · couvert · vent fort · sec | 3.3 % | +0.1 °C | -0.1 → +0.3 °C |
| jour · couvert · vent fort · sec | 2.9 % | +0.1 °C | -0.1 → +0.3 °C |
| nuit · couvert · vent modéré · pluie | 2.1 % | -0.1 °C | -0.3 → +0.1 °C |
| nuit · mi-couvert · calme · sec | 1.8 % | +0.0 °C | -0.8 → +0.9 °C |
| jour · couvert · vent modéré · pluie | 1.6 % | -0.1 °C | -0.4 → +0.1 °C |
| jour · mi-couvert · vent modéré · sec | 1.4 % | +0.2 °C | -0.1 → +0.4 °C |
| nuit · mi-couvert · vent modéré · sec | 1.4 % | +0.2 °C | -0.2 → +0.5 °C |
| nuit · couvert · vent fort · pluie | 1.0 % | -0.1 °C | -0.4 → +0.1 °C |
| jour · mi-couvert · calme · sec | 1.0 % | +0.1 °C | -0.2 → +0.6 °C |

Situations rares écartées (4.0 % des heures) : nuit · couvert · calme · pluie, jour · couvert · vent fort · pluie, jour · couvert · calme · pluie, jour · clair · vent fort · sec, nuit · clair · vent fort · sec, jour · mi-couvert · vent fort · sec, nuit · mi-couvert · vent fort · sec, nuit · mi-couvert · vent modéré · pluie, jour · mi-couvert · vent modéré · pluie, nuit · mi-couvert · vent fort · pluie, jour · mi-couvert · vent fort · pluie, nuit · clair · vent modéré · pluie…

## 2. Minimum de la nuit (valeur qui décide du conseil la nuit)

| Type de nuit | Nuits | Écart moyen | Erreur 9 fois sur 10 | Part propre au lieu (écart type entre stations) | Part du jour (écart type au sein d'une station) |
|---|---|---|---|---|---|
| claire et calme | 41018 | -0.65 °C | ±3.0 °C | 1.33 °C | 1.13 °C |
| mi-couverte | 114359 | -0.19 °C | ±2.1 °C | 0.86 °C | 1.06 °C |
| couverte ou ventée | 376577 | -0.00 °C | ±1.5 °C | 0.43 °C | 0.85 °C |

Toutes nuits : erreur 9 fois sur 10 ±1.8 °C.

## 3. Ce qui explique l'écart propre au lieu (nuits « claire et calme »)

Stations avec au moins 10 nuits de ce type : 1264. Chaque combinaison est vérifiée deux fois : en laissant chaque station de côté à tour de rôle, puis chaque département entier (plus sévère, c'est ce chiffre qui décide).

| Facteurs | Stations | Erreur sans correction | Avec (station de côté) | Avec (département de côté) | Gain (département) |
|---|---|---|---|---|---|
| relief | 1264 | 1.30 °C | 1.05 °C | 1.05 °C | 19 % |
| relief, haut1km | 1264 | 1.30 °C | 1.03 °C | 1.03 °C | 20 % |
| relief, pres_eau | 1264 | 1.30 °C | 1.05 °C | 1.06 °C | 19 % |
| relief, hauteur_eau | 1254 | 1.30 °C | 1.04 °C | 1.04 °C | 20 % |
| relief, sable | 1073 | 1.32 °C | 1.06 °C | 1.07 °C | 19 % |
| relief, foret | 1264 | 1.30 °C | 1.05 °C | 1.05 °C | 19 % |
| relief, haut1km, foret | 1264 | 1.30 °C | 1.03 °C | 1.03 °C | 21 % |
| relief, lande | 1264 | 1.30 °C | 1.05 °C | 1.06 °C | 19 % |
| relief, mer | 1264 | 1.30 °C | 1.05 °C | 1.05 °C | 19 % |
| relief, cote | 1264 | 1.30 °C | 1.05 °C | 1.05 °C | 19 % |
| relief, foret, mer | 1264 | 1.30 °C | 1.05 °C | 1.05 °C | 19 % |
| relief, hauteur_eau, sable, foret | 1066 | 1.32 °C | 1.04 °C | 1.04 °C | 21 % |
| relief, haut1km, hauteur_eau, sable, foret | 1066 | 1.32 °C | 1.02 °C | 1.03 °C | 22 % |
| relief, hauteur_eau, sable, foret, lande | 1066 | 1.32 °C | 1.03 °C | 1.04 °C | 21 % |

Meilleure combinaison (département de côté) : **relief, haut1km, hauteur_eau, sable, foret** (coefficients : constante -0.249, relief +0.019, haut1km -0.954, hauteur_eau +0.013, sable +0.004, foret -0.006).

Stations les moins bien expliquées : FECLAZ_SAPC (-3.4 °C), ST-PRIVAT (-3.4 °C), LES FOURGS (-3.2 °C), CHAUX-DES-PRES-INRAE (-3.0 °C), AIGUILLES ROUGES-NIVOSE (+5.3 °C), SOUM COUY-NIVOSE (+5.7 °C), BELLECOTE-NIVOSE (+5.9 °C)

Départements dont l'écart restant sort de la marge (±2 erreurs types) : 16 sur 69 (≈ 3 attendu par hasard) — 25 -0.95 °C (16 st.), 87 -0.92 °C (13 st.), 39 -0.80 °C (12 st.), 19 -0.67 °C (17 st.), 40 -0.62 °C (13 st.), 56 -0.52 °C (13 st.), 23 -0.51 °C (18 st.), 24 -0.41 °C (13 st.), 33 -0.40 °C (16 st.), 22 -0.38 °C (15 st.), 29 -0.33 °C (7 st.), 62 +0.37 °C (8 st.), 07 +0.41 °C (35 st.), 38 +0.67 °C (38 st.), 74 +1.14 °C (30 st.), 73 +1.28 °C (36 st.).

Fiabilité estimée par nuit claire et calme, aux stations : ±3.0 °C brute → ±2.5 °C avec cette correction (→ ±1.9 °C au mieux avec l'étalonnage du pré).

## 4. Ce qui explique l'écart propre au lieu (nuits « mi-couverte »)

Stations avec au moins 10 nuits de ce type : 1343. Chaque combinaison est vérifiée deux fois : en laissant chaque station de côté à tour de rôle, puis chaque département entier (plus sévère, c'est ce chiffre qui décide).

| Facteurs | Stations | Erreur sans correction | Avec (station de côté) | Avec (département de côté) | Gain (département) |
|---|---|---|---|---|---|
| relief | 1343 | 0.86 °C | 0.70 °C | 0.71 °C | 18 % |
| relief, haut1km | 1343 | 0.86 °C | 0.69 °C | 0.69 °C | 19 % |
| relief, foret | 1343 | 0.86 °C | 0.69 °C | 0.70 °C | 19 % |
| relief, haut1km, foret | 1343 | 0.86 °C | 0.68 °C | 0.69 °C | 20 % |
| relief, hauteur_eau, sable, foret | 1122 | 0.87 °C | 0.68 °C | 0.69 °C | 21 % |
| relief, haut1km, hauteur_eau, sable, foret | 1122 | 0.87 °C | 0.67 °C | 0.68 °C | 22 % |

Meilleure combinaison (département de côté) : **relief, hauteur_eau, sable, foret** (coefficients : constante -0.240, relief +0.016, hauteur_eau +0.010, sable +0.004, foret -0.008).

Stations les moins bien expliquées : LE FRASNOIS (-3.3 °C), LES FOURGS (-2.6 °C), ST-PRIVAT (-2.4 °C), PIERREFONTAINE (-2.1 °C), BELLECOTE-NIVOSE (+3.4 °C), LE GRAND-BORNAND (+3.4 °C), AIGUILLES ROUGES-NIVOSE (+4.0 °C)

Départements dont l'écart restant sort de la marge (±2 erreurs types) : 15 sur 69 (≈ 3 attendu par hasard) — 25 -0.76 °C (16 st.), 87 -0.52 °C (13 st.), 19 -0.44 °C (17 st.), 23 -0.37 °C (18 st.), 40 -0.34 °C (13 st.), 58 -0.25 °C (15 st.), 22 -0.21 °C (18 st.), 43 -0.21 °C (26 st.), 08 +0.22 °C (17 st.), 70 +0.22 °C (13 st.), 07 +0.26 °C (35 st.), 62 +0.30 °C (11 st.), 38 +0.43 °C (38 st.), 74 +0.78 °C (30 st.), 73 +0.78 °C (36 st.).

Fiabilité estimée par nuit mi-couverte, aux stations : ±2.1 °C brute → ±2.1 °C avec cette correction (→ ±1.7 °C au mieux avec l'étalonnage du pré).

### Eau à relief égal : écart moyen selon la hauteur au-dessus du cours d'eau (nombre de stations)

| Position | 0-3 m | 3-10 m | 10-25 m | > 25 m |
|---|---|---|---|---|
| fond | -1.4 (166) | -1.5 (104) | -1.3 (82) | -0.6 (46) |
| léger contrebas | -0.9 (88) | -0.7 (53) | -0.6 (51) | -0.8 (17) |
| léger dessus | -0.4 (57) | -0.4 (69) | -0.2 (71) | -0.2 (39) |
| hauteur | +0.1 (27) | +0.2 (58) | +0.5 (81) | +0.4 (160) |

### Mer à relief égal : écart moyen selon la distance à la côte (nombre de stations)

| Position | < 1 km | 1-3 km | 3-10 km | 10-25 km |
|---|---|---|---|---|
| en creux | -0.9 (13) | -0.4 (5) | -1.2 (11) | -1.1 (585) |
| en hauteur | -0.2 (15) | -0.2 (9) | +0.0 (28) | +0.1 (517) |

## Prudence

- Les stations Météo-France servent au modèle de prévision pour se recaler : l'erreur à un endroit sans station est probablement plus grande.
- Les prévisions archivées sont les premières heures de chaque prévision ; l'app utilise une prévision faite la veille, un peu moins juste.
- Les groupes de moins de 10 stations sont des pistes, pas des conclusions.
