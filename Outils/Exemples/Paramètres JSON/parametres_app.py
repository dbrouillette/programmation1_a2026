"""Mémorise le thème choisi dans parametres.json."""

import json
from pathlib import Path

CHEMIN_PARAMETRES = Path(__file__).parent / "parametres.json"
PARAMETRES_DEFAUT = {"theme": "clair", "volume": 5}


def charger_parametres():
    parametres = PARAMETRES_DEFAUT.copy()
    try:
        with open(CHEMIN_PARAMETRES, "r", encoding="utf-8") as fichier:
            lus = json.load(fichier)
    except FileNotFoundError:
        return parametres
    except (json.JSONDecodeError, UnicodeDecodeError):
        print("Fichier illisible. Valeurs par défaut utilisées.")
        return parametres

    if type(lus) != dict:
        return parametres

    for cle, defaut in PARAMETRES_DEFAUT.items():
        valeur = lus.get(cle, defaut)
        if type(valeur) == type(defaut):
            parametres[cle] = valeur
    return parametres


def sauvegarder_parametres(parametres):
    with open(CHEMIN_PARAMETRES, "w", encoding="utf-8") as fichier:
        json.dump(parametres, fichier, indent=4, ensure_ascii=False)


def main():
    parametres = charger_parametres()
    print("Thème actuel :", parametres["theme"])

    choix = input("Choisis clair ou sombre (Entrée pour garder le thème) : ").strip()
    if choix in ("clair", "sombre"):
        parametres["theme"] = choix
        sauvegarder_parametres(parametres)


if __name__ == "__main__":
    main()
