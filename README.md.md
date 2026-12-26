# Station météo simulée

Programme Python en console (Python 3, aucune dépendance à installer).

## Lancer

```
python station_meteo.py
```

(`py station_meteo.py` sous Windows si `python` ne marche pas.)

Le programme demande le nombre de mesures et l'intervalle (Entrée = valeurs par défaut),
simule les mesures, les enregistre dans `mesures.csv`, puis affiche le tableau,
les statistiques (min, max, moyenne) et les alertes de seuil.

## Fonctionnement

| Partie | Rôle |
|--------|------|
| Capteurs | Température et humidité simulées par marche aléatoire, bornées aux limites du capteur |
| CSV | Écriture et relecture de `mesures.csv` (horodatage, temperature_c, humidite_pct) |
| Statistiques | Min, max et moyenne calculés à la main |
| Alertes | Température > 35 °C ou humidité > 80 % (seuils modifiables en haut du fichier) |

## Tests

```
python test_station_meteo.py
```

## Répartition pour 3 membres

- Membre 1 : capteurs
- Membre 2 : CSV
- Membre 3 : statistiques, alertes et programme principal
