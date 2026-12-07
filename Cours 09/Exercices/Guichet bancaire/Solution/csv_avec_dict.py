"""Lecture et écriture de comptes.csv AVEC csv.DictReader et csv.DictWriter.

Le module csv lit l'en-tête et s'en sert comme clés : chaque rangée lue est
déjà un dictionnaire. On n'a plus qu'à convertir les nombres.

Format du fichier :
    folio,nom,type,solde
    1001,Snoopie,chèque,150.00
"""

import csv

COLONNES = ["folio", "nom", "type", "solde"]    # l'ordre des colonnes dans le fichier
TYPES_VALIDES = ["chèque", "épargne"]


def charger_comptes(chemin):
    """Renvoie la liste des comptes (un dictionnaire par compte).

    Le fichier absent (premier lancement) donne une liste vide. Une ligne
    invalide est ignorée avec un avertissement.
    """
    comptes = []
    try:
        with open(chemin, "r", encoding="utf-8", newline="") as fichier:
            # DictReader lit l'en-tête tout seul (pas de readline() ni de next()),
            # retire les \n et saute les lignes vides.
            lecteur = csv.DictReader(fichier)
            for rangee in lecteur:
                # Les lignes vides étant sautées, on ne peut pas compter les lignes
                # nous-mêmes : lecteur.line_num donne le numéro de la ligne lue.
                numero = lecteur.line_num
                # rangee est DÉJÀ un dictionnaire, par exemple :
                # {"folio": "1001", "nom": "Snoopie", "type": "chèque", "solde": "150.00"}
                # On accède aux colonnes par leur NOM, pas par leur position.
                try:
                    rangee["folio"] = int(rangee["folio"])      # les valeurs sont des chaînes :
                    rangee["solde"] = float(rangee["solde"])    # on convertit les nombres
                    if rangee["type"] not in TYPES_VALIDES:
                        raise ValueError
                    if None in rangee:
                        # Une ligne avec des colonnes EN TROP range le surplus
                        # sous la clé None : on la refuse aussi.
                        raise ValueError
                    comptes.append(rangee)
                except (ValueError, TypeError):
                    # TypeError : si une ligne a des colonnes en moins, la valeur
                    # manquante vaut None, et int(None) provoque une TypeError.
                    print(f"Avertissement : ligne {numero} de {chemin.name} ignorée.")
    except FileNotFoundError:
        pass                                        # premier lancement : aucun compte
    return comptes


def sauvegarder_comptes(chemin, comptes):
    """Réécrit le fichier CSV au complet, avec l'en-tête."""
    with open(chemin, "w", encoding="utf-8", newline="") as fichier:
        # fieldnames donne l'ordre des colonnes : DictWriter place chaque valeur
        # dans la bonne colonne grâce à sa clé, peu importe l'ordre du dictionnaire.
        ecrivain = csv.DictWriter(fichier, fieldnames=COLONNES)
        ecrivain.writeheader()                      # écrit « folio,nom,type,solde »
        for compte in comptes:
            # On copie le compte pour formater le solde avec deux décimales
            # (sinon 150.0 serait écrit « 150.0 » au lieu de « 150.00 »).
            rangee = dict(compte)
            rangee["solde"] = f"{compte['solde']:.2f}"
            ecrivain.writerow(rangee)
