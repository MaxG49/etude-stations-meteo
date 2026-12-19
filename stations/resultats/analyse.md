# Étude des stations — point d'avancement

- Stations avec au moins un hiver complet : **1344** sur 1344 retenues ; heures comparées : **12 047 931**
- Période : 01/11/2023 → 31/03/2026

## 1. Situations courantes (≈ 95 % des heures d'hiver)

| Situation | Part | Écart moyen | Lieux : 10 % les plus froids → 10 % les plus chauds |
|---|---|---|---|
| nuit · couvert · vent modéré · sec | 18.1 % | +0.1 °C | -0.2 → +0.4 °C |
| nuit · couvert · calme · sec | 17.9 % | +0.1 °C | -0.6 → +0.7 °C |
| jour · couvert · vent modéré · sec | 14.3 % | +0.1 °C | -0.1 → +0.3 °C |
| jour · couvert · calme · sec | 10.0 % | +0.1 °C | -0.2 → +0.4 °C |
| nuit · clair · calme · sec | 7.1 % | -0.2 °C | -1.3 → +1.1 °C |
| nuit · clair · vent modéré · sec | 4.4 % | +0.2 °C | -0.5 → +0.6 °C |
| jour · clair · calme · sec | 3.6 % | +0.1 °C | -0.3 → +0.7 °C |
| jour · clair · vent modéré · sec | 3.6 % | +0.3 °C | -0.0 → +0.6 °C |
| nuit · couvert · vent fort · sec | 3.4 % | +0.1 °C | -0.2 → +0.3 °C |
| jour · couvert · vent fort · sec | 2.9 % | +0.1 °C | -0.1 → +0.3 °C |
| nuit · couvert · vent modéré · pluie | 2.2 % | -0.1 °C | -0.3 → +0.1 °C |
| nuit · mi-couvert · calme · sec | 1.8 % | +0.0 °C | -0.9 → +0.9 °C |
| jour · couvert · vent modéré · pluie | 1.6 % | -0.1 °C | -0.4 → +0.1 °C |
| nuit · mi-couvert · vent modéré · sec | 1.5 % | +0.2 °C | -0.2 → +0.5 °C |
| jour · mi-couvert · vent modéré · sec | 1.5 % | +0.2 °C | -0.1 → +0.5 °C |
| nuit · couvert · vent fort · pluie | 1.1 % | -0.1 °C | -0.4 → +0.1 °C |
| jour · mi-couvert · calme · sec | 1.0 % | +0.2 °C | -0.2 → +0.6 °C |

Situations rares écartées (4.0 % des heures) : nuit · couvert · calme · pluie, jour · couvert · vent fort · pluie, jour · couvert · calme · pluie, jour · clair · vent fort · sec, nuit · clair · vent fort · sec, jour · mi-couvert · vent fort · sec, nuit · mi-couvert · vent fort · sec, nuit · mi-couvert · vent modéré · pluie, jour · mi-couvert · vent modéré · pluie, nuit · mi-couvert · vent fort · pluie, jour · mi-couvert · vent fort · pluie, nuit · clair · vent modéré · pluie…

## 2. Minimum de la nuit (valeur qui décide du conseil la nuit)

| Type de nuit | Nuits | Écart moyen | Erreur 9 fois sur 10 | Part propre au lieu (écart type entre stations) | Part du jour (écart type au sein d'une station) |
|---|---|---|---|---|---|
| claire et calme | 35752 | -0.64 °C | ±2.8 °C | 1.31 °C | 1.08 °C |
| mi-couverte | 106627 | -0.18 °C | ±2.1 °C | 0.86 °C | 1.04 °C |
| couverte ou ventée | 356328 | -0.00 °C | ±1.5 °C | 0.44 °C | 0.84 °C |

Toutes nuits : erreur 9 fois sur 10 ±1.8 °C.

## 3. Ce qui explique l'écart propre au lieu (nuits « claire et calme »)

Stations avec au moins 10 nuits de ce type : 1212. Chaque combinaison est vérifiée deux fois : en laissant chaque station de côté à tour de rôle, puis chaque département entier (plus sévère, c'est ce chiffre qui décide).

| Facteurs | Stations | Erreur sans correction | Avec (station de côté) | Avec (département de côté) | Gain (département) |
|---|---|---|---|---|---|
| relief | 1212 | 1.29 °C | 1.05 °C | 1.05 °C | 18 % |
| relief, haut1km | 1212 | 1.29 °C | 1.03 °C | 1.03 °C | 20 % |
| relief, pres_eau | 1212 | 1.29 °C | 1.04 °C | 1.05 °C | 19 % |
| relief, hauteur_eau | 1098 | 1.18 °C | 0.93 °C | 0.93 °C | 21 % |
| relief, sable | 940 | 1.18 °C | 0.94 °C | 0.94 °C | 20 % |
| relief, foret | 1108 | 1.17 °C | 0.94 °C | 0.94 °C | 20 % |
| relief, haut1km, foret | 1108 | 1.17 °C | 0.90 °C | 0.91 °C | 22 % |
| relief, lande | 1108 | 1.17 °C | 0.94 °C | 0.95 °C | 19 % |
| relief, mer | 1212 | 1.29 °C | 1.05 °C | 1.05 °C | 18 % |
| relief, cote | 1212 | 1.29 °C | 1.05 °C | 1.05 °C | 18 % |
| relief, foret, mer | 1108 | 1.17 °C | 0.94 °C | 0.94 °C | 20 % |
| relief, hauteur_eau, sable, foret | 933 | 1.18 °C | 0.91 °C | 0.92 °C | 22 % |
| relief, haut1km, hauteur_eau, sable, foret | 933 | 1.18 °C | 0.88 °C | 0.88 °C | 25 % |
| relief, hauteur_eau, sable, foret, lande | 933 | 1.18 °C | 0.92 °C | 0.92 °C | 22 % |

Meilleure combinaison (département de côté) : **relief, haut1km, hauteur_eau, sable, foret** (coefficients : constante -0.116, relief +0.014, haut1km -1.324, hauteur_eau +0.013, sable +0.002, foret -0.004).

Stations les moins bien expliquées : ST-PRIVAT (-3.2 °C), CHAUX-DES-PRES-INRAE (-3.1 °C), LES FOURGS (-3.0 °C), LE FRASNOIS (-2.8 °C), ST HILAIRE-NIVOSE (+5.1 °C), AIGLETON-NIVOSE (+5.2 °C), SOUM COUY-NIVOSE (+5.9 °C)

Départements dont l'écart restant sort de la marge (±2 erreurs types) : 12 sur 64 (≈ 3 attendu par hasard) — 25 -0.90 °C (16 st.), 87 -0.79 °C (13 st.), 40 -0.61 °C (13 st.), 56 -0.46 °C (13 st.), 23 -0.42 °C (18 st.), 33 -0.34 °C (16 st.), 72 +0.23 °C (16 st.), 36 +0.29 °C (17 st.), 17 +0.30 °C (11 st.), 62 +0.39 °C (8 st.), 07 +0.69 °C (26 st.), 38 +1.00 °C (36 st.).

Fiabilité estimée par nuit claire et calme, aux stations : ±2.8 °C brute → ±2.3 °C avec cette correction (→ ±1.8 °C au mieux avec l'étalonnage du pré).

## 4. Ce qui explique l'écart propre au lieu (nuits « mi-couverte »)

Stations avec au moins 10 nuits de ce type : 1344. Chaque combinaison est vérifiée deux fois : en laissant chaque station de côté à tour de rôle, puis chaque département entier (plus sévère, c'est ce chiffre qui décide).

| Facteurs | Stations | Erreur sans correction | Avec (station de côté) | Avec (département de côté) | Gain (département) |
|---|---|---|---|---|---|
| relief | 1344 | 0.86 °C | 0.70 °C | 0.71 °C | 18 % |
| relief, haut1km | 1344 | 0.86 °C | 0.69 °C | 0.69 °C | 19 % |
| relief, foret | 1217 | 0.77 °C | 0.61 °C | 0.61 °C | 21 % |
| relief, haut1km, foret | 1217 | 0.77 °C | 0.59 °C | 0.60 °C | 23 % |
| relief, hauteur_eau, sable, foret | 1021 | 0.78 °C | 0.60 °C | 0.60 °C | 23 % |
| relief, haut1km, hauteur_eau, sable, foret | 1021 | 0.78 °C | 0.58 °C | 0.58 °C | 26 % |

Meilleure combinaison (département de côté) : **relief, haut1km, hauteur_eau, sable, foret** (coefficients : constante +0.037, relief +0.010, haut1km -0.788, hauteur_eau +0.009, sable +0.003, foret -0.006).

Stations les moins bien expliquées : LE FRASNOIS (-3.2 °C), LES FOURGS (-2.3 °C), ST-PRIVAT (-2.0 °C), CHATEAUMEILLANT (-1.8 °C), AIGLETON-NIVOSE (+3.1 °C), SOUM COUY-NIVOSE (+3.2 °C), ST HILAIRE-NIVOSE (+3.5 °C)

Départements dont l'écart restant sort de la marge (±2 erreurs types) : 13 sur 66 (≈ 3 attendu par hasard) — 25 -0.65 °C (16 st.), 40 -0.47 °C (13 st.), 87 -0.46 °C (13 st.), 23 -0.32 °C (18 st.), 22 -0.23 °C (18 st.), 33 -0.19 °C (16 st.), 70 +0.22 °C (13 st.), 08 +0.25 °C (17 st.), 68 +0.28 °C (16 st.), 26 +0.31 °C (29 st.), 62 +0.32 °C (11 st.), 07 +0.41 °C (35 st.), 38 +0.56 °C (38 st.).

Fiabilité estimée par nuit mi-couverte, aux stations : ±2.1 °C brute → ±2.0 °C avec cette correction (→ ±1.7 °C au mieux avec l'étalonnage du pré).

### Eau à relief égal : écart moyen selon la hauteur au-dessus du cours d'eau (nombre de stations)

| Position | 0-3 m | 3-10 m | 10-25 m | > 25 m |
|---|---|---|---|---|
| fond | -1.4 (150) | -1.5 (94) | -1.3 (73) | -0.5 (35) |
| léger contrebas | -0.9 (81) | -0.7 (51) | -0.6 (49) | -0.8 (16) |
| léger dessus | -0.4 (55) | -0.3 (66) | -0.2 (68) | -0.1 (35) |
| hauteur | +0.1 (23) | +0.1 (51) | +0.4 (68) | +0.4 (141) |

### Mer à relief égal : écart moyen selon la distance à la côte (nombre de stations)

| Position | < 1 km | 1-3 km | 3-10 km | 10-25 km |
|---|---|---|---|---|
| en creux | -0.9 (13) | -0.4 (5) | -1.2 (11) | -1.1 (565) |
| en hauteur | -0.2 (15) | -0.2 (9) | +0.0 (28) | +0.1 (485) |

## Prudence

- Les stations Météo-France servent au modèle de prévision pour se recaler : l'erreur à un endroit sans station est probablement plus grande.
- Les prévisions archivées sont les premières heures de chaque prévision ; l'app utilise une prévision faite la veille, un peu moins juste.
- Les groupes de moins de 10 stations sont des pistes, pas des conclusions.
