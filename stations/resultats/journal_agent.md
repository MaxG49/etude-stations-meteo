# Journal de l'agent — étude des stations

Dépôt public : ce journal ne contient ni nom de projet, ni hébergeur, ni information personnelle.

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

**Méthode des pourcentages d'avancement** : Collecte = stations avec écarts / ~1 600 estimées (≈ 17 par département × 96), à revoir quand l'année complète sera ajoutée. Calculs = part de l'analyse prévue faite et validée. Objectif global ≤ les deux autres.
