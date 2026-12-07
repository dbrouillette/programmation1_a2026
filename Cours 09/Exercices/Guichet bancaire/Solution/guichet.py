"""Guichet automatique : les comptes sont conservés dans comptes.csv.

Chaque compte est un dictionnaire :
    {"folio": 1001, "nom": "Snoopie", "type": "chèque", "solde": 150.0}

Les fonctions charger_comptes() et sauvegarder_comptes() existent en DEUX
versions, dans deux fichiers. Choisis-en une en gardant UNE SEULE des deux
lignes d'import ci-dessous : le reste du programme ne change pas.
"""

from pathlib import Path

from csv_avec_dict import charger_comptes, sauvegarder_comptes      # avec DictReader / DictWriter
# from csv_a_la_main import charger_comptes, sauvegarder_comptes    # à la main, avec split()

CHEMIN_COMPTES = Path(__file__).parent / "comptes.csv"
PREMIER_FOLIO = 1001
TYPES = {"1": "chèque", "2": "épargne"}


# ---------------------------------------------------------------------------
# Recherche
# ---------------------------------------------------------------------------
def chercher_compte(comptes, folio):
    """Renvoie le dictionnaire du compte qui porte ce folio, ou None."""
    for compte in comptes:
        if compte["folio"] == folio:
            return compte
    return None


def comptes_du_titulaire(comptes, nom):
    """Renvoie la liste des comptes de ce titulaire (sans tenir compte des majuscules)."""
    resultat = []
    for compte in comptes:
        if compte["nom"].lower() == nom.lower():
            resultat.append(compte)
    return resultat


def prochain_folio(comptes):
    """Renvoie le plus grand folio + 1, ou PREMIER_FOLIO s'il n'y a aucun compte."""
    if len(comptes) == 0:
        return PREMIER_FOLIO
    plus_grand = comptes[0]["folio"]
    for compte in comptes:
        if compte["folio"] > plus_grand:
            plus_grand = compte["folio"]
    return plus_grand + 1


# ---------------------------------------------------------------------------
# Saisies
# ---------------------------------------------------------------------------
def lire_nom():
    """Demande un nom de titulaire non vide, sans virgule (elle briserait le CSV fait à la main)."""
    nom = input("Nom du titulaire : ").strip()
    while nom == "" or "," in nom:
        print("Erreur : le nom ne doit pas être vide ni contenir de virgule.")
        nom = input("Nom du titulaire : ").strip()
    return nom


def lire_folio():
    """Demande un folio (un entier), jusqu'à ce qu'il soit valide."""
    while True:
        try:
            return int(input("Folio : "))
        except ValueError:
            print("Erreur : le folio est un nombre entier (ex. : 1001).")


def lire_type():
    """Demande le type de compte et renvoie "chèque" ou "épargne"."""
    choix = input("Type de compte (1 = chèque, 2 = épargne) : ").strip()
    while choix not in TYPES:
        print("Erreur : entrez 1 ou 2.")
        choix = input("Type de compte (1 = chèque, 2 = épargne) : ").strip()
    return TYPES[choix]


def lire_montant(message, zero_permis):
    """Demande un montant positif (ou nul si zero_permis), jusqu'à ce qu'il soit valide."""
    while True:
        try:
            montant = float(input(message).replace(",", "."))
            if montant > 0 or (zero_permis and montant == 0):
                return montant
            print("Erreur : le montant doit être positif.")
        except ValueError:
            print("Erreur : entrez un nombre (ex. : 25.50).")


# ---------------------------------------------------------------------------
# Opérations du menu
# ---------------------------------------------------------------------------
def ajouter_compte():
    """Crée un compte, sauf si ce titulaire a déjà un compte de ce type."""
    comptes = charger_comptes(CHEMIN_COMPTES)
    nom = lire_nom()
    type_compte = lire_type()
    for compte in comptes_du_titulaire(comptes, nom):
        if compte["type"] == type_compte:
            print(f"Erreur : {compte['nom']} a déjà un compte {type_compte} (folio {compte['folio']})")
            return
    solde = lire_montant("Solde de départ : ", True)
    nouveau = {
        "folio": prochain_folio(comptes),
        "nom": nom,
        "type": type_compte,
        "solde": solde,
    }
    comptes.append(nouveau)
    sauvegarder_comptes(CHEMIN_COMPTES, comptes)
    print(f"Compte {type_compte} créé pour {nom} (folio {nouveau['folio']}, solde : {solde:.2f}$)")


def afficher_solde():
    """Affiche le titulaire, le type et le solde d'un compte."""
    comptes = charger_comptes(CHEMIN_COMPTES)
    folio = lire_folio()
    compte = chercher_compte(comptes, folio)
    if compte is None:
        print(f"Erreur : aucun compte trouvé pour le folio {folio}")
    else:
        print(f"Folio {folio} — {compte['nom']}, compte {compte['type']} : {compte['solde']:.2f}$")


def deposer():
    """Ajoute un montant au solde d'un compte."""
    comptes = charger_comptes(CHEMIN_COMPTES)
    folio = lire_folio()
    compte = chercher_compte(comptes, folio)
    if compte is None:
        print(f"Erreur : aucun compte trouvé pour le folio {folio}")
        return
    montant = lire_montant("Montant à déposer : ", False)
    compte["solde"] += montant      # modifie le dictionnaire, qui est DANS la liste comptes
    sauvegarder_comptes(CHEMIN_COMPTES, comptes)
    print(f"Nouveau solde du folio {folio} : {compte['solde']:.2f}$")


def retirer():
    """Retire un montant d'un compte, s'il a assez de fonds."""
    comptes = charger_comptes(CHEMIN_COMPTES)
    folio = lire_folio()
    compte = chercher_compte(comptes, folio)
    if compte is None:
        print(f"Erreur : aucun compte trouvé pour le folio {folio}")
        return
    montant = lire_montant("Montant à retirer : ", False)
    if montant > compte["solde"]:
        print(f"Retrait refusé : solde insuffisant (solde actuel : {compte['solde']:.2f}$)")
        return
    compte["solde"] -= montant
    sauvegarder_comptes(CHEMIN_COMPTES, comptes)
    print(f"Nouveau solde du folio {folio} : {compte['solde']:.2f}$")


def fermer_compte():
    """Supprime un compte du fichier."""
    comptes = charger_comptes(CHEMIN_COMPTES)
    folio = lire_folio()
    compte = chercher_compte(comptes, folio)
    if compte is None:
        print(f"Erreur : aucun compte trouvé pour le folio {folio}")
        return
    comptes.remove(compte)
    sauvegarder_comptes(CHEMIN_COMPTES, comptes)
    print(f"Le compte {compte['type']} de {compte['nom']} (folio {folio}) a été fermé.")


def afficher_comptes_titulaire():
    """Affiche tous les comptes d'un titulaire et le total de ses soldes."""
    comptes = charger_comptes(CHEMIN_COMPTES)
    nom = lire_nom()
    siens = comptes_du_titulaire(comptes, nom)
    if len(siens) == 0:
        print(f"Erreur : aucun compte trouvé pour {nom}")
        return
    print(f"Comptes de {siens[0]['nom']} :")
    total = 0
    for compte in siens:
        print(f"  Folio {compte['folio']} | {compte['type']:<7} | {compte['solde']:>10.2f}$")
        total += compte["solde"]
    print(f"Total : {total:.2f}$")


# ---------------------------------------------------------------------------
# Programme principal
# ---------------------------------------------------------------------------
def afficher_menu():
    print("=== Guichet automatique ===")
    print("1. Ajouter un compte")
    print("2. Afficher le solde")
    print("3. Déposer")
    print("4. Retirer")
    print("5. Fermer un compte")
    print("6. Afficher les comptes d'un titulaire")
    print("0. Quitter")


def main():
    afficher_menu()
    choix = ""
    while choix != "0":
        choix = input("Votre choix : ").strip()
        if choix == "1":
            ajouter_compte()
        elif choix == "2":
            afficher_solde()
        elif choix == "3":
            deposer()
        elif choix == "4":
            retirer()
        elif choix == "5":
            fermer_compte()
        elif choix == "6":
            afficher_comptes_titulaire()
        elif choix == "0":
            print("Au revoir !")
        else:
            print("Erreur : choix invalide (0 à 6).")
        if choix != "0":
            print()


main()
