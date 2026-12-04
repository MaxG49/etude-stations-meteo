# Étude des stations météo : écart entre prévision et mesure

Pour chaque station Météo-France de métropole, on compare la température mesurée à la prévision Open-Meteo (modèles Météo-France), par situation météo, puis on cherche ce qui explique l'écart propre à chaque lieu (relief, eau, végétation, sol, mer).

Les calculs tournent chaque nuit avec GitHub Actions (`stations/nuit.py`) ; les résultats sont dans `stations/resultats/` :

- `analyse.md` / `analyse.json` : le point complet et les chiffres clés ;
- `ecarts.md` / `ecarts.csv` : l'écart station par station ;
- `fiabilite.md` : l'erreur 9 fois sur 10 sur le minimum de la nuit ;
- `terrain.csv`, `terrain2.csv`, `cote.csv` : la description du terrain autour de chaque station.

Sources : Météo-France (data.gouv.fr), Open-Meteo, IGN (Géoplateforme), SoilGrids (ISRIC).
