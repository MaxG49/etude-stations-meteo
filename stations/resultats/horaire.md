# Correction heure par heure et effet sur les décisions

Version du 2026-12-10. 337 stations (régions complètes, hors montagne), 151834 nuits d'hiver. Tout est mesuré sur des départements mis de côté. Lancé à la main (horaire.py), aucun appel Open-Meteo.

## 1. Effet sur les décisions (ressenti du minimum de la nuit, cheval sans couverture)

Stations avec vent mesuré, nuits de vraie pluie mises à part. Une « bande » = 2,5 °C (largeur d'une bande de confort de nuit des seuils de décision d'une app de conseil) ; seuil = 0 °C de ressenti. Correction appliquée à chaque heure de nuit avec le P moyen de la nuit et la rampe (variante retenue) ; les autres variantes sont dans horaire.json (produit à chaque lancement).

| Type de nuit | Nuits | Ressenti ±90 % brut → corrigé | Écart > demi-bande (1,25 °C) | Écart > bande (2,5 °C) | Prévu ≥ 0, réel < 0 | Prévu < 0, réel ≥ 0 | Prévu entre 0 et 2,5 → réel < 0 | La correction change le côté de 0 | … et a raison |
|---|---|---|---|---|---|---|---|---|---|
| claire et calme | 2319 | ±2.17 → ±1.98 | 30.9 → 29.2 % | 6.7 → 4.4 % | 2.0 → 1.7 % | 3.1 → 2.6 % | 25.0 → 21.1 % | 2.5 % | 65.5 % |
| mi-couverte | 11709 | ±1.81 → ±1.73 | 23.4 → 21.8 % | 3.4 → 3.0 % | 1.9 → 2.0 % | 4.9 → 4.3 % | 11.7 → 12.3 % | 2.0 % | 61.3 % |
| couverte ou ventée | 40182 | ±1.36 → ±1.34 | 12.2 → 11.9 % | 1.2 → 1.1 % | 1.4 → 1.6 % | 3.3 → 2.9 % | 7.1 → 8.5 % | 1.0 % | 59.1 % |
| toutes | 54210 | ±1.51 → ±1.47 | 15.4 → 14.7 % | 1.9 → 1.6 % | 1.5 → 1.7 % | 3.7 → 3.2 % | 8.3 → 9.4 % | 1.2 % | 60.4 % |

## 2. Profil horaire de l'écart (mesure − prévision, °C), depuis le coucher du soleil

| Type / terrain | h0 | h1 | h2 | h3 | h4 | h5 | h6 | h7 | h8 | h9 | h10 | h11 | h12 | h13 | h14 | h15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| claire et calme / creux | -0.2 | -0.6 | -0.8 | -0.9 | -1.0 | -1.1 | -1.1 | -1.1 | -1.1 | -1.1 | -1.1 | -1.1 | -1.0 | -0.8 | -0.8 | -1.1 |
| claire et calme / hauteur | +0.3 | +0.5 | +0.7 | +0.7 | +0.7 | +0.7 | +0.6 | +0.6 | +0.6 | +0.6 | +0.5 | +0.5 | +0.5 | +0.4 | +0.3 | +0.5 |
| claire et calme / plat | +0.0 | -0.0 | -0.0 | -0.1 | -0.1 | -0.2 | -0.2 | -0.2 | -0.3 | -0.3 | -0.3 | -0.3 | -0.3 | -0.3 | -0.4 | -0.1 |
| couverte ou ventée / creux | -0.1 | -0.0 | -0.0 | +0.0 | +0.0 | +0.0 | +0.1 | +0.0 | +0.0 | +0.0 | +0.0 | +0.0 | +0.0 | +0.0 | +0.1 | +0.0 |
| couverte ou ventée / hauteur | +0.0 | +0.1 | +0.2 | +0.2 | +0.2 | +0.2 | +0.2 | +0.2 | +0.2 | +0.1 | +0.1 | +0.1 | +0.1 | +0.1 | +0.1 | +0.0 |
| couverte ou ventée / plat | -0.0 | +0.1 | +0.1 | +0.1 | +0.1 | +0.2 | +0.2 | +0.1 | +0.1 | +0.1 | +0.1 | +0.1 | +0.1 | +0.1 | +0.1 | +0.1 |
| mi-couverte / creux | -0.1 | -0.2 | -0.2 | -0.2 | -0.3 | -0.3 | -0.3 | -0.3 | -0.3 | -0.3 | -0.3 | -0.3 | -0.3 | -0.3 | -0.3 | -0.3 |
| mi-couverte / hauteur | +0.2 | +0.3 | +0.4 | +0.4 | +0.4 | +0.5 | +0.5 | +0.4 | +0.4 | +0.4 | +0.4 | +0.4 | +0.4 | +0.3 | +0.3 | +0.3 |
| mi-couverte / plat | +0.0 | +0.1 | +0.1 | +0.2 | +0.1 | +0.1 | +0.1 | +0.1 | +0.1 | +0.1 | +0.1 | +0.1 | +0.1 | +0.0 | +0.0 | +0.1 |

Terrain : creux = relief à 2 km ≤ −10 m, hauteur ≥ +10 m, plat entre les deux.

### Erreur horaire selon la façon d'appliquer la correction (écart type / ±90 %, °C)

| Variante | claire et calme | mi-couverte | couverte ou ventée | toutes |
|---|---|---|---|---|
| sans correction | 1.33 / ±2.2 | 0.991 / ±1.6 | 0.689 / ±1.1 | 0.796 / ±1.3 |
| même correction à chaque heure, P moyen de la nuit | 1.184 / ±1.93 | 0.962 / ±1.57 | 0.683 / ±1.07 | 0.774 / ±1.25 |
| même correction à chaque heure, P de l'heure | 1.199 / ±1.95 | 0.994 / ±1.63 | 0.691 / ±1.09 | 0.789 / ±1.27 |
| correction × facteur(heure), P moyen | 1.15 / ±1.87 | 0.948 / ±1.55 | 0.681 / ±1.07 | 0.767 / ±1.24 |
| correction × rampe (¼, ½, ¾ puis 1), P moyen | 1.16 / ±1.88 | 0.955 / ±1.56 | 0.682 / ±1.07 | 0.77 / ±1.24 |
| correction × facteur(heure), P de l'heure | 1.164 / ±1.89 | 0.955 / ±1.56 | 0.683 / ±1.07 | 0.771 / ±1.24 |

Facteur par heure depuis le coucher (toutes nuits, P de l'heure) : h0 0.26, h1 0.42, h2 0.50, h3 0.55, h4 0.58, h5 0.58, h6 0.61, h7 0.60, h8 0.60, h9 0.61, h10 0.62, h11 0.61, h12 0.60, h13 0.50, h14 0.52, h15 0.39.

Facteur par heure depuis le coucher (P moyen) : h0 0.26, h1 0.51, h2 0.63, h3 0.70, h4 0.74, h5 0.78, h6 0.81, h7 0.81, h8 0.80, h9 0.78, h10 0.77, h11 0.75, h12 0.70, h13 0.59, h14 0.60, h15 0.42.

## 3. Erreur sur le minimum de la nuit (±90 %, °C) quand la correction est appliquée heure par heure

| Variante | claire et calme | mi-couverte | couverte ou ventée | toutes |
|---|---|---|---|---|
| sans correction | ±2.2 | ±1.7 | ±1.2 | ±1.4 |
| même correction, P moyen | ±1.77 | ±1.56 | ±1.17 | ±1.31 |
| même correction, P de l'heure | ±1.81 | ±1.62 | ±1.19 | ±1.34 |
| × facteur(heure), P moyen | ±1.79 | ±1.57 | ±1.18 | ±1.31 |
| × facteur(heure), P de l'heure | ±1.82 | ±1.59 | ±1.18 | ±1.33 |
| × rampe, P moyen | ±1.78 | ±1.56 | ±1.17 | ±1.3 |

## 4. Matin (heures après le lever du soleil)

Écart moyen (°C) :

| Nuit précédente / terrain | +1 h | +2 h | +3 h | +4 h |
|---|---|---|---|---|
| claire et calme / creux | -0.85 | -0.31 | +0.22 | +0.47 |
| claire et calme / plat | -0.12 | +0.30 | +0.43 | +0.44 |
| claire et calme / hauteur | +0.56 | +0.71 | +0.58 | +0.49 |
| mi-couverte / creux | -0.22 | +0.06 | +0.30 | +0.42 |
| mi-couverte / plat | +0.16 | +0.35 | +0.39 | +0.39 |
| mi-couverte / hauteur | +0.44 | +0.47 | +0.41 | +0.37 |
| couverte ou ventée / creux | +0.04 | +0.10 | +0.19 | +0.25 |
| couverte ou ventée / plat | +0.11 | +0.15 | +0.18 | +0.20 |
| couverte ou ventée / hauteur | +0.15 | +0.16 | +0.16 | +0.17 |

Part de la correction de nuit qui reste (facteur, toutes nuits) : +1 h 0.64, +2 h 0.31, +3 h -0.03, +4 h -0.22.

Erreur ±90 % (°C) par heure après le lever :

| Variante | Type | +1 h | +2 h | +3 h | +4 h |
|---|---|---|---|---|---|
| sans correction | claire et calme | ±2.2 | ±2.0 | ±1.8 | ±1.7 |
| sans correction | mi-couverte | ±1.7 | ±1.5 | ±1.4 | ±1.5 |
| sans correction | couverte ou ventée | ±1.1 | ±1.0 | ±1.0 | ±1.1 |
| sans correction | toutes | ±1.3 | ±1.2 | ±1.1 | ±1.2 |
| correction de nuit gardée en entier | claire et calme | ±2.02 | ±2.13 | ±2.36 | ±2.53 |
| correction de nuit gardée en entier | mi-couverte | ±1.65 | ±1.61 | ±1.65 | ±1.76 |
| correction de nuit gardée en entier | couverte ou ventée | ±1.07 | ±0.98 | ±0.99 | ±1.09 |
| correction de nuit gardée en entier | toutes | ±1.28 | ±1.21 | ±1.23 | ±1.33 |
| correction × facteur(heure après le lever) | claire et calme | ±1.99 | ±1.89 | ±1.78 | ±1.72 |
| correction × facteur(heure après le lever) | mi-couverte | ±1.63 | ±1.52 | ±1.43 | ±1.5 |
| correction × facteur(heure après le lever) | couverte ou ventée | ±1.06 | ±0.96 | ±1.0 | ±1.07 |
| correction × facteur(heure après le lever) | toutes | ±1.26 | ±1.15 | ±1.1 | ±1.19 |
