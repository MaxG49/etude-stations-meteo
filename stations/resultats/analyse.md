# Étude des stations — point d'avancement

- Stations avec au moins un hiver complet : **257** sur 257 retenues ; heures comparées : **2 797 873**
- Période : 01/11/2023 → 31/03/2026

## 1. Situations courantes (≈ 95 % des heures d'hiver)

| Situation | Part | Écart moyen | Lieux : 10 % les plus froids → 10 % les plus chauds |
|---|---|---|---|
| nuit · couvert · vent modéré · sec | 20.9 % | +0.1 °C | -0.0 → +0.3 °C |
| jour · couvert · vent modéré · sec | 16.5 % | +0.1 °C | +0.0 → +0.3 °C |
| nuit · couvert · calme · sec | 15.6 % | +0.1 °C | -0.3 → +0.5 °C |
| jour · couvert · calme · sec | 8.1 % | +0.2 °C | -0.0 → +0.3 °C |
| nuit · clair · vent modéré · sec | 5.2 % | +0.1 °C | -0.3 → +0.4 °C |
| nuit · clair · calme · sec | 5.1 % | -0.1 °C | -1.0 → +0.8 °C |
| nuit · couvert · vent fort · sec | 4.5 % | +0.0 °C | -0.1 → +0.2 °C |
| jour · couvert · vent fort · sec | 4.2 % | +0.1 °C | -0.0 → +0.2 °C |
| jour · clair · vent modéré · sec | 4.0 % | +0.3 °C | +0.1 → +0.5 °C |
| jour · clair · calme · sec | 2.1 % | +0.2 °C | -0.1 → +0.6 °C |
| jour · mi-couvert · vent modéré · sec | 1.7 % | +0.2 °C | +0.0 → +0.4 °C |
| nuit · couvert · vent modéré · pluie | 1.7 % | -0.0 °C | -0.2 → +0.1 °C |
| nuit · mi-couvert · vent modéré · sec | 1.7 % | +0.1 °C | -0.1 → +0.4 °C |
| nuit · couvert · vent fort · pluie | 1.4 % | -0.1 °C | -0.3 → +0.0 °C |
| jour · couvert · vent modéré · pluie | 1.4 % | -0.0 °C | -0.2 → +0.1 °C |
| nuit · mi-couvert · calme · sec | 1.3 % | +0.0 °C | -0.7 → +0.7 °C |

Situations rares écartées (4.7 % des heures) : jour · couvert · vent fort · pluie, jour · mi-couvert · calme · sec, jour · clair · vent fort · sec, nuit · clair · vent fort · sec, jour · mi-couvert · vent fort · sec, nuit · couvert · calme · pluie, nuit · mi-couvert · vent fort · sec, jour · couvert · calme · pluie, jour · mi-couvert · vent fort · pluie, nuit · mi-couvert · vent fort · pluie, jour · mi-couvert · vent modéré · pluie, jour · clair · vent modéré · pluie…

## 2. Minimum de la nuit (valeur qui décide du conseil la nuit)

| Type de nuit | Nuits | Écart moyen | Erreur 9 fois sur 10 | Part propre au lieu (écart type entre stations) | Part du jour (écart type au sein d'une station) |
|---|---|---|---|---|---|
| claire et calme | 5369 | -0.44 °C | ±2.1 °C | 0.94 °C | 0.84 °C |
| mi-couverte | 24137 | -0.10 °C | ±1.7 °C | 0.58 °C | 0.87 °C |
| couverte ou ventée | 86312 | +0.00 °C | ±1.2 °C | 0.26 °C | 0.70 °C |

Toutes nuits : erreur 9 fois sur 10 ±1.4 °C.

## 3. Ce qui explique l'écart propre au lieu (nuits claires et calmes)

Stations avec au moins 10 nuits claires et calmes : 227. Chaque combinaison est vérifiée en laissant chaque station de côté à tour de rôle.

| Facteurs | Erreur sans correction | Avec correction | Gain |
|---|---|---|---|
| relief | 0.86 °C | 0.65 °C | 25 % |
| relief, pres_eau | 0.86 °C | 0.65 °C | 25 % |
| relief, hauteur_eau | 0.86 °C | 0.65 °C | 25 % |
| relief, sable | 0.86 °C | 0.65 °C | 24 % |
| relief, foret | 0.86 °C | 0.62 °C | 28 % |
| relief, lande | 0.86 °C | 0.64 °C | 25 % |
| relief, hauteur_eau, sable, foret | 0.86 °C | 0.61 °C | 29 % |
| relief, hauteur_eau, sable, foret, lande | 0.86 °C | 0.62 °C | 28 % |

Meilleure combinaison : **relief, foret** (coefficients : constante -0.292, relief +0.039, foret -0.014).

Stations les moins bien expliquées : CHATEAUMEILLANT (-2.1 °C), ORLEANS-INRAE (-1.9 °C), PLOERDUT (-1.8 °C), ROMORANTIN (-1.8 °C), ST-GAULTIER (+1.3 °C), EPINEUIL (+1.4 °C), ST-CHRISTOPHE (+1.4 °C)

Fiabilité estimée par nuit claire et calme, aux stations : ±2.1 °C brute → ±1.7 °C avec cette correction (→ ±1.4 °C au mieux avec l'étalonnage du pré).

### Eau à relief égal : écart moyen selon la hauteur au-dessus du cours d'eau (nombre de stations)

| Position | 0-3 m | 3-10 m | 10-25 m | > 25 m |
|---|---|---|---|---|
| fond | -1.2 (23) | -1.4 (12) | -0.4 (5) | -1.8 (1) |
| léger contrebas | -0.8 (29) | -0.6 (17) | -0.8 (13) | — |
| léger dessus | -0.3 (20) | -0.1 (20) | -0.1 (24) | +0.0 (5) |
| hauteur | -0.1 (5) | +0.2 (17) | +0.3 (16) | +0.5 (18) |

## Prudence

- Les stations Météo-France servent au modèle de prévision pour se recaler : l'erreur à un endroit sans station est probablement plus grande.
- Les prévisions archivées sont les premières heures de chaque prévision ; l'app utilise une prévision faite la veille, un peu moins juste.
- Les groupes de moins de 10 stations sont des pistes, pas des conclusions.
