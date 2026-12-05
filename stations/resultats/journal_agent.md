# Journal de l'agent — étude des stations

Dépôt public : ce journal ne contient ni nom de projet, ni hébergeur, ni information personnelle.

## 5 décembre 2026 (échange hors point programmé)

**État** : dépôt public, historique remplacé par une seule version propre, anciennes exécutions supprimées. inventaire.yml modifié par le propriétaire : timeout-minutes 300, et dans env : LIMITE_MINUTES 270, ECARTS_MAX_MINUTES 150, MAX_TERRAIN 100 (ces valeurs l'emportent sur celles écrites dans nuit.py).

**Nuit du 5 décembre** : OK (dépôt à 4 h 21 UTC). 337 stations (Normandie faite), 3 667 974 heures. Nouvelle-Aquitaine ajoutée pour la nuit suivante. La Normandie n'a demandé que 24 demandes Open-Meteo sur 80 : budget gaspillé.

**Changement fait (accord du propriétaire)** : nuit.py enchaîne désormais plusieurs régions dans la même nuit : après « ecarts », si la zone est terminée, qu'il reste au moins 10 demandes et au moins 20 min sur le temps d'ecarts, la région suivante est ajoutée à zone.txt et traitée aussitôt. Le budget de 80 demandes vaut pour toute la nuit (compté par le nombre de nouveaux fichiers dans donnees/cache). Testé sur 3 nuits simulées. Il est donc NORMAL que zone.txt gagne plusieurs régions en une nuit.

**Premiers chiffres avec le contrôle « département de côté »** (297 stations avec ≥ 10 nuits claires et calmes) : relief seul 0.924 → 0.660 °C (département de côté) contre 0.659 (station de côté) : la correction se transpose bien d'un département à l'autre → confirmée sur l'Ouest. Meilleure combinaison : relief + hauteur au-dessus de l'eau + sable + forêt (0.636 °C, gain faible par rapport au relief seul). Fiabilité nuit claire et calme : ±2.2 °C brute → ±1.8 °C corrigée.

**Problème repéré, à corriger au point du lundi** : la mer n'est testée que sur 85 stations. Hypothèse : terrain.py ne donne dist_mer_m que jusqu'à une certaine distance de la côte, les autres stations sont vides et donc écartées, ce qui fausse le test. Lire terrain.py (comment dist_mer_m est calculée, quelle distance maximale) ; si c'est bien ça, dans cote.py remplacer les valeurs manquantes par la distance maximale cherchée (« loin de la mer ») plutôt que de les écarter, puis comparer la mer au relief seul sur les mêmes stations.

**Conséquence probable** : la collecte va maintenant plus vite que la description du terrain (100 stations par nuit). Le terrain rattrapera après la fin de la collecte ; l'analyse ne porte que sur les stations dont le terrain est décrit. Surveiller l'écart.

## 4 décembre 2026, fin d'après-midi : budget Open-Meteo

**Décision du propriétaire** : passer de 35 à 80 demandes Open-Meteo par nuit, en restant gratuit. Calcul (vérifié avec le calculateur d'Open-Meteo) : le coût est proportionnel à stations × durée × variables/10 ; une demande = 10 stations × 1 hiver (151 jours) × 8 variables ≈ 86 « appels ». 35 demandes ≈ 3 000 appels/jour (30 % des 10 000 gratuits) ; 80 demandes ≈ 6 900 (69 %). Pause entre demandes 90 → 75 s (~4 100 appels/h, limite 5 000/h).

**Changement fait** (nuit.py uniquement, ecarts.py inchangé) : BUDGET_APPELS 80 ; nuit.py fixe la pause d'ecarts à 75 s et lui donne un temps maximal (arrêt propre avec « Calcul incomplet », reprise la nuit suivante).

**À vérifier au prochain point** : nombre de demandes réellement faites par nuit (ligne « Demandes Open-Meteo restantes » si les journaux sont lisibles, sinon nombre de fichiers ajoutés dans donnees/cache), durée de la nuit, aucune erreur 429 d'Open-Meteo.

## 4 décembre 2026, suite

**Cause du trou de la nuit du 4 décembre** : l'exécution n°13 a dépassé la limite de 3 h et a été annulée ; rien n'a été déposé.

**Changements faits** (testés sur des données inventées avant dépôt) :
- nuit.py : garde-temps. Le calcul s'arrête de lui-même avant la limite de GitHub ; une étape trop longue est interrompue, ce qui est fait est gardé, l'analyse tourne quand même (15 min réservées) et le dépôt a lieu. Si « ecarts » est interrompue, on reste sur la même zone.
- cote.py (nouveau) : reprend en km la distance à la mer déjà calculée par terrain.py (dist_mer_m), sans appel réseau.
- analyse.py : (1) chaque correction est aussi vérifiée en mettant de côté un département entier ; c'est ce chiffre qui choisit la meilleure correction et qui sert à la fiabilité corrigée ; (2) facteurs « mer » et « côte » ajoutés, avec un tableau mer à relief égal ; (3) un fichier de données abîmé est ignoré au lieu de bloquer l'analyse.
- LISEZMOI.md, fiabilite.md et ce journal rendus neutres.

**Accordé, à faire au point du lundi 7 décembre** :
- Effets régionaux : ajouter à analyse.py (a) l'écart restant moyen par département après la meilleure correction, avec le nombre de stations et une marge d'incertitude ; (b) une correction « voisines » : écart restant moyen des 3 à 5 stations les plus proches (pondéré par la distance), vérifiée en mettant chaque station de côté. Ne garder un effet régional que s'il réduit l'erreur sur les stations mises de côté. Un département est un découpage administratif, pas climatique : préférer les voisines ou les grandes zones de climat (océanique, continental, montagne, méditerranéen).
- Corriger le test de la mer (voir 5 décembre).

**Accordé le 4 décembre, à faire APRÈS la collecte de l'hiver sur toute la métropole** : étendre l'étude à l'année complète, même source (Open-Meteo, mêmes modèles), même budget par nuit. Ordre : d'abord la mi-saison (octobre et avril : risque de trop couvrir), puis mai-septembre (statistiques complètes, chaleur). ecarts.py a été lu le 4 décembre : les hivers sont définis dans inventaire.py (HIVERS) et utilisés par inventaire.dans_un_hiver, retenir() (seuil de 80 % des heures d'hiver) et previsions() (dates 1er novembre → 31 mars, cache nommé prevision_AAAA-AAAA_postes) ; il faudra une nouvelle période et un nouveau nom de cache sans retoucher les hivers déjà reçus. L'analyse devra alors séparer les saisons.

**À vérifier au prochain point** : que les nuits des 6 et 7 décembre ont déposé leurs résultats ; ce que donnent la mer (après correction) et la validation par département ; d'où vient l'altitude dans terrain.py.

## 4 décembre 2026 (premier point)

**Avancement** : 257 stations traitées (Pays de la Loire, Bretagne, Centre-Val de Loire), 3 hivers complets chacune (novembre 2023 à mars 2026).

**Niveaux d'avancement** (méthode à garder) :
- Collecte : 16 % (257 stations sur environ 1 600 stations utilisables estimées en métropole, soit environ 17 par département × 96). Méthode à revoir quand l'année complète sera ajoutée (le dire alors).
- Calculs : 35 % (faits : écarts par situation, fiabilité brute, facteurs du terrain testés en laissant chaque station de côté ; manquent : mer et ville, effets régionaux, correction pour les nuits mi-couvertes et couvertes, ressenti, validation hors de l'Ouest).
- Objectif global : 10 %.

**Chiffres clés** : minimum de la nuit, erreur 9 fois sur 10 : ±2.1 °C nuit claire et calme (±1.7 °C corrigé), ±1.7 °C mi-couverte, ±1.2 °C couverte ou ventée, ±1.4 °C toutes nuits.

**Découvertes** :
- Le relief explique 25 % de l'erreur propre au lieu par nuit claire et calme → confirmée sur l'Ouest.
- L'eau n'ajoute rien une fois le relief pris en compte (fond : -1.2 / -1.4 / -0.4 °C ; léger contrebas : -0.8 / -0.6 / -0.8 °C selon la hauteur au-dessus de l'eau) → confirmée sur l'Ouest.
- La forêt améliore un peu → piste, gain faible.
- Par nuit couverte ou ventée, l'erreur vient presque toute du jour (0.70 °C) et peu du lieu (0.26 °C) → confirmée sur l'Ouest.

**Ce qui contredit** : les îles et la pointe bretonne sont bien plus chaudes que prévu par nuit claire (Groix +2.3, Belle-Île +1.7, Sibiril +1.4, Ploudalmézeau +1.1 °C), mais Quiberon est la station la plus froide (-3.6 °C, aérodrome sur l'isthme). Stations les moins bien expliquées : Châteaumeillant, Orléans-INRAE, Ploërdut, Romorantin (trop froides), St-Christophe, Épineuil (trop chaudes).
