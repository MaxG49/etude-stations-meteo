# Étude des stations — point d'avancement

- Stations avec au moins un hiver complet : **983** sur 983 retenues ; heures comparées : **10 305 227**
- Période : 01/11/2023 → 31/03/2026

## 1. Situations courantes (≈ 95 % des heures d'hiver)

| Situation | Part | Écart moyen | Lieux : 10 % les plus froids → 10 % les plus chauds |
|---|---|---|---|
| nuit · couvert · vent modéré · sec | 19.1 % | +0.1 °C | -0.1 → +0.3 °C |
| nuit · couvert · calme · sec | 17.6 % | +0.1 °C | -0.4 → +0.6 °C |
| jour · couvert · vent modéré · sec | 15.1 % | +0.1 °C | -0.0 → +0.3 °C |
| jour · couvert · calme · sec | 9.5 % | +0.1 °C | -0.1 → +0.3 °C |
| nuit · clair · calme · sec | 6.5 % | -0.2 °C | -1.2 → +0.9 °C |
| nuit · clair · vent modéré · sec | 4.5 % | +0.1 °C | -0.4 → +0.5 °C |
| jour · clair · vent modéré · sec | 3.7 % | +0.3 °C | +0.0 → +0.5 °C |
| nuit · couvert · vent fort · sec | 3.7 % | +0.1 °C | -0.1 → +0.2 °C |
| jour · clair · calme · sec | 3.2 % | +0.1 °C | -0.2 → +0.6 °C |
| jour · couvert · vent fort · sec | 3.2 % | +0.1 °C | -0.1 → +0.3 °C |
| nuit · couvert · vent modéré · pluie | 2.1 % | -0.1 °C | -0.2 → +0.1 °C |
| jour · couvert · vent modéré · pluie | 1.6 % | -0.1 °C | -0.2 → +0.1 °C |
| nuit · mi-couvert · calme · sec | 1.5 % | +0.0 °C | -0.7 → +0.8 °C |
| jour · mi-couvert · vent modéré · sec | 1.5 % | +0.2 °C | -0.0 → +0.4 °C |
| nuit · mi-couvert · vent modéré · sec | 1.5 % | +0.2 °C | -0.2 → +0.4 °C |
| nuit · couvert · vent fort · pluie | 1.2 % | -0.1 °C | -0.3 → +0.0 °C |

Situations rares écartées (4.6 % des heures) : jour · couvert · vent fort · pluie, jour · mi-couvert · calme · sec, nuit · couvert · calme · pluie, jour · couvert · calme · pluie, jour · clair · vent fort · sec, nuit · clair · vent fort · sec, jour · mi-couvert · vent fort · sec, nuit · mi-couvert · vent fort · sec, nuit · mi-couvert · vent modéré · pluie, jour · mi-couvert · vent modéré · pluie, jour · mi-couvert · vent fort · pluie, nuit · mi-couvert · vent fort · pluie…

## 2. Minimum de la nuit (valeur qui décide du conseil la nuit)

| Type de nuit | Nuits | Écart moyen | Erreur 9 fois sur 10 | Part propre au lieu (écart type entre stations) | Part du jour (écart type au sein d'une station) |
|---|---|---|---|---|---|
| claire et calme | 27821 | -0.68 °C | ±2.6 °C | 1.10 °C | 1.01 °C |
| mi-couverte | 87320 | -0.19 °C | ±2.0 °C | 0.70 °C | 0.98 °C |
| couverte ou ventée | 311428 | -0.00 °C | ±1.4 °C | 0.34 °C | 0.80 °C |

Toutes nuits : erreur 9 fois sur 10 ±1.6 °C.

## 3. Ce qui explique l'écart propre au lieu (nuits « claire et calme »)

Stations avec au moins 10 nuits de ce type : 705. Chaque combinaison est vérifiée deux fois : en laissant chaque station de côté à tour de rôle, puis chaque département entier (plus sévère, c'est ce chiffre qui décide).

| Facteurs | Stations | Erreur sans correction | Avec (station de côté) | Avec (département de côté) | Gain (département) |
|---|---|---|---|---|---|
| relief | 705 | 1.05 °C | 0.79 °C | 0.79 °C | 24 % |
| relief, haut1km | 705 | 1.05 °C | 0.76 °C | 0.77 °C | 27 % |
| relief, pres_eau | 705 | 1.05 °C | 0.79 °C | 0.79 °C | 25 % |
| relief, hauteur_eau | 556 | 1.05 °C | 0.79 °C | 0.80 °C | 24 % |
| relief, sable | 479 | 1.07 °C | 0.81 °C | 0.81 °C | 24 % |
| relief, foret | 565 | 1.05 °C | 0.78 °C | 0.78 °C | 26 % |
| relief, haut1km, foret | 565 | 1.05 °C | 0.75 °C | 0.76 °C | 28 % |
| relief, lande | 565 | 1.05 °C | 0.81 °C | 0.84 °C | 19 % |
| relief, mer | 565 | 1.05 °C | 0.80 °C | 0.81 °C | 23 % |
| relief, cote | 565 | 1.05 °C | 0.80 °C | 0.81 °C | 23 % |
| relief, foret, mer | 565 | 1.05 °C | 0.78 °C | 0.78 °C | 25 % |
| relief, hauteur_eau, sable, foret | 472 | 1.07 °C | 0.77 °C | 0.78 °C | 27 % |
| relief, haut1km, hauteur_eau, sable, foret | 472 | 1.07 °C | 0.75 °C | 0.76 °C | 29 % |
| relief, hauteur_eau, sable, foret, lande | 472 | 1.07 °C | 0.76 °C | 0.81 °C | 25 % |

Meilleure combinaison (département de côté) : **relief, haut1km, hauteur_eau, sable, foret** (coefficients : constante -0.033, relief +0.022, haut1km -1.003, hauteur_eau +0.014, sable -0.003, foret -0.011).

Stations les moins bien expliquées : ST-PRIVAT (-3.1 °C), ST GERMAIN BELL (-2.4 °C), BUGEAT (-2.1 °C), CHATEAUMEILLANT (-2.0 °C), LARRAU (+2.4 °C), IRATY ORGAMBIDE (+2.7 °C), SOUM COUY-NIVOSE (+5.7 °C)

Départements dont l'écart restant sort de la marge (±2 erreurs types) : 7 sur 36 (≈ 2 attendu par hasard) — 87 -0.71 °C (13 st.), 56 -0.43 °C (13 st.), 22 -0.38 °C (15 st.), 80 -0.32 °C (11 st.), 72 +0.21 °C (16 st.), 17 +0.31 °C (11 st.), 36 +0.38 °C (17 st.).

Fiabilité estimée par nuit claire et calme, aux stations : ±2.6 °C brute → ±2.1 °C avec cette correction (→ ±1.7 °C au mieux avec l'étalonnage du pré).

## 4. Ce qui explique l'écart propre au lieu (nuits « mi-couverte »)

Stations avec au moins 10 nuits de ce type : 757. Chaque combinaison est vérifiée deux fois : en laissant chaque station de côté à tour de rôle, puis chaque département entier (plus sévère, c'est ce chiffre qui décide).

| Facteurs | Stations | Erreur sans correction | Avec (station de côté) | Avec (département de côté) | Gain (département) |
|---|---|---|---|---|---|
| relief | 757 | 0.67 °C | 0.51 °C | 0.51 °C | 24 % |
| relief, haut1km | 757 | 0.67 °C | 0.50 °C | 0.50 °C | 25 % |
| relief, foret | 617 | 0.67 °C | 0.49 °C | 0.49 °C | 27 % |
| relief, haut1km, foret | 617 | 0.67 °C | 0.48 °C | 0.48 °C | 29 % |
| relief, hauteur_eau, sable, foret | 506 | 0.69 °C | 0.48 °C | 0.49 °C | 29 % |
| relief, haut1km, hauteur_eau, sable, foret | 506 | 0.69 °C | 0.47 °C | 0.48 °C | 31 % |

Meilleure combinaison (département de côté) : **relief, haut1km, hauteur_eau, sable, foret** (coefficients : constante +0.097, relief +0.015, haut1km -0.557, hauteur_eau +0.009, sable -0.001, foret -0.010).

Stations les moins bien expliquées : ST-PRIVAT (-1.9 °C), CHATEAUMEILLANT (-1.7 °C), BUGEAT (-1.4 °C), L ILE D YEU (-1.3 °C), LAGOR (+1.3 °C), LARRAU (+1.7 °C), SOUM COUY-NIVOSE (+3.2 °C)

Départements dont l'écart restant sort de la marge (±2 erreurs types) : 6 sur 36 (≈ 2 attendu par hasard) — 87 -0.36 °C (13 st.), 22 -0.23 °C (18 st.), 80 -0.22 °C (13 st.), 36 +0.16 °C (18 st.), 72 +0.16 °C (17 st.), 62 +0.26 °C (11 st.).

Fiabilité estimée par nuit mi-couverte, aux stations : ±2.0 °C brute → ±1.8 °C avec cette correction (→ ±1.6 °C au mieux avec l'étalonnage du pré).

### Eau à relief égal : écart moyen selon la hauteur au-dessus du cours d'eau (nombre de stations)

| Position | 0-3 m | 3-10 m | 10-25 m | > 25 m |
|---|---|---|---|---|
| fond | -1.6 (53) | -1.2 (36) | -1.1 (30) | -0.8 (5) |
| léger contrebas | -1.0 (54) | -0.8 (35) | -0.6 (30) | -0.9 (10) |
| léger dessus | -0.4 (41) | -0.3 (42) | -0.2 (48) | -0.1 (21) |
| hauteur | -0.1 (13) | +0.1 (37) | +0.4 (42) | +0.5 (52) |

### Mer à relief égal : écart moyen selon la distance à la côte (nombre de stations)

| Position | < 1 km | 1-3 km | 3-10 km | 10-25 km |
|---|---|---|---|---|
| en creux | -0.9 (13) | -0.4 (5) | -1.2 (11) | -1.1 (229) |
| en hauteur | -0.2 (15) | -0.2 (9) | +0.0 (28) | +0.0 (248) |

## Prudence

- Les stations Météo-France servent au modèle de prévision pour se recaler : l'erreur à un endroit sans station est probablement plus grande.
- Les prévisions archivées sont les premières heures de chaque prévision ; l'app utilise une prévision faite la veille, un peu moins juste.
- Les groupes de moins de 10 stations sont des pistes, pas des conclusions.
