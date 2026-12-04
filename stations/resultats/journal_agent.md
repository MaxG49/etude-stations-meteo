# Journal de l'agent — étude des stations

Ce dépôt va devenir public : ce journal ne contient ni nom de projet, ni hébergeur, ni information personnelle.

## 4 décembre 2026, fin d'après-midi : budget Open-Meteo

**Décision du propriétaire** : passer de 35 à 80 demandes Open-Meteo par nuit, en restant gratuit. Calcul (vérifié avec le calculateur d'Open-Meteo) : le coût est proportionnel à stations × durée × variables/10 ; une demande = 10 stations × 1 hiver (151 jours) × 8 variables ≈ 86 « appels ». 35 demandes ≈ 3 000 appels/jour (30 % des 10 000 gratuits) ; 80 demandes ≈ 6 900 (69 %). Pause entre demandes 90 → 75 s (~4 100 appels/h, limite 5 000/h).

**Changement fait** (nuit.py uniquement, ecarts.py inchangé) : BUDGET_APPELS 80 ; nuit.py fixe la pause d'ecarts à 75 s et lui donne au plus 100 min (arrêt propre avec « Calcul incomplet », reprise la nuit suivante), pour laisser du temps au terrain et à l'analyse. En pratique, une nuit fera sans doute 60 à 80 demandes selon le temps pris par les téléchargements Météo-France.

**Calendrier estimé** : hivers sur toute la métropole vers le 15-16 décembre (frein : une seule région ajoutée par nuit) ; année complète ensuite, environ 8 à 9 nuits de plus.

**À vérifier au prochain point** (en plus de la liste ci-dessous) : nombre de demandes réellement faites par nuit, durée de la nuit, aucune erreur 429 d'Open-Meteo dans les journaux (si l'accès aux journaux manque, regarder le nombre de fichiers ajoutés dans donnees/cache).

## 4 décembre 2026, suite

**Dépôt public** : décidé pour avoir des minutes GitHub Actions illimitées (dépôt privé : 2 000 min/mois en compte gratuit, alors que le calcul de nuit en prend ~4 500 ; 870 min déjà utilisées du 1er au 4 décembre). Avant le passage en public : fichiers rendus neutres, puis historique remplacé par une seule version propre (manipulation faite par le propriétaire sur son ordinateur).

**Cause du trou de la nuit du 4 décembre** : l'exécution n°13 a dépassé la limite de 3 h fixée dans inventaire.yml (timeout-minutes: 180 ; GitHub en accepte 6) et a été annulée ; rien n'a été déposé. Les écarts de la Normandie et terrain.py étaient passés (337 stations), le temps a manqué pendant terrain2.py (22 stations sur 60, quelques délais d'attente du service IGN).

**Changements faits** (testés sur des données inventées avant dépôt) :
- nuit.py : garde-temps. Le calcul s'arrête de lui-même à 2 h 30 ; une étape trop longue est interrompue, ce qui est fait est gardé, l'analyse tourne quand même (15 min réservées) et le dépôt a lieu. Si « ecarts » est interrompue, on reste sur la même zone.
- cote.py (nouveau) : terrain.py calculait déjà la distance à la mer (colonne dist_mer_m) sans que l'analyse s'en serve ; cote.py la reprend en km dans cote.csv, sans appel réseau.
- analyse.py : (1) chaque correction est aussi vérifiée en mettant de côté un département entier ; c'est ce chiffre qui choisit la meilleure correction et qui sert à la fiabilité corrigée (les chiffres corrigés vont probablement un peu monter : plus honnête, pas une régression) ; (2) facteurs « mer » et « côte » ajoutés, avec un tableau mer à relief égal ; (3) un fichier de données abîmé est ignoré au lieu de bloquer l'analyse.
- LISEZMOI.md, fiabilite.md et ce journal rendus neutres.

**Accordé, à faire au point du lundi 7 décembre** :
- Effets régionaux (question soulevée le 4 décembre) : ajouter à analyse.py (a) l'écart restant moyen par département après la meilleure correction, avec le nombre de stations et une marge d'incertitude, pour voir si des départements ou des régions restent tous trop froids ou trop chauds ; (b) une correction « voisines » : ajouter l'écart restant moyen des 3 à 5 stations les plus proches (pondéré par la distance), vérifiée en mettant chaque station de côté. Ne garder un effet régional que s'il réduit l'erreur sur les stations mises de côté. Attention : un département est un découpage administratif, pas climatique ; préférer les voisines ou les grandes zones de climat (océanique, continental, montagne, méditerranéen) aux limites de département.
- Après passage du dépôt en public : monter MAX_TERRAIN de 60 à 100 dans nuit.py (le terrain risque sinon de prendre du retard sur la collecte) ; proposer au propriétaire de monter timeout-minutes à 300 dans inventaire.yml et LIMITE_MINUTES en conséquence.

**Accordé le 4 décembre, à faire APRÈS la collecte de l'hiver sur toute la métropole** : étendre l'étude à l'année complète, même source (Open-Meteo, mêmes modèles), même budget par nuit. Ordre : d'abord la mi-saison (octobre et avril : risque de trop couvrir), puis mai-septembre (statistiques complètes, chaleur). ecarts.py a été lu le 4 décembre : les hivers sont définis dans inventaire.py (HIVERS) et utilisés par inventaire.dans_un_hiver, retenir() (seuil de 80 % des heures d'hiver) et previsions() (dates 1er novembre → 31 mars, cache nommé prevision_AAAA-AAAA_postes) ; il faudra une nouvelle période et un nouveau nom de cache sans retoucher les hivers déjà reçus. L'analyse devra alors séparer les saisons.

**À vérifier au prochain point** : que la nuit du 5 décembre a déposé ses résultats ; que cote.csv est rempli ; ce que donnent la mer et la validation par département ; d'où vient l'altitude dans terrain.py ; que l'historique a été remplacé par un seul enregistrement et que le dépôt est public ; que l'accès au dépôt renommé fonctionne toujours.

## 4 décembre 2026 (premier point)

**Avancement** : 257 stations traitées (Pays de la Loire, Bretagne, Centre-Val de Loire), 3 hivers complets chacune (novembre 2023 à mars 2026). Normandie ajoutée à zone.txt. Restent 9 régions (Hauts-de-France, Île-de-France, Grand Est, Bourgogne-Franche-Comté, Nouvelle-Aquitaine, Auvergne-Rhône-Alpes, Occitanie, Provence-Alpes-Côte d'Azur, Corse).

**Niveaux d'avancement** (méthode à garder) :
- Collecte : 16 % (257 stations sur environ 1 600 stations utilisables estimées en métropole, soit environ 17 par département × 96). Méthode à revoir quand l'année complète sera ajoutée (le dire alors).
- Calculs : 35 % (faits : écarts par situation, fiabilité brute, facteurs du terrain testés en laissant chaque station de côté ; manquent : mer et ville, effets régionaux, correction pour les nuits mi-couvertes et couvertes, ressenti, validation hors de l'Ouest).
- Objectif global : 10 %.

**Chiffres clés** : minimum de la nuit, erreur 9 fois sur 10 : ±2.1 °C nuit claire et calme (±1.7 °C corrigé), ±1.7 °C mi-couverte, ±1.2 °C couverte ou ventée, ±1.4 °C toutes nuits.

**Découvertes** :
- Le relief explique 25 % de l'erreur propre au lieu par nuit claire et calme (227 stations, chaque station mise de côté à tour de rôle) → confirmée sur l'Ouest.
- L'eau n'ajoute rien une fois le relief pris en compte : à position égale, être à 0-3 m ou à 10-25 m au-dessus du cours d'eau change peu (fond : -1.2 / -1.4 / -0.4 °C ; léger contrebas : -0.8 / -0.6 / -0.8 °C) → confirmée sur l'Ouest (groupes de plus de 10 stations, sauf deux cases).
- La forêt améliore un peu (0.65 → 0.62 °C) → piste, gain faible.
- Par nuit couverte ou ventée, l'erreur vient presque toute du jour (0.70 °C) et peu du lieu (0.26 °C) : le terrain ne pourra pas beaucoup l'améliorer → confirmée sur l'Ouest.

**Ce qui contredit** : les îles et la pointe bretonne sont bien plus chaudes que prévu par nuit claire (Groix +2.3, Belle-Île +1.7, Sibiril +1.4, Ploudalmézeau +1.1 °C), mais Quiberon est la station la plus froide (-3.6 °C, aérodrome sur l'isthme) → piste « mer » (testée à partir de la prochaine nuit). Stations les moins bien expliquées : Châteaumeillant, Orléans-INRAE, Ploërdut, Romorantin (trop froides), St-Christophe, Épineuil (trop chaudes).
