# Exercice — Guichet bancaire avec dictionnaires (fichiers CSV)

**Thèmes couverts :** fichiers CSV (Cours 08), dictionnaires et listes de dictionnaires (Cours 09), et la fiche Outils [Le module csv](../../Outils/Fichiers%20CSV%20-%20Module%20csv.md).

> 📌 C'est la suite de l'[exercice du guichet bancaire du Cours 08](../../Cours%2008/Exercices/Exercice%20-%20Guichet%20bancaire.md). Cette fois, chaque compte est représenté par un **dictionnaire**, et il possède un **folio** (numéro de compte) et un **type** (chèque ou épargne).

## 🟡 Énoncé

Écris un programme Python qui simule un guichet automatique. Les comptes sont enregistrés dans un fichier `comptes.csv` avec quatre colonnes :

```text
folio,nom,type,solde
```

Le dossier [Guichet bancaire](Guichet%20bancaire/) contient un fichier `comptes.csv` de départ :

```text
folio,nom,type,solde
1001,Snoopie,chèque,150.00
1002,Snoopie,épargne,1200.00
1003,Garfield,chèque,320.75
1004,Robert,épargne,50.00
```

- `folio` : le numéro du compte, un entier **unique**;
- `nom` : le nom du titulaire. Une même personne peut avoir **deux comptes** : un chèque et un épargne (comme Snoopie);
- `type` : `chèque` ou `épargne`;
- `solde` : le solde du compte, avec deux décimales.

En mémoire, le programme garde une **liste de dictionnaires**, un dictionnaire par compte :

```python
{"folio": 1001, "nom": "Snoopie", "type": "chèque", "solde": 150.0}
```

> ⚠️ Le folio est un `int` et le solde est un `float` : pense à convertir les valeurs lues dans le fichier, qui sont toujours des chaînes.

Au démarrage, le programme affiche un menu avec les **6 options** suivantes :

```text
1. Ajouter un compte
2. Afficher le solde
3. Déposer
4. Retirer
5. Fermer un compte
6. Afficher les comptes d'un titulaire
```

> 💡 Tu peux ajouter une option `0. Quitter` pour sortir proprement du programme — elle ne compte pas parmi les 6 fonctionnalités demandées.

### Comportement attendu pour chaque option

- **Ajouter un compte** : demande le nom du titulaire, le type de compte (`1` pour chèque, `2` pour épargne) et un solde de départ. Le programme **attribue lui-même le folio** : le plus grand folio existant + 1 (ou `1001` si aucun compte n'existe). Refuse si ce titulaire possède déjà un compte de ce type.
- **Afficher le solde** : demande un folio et affiche le titulaire, le type et le solde du compte, ou un message d'erreur si le folio n'existe pas.
- **Déposer** : demande un folio et un montant, additionne le montant au solde du compte, puis enregistre le changement dans le fichier CSV.
- **Retirer** : demande un folio et un montant. Le retrait est refusé si le compte n'a pas assez de fonds; sinon le solde est mis à jour dans le fichier CSV.
- **Fermer un compte** : demande un folio et retire le compte du fichier CSV (le compte n'existe plus par la suite).
- **Afficher les comptes d'un titulaire** : demande un nom et affiche tous ses comptes (folio, type, solde), puis le total de ses soldes.

### Contraintes

- Écris **deux fonctions** pour le fichier :
  - `charger_comptes(chemin)` **renvoie** la liste de dictionnaires lue dans le fichier;
  - `sauvegarder_comptes(chemin, comptes)` réécrit le fichier au complet, avec l'en-tête.
- Écris ces deux fonctions **de deux façons**, dans deux fichiers séparés :
  1. **à la main**, avec `split(",")` comme au Cours 08, en construisant chaque dictionnaire toi-même;
  2. **avec le module `csv`**, en utilisant `csv.DictReader` et `csv.DictWriter`.

  Le programme principal doit fonctionner avec l'une ou l'autre version, en changeant seulement la ligne d'`import`. Les deux versions doivent produire **exactement le même fichier**.
- Le programme doit relire le fichier CSV à chaque opération (ou garder les données synchronisées en mémoire) afin que les informations affichées soient toujours à jour.
- Prévoir les erreurs de base : folio inexistant ou non numérique, montant négatif, type de compte invalide, fichier CSV absent au premier lancement, ligne invalide dans le fichier, etc.

## Exemples d'exécution

**Exemple 1 — Création d'un compte et dépôt**

```text
=== Guichet automatique ===
1. Ajouter un compte
2. Afficher le solde
3. Déposer
4. Retirer
5. Fermer un compte
6. Afficher les comptes d'un titulaire
0. Quitter
Votre choix : 1
Nom du titulaire : Alice
Type de compte (1 = chèque, 2 = épargne) : 1
Solde de départ : 100
Compte chèque créé pour Alice (folio 1005, solde : 100.00$)

Votre choix : 3
Folio : 1005
Montant à déposer : 50
Nouveau solde du folio 1005 : 150.00$

Votre choix : 1
Nom du titulaire : Alice
Type de compte (1 = chèque, 2 = épargne) : 1
Erreur : Alice a déjà un compte chèque (folio 1005)

Votre choix : 2
Folio : 1005
Folio 1005 — Alice, compte chèque : 150.00$

Votre choix : 0
Au revoir !
```

**Exemple 2 — Retrait refusé, comptes d'un titulaire et fermeture**

```text
=== Guichet automatique ===
1. Ajouter un compte
2. Afficher le solde
3. Déposer
4. Retirer
5. Fermer un compte
6. Afficher les comptes d'un titulaire
0. Quitter
Votre choix : 4
Folio : 1004
Montant à retirer : 80
Retrait refusé : solde insuffisant (solde actuel : 50.00$)

Votre choix : 6
Nom du titulaire : Snoopie
Comptes de Snoopie :
  Folio 1001 | chèque  |     150.00$
  Folio 1002 | épargne |    1200.00$
Total : 1350.00$

Votre choix : 5
Folio : 1004
Le compte épargne de Robert (folio 1004) a été fermé.

Votre choix : 2
Folio : 1004
Erreur : aucun compte trouvé pour le folio 1004

Votre choix : 0
Au revoir !
```

## Solution

➡️ La solution se trouve dans [Solution - Guichet bancaire avec dictionnaires](Solution%20-%20Guichet%20bancaire%20avec%20dictionnaires.md) et dans le dossier [Guichet bancaire/Solution](Guichet%20bancaire/Solution/).
