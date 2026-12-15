# Correction du minimum de la nuit — état du moteur

Version du 2026-12-15. Apprise sur **775 stations** dont tous les hivers sont reçus (Bretagne, Centre-Val de Loire, Grand Est, Hauts-de-France, Normandie, Nouvelle-Aquitaine, Pays de la Loire, Île-de-France), 349198 nuits d'hiver. Refaite à chaque calcul de nuit.

## Formule

Correction (°C) à ajouter au minimum de la nuit prévu :

correction = constante + coef(P) × P + Σ facteur × (coef(facteur) + coef(facteur×P) × P)

- **P**, potentiel de refroidissement de la nuit : P = (1 − nuages moyens de la nuit / 100) × max(0, 1 − vent moyen de la nuit / 20 km/h) (1 = nuit claire et calme, 0 = couverte ou ventée).
- **relief** : altitude du point − moyenne des altitudes de 16 points répartis sur un cercle de 2 km (m), bornée à ±40 m.
- **haut1km** : part des 16 points du cercle de 1 km plus hauts que le point de plus de 2 m (0 à 1).
- **foret** : part du disque de 1 km de rayon couverte de forêt, bois ou peupleraie (BD TOPO, %).

| Terme | Coefficient |
|---|---|
| constante | +0.1391 |
| P | -0.0321 |
| relief | +0.0051 |
| relief×P | +0.0312 |
| haut1km | -0.1371 |
| haut1km×P | -1.6808 |
| foret | -0.0041 |
| foret×P | -0.0114 |

## Fiabilité (9 fois sur 10, le vrai minimum tombe à moins de… ; mesuré sur des stations mises de côté)

| Type de nuit | Nuits | Prévision brute | Corrigée (département de côté) | Corrigée (région de côté) | Au mieux avec un étalonnage sur place |
|---|---|---|---|---|---|
| claire et calme | 20980 | ±2.4 °C | ±1.91 °C | ±1.91 °C | ±1.46 °C |
| mi-couverte | 71750 | ±1.8 °C | ±1.65 °C | ±1.65 °C | ±1.47 °C |
| couverte ou ventée | 256468 | ±1.3 °C | ±1.28 °C | ±1.28 °C | ±1.21 °C |
| toutes | 349198 | ±1.5 °C | ±1.42 °C | ±1.42 °C | ±1.29 °C |

## Domaine de validité

- Régions d'apprentissage : Bretagne, Centre-Val de Loire, Grand Est, Hauts-de-France, Normandie, Nouvelle-Aquitaine, Pays de la Loire, Île-de-France ; hiver seulement.
- Lieux exclus (« hors domaine ») : altitude > 600 m ou relief à 2 km au-delà de ±80 m (80 station(s) écartée(s)) : en montagne la correction de plaine se trompe de sens.
- Plages des facteurs rencontrées (1 % – 99 %) : relief -40.0 à 40.0 ; haut1km 0.0 à 0.94 ; foret 0.0 à 78.2.
- Hors de ces plages, ou dans une région pas encore étudiée, la correction est une extrapolation.

## Prudence

- Les stations Météo-France servent au modèle pour se recaler : loin d'une station, l'erreur brute est probablement plus grande.
- Prévisions archivées = premières heures de chaque prévision ; une prévision faite la veille est un peu moins juste.
- La correction est apprise sur le minimum de la nuit. Pour l'appliquer heure par heure (mesuré dans horaire.md) : P avec les nuages et le vent moyens de la nuit ; facteur selon l'heure depuis le coucher h0 ×0.25, h1 ×0.5, h2 ×0.75, h3+ ×1.0 ; après le lever +1 h ×0.6, +2 h ×0.3, +3+ h ×0.0.
