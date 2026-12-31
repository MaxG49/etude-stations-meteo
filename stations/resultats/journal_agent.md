# Journal de l'agent — étude des stations

Dépôt public : ce journal ne contient ni nom de projet, ni hébergeur, ni information personnelle.

## 31 décembre 2026 (jeudi) : une correction propre à la montagne ; collecte toujours lente

**Calcul de nuit** : lancements des 27, 28, 29 et 30 déposés (vers 12-14 h UTC). Garde-temps : rien ne montre de coupure. Pas de vérification de inventaire.yml nécessaire (aucun jour manquant).
**Collecte** : 3, 3, 0 puis 3 lots reçus (Auvergne-Rhône-Alpes, hiver 2024-2025). Cache : 380 lots (137 / 143 / 100). Reste ~30 lots pour le 2e hiver et ~74 pour le 3e : au rythme de 2 à 3 lots par nuit, ~35 à 50 nuits (février). Le rythme baisse encore.

**Avancement** : 1 343 stations avec au moins un hiver (inchangé) ; 901 stations de plaine dans le moteur de correction (inchangé, fiabilité identique depuis le 23). Régions complètes : les 9 mêmes. En cours : Auvergne-Rhône-Alpes. Reste : Occitanie, Provence-Alpes-Côte d'Azur, Corse.
Collecte 84 % (1 343 / ~1 600, même méthode). Calculs 86 % (montagne testée, départements de côté ; manquent : Méditerranée, ressenti refait sur 901 stations, montagne à revoir avec toutes les Alpes). Objectif global 38 % (montagne ajoutée mais non complète ; Méditerranée et Sud manquent).

**Chiffres clés (fiabilite.md, section « Montagne »)** : 288 stations de montagne jusqu'à 1 500 m, 30 départements, 85 555 nuits. Nuit claire et calme : brute ±3,70 °C ; correction de plaine telle quelle ±3,23 ; mêmes facteurs avec coefficients de montagne ±2,91 (département de côté). Altitude et relief non borné : aucun gain. Nuits claires où l'erreur dépasse 2,5 °C : 26 → 20 → 15 %. Gain surtout dans les Alpes (±3,63 → ±3,0). haut1km pèse ~2,5 fois plus qu'en plaine. Au-dessus de 1 600 m : +2,8 °C en moyenne (inversion), hors zone des prés.

**Changements faits** : fiabilite.md, nouvelle section « Montagne ». Calcul hors dépôt : minima de chaque nuit calculés département par département (chargement léger, 529 704 nuits = analyse.md), puis même formule que correction.py appliquée aux stations hors domaine. Aucun script du dépôt modifié ; aucun appel Open-Meteo ; nuit.py, zone.txt et .github non touchés.

**Pour une intégration dans une app** : proposition à valider — garder la correction de plaine dans son domaine ; pour un point hors domaine jusqu'à 1 500 m, utiliser les coefficients de montagne (fiabilite.md) avec la même formule et les mêmes règles horaires (montée, matin, rien par nuit couverte ou ventée — ces règles n'ont pas encore été vérifiées en montagne) ; au-delà de 1 500 m, pas de correction. Les coefficients de montagne ne sont pas encore dans correction.json (ajout possible dans correction.py quand l'Auvergne-Rhône-Alpes sera complète).

**Décisions en attente (propriétaire)** : (1) collecte très lente : garder ou passer au secours « AROME France seul » ; (2) activer ou non la correction de nuit en plaine ; (3) d'accord pour ajouter une correction de montagne (jusqu'à 1 500 m) dans correction.py / correction.json ?

**À vérifier au prochain point** :
- Lots reçus par nuit.
- Montagne : vérifier les règles horaires (montée, matin) et l'effet sur le ressenti ; refaire quand l'Auvergne-Rhône-Alpes sera complète.
- Fonds de combe du Jura et de l'Ain (39240001, 39130002, 01247003) : −4 à −5 °C, mal expliqués.
- Refaire l'effet sur les conseils et le ressenti sur les 901 stations de plaine.

## 28 décembre 2026 (lundi) : la formule simple suffit ; collecte lente

**Calcul de nuit** : lancements des 24, 25, 26 et 27 déposés (vers 14 h UTC). inventaire.yml contient bien « schedule ». Garde-temps : rien ne montre de coupure (analyse et correction refaites chaque jour).
**Collecte** : 7, 9, 4 puis 3 lots de 5 stations reçus (23 lots, tous hiver 2024-2025 de l'Auvergne-Rhône-Alpes). Cache : 374 lots (2023-2024 : 137, 2024-2025 : 137, 2025-2026 : 100). 2e hiver de l'Auvergne-Rhône-Alpes à ~50 % ; reste ~36 lots pour lui et ~74 pour le 3e hiver, soit ~20 à 25 nuits au rythme actuel (fin janvier). Le rythme reste irrégulier et ne monte pas.

**Avancement** : 1 343 stations avec au moins un hiver ; 901 stations de plaine dans le moteur de correction (inchangé, les nouvelles données complètent des stations déjà comptées). Régions complètes : Pays de la Loire, Bretagne, Centre-Val de Loire, Normandie, Nouvelle-Aquitaine, Hauts-de-France, Île-de-France, Grand Est, Bourgogne-Franche-Comté. En cours : Auvergne-Rhône-Alpes. Reste : Occitanie, Provence-Alpes-Côte d'Azur, Corse.
Collecte 84 % (1 343 / ~1 600, même méthode). Calculs 82 % (modèle plus souple testé et écarté, département de côté ; manquent : montagne, Méditerranée, ressenti refait). Objectif global 35 % (inchangé).

**Chiffres clés** :
- Moteur de correction : inchangé (claire et calme ±2,4 → ±1,93 °C, mi-couverte ±1,9 → ±1,67, couverte ou ventée ±1,4 → ±1,31, toutes ±1,6 → ±1,45).
- Modèle plus souple (fiabilite.md) : ajouter altitude, distance à la mer, bâtiments, termes croisés, ou laisser des arbres de décision trouver la forme : gain nul à 0,02 °C. **La formule simple suffit, confirmé sur 9 régions de plaine.** La Haute-Vienne froide n'est pas due à l'altitude.

**Changements faits** : fiabilite.md, nouvelle section « Modèle plus souple ». Calcul hors dépôt avec un chargement léger (minimum de chaque nuit calculé lot par lot, ~2 min, peu de mémoire) qui reproduit exactement correction.json. Aucun script du dépôt modifié ; aucun appel Open-Meteo ; nuit.py, zone.txt et .github non touchés.

**Pour une intégration dans une app** : inchangé (voir le 17 décembre). Pas de facteur à ajouter.

**Décisions en attente (propriétaire)** : (1) collecte lente (3 à 9 lots par nuit) : garder ainsi (~fin janvier pour l'Auvergne-Rhône-Alpes, Occitanie et Sud bien plus tard) ou passer au secours « AROME France seul » ; (2) activer ou non la correction de nuit (règle « rien par nuit couverte ou ventée »).

**À vérifier au prochain point** :
- Lots reçus par nuit.
- Prochain calcul approfondi : montagne dès que l'Auvergne-Rhône-Alpes est complète ; en attendant, refaire l'effet sur les conseils et le ressenti sur les 901 stations (chargement léger).
- Mourmelon et 19237001 : emplacement exact (ancien terrain militaire, fond de vallée ?).
- Mettre le chargement léger dans correction.py / horaire.py si la mémoire du calcul de nuit devient juste.

## 24 décembre 2026 (jeudi) : la collecte repart doucement ; pas d'effet de zone

**Calcul de nuit** : lancements des 21, 22 et 23 déposés (vers 14 h UTC). inventaire.yml contient bien « schedule ». Garde-temps : rien ne montre une coupure (analyse et correction refaites chaque jour).
**Collecte** : la réparation du 21 marche, mais lentement : 6, 4 puis 3 lots de 5 stations reçus (13 lots, ~65 stations-hivers, tous hiver 2024-2025 de l'Auvergne-Rhône-Alpes). Cache : 351 lots (2023-2024 : 137, 2024-2025 : 114, 2025-2026 : 100). Le nombre de lots par nuit baisse : beaucoup de demandes mensuelles restent sans réponse (à confirmer avec le journal d'exécution). À ce rythme : ~15 nuits pour finir 2024-2025, ~18 pour 2025-2026, soit l'Auvergne-Rhône-Alpes complète vers fin janvier ; Occitanie, Provence-Alpes-Côte d'Azur et Corse bien plus tard.

**Avancement** : 1 343 stations avec au moins un hiver (Tour Eiffel retirée) ; 901 stations de plaine dans le moteur de correction (inchangé). Régions complètes : Pays de la Loire, Bretagne, Centre-Val de Loire, Normandie, Nouvelle-Aquitaine, Hauts-de-France, Île-de-France, Grand Est, Bourgogne-Franche-Comté. En cours : Auvergne-Rhône-Alpes (2e hiver ~20 %, 3e hiver à faire). Reste : Occitanie, Provence-Alpes-Côte d'Azur, Corse.
Collecte 84 % (1 343 / ~1 600, même méthode). Calculs 79 % (effet de zone testé et écarté, département et région de côté ; manquent : montagne, Méditerranée, modèle plus souple, ressenti refait). Objectif global 35 % (inchangé).

**Chiffres clés** :
- Moteur de correction (23 décembre) : 901 stations, 406 019 nuits. Claire et calme ±2,4 → ±1,93 °C, mi-couverte ±1,9 → ±1,67, couverte ou ventée ±1,4 → ±1,31, toutes ±1,6 → ±1,45. Stable depuis le 20.
- Effet de zone : aucun gain (meilleure variante ±1,93 → ±1,92 par nuit claire et calme, les autres pareil ou pire). Corrélation entre l'erreur restante d'une station et celle de ses voisines d'autres départements (50 km) : 0,02. Le reste (écart-type 0,72 °C par station) est purement local → **pas de correction de zone, confirmé sur 9 régions de plaine**.
- Départements « froids » ou « chauds » (87 −0,9, 56 −0,6, 68 +0,4, 36 +0,3) : ne se prolongent pas chez les voisins. Piste pour la Haute-Vienne : plateau de 300-600 m (altitude non testée comme facteur : à voir avec le « modèle plus souple »).
- Stations les plus mal expliquées par nuit claire et calme : 19237001 (−3,3), 56186003 (−3,1), 51388003 Mourmelon (−2,7), 22138003 (−2,4), 87146002 (−2,3) ; trop chaudes : 62054001 (+3,4), 67122001, 64301002, 19272001, 75110001 (+2,1 à +2,3).

**Changements faits** : fiabilite.md, nouvelle section « Effet de zone ». Calcul avec un chargement léger hors dépôt (lecture par lot, seulement les heures de nuit, float32) : il reproduit exactement correction.json (±2,4 / 1,93, 1,9 / 1,67, 1,4 / 1,31) et tient en mémoire (le chargement complet de correction.donnees() dépasse maintenant la mémoire d'une petite machine). Aucun script du dépôt modifié ; aucun appel Open-Meteo ; nuit.py, zone.txt et .github non touchés.

**Pour une intégration dans une app** : inchangé (voir le 17 décembre). Pas de carte de correction par zone à prévoir.

**Décisions en attente (propriétaire)** : (1) collecte très lente (3 à 6 lots par nuit) : regarder le journal d'exécution d'une nuit récente ; si la plupart des demandes échouent encore, passer au secours « AROME France seul » ; (2) activer ou non la correction de nuit (règle « rien par nuit couverte ou ventée »).

**À vérifier au prochain point** :
- Lots reçus par nuit (montent ou baissent ?) ; décision sur le secours.
- Prochain calcul approfondi : montagne si l'Auvergne-Rhône-Alpes est complète, sinon « modèle plus souple » (altitude, termes croisés, ex. Haute-Vienne), département de côté.
- Mourmelon et 19237001 : regarder leur emplacement (ancien terrain militaire, fond de vallée ?).
- Reprendre le chargement léger dans horaire.py / correction.py si la mémoire du calcul de nuit devient juste.

## 21 décembre 2026 (lundi) : la collecte est à l'arrêt depuis le 14 ; correction de jour inutile

**Calcul de nuit** : les lancements des 17, 18, 19 et 20 sont bien déposés (vers 12–13 h UTC ; le cron est à 10 h 43 UTC, inventaire.yml contient bien « schedule »). Celui du 21 n'est pas encore déposé au moment du point (6 h 12 UTC) : normal. Journal d'exécution toujours inaccessible.
**Problème** : aucune nouvelle prévision Open-Meteo depuis le 14 décembre. Le dossier donnees/cache n'a reçu aucun lot depuis ce jour-là (338 lots ; hiver 2023-2024 : 137, 2024-2025 : 101, 2025-2026 : 100, dont 37, 1 et 0 pour l'Auvergne-Rhône-Alpes), ecarts.md reste « Calcul incomplet » et analyse.md compte 1 344 stations / 12 047 931 heures chaque nuit depuis le 15. Six nuits (15 à 20) sans aucune réponse utile. Le point du 17 l'a manqué (il croyait que le 2e hiver de l'Auvergne-Rhône-Alpes avançait). Les nuits ne font plus que décrire le terrain des stations (terrain, terrain2, côte) et refaire l'analyse. Cause probable : l'archive Open-Meteo du modèle combiné ne répond plus (déjà très lente depuis le 7) ; impossible à confirmer sans le journal d'exécution.

**Avancement** : 1 344 stations (inchangé). Régions complètes : Pays de la Loire, Bretagne, Centre-Val de Loire, Normandie, Nouvelle-Aquitaine, Hauts-de-France, Île-de-France, Grand Est, Bourgogne-Franche-Comté. En cours : Auvergne-Rhône-Alpes (1er hiver presque fini, 2 hivers à faire, ~72 demandes). Reste : Occitanie, Provence-Alpes-Côte d'Azur, Corse.
Collecte 84 % (1 344 / ~1 600, même méthode). Calculs 76 % (correction de jour faite et validée département et région de côté ; manquent : montagne, Méditerranée, effet de zone, modèle plus souple, ressenti refait). Objectif global 35 % (inchangé : correction et décisions validées sur la plaine de 9 régions, ~53 % de la métropole).

**Chiffres clés (correction de jour, 902 stations de plaine, 409 164 jours, départements de côté)** :
- Maximum du jour : brut ±1,1 °C (ensoleillé ±1,4, gris ±1,0) ; avec un simple biais selon P ±0,98 ; avec le terrain ±0,96. Le terrain ne sert à rien le jour → **confirmé sur 9 régions de plaine**.
- Petit biais chaud : réel plus chaud que prévu de +0,2 (gris) à +0,44 °C (ensoleillé). Correction possible : max + (0,15 + 0,29·P), heure de jour + (0,09 + 0,39·P). Gain faible, sans effet notable sur les conseils (bande de jour de 5 °C) : **facultative**.
- Station aberrante : Tour Eiffel (−3,0 °C, capteur en hauteur) : à exclure de l'étude.

**Changements faits** : fiabilite.md, nouvelle section « Journée ». Calcul fait avec un script à part (hors dépôt), lecture d'analyse.charger() et des définitions de correction.py, sans rien modifier. Aucun appel Open-Meteo ; nuit.py, zone.txt et .github non touchés.

**Pour une intégration dans une app** : inchangé (voir le 17 décembre). Rien à ajouter le jour ; au plus un biais facultatif + (0,09 + 0,39·P) °C sur chaque heure de jour.

**Décisions en attente (propriétaire)** : (1) collecte bloquée depuis 6 nuits : passer au secours « AROME France seul » (prévu si rien avant ~16/12) ou regarder le journal d'exécution d'un lancement récent ; (2) activer ou non la correction de nuit (règle « rien par nuit couverte ou ventée ») ; (3) Tour Eiffel : retirée (accord du propriétaire).

**À vérifier au prochain point** :
- Le dossier cache a-t-il reçu de nouveaux lots ? Sinon, suite selon la décision (1).
- Montagne (prochain calcul approfondi), dès que l'Auvergne-Rhône-Alpes est complète ; sinon effet de zone (87, 56 contre 36, 17, 68 ; région de côté).
- Mourmelon (−2,4) : pourquoi ?
- Alléger horaire.py (float32, régions complètes seulement).

**Complément du 21 décembre (journaux d'exécution des 16 au 20 fournis)** :
- Cause du blocage trouvée : chaque nuit, « ecarts » n'envoie qu'UNE demande (hiver 2024-2025, 10 premières stations restantes, Auvergne-Rhône-Alpes). Open-Meteo ne répond pas en 7 min (« read operation timed out », une fois « handshake timed out », le 18 aussi des erreurs 502/503 du serveur). Après 3 essais (~27 min), l'étape abandonne pour toute la nuit ; les 79 autres demandes ne sont jamais tentées (« Demandes restantes : 80 »). Le quota n'est pas en cause : c'est le serveur d'archives qui ne répond pas, au moins pour cette demande.
- Le reste de la nuit va bien : terrain, côte, analyse et correction tournent ; le garde-temps n'a rien coupé (nuits finies en 58 à 116 min). Le terrain des 1 344 stations est maintenant complet.
- Pistes, à décider par le propriétaire (aucune faite) : (a) secours « AROME France seul » ; (b) demandes plus légères (moins de stations ou un mois à la fois : même quota, réponse plus rapide) ; (c) passer au lot suivant au lieu d'abandonner la nuit entière quand une demande échoue.
- Station Tour Eiffel (75107005) retirée de toute l'étude : nouvelle liste STATIONS_EXCLUES dans analyse.py (charger() la filtre ; correction.py et horaire.py en profitent). Chargement vérifié (1 343 stations). Effet visible dès le prochain calcul de nuit.

- **Collecte réparée (accord du propriétaire, options b et c)** : ecarts.py modifié. (1) Lots de 5 stations au lieu de 10, demandés mois par mois (5 demandes par lot et par hiver) : demandes bien plus légères, même quota au total ; le budget de la nuit est compté en « demandes d'avant » (10 stations × 1 hiver) et la pause entre deux demandes est proportionnelle à leur poids (même rythme d'appels pondérés). (2) Un lot sans réponse est sauté (redemandé au lancement suivant) au lieu d'arrêter toute la nuit ; arrêt pour la nuit seulement après 2 lots de suite sans réponse. Le fichier d'un lot n'est écrit qu'une fois ses 5 mois reçus : le format du cache ne change pas, les anciens lots de 10 restent valables. nuit.py, le budget de 80 et .github non touchés (nuit.py décompte 1 par fichier reçu, soit 2 fois le poids réel : il enchaîne un peu moins vite sur la région suivante, sans dépense en plus). Testé hors ligne avec une fausse réponse d'Open-Meteo (réussites, échecs, budget, panne totale). À vérifier au prochain point : nouveaux lots dans le cache et durée de l'étape « ecarts ».

## 17 décembre 2026 (jeudi) : 9 régions, ne pas corriger les nuits couvertes ou ventées

**Calcul de nuit** : lancement du 16 passé (dépôt à 12 h 40 UTC, toujours très en retard). Celui du 17 n'est pas encore déposé au moment du point (6 h 12 UTC), comme les jours précédents : pas un oubli. inventaire.yml contient bien « schedule ». Journal d'exécution toujours pas vu. ecarts.md = « Calcul incomplet » (budget de la nuit atteint : normal).

**Avancement** : 1 344 stations avec au moins un hiver complet (inchangé : la nuit du 16 a avancé le 2e hiver de l'Auvergne-Rhône-Alpes, sans nouvelle station). Régions complètes : Pays de la Loire, Bretagne, Centre-Val de Loire, Normandie, Nouvelle-Aquitaine, Hauts-de-France, Île-de-France, Grand Est, **Bourgogne-Franche-Comté** (nouvelle). En cours : Auvergne-Rhône-Alpes (2 hivers sur 3 restent à finir). Reste : Occitanie, Provence-Alpes-Côte d'Azur, Corse.
Collecte 84 % (1 344 / ~1 600, même méthode). Calculs 73 % (option « nuits couvertes » chiffrée ; correction confirmée sur 9 régions ; manquent : correction de jour, montagne, Méditerranée, effet de zone, ressenti refait). Objectif global 35 % (correction et décisions validées sur 844 stations de plaine, ~53 % de la métropole, hors montagne et Méditerranée).

**Chiffres clés** :
- Moteur de correction (16 décembre) : 844 stations, 380 310 nuits, 9 régions. Claire et calme ±2.4 → ±1.94 °C (département ou région de côté identiques), mi-couverte ±1.9 → ±1.67, couverte ou ventée ±1.3 → ±1.3, toutes ±1.6 → ±1.44. Cuvette × nuit claire −1.67 (−1.68 le 15) : stable. 81 stations de montagne écartées. La Bourgogne-Franche-Comté ne dégrade pas le gain → **confirmée sur l'Ouest, le Nord, l'Est et la Bourgogne-Franche-Comté (plaine)**.
- Option « pas de correction par nuit couverte ou ventée » (844 stations, ressenti sur 328 stations avec vent mesuré, 138 151 nuits, départements de côté). Nuits couvertes ou ventées : brute ±1.49, corrigée ±1.47 °C ; « prévu ≥ 0, réel < 0 » 1.7 % brut → 1.9 % corrigé ; « prévu entre 0 et 2,5, réel < 0 » 7.8 → 9.3 %. Toutes nuits : corrigée partout ±1.60, sans correction des nuits couvertes ±1.62, brute ±1.65. → ne pas corriger ces nuits supprime le défaut pour un coût négligeable : **option recommandée, confirmée sur 9 régions**. Corriger seulement les nuits claires et calmes : à rejeter (perd le petit gain mi-couvert, ±1.82 → ±1.90).
- Effet sur les décisions par nuit claire et calme (844 stations) : ±2.38 → ±2.11 °C ; erreur > bande 8.7 → 5.6 % ; « juste au-dessus de 0, réel dessous » 27 → 20 % (comme le 16 sur 775 stations).

**Changements faits** :
- Calcul de l'option via une copie allégée hors dépôt de la section « décisions » de horaire.py (lecture en float32, régions incomplètes non lues, une seule lecture des données) : tient en mémoire. Formules identiques à horaire.py ; ajoute seulement deux variantes (« rien par nuit couverte ou ventée », « nuits claires seulement »). horaire.md non refait.
- correction.py : APPLICATION_HORAIRE passe en version 2026-12-17 et gagne une clé « nuit_couverte_ou_ventee » (aucune correction si nuages moyens prévus ≥ 70 % ou vent moyen prévu ≥ 20 km/h). Donnée seulement, aucun calcul changé ; recopiée dans correction.json au prochain calcul de nuit. Import vérifié.
- fiabilite.md : mise à jour 9 régions + tableau de l'option.
Aucun appel Open-Meteo ; nuit.py, zone.txt et .github non touchés.

**Pour une intégration dans une app** : coefficients = version datée la plus récente de correction.json ; P avec nuages et vent MOYENS de la nuit prévue ; correction × ¼, ½, ¾ les 3 premières heures après le coucher, puis entière ; × 0,6 la 1re heure après le lever, × 0,3 la 2e, rien ensuite ; rien hors domaine (altitude > 600 m ou relief à 2 km au-delà de ±80 m) ; **nouveau : rien les nuits couvertes ou ventées (nuages moyens prévus ≥ 70 % ou vent moyen prévu ≥ 20 km/h)**.

**Décisions en attente (propriétaire)** : activer ou non la correction (avec la règle « rien par nuit couverte ou ventée », elle n'a plus d'effet négatif mesuré ; gain net par nuit claire et calme) ; fournir le journal d'exécution d'un lancement récent.

**À vérifier au prochain point** :
- correction.json du 17 ou 18 contient-il bien « nuit_couverte_ou_ventee » dans application_horaire ?
- Correction de jour (prochain calcul approfondi de la liste).
- Auvergne-Rhône-Alpes complète ? → premier test montagne (à part de la plaine).
- Effet de zone : 87, 56 contre 36, 17, 68 ; test constante par zone, région de côté.
- Mourmelon (−2.4) : pourquoi ?
- Alléger horaire.py lui-même (float32, régions complètes seulement) pour qu'il tienne en mémoire sans copie.

## 16 décembre 2026 (mercredi, point lancé à la main) : l'Est entre, la correction heure par heure tient sur 775 stations

**Calcul de nuit** : lancements des 14 et 15 passés (dépôts à 16 h 01 et 14 h 00 UTC, toujours très en retard sur l'heure prévue). Celui du 16 n'est pas encore déposé au moment du point. Journal d'exécution toujours pas vu : impossible de dire si le garde-temps coupe des étapes ; les résultats (analyse, correction, terrain) avancent pourtant chaque nuit.

**Avancement** : 1 344 stations avec au moins un hiver complet (983 le 14). Régions complètes (3 hivers) : Pays de la Loire, Bretagne, Centre-Val de Loire, Normandie, Nouvelle-Aquitaine, Hauts-de-France, Île-de-France, Grand Est. Bourgogne-Franche-Comté presque complète (139 stations). Auvergne-Rhône-Alpes (361 stations) a son premier hiver ; zone.txt l'a ajoutée tout seul. Reste : 2 hivers de l'Auvergne-Rhône-Alpes, puis Occitanie, Provence-Alpes-Côte d'Azur, Corse.
Collecte 84 % (1 344 / ~1 600, même méthode). Calculs 72 % (effet sur les décisions, profil horaire, P moyen/horaire et matin refaits sur 8 régions et confirmés ; manquent : correction de jour, montagne, Méditerranée, effet de zone, ressenti refait). Objectif global 33 % (correction et décisions validées sur 775 stations de plaine, ~48 % de la métropole, hors montagne et Méditerranée).

**Chiffres clés** :
- Moteur de correction (15 décembre) : 775 stations, 349 198 nuits, 8 régions. Claire et calme ±2.4 → ±1.91 °C (département ou région de côté identiques), mi-couverte ±1.8 → ±1.65, couverte ±1.3 → ±1.28, toutes ±1.5 → ±1.42. Le Grand Est et l'Île-de-France ne dégradent pas le gain → correction **confirmée sur l'Ouest, le Nord et l'Est de plaine**. haut1km×P : −1.68 (−1.79 le 13) : se stabilise. 80 stations de montagne écartées.
- Effet sur les décisions (horaire.py, 775 stations, ressenti sans couverture, 128 863 nuits hors vraie pluie) : claire et calme ±2.35 → ±2.07 °C ; erreur > demi-bande 35 → 31 % ; > bande 8.4 → 5.3 % ; « prévu entre 0 et 2,5, réel sous 0 » 27 → 20 % ; la correction déplace la prévision de plus d'une demi-bande 8.5 % des nuits claires ; change le côté de 0 1.8 % des nuits, avec raison 64 %. Mi-couverte : petit gain. Couverte ou ventée : aucun gain et léger défaut (« juste au-dessus de 0, réel dessous » 7.7 → 9.1 %).
- Heure par heure : P moyen meilleur que P horaire (confirmé) ; montée ¼ ½ ¾ 1 ≈ facteur libre (1.26 contre 1.25 d'écart type horaire, claire et calme) ; matin 0.66 / 0.31 / 0 appris (règle 0.6 / 0.3 / 0 confirmée). → **confirmée sur l'Ouest, le Nord et l'Est de plaine**.
- Analyse générale (1 344 stations, montagne comprise) : brut ±2.8 / 2.1 / 1.5 / 1.8 °C. Relief + haut1km + forêt (765 stations) : 1.05 → 0.75 (−29 %).

**Contradictions** : départements hors marge 6 sur 48 (claire et calme) et 7 sur 48 (mi-couverte), ≈ 2 attendus. Toujours 87 (−0.71) et 56 plus froids ; 36, 17, 72, 62 plus chauds ; nouveaux : 68 (+0.37) et 08 (+0.25) plus chauds par nuit mi-couverte. Effet de zone : piste qui se renforce. Stations les moins bien expliquées : St-Privat (−3.2), St-Germain-les-Belles (−2.4), Mourmelon (−2.4, plaine de Champagne, nouvelle), Bugeat (−2.1) ; montagne basque (Larrau, Iraty, Soum Couy) plus chaude.

**Changements faits** :
- horaire.py lancé par l'agent sur 775 stations. Le script tel quel dépasse la mémoire de l'espace de calcul (~6 Go) ; lancé via une copie hors dépôt qui lit les fichiers en float32, ne garde qu'une copie des données et libère les tableaux inutiles avant la section « décisions ». Calcul identique (aucune formule changée). horaire.md déposé (horaire.json non déposé).
- fiabilite.md : sections « correction validée » (775 stations) et « heure par heure et décisions » refaites.
- correction.py / correction.json NON modifiés : les facteurs horaires recopiés (version 2026-12-10) restent valables tels quels (confirmés le 16 décembre). Seule la date de version dans APPLICATION_HORAIRE pourrait être passée à 2026-12-16 lors d'une prochaine modification.
Aucun appel Open-Meteo ; nuit.py, zone.txt et .github non touchés.

**Pour une intégration dans une app** (sans changement de fond, confirmé sur 775 stations) : coefficients = version datée la plus récente de correction.json ; P avec nuages et vent MOYENS de la nuit prévue ; correction × ¼, ½, ¾ les 3 premières heures après le coucher, puis entière ; × 0,6 la 1re heure après le lever, × 0,3 la 2e, rien ensuite ; rien hors domaine (altitude > 600 m ou relief à 2 km au-delà de ±80 m). Proposition nouvelle à chiffrer : ne rien corriger les nuits couvertes ou ventées.

**Décisions en attente (propriétaire)** : activer ou non la correction (gain net seulement par nuit claire et calme : 1 nuit claire sur 12 déplacée de plus d'une demi-bande) ; fournir le journal d'exécution d'un lancement récent (heures de dépôt toujours tardives).

**À vérifier au prochain point** :
- Chiffrer « pas de correction par nuit couverte ou ventée » (horaire.py, petite option) : le défaut 7.7 → 9.1 % disparaît-il sans perdre ailleurs ?
- Bourgogne-Franche-Comté complète → 9 régions ; puis Auvergne-Rhône-Alpes : premier test montagne (altitude, vallée non bornée, à part de la plaine).
- Correction de jour (prochain calcul approfondi de la liste).
- Effet de zone : 87, 56 contre 36, 17, 68 ; test constante par zone, région de côté.
- Mourmelon (−2.4) : pourquoi ?
- Relancer horaire.py demande la copie allégée (mémoire) : envisager d'alléger horaire.py lui-même (lecture en float32, une seule lecture des données).

## 14 décembre 2026 (lundi) : la collecte a bondi, la correction tient sur 6 régions

**Calcul de nuit** : lancements des 10, 11, 12 et 13 passés (commits 14 h 49, 15 h 06, 16 h 01, 16 h 09 UTC). Celui du 14 (10 h 43 UTC) n'a pas encore eu lieu au moment du point. Les dépôts arrivent de plus en plus tard (5 h 25 après l'heure prévue le 13, pour une limite de 270 min) : soit GitHub retarde le départ, soit le garde-temps coupe des étapes. Impossible de trancher sans le journal d'exécution. ecarts.md = « Calcul incomplet » : normal quand le budget de la nuit est atteint.
- **Collecte repartie pour de bon** : 549 → **983 stations** avec au moins un hiver complet en 3 lancements. Nouvelle-Aquitaine et Hauts-de-France complètes ; zone.txt a gagné tout seul Île-de-France, Grand Est et Bourgogne-Franche-Comté. La piste de secours (AROME France seul) n'a plus lieu d'être.
- **Terrain en retard sur la collecte** (100 stations par nuit) : forêt connue pour 565 des 705 stations à nuits claires et calmes. Il rattrapera.

**Avancement** : régions complètes : Pays de la Loire, Bretagne, Centre-Val de Loire, Normandie, Nouvelle-Aquitaine, Hauts-de-France. En cours : Île-de-France, Grand Est, Bourgogne-Franche-Comté (premier hiver). Reste ensuite : Auvergne-Rhône-Alpes, Occitanie, Provence-Alpes-Côte d'Azur, Corse (montagne et Méditerranée).
Collecte 61 % (983 stations avec écarts / ~1 600, même méthode). Calculs 67 % (correction confirmée sur 6 régions dont le Nord ; rien de neuf ailleurs). Objectif global 27 % (correction validée sur 590 stations, soit ~37 % de la métropole, hors montagne, Méditerranée et Est).

**Chiffres clés** :
- Moteur de correction (correction.md du 13) : **590 stations**, 265 835 nuits, 6 régions. Claire et calme ±2.4 → ±1.89 °C (département ou région de côté, identiques) ; mi-couverte ±1.8 → ±1.61 ; couverte ou ventée ±1.3 → ±1.25 ; toutes ±1.5 → ±1.39. Plancher avec étalonnage sur place ±1.43 / 1.43 / 1.19 / 1.26. Le brut s'élargit avec les nouvelles régions (2.2 → 2.4) mais le gain reste ~0.5 °C (−21 %) → correction **confirmée sur l'Ouest et le Nord**. 29 stations de montagne écartées (Pyrénées).
- Coefficient clé haut1km×P : **−1.79** (−1.46 le 11, −1.43 le 9) : il a bougé de 20 % quand le Limousin et le Nord sont entrés (cuvette fermée par nuit claire ≈ −1.9 °C au lieu de −1.6). Les autres termes restent petits. Les facteurs heure par heure (¼, ½, ¾, 1 ; matin 0.6 / 0.3 / 0) ont été appris avec les anciens coefficients : à remesurer.
- Analyse générale (983 stations, montagne comprise) : brut ±2.6 / 2.0 / 1.4 / 1.6 °C. Relief + haut1km + forêt : 1.05 → 0.76 (−28 %) par nuit claire et calme, 0.67 → 0.48 (−29 %) mi-couverte. Ajouter hauteur au-dessus de l'eau + sable : 1 point de plus, sur moins de stations → dans la marge, pas retenu.

**Contradictions** : 7 départements hors marge sur 36 par nuit claire et calme (≈ 2 attendus), 6 sur 36 mi-couverte, presque les mêmes : plus froids que corrigé 87 (−0.71, s'aggrave), 56 (−0.43), 22 (−0.38), 80 (−0.32) ; plus chauds 36 (+0.38), 17 (+0.31), 72 (+0.21), 62 (+0.26 mi-couverte). Le 7 décembre c'était 5 sur 28. L'idée d'un effet régional reprend de la force (piste). Il ne s'agit pas seulement d'altitude : 22 et 80 sont bas et près de la Manche. Hypothèse : erreur du modèle propre à une zone (brumes, nuages bas). Test prévu : constante par zone ou correction « voisines », validée région de côté, quand le Nord-Est sera complet. Stations les moins bien expliquées : St-Privat (−3.1), St-Germain-les-Belles (87, −2.4), Bugeat (−2.1), Châteaumeillant (−2.0).

**Changements faits** : fiabilite.md mis à jour (brut sur 983 stations, correction sur 590 stations, rappel du 9). Aucun script modifié ; nuit.py non touché, budget inchangé.

**Pour une intégration dans une app** : inchangé sur le fond (P moyen de la nuit ; montée ¼, ½, ¾, 1 depuis le coucher ; ×0.6, ×0.3 puis rien après le lever). Les coefficients à recopier sont ceux de la version datée de correction.json la plus récente (2026-12-13) ; ceux du 10 sont dépassés (haut1km×P −1.46 → −1.79).

**Décisions en attente (propriétaire)** : intégration dans l'app (gain toujours modeste) ; relancer à la main horaire.py sur les 590 stations avant d'activer quoi que ce soit (l'agent ne peut pas lancer de calcul) ; fournir le journal d'exécution d'un lancement récent pour vérifier le garde-temps.

**À vérifier au prochain point** :
- Heure de fin des lancements : si le dépôt arrive encore après ~15 h 15 UTC, demander le journal d'exécution (départ retardé ou étapes coupées ?).
- Avancée de l'Île-de-France, du Grand Est et de la Bourgogne-Franche-Comté ; première région de l'Est complète → premier test de la correction hors Ouest/Nord (relief plus marqué, Vosges et Jura côté montagne).
- Stabilité de haut1km×P quand l'Est entre.
- Effet régional (87, 22, 80 contre 36, 17, 72) ; Limousin : altitude > 300 m, relief à 5-10 km.
- horaire.py refait sur 590 stations ? Comparer effet sur les décisions et facteurs horaires.
- Toujours à faire : part de l'erreur > demi-bande qui vient du jour (commune à toutes les stations).

## 11 décembre 2026 (vendredi, point lancé à la main) : la collecte repart

**Calcul de nuit** : le lancement du 10 a tourné (commit 14 h 49 UTC). Celui du 11 (10 h 43 UTC) n'a pas encore eu lieu au moment du point. Pas de coupure du garde-temps visible.
- **Collecte repartie** : 8 lots reçus le 10 (≈ 78 stations-hivers). Hiver 2024-2025 de la Nouvelle-Aquitaine TERMINÉ (fin du 64, 79, 86, 87) ; hiver 2025-2026 commencé (16 et début du 17, 20 stations). L'archive Open-Meteo répond de nouveau, au ralenti (8 lots sur 80 possibles). La piste de secours AROME France seul n'est plus urgente : à ne présenter que si la collecte recale plusieurs jours.
- **Étape « correction » de nuit : OK.** correction.json / .md / correction_historique.csv produits (première ligne datée 2026-12-10), facteurs horaires bien recopiés (P moyen ; ×0.25/0.5/0.75/1 depuis le coucher ; ×0.6/0.3/0 après le lever).

**Avancement** : régions complètes : Pays de la Loire, Bretagne, Centre-Val de Loire, Normandie. En cours : Nouvelle-Aquitaine (il manque l'hiver 2025-2026 pour ~190 stations, soit ~20 lots : 3 nuits au rythme du 10). Ensuite, région suivante ajoutée automatiquement. Reste : ~8 régions.
Collecte 34 % (549 stations avec écarts / ~1 600, même méthode ; inchangé, car les stations reçues le 10 étaient déjà comptées avec un hiver). Calculs 66 % (inchangé). Objectif global 20 %.

**Chiffres clés** :
- Moteur de correction, maintenant sur **357 stations** (20 de Nouvelle-Aquitaine entrées, 160 850 nuits) : claire et calme ±2.2 → ±1.78 °C (région de côté ±1.79) ; mi-couverte ±1.7 → ±1.55 ; couverte ou ventée ±1.2 → ±1.18 ; toutes ±1.4 → ±1.31. Identique au 9-10 à 0,01 °C près : la correction tient quand on ajoute des stations d'une autre région → confirmée sur l'Ouest. Coefficient clé haut1km×P −1.46 (−1.43 le 9) : stable. fiabilite.md reste valable tel quel.
- Analyse générale (549 stations, toutes non filtrées) : meilleure combinaison toujours relief + plus haut à 1 km + forêt (claire et calme 1.07 → 0.79, −26 % ; mi-couverte 0.68 → 0.49, −28 %).

**Contradiction à suivre** : la Haute-Vienne (87, 17 stations) reste plus froide que la correction ne le dit (−0.59 °C par nuit claire et calme, −0.34 mi-couverte ; hors marge dans les deux cas), comme la Corrèze (St-Privat −3.4, Bugeat −2.3) et Châteaumeillant (18, −2.1). 6 départements hors marge sur 31 (≈ 2 attendus). Hypothèse : plateaux du Limousin (altitude moyenne, sols froids, ciel plus clair que prévu ?) que le relief à 2 km ne voit pas → piste. À tester quand l'hiver 2025-2026 du Limousin sera reçu : altitude seule au-delà de 300 m, ou un relief à plus grande échelle (5-10 km).

**Changements faits** : aucun script modifié. nuit.py non touché, budget inchangé.

**Décisions en attente (propriétaire)** : intégration de la correction dans l'app (gain modeste, surtout nuits claires et calmes) ; secours AROME France seul seulement si la collecte recale.

**À vérifier au prochain point** :
- Combien de lots le 11 et le 12 ? Nouvelle-Aquitaine terminée (zone.txt a-t-il gagné une région) ?
- Quand la Nouvelle-Aquitaine sera complète : refaire horaire.py (Pyrénées hors domaine), regarder le compteur « station(s) écartée(s) » de correction.md (0 aujourd'hui alors que le 64 a des stations de montagne : normal tant que son hiver 2025-2026 manque, à confirmer).
- Limousin : tester altitude > 300 m et relief à 5-10 km (département de côté).
- Toujours à faire : part de l'erreur > demi-bande qui vient du jour (commune à toutes les stations).

## 10 décembre 2026 (jeudi) : correction heure par heure et effet sur les décisions

**Calcul de nuit** : lancements du 8 (02 h 39 et 12 h 43 UTC) et du 9 (12 h 32 UTC) bien passés ; celui du 10 (10 h 43 UTC) pas encore au moment du point. Aucune nouvelle prévision depuis le 8 midi (le 9 : 0 lot) : collecte toujours à 549 stations, Nouvelle-Aquitaine incomplète, archive Open-Meteo du modèle combiné toujours lente. L'étape « correction » n'a pas encore tourné de nuit (le lancement du 9 est passé avant son ajout) : correction.json / .md / correction_historique.csv seront produits au prochain lancement (calculés à la main aujourd'hui pour contrôle : identiques au 9, 337 stations, ±2.2 → ±1.77 °C par nuit claire et calme).

**Avancement** : Collecte 34 % (549 / ~1 600 stations, inchangé). Calculs 66 % (en plus : effet sur les décisions, profil horaire, P horaire ou moyen, matin, ressenti après correction ; manquent : montagne, Est, Méditerranée, ressenti de jour, mi-saison, validation sur la métropole). Objectif global 20 %.

**Nouveau script stations/horaire.py** (lancé à la main, ~1 min, aucun appel Open-Meteo ; réutilise correction.py et ressenti.py). Tout est validé en mettant chaque département de côté (coefficients ET facteurs horaires appris sans lui). Sorties resultats/horaire.md et horaire.json.

**Résultats (mesurés, 337 stations, 4 régions)** :
- Effet sur les décisions (ressenti du minimum, stations avec vent, 54 210 nuits hors vraie pluie) : claire et calme ±2.17 → ±1.98 °C ; erreur > demi-bande (1,25 °C) 31 → 29 % ; > bande (2,5 °C) 6,7 → 4,4 % ; prévu entre 0 et 2,5 °C mais réel sous 0 : 25 → 21 % ; la correction change le côté du seuil 0 dans 2,5 % des nuits, avec raison 65 %. Mi-couverte : ±1.81 → ±1.73, côté changé 2 %, raison 61 %. Couverte ou ventée : rien à gagner. → Gain réel mais modeste : l'erreur reste presque aussi large que la bande de confort. Confirmée sur l'Ouest.
- Profil horaire : l'écart se construit en 3-4 h après le coucher puis plateau jusqu'au lever (creux, nuit claire : −0.2, −0.6, −0.8, −0.9, puis −1.0 à −1.1 °C ; hauteur : +0.3 → +0.7). Facteur appris par heure (P moyen) : 0.26, 0.51, 0.63, 0.70, 0.74, puis ~0.8 (plateau < 1 car le minimum est l'heure la plus écartée). Forme simple retenue : ¼, ½, ¾ puis 1. Erreur horaire claire et calme (écart type) : 1.33 brut, 1.184 même correction partout, 1.160 rampe, 1.150 facteur appris ; sur le minimum : ±1.77 / ±1.78 / ±1.79 (neutre). → rampe confirmée sur l'Ouest (gain horaire faible, ~2 %).
- P horaire ou moyen : P moyen meilleur partout (horaire claire et calme 1.184 contre 1.199 ; mi-couverte 0.962 contre 0.994, P de l'heure pire que pas de correction ; minimum ±1.77 contre ±1.81, ±1.56 contre ±1.62). → garder P moyen de la nuit prévue. Confirmée sur l'Ouest.
- Matin : creux après nuit claire −0.85 °C à +1 h, −0.31 à +2 h, puis plus chaud que prévu (+0.2 à +0.5) partout. Part de la correction qui reste : 0.64, 0.31, −0.03, −0.22. Retenu : ×0.6, ×0.3, puis 0. Claire et calme +1 h ±2.2 → ±1.99, +2 h ±2.0 → ±1.89 ; correction gardée entière : pire que rien dès +2 h. Confirmée sur l'Ouest.

**Changements faits** : stations/horaire.py (nouveau). correction.py : bloc APPLICATION_HORAIRE (P moyen, facteur depuis le coucher 0.25/0.5/0.75/1, après le lever 0.6/0.3/0, daté 2026-12-10) recopié dans correction.json (clé « application_horaire ») et dans la partie « Prudence » de correction.md ; ces valeurs sont fixes : à remesurer à la main avec horaire.py quand les données augmentent. fiabilite.md : section « Correction heure par heure et effet sur les décisions ». nuit.py non touché, budget inchangé.

**Pour une intégration dans une app (rappel des définitions)** : correction de la nuit = formule de correction.json avec P = (1 − nuages moyens des heures de nuit prévues/100) × max(0, 1 − vent moyen/20) ; à l'heure h depuis la première heure sans soleil : × min(1, (h+1)/4) ; après le lever : × 0.6 la 1re heure avec soleil, × 0.3 la 2e, rien ensuite. Effet attendu sur le ressenti du minimum : voir fiabilite.md.

**Décisions en attente (propriétaire)** : intégration dans l'app (gain modeste : surtout les nuits claires et calmes, 1 à 3 nuits sur 100 changent de côté du seuil) ; secours AROME France seul si l'archive reste lente jusqu'au ~16 décembre.

**À vérifier au prochain point** :
- Le lancement du 10 a-t-il tourné, avec l'étape « correction » (ligne du jour dans correction_historique.csv, clé application_horaire dans correction.json) ? Nouvelles prévisions dans donnees/cache ?
- Si rien de nouveau d'ici le ~16 décembre : présenter la piste AROME France seul.
- Regarder si l'erreur > demi-bande vient surtout du jour (erreur commune à toutes les stations) : le terrain ne peut pas la corriger ; seul un étalonnage sur place ou une meilleure prévision le peut.
- Refaire horaire.py quand la Nouvelle-Aquitaine sera complète (Pyrénées hors domaine).

## 9 décembre 2026 (après-midi) : premier moteur de correction (4 régions complètes)

**Demande du propriétaire** : avancer sur les statistiques et le calcul de la température avec les 4 régions complètes (Pays de la Loire, Bretagne, Centre-Val de Loire, Normandie : 337 stations, 3 hivers, 151 834 nuits), en attendant Open-Meteo, avec un moteur qui puisse s'enrichir des découvertes à venir.

**Méthode** : un seul modèle continu au lieu de trois classes de nuit. Potentiel de refroidissement P = (1 − nuages/100) × max(0, 1 − vent/20 km/h), calculé avec la prévision (donc utilisable par une app). Correction du minimum = a + b·P + Σ (c + d·P) × facteur, facteurs relief (±40 m), plus haut à 1 km, forêt à 1 km. Validé en mettant de côté chaque département, puis chaque RÉGION entière.

**Résultats (mesurés, stations mises de côté)** : claire et calme ±2.2 → ±1.77 °C (région de côté ±1.78) ; mi-couverte ±1.7 → ±1.56 ; couverte ou ventée ±1.2 → ±1.17 ; toutes ±1.4 → ±1.31. Plancher avec étalonnage sur place ±1.4 / 1.4 / 1.12 / 1.21. Région de côté ≈ département de côté → la correction se transpose d'une région de l'Ouest à l'autre : confirmée sur l'Ouest.
Essais sans gain (département de côté) : humidité, température prévue, rafales, hauteur au-dessus de l'eau, sable, altitude ; potentiel en classes, au carré ou exponentiel (équivalents ou moins bons).
Coefficients : haut1km×P −1.43 (cuvette fermée par nuit claire : ~−1.6 °C), relief×P +0.05 (creux de 40 m : −2 °C), forêt×P −0.02 par %.

**Changements faits** : nouveau stations/correction.py (réglages FACTEURS, potentiel, DOMAINE en tête de fichier ; zone d'apprentissage = stations dont tous les hivers sont reçus, grandit toute seule ; montagne exclue : altitude > 600 m ou relief à 2 km au-delà de ±80 m). Sorties resultats/correction.json (coefficients, définitions des facteurs, domaine de validité, fiabilité), correction.md, correction_historique.csv (une ligne par jour : l'évolution de la fiabilité). nuit.py : étape « correction » après l'analyse (~15 s). fiabilite.md : tableau « Correction validée ».

**Pas fait, décision du propriétaire** : intégrer la correction dans l'app (il faudrait calculer relief, plus haut à 1 km et forêt pour chaque pré, une fois, avec les services IGN).

**À vérifier au prochain point** : l'étape « correction » a-t-elle tourné (correction_historique.csv a une ligne du jour) ? Ensuite : appliquer la correction au ressenti ; regarder si la correction déplace les décisions de couverture (nuits proches des seuils).

## 9 décembre 2026 : l'archive Open-Meteo est lente, pas bloquée

**Faits** : le cron est passé à 10 h 43 UTC le 8 (modifié par le propriétaire). Le lancement du 8 midi a reçu 5 lots (50 stations, hiver 2024-2025 : fin du 40, 47, une partie du 64), puis a calé. Celui du 9 midi : 0 lot, 3 essais de 180 s dépassés, abandon après 17 min (la réduction des essais marche).
**Tests du propriétaire dans son navigateur** : 1 station, hiver complet, modèle combiné : pas de réponse après 4 min ; 1 station, 1 mois, combiné : rien après 30 s ; 1 station, 1 mois, AROME France seul : 37 s, puis 5 s au second essai (peut-être gardé en mémoire par le serveur). Le 7, 2 jours et 1 variable : immédiat.
**Diagnostic révisé** : ce n'est pas GitHub, c'est l'archive des prévisions Météo-France d'Open-Meteo qui répond très lentement depuis le 7 décembre (d'autres utilisateurs signalent la même lenteur sur le modèle combiné). Elle répond parfois (5 lots le 8).
**Changement fait** : nuit.py laisse 7 min par essai au lieu de 3 (ecarts.DELAI, 180 s par défaut à la main ; DELAI_OPENMETEO = 420 dans nuit.py). 3 essais, ~27 min au pire. Budget inchangé.
**Piste de secours, décision au propriétaire, pas avant une semaine de blocage** : AROME France seul au lieu du modèle combiné (répond plus vite ; mais ce n'est plus exactement la prévision de l'app et ne se mélange pas avec les stations déjà reçues).
**À vérifier au prochain point** : nouveaux fichiers dans donnees/cache depuis le 9 ? Si oui, la collecte reprend au ralenti ; si rien pendant une semaine (jusqu'au ~16 décembre), présenter la piste de secours au propriétaire.

## 8 décembre 2026 : deuxième nuit sans prévisions

**Journal d'exécution (fourni par le propriétaire)** : même blocage que le 7, sur le même premier lot (hiver 2024-2025, 40227001…) : délais dépassés, dont 2 à l'établissement de la connexion (« handshake operation timed out »), puis un « 429 » (trop de demandes) au 8e essai ; abandon après 65 min, 80 demandes non utilisées. Le reste (terrain, analyse) a tourné.

**Diagnostic** (révisé le 9, voir ci-dessus) : la même demande, faite à la main depuis un navigateur, répond tout de suite (test du propriétaire, petite demande). Hypothèse du 8 : accès depuis les machines GitHub limité (adresses partagées ; minuit UTC est l'heure la plus chargée des tâches planifiées GitHub).

**Décisions du propriétaire** :
1. Heure de lancement déplacée (il a modifié lui-même .github/workflows/inventaire.yml, ligne cron) : 10 h 43 UTC, soit 11 h 43 à Paris. Les commits restent « Étude des stations : nuit ».
2. Fait : nuit.py fixe ecarts.ATTENTES = [60, 300] → 3 essais au plus au lieu de 9 (~65 min). ecarts.py : liste ATTENTES au niveau du module (9 essais par défaut pour un lancement à la main), plus d'attente inutile après le dernier essai. Budget inchangé.

## 7 décembre 2026 (après-midi) : ressenti avec la méthode de référence

Le propriétaire a fourni les réglages de référence du ressenti : température opérative standard (Campbell et Norman 1998), Tes = Tc − (Tc − Te)(r_poil + r_calme)/(r_poil + r_vent), Te = Tair + (R_soleil + R_IR)/(h_r + h_c) ; corps 38 °C, poil d'hiver 0,5 m²·K/W, cylindre de 60 cm (Hilpert), émissivité 0,95, ciel de Brutsaert corrigé par les nuages, vent ×0,67 (≥ 0,5 m/s), poil mouillé = moitié de l'isolation sous vraie pluie. Programmé dans stations/ressenti.py (lancé à la main, pas d'appel Open-Meteo). Le 8 décembre : réglages repris à l'identique (ciel × (1 − 0,84 c) + 0,84 c, profil de vent sur prairie, air selon la température), nuits de vraie pluie mises à part ; contrôle conforme (nuit calme à 2 °C : 0,9 / −1,3 / −3,6 °C selon le ciel).

**Résultat (212 stations avec vent, minimum de la nuit, mesuré)** : ressenti ±2.4 °C claire et calme, ±1.9 mi-couverte, ±1.4 couverte ou ventée, ±1.6 toutes (hors vraie pluie) ; à peine plus que la température (±2.3 / 1.7 / 1.2 / 1.4 sur ces stations). Plancher avec étalonnage sur place ±1.7 / 1.6 / 1.3 / 1.5. L'estimation du 7 au matin (±3.5 °C, formule simplifiée) exagérait le vent : remplacée. fiabilite.md mis à jour.

**Avancement** : Calculs 58 % (ressenti chiffré pour la prévision brute la nuit ; manquent le jour avec soleil, le poil mouillé, la correction appliquée au ressenti). Collecte 34 %, objectif global 18 %.

**À vérifier au prochain point** : chiffrer le ressenti après correction par le terrain, puis le ressenti de jour (soleil : rayonnement prévu des deux côtés, faute de mesure). Piste proposée au propriétaire : compter les nuits prévues juste au-dessus du seuil de ressenti mais mesurées en dessous, pour plusieurs marges (1, 2, 3 °C).

## 7 décembre 2026 (lundi)

**Calcul de nuit** : nuits des 5, 6 et 7 décembre bien lancées (schedule présent). MAIS la nuit du 7 n'a reçu AUCUNE prévision Open-Meteo (0 nouveau fichier dans donnees/cache, ecarts.md toujours « Calcul incomplet ») ; seuls terrain, terrain2, cote (100 stations) et l'analyse ont avancé. Journal d'exécution (fourni par le propriétaire) : lancement à 01 h 28 UTC ; dès la 1re demande (hiver 2024-2025, stations 1 à 10 = Landes 40227001… puis Lot-et-Garonne), 9 délais dépassés (« The read operation timed out », 180 s chacun) entre 01 h 28 et 02 h 38, puis abandon. Ni refus ni quota (pas de 429). Budget intact (80 demandes non utilisées). Collecte bloquée à 549 stations ; la Nouvelle-Aquitaine manque l'hiver 2025-2026 en entier et 2024-2025 pour 40 (en partie), 47, 64, 79, 86, 87.

**Avancement** : Collecte 34 % (549 / ~1 600, inchangé). Calculs 55 % (en plus : « plus haut à 1 km », correction des nuits mi-couvertes, tableau par département dans analyse.py, première estimation du ressenti ; manquent : montagne, Méditerranée, Est, mi-saison, correction du ressenti). Objectif global 17 %.

**Chiffres clés (537 stations avec terrain)** :
- Nuit claire et calme (430 stations, département de côté) : sans correction 1.06 °C ; relief 0.84 ; relief + forêt 0.82 ; relief + plus haut à 1 km + forêt 0.80 (−25 %). Sans les Pyrénées-Atlantiques (400 st.) : 0.97 → 0.68 (−30 %).
- Nuit mi-couverte (537 stations) : 0.67 → 0.49 (−27 %, relief + plus haut à 1 km + forêt) → confirmée sur l'Ouest. Fiabilité ±1.8 → ±1.7 °C (gain faible : l'erreur du jour domine).
- « Plus haut à 1 km » (part du terrain à 1 km plus haute que la station) : +3 points de gain sur les deux types de nuit, stable sans les Pyrénées → confirmée sur l'Ouest. Relief à 500 m ou 1 km seul : moins bon que 2 km ; ajouté à 2 km : +1 point seulement.
- Montagne (64, 30 stations) : fonds de vallée très profonds (−190 à −370 m) PLUS CHAUDS que prévu (+2 à +3 °C), sommet Soum Couy +7 °C (inversion). Relief non borné : bien pire (0.95). Donc relief borné à ±40 m conservé ; la montagne demande un traitement à part → piste (un seul département).
- Départements hors marge (claire et calme) : 5 sur 28 (1 attendu) : 64 +0.78, 56 −0.53, 23 −0.35, 53 −0.28, 36 +0.28. Hors 64, effet régional faible ; mi-couverte 1 sur 31 → toujours pas d'effet régional en plaine.

**Changements faits** : analyse.py : facteur « haut1km » (plus_haut_1000m), section 4 « nuits mi-couvertes » (même validation), ligne « départements hors marge » pour chaque type de nuit, nouvelles clés JSON (modeles_mi_couverte, fiabilite_corrigee_mi_couverte, departements_hors_marge). fiabilite.md réécrit (température + ressenti).

**À vérifier au prochain point** :
- La nouvelle section 4 tourne-t-elle bien dans l'analyse de nuit ?
- Montagne : quand l'Auvergne-Rhône-Alpes arrive, tester une correction propre à la montagne (altitude de la station, profondeur de vallée non bornée mais séparée de la plaine).
- Corrèze (St-Privat −3.4, Bugeat −2.4) toujours mal expliquée.

## 6 décembre 2026 : analyse à la demande, stations avec terrain uniquement

**Données** (dépôt après la nuit du 6 décembre) : 549 stations étudiées (5 régions ; Nouvelle-Aquitaine en cours, ecarts.md = « Calcul incomplet »), 437 avec terrain complet (terrain.csv + terrain2.csv), 4,39 millions d'heures pour ces 437. 388 ont ≥ 10 nuits claires et calmes. Analyse faite hors dépôt (script local reprenant analyse.py, filtré sur les stations avec terrain) ; analyse.md du dépôt n'est PAS filtré.

**Fiabilité brute, minimum de la nuit, 437 stations** (mesuré) : claire et calme ±2.40 °C (lieu 1.02, jour 0.90) ; mi-couverte ±1.80 (0.63 / 0.90) ; couverte ou ventée ±1.30 (0.28 / 0.73) ; toutes ±1.50. Plus large qu'avant : le Limousin (19, 23) et la Dordogne apportent des stations plus difficiles.

**Terrain, nuit claire et calme (388 stations, département de côté)** : sans correction 0.976 °C ; relief 0.746 (−24 %) ; relief + forêt 0.710 (−27 %) ; mer, côte, bâti (nombre de bâtiments à 500 m, proxy « ville ») n'ajoutent rien (0.708-0.748) ; tout ensemble 0.709. Station de côté ≈ département de côté partout → les corrections se transposent bien. Fiabilité corrigée claire et calme ≈ ±1.9 °C (estimé), plancher avec étalonnage sur place ±1.5 °C.

**Mer** : cote.py corrigé (case vide = pas de côte à moins de 20 km → 25 km, au lieu d'écarter la station). Avec toutes les stations, la mer n'apporte rien une fois le relief pris en compte ; à relief égal pas de pente nette (creux : −0.90 à < 1 km, −1.19 à 3-10 km, −1.09 à > 20 km ; hauteur : −0.43, +0.04, +0.08). Groupes côtiers < 10 stations → piste « la mer ne joue pas, sauf îles ».

**Effets régionaux** (écart restant après relief + forêt, par département, ±2 erreurs types) : 3 départements sur 26 sortent de la marge (36 +0.30, 53 −0.36, 56 −0.46) ; environ 1 attendu par hasard → piste faible. Correction « voisines » (3, 5 ou 8 plus proches, 22-36 km) : n'améliore rien, aggrave même à poids plein → l'écart propre au lieu est très local, pas régional → confirmée sur l'Ouest. Pas d'effet régional à ajouter pour l'instant ; à revoir avec montagne, Est et Méditerranée.

**Contradictions** : Corrèze très mal expliquée (St-Privat −3.7, Bugeat −2.2, Égletons −1.9, mais Tulle +2.2) : en moyenne montagne, le relief mesuré à 2 km ne suffit pas (vallées encaissées, plateaux).

**Avancement** : Collecte 34 % (549 / ~1 600 ; Nouvelle-Aquitaine pas finie). Calculs 45 %. Objectif global 15 %.

**Découvertes, niveau** : relief confirmée sur l'Ouest ; forêt confirmée sur l'Ouest (gain stable de 3 points sur 388 stations, département de côté) ; eau sans effet à relief égal confirmée sur l'Ouest ; mer et ville sans effet = piste ; pas d'effet régional = confirmée sur l'Ouest.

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
