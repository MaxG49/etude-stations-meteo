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

Stations avec au moins 10 nuits de ce type : 1062. Chaque combinaison est vérifiée deux fois : en laissant chaque station de côté à tour de rôle, puis chaque département entier (plus sévère, c'est ce chiffre qui décide).

| Facteurs | Stations | Erreur sans correction | Avec (station de côté) | Avec (département de côté) | Gain (département) |
|---|---|---|---|---|---|
| relief | 1062 | 1.17 °C | 0.93 °C | 0.94 °C | 20 % |
| relief, haut1km | 1062 | 1.17 °C | 0.90 °C | 0.91 °C | 23 % |
| relief, pres_eau | 1062 | 1.17 °C | 0.93 °C | 0.93 °C | 20 % |
| relief, hauteur_eau | 935 | 1.09 °C | 0.81 °C | 0.81 °C | 26 % |
| relief, sable | 794 | 1.11 °C | 0.82 °C | 0.82 °C | 26 % |
| relief, foret | 945 | 1.09 °C | 0.79 °C | 0.79 °C | 27 % |
| relief, haut1km, foret | 945 | 1.09 °C | 0.77 °C | 0.77 °C | 29 % |
| relief, lande | 945 | 1.09 °C | 0.81 °C | 0.83 °C | 24 % |
| relief, mer | 1062 | 1.17 °C | 0.93 °C | 0.94 °C | 20 % |
| relief, cote | 1062 | 1.17 °C | 0.93 °C | 0.94 °C | 20 % |
| relief, foret, mer | 945 | 1.09 °C | 0.79 °C | 0.80 °C | 27 % |
| relief, hauteur_eau, sable, foret | 787 | 1.11 °C | 0.80 °C | 0.80 °C | 28 % |
| relief, haut1km, hauteur_eau, sable, foret | 787 | 1.11 °C | 0.76 °C | 0.77 °C | 31 % |
| relief, hauteur_eau, sable, foret, lande | 787 | 1.11 °C | 0.79 °C | 0.80 °C | 28 % |

Meilleure combinaison (département de côté) : **relief, haut1km, hauteur_eau, sable, foret** (coefficients : constante -0.062, relief +0.019, haut1km -1.168, hauteur_eau +0.010, sable -0.000, foret -0.009).

Stations les moins bien expliquées : ST-PRIVAT (-3.2 °C), LES FOURGS (-2.9 °C), CHAUX-DES-PRES-INRAE (-2.8 °C), LE FRASNOIS (-2.6 °C), LARRAU (+2.3 °C), IRATY ORGAMBIDE (+2.8 °C), SOUM COUY-NIVOSE (+5.9 °C)

Départements dont l'écart restant sort de la marge (±2 erreurs types) : 7 sur 58 (≈ 3 attendu par hasard) — 25 -0.77 °C (16 st.), 87 -0.71 °C (13 st.), 56 -0.41 °C (13 st.), 40 -0.39 °C (13 st.), 72 +0.26 °C (16 st.), 17 +0.32 °C (11 st.), 36 +0.36 °C (17 st.).

Fiabilité estimée par nuit claire et calme, aux stations : ±2.8 °C brute → ±2.2 °C avec cette correction (→ ±1.8 °C au mieux avec l'étalonnage du pré).

## 4. Ce qui explique l'écart propre au lieu (nuits « mi-couverte »)

Stations avec au moins 10 nuits de ce type : 1157. Chaque combinaison est vérifiée deux fois : en laissant chaque station de côté à tour de rôle, puis chaque département entier (plus sévère, c'est ce chiffre qui décide).

| Facteurs | Stations | Erreur sans correction | Avec (station de côté) | Avec (département de côté) | Gain (département) |
|---|---|---|---|---|---|
| relief | 1157 | 0.77 °C | 0.62 °C | 0.62 °C | 19 % |
| relief, haut1km | 1157 | 0.77 °C | 0.60 °C | 0.60 °C | 22 % |
| relief, foret | 1017 | 0.72 °C | 0.52 °C | 0.52 °C | 28 % |
| relief, haut1km, foret | 1017 | 0.72 °C | 0.50 °C | 0.51 °C | 29 % |
| relief, hauteur_eau, sable, foret | 840 | 0.73 °C | 0.52 °C | 0.52 °C | 29 % |
| relief, haut1km, hauteur_eau, sable, foret | 840 | 0.73 °C | 0.50 °C | 0.51 °C | 31 % |

Meilleure combinaison (département de côté) : **relief, haut1km, hauteur_eau, sable, foret** (coefficients : constante +0.112, relief +0.013, haut1km -0.697, hauteur_eau +0.006, sable +0.001, foret -0.009).

Stations les moins bien expliquées : LE FRASNOIS (-3.0 °C), LES FOURGS (-2.2 °C), ST-PRIVAT (-2.0 °C), CHATEAUMEILLANT (-1.8 °C), CESSY (+1.5 °C), LARRAU (+1.6 °C), SOUM COUY-NIVOSE (+3.3 °C)

Départements dont l'écart restant sort de la marge (±2 erreurs types) : 10 sur 59 (≈ 3 attendu par hasard) — 25 -0.55 °C (16 st.), 87 -0.37 °C (13 st.), 40 -0.31 °C (13 st.), 22 -0.20 °C (18 st.), 72 +0.17 °C (17 st.), 03 +0.22 °C (19 st.), 62 +0.29 °C (11 st.), 08 +0.29 °C (17 st.), 70 +0.34 °C (13 st.), 68 +0.45 °C (16 st.).

Fiabilité estimée par nuit mi-couverte, aux stations : ±2.1 °C brute → ±1.9 °C avec cette correction (→ ±1.7 °C au mieux avec l'étalonnage du pré).

### Eau à relief égal : écart moyen selon la hauteur au-dessus du cours d'eau (nombre de stations)

| Position | 0-3 m | 3-10 m | 10-25 m | > 25 m |
|---|---|---|---|---|
| fond | -1.5 (124) | -1.5 (75) | -1.2 (56) | -1.0 (12) |
| léger contrebas | -0.9 (77) | -0.7 (50) | -0.6 (45) | -0.8 (15) |
| léger dessus | -0.4 (54) | -0.3 (64) | -0.2 (67) | -0.2 (34) |
| hauteur | -0.0 (20) | +0.2 (47) | +0.3 (58) | +0.4 (118) |

### Mer à relief égal : écart moyen selon la distance à la côte (nombre de stations)

| Position | < 1 km | 1-3 km | 3-10 km | 10-25 km |
|---|---|---|---|---|
| en creux | -0.9 (13) | -0.4 (5) | -1.2 (11) | -1.1 (502) |
| en hauteur | -0.2 (15) | -0.2 (9) | +0.0 (28) | +0.1 (438) |

## Prudence

- Les stations Météo-France servent au modèle de prévision pour se recaler : l'erreur à un endroit sans station est probablement plus grande.
- Les prévisions archivées sont les premières heures de chaque prévision ; l'app utilise une prévision faite la veille, un peu moins juste.
- Les groupes de moins de 10 stations sont des pistes, pas des conclusions.
