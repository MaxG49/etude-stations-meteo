# Journal de l'agent — étude des stations

Dépôt public : ce journal ne contient ni nom de projet, ni hébergeur, ni information personnelle.

## 7 décembre 2026 (après-midi) : ressenti avec la méthode de référence

Le propriétaire a fourni les réglages de référence du ressenti : température opérative standard (Campbell et Norman 1998), Tes = Tc − (Tc − Te)(r_poil + r_calme)/(r_poil + r_vent), Te = Tair + (R_soleil + R_IR)/(h_r + h_c) ; corps 38 °C, poil d'hiver 0,5 m²·K/W, cylindre de 60 cm (Hilpert), émissivité 0,95, ciel de Brutsaert corrigé par les nuages, vent ×0,67 (≥ 0,5 m/s), poil mouillé = moitié de l'isolation sous vraie pluie. Programmé dans stations/ressenti.py (lancé à la main, pas d'appel Open-Meteo). Contrôle : nuit claire et calme à 0 °C → −6,4 °C (référence ≈ −5,7 °C ; forme exacte de la correction par les nuages inconnue ici).

**Résultat (212 stations avec vent, minimum de la nuit, mesuré)** : ressenti ±2.4 °C claire et calme, ±1.9 mi-couverte, ±1.4 couverte ou ventée, ±1.5 toutes ; à peine plus que la température (±2.3 / 1.7 / 1.2 / 1.4 sur ces stations). Plancher avec étalonnage sur place ±1.7 / 1.6 / 1.3 / 1.4. L'estimation du matin (±3.5 °C, formule simplifiée) exagérait le vent : remplacée. fiabilite.md mis à jour.

**Avancement** : Calculs 58 % (ressenti chiffré pour la prévision brute la nuit ; manquent le jour avec soleil, le poil mouillé, la correction appliquée au ressenti). Collecte 34 %, objectif global 18 %.

**À vérifier au prochain point** : en plus de la liste du matin ci-dessous (sauf la formule, désormais connue), chiffrer le ressenti après correction par le terrain, puis le ressenti de jour (soleil : rayonnement prévu des deux côtés, faute de mesure).

## 7 décembre 2026 (lundi)

**Calcul de nuit** : nuits des 5, 6 et 7 décembre bien lancées (schedule présent). MAIS la nuit du 7 n'a reçu AUCUNE prévision Open-Meteo (0 nouveau fichier dans donnees/cache, ecarts.md toujours « Calcul incomplet ») ; seuls terrain, terrain2, cote (100 stations) et l'analyse ont avancé. Journal d'exécution (fourni par le propriétaire) : lancement à 01 h 28 UTC ; dès la 1re demande (hiver 2024-2025, stations 1 à 10 = Landes 40227001… puis Lot-et-Garonne), 9 délais dépassés (« The read operation timed out », 180 s chacun) entre 01 h 28 et 02 h 38, puis abandon. Ni refus ni quota (pas de 429) : Open-Meteo n'a simplement pas répondu cette nuit-là. Budget intact (80 demandes non utilisées). Rien à corriger de notre côté pour l'instant. Collecte bloquée à 549 stations ; la Nouvelle-Aquitaine manque l'hiver 2025-2026 en entier et 2024-2025 pour 40 (en partie), 47, 64, 79, 86, 87.

**Avancement** : Collecte 34 % (549 / ~1 600, inchangé). Calculs 55 % (en plus : « plus haut à 1 km », correction des nuits mi-couvertes, tableau par département dans analyse.py, première estimation du ressenti ; manquent : montagne, Méditerranée, Est, mi-saison, correction du ressenti). Objectif global 17 %.

**Chiffres clés (537 stations avec terrain)** :
- Nuit claire et calme (430 stations, département de côté) : sans correction 1.06 °C ; relief 0.84 ; relief + forêt 0.82 ; relief + plus haut à 1 km + forêt 0.80 (−25 %). Sans les Pyrénées-Atlantiques (400 st.) : 0.97 → 0.68 (−30 %).
- Nuit mi-couverte (537 stations) : 0.67 → 0.49 (−27 %, relief + plus haut à 1 km + forêt) → confirmée sur l'Ouest. Fiabilité ±1.8 → ±1.7 °C (gain faible : l'erreur du jour domine).
- « Plus haut à 1 km » (part du terrain à 1 km plus haute que la station) : +3 points de gain sur les deux types de nuit, stable sans les Pyrénées → confirmée sur l'Ouest. Relief à 500 m ou 1 km seul : moins bon que 2 km ; ajouté à 2 km : +1 point seulement.
- Montagne (64, 30 stations) : fonds de vallée très profonds (−190 à −370 m) PLUS CHAUDS que prévu (+2 à +3 °C), sommet Soum Couy +7 °C (inversion). Relief non borné : bien pire (0.95). Donc relief borné à ±40 m conservé ; la montagne demande un traitement à part → piste (un seul département).
- Départements hors marge (claire et calme) : 5 sur 28 (1 attendu) : 64 +0.78, 56 −0.53, 23 −0.35, 53 −0.28, 36 +0.28. Hors 64, effet régional faible ; mi-couverte 1 sur 31 → toujours pas d'effet régional en plaine.
- Ressenti : estimation du matin (formule simplifiée, ±3.5 °C) remplacée l'après-midi, voir l'entrée ci-dessus.

**Changements faits** : analyse.py : facteur « haut1km » (plus_haut_1000m), section 4 « nuits mi-couvertes » (même validation), ligne « départements hors marge » pour chaque type de nuit, nouvelles clés JSON (modeles_mi_couverte, fiabilite_corrigee_mi_couverte, departements_hors_marge). Rien changé à nuit.py ni au budget. fiabilite.md réécrit (température + ressenti).

**Décisions en attente** : que faire si Open-Meteo ne répond toujours pas (voir ci-dessous).

**À vérifier au prochain point** :
- Les nuits suivantes ont-elles reçu des prévisions (nouveaux fichiers prevision_2024-2025_40… ou 47…) ? Si le MÊME premier lot (40227001…) bloque encore : soupçonner ce lot (demande trop lourde ou point mal placé) et proposer de le découper (5 stations) ou d'essayer le lot suivant quand un lot échoue ; si tous les lots échouent : souci du côté d'Open-Meteo, attendre.
- La nouvelle section 4 tourne-t-elle bien dans l'analyse de nuit ?
- Montagne : quand l'Auvergne-Rhône-Alpes arrive, tester une correction propre à la montagne (altitude de la station, profondeur de vallée non bornée mais séparée de la plaine).
- Corrèze (St-Privat −3.4, Bugeat −2.4) toujours mal expliquée.

## 6 décembre 2026 : analyse à la demande, stations avec terrain uniquement

**Données** (dépôt après la nuit du 6 décembre) : 549 stations étudiées (5 régions ; Nouvelle-Aquitaine en cours, ecarts.md = « Calcul incomplet »), 437 avec terrain complet (terrain.csv + terrain2.csv), 4,39 millions d'heures pour ces 437. 388 ont ≥ 10 nuits claires et calmes. Analyse faite hors dépôt (script local reprenant analyse.py, filtré sur les stations avec terrain) ; analyse.md du dépôt n'est PAS filtré.

**Fiabilité brute, minimum de la nuit, 437 stations** (mesuré) : claire et calme ±2.40 °C (lieu 1.02, jour 0.90) ; mi-couverte ±1.80 (0.63 / 0.90) ; couverte ou ventée ±1.30 (0.28 / 0.73) ; toutes ±1.50. Plus large qu'avant : le Limousin (19, 23) et la Dordogne apportent des stations plus difficiles.

**Terrain, nuit claire et calme (388 stations, département de côté)** : sans correction 0.976 °C ; relief 0.746 (−24 %) ; relief + forêt 0.710 (−27 %) ; mer, côte, bâti (nombre de bâtiments à 500 m, proxy « ville ») n'ajoutent rien (0.708-0.748) ; tout ensemble 0.709. Station de côté ≈ département de côté partout → les corrections se transposent bien. Fiabilité corrigée claire et calme ≈ ±1.9 °C (estimé), plancher avec étalonnage sur place ±1.5 °C.

**Mer** : cote.py corrigé (case vide = pas de côte à moins de 20 km → 25 km, au lieu d'écarter la station). Avec toutes les stations, la mer n'apporte rien une fois le relief pris en compte ; à relief égal pas de pente nette (creux : −0.90 à < 1 km, −1.19 à 3-10 km, −1.09 à > 20 km ; hauteur : −0.43, +0.04, +0.08). Groupes côtiers < 10 stations → piste « la mer ne joue pas, sauf îles ».

**Effets régionaux** (écart restant après relief + forêt, par département, ±2 erreurs types) : 3 départements sur 26 sortent de la marge (36 +0.30, 53 −0.36, 56 −0.46) ; environ 1 attendu par hasard → piste faible. Correction « voisines » (3, 5 ou 8 plus proches, 22-36 km) : n'améliore rien, aggrave même à poids plein → l'écart propre au lieu est très local, pas régional → confirmée sur l'Ouest. Pas d'effet régional à ajouter pour l'instant ; à revoir avec montagne, Est et Méditerranée.

**Contradictions** : Corrèze très mal expliquée (St-Privat −3.7, Bugeat −2.2, Égletons −1.9, mais Tulle +2.2) : en moyenne montagne, le relief mesuré à 2 km ne suffit pas (vallées encaissées, plateaux). Piste : tester le relief à 500 m et 1 km, et « plus haut à 1 km » (colonnes déjà dans terrain.csv), avant d'attaquer Auvergne-Rhône-Alpes.

**Avancement** : Collecte 34 % (549 / ~1 600 ; Nouvelle-Aquitaine pas finie). Calculs 45 % (faits en plus : mer, ville, effets régionaux, validation par département ; manquent : correction nuits mi-couvertes, ressenti, montagne/Méditerranée/Est, mi-saison). Objectif global 15 %.

**Découvertes, niveau** : relief confirmée sur l'Ouest ; forêt confirmée sur l'Ouest (gain stable de 3 points sur 388 stations, département de côté) ; eau sans effet à relief égal confirmée sur l'Ouest ; mer et ville sans effet = piste ; pas d'effet régional = confirmée sur l'Ouest.

**À faire au point du lundi** : mettre à jour fiabilite.md avec ces chiffres (en précisant 437 stations avec terrain) ; filtrer analyse.py sur les stations avec terrain (ou afficher les deux) ; ajouter les essais relief 500 m / 1 km / plus haut à 1 km ; ajouter le tableau par département et le test « voisines » à analyse.py pour qu'ils se refassent chaque nuit ; correction pour les nuits mi-couvertes (même démarche que claire et calme).

## 5 décembre 2026

**État** : dépôt public, historique remplacé par une seule version propre, anciennes exécutions supprimées. inventaire.yml : timeout-minutes 300 ; env LIMITE_MINUTES 270, ECARTS_MAX_MINUTES 150, MAX_TERRAIN 100 (l'emportent sur nuit.py).

**Changement (accord du propriétaire)** : nuit.py enchaîne plusieurs régions dans la même nuit tant qu'il reste ≥ 10 demandes et ≥ 20 min ; budget de 80 demandes pour toute la nuit (compté par les nouveaux fichiers de donnees/cache). Il est NORMAL que zone.txt gagne plusieurs régions en une nuit. La collecte va plus vite que le terrain (100 stations/nuit) : le terrain rattrapera après.

## 4 décembre 2026

**Budget Open-Meteo (décision du propriétaire)** : 80 demandes par nuit au lieu de 35, gratuit. Une demande = 10 stations × 1 hiver (151 j) × 8 variables ≈ 86 « appels » (coût ∝ stations × durée × variables/10, vérifié au calculateur Open-Meteo) ; 80 demandes ≈ 6 900 appels sur 10 000/jour ; pause 75 s (~4 100 appels/h, limite 5 000/h).

**Garde-temps** dans nuit.py (après l'annulation de la nuit du 4 décembre à 3 h) : arrêt propre avant la limite GitHub, analyse et dépôt toujours faits.

**analyse.py** : validation « département de côté » (c'est elle qui choisit la meilleure correction), facteurs mer et côte, fichiers abîmés ignorés. **cote.py** : distance à la mer reprise de terrain.py.

**Accordé, après la collecte de l'hiver sur toute la métropole** : année complète, même source, même budget. Ordre : octobre et avril d'abord (risque de trop couvrir), puis mai-septembre. Les hivers sont définis dans inventaire.py (HIVERS) et utilisés par dans_un_hiver, retenir() (seuil 80 % des heures d'hiver) et previsions() (1er novembre → 31 mars, cache prevision_AAAA-AAAA_postes) : nouvelle période et nouveau nom de cache, sans retoucher les hivers reçus. Analyse à séparer par saison.

**Premier point (257 stations)** : relief −25 % d'erreur par nuit claire et calme ; eau sans effet à relief égal ; nuits couvertes : erreur surtout du jour (0.70) et peu du lieu (0.26). Îles et pointe bretonne plus chaudes que prévu (Groix +2.3), Quiberon la plus froide (−3.6).

**Méthode des pourcentages d'avancement** : Collecte = stations avec écarts / ~1 600 estimées (≈ 17 par département × 96), à revoir quand l'année complète sera ajoutée. Calculs = part de l'analyse prévue qui est faite et validée. Objectif global ≤ les deux autres.
