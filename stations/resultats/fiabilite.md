# Fiabilité de la prévision — minimum de la nuit, en hiver

Mis à jour le 4 décembre 2026, à partir de 257 stations (Pays de la Loire, Bretagne, Centre-Val de Loire), hivers 2023-2026.

« ±x °C » veut dire : 9 fois sur 10, la vraie température minimale tombe à moins de x °C de la prévision.

## Température réelle

| Type de nuit | Prévision brute | Avec la meilleure correction validée | Au mieux avec un étalonnage sur place |
|---|---|---|---|
| claire et calme | ±2.1 °C (mesuré) | ±1.7 °C (mesuré, correction relief + forêt) | ±1.4 °C (estimé) |
| mi-couverte | ±1.7 °C (mesuré) | pas encore calculé | ±1.4 °C (estimé) |
| couverte ou ventée | ±1.2 °C (mesuré) | pas encore calculé | ±1.2 °C (estimé : presque rien à gagner) |
| toutes | ±1.4 °C (mesuré) | pas encore calculé | — |

Comment l'estimé est obtenu : si on retire tout ce qui est propre au lieu, il ne reste que l'erreur qui change d'un jour à l'autre (écart type « au sein d'une station » × 1,645).

Ce que ça veut dire : par nuit claire et calme, la moitié de l'erreur vient du lieu (corrigeable) ; par nuit couverte ou ventée, presque toute l'erreur vient du jour (pas corrigeable par le terrain).

## Ressenti

Pas encore calculé. Il faut l'erreur sur le vent, mesurée seulement dans environ 3 stations sur 10, et l'étape « ecarts » ne compare pas encore le vent. Au minimum, l'erreur sur le ressenti est égale à celle de la température ; le vent l'augmente.

## Limites

- Les stations Météo-France servent au modèle de prévision pour se recaler : loin d'une station, l'erreur est probablement plus grande.
- Les prévisions archivées sont les premières heures de chaque prévision ; une prévision faite la veille est un peu moins juste.
- Seulement 3 régions de l'Ouest : rien n'est encore validé pour la montagne, la Méditerranée ou l'Est.
