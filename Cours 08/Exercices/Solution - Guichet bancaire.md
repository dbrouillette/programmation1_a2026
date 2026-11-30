# Solution — Guichet bancaire (fichiers CSV)

## ✅ Solution

Place `guichet.py` dans le même dossier que `comptes.csv`.

```python
"""Guichet automatique : les comptes sont conservés dans comptes.csv.

Chaque opération qui modifie un compte réécrit le fichier au complet, pour que
les données restent disponibles après la fermeture du programme.
"""

from pathlib import Path

CHEMIN_COMPTES = Path(__file__).parent / "comptes.csv"
EN_TETE = "nom,solde"
COL_NOM = 0
COL_SOLDE = 1


# ---------------------------------------------------------------------------
# Fichier CSV
# ---------------------------------------------------------------------------
def charger_comptes(chemin):
    """Renvoie la liste des comptes [nom, solde] du fichier CSV.

    Le fichier absent (premier lancement) donne une liste vide. Une ligne
    invalide est ignorée avec un avertissement.
    """
    comptes = []
    try:
        with open(chemin, "r", encoding="utf-8") as fichier:
            fichier.readline()                      # en-tête
            numero = 1
            for ligne in fichier:
                numero += 1
                ligne = ligne.strip()
                if ligne != "":
                    champs = ligne.split(",")
                    try:
                        if len(champs) != 2:
                            raise ValueError
                        comptes.append([champs[COL_NOM].strip(), float(champs[COL_SOLDE])])
                    except ValueError:
                        print(f"Avertissement : ligne {numero} de {chemin.name} ignorée.")
    except FileNotFoundError:
        pass                                        # premier lancement : aucun compte
    return comptes


def sauvegarder_comptes(chemin, comptes):
    """Réécrit le fichier CSV au complet, avec l'en-tête."""
    with open(chemin, "w", encoding="utf-8") as fichier:
        fichier.write(EN_TETE + "\n")
        for compte in comptes:
            fichier.write(f"{compte[COL_NOM]},{compte[COL_SOLDE]:.2f}\n")


# ---------------------------------------------------------------------------
# Recherche et saisies
# ---------------------------------------------------------------------------
def chercher_compte(comptes, nom):
    """Renvoie l'index du compte qui porte ce nom (sans tenir compte des majuscules), ou -1."""
    for i in range(len(comptes)):
        if comptes[i][COL_NOM].lower() == nom.lower():
            return i
    return -1


def lire_nom():
    """Demande un nom de titulaire non vide, sans virgule (elle briserait le CSV)."""
    nom = input("Nom du titulaire : ").strip()
    while nom == "" or "," in nom:
        print("Erreur : le nom ne doit pas être vide ni contenir de virgule.")
        nom = input("Nom du titulaire : ").strip()
    return nom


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
    """Crée un compte, sauf si le nom existe déjà."""
    comptes = charger_comptes(CHEMIN_COMPTES)
    nom = lire_nom()
    if chercher_compte(comptes, nom) != -1:
        print(f"Erreur : un compte existe déjà pour {nom}")
        return
    solde = lire_montant("Solde de départ : ", True)
    comptes.append([nom, solde])
    sauvegarder_comptes(CHEMIN_COMPTES, comptes)
    print(f"Compte créé avec succès pour {nom} (solde : {solde:.2f}$)")


def afficher_solde():
    """Affiche le solde d'un compte."""
    comptes = charger_comptes(CHEMIN_COMPTES)
    nom = lire_nom()
    i = chercher_compte(comptes, nom)
    if i == -1:
        print(f"Erreur : aucun compte trouvé pour {nom}")
    else:
        print(f"Le solde de {comptes[i][COL_NOM]} est de {comptes[i][COL_SOLDE]:.2f}$")


def deposer():
    """Ajoute un montant au solde d'un compte."""
    comptes = charger_comptes(CHEMIN_COMPTES)
    nom = lire_nom()
    i = chercher_compte(comptes, nom)
    if i == -1:
        print(f"Erreur : aucun compte trouvé pour {nom}")
        return
    montant = lire_montant("Montant à déposer : ", False)
    comptes[i][COL_SOLDE] += montant
    sauvegarder_comptes(CHEMIN_COMPTES, comptes)
    print(f"Nouveau solde pour {comptes[i][COL_NOM]} : {comptes[i][COL_SOLDE]:.2f}$")


def retirer():
    """Retire un montant d'un compte, s'il a assez de fonds."""
    comptes = charger_comptes(CHEMIN_COMPTES)
    nom = lire_nom()
    i = chercher_compte(comptes, nom)
    if i == -1:
        print(f"Erreur : aucun compte trouvé pour {nom}")
        return
    montant = lire_montant("Montant à retirer : ", False)
    if montant > comptes[i][COL_SOLDE]:
        print(f"Retrait refusé : solde insuffisant (solde actuel : {comptes[i][COL_SOLDE]:.2f}$)")
        return
    comptes[i][COL_SOLDE] -= montant
    sauvegarder_comptes(CHEMIN_COMPTES, comptes)
    print(f"Nouveau solde pour {comptes[i][COL_NOM]} : {comptes[i][COL_SOLDE]:.2f}$")


def fermer_compte():
    """Supprime un compte du fichier."""
    comptes = charger_comptes(CHEMIN_COMPTES)
    nom = lire_nom()
    i = chercher_compte(comptes, nom)
    if i == -1:
        print(f"Erreur : aucun compte trouvé pour {nom}")
        return
    ferme = comptes.pop(i)
    sauvegarder_comptes(CHEMIN_COMPTES, comptes)
    print(f"Le compte de {ferme[COL_NOM]} a été fermé.")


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
        elif choix == "0":
            print("Au revoir !")
        else:
            print("Erreur : choix invalide (0 à 5).")
        if choix != "0":
            print()


main()
```

## Explications

- **Le patron charger / sauvegarder** (fiche 8.5) : chaque opération recharge `comptes.csv` avec `charger_comptes()`, travaille sur la liste en mémoire, puis réécrit le fichier au complet avec `sauvegarder_comptes()` (mode `"w"`). Les données affichées sont donc toujours celles du fichier.
- **Le CSV à la main** (fiche 8.6) : `readline()` saute l'en-tête, `strip()` puis `split(",")` découpent chaque ligne, et `float()` convertit le solde. À l'écriture, une f-string remet l'en-tête et chaque ligne, avec deux décimales.
- **Une liste 2D** : chaque compte est une rangée `[nom, solde]`. Les constantes `COL_NOM` et `COL_SOLDE` évitent les « nombres magiques » `[0]` et `[1]`.
- **Le chemin** : `Path(__file__).parent / "comptes.csv"` trouve le fichier à côté du programme, peu importe d'où il est lancé (fiche 8.5).
- **Le premier lancement** : si `comptes.csv` n'existe pas, `FileNotFoundError` est attrapée et la liste commence vide. Le fichier est créé à la première sauvegarde.
- **Les erreurs de base** :
  - un nom inexistant affiche `Erreur : aucun compte trouvé pour ...`;
  - un nom déjà utilisé est refusé, sans tenir compte des majuscules (`alice` = `Alice`);
  - un montant non numérique, négatif ou nul est redemandé (le solde de départ peut valoir 0);
  - une virgule est refusée dans un nom, parce qu'elle briserait le format CSV;
  - une ligne invalide dans le fichier est ignorée avec un avertissement, au lieu de faire planter le programme.
- **La virgule décimale** : `replace(",", ".")` accepte aussi `12,5` comme montant.
- **Le menu** est affiché une seule fois, au démarrage, comme dans les exemples d'exécution.

> 💡 **Pour aller plus loin** : remplace `split(",")` et la f-string par le module `csv` (fiche [Module csv](../../Outils/Fichiers%20CSV%20-%20Module%20csv.md)). Il gérerait même un nom qui contient une virgule.
