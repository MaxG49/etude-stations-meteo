# Étude des stations — point d'avancement

- Stations avec au moins un hiver complet : **549** sur 549 retenues ; heures comparées : **4 838 207**
- Période : 01/11/2023 → 31/03/2026

## 1. Situations courantes (≈ 95 % des heures d'hiver)

| Situation | Part | Écart moyen | Lieux : 10 % les plus froids → 10 % les plus chauds |
|---|---|---|---|
| nuit · couvert · vent modéré · sec | 19.8 % | +0.1 °C | -0.1 → +0.3 °C |
| nuit · couvert · calme · sec | 16.2 % | +0.1 °C | -0.4 → +0.5 °C |
| jour · couvert · vent modéré · sec | 15.6 % | +0.1 °C | +0.0 → +0.3 °C |
| jour · couvert · calme · sec | 8.6 % | +0.1 °C | -0.1 → +0.3 °C |
| nuit · clair · calme · sec | 5.6 % | -0.2 °C | -1.2 → +0.9 °C |
| nuit · clair · vent modéré · sec | 4.8 % | +0.1 °C | -0.4 → +0.5 °C |
| nuit · couvert · vent fort · sec | 4.4 % | +0.0 °C | -0.2 → +0.2 °C |
| jour · couvert · vent fort · sec | 3.9 % | +0.1 °C | -0.1 → +0.2 °C |
| jour · clair · vent modéré · sec | 3.8 % | +0.3 °C | +0.1 → +0.5 °C |
| jour · clair · calme · sec | 2.6 % | +0.2 °C | -0.1 → +0.6 °C |
| nuit · couvert · vent modéré · pluie | 1.9 % | -0.0 °C | -0.2 → +0.1 °C |
| jour · mi-couvert · vent modéré · sec | 1.7 % | +0.2 °C | +0.0 → +0.4 °C |
| nuit · mi-couvert · vent modéré · sec | 1.7 % | +0.1 °C | -0.3 → +0.4 °C |
| jour · couvert · vent modéré · pluie | 1.6 % | -0.1 °C | -0.2 → +0.1 °C |
| nuit · mi-couvert · calme · sec | 1.5 % | +0.0 °C | -0.7 → +0.8 °C |
| nuit · couvert · vent fort · pluie | 1.3 % | -0.1 °C | -0.4 → +0.0 °C |
| jour · couvert · vent fort · pluie | 1.1 % | -0.1 °C | -0.3 → +0.1 °C |

Situations rares écartées (3.9 % des heures) : jour · mi-couvert · calme · sec, nuit · couvert · calme · pluie, jour · clair · vent fort · sec, nuit · clair · vent fort · sec, jour · mi-couvert · vent fort · sec, jour · couvert · calme · pluie, nuit · mi-couvert · vent fort · sec, jour · mi-couvert · vent modéré · pluie, jour · mi-couvert · vent fort · pluie, nuit · mi-couvert · vent modéré · pluie, nuit · mi-couvert · vent fort · pluie, jour · clair · vent modéré · pluie…

## 2. Minimum de la nuit (valeur qui décide du conseil la nuit)

| Type de nuit | Nuits | Écart moyen | Erreur 9 fois sur 10 | Part propre au lieu (écart type entre stations) | Part du jour (écart type au sein d'une station) |
|---|---|---|---|---|---|
| claire et calme | 10313 | -0.54 °C | ±2.4 °C | 1.09 °C | 0.90 °C |
| mi-couverte | 41384 | -0.12 °C | ±1.8 °C | 0.68 °C | 0.91 °C |
| couverte ou ventée | 148578 | +0.00 °C | ±1.3 °C | 0.31 °C | 0.74 °C |

Toutes nuits : erreur 9 fois sur 10 ±1.5 °C.

## 3. Ce qui explique l'écart propre au lieu (nuits « claire et calme »)

Stations avec au moins 10 nuits de ce type : 431. Chaque combinaison est vérifiée deux fois : en laissant chaque station de côté à tour de rôle, puis chaque département entier (plus sévère, c'est ce chiffre qui décide).

| Facteurs | Stations | Erreur sans correction | Avec (station de côté) | Avec (département de côté) | Gain (département) |
|---|---|---|---|---|---|
| relief | 431 | 1.06 °C | 0.84 °C | 0.84 °C | 21 % |
| relief, haut1km | 431 | 1.06 °C | 0.80 °C | 0.81 °C | 24 % |
| relief, pres_eau | 431 | 1.06 °C | 0.84 °C | 0.84 °C | 21 % |
| relief, hauteur_eau | 426 | 1.06 °C | 0.83 °C | 0.84 °C | 21 % |
| relief, sable | 373 | 1.08 °C | 0.85 °C | 0.86 °C | 21 % |
| relief, foret | 431 | 1.06 °C | 0.81 °C | 0.82 °C | 23 % |
| relief, haut1km, foret | 431 | 1.06 °C | 0.79 °C | 0.79 °C | 25 % |
| relief, lande | 431 | 1.06 °C | 0.84 °C | 0.87 °C | 18 % |
| relief, mer | 431 | 1.06 °C | 0.84 °C | 0.84 °C | 21 % |
| relief, cote | 431 | 1.06 °C | 0.84 °C | 0.84 °C | 21 % |
| relief, foret, mer | 431 | 1.06 °C | 0.82 °C | 0.82 °C | 23 % |
| relief, hauteur_eau, sable, foret | 369 | 1.08 °C | 0.81 °C | 0.83 °C | 23 % |
| relief, haut1km, hauteur_eau, sable, foret | 369 | 1.08 °C | 0.79 °C | 0.80 °C | 26 % |
| relief, hauteur_eau, sable, foret, lande | 369 | 1.08 °C | 0.80 °C | 0.85 °C | 22 % |

Meilleure combinaison (département de côté) : **relief, haut1km, foret** (coefficients : constante +0.086, relief +0.023, haut1km -1.089, foret -0.009).

Stations les moins bien expliquées : ST-PRIVAT (-3.4 °C), BUGEAT (-2.4 °C), CHATEAUMEILLANT (-2.2 °C), ORLEANS-INRAE (-2.2 °C), LAGOR (+2.3 °C), LARRAU (+2.8 °C), SOUM COUY-NIVOSE (+7.2 °C)

Départements dont l'écart restant sort de la marge (±2 erreurs types) : 5 sur 28 (≈ 1 attendu par hasard) — 56 -0.53 °C (14 st.), 23 -0.35 °C (18 st.), 53 -0.28 °C (10 st.), 36 +0.28 °C (20 st.), 64 +0.79 °C (30 st.).

Fiabilité estimée par nuit claire et calme, aux stations : ±2.4 °C brute → ±2.0 °C avec cette correction (→ ±1.5 °C au mieux avec l'étalonnage du pré).

## 4. Ce qui explique l'écart propre au lieu (nuits « mi-couverte »)

Stations avec au moins 10 nuits de ce type : 549. Chaque combinaison est vérifiée deux fois : en laissant chaque station de côté à tour de rôle, puis chaque département entier (plus sévère, c'est ce chiffre qui décide).

| Facteurs | Stations | Erreur sans correction | Avec (station de côté) | Avec (département de côté) | Gain (département) |
|---|---|---|---|---|---|
| relief | 549 | 0.68 °C | 0.53 °C | 0.53 °C | 21 % |
| relief, haut1km | 549 | 0.68 °C | 0.52 °C | 0.52 °C | 23 % |
| relief, foret | 549 | 0.68 °C | 0.50 °C | 0.50 °C | 26 % |
| relief, haut1km, foret | 549 | 0.68 °C | 0.49 °C | 0.49 °C | 27 % |
| relief, hauteur_eau, sable, foret | 457 | 0.69 °C | 0.49 °C | 0.49 °C | 28 % |
| relief, haut1km, hauteur_eau, sable, foret | 457 | 0.69 °C | 0.48 °C | 0.48 °C | 30 % |

Meilleure combinaison (département de côté) : **relief, haut1km, hauteur_eau, sable, foret** (coefficients : constante +0.073, relief +0.014, haut1km -0.563, hauteur_eau +0.010, sable -0.000, foret -0.011).

Stations les moins bien expliquées : ST-PRIVAT (-2.1 °C), CHATEAUMEILLANT (-1.8 °C), BUGEAT (-1.5 °C), L ILE D YEU (-1.4 °C), IRATY ORGAMBIDE (+1.3 °C), LARRAU (+1.6 °C), SOUM COUY-NIVOSE (+3.5 °C)

Départements dont l'écart restant sort de la marge (±2 erreurs types) : 1 sur 32 (≈ 2 attendu par hasard) — 22 -0.25 °C (18 st.).

Fiabilité estimée par nuit mi-couverte, aux stations : ±1.8 °C brute → ±1.7 °C avec cette correction (→ ±1.5 °C au mieux avec l'étalonnage du pré).

### Eau à relief égal : écart moyen selon la hauteur au-dessus du cours d'eau (nombre de stations)

| Position | 0-3 m | 3-10 m | 10-25 m | > 25 m |
|---|---|---|---|---|
| fond | -1.5 (46) | -1.2 (27) | -1.1 (19) | -0.7 (5) |
| léger contrebas | -0.9 (40) | -0.8 (29) | -0.6 (20) | -0.7 (6) |
| léger dessus | -0.4 (36) | -0.1 (34) | -0.2 (40) | -0.2 (13) |
| hauteur | -0.1 (7) | +0.1 (31) | +0.4 (35) | +0.5 (32) |

### Mer à relief égal : écart moyen selon la distance à la côte (nombre de stations)

| Position | < 1 km | 1-3 km | 3-10 km | 10-25 km |
|---|---|---|---|---|
| en creux | -0.9 (10) | -0.3 (4) | -1.1 (9) | -1.1 (172) |
| en hauteur | -0.3 (11) | -0.2 (8) | +0.1 (26) | +0.0 (185) |

## Prudence

- Les stations Météo-France servent au modèle de prévision pour se recaler : l'erreur à un endroit sans station est probablement plus grande.
- Les prévisions archivées sont les premières heures de chaque prévision ; l'app utilise une prévision faite la veille, un peu moins juste.
- Les groupes de moins de 10 stations sont des pistes, pas des conclusions.
