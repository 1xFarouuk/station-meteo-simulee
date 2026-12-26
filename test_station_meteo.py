import os
import random
import tempfile

from station_meteo import *

random.seed(1)

# --- Capteurs ---
mesures = faire_mesures(200, 5)
assert len(mesures) == 200
for m in mesures:
    assert -10 <= m["temperature_c"] <= 50
    assert 0 <= m["humidite_pct"] <= 100
assert mesures[1]["horodatage"] > mesures[0]["horodatage"]
try:
    faire_mesures(0)
    raise SystemExit("devrait échouer")
except ValueError:
    pass

# --- CSV : aller-retour ---
with tempfile.TemporaryDirectory() as dossier:
    chemin = os.path.join(dossier, "m.csv")
    ecrire_csv(mesures, chemin)
    with open(chemin, encoding="utf-8") as f:
        assert f.readline().strip() == "horodatage,temperature_c,humidite_pct"
    assert lire_csv(chemin) == mesures

# --- Statistiques ---
assert statistiques([10, 20, 30]) == (10, 30, 20.0)
assert statistiques([5]) == (5, 5, 5.0)
assert statistiques([-3, 4, 2]) == (-3, 4, 1.0)
try:
    statistiques([])
    raise SystemExit("devrait échouer")
except ValueError:
    pass

# --- Alertes ---
test = [
    {"horodatage": "t1", "temperature_c": 20.0, "humidite_pct": 50.0},
    {"horodatage": "t2", "temperature_c": 36.0, "humidite_pct": 50.0},
    {"horodatage": "t3", "temperature_c": 20.0, "humidite_pct": 85.0},
    {"horodatage": "t4", "temperature_c": 35.0, "humidite_pct": 80.0},  # pile sur le seuil : pas d'alerte
]
alertes = detecter_alertes(test)
assert len(alertes) == 2
assert "t2" in alertes[0] and "t3" in alertes[1]

print("Tous les tests passent.")
