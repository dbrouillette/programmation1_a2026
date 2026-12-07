"""Recettes prêtes à importer : saisies validées et fichiers (Cours 05 à 09).

Copie ce fichier à côté de ton programme, puis importe ce dont tu as besoin :

    from recettes import lire_entier, lire_texte, charger_json, sauvegarder_json

Lance ce fichier directement pour voir une démonstration de chaque fonction.
"""

import csv
import json


# ---------------------------------------------------------------------------
# Saisies validées (fiches 5.3, 7.4 et 7.6)
# ---------------------------------------------------------------------------
def lire_entier(message, minimum=0, maximum=99):
    """Demande un nombre entier jusqu'à ce que la saisie soit valide.

    Args:
        message (str): Le message affiché à l'utilisateur.
        minimum (int, optional): La plus petite valeur acceptée. Par défaut 0.
        maximum (int, optional): La plus grande valeur acceptée. Par défaut 99.

    Returns:
        int: L'entier saisi, compris entre minimum et maximum.
    """
    valide = False
    while not valide:
        try:
            valeur = int(input(message))
            if minimum <= valeur <= maximum:
                valide = True
            else:
                print(f"Erreur : entrez un nombre entre {minimum} et {maximum}.")
        except ValueError:
            print("Erreur : ce n'est pas un nombre entier.")
    return valeur


def lire_reel(message, minimum=0.0, maximum=1_000_000.0):
    """Demande un nombre réel jusqu'à ce que la saisie soit valide.

    La virgule décimale est acceptée : « 12,5 » donne 12.5.

    Args:
        message (str): Le message affiché à l'utilisateur.
        minimum (float, optional): La plus petite valeur acceptée. Par défaut 0.
        maximum (float, optional): La plus grande valeur acceptée. Par défaut 1 000 000.

    Returns:
        float: Le nombre saisi, compris entre minimum et maximum.
    """
    valide = False
    while not valide:
        try:
            valeur = float(input(message).replace(",", "."))
            if minimum <= valeur <= maximum:
                valide = True
            else:
                print(f"Erreur : entrez un nombre entre {minimum} et {maximum}.")
        except ValueError:
            print("Erreur : ce n'est pas un nombre.")
    return valeur


def lire_texte(message):
    """Demande un texte jusqu'à ce qu'il ne soit pas vide.

    Args:
        message (str): Le message affiché à l'utilisateur.

    Returns:
        str: Le texte saisi, sans espaces au début ni à la fin.
    """
    texte = input(message).strip()
    while texte == "":
        print("Erreur : la réponse ne peut pas être vide.")
        texte = input(message).strip()
    return texte


def lire_choix(message, choix_valides):
    """Demande une réponse jusqu'à ce qu'elle fasse partie des choix valides.

    Args:
        message (str): Le message affiché à l'utilisateur.
        choix_valides (tuple): Les réponses acceptées, en minuscules. Ex. : ("1", "2", "0").

    Returns:
        str: La réponse saisie, en minuscules.
    """
    reponse = input(message).strip().lower()
    while reponse not in choix_valides:
        print(f"Erreur : choisissez parmi {', '.join(choix_valides)}.")
        reponse = input(message).strip().lower()
    return reponse


def lire_oui_non(message):
    """Pose une question fermée jusqu'à obtenir « o » ou « n ».

    Args:
        message (str): La question affichée à l'utilisateur.

    Returns:
        bool: True si l'utilisateur répond « o », False s'il répond « n ».
    """
    return lire_choix(message, ("o", "n")) == "o"


# ---------------------------------------------------------------------------
# Fichiers texte (fiches 8.3 à 8.5)
# ---------------------------------------------------------------------------
def charger_lignes(chemin):
    """Renvoie la liste des lignes non vides d'un fichier texte.

    Args:
        chemin (Path): Le chemin du fichier.

    Returns:
        list: Les lignes, sans le \\n. Une liste vide si le fichier est absent.
    """
    lignes = []
    try:
        with open(chemin, "r", encoding="utf-8") as fichier:
            for ligne in fichier:
                ligne = ligne.strip()
                if ligne != "":
                    lignes.append(ligne)
    except FileNotFoundError:
        pass
    return lignes


def sauvegarder_lignes(chemin, lignes):
    """Réécrit un fichier texte au complet, une valeur par ligne.

    Args:
        chemin (Path): Le chemin du fichier.
        lignes (list): Les valeurs à écrire.
    """
    with open(chemin, "w", encoding="utf-8") as fichier:
        for ligne in lignes:
            fichier.write(f"{ligne}\n")


# ---------------------------------------------------------------------------
# Fichiers CSV (fiche 8.6 et fiche Outils : Module csv)
# ---------------------------------------------------------------------------
def charger_csv_dict(chemin):
    """Renvoie la liste de dictionnaires d'un fichier CSV; l'en-tête sert de clés.

    ⚠️ Toutes les valeurs sont des chaînes : convertis toi-même les nombres.

    Args:
        chemin (Path): Le chemin du fichier.

    Returns:
        list: Un dictionnaire par rangée. Une liste vide si le fichier est absent.
    """
    rangees = []
    try:
        with open(chemin, "r", encoding="utf-8", newline="") as fichier:
            for rangee in csv.DictReader(fichier):
                rangees.append(rangee)
    except FileNotFoundError:
        pass
    return rangees


def sauvegarder_csv_dict(chemin, rangees, colonnes):
    """Réécrit un fichier CSV au complet à partir d'une liste de dictionnaires.

    Args:
        chemin (Path): Le chemin du fichier.
        rangees (list): Les dictionnaires à écrire.
        colonnes (list): Les clés, dans l'ordre des colonnes du fichier.
    """
    with open(chemin, "w", encoding="utf-8", newline="") as fichier:
        ecrivain = csv.DictWriter(fichier, fieldnames=colonnes)
        ecrivain.writeheader()
        ecrivain.writerows(rangees)


# ---------------------------------------------------------------------------
# Fichiers JSON (fiche 9.5 et fiche Outils : Module json)
# ---------------------------------------------------------------------------
def charger_json(chemin, defaut):
    """Renvoie les données d'un fichier JSON.

    Args:
        chemin (Path): Le chemin du fichier.
        defaut: La valeur renvoyée si le fichier est absent ou invalide (ex. : [] ou {}).

    Returns:
        Les données lues (liste ou dictionnaire), ou defaut.
    """
    try:
        with open(chemin, "r", encoding="utf-8") as fichier:
            return json.load(fichier)
    except FileNotFoundError:
        return defaut
    except json.JSONDecodeError:
        print(f"Erreur : le fichier {chemin.name} est invalide.")
        return defaut


def sauvegarder_json(chemin, donnees):
    """Écrit des données (liste ou dictionnaire) dans un fichier JSON lisible.

    Args:
        chemin (Path): Le chemin du fichier.
        donnees: Les données à écrire.
    """
    with open(chemin, "w", encoding="utf-8") as fichier:
        json.dump(donnees, fichier, indent=4, ensure_ascii=False)


# ---------------------------------------------------------------------------
# Démonstration : exécutée seulement si on lance ce fichier directement
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    from pathlib import Path

    dossier = Path(__file__).parent
    age = lire_entier("Âge : ", 1, 120)
    taille = lire_reel("Taille (m) : ", 0.5, 2.5)
    nom = lire_texte("Nom : ")
    print(f"{nom}, {age} ans, {taille:.2f} m")

    if lire_oui_non("Tester les fichiers? (o/n) : "):
        personnes = [{"nom": nom, "age": age}, {"nom": "Zoé", "age": 19}]

        sauvegarder_json(dossier / "demo.json", personnes)
        print("JSON relu :", charger_json(dossier / "demo.json", []))

        sauvegarder_csv_dict(dossier / "demo.csv", personnes, ["nom", "age"])
        print("CSV relu :", charger_csv_dict(dossier / "demo.csv"))

        sauvegarder_lignes(dossier / "demo.txt", ["une", "deux", "trois"])
        print("Texte relu :", charger_lignes(dossier / "demo.txt"))
