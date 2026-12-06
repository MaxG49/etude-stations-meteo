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

## 3. Ce qui explique l'écart propre au lieu (nuits claires et calmes)

Stations avec au moins 10 nuits claires et calmes : 388. Chaque combinaison est vérifiée deux fois : en laissant chaque station de côté à tour de rôle, puis chaque département entier (plus sévère, c'est ce chiffre qui décide).

| Facteurs | Stations | Erreur sans correction | Avec (station de côté) | Avec (département de côté) | Gain (département) |
|---|---|---|---|---|---|
| relief | 388 | 0.98 °C | 0.74 °C | 0.75 °C | 24 % |
| relief, pres_eau | 388 | 0.98 °C | 0.74 °C | 0.74 °C | 24 % |
| relief, hauteur_eau | 384 | 0.98 °C | 0.74 °C | 0.74 °C | 24 % |
| relief, sable | 337 | 1.00 °C | 0.75 °C | 0.75 °C | 25 % |
| relief, foret | 388 | 0.98 °C | 0.71 °C | 0.71 °C | 27 % |
| relief, lande | 388 | 0.98 °C | 0.74 °C | 0.74 °C | 24 % |
| relief, mer | 114 | 0.79 °C | 0.61 °C | 0.63 °C | 21 % |
| relief, cote | 114 | 0.79 °C | 0.61 °C | 0.63 °C | 21 % |
| relief, foret, mer | 114 | 0.79 °C | 0.61 °C | 0.62 °C | 22 % |
| relief, hauteur_eau, sable, foret | 334 | 1.00 °C | 0.71 °C | 0.71 °C | 29 % |
| relief, hauteur_eau, sable, foret, lande | 334 | 1.00 °C | 0.71 °C | 0.71 °C | 29 % |

Meilleure combinaison (département de côté) : **relief, hauteur_eau, sable, foret** (coefficients : constante -0.421, relief +0.035, hauteur_eau +0.008, sable +0.001, foret -0.015).

Stations les moins bien expliquées : ST-PRIVAT (-3.6 °C), BUGEAT (-2.2 °C), CHATEAUMEILLANT (-2.1 °C), BERGERAC (-1.8 °C), CAZAUX (+1.5 °C), BELLEME_SAPC (+1.7 °C), TULLE (+2.0 °C)

Fiabilité estimée par nuit claire et calme, aux stations : ±2.4 °C brute → ±1.9 °C avec cette correction (→ ±1.5 °C au mieux avec l'étalonnage du pré).

### Eau à relief égal : écart moyen selon la hauteur au-dessus du cours d'eau (nombre de stations)

| Position | 0-3 m | 3-10 m | 10-25 m | > 25 m |
|---|---|---|---|---|
| fond | -1.5 (40) | -1.2 (24) | -1.2 (16) | -0.9 (4) |
| léger contrebas | -0.9 (39) | -0.8 (27) | -0.6 (19) | -1.1 (4) |
| léger dessus | -0.4 (32) | -0.1 (34) | -0.2 (37) | -0.2 (12) |
| hauteur | -0.1 (7) | +0.0 (28) | +0.4 (32) | +0.5 (29) |

### Mer à relief égal : écart moyen selon la distance à la côte (nombre de stations)

| Position | < 1 km | 1-3 km | 3-10 km | 10-25 km | > 25 km |
|---|---|---|---|---|---|
| en creux | -0.9 (9) | -0.3 (4) | -1.2 (8) | -0.9 (16) | -0.9 (5) |
| en hauteur | -0.4 (8) | -0.3 (7) | +0.0 (25) | -0.2 (25) | +0.1 (7) |

## Prudence

- Les stations Météo-France servent au modèle de prévision pour se recaler : l'erreur à un endroit sans station est probablement plus grande.
- Les prévisions archivées sont les premières heures de chaque prévision ; l'app utilise une prévision faite la veille, un peu moins juste.
- Les groupes de moins de 10 stations sont des pistes, pas des conclusions.
