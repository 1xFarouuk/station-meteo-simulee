#!/usr/bin/env python3
"""Station météo simulée

Mesures de température et d'humidité simulées, enregistrées en CSV,
avec min, max, moyenne et alerte de seuil.

Répartition prévue pour 3 membres :
  - Membre 1 : section CAPTEURS (génération des mesures simulées)
  - Membre 2 : section CSV (écriture et lecture du fichier)
  - Membre 3 : section STATISTIQUES ET ALERTES, et le programme principal
"""

import csv
import random
from datetime import datetime, timedelta

FICHIER = "mesures.csv"
ENTETE = ["horodatage", "temperature_c", "humidite_pct"]

SEUIL_TEMP_MAX = 35.0   # alerte si la température dépasse ce seuil (°C)
SEUIL_HUM_MAX = 80.0    # alerte si l'humidité dépasse ce seuil (%)


# ======================================================================
# CAPTEURS
# ======================================================================

class Capteur:
    """Capteur simulé : la valeur varie un peu à chaque lecture (marche aléatoire),
    puis reste dans les limites physiques du capteur."""

    def __init__(self, depart, pas, minimum, maximum):
        self.valeur = depart
        self.pas = pas
        self.minimum = minimum
        self.maximum = maximum

    def lire(self):
        self.valeur += random.uniform(-self.pas, self.pas)
        self.valeur = max(self.minimum, min(self.maximum, self.valeur))
        return round(self.valeur, 1)


def creer_capteurs():
    temperature = Capteur(depart=25.0, pas=2.0, minimum=-10.0, maximum=50.0)
    humidite = Capteur(depart=60.0, pas=5.0, minimum=0.0, maximum=100.0)
    return temperature, humidite


def faire_mesures(nombre, intervalle_min=10, debut=None):
    """Simule 'nombre' mesures espacées de 'intervalle_min' minutes."""
    if nombre <= 0:
        raise ValueError("Le nombre de mesures doit être positif.")
    capteur_t, capteur_h = creer_capteurs()
    moment = debut or datetime.now().replace(microsecond=0)
    mesures = []
    for _ in range(nombre):
        mesures.append({
            "horodatage": moment.strftime("%Y-%m-%d %H:%M:%S"),
            "temperature_c": capteur_t.lire(),
            "humidite_pct": capteur_h.lire(),
        })
        moment += timedelta(minutes=intervalle_min)
    return mesures


# ======================================================================
# CSV
# ======================================================================

def ecrire_csv(mesures, fichier=FICHIER):
    with open(fichier, "w", newline="", encoding="utf-8") as f:
        ecrivain = csv.DictWriter(f, fieldnames=ENTETE)
        ecrivain.writeheader()
        ecrivain.writerows(mesures)


def lire_csv(fichier=FICHIER):
    """Relit le fichier CSV et convertit les valeurs en nombres."""
    mesures = []
    with open(fichier, newline="", encoding="utf-8") as f:
        for ligne in csv.DictReader(f):
            mesures.append({
                "horodatage": ligne["horodatage"],
                "temperature_c": float(ligne["temperature_c"]),
                "humidite_pct": float(ligne["humidite_pct"]),
            })
    return mesures


# ======================================================================
# STATISTIQUES ET ALERTES
# ======================================================================

def statistiques(valeurs):
    """Renvoie (minimum, maximum, moyenne) d'une liste de nombres."""
    if not valeurs:
        raise ValueError("Aucune valeur à analyser.")
    minimum = valeurs[0]
    maximum = valeurs[0]
    total = 0
    for v in valeurs:
        if v < minimum:
            minimum = v
        if v > maximum:
            maximum = v
        total += v
    return minimum, maximum, round(total / len(valeurs), 1)


def detecter_alertes(mesures, seuil_temp=SEUIL_TEMP_MAX, seuil_hum=SEUIL_HUM_MAX):
    """Liste les mesures qui dépassent un seuil."""
    alertes = []
    for m in mesures:
        if m["temperature_c"] > seuil_temp:
            alertes.append(
                f"{m['horodatage']} : température {m['temperature_c']} °C > {seuil_temp} °C")
        if m["humidite_pct"] > seuil_hum:
            alertes.append(
                f"{m['horodatage']} : humidité {m['humidite_pct']} % > {seuil_hum} %")
    return alertes


# ======================================================================
# PROGRAMME PRINCIPAL
# ======================================================================

def afficher_mesures(mesures):
    print(f"\n{'Horodatage':<21}{'Temp (°C)':>10}{'Humidité (%)':>14}")
    print("-" * 45)
    for m in mesures:
        print(f"{m['horodatage']:<21}{m['temperature_c']:>10}{m['humidite_pct']:>14}")


def afficher_rapport(mesures):
    temperatures = [m["temperature_c"] for m in mesures]
    humidites = [m["humidite_pct"] for m in mesures]
    t_min, t_max, t_moy = statistiques(temperatures)
    h_min, h_max, h_moy = statistiques(humidites)
    print("\n--- Statistiques ---")
    print(f"Température : min {t_min} °C | max {t_max} °C | moyenne {t_moy} °C")
    print(f"Humidité    : min {h_min} %  | max {h_max} %  | moyenne {h_moy} %")
    alertes = detecter_alertes(mesures)
    print("\n--- Alertes ---")
    if alertes:
        for a in alertes:
            print("ALERTE", a)
    else:
        print("Aucune alerte.")


def lire_entier_positif(message, defaut):
    while True:
        saisie = input(f"{message} [{defaut}] : ").strip()
        if saisie == "":
            return defaut
        try:
            valeur = int(saisie)
            if valeur > 0:
                return valeur
        except ValueError:
            pass
        print("  Erreur : entrez un entier positif.")


def main():
    print("=== STATION MÉTÉO SIMULÉE ===")
    nombre = lire_entier_positif("Nombre de mesures", 20)
    intervalle = lire_entier_positif("Minutes entre deux mesures", 10)

    mesures = faire_mesures(nombre, intervalle)
    ecrire_csv(mesures)
    print(f"\n{nombre} mesures simulées et enregistrées dans {FICHIER}.")

    # On relit le fichier pour travailler sur ce qui a vraiment été enregistré.
    mesures = lire_csv()
    afficher_mesures(mesures)
    afficher_rapport(mesures)


if __name__ == "__main__":
    main()
