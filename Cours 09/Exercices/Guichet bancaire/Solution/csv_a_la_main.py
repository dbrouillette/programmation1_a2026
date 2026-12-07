"""Lecture et écriture de comptes.csv À LA MAIN (sans le module csv).

C'est la méthode du Cours 08 (fiche 8.6) : on découpe chaque ligne avec
split(",") et on construit nous-mêmes chaque dictionnaire, clé par clé.

Format du fichier :
    folio,nom,type,solde
    1001,Snoopie,chèque,150.00
"""

EN_TETE = "folio,nom,type,solde"
TYPES_VALIDES = ["chèque", "épargne"]


def charger_comptes(chemin):
    """Renvoie la liste des comptes (un dictionnaire par compte).

    Le fichier absent (premier lancement) donne une liste vide. Une ligne
    invalide est ignorée avec un avertissement.
    """
    comptes = []
    try:
        with open(chemin, "r", encoding="utf-8") as fichier:
            fichier.readline()                      # 1) on saute l'en-tête nous-mêmes
            numero = 1
            for ligne in fichier:
                numero += 1
                ligne = ligne.strip()               # 2) on retire le \n nous-mêmes
                if ligne != "":                     # 3) on ignore les lignes vides nous-mêmes
                    champs = ligne.split(",")       # 4) on découpe nous-mêmes
                    try:
                        if len(champs) != 4:
                            raise ValueError
                        # 5) on construit le dictionnaire nous-mêmes :
                        #    il faut se rappeler que la colonne 0 est le folio,
                        #    la colonne 1 le nom, la 2 le type et la 3 le solde.
                        compte = {
                            "folio": int(champs[0]),
                            "nom": champs[1].strip(),
                            "type": champs[2].strip(),
                            "solde": float(champs[3]),
                        }
                        if compte["type"] not in TYPES_VALIDES:
                            raise ValueError
                        comptes.append(compte)
                    except ValueError:
                        print(f"Avertissement : ligne {numero} de {chemin.name} ignorée.")
    except FileNotFoundError:
        pass                                        # premier lancement : aucun compte
    return comptes


def sauvegarder_comptes(chemin, comptes):
    """Réécrit le fichier CSV au complet, avec l'en-tête."""
    with open(chemin, "w", encoding="utf-8") as fichier:
        fichier.write(EN_TETE + "\n")               # on écrit l'en-tête nous-mêmes
        for compte in comptes:
            # On assemble la ligne nous-mêmes, dans le bon ordre, avec les virgules
            # et le \n. Si on se trompe d'ordre, le fichier devient invalide.
            fichier.write(f"{compte['folio']},{compte['nom']},{compte['type']},{compte['solde']:.2f}\n")
