# Solution — Guichet bancaire avec dictionnaires (fichiers CSV)

## ✅ Solution

La solution est répartie en **trois fichiers**, dans le dossier [Guichet bancaire/Solution](Guichet%20bancaire/Solution/). Place-les dans le même dossier que `comptes.csv`.

| Fichier | Contenu |
| --- | --- |
| `csv_a_la_main.py` | `charger_comptes()` et `sauvegarder_comptes()` **sans** le module `csv` (avec `split`, comme au Cours 08) |
| `csv_avec_dict.py` | `charger_comptes()` et `sauvegarder_comptes()` **avec** `csv.DictReader` et `csv.DictWriter` |
| `guichet.py` | Le programme principal : menu, saisies et opérations. Il importe **une** des deux versions |

Pour changer de version, il suffit de changer **la ligne d'import** au début de `guichet.py` :

```python
from csv_avec_dict import charger_comptes, sauvegarder_comptes      # avec DictReader / DictWriter
# from csv_a_la_main import charger_comptes, sauvegarder_comptes    # à la main, avec split()
```

Les deux fonctions ont **le même nom**, **les mêmes paramètres** et **renvoient la même chose** (une liste de dictionnaires). C'est pour ça que le reste du programme n'a pas besoin de savoir laquelle est utilisée.

### Version 1 — À la main : `csv_a_la_main.py`

```python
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
```

### Version 2 — Avec `DictReader` et `DictWriter` : `csv_avec_dict.py`

```python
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
```

### Le programme principal : `guichet.py`

```python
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
```

## Comparer les deux méthodes

Les deux versions lisent et écrivent **exactement le même fichier** : on peut sauvegarder avec l'une et relire avec l'autre.

### À la lecture

| Étape | À la main (`split`) | Avec `csv.DictReader` |
| --- | --- | --- |
| Ouvrir le fichier | `open(chemin, "r", encoding="utf-8")` | `open(chemin, "r", encoding="utf-8", newline="")` |
| Sauter l'en-tête | `fichier.readline()` | Automatique : l'en-tête devient les **clés** |
| Retirer le `
` | `ligne.strip()` | Automatique |
| Ignorer les lignes vides | `if ligne != "":` | Automatique |
| Découper la ligne | `ligne.split(",")` | Automatique |
| Vérifier le nombre de colonnes | `if len(champs) != 4:` | Colonne manquante → `None`; colonne en trop → clé `None` |
| Construire le dictionnaire | À la main : `{"folio": int(champs[0]), "nom": champs[1], ...}` | Déjà fait : `rangee` **est** un dictionnaire |
| Accéder à une colonne | Par **position** : `champs[3]` (il faut se rappeler que 3 = solde) | Par **nom** : `rangee["solde"]` |
| Convertir les nombres | `int()` et `float()` | `int()` et `float()` — **toujours notre travail** |

### À l'écriture

| Étape | À la main (f-string) | Avec `csv.DictWriter` |
| --- | --- | --- |
| Écrire l'en-tête | `fichier.write("folio,nom,type,solde
")` | `ecrivain.writeheader()` |
| Ordre des colonnes | Celui de la f-string : une erreur d'ordre brise le fichier | Celui de `fieldnames=COLONNES`, peu importe l'ordre des clés du dictionnaire |
| Ajouter les virgules et le `
` | À la main, dans la f-string | Automatique |
| Un nom qui contient une virgule | ❌ Brise le fichier | ✅ Entouré de guillemets automatiquement |
| Deux décimales au solde | `{compte['solde']:.2f}` dans la f-string | Il faut formater le solde avant `writerow()` |

> 📌 **À retenir** : `DictReader` et `DictWriter` font le découpage, l'assemblage et la gestion de l'en-tête à notre place, et on manipule les colonnes **par leur nom**. Mais ils ne convertissent **jamais** les nombres : le folio et le solde restent des chaînes tant qu'on n'appelle pas `int()` et `float()`.

## Explications

- **Un compte = un dictionnaire** (fiche 9.1) : `compte["solde"]` se lit beaucoup mieux que `compte[COL_SOLDE]` ou `compte[3]` de la version du Cours 08. Les constantes `COL_NOM` et `COL_SOLDE` ne sont plus nécessaires.
- **Une liste de dictionnaires** (fiche 9.4) : `comptes` contient tous les comptes. On la parcourt avec `for compte in comptes:` pour chercher un folio, filtrer les comptes d'un titulaire ou trouver le plus grand folio.
- **Le folio remplace le nom comme identifiant** : depuis qu'une même personne peut avoir un compte chèque **et** un compte épargne, le nom ne suffit plus pour trouver **un** compte. Le folio, lui, est unique.
- **`chercher_compte()` renvoie le dictionnaire, ou `None`** : au Cours 08, la fonction renvoyait un index (ou `-1`). Ici, on renvoie directement le dictionnaire. Comme ce dictionnaire est **le même objet** que celui qui est dans la liste, `compte["solde"] += montant` modifie aussi la liste; il ne reste qu'à la sauvegarder.
- **Le folio est attribué par le programme** : `prochain_folio()` cherche le plus grand folio existant et ajoute 1. On ne réutilise donc jamais le folio d'un compte fermé.
- **Le type de compte** : l'utilisateur tape `1` ou `2`, et le dictionnaire `TYPES` donne `"chèque"` ou `"épargne"`. Le test `choix not in TYPES` vérifie les **clés** du dictionnaire.
- **Une ligne invalide dans le fichier** (folio non numérique, type inconnu, colonne manquante ou en trop) est ignorée avec un avertissement, dans les deux versions.
- **Le patron charger / sauvegarder** (fiche 8.5) ne change pas : chaque opération recharge le fichier, modifie la liste, puis réécrit le fichier au complet.
- **La virgule interdite dans un nom** : la version à la main ne sait pas gérer un nom comme `Doe, John`. `DictWriter` le gérerait (avec des guillemets), mais on garde la règle pour que les deux versions restent compatibles.

> 💡 **Pour aller plus loin** :
> - ajoute une option **Virement** qui transfère un montant du compte chèque au compte épargne d'un même titulaire;
> - ajoute une option **Verser les intérêts** qui ajoute 2 % au solde de tous les comptes **épargne**;
> - affiche les comptes d'un titulaire **triés par solde** avec `sorted(..., key=...)` (fiche 9.4).
