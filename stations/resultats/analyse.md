# Étude des stations — point d'avancement

- Stations avec au moins un hiver complet : **617** sur 617 retenues ; heures comparées : **6 331 457**
- Période : 01/11/2023 → 31/03/2026

## 1. Situations courantes (≈ 95 % des heures d'hiver)

| Situation | Part | Écart moyen | Lieux : 10 % les plus froids → 10 % les plus chauds |
|---|---|---|---|
| nuit · couvert · vent modéré · sec | 19.1 % | +0.1 °C | -0.1 → +0.3 °C |
| nuit · couvert · calme · sec | 16.7 % | +0.1 °C | -0.4 → +0.6 °C |
| jour · couvert · vent modéré · sec | 15.3 % | +0.1 °C | -0.0 → +0.3 °C |
| jour · couvert · calme · sec | 9.0 % | +0.1 °C | -0.1 → +0.3 °C |
| nuit · clair · calme · sec | 6.0 % | -0.2 °C | -1.2 → +0.9 °C |
| nuit · clair · vent modéré · sec | 4.7 % | +0.1 °C | -0.3 → +0.5 °C |
| nuit · couvert · vent fort · sec | 4.2 % | +0.1 °C | -0.1 → +0.2 °C |
| jour · clair · vent modéré · sec | 3.8 % | +0.3 °C | +0.1 → +0.5 °C |
| jour · couvert · vent fort · sec | 3.7 % | +0.1 °C | -0.1 → +0.2 °C |
| jour · clair · calme · sec | 2.9 % | +0.2 °C | -0.1 → +0.6 °C |
| nuit · couvert · vent modéré · pluie | 2.0 % | -0.0 °C | -0.2 → +0.1 °C |
| jour · mi-couvert · vent modéré · sec | 1.6 % | +0.2 °C | -0.0 → +0.4 °C |
| jour · couvert · vent modéré · pluie | 1.6 % | -0.1 °C | -0.2 → +0.1 °C |
| nuit · mi-couvert · vent modéré · sec | 1.6 % | +0.1 °C | -0.2 → +0.4 °C |
| nuit · mi-couvert · calme · sec | 1.5 % | +0.0 °C | -0.7 → +0.8 °C |
| nuit · couvert · vent fort · pluie | 1.3 % | -0.1 °C | -0.3 → +0.0 °C |
| jour · couvert · vent fort · pluie | 1.1 % | -0.1 °C | -0.3 → +0.1 °C |

Situations rares écartées (4.0 % des heures) : jour · mi-couvert · calme · sec, nuit · couvert · calme · pluie, jour · clair · vent fort · sec, nuit · clair · vent fort · sec, jour · couvert · calme · pluie, jour · mi-couvert · vent fort · sec, nuit · mi-couvert · vent fort · sec, jour · mi-couvert · vent modéré · pluie, nuit · mi-couvert · vent modéré · pluie, jour · mi-couvert · vent fort · pluie, nuit · mi-couvert · vent fort · pluie, nuit · clair · vent modéré · pluie…

## 2. Minimum de la nuit (valeur qui décide du conseil la nuit)

| Type de nuit | Nuits | Écart moyen | Erreur 9 fois sur 10 | Part propre au lieu (écart type entre stations) | Part du jour (écart type au sein d'une station) |
|---|---|---|---|---|---|
| claire et calme | 15055 | -0.62 °C | ±2.5 °C | 1.08 °C | 0.91 °C |
| mi-couverte | 55039 | -0.16 °C | ±1.9 °C | 0.67 °C | 0.92 °C |
| couverte ou ventée | 191993 | -0.01 °C | ±1.3 °C | 0.31 °C | 0.76 °C |

Toutes nuits : erreur 9 fois sur 10 ±1.6 °C.

## 3. Ce qui explique l'écart propre au lieu (nuits « claire et calme »)

Stations avec au moins 10 nuits de ce type : 528. Chaque combinaison est vérifiée deux fois : en laissant chaque station de côté à tour de rôle, puis chaque département entier (plus sévère, c'est ce chiffre qui décide).

| Facteurs | Stations | Erreur sans correction | Avec (station de côté) | Avec (département de côté) | Gain (département) |
|---|---|---|---|---|---|
| relief | 528 | 1.06 °C | 0.82 °C | 0.82 °C | 23 % |
| relief, haut1km | 528 | 1.06 °C | 0.79 °C | 0.79 °C | 25 % |
| relief, pres_eau | 528 | 1.06 °C | 0.82 °C | 0.82 °C | 23 % |
| relief, hauteur_eau | 523 | 1.06 °C | 0.81 °C | 0.81 °C | 23 % |
| relief, sable | 450 | 1.08 °C | 0.83 °C | 0.83 °C | 23 % |
| relief, foret | 528 | 1.06 °C | 0.79 °C | 0.80 °C | 25 % |
| relief, haut1km, foret | 528 | 1.06 °C | 0.77 °C | 0.77 °C | 27 % |
| relief, lande | 528 | 1.06 °C | 0.82 °C | 0.86 °C | 19 % |
| relief, mer | 528 | 1.06 °C | 0.82 °C | 0.82 °C | 22 % |
| relief, cote | 528 | 1.06 °C | 0.82 °C | 0.82 °C | 22 % |
| relief, foret, mer | 528 | 1.06 °C | 0.79 °C | 0.80 °C | 25 % |
| relief, hauteur_eau, sable, foret | 446 | 1.08 °C | 0.79 °C | 0.80 °C | 26 % |
| relief, haut1km, hauteur_eau, sable, foret | 446 | 1.08 °C | 0.76 °C | 0.77 °C | 28 % |
| relief, hauteur_eau, sable, foret, lande | 446 | 1.08 °C | 0.77 °C | 0.82 °C | 24 % |

Meilleure combinaison (département de côté) : **relief, haut1km, hauteur_eau, sable, foret** (coefficients : constante -0.018, relief +0.022, haut1km -1.055, hauteur_eau +0.016, sable -0.003, foret -0.011).

Stations les moins bien expliquées : ST-PRIVAT (-3.1 °C), ST GERMAIN BELL (-2.4 °C), BUGEAT (-2.0 °C), CHATEAUMEILLANT (-2.0 °C), LARRAU (+2.4 °C), IRATY ORGAMBIDE (+2.7 °C), SOUM COUY-NIVOSE (+5.7 °C)

Départements dont l'écart restant sort de la marge (±2 erreurs types) : 6 sur 33 (≈ 2 attendu par hasard) — 87 -0.72 °C (13 st.), 56 -0.43 °C (13 st.), 22 -0.40 °C (15 st.), 72 +0.21 °C (16 st.), 17 +0.31 °C (11 st.), 36 +0.38 °C (17 st.).

Fiabilité estimée par nuit claire et calme, aux stations : ±2.5 °C brute → ±2.0 °C avec cette correction (→ ±1.5 °C au mieux avec l'étalonnage du pré).

## 4. Ce qui explique l'écart propre au lieu (nuits « mi-couverte »)

Stations avec au moins 10 nuits de ce type : 617. Chaque combinaison est vérifiée deux fois : en laissant chaque station de côté à tour de rôle, puis chaque département entier (plus sévère, c'est ce chiffre qui décide).

| Facteurs | Stations | Erreur sans correction | Avec (station de côté) | Avec (département de côté) | Gain (département) |
|---|---|---|---|---|---|
| relief | 617 | 0.67 °C | 0.53 °C | 0.53 °C | 22 % |
| relief, haut1km | 617 | 0.67 °C | 0.51 °C | 0.51 °C | 24 % |
| relief, foret | 617 | 0.67 °C | 0.49 °C | 0.49 °C | 27 % |
| relief, haut1km, foret | 617 | 0.67 °C | 0.48 °C | 0.48 °C | 28 % |
| relief, hauteur_eau, sable, foret | 506 | 0.69 °C | 0.48 °C | 0.49 °C | 29 % |
| relief, haut1km, hauteur_eau, sable, foret | 506 | 0.69 °C | 0.47 °C | 0.48 °C | 31 % |

Meilleure combinaison (département de côté) : **relief, haut1km, hauteur_eau, sable, foret** (coefficients : constante +0.134, relief +0.015, haut1km -0.560, hauteur_eau +0.009, sable -0.002, foret -0.010).

Stations les moins bien expliquées : ST-PRIVAT (-1.9 °C), CHATEAUMEILLANT (-1.7 °C), BUGEAT (-1.4 °C), L ILE D YEU (-1.3 °C), LAGOR (+1.3 °C), LARRAU (+1.7 °C), SOUM COUY-NIVOSE (+3.2 °C)

Départements dont l'écart restant sort de la marge (±2 erreurs types) : 5 sur 36 (≈ 2 attendu par hasard) — 87 -0.35 °C (13 st.), 22 -0.24 °C (18 st.), 36 +0.16 °C (18 st.), 72 +0.16 °C (17 st.), 62 +0.38 °C (11 st.).

Fiabilité estimée par nuit mi-couverte, aux stations : ±1.9 °C brute → ±1.7 °C avec cette correction (→ ±1.5 °C au mieux avec l'étalonnage du pré).

### Eau à relief égal : écart moyen selon la hauteur au-dessus du cours d'eau (nombre de stations)

| Position | 0-3 m | 3-10 m | 10-25 m | > 25 m |
|---|---|---|---|---|
| fond | -1.6 (49) | -1.2 (35) | -1.2 (25) | -0.8 (5) |
| léger contrebas | -1.0 (51) | -0.8 (32) | -0.6 (28) | -0.9 (10) |
| léger dessus | -0.5 (41) | -0.3 (41) | -0.2 (46) | -0.2 (18) |
| hauteur | -0.2 (12) | +0.1 (37) | +0.4 (40) | +0.5 (46) |

### Mer à relief égal : écart moyen selon la distance à la côte (nombre de stations)

| Position | < 1 km | 1-3 km | 3-10 km | 10-25 km |
|---|---|---|---|---|
| en creux | -0.9 (12) | -0.4 (4) | -1.1 (9) | -1.1 (213) |
| en hauteur | -0.2 (13) | -0.2 (9) | +0.0 (27) | +0.0 (234) |

## Prudence

- Les stations Météo-France servent au modèle de prévision pour se recaler : l'erreur à un endroit sans station est probablement plus grande.
- Les prévisions archivées sont les premières heures de chaque prévision ; l'app utilise une prévision faite la veille, un peu moins juste.
- Les groupes de moins de 10 stations sont des pistes, pas des conclusions.
