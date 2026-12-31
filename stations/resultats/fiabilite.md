# Fiabilité de la prévision — minimum de la nuit, en hiver

Mis à jour le 31 décembre 2026 (nouvelle section « Montagne » : coefficients propres, 288 stations jusqu'à 1 500 m). Avant, le 28 décembre 2026 (« Modèle plus souple »), le 24 décembre 2026 (nouvelle section « Effet de zone » : aucun gain, 901 stations de plaine). Avant, le 21 décembre 2026 (nouvelle section « Journée » : erreur sur le maximum du jour, 902 stations de plaine, 9 régions). Avant, le 17 décembre 2026 (correction sur 9 régions, 844 stations ; option « pas de correction par nuit couverte ou ventée » chiffrée). Avant : Premier tableau : 983 stations (état du 13 décembre ; le 15 décembre, analyse.md compte 1 344 stations avec au moins un hiver complet et donne ±2,8 / 2,1 / 1,5 / 1,8 °C brut, Auvergne-Rhône-Alpes et ses montagnes comprises). Correction validée sur 775 stations (8 régions complètes, état du 15 décembre). Section « heure par heure et décisions » refaite le 16 décembre sur ces 775 stations. La section « ressenti » date du 8 décembre (212 stations).

« ±x °C » veut dire : 9 fois sur 10, la vraie température minimale tombe à moins de x °C de la prévision.

## Température réelle (toutes les stations reçues, montagne comprise)

| Type de nuit | Prévision brute | Avec la meilleure correction validée | Au mieux avec un étalonnage sur place |
|---|---|---|---|
| claire et calme | ±2.6 °C (mesuré, 983 stations) | ±2.1 °C (estimé ; relief + « plus haut à 1 km » + forêt, eau et sol) | ±1.7 °C (estimé) |
| mi-couverte | ±2.0 °C (mesuré) | ±1.8 °C (estimé) | ±1.6 °C (estimé) |
| couverte ou ventée | ±1.4 °C (mesuré) | pas calculé (presque rien à gagner : l'erreur vient du jour, pas du lieu) | — |
| toutes | ±1.6 °C (mesuré) | — | — |

Comment l'estimé est obtenu : erreur qui change d'un jour à l'autre (écart type « au sein d'une station ») combinée à l'erreur du lieu qui reste après correction (validée en mettant chaque département de côté), × 1,645.

Le brut s'élargit à mesure que des régions plus variées arrivent (±2.2 °C sur l'Ouest seul, ±2.4 avec la Nouvelle-Aquitaine, ±2.6 avec toutes les stations reçues, montagne comprise). La correction par le terrain retire toujours un peu plus d'un quart de l'erreur propre au lieu (28 % par nuit claire et calme, 29 % par nuit mi-couverte) ; l'erreur qui change d'un jour à l'autre (≈ 1,0 °C d'écart type) reste la plus grosse et ne se corrige pas par le terrain.

## Correction validée (moteur resultats/correction.md, état du 15 décembre 2026)

**Mise à jour du 16 décembre (correction.md)** : 9 régions (Bourgogne-Franche-Comté ajoutée), 844 stations, 380 310 nuits : claire et calme ±2.4 → ±1.94 °C, mi-couverte ±1.9 → ±1.67, couverte ou ventée ±1.3 → ±1.3, toutes ±1.6 → ±1.44 (département ou région de côté identiques). Cuvette × nuit claire −1,67 : stable. Le tableau ci-dessous (8 régions) reste représentatif à 0,05 °C près.

Apprise et vérifiée sur les 8 régions dont tous les hivers sont reçus (Bretagne, Centre-Val de Loire, Grand Est, Hauts-de-France, Île-de-France, Normandie, Nouvelle-Aquitaine, Pays de la Loire : 775 stations, 349 198 nuits), en mettant de côté chaque département puis chaque région entière. Montagne exclue (80 stations : altitude > 600 m ou relief à 2 km au-delà de ±80 m). Tout est mesuré, rien n'est estimé :

| Type de nuit | Prévision brute | Corrigée (département ou région de côté) | Au mieux avec un étalonnage sur place | Rappel 13 décembre (6 régions, 590 st.) |
|---|---|---|---|---|
| claire et calme | ±2.4 °C | ±1.9 °C | ±1.5 °C | ±2.4 → ±1.9 |
| mi-couverte | ±1.8 °C | ±1.65 °C | ±1.5 °C | ±1.8 → ±1.6 |
| couverte ou ventée | ±1.3 °C | ±1.3 °C | ±1.2 °C | ±1.3 → ±1.25 |
| toutes | ±1.5 °C | ±1.4 °C | ±1.3 °C | ±1.5 → ±1.4 |

Région de côté = département de côté : la correction se transpose d'une région à l'autre, y compris vers le Nord et l'Est de plaine (Grand Est, Île-de-France). Le gain par nuit claire et calme reste d'environ 0,5 °C (−20 %). Coefficient principal (cuvette × nuit claire) : −1,68 (−1,79 le 13, −1,46 le 11) : il se stabilise. Évolution jour après jour : resultats/correction_historique.csv.

## Ressenti (8 décembre 2026, calcul de référence repris à l'identique)

Méthode : température opérative standard (Campbell et Norman, 1998), avec tous les réglages du calcul de référence : corps 38 °C ; poil d'hiver 0,5 m²·K/W (moitié sous une vraie pluie) ; tronc = cylindre de 60 cm, convection de Hilpert ; émissivité du poil 0,95 ; ciel de Brutsaert × (1 − 0,84 c) + 0,84 c ; vent ramené de 10 m à 1,5 m sur prairie (≈ ×0,67, au moins 0,5 m/s). La nuit, pas de soleil. Calcul : stations/ressenti.py.

Contrôle (nuit calme à 2 °C) : 0,9 °C ressentis par ciel couvert, −1,3 °C à moitié couvert, −3,6 °C par ciel clair, conforme aux ordres de grandeur de référence (vers 0, −2, −3,5 à −4 °C).

Sur les 212 stations qui mesurent le vent, on compare le ressenti calculé avec la température, le vent et l'humidité mesurés à celui calculé avec les valeurs prévues, puis on prend le minimum de la nuit. Les nuits de vraie pluie (≥ 2,5 mm/h, 7 % des nuits) sont mises à part : poil mouillé, ressenti très bas et très sensible au vent, mais la pluie impose déjà l'imperméable.

| Type de nuit | Température (ces stations) | Ressenti, prévision brute | Ressenti, au mieux avec un étalonnage sur place |
|---|---|---|---|
| claire et calme | ±2.3 °C | ±2.4 °C (mesuré) | ±1.7 °C (estimé) |
| mi-couverte | ±1.7 °C | ±1.9 °C (mesuré) | ±1.6 °C (estimé) |
| couverte ou ventée | ±1.2 °C | ±1.4 °C (mesuré) | ±1.3 °C (estimé) |
| toutes (hors vraie pluie) | ±1.4 °C | ±1.6 °C (mesuré) | ±1.5 °C (estimé) |

- L'erreur sur le ressenti n'est qu'un peu plus grande que l'erreur sur la température : la nuit, à travers un poil d'hiver sec, une erreur sur le vent change peu le ressenti. (L'estimation du 7 décembre au matin, ±3,5 °C, reposait sur une formule simplifiée : remplacée.)
- Le vent prévu est en moyenne un peu plus fort que le vent mesuré (−1 km/h ; 9 fois sur 10 à moins de 3 à 5 km/h).
- Pas encore pris en compte : l'erreur sur les nuages et sur la pluie (aucune station ne les mesure ici : valeurs prévues des deux côtés), le soleil (journée), les abris du pré. Le vent mesuré par une station (mât dégagé, 10 m) n'est pas celui d'un pré abrité.
- La correction par le terrain, appliquée heure par heure à la température, puis passée dans le ressenti : section suivante (775 stations, 16 décembre).

## Correction heure par heure et effet sur les décisions (16 décembre 2026, resultats/horaire.md)

Mesuré sur les 8 régions complètes (775 stations, 349 198 nuits ; ressenti : les stations qui mesurent le vent, 128 863 nuits hors vraie pluie), chaque département mis de côté à tour de rôle. Comparaison avec les seuils de décision d'une app de conseil : une bande de confort de nuit large de 2,5 °C, un seuil de froid à 0 °C de ressenti.

Ressenti du minimum de la nuit (cheval sans couverture), prévision brute → corrigée (P moyen, montée ¼ ½ ¾ puis 1) :

| Type de nuit | Nuits | Ressenti ±90 % | Erreur > demi-bande (1,25 °C) | Erreur > bande (2,5 °C) | Prévu entre 0 et 2,5 °C, réel sous 0 | Prévu ≥ 0, réel < 0 | La correction fait changer de côté du seuil 0 | … et elle a raison | La correction déplace la prévision de plus d'une demi-bande |
|---|---|---|---|---|---|---|---|---|---|
| claire et calme | 7 574 | ±2.35 → ±2.07 °C | 35 → 31 % | 8,4 → 5,3 % | 27 → 20 % | 1,9 → 1,4 % | 1,8 % | 64 % | 8,5 % |
| mi-couverte | 28 208 | ±1.88 → ±1.80 | 24,5 → 23 % | 4,0 → 3,3 % | 13 → 13 % | 2,0 → 2,0 % | 1,8 % | 58 % | 0,5 % |
| couverte ou ventée | 93 081 | ±1.47 → ±1.45 | 14,5 → 14 % | 1,8 → 1,6 % | 7,7 → 9,1 % | 1,6 → 1,9 % | 1,1 % | 57 % | 0 % |
| toutes (hors vraie pluie) | 128 863 | ±1.63 → ±1.58 | 18 → 17 % | 2,6 → 2,2 % | 9,1 → 10,1 % | 1,7 → 1,9 % | 1,3 % | 58 % | 0,6 % |

Ce que ça veut dire (mesuré) :
- Même corrigée, l'erreur sur le ressenti par nuit claire et calme (±2,1 °C) reste proche de la largeur de la bande (2,5 °C) : 3 nuits claires sur 10, le ressenti réel tombe à plus d'une demi-bande de la prévision.
- Par nuit claire et calme, la correction compte vraiment : elle déplace la prévision de plus d'une demi-bande 1 nuit sur 12 (lieux en cuvette ou sur une hauteur), réduit les grosses erreurs de plus d'un tiers (8,4 → 5,3 %) et les nuits « prévues juste au-dessus de 0, réellement en dessous » de 27 à 20 %. Résultat plus net qu'avec 337 stations (le 10 décembre : 6,7 → 4,4 % et 25 → 21 %).
- Par nuit mi-couverte : petit gain. Par nuit couverte ou ventée : aucun gain, et un léger défaut (« juste au-dessus de 0, réellement en dessous » 7,7 → 9,1 %) : la constante de la formule réchauffe un peu ces nuits. Piste simple : ne rien corriger les nuits couvertes ou ventées (nuages moyens ≥ 70 % ou vent moyen ≥ 20 km/h). À chiffrer.

**Chiffré le 17 décembre (844 stations, 9 régions ; ressenti : 328 stations qui mesurent le vent, 138 151 nuits hors vraie pluie ; départements de côté)** — option « ne rien corriger les nuits couvertes ou ventées » (type de nuit décidé avec les nuages et le vent PRÉVUS, donc utilisable par une app) :

| Nuits couvertes ou ventées (99 571) | Ressenti ±90 % | > demi-bande | > bande | Prévu ≥ 0, réel < 0 | Prévu < 0, réel ≥ 0 | Prévu entre 0 et 2,5, réel < 0 |
|---|---|---|---|---|---|---|
| brute (= option « rien ») | ±1.49 °C | 14,9 % | 1,8 % | 1,7 % | 3,5 % | 7,8 % |
| corrigée (montée ¼ ½ ¾ 1) | ±1.47 °C | 14,4 % | 1,7 % | 1,9 % | 3,1 % | 9,3 % |

Sur toutes les nuits : corrigée partout ±1.60 °C, « prévu ≥ 0, réel < 0 » 1,9 % ; sans correction par nuit couverte ou ventée ±1.62 °C, 1,7 % (comme la brute) ; brute ±1.65 °C. Les nuits claires et mi-couvertes ne changent pas (claire et calme ±2.38 → ±2.11, grosses erreurs 8,7 → 5,6 %, « juste au-dessus de 0, réel dessous » 27 → 20 %).
Ce que ça veut dire (mesuré) : par nuit couverte ou ventée la correction ne fait que décaler un peu vers le chaud (+0,15 °C de constante). Le gain sur l'erreur est négligeable (0,02 °C) et elle fait rater un peu plus de nuits froides (1,7 → 1,9 % ; 7,8 → 9,3 % parmi les nuits prévues juste au-dessus de 0). Ne pas corriger ces nuits supprime ce défaut sans rien perdre ailleurs : **option recommandée, confirmée sur 9 régions de plaine**. Corriger seulement les nuits claires et calmes (pas les mi-couvertes) perd le petit gain des nuits mi-couvertes (±1.82 → ±1.90) : à ne pas retenir.

Façon d'appliquer la correction heure par heure (température, erreur sur des départements mis de côté) — résultats du 10 décembre confirmés sur 2,3 fois plus de stations :
- P avec les nuages et le vent MOYENS de la nuit prévue : meilleur que P de chaque heure, sur l'erreur horaire (claire et calme : écart type 1,29 contre 1,30 ; mi-couverte 1,03 contre 1,07, pire que sans correction) comme sur le minimum (±1,91 contre ±1,94).
- Montée après le coucher ¼, ½, ¾ puis correction entière : erreur horaire par nuit claire et calme 1,44 sans correction, 1,29 même correction à toutes les heures, 1,26 avec la montée ; facteur libre heure par heure 1,25 (gain négligeable pour beaucoup plus de chiffres). Sur le minimum, la montée ne change rien (±1,91).
- L'écart se construit en 3-4 heures puis reste stable jusqu'au matin (facteur appris : 0,30 · 0,52 · 0,61 · 0,68 puis 0,72-0,78).
- Le matin : facteur appris 0,66 la 1re heure après le lever, 0,31 la 2e, 0 ensuite (règle ×0,6, ×0,3, puis rien : confirmée). En creux après une nuit claire et calme, l'air reste plus froid que prévu de 1,0 °C la 1re heure et 0,4 °C la 2e ; dès la 3e heure, il fait plus chaud que prévu partout. Garder la correction entière le matin est pire que rien dès la 2e heure par nuit claire (±2,24 contre ±2,0).

Limites : ressenti mesuré avec le vent d'une station (mât dégagé, 10 m), nuages prévus des deux côtés ; seuils pris sans le profil du cheval (le décalage du profil déplace le seuil, pas l'erreur) ; plaine seulement (montagne exclue).

## Journée : maximum du jour et heures de jour (21 décembre 2026, mesuré)

902 stations de plaine complètes (9 régions, hors montagne), 409 164 jours d'hiver (au moins 6 heures de jour). Types de jour d'après la prévision : ensoleillé (nuages moyens < 30 %, vent < 20 km/h), mi-ensoleillé, gris (nuages ≥ 70 %), venté (vent ≥ 20 km/h, nuages < 70 %). P = (1 − nuages/100) × max(0, 1 − vent/20), comme la nuit. Validation : chaque département mis de côté à tour de rôle (région de côté : mêmes chiffres).

Maximum du jour (« ±x » = 9 fois sur 10) :

| Jour | Jours | Écart moyen (réel − prévu) | Brut | Biais selon P | Biais + terrain |
|---|---|---|---|---|---|
| ensoleillé | 34 680 | +0,44 | ±1,4 | ±1,20 | ±1,18 |
| mi-ensoleillé | 59 115 | +0,35 | ±1,3 | ±1,15 | ±1,14 |
| gris | 298 982 | +0,20 | ±1,0 | ±0,90 | ±0,91 |
| venté | 16 387 | +0,36 | ±1,0 | ±0,80 | ±0,82 |
| tous | 409 164 | +0,25 | ±1,1 | ±0,98 | ±0,96 |

Moyenne des heures de jour : brut ±0,73 °C (ensoleillé ±1,0), biais selon P ±0,68, terrain ±0,68.

Lecture :
- Le jour, la prévision est deux fois plus juste que la nuit (±1,1 contre ±1,6 °C sur le minimum) et le terrain (relief, creux, forêt) n'apporte presque rien (±0,98 → ±0,96) : **pas de correction de terrain le jour** (confirmé sur 9 régions de plaine).
- Il reste un petit biais chaud : le réel est un peu plus chaud que prévu, surtout par jour ensoleillé et calme. Correction simple, validée département de côté : maximum + (0,15 + 0,29·P) °C ; chaque heure de jour + (0,09 + 0,39·P) °C. Gain faible (±1,1 → ±0,98 sur le maximum).
- Face aux seuils de décision d'une app de conseil (bande de jour de 5 °C de large ; limites de chaleur espacées de 3 à 4 °C), une erreur de ±1 °C change rarement le conseil : la correction de jour est facultative.
- Stations mal expliquées : Tour Eiffel (−3,0 °C, capteur à 300 m au-dessus du sol : à retirer de l'étude), puis rien au-delà de ±1 °C.

## Effet de zone (24 décembre 2026, mesuré, 901 stations de plaine, 9 régions, 406 019 nuits)

Question : après la correction de terrain, reste-t-il une erreur commune à toute une zone (quelques dizaines de km), qu'on pourrait corriger partout avec une carte ?
Test : pour chaque station, on retire en plus l'erreur moyenne restante des stations voisines situées dans d'AUTRES départements (ou d'autres régions), dans un rayon de 30, 50 ou 80 km, en entier ou à moitié. Département de la station mis de côté.

| Type de nuit | Correction de terrain seule | + effet de zone (meilleure variante) |
|---|---|---|
| claire et calme | ±1,93 °C | ±1,92 °C (régions voisines, 50 km, à moitié) ; les autres variantes font pareil ou pire (jusqu'à ±1,98) |
| mi-couverte | ±1,67 °C | ±1,67 °C |
| couverte ou ventée | ±1,31 °C | ±1,31 °C |

- L'erreur moyenne qui reste à une station (écart-type 0,72 °C par nuit claire et calme) n'a presque aucun lien avec celle de ses voisines d'un autre département (corrélation 0,02 à 50 km). Elle tient au lieu lui-même (emplacement exact, abords), pas à la zone.
- Les moyennes par département qui semblaient fortes (Haute-Vienne −0,9 °C, Morbihan −0,6 ; Haut-Rhin +0,4, Indre +0,3, par nuit claire et calme) ne se retrouvent pas de l'autre côté des limites du département : pas utilisables pour un pré quelconque.
- Conclusion : **pas de correction de zone** (confirmé sur 9 régions de plaine). Ce reste local est justement ce qu'un étalonnage sur place enlèverait (±1,93 → ±1,49 °C par nuit claire et calme).

## Modèle plus souple (point du 28 décembre 2026)

Question : la formule actuelle (P, relief, haut1km, forêt et leurs produits par P) laisse-t-elle de côté de l'information ? Test sur les mêmes 901 stations de plaine et 406 019 nuits que correction.json (reproduit exactement), chaque département mis de côté à tour de rôle. Erreur 9 fois sur 10 sur le minimum de la nuit :

| Variante | Claire et calme | Mi-couverte | Couverte ou ventée | Toutes |
|---|---|---|---|---|
| Prévision brute | ±2,40 | ±1,90 | ±1,40 | ±1,60 |
| Formule actuelle | ±1,93 | ±1,67 | ±1,31 | ±1,45 |
| + altitude (0 à 600 m) | ±1,93 | ±1,67 | ±1,31 | ±1,45 |
| + altitude, distance à la mer, bâtiments | ±1,93 | ±1,67 | ±1,31 | ±1,45 |
| + termes croisés (P², relief×haut1km×P, relief×forêt×P, relief à 500 m×P) | ±1,93 | ±1,67 | ±1,31 | ±1,45 |
| Arbres de décision (10 grandeurs, sans formule imposée ; 12 groupes de départements de côté) | ±1,91 | ±1,68 | ±1,30 | ±1,44 |

- Aucun gain utile (au mieux 0,02 °C par nuit claire et calme, perdu par nuit mi-couverte). Écart-type de l'erreur moyenne par station : 0,72 °C (formule) contre 0,71 °C (arbres).
- Haute-Vienne (−0,9 °C par nuit claire et calme) : l'altitude ne l'explique pas (−0,91 avec altitude, −0,84 avec les arbres). Même chose pour le Morbihan (−0,56 → −0,44) et le Haut-Rhin (+0,42 → +0,37).
- Conclusion : la formule simple à trois facteurs est suffisante ; ce qui reste dépend de l'emplacement exact de chaque capteur (quelques mètres), que les cartes à 500 m – 2 km ne voient pas. **Confirmé sur 9 régions de plaine.** Seul un étalonnage sur place (relevés du propriétaire) peut aller plus loin (limite ±1,4 à ±1,5 °C par nuit claire et calme, voir plus haut).

## Montagne (point du 31 décembre 2026, mesuré, départements de côté)

Stations « hors domaine » de la correction de plaine (altitude > 600 m ou relief à 2 km au-delà de ±80 m), jusqu'à 1 500 m (zone des prés) : 288 stations, 30 départements, 85 555 nuits (Alpes 90 stations, Massif central 136, Jura-Vosges 54, Pyrénées 8 ; l'Auvergne-Rhône-Alpes n'a encore qu'une partie de ses hivers). Même formule que la plaine (P, relief, haut1km, forêt et leurs produits par P), coefficients appris sur les stations de montagne seules, chaque département mis de côté à tour de rôle. Erreur 9 fois sur 10 sur le minimum de la nuit :

| Variante | Claire et calme | Mi-couverte | Couverte ou ventée | Toutes |
|---|---|---|---|---|
| Prévision brute | ±3,70 | ±2,90 | ±2,00 | ±2,60 |
| Correction de plaine telle quelle (facteurs bornés) | ±3,23 | ±2,64 | ±1,92 | ±2,35 |
| Même formule, coefficients de montagne | **±2,91** | **±2,51** | **±1,90** | **±2,23** |
| + altitude | ±2,92 | ±2,51 | ±1,90 | ±2,24 |
| relief non borné (±200 m), avec ou sans altitude | ±2,92 | ±2,51 | ±1,90 | ±2,23 |
| relief à 1 km et 2 km + altitude | ±2,92 | ±2,52 | ±1,91 | ±2,24 |

Par massif, nuits claires et calmes (brute → plaine telle quelle → coefficients de montagne) : Alpes ±3,9 → ±3,63 → ±3,0 ; Massif central ±3,5 → ±2,83 → ±2,76 ; Jura-Vosges ±4,1 → ±3,16 → ±3,11 ; Pyrénées (8 stations, piste) ±2,8 → ±3,02 → ±2,45.
Nuits claires et calmes où l'erreur dépasse 2,5 °C (largeur de la bande de confort de nuit d'une app de conseil) : 26 % brute, 20 % plaine telle quelle, 15 % coefficients de montagne.

Coefficients de montagne (appris sur les 288 stations, à revoir quand l'Auvergne-Rhône-Alpes, l'Occitanie et la Provence seront reçues) : constante +0,419 ; P +0,431 ; relief +0,00209 (×P +0,00211) ; haut1km −0,735 (×P −4,081) ; forêt −0,00255 (×P +0,0221). Mêmes définitions et bornes qu'en plaine.

Ce que ça veut dire :
- La montagne est bien moins prévisible que la plaine (±2,9 °C contre ±1,9 °C par nuit claire et calme, même corrigée).
- La correction de plaine appliquée telle quelle aide déjà (±3,7 → ±3,2) ; des coefficients propres à la montagne font mieux (→ ±2,9), surtout dans les Alpes. Le facteur qui compte est haut1km (être au fond d'un creux à 1 km) : son effet est environ 2,5 fois plus fort qu'en plaine ; en dehors des creux, la montagne est plutôt plus chaude que prévu par nuit claire (constante + P positifs).
- L'altitude et un relief plus large n'apportent rien une fois haut1km pris en compte.
- Au-dessus de 1 600 m (sommets, cols : 27 stations), il fait beaucoup plus chaud que prévu par nuit claire (+2,8 °C en moyenne, inversion) ; hors zone des prés, non corrigé.
- Stations les plus froides que prévu (fonds de combe du Jura et de l'Ain, 770-1 000 m) : −4 à −5 °C en moyenne par nuit claire et calme, encore mal expliquées même avec les coefficients de montagne.
- Niveau : **confirmé sur les montagnes déjà reçues** (Massif central, Jura, Vosges, Alpes du Nord en partie) ; piste pour les Pyrénées ; Alpes du Sud et Corse pas encore étudiées.

## Limites

- Les stations Météo-France servent au modèle de prévision pour se recaler : loin d'une station, l'erreur est probablement plus grande.
- Les prévisions archivées sont les premières heures de chaque prévision ; une prévision faite la veille est un peu moins juste.
- Montagne : dans les Pyrénées, les fonds de vallée profonds sont PLUS CHAUDS que prévu (au lieu de plus froids en plaine) et les sommets beaucoup plus chauds (inversion) ; la correction de plaine ne s'y applique pas. Méditerranée et Alpes pas encore étudiées.
