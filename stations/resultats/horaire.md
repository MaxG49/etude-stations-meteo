# Correction heure par heure et effet sur les décisions

Version du 2026-12-16. 775 stations (régions complètes, hors montagne), 349198 nuits d'hiver. Tout est mesuré sur des départements mis de côté. Lancé à la main (horaire.py), aucun appel Open-Meteo.

## 1. Effet sur les décisions (ressenti du minimum de la nuit, cheval sans couverture)

Stations avec vent mesuré, nuits de vraie pluie mises à part. Une « bande » = 2,5 °C (largeur d'une bande de confort de nuit des seuils de décision d'une app de conseil) ; seuil = 0 °C de ressenti. Correction appliquée à chaque heure de nuit avec le P moyen de la nuit et la rampe (variante retenue) ; les autres variantes sont dans horaire.json (produit à chaque lancement).

| Type de nuit | Nuits | Ressenti ±90 % brut → corrigé | Écart > demi-bande (1,25 °C) | Écart > bande (2,5 °C) | Prévu ≥ 0, réel < 0 | Prévu < 0, réel ≥ 0 | Prévu entre 0 et 2,5 → réel < 0 | La correction change le côté de 0 | … et a raison |
|---|---|---|---|---|---|---|---|---|---|
| claire et calme | 7574 | ±2.35 → ±2.07 | 35.0 → 30.6 % | 8.4 → 5.3 % | 1.9 → 1.4 % | 2.9 → 2.9 % | 26.7 → 20.4 % | 1.8 % | 64.0 % |
| mi-couverte | 28208 | ±1.88 → ±1.8 | 24.5 → 23.2 % | 4.0 → 3.3 % | 2.0 → 2.0 % | 4.3 → 4.1 % | 13.4 → 13.2 % | 1.8 % | 58.1 % |
| couverte ou ventée | 93081 | ±1.47 → ±1.45 | 14.5 → 14.1 % | 1.8 → 1.6 % | 1.6 → 1.9 % | 3.4 → 3.0 % | 7.7 → 9.1 % | 1.1 % | 57.3 % |
| toutes | 128863 | ±1.63 → ±1.58 | 17.9 → 17.0 % | 2.6 → 2.2 % | 1.7 → 1.9 % | 3.6 → 3.2 % | 9.1 → 10.1 % | 1.3 % | 58.1 % |

La correction déplace la prévision de plus d'une demi-bande : 8.5 % des nuits claires et calmes, 0.5 % des mi-couvertes, 0 % des couvertes ou ventées.

## 2. Profil horaire de l'écart (mesure − prévision, °C), depuis le coucher du soleil

| Type / terrain | h0 | h1 | h2 | h3 | h4 | h5 | h6 | h7 | h8 | h9 | h10 | h11 | h12 | h13 | h14 | h15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| claire et calme / creux | -0.3 | -0.6 | -0.8 | -0.9 | -1.0 | -1.1 | -1.1 | -1.1 | -1.1 | -1.2 | -1.2 | -1.2 | -1.1 | -0.9 | -0.9 | -0.8 |
| claire et calme / hauteur | +0.4 | +0.6 | +0.7 | +0.7 | +0.7 | +0.7 | +0.6 | +0.6 | +0.6 | +0.5 | +0.5 | +0.4 | +0.4 | +0.3 | +0.2 | +0.4 |
| claire et calme / plat | -0.1 | -0.2 | -0.2 | -0.2 | -0.3 | -0.3 | -0.4 | -0.4 | -0.4 | -0.4 | -0.4 | -0.5 | -0.4 | -0.5 | -0.5 | -0.2 |
| couverte ou ventée / creux | -0.1 | -0.1 | -0.0 | -0.0 | -0.0 | +0.0 | +0.0 | -0.0 | -0.0 | -0.0 | -0.0 | -0.0 | +0.0 | +0.0 | +0.1 | +0.1 |
| couverte ou ventée / hauteur | +0.1 | +0.2 | +0.2 | +0.2 | +0.3 | +0.3 | +0.3 | +0.2 | +0.2 | +0.2 | +0.2 | +0.2 | +0.2 | +0.2 | +0.2 | +0.2 |
| couverte ou ventée / plat | -0.1 | +0.0 | +0.1 | +0.1 | +0.1 | +0.1 | +0.1 | +0.1 | +0.1 | +0.1 | +0.1 | +0.1 | +0.1 | +0.1 | +0.1 | +0.2 |
| mi-couverte / creux | -0.1 | -0.2 | -0.3 | -0.3 | -0.3 | -0.3 | -0.3 | -0.4 | -0.4 | -0.4 | -0.4 | -0.4 | -0.3 | -0.3 | -0.3 | -0.2 |
| mi-couverte / hauteur | +0.2 | +0.3 | +0.4 | +0.5 | +0.5 | +0.5 | +0.5 | +0.4 | +0.4 | +0.4 | +0.4 | +0.4 | +0.4 | +0.3 | +0.3 | +0.3 |
| mi-couverte / plat | -0.1 | -0.0 | +0.1 | +0.1 | +0.1 | +0.1 | +0.1 | +0.1 | +0.0 | +0.0 | +0.0 | +0.0 | +0.0 | +0.0 | -0.0 | +0.1 |

Terrain : creux = relief à 2 km ≤ −10 m, hauteur ≥ +10 m, plat entre les deux.

### Erreur horaire selon la façon d'appliquer la correction (écart type / ±90 %, °C)

| Variante | claire et calme | mi-couverte | couverte ou ventée | toutes |
|---|---|---|---|---|
| sans correction | 1.443 / ±2.4 | 1.062 / ±1.7 | 0.766 / ±1.2 | 0.884 / ±1.4 |
| même correction à chaque heure, P moyen de la nuit | 1.286 / ±2.1 | 1.032 / ±1.69 | 0.759 / ±1.2 | 0.858 / ±1.39 |
| même correction à chaque heure, P de l'heure | 1.302 / ±2.12 | 1.066 / ±1.75 | 0.768 / ±1.21 | 0.874 / ±1.41 |
| correction × facteur(heure), P moyen | 1.247 / ±2.03 | 1.017 / ±1.66 | 0.756 / ±1.2 | 0.849 / ±1.38 |
| correction × rampe (¼, ½, ¾ puis 1), P moyen | 1.26 / ±2.06 | 1.025 / ±1.68 | 0.758 / ±1.2 | 0.854 / ±1.38 |
| correction × facteur(heure), P de l'heure | 1.261 / ±2.05 | 1.025 / ±1.68 | 0.759 / ±1.2 | 0.854 / ±1.38 |

Facteur par heure depuis le coucher (toutes nuits, P de l'heure) : h0 0.29, h1 0.43, h2 0.50, h3 0.55, h4 0.57, h5 0.58, h6 0.61, h7 0.61, h8 0.61, h9 0.62, h10 0.65, h11 0.64, h12 0.61, h13 0.52, h14 0.53, h15 0.35.

Facteur par heure depuis le coucher (P moyen) : h0 0.30, h1 0.52, h2 0.61, h3 0.68, h4 0.72, h5 0.75, h6 0.78, h7 0.78, h8 0.78, h9 0.78, h10 0.78, h11 0.76, h12 0.71, h13 0.59, h14 0.60, h15 0.37.

## 3. Erreur sur le minimum de la nuit (±90 %, °C) quand la correction est appliquée heure par heure

| Variante | claire et calme | mi-couverte | couverte ou ventée | toutes |
|---|---|---|---|---|
| sans correction | ±2.4 | ±1.8 | ±1.3 | ±1.5 |
| même correction, P moyen | ±1.91 | ±1.65 | ±1.28 | ±1.42 |
| même correction, P de l'heure | ±1.94 | ±1.71 | ±1.31 | ±1.46 |
| × facteur(heure), P moyen | ±1.94 | ±1.66 | ±1.29 | ±1.43 |
| × facteur(heure), P de l'heure | ±1.97 | ±1.69 | ±1.3 | ±1.45 |
| × rampe, P moyen | ±1.91 | ±1.65 | ±1.28 | ±1.42 |

## 4. Matin (heures après le lever du soleil)

Écart moyen (°C) :

| Nuit précédente / terrain | +1 h | +2 h | +3 h | +4 h |
|---|---|---|---|---|
| claire et calme / creux | -1.00 | -0.42 | +0.11 | +0.39 |
| claire et calme / plat | -0.26 | +0.22 | +0.38 | +0.42 |
| claire et calme / hauteur | +0.53 | +0.69 | +0.57 | +0.48 |
| mi-couverte / creux | -0.28 | -0.00 | +0.24 | +0.36 |
| mi-couverte / plat | +0.12 | +0.32 | +0.38 | +0.37 |
| mi-couverte / hauteur | +0.45 | +0.49 | +0.42 | +0.35 |
| couverte ou ventée / creux | +0.01 | +0.08 | +0.16 | +0.21 |
| couverte ou ventée / plat | +0.10 | +0.15 | +0.17 | +0.18 |
| couverte ou ventée / hauteur | +0.21 | +0.20 | +0.18 | +0.16 |

Part de la correction de nuit qui reste (facteur, toutes nuits) : +1 h 0.66, +2 h 0.31, +3 h -0.03, +4 h -0.22.

Erreur ±90 % (°C) par heure après le lever :

| Variante | Type | +1 h | +2 h | +3 h | +4 h |
|---|---|---|---|---|---|
| sans correction | claire et calme | ±2.4 | ±2.0 | ±1.8 | ±1.8 |
| sans correction | mi-couverte | ±1.8 | ±1.6 | ±1.5 | ±1.5 |
| sans correction | couverte ou ventée | ±1.2 | ±1.0 | ±1.0 | ±1.1 |
| sans correction | toutes | ±1.4 | ±1.3 | ±1.2 | ±1.3 |
| correction de nuit gardée en entier | claire et calme | ±2.15 | ±2.24 | ±2.49 | ±2.69 |
| correction de nuit gardée en entier | mi-couverte | ±1.73 | ±1.69 | ±1.75 | ±1.85 |
| correction de nuit gardée en entier | couverte ou ventée | ±1.17 | ±1.06 | ±1.06 | ±1.17 |
| correction de nuit gardée en entier | toutes | ±1.4 | ±1.33 | ±1.34 | ±1.45 |
| correction × facteur(heure après le lever) | claire et calme | ±2.1 | ±1.96 | ±1.8 | ±1.75 |
| correction × facteur(heure après le lever) | mi-couverte | ±1.71 | ±1.58 | ±1.5 | ±1.53 |
| correction × facteur(heure après le lever) | couverte ou ventée | ±1.16 | ±1.04 | ±1.0 | ±1.12 |
| correction × facteur(heure après le lever) | toutes | ±1.38 | ±1.25 | ±1.2 | ±1.25 |
