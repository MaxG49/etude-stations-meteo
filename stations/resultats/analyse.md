# Étude des stations — point d'avancement

- Stations avec au moins un hiver complet : **337** sur 337 retenues ; heures comparées : **3 667 974**
- Période : 01/11/2023 → 31/03/2026

## 1. Situations courantes (≈ 95 % des heures d'hiver)

| Situation | Part | Écart moyen | Lieux : 10 % les plus froids → 10 % les plus chauds |
|---|---|---|---|
| nuit · couvert · vent modéré · sec | 21.1 % | +0.1 °C | -0.0 → +0.3 °C |
| jour · couvert · vent modéré · sec | 16.5 % | +0.1 °C | +0.0 → +0.3 °C |
| nuit · couvert · calme · sec | 15.0 % | +0.1 °C | -0.3 → +0.5 °C |
| jour · couvert · calme · sec | 7.7 % | +0.1 °C | -0.0 → +0.3 °C |
| nuit · clair · vent modéré · sec | 5.1 % | +0.1 °C | -0.3 → +0.5 °C |
| nuit · couvert · vent fort · sec | 5.1 % | +0.0 °C | -0.1 → +0.2 °C |
| nuit · clair · calme · sec | 5.0 % | -0.1 °C | -1.1 → +0.9 °C |
| jour · couvert · vent fort · sec | 4.5 % | +0.1 °C | -0.0 → +0.2 °C |
| jour · clair · vent modéré · sec | 4.0 % | +0.3 °C | +0.1 → +0.5 °C |
| jour · clair · calme · sec | 2.0 % | +0.2 °C | -0.1 → +0.6 °C |
| jour · mi-couvert · vent modéré · sec | 1.7 % | +0.2 °C | +0.0 → +0.4 °C |
| nuit · mi-couvert · vent modéré · sec | 1.7 % | +0.1 °C | -0.1 → +0.4 °C |
| nuit · couvert · vent modéré · pluie | 1.7 % | -0.0 °C | -0.2 → +0.1 °C |
| nuit · couvert · vent fort · pluie | 1.4 % | -0.1 °C | -0.3 → +0.0 °C |
| jour · couvert · vent modéré · pluie | 1.4 % | -0.0 °C | -0.2 → +0.1 °C |
| nuit · mi-couvert · calme · sec | 1.2 % | +0.1 °C | -0.6 → +0.8 °C |

Situations rares écartées (4.9 % des heures) : jour · couvert · vent fort · pluie, jour · clair · vent fort · sec, jour · mi-couvert · calme · sec, nuit · clair · vent fort · sec, jour · mi-couvert · vent fort · sec, nuit · couvert · calme · pluie, nuit · mi-couvert · vent fort · sec, jour · couvert · calme · pluie, jour · mi-couvert · vent fort · pluie, nuit · mi-couvert · vent fort · pluie, jour · mi-couvert · vent modéré · pluie, nuit · mi-couvert · vent modéré · pluie…

## 2. Minimum de la nuit (valeur qui décide du conseil la nuit)

| Type de nuit | Nuits | Écart moyen | Erreur 9 fois sur 10 | Part propre au lieu (écart type entre stations) | Part du jour (écart type au sein d'une station) |
|---|---|---|---|---|---|
| claire et calme | 6893 | -0.46 °C | ±2.2 °C | 0.98 °C | 0.87 °C |
| mi-couverte | 31165 | -0.08 °C | ±1.7 °C | 0.60 °C | 0.89 °C |
| couverte ou ventée | 113776 | +0.02 °C | ±1.2 °C | 0.26 °C | 0.70 °C |

Toutes nuits : erreur 9 fois sur 10 ±1.4 °C.

## 3. Ce qui explique l'écart propre au lieu (nuits claires et calmes)

Stations avec au moins 10 nuits claires et calmes : 297. Chaque combinaison est vérifiée deux fois : en laissant chaque station de côté à tour de rôle, puis chaque département entier (plus sévère, c'est ce chiffre qui décide).

| Facteurs | Stations | Erreur sans correction | Avec (station de côté) | Avec (département de côté) | Gain (département) |
|---|---|---|---|---|---|
| relief | 297 | 0.92 °C | 0.66 °C | 0.66 °C | 29 % |
| relief, pres_eau | 297 | 0.92 °C | 0.66 °C | 0.66 °C | 29 % |
| relief, hauteur_eau | 294 | 0.93 °C | 0.66 °C | 0.66 °C | 29 % |
| relief, sable | 253 | 0.94 °C | 0.67 °C | 0.67 °C | 28 % |
| relief, foret | 297 | 0.92 °C | 0.64 °C | 0.64 °C | 31 % |
| relief, lande | 297 | 0.92 °C | 0.66 °C | 0.66 °C | 29 % |
| relief, mer | 85 | 0.83 °C | 0.61 °C | 0.62 °C | 25 % |
| relief, cote | 85 | 0.83 °C | 0.60 °C | 0.62 °C | 25 % |
| relief, foret, mer | 85 | 0.83 °C | 0.60 °C | 0.61 °C | 27 % |
| relief, hauteur_eau, sable, foret | 251 | 0.94 °C | 0.64 °C | 0.64 °C | 32 % |
| relief, hauteur_eau, sable, foret, lande | 251 | 0.94 °C | 0.64 °C | 0.64 °C | 32 % |

Meilleure combinaison (département de côté) : **relief, hauteur_eau, sable, foret** (coefficients : constante -0.579, relief +0.040, hauteur_eau +0.008, sable +0.009, foret -0.017).

Stations les moins bien expliquées : CHATEAUMEILLANT (-2.2 °C), ROMORANTIN (-1.9 °C), ORLEANS-INRAE (-1.8 °C), PLOERDUT (-1.7 °C), FRESNAYE-AU-SAUVAGE_SAPC (+1.4 °C), PIERREFITTE CIN_SAPC (+1.4 °C), BELLEME_SAPC (+1.8 °C)

Fiabilité estimée par nuit claire et calme, aux stations : ±2.2 °C brute → ±1.8 °C avec cette correction (→ ±1.4 °C au mieux avec l'étalonnage du pré).

### Eau à relief égal : écart moyen selon la hauteur au-dessus du cours d'eau (nombre de stations)

| Position | 0-3 m | 3-10 m | 10-25 m | > 25 m |
|---|---|---|---|---|
| fond | -1.4 (32) | -1.4 (18) | -0.3 (8) | -1.0 (3) |
| léger contrebas | -0.8 (33) | -0.6 (22) | -0.6 (17) | -1.0 (2) |
| léger dessus | -0.3 (21) | -0.1 (28) | -0.1 (29) | +0.0 (10) |
| hauteur | -0.1 (5) | +0.2 (21) | +0.6 (24) | +0.6 (21) |

### Mer à relief égal : écart moyen selon la distance à la côte (nombre de stations)

| Position | < 1 km | 1-3 km | 3-10 km | 10-25 km | > 25 km |
|---|---|---|---|---|---|
| en creux | -0.9 (9) | -0.6 (2) | -1.2 (6) | -0.9 (14) | -1.0 (2) |
| en hauteur | -0.4 (8) | -0.3 (5) | +0.0 (19) | -0.1 (17) | +0.7 (3) |

## Prudence

- Les stations Météo-France servent au modèle de prévision pour se recaler : l'erreur à un endroit sans station est probablement plus grande.
- Les prévisions archivées sont les premières heures de chaque prévision ; l'app utilise une prévision faite la veille, un peu moins juste.
- Les groupes de moins de 10 stations sont des pistes, pas des conclusions.
