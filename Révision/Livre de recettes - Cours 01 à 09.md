# Livre de recettes Python — Cours 01 à 09

> 📌 Un livre de recettes pour **réviser** et **copier** : chaque recette est un petit morceau de code qui fonctionne tel quel, avec ce qu'il faut savoir pour l'adapter. Copie-la, change les noms et les messages, et elle est à toi.

## Comment utiliser ce livre

- Chaque recette indique **quand l'utiliser**, le **code** à copier, puis le **résultat** ou les **pièges**.
- Le numéro entre parenthèses, par exemple *(fiche 5.3)*, renvoie à la fiche du cours qui explique la notion.
- Les recettes vont du plus simple au plus complet : les dernières combinent plusieurs notions.
- Les fonctions de saisie validée et de fichiers sont aussi regroupées dans le module [`recettes.py`](Livre%20de%20recettes/recettes.py), prêt à importer.

> ⚠️ Copier une recette, c'est bien. **La comprendre**, c'est mieux : à l'examen, il faudra savoir l'écrire et l'adapter. Pour chaque recette, essaie de prédire le résultat avant de l'exécuter.

## Table des matières

1. [Les bases : variables, calculs et affichage](#1-les-bases--variables-calculs-et-affichage) (Cours [02](../Cours%2002) et [03](../Cours%2003))
2. [Les conditions](#2-les-conditions) (Cours [03](../Cours%2003) et [04](../Cours%2004))
3. [La boucle `while` et la validation](#3-la-boucle-while-et-la-validation) (Cours [05](../Cours%2005))
4. [La boucle `for` et les listes](#4-la-boucle-for-et-les-listes) (Cours [06](../Cours%2006))
5. [Les boucles imbriquées et les listes 2D](#5-les-boucles-imbriquées-et-les-listes-2d) (Cours [06](../Cours%2006))
6. [Les fonctions et la structure d'un programme](#6-les-fonctions-et-la-structure-dun-programme) (Cours [07](../Cours%2007))
7. [Les fichiers texte et CSV](#7-les-fichiers-texte-et-csv) (Cours [08](../Cours%2008))
8. [Les dictionnaires](#8-les-dictionnaires) (Cours [09](../Cours%2009))
9. [Les listes de dictionnaires, CSV et JSON](#9-les-listes-de-dictionnaires-csv-et-json) (Cours [08](../Cours%2008) et [09](../Cours%2009))
10. [Le plat principal : un programme complet](#10-le-plat-principal--un-programme-complet) (tout ensemble)

---

## 1. Les bases : variables, calculs et affichage

### R1 — Lire un nombre et calculer *(fiches [2.2](../Cours%2002/2.2%20-%20Variables.md), [3.1](../Cours%2003/3.1%20-%20Entr%C3%A9es%20en%20console.md))*

**Quand** : on demande une valeur à l'utilisateur pour faire un calcul.

```python
largeur = float(input("Largeur (m) : "))
hauteur = float(input("Hauteur (m) : "))
aire = largeur * hauteur
print(f"L'aire est de {aire:.2f} m²")
```

> ⚠️ `input()` renvoie **toujours** une chaîne (`str`). Sans `int()` ou `float()`, `"3" * 2` donne `"33"`, pas `6`.

### R2 — Utiliser des constantes *(fiche [2.3](../Cours%2002/2.3%20-%20Constantes.md))*

**Quand** : une valeur fixe revient plusieurs fois (taux, limite, nom de fichier).

```python
TAUX_TPS = 0.05
TAUX_TVQ = 0.09975

prix = 20.00
tps = prix * TAUX_TPS
tvq = prix * TAUX_TVQ
total = prix + tps + tvq
print(f"Total : {total:.2f}$")      # Total : 23.00$
```

> 💡 Si le taux change, on le modifie **à un seul endroit**. Les constantes s'écrivent en `MAJUSCULES` et se placent au début du programme.

### R3 — Division entière et modulo : convertir des secondes *(fiche [2.4](../Cours%2002/2.4%20-%20Op%C3%A9rateurs%20arithm%C3%A9tiques.md))*

**Quand** : on découpe une quantité en unités (heures/minutes, dollars/cents, boîtes pleines/restes).

```python
total_secondes = 3725
heures = total_secondes // 3600
minutes = (total_secondes % 3600) // 60
secondes = total_secondes % 60
print(f"{heures} h {minutes:02d} min {secondes:02d} s")    # 1 h 02 min 05 s
```

| Opérateur | Donne | Exemple |
| --- | --- | --- |
| `/` | la division réelle (toujours un `float`) | `7 / 2` → `3.5` |
| `//` | la partie entière | `7 // 2` → `3` |
| `%` | le reste | `7 % 2` → `1` |
| `**` | la puissance | `2 ** 3` → `8` |

### R4 — Tester la parité et faire un cycle avec `%` *(fiche [2.4](../Cours%2002/2.4%20-%20Op%C3%A9rateurs%20arithm%C3%A9tiques.md))*

```python
nombre = 14
if nombre % 2 == 0:
    print(f"{nombre} est pair")

# Un cycle : après le dernier jour, on revient au premier
JOURS = ["lun", "mar", "mer", "jeu", "ven", "sam", "dim"]
aujourd_hui = 5                              # samedi
dans_10_jours = (aujourd_hui + 10) % 7       # 1 → mardi
print(JOURS[dans_10_jours])
```

### R5 — Compteur et accumulateur *(fiche [2.5](../Cours%2002/2.5%20-%20Op%C3%A9rateurs%20d%27assignation.md))*

```python
compteur = 0          # combien de fois?
total = 0             # combien en tout?

compteur += 1         # même chose que compteur = compteur + 1
total += 12.50
```

> ⚠️ Python n'a pas de `++` ni de `--`.

### R6 — Afficher un tableau aligné avec les f-strings *(fiche [3.3](../Cours%2003/3.3%20-%20Sorties%20en%20console%20-%20formatage%20avanc%C3%A9.md))*

**Quand** : on affiche une facture, un inventaire, un relevé de notes.

```python
print(f"{'Article':<15}{'Qté':>5}{'Prix':>10}")
print("-" * 30)
print(f"{'Café':<15}{2:>5}{4.50:>10.2f}")
print(f"{'Muffin':<15}{1:>5}{3.25:>10.2f}")
print("-" * 30)
print(f"{'Total':<15}{'':>5}{12.25:>10.2f}")
```

```text
Article          Qté      Prix
------------------------------
Café               2      4.50
Muffin             1      3.25
------------------------------
Total                    12.25
```

| Format | Effet | Exemple → résultat |
| --- | --- | --- |
| `:<10` `:^10` `:>10` | aligner à gauche, au centre, à droite sur 10 caractères | `f"{'ok':>5}"` → `'   ok'` |
| `:.2f` | deux décimales | `f"{3.14159:.2f}"` → `'3.14'` |
| `:>10.2f` | largeur + décimales | `f"{4.5:>8.2f}"` → `'    4.50'` |
| `:,` | séparateur de milliers | `f"{1234567:,}"` → `'1,234,567'` |
| `:.1%` | pourcentage | `f"{0.256:.1%}"` → `'25.6%'` |
| `:03d` | zéros devant | `f"{7:03d}"` → `'007'` |
| `{x=}` | nom et valeur (déboguer) | `f"{x=}"` → `'x=5'` |

### R7 — `print()` avec `sep` et `end` *(fiche [3.2](../Cours%2003/3.2%20-%20Sorties%20en%20console.md))*

```python
print("2026", "12", "07", sep="-")    # 2026-12-07
print("Chargement", end="")
print("...")                          # Chargement...
```

---

## 2. Les conditions

### R8 — Tester un intervalle *(fiches [3.4](../Cours%2003/3.4%20-%20Op%C3%A9rateurs%20relationnels%20et%20logiques.md), [4.5](../Cours%2004/4.5%20-%20Erreurs%20et%20bonnes%20pratiques.md))*

```python
note = 78
if 0 <= note <= 100:                   # comparaison enchaînée
    print("Note valide")

age = 15
if age < 0 or age > 120:
    print("Âge impossible")
```

### R9 — Choisir parmi plusieurs cas : `if` / `elif` / `else` *(fiche [4.2](../Cours%2004/4.2%20-%20Les%20conditions%20encha%C3%AEn%C3%A9es.md))*

**Quand** : une seule réponse parmi plusieurs plages de valeurs.

```python
note = 82
if note >= 90:
    lettre = "A"
elif note >= 80:
    lettre = "B"
elif note >= 70:
    lettre = "C"
elif note >= 60:
    lettre = "D"
else:
    lettre = "E"
print(f"Cote : {lettre}")              # Cote : B
```

> ⚠️ L'**ordre** compte : Python s'arrête à la **première** condition vraie. Si on testait `note >= 60` en premier, 82 donnerait « D ».

### R10 — Comparer une variable à des valeurs précises : `match` / `case` *(fiche [4.2](../Cours%2004/4.2%20-%20Les%20conditions%20encha%C3%AEn%C3%A9es.md))*

```python
choix = input("Votre choix : ").strip()
match choix:
    case "1":
        print("Ajouter")
    case "2" | "3":                    # plusieurs valeurs pour un même cas
        print("Modifier")
    case "0":
        print("Au revoir!")
    case _:                            # cas par défaut
        print("Choix invalide")
```

### R11 — Une valeur selon une condition : l'opérateur ternaire *(fiche [4.4](../Cours%2004/4.4%20-%20L%27op%C3%A9rateur%20ternaire.md))*

```python
quantite = 3
mot = "article" if quantite == 1 else "articles"
print(f"{quantite} {mot}")             # 3 articles
```

> 💡 Réservé aux conditions **simples**. On n'imbrique jamais deux ternaires.

### R12 — Comparer des nombres réels *(fiches [3.4](../Cours%2003/3.4%20-%20Op%C3%A9rateurs%20relationnels%20et%20logiques.md), [4.5](../Cours%2004/4.5%20-%20Erreurs%20et%20bonnes%20pratiques.md))*

```python
import math

total = 0.1 + 0.2
if math.isclose(total, 0.3):           # jamais total == 0.3
    print("Égal")
```

### R13 — Tester un booléen *(fiche [4.5](../Cours%2004/4.5%20-%20Erreurs%20et%20bonnes%20pratiques.md))*

```python
est_membre = True
if est_membre:                         # pas : if est_membre == True:
    print("Rabais de 10 %")
if not est_membre:
    print("Pas de rabais")
```

---

## 3. La boucle `while` et la validation

### R14 — Répéter tant qu'une condition est vraie *(fiche [5.1](../Cours%2005/5.1%20-%20La%20boucle%20while.md))*

```python
solde = 100
mois = 0
while solde < 200:
    solde *= 1.05                      # 5 % par mois
    mois += 1
print(f"Le solde double en {mois} mois")
```

> ⚠️ La condition doit finir par devenir fausse : sinon, la boucle est **infinie**.

### R15 — Accumuler jusqu'à une valeur sentinelle *(fiches [5.1](../Cours%2005/5.1%20-%20La%20boucle%20while.md), [6.2](../Cours%2006/6.2%20-%20Les%20listes.md))*

**Quand** : on ne sait pas d'avance combien de valeurs l'utilisateur va entrer.

```python
total = 0
nb_notes = 0
note = float(input("Note (-1 pour terminer) : "))
while note != -1:
    total += note
    nb_notes += 1
    note = float(input("Note (-1 pour terminer) : "))

if nb_notes > 0:
    print(f"Moyenne : {total / nb_notes:.1f}")
else:
    print("Aucune note entrée.")
```

### R16 — Un menu qui se répète *(fiche [5.1](../Cours%2005/5.1%20-%20La%20boucle%20while.md))*

```python
continuer = True
while continuer:
    print("1. Dire bonjour")
    print("0. Quitter")
    choix = input("Votre choix : ").strip()
    if choix == "1":
        print("Bonjour!")
    elif choix == "0":
        continuer = False
    else:
        print("Choix invalide.")
print("Au revoir!")
```

### R17 — Valider un entier *(fiche [5.3](../Cours%2005/5.3%20-%20La%20validation%20de%20donn%C3%A9es.md))*

Toutes les recettes de validation suivent **le même moule** : un drapeau `valide`, une boucle `while not valide:` et un `try` / `except` quand une conversion peut échouer.

```python
valide = False
while not valide:
    try:
        age = int(input("Entrez votre âge : "))
        valide = True
    except ValueError:
        print("Ce n'est pas un nombre entier.")
```

### R18 — Valider un nombre réel dans un intervalle *(fiche [5.3](../Cours%2005/5.3%20-%20La%20validation%20de%20donn%C3%A9es.md))*

```python
valide = False
while not valide:
    try:
        note = float(input("Note (0 à 100) : "))
        if 0 <= note <= 100:           # l'intervalle se vérifie APRÈS la conversion
            valide = True
        else:
            print("La note doit être entre 0 et 100.")
    except ValueError:
        print("Ce n'est pas un nombre.")
```

### R19 — Valider une chaîne non vide *(fiche [5.3](../Cours%2005/5.3%20-%20La%20validation%20de%20donn%C3%A9es.md))*

```python
nom = input("Nom : ").strip()
while nom == "":                       # pas de try : rien à convertir
    print("Le nom ne peut pas être vide.")
    nom = input("Nom : ").strip()
```

### R20 — Valider un choix parmi plusieurs *(fiche [5.3](../Cours%2005/5.3%20-%20La%20validation%20de%20donn%C3%A9es.md))*

```python
CHOIX_VALIDES = ("o", "n")
reponse = input("Continuer? (o/n) : ").strip().lower()
while reponse not in CHOIX_VALIDES:
    print("Répondez par o ou n.")
    reponse = input("Continuer? (o/n) : ").strip().lower()
```

---

## 4. La boucle `for` et les listes

### R21 — Répéter n fois, compter de 1 à n *(fiche [6.1](../Cours%2006/6.1%20-%20La%20boucle%20for.md))*

```python
for i in range(1, 6):                  # 1, 2, 3, 4, 5 (la fin est EXCLUE)
    print(f"Tour {i}")

for _ in range(3):                     # _ : la variable ne sert pas
    print("Hip hip hourra!")

for i in range(10, 0, -2):             # 10, 8, 6, 4, 2
    print(i, end=" ")
```

### R22 — Parcourir une chaîne : compter et construire *(fiche [6.1](../Cours%2006/6.1%20-%20La%20boucle%20for.md))*

```python
mot = "programmation"

nb_voyelles = 0
for lettre in mot:
    if lettre in "aeiouy":
        nb_voyelles += 1
print(f"{nb_voyelles} voyelles")       # 5 voyelles

inverse = ""
for lettre in mot:
    inverse = lettre + inverse         # construire une nouvelle chaîne
print(inverse)                         # noitammargorp
```

### R23 — Créer et modifier une liste *(fiche [6.2](../Cours%2006/6.2%20-%20Les%20listes.md))*

```python
fruits = ["pomme", "banane"]
fruits.append("kiwi")                  # ajoute à la fin
fruits.insert(0, "fraise")             # ajoute à la position 0
fruits[1] = "poire"                    # remplace l'élément 1
dernier = fruits.pop()                 # retire et renvoie le dernier
print(fruits, len(fruits))             # ['fraise', 'poire', 'banane'] 3
print(fruits[0], fruits[-1])           # fraise banane
print(fruits[0:2])                     # ['fraise', 'poire']
```

### R24 — Retirer un élément sans planter *(fiche [6.2](../Cours%2006/6.2%20-%20Les%20listes.md))*

```python
fruits = ["pomme", "banane", "kiwi"]
a_retirer = "mangue"
if a_retirer in fruits:                # toujours vérifier avant remove() ou index()
    fruits.remove(a_retirer)
else:
    print(f"{a_retirer} n'est pas dans la liste")
```

### R25 — Construire une liste dans une boucle *(fiche [6.2](../Cours%2006/6.2%20-%20Les%20listes.md))*

```python
notes = []                             # 1) liste vide AVANT la boucle
for i in range(3):
    note = float(input(f"Note {i + 1} : "))
    notes.append(note)                 # 2) append() DANS la boucle
print(notes)
```

### R26 — Somme, moyenne, maximum, minimum *(fiches [6.1](../Cours%2006/6.1%20-%20La%20boucle%20for.md), [6.2](../Cours%2006/6.2%20-%20Les%20listes.md))*

```python
notes = [78, 92, 65, 88]

# Avec les fonctions de Python
if len(notes) > 0:                     # éviter la division par zéro
    moyenne = sum(notes) / len(notes)
    print(f"Moyenne : {moyenne:.1f}, max : {max(notes)}, min : {min(notes)}")

# À la main (à savoir faire!)
plus_grande = notes[0]
for note in notes:
    if note > plus_grande:
        plus_grande = note
print(plus_grande)                     # 92
```

### R27 — Filtrer et transformer *(fiche [6.2](../Cours%2006/6.2%20-%20Les%20listes.md))*

```python
notes = [78, 92, 55, 88, 43]

reussites = []                         # filtrer : garder certains éléments
for note in notes:
    if note >= 60:
        reussites.append(note)

bonifiees = []                         # transformer : changer chaque élément
for note in notes:
    bonifiees.append(min(note + 5, 100))

print(reussites)                       # [78, 92, 88]
print(bonifiees)                       # [83, 97, 60, 93, 48]
```

### R28 — Rechercher la position d'un élément *(fiche [6.2](../Cours%2006/6.2%20-%20Les%20listes.md))*

```python
noms = ["Léa", "Noah", "Zoé"]
cherche = "Noah"

position = -1                          # -1 veut dire « pas trouvé »
for i in range(len(noms)):
    if noms[i] == cherche:
        position = i
print(position)                        # 1
```

### R29 — Deux listes associées par leur index *(fiche [6.2](../Cours%2006/6.2%20-%20Les%20listes.md))*

```python
produits = ["Café", "Thé", "Muffin"]
prix = [2.25, 1.95, 3.50]

for i in range(len(produits)):
    print(f"{produits[i]:<10}{prix[i]:>6.2f}$")
```

> 💡 Au Cours 09, un **dictionnaire** ou une **liste de dictionnaires** remplace souvent ces listes parallèles (recettes R48 et R53).

### R30 — Copier une liste, trier une liste *(fiche [6.2](../Cours%2006/6.2%20-%20Les%20listes.md))*

```python
notes = [78, 92, 65]
copie = notes.copy()                   # b = a ne copie PAS la liste
copie.sort()                           # trie la liste elle-même
triees = sorted(notes, reverse=True)   # renvoie une NOUVELLE liste triée
print(notes, copie, triees)            # [78, 92, 65] [65, 78, 92] [92, 78, 65]
```

### R31 — Une pile et une file *(fiche [6.2](../Cours%2006/6.2%20-%20Les%20listes.md))*

```python
pile = []                              # LIFO : dernier arrivé, premier sorti
pile.append("A")
pile.append("B")
print(pile.pop())                      # B

file = []                              # FIFO : premier arrivé, premier sorti
file.append("A")
file.append("B")
print(file.pop(0))                     # A
```

---

## 5. Les boucles imbriquées et les listes 2D

### R32 — Afficher une grille *(fiche [6.3](../Cours%2006/6.3%20-%20Les%20boucles%20for%20imbriqu%C3%A9es.md))*

```python
for ligne in range(1, 4):
    for colonne in range(1, 6):
        print(f"{ligne * colonne:>4}", end="")    # même ligne
    print()                                        # change de ligne APRÈS la boucle intérieure
```

```text
   1   2   3   4   5
   2   4   6   8  10
   3   6   9  12  15
```

### R33 — Toutes les paires d'une liste, détecter un doublon *(fiche [6.3](../Cours%2006/6.3%20-%20Les%20boucles%20for%20imbriqu%C3%A9es.md))*

```python
nombres = [4, 8, 15, 8, 23]
doublon = False
for i in range(len(nombres)):
    for j in range(i + 1, len(nombres)):           # j commence après i
        if nombres[i] == nombres[j]:
            doublon = True
print(f"Doublon : {doublon}")                      # Doublon : True
```

### R34 — Construire et parcourir une liste 2D *(fiche [6.3](../Cours%2006/6.3%20-%20Les%20boucles%20for%20imbriqu%C3%A9es.md))*

```python
# Les notes de 3 étudiants à 2 examens : une rangée par étudiant
notes = [
    [78, 85],
    [92, 88],
    [65, 70],
]

print(notes[1][0])                     # 92 : rangée 1, colonne 0

for rangee in notes:                   # moyenne de chaque étudiant
    print(f"Moyenne : {sum(rangee) / len(rangee):.1f}")

total_examen_1 = 0                     # total d'une colonne
for rangee in notes:
    total_examen_1 += rangee[0]
print(total_examen_1)                  # 235
```

```python
# Construire une grille de 3 × 4 remplie de 0
grille = []
for _ in range(3):
    ligne = []                         # une NOUVELLE liste à chaque tour
    for _ in range(4):
        ligne.append(0)
    grille.append(ligne)
```

> ⚠️ Jamais `[[0] * 4] * 3` : les 3 rangées seraient **la même** liste.

### R35 — Quitter deux boucles avec un drapeau *(fiche [6.3](../Cours%2006/6.3%20-%20Les%20boucles%20for%20imbriqu%C3%A9es.md))*

```python
grille = [[1, 2], [3, 4], [5, 6]]
cherche = 4
trouve = False
for rangee in grille:
    for valeur in rangee:
        if valeur == cherche:
            trouve = True
            break                      # quitte seulement la boucle intérieure
    if trouve:
        break                          # quitte la boucle extérieure
print(trouve)
```

---

## 6. Les fonctions et la structure d'un programme

### R36 — Une fonction qui calcule et renvoie *(fiches [7.2](../Cours%2007/7.2%20-%20D%C3%A9finir%20et%20appeler%20une%20fonction.md) à [7.4](../Cours%2007/7.4%20-%20Renvoyer%20une%20valeur.md), [7.7](../Cours%2007/7.7%20-%20Documenter%20une%20fonction.md))*

```python
def calculer_moyenne(notes):
    """Calcule la moyenne d'une liste de notes.

    Args:
        notes (list): Les notes (nombres).

    Returns:
        float: La moyenne, ou 0 si la liste est vide.
    """
    if len(notes) == 0:
        return 0
    return sum(notes) / len(notes)


moyenne = calculer_moyenne([78, 92, 65])
print(f"{moyenne:.1f}")                # 78.3
```

> 📌 **Afficher n'est pas renvoyer** : une fonction de calcul **renvoie** son résultat avec `return`; c'est le programme principal qui l'affiche.

### R37 — Renvoyer plusieurs valeurs *(fiche [7.4](../Cours%2007/7.4%20-%20Renvoyer%20une%20valeur.md))*

```python
TAUX_TPS = 0.05
TAUX_TVQ = 0.09975


def calculer_taxes(montant):
    """Renvoie la TPS et la TVQ d'un montant."""
    tps = montant * TAUX_TPS
    tvq = montant * TAUX_TVQ
    return tps, tvq


tps, tvq = calculer_taxes(100)
print(f"TPS : {tps:.2f}$, TVQ : {tvq:.2f}$")      # TPS : 5.00$, TVQ : 9.98$
```

### R38 — Une saisie validée dans une fonction, avec valeurs par défaut *(fiches [7.4](../Cours%2007/7.4%20-%20Renvoyer%20une%20valeur.md), [7.6](../Cours%2007/7.6%20-%20Valeurs%20par%20d%C3%A9faut%20et%20arguments%20nomm%C3%A9s.md))*

**Quand** : on demande souvent des entiers. On écrit la validation **une fois**.

```python
def lire_entier(message, minimum=0, maximum=99):
    """Demande un nombre entier entre minimum et maximum, jusqu'à ce que la saisie soit valide."""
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


nb_tasses = lire_entier("Nombre de tasses : ")                    # entre 0 et 99
age = lire_entier("Âge : ", 1, 120)                               # par position
annee = lire_entier("Année : ", minimum=2000, maximum=2030)       # arguments nommés
```

> 💡 Les autres saisies (`lire_reel`, `lire_texte`, `lire_oui_non`, `lire_choix`) sont dans [`recettes.py`](Livre%20de%20recettes/recettes.py).

### R39 — Une fonction qui reçoit une liste *(fiches [7.3](../Cours%2007/7.3%20-%20Param%C3%A8tres%20et%20arguments.md), [7.5](../Cours%2007/7.5%20-%20La%20port%C3%A9e%20des%20variables.md))*

```python
def ajouter_bonus(notes, bonus):
    """Ajoute un bonus à chaque note, directement dans la liste reçue."""
    for i in range(len(notes)):
        notes[i] += bonus              # modifie le CONTENU : visible à l'extérieur


def filtrer_reussites(notes):
    """Renvoie une NOUVELLE liste avec les notes de 60 et plus."""
    reussites = []
    for note in notes:
        if note >= 60:
            reussites.append(note)
    return reussites


mes_notes = [55, 72, 90]
ajouter_bonus(mes_notes, 5)
print(mes_notes)                       # [60, 77, 95]
print(filtrer_reussites([40, 80]))     # [80]
```

> 📌 Bonne pratique : les données **entrent par les paramètres** et **sortent par `return`**. Les variables créées dans une fonction sont **locales**.

### R40 — Le programme type à 1 fichier *(fiche [7.8](../Cours%2007/7.8%20-%20Structurer%20un%20programme%20avec%20des%20fonctions.md))*

```python
"""Calcule la moyenne de notes entrées par l'utilisateur."""

# 1. Imports
import math

# 2. Constantes
NB_NOTES = 3


# 3. Fonctions
def calculer_moyenne(notes):
    """Renvoie la moyenne d'une liste de notes (0 si elle est vide)."""
    if len(notes) == 0:
        return 0
    return sum(notes) / len(notes)


# 4. Programme principal
def main():
    """Point de départ du programme."""
    notes = []
    for i in range(NB_NOTES):
        notes.append(float(input(f"Note {i + 1} : ")))
    moyenne = calculer_moyenne(notes)
    print(f"Moyenne : {moyenne:.1f} (arrondie vers le haut : {math.ceil(moyenne)})")


main()
```

### R41 — Le programme à 2 fichiers : un module *(fiche [7.8](../Cours%2007/7.8%20-%20Structurer%20un%20programme%20avec%20des%20fonctions.md))*

```python
# utilitaires.py — les fonctions réutilisables
"""Fonctions de saisie validée."""


def lire_texte(message):
    """Demande un texte non vide et le renvoie sans espaces aux extrémités."""
    texte = input(message).strip()
    while texte == "":
        print("Erreur : la réponse ne peut pas être vide.")
        texte = input(message).strip()
    return texte


if __name__ == "__main__":             # tests : exécutés seulement si on lance CE fichier
    print(lire_texte("Test : "))
```

```python
# programme.py — dans le MÊME dossier que utilitaires.py
"""Salue l'utilisateur."""

from utilitaires import lire_texte


def main():
    nom = lire_texte("Ton nom : ")
    print(f"Bonjour {nom}!")


main()
```

> ⚠️ Ne nomme jamais ton fichier comme un module de Python (`random.py`, `csv.py`, `json.py`) : ton fichier serait importé à sa place.

---

## 7. Les fichiers texte et CSV

### R42 — Le chemin d'un fichier placé à côté du programme *(fiche [8.5](../Cours%2008/8.5%20-%20Sauvegarder%20et%20recharger%20une%20liste.md))*

```python
from pathlib import Path

CHEMIN_NOTES = Path(__file__).parent / "notes.txt"
```

> 💡 Un simple `"notes.txt"` est cherché dans le **dossier courant**, qui n'est pas toujours celui du programme. On évite aussi les chemins absolus (`C:\Users\...`).

### R43 — Lire un fichier texte dans une liste *(fiches [8.1](../Cours%2008/8.1%20-%20Ouvrir%20un%20fichier%20avec%20with.md), [8.3](../Cours%2008/8.3%20-%20Lire%20un%20fichier%20texte.md))*

```python
def charger_lignes(chemin):
    """Renvoie la liste des lignes non vides du fichier (liste vide si le fichier est absent)."""
    lignes = []
    try:
        with open(chemin, "r", encoding="utf-8") as fichier:
            for ligne in fichier:
                ligne = ligne.strip()          # retire le \n
                if ligne != "":
                    lignes.append(ligne)
    except FileNotFoundError:
        print(f"Le fichier {chemin.name} est introuvable.")
    return lignes
```

> 💡 Pour lire des **nombres**, on convertit chaque ligne : `nombres.append(float(ligne))`, dans un `try` / `except ValueError`.

### R44 — Écrire et ajouter dans un fichier texte *(fiche [8.4](../Cours%2008/8.4%20-%20%C3%89crire%20dans%20un%20fichier%20texte.md))*

```python
def sauvegarder_lignes(chemin, lignes):
    """Réécrit le fichier au complet, une valeur par ligne."""
    with open(chemin, "w", encoding="utf-8") as fichier:      # "w" EFFACE le contenu
        for ligne in lignes:
            fichier.write(f"{ligne}\n")                       # write() n'ajoute pas le \n


def ajouter_ligne(chemin, ligne):
    """Ajoute une ligne à la fin du fichier, sans rien effacer."""
    with open(chemin, "a", encoding="utf-8") as fichier:      # "a" : ajouter
        print(ligne, file=fichier)                            # print() ajoute le \n
```

| Mode | Effet | Si le fichier n'existe pas |
| --- | --- | --- |
| `"r"` | lire (par défaut) | `FileNotFoundError` |
| `"w"` | **réécrire** au complet | il est créé |
| `"a"` | ajouter à la fin | il est créé |

### R45 — Le patron charger / sauvegarder *(fiche [8.5](../Cours%2008/8.5%20-%20Sauvegarder%20et%20recharger%20une%20liste.md))*

**Quand** : les données doivent survivre à la fermeture du programme.

```python
def main():
    taches = charger_lignes(CHEMIN_TACHES)     # 1) charger au démarrage (liste vide la 1re fois)
    nouvelle = input("Nouvelle tâche : ").strip()
    taches.append(nouvelle)                    # 2) travailler sur la liste en mémoire
    sauvegarder_lignes(CHEMIN_TACHES, taches)  # 3) sauvegarder après chaque changement
```

### R46 — Charger un CSV à la main dans une liste 2D *(fiche [8.6](../Cours%2008/8.6%20-%20Les%20fichiers%20CSV%20%C3%A0%20la%20main.md))*

```text
produit,prix,stock
Café,2.25,40
Muffin,3.50,8
```

```python
def charger_produits(chemin):
    """Renvoie une liste 2D : [[produit, prix, stock], ...]."""
    produits = []
    try:
        with open(chemin, "r", encoding="utf-8") as fichier:
            fichier.readline()                         # saute l'en-tête
            for ligne in fichier:
                champs = ligne.strip().split(",")      # "Café,2.25,40" → ["Café", "2.25", "40"]
                if len(champs) == 3:                   # ignore les lignes vides ou incomplètes
                    try:
                        produits.append([champs[0], float(champs[1]), int(champs[2])])
                    except ValueError:
                        print(f"Ligne ignorée : {ligne.strip()}")
    except FileNotFoundError:
        pass                                           # 1er lancement : aucun produit
    return produits
```

### R47 — Sauvegarder une liste 2D en CSV à la main *(fiche [8.6](../Cours%2008/8.6%20-%20Les%20fichiers%20CSV%20%C3%A0%20la%20main.md))*

```python
def sauvegarder_produits(chemin, produits):
    """Réécrit le fichier CSV au complet, avec l'en-tête."""
    with open(chemin, "w", encoding="utf-8") as fichier:
        fichier.write("produit,prix,stock\n")
        for produit in produits:
            fichier.write(f"{produit[0]},{produit[1]:.2f},{produit[2]}\n")
            # ou : fichier.write(",".join([produit[0], str(produit[1]), str(produit[2])]) + "\n")
```

> ⚠️ `split(",")` ne sait pas gérer une valeur qui contient une virgule (`"Muffin, bleuets"`). Pour des fichiers venant d'Excel ou d'ailleurs, on utilise le module `csv` (recette R56).

---

## 8. Les dictionnaires

### R48 — Créer, lire, vérifier une clé *(fiche [9.1](../Cours%2009/9.1%20-%20Cr%C3%A9er%20et%20lire%20un%20dictionnaire.md))*

```python
fruit = {"nom": "Pomme", "prix": 0.75, "quantite": 12}

print(fruit["nom"])                    # Pomme
print(fruit.get("couleur", "?"))       # ? : get() ne plante jamais
if "prix" in fruit:                    # in cherche dans les CLÉS
    print(f"Prix : {fruit['prix']:.2f}$")
```

> ⚠️ `fruit["couleur"]` provoque une `KeyError` si la clé n'existe pas. Dans une f-string, utilise des guillemets **différents** pour la clé : `f"{fruit['prix']}"`.

### R49 — Ajouter, modifier, supprimer *(fiche [9.2](../Cours%2009/9.2%20-%20Modifier%20un%20dictionnaire.md))*

```python
fruit = {"nom": "Pomme", "prix": 0.75}
fruit["quantite"] = 12                 # nouvelle clé : ajout
fruit["prix"] = 0.80                   # clé existante : modification
del fruit["quantite"]                  # suppression (KeyError si absente)
prix = fruit.pop("prix", 0)            # supprime et renvoie, sans erreur
print(fruit, len(fruit))               # {'nom': 'Pomme'} 1
```

### R50 — Parcourir un dictionnaire *(fiche [9.3](../Cours%2009/9.3%20-%20Parcourir%20un%20dictionnaire.md))*

```python
stock = {"pommes": 12, "bananes": 6, "kiwis": 20}

for fruit, quantite in stock.items():          # la clé ET la valeur
    print(f"{fruit:<10}{quantite:>4}")

total = sum(stock.values())                    # calculer sur les valeurs
plus_abondant = max(stock, key=stock.get)      # la CLÉ de la plus grande valeur
print(total, plus_abondant)                    # 38 kiwis
```

### R51 — Le patron compteur *(fiche [9.3](../Cours%2009/9.3%20-%20Parcourir%20un%20dictionnaire.md))*

**Quand** : compter combien de fois chaque valeur apparaît (mots, votes, notes, lettres).

```python
votes = ["pizza", "sushi", "pizza", "tacos", "pizza", "sushi"]

compteur = {}
for vote in votes:
    compteur[vote] = compteur.get(vote, 0) + 1
print(compteur)                        # {'pizza': 3, 'sushi': 2, 'tacos': 1}
```

```python
# Variante : additionner plutôt que compter (total des ventes par catégorie)
ventes = [["boisson", 2.25], ["patisserie", 3.50], ["boisson", 4.50]]
totaux = {}
for categorie, montant in ventes:
    totaux[categorie] = totaux.get(categorie, 0) + montant
print(totaux)                          # {'boisson': 6.75, 'patisserie': 3.5}
```

### R52 — Trier un dictionnaire, en construire un à partir de listes *(fiche [9.3](../Cours%2009/9.3%20-%20Parcourir%20un%20dictionnaire.md))*

```python
stock = {"pommes": 12, "bananes": 6, "kiwis": 20}

for fruit in sorted(stock):                                     # selon les clés
    print(fruit, stock[fruit])

paires = sorted(stock.items(), key=lambda paire: paire[1], reverse=True)
print(paires)                          # [('kiwis', 20), ('pommes', 12), ('bananes', 6)]

# Deux listes parallèles → un dictionnaire
produits = ["Café", "Thé"]
prix = [2.25, 1.95]
menu = {}
for i in range(len(produits)):
    menu[produits[i]] = prix[i]
print(menu)                            # {'Café': 2.25, 'Thé': 1.95}
```

> ⚠️ On ne supprime pas de clé **pendant** qu'on parcourt un dictionnaire : on parcourt `list(stock)` à la place.

---

## 9. Les listes de dictionnaires, CSV et JSON

### R53 — Une liste de dictionnaires : chercher, filtrer, totaliser, trier *(fiche [9.4](../Cours%2009/9.4%20-%20Listes%20de%20dictionnaires%20et%20donn%C3%A9es%20imbriqu%C3%A9es.md))*

**Quand** : un tableau de données où chaque rangée a des colonnes **nommées**.

```python
inventaire = [
    {"nom": "Café", "prix": 2.25, "quantite": 40},
    {"nom": "Muffin", "prix": 3.50, "quantite": 8},
    {"nom": "Thé", "prix": 1.95, "quantite": 0},
]

print(inventaire[1]["nom"])            # Muffin

def chercher_produit(inventaire, nom):
    """Renvoie le dictionnaire du produit qui porte ce nom, ou None."""
    for produit in inventaire:
        if produit["nom"].lower() == nom.lower():
            return produit
    return None

produit = chercher_produit(inventaire, "muffin")
if produit is not None:
    produit["quantite"] -= 1           # modifie le dictionnaire DANS la liste

en_rupture = []                        # filtrer
for produit in inventaire:
    if produit["quantite"] == 0:
        en_rupture.append(produit["nom"])

valeur = 0                             # totaliser
for produit in inventaire:
    valeur += produit["prix"] * produit["quantite"]

par_prix = sorted(inventaire, key=lambda produit: produit["prix"])   # trier
print(en_rupture, f"{valeur:.2f}$", par_prix[0]["nom"])  # ['Thé'] 114.50$ Thé
```

### R54 — Un dictionnaire qui contient une liste *(fiche [9.4](../Cours%2009/9.4%20-%20Listes%20de%20dictionnaires%20et%20donn%C3%A9es%20imbriqu%C3%A9es.md))*

```python
etudiant = {"nom": "Léa", "notes": [78, 92, 85]}
etudiant["notes"].append(88)
moyenne = sum(etudiant["notes"]) / len(etudiant["notes"])
print(f"{etudiant['nom']} : {moyenne:.1f}")       # Léa : 85.8
```

### R55 — CSV ↔ liste de dictionnaires, à la main *(fiches [8.6](../Cours%2008/8.6%20-%20Les%20fichiers%20CSV%20%C3%A0%20la%20main.md), [9.4](../Cours%2009/9.4%20-%20Listes%20de%20dictionnaires%20et%20donn%C3%A9es%20imbriqu%C3%A9es.md))*

```python
def charger_produits(chemin):
    """Renvoie une liste de dictionnaires lue dans un CSV produit,prix,stock."""
    produits = []
    try:
        with open(chemin, "r", encoding="utf-8") as fichier:
            fichier.readline()                             # saute l'en-tête
            for ligne in fichier:
                champs = ligne.strip().split(",")
                if len(champs) == 3:
                    try:
                        produits.append({
                            "produit": champs[0],
                            "prix": float(champs[1]),
                            "stock": int(champs[2]),
                        })
                    except ValueError:
                        print(f"Ligne ignorée : {ligne.strip()}")
    except FileNotFoundError:
        pass
    return produits


def sauvegarder_produits(chemin, produits):
    """Réécrit le CSV au complet à partir de la liste de dictionnaires."""
    with open(chemin, "w", encoding="utf-8") as fichier:
        fichier.write("produit,prix,stock\n")
        for p in produits:
            fichier.write(f"{p['produit']},{p['prix']:.2f},{p['stock']}\n")
```

### R56 — CSV ↔ liste de dictionnaires, avec `DictReader` / `DictWriter` *(fiche [Outils : Module csv](../Outils/Fichiers%20CSV%20-%20Module%20csv.md))*

```python
import csv

COLONNES = ["produit", "prix", "stock"]


def charger_produits(chemin):
    """Renvoie une liste de dictionnaires; l'en-tête du fichier sert de clés."""
    produits = []
    try:
        with open(chemin, "r", encoding="utf-8", newline="") as fichier:
            for rangee in csv.DictReader(fichier):         # chaque rangée est déjà un dictionnaire
                try:
                    rangee["prix"] = float(rangee["prix"])  # les valeurs sont des chaînes :
                    rangee["stock"] = int(rangee["stock"])  # on convertit nous-mêmes
                    produits.append(rangee)
                except (ValueError, TypeError):
                    print(f"Ligne {rangee} ignorée")
    except FileNotFoundError:
        pass
    return produits


def sauvegarder_produits(chemin, produits):
    """Réécrit le CSV au complet, avec l'en-tête."""
    with open(chemin, "w", encoding="utf-8", newline="") as fichier:
        ecrivain = csv.DictWriter(fichier, fieldnames=COLONNES)
        ecrivain.writeheader()
        ecrivain.writerows(produits)
```

| | À la main (R55) | `DictReader` / `DictWriter` (R56) |
| --- | --- | --- |
| En-tête | `readline()` / `write()` | automatique / `writeheader()` |
| Découpage | `strip().split(",")` | automatique |
| Accès aux colonnes | par position, puis on construit le dictionnaire | par nom, le dictionnaire est déjà fait |
| Virgule dans une valeur | ❌ brise le fichier | ✅ gérée avec des guillemets |
| Conversion des nombres | à faire | **toujours** à faire |

> 💡 L'exercice [Guichet bancaire avec dictionnaires](../Cours%2009/Exercices/Exercice%20-%20Guichet%20bancaire%20avec%20dictionnaires.md) compare les deux méthodes sur un vrai programme.

### R57 — Sauvegarder et relire en JSON *(fiche [9.5](../Cours%2009/9.5%20-%20Les%20dictionnaires%20en%20JSON.md), fiche [Outils : Module json](../Outils/Fichiers%20JSON%20-%20Module%20json.md))*

```python
import json
from pathlib import Path

CHEMIN_INVENTAIRE = Path(__file__).parent / "inventaire.json"


def sauvegarder_json(chemin, donnees):
    """Écrit les données (liste ou dictionnaire) dans un fichier JSON lisible."""
    with open(chemin, "w", encoding="utf-8") as fichier:
        json.dump(donnees, fichier, indent=4, ensure_ascii=False)


def charger_json(chemin, defaut):
    """Renvoie les données du fichier JSON, ou defaut si le fichier est absent ou invalide."""
    try:
        with open(chemin, "r", encoding="utf-8") as fichier:
            return json.load(fichier)
    except FileNotFoundError:
        return defaut
    except json.JSONDecodeError:
        print(f"Le fichier {chemin.name} est invalide.")
        return defaut


inventaire = charger_json(CHEMIN_INVENTAIRE, [])
```

> ⚠️ `json.load()` détecte les erreurs de **syntaxe**, pas les erreurs de **contenu** : une clé manquante ou un prix négatif passe sans problème. Valide ce que tu lis (type, clés présentes, valeurs). En JSON, les clés sont **toujours** des chaînes.

---

## 10. Le plat principal : un programme complet

Cette recette combine presque tout le livre : constantes, menu `while`, `match`, saisies validées dans des fonctions, liste de dictionnaires, patron compteur, tri, f-strings alignées, fichier JSON et la structure type avec `main()`.

### R58 — Le gestionnaire d'inventaire

```python
"""Gestionnaire d'inventaire : les produits sont conservés dans inventaire.json."""

import json
from pathlib import Path

CHEMIN_INVENTAIRE = Path(__file__).parent / "inventaire.json"
CATEGORIES = ("boisson", "patisserie", "repas")


# ---------------------------------------------------------------------------
# Saisies validées (R17 à R20, R38)
# ---------------------------------------------------------------------------
def lire_texte(message):
    """Demande un texte non vide."""
    texte = input(message).strip()
    while texte == "":
        print("Erreur : la réponse ne peut pas être vide.")
        texte = input(message).strip()
    return texte


def lire_reel(message, minimum=0.0):
    """Demande un nombre réel supérieur ou égal à minimum."""
    valide = False
    while not valide:
        try:
            valeur = float(input(message).replace(",", "."))
            if valeur >= minimum:
                valide = True
            else:
                print(f"Erreur : entrez un nombre de {minimum} ou plus.")
        except ValueError:
            print("Erreur : ce n'est pas un nombre.")
    return valeur


def lire_entier(message, minimum=0, maximum=9999):
    """Demande un entier entre minimum et maximum."""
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


def lire_choix(message, choix_valides):
    """Demande une réponse qui fait partie de choix_valides."""
    reponse = input(message).strip().lower()
    while reponse not in choix_valides:
        print(f"Erreur : choisissez parmi {', '.join(choix_valides)}.")
        reponse = input(message).strip().lower()
    return reponse


# ---------------------------------------------------------------------------
# Fichier (R57)
# ---------------------------------------------------------------------------
def charger_inventaire(chemin):
    """Renvoie la liste des produits du fichier JSON (liste vide si absent ou invalide)."""
    try:
        with open(chemin, "r", encoding="utf-8") as fichier:
            donnees = json.load(fichier)
    except (FileNotFoundError, json.JSONDecodeError):
        return []
    if not isinstance(donnees, list):              # validation du contenu
        return []
    return donnees


def sauvegarder_inventaire(chemin, inventaire):
    """Réécrit le fichier JSON au complet."""
    with open(chemin, "w", encoding="utf-8") as fichier:
        json.dump(inventaire, fichier, indent=4, ensure_ascii=False)


# ---------------------------------------------------------------------------
# Traitements (R50, R51, R53)
# ---------------------------------------------------------------------------
def chercher_produit(inventaire, nom):
    """Renvoie le dictionnaire du produit qui porte ce nom, ou None."""
    for produit in inventaire:
        if produit["nom"].lower() == nom.lower():
            return produit
    return None


def compter_par_categorie(inventaire):
    """Renvoie un dictionnaire {catégorie: nombre de produits}."""
    compteur = {}
    for produit in inventaire:
        compteur[produit["categorie"]] = compteur.get(produit["categorie"], 0) + 1
    return compteur


def calculer_valeur(inventaire):
    """Renvoie la valeur totale du stock (prix × quantité)."""
    total = 0
    for produit in inventaire:
        total += produit["prix"] * produit["quantite"]
    return total


# ---------------------------------------------------------------------------
# Opérations du menu
# ---------------------------------------------------------------------------
def afficher_inventaire(inventaire):
    """Affiche les produits triés par nom, dans un tableau aligné (R6)."""
    if len(inventaire) == 0:
        print("L'inventaire est vide.")
        return
    print(f"{'Produit':<15}{'Catégorie':<12}{'Prix':>8}{'Qté':>6}")
    print("-" * 41)
    for produit in sorted(inventaire, key=lambda p: p["nom"]):
        print(f"{produit['nom']:<15}{produit['categorie']:<12}"
              f"{produit['prix']:>8.2f}{produit['quantite']:>6}")
    print("-" * 41)
    print(f"Valeur du stock : {calculer_valeur(inventaire):.2f}$")
    for categorie, nombre in compter_par_categorie(inventaire).items():
        print(f"  {categorie} : {nombre} produit(s)")


def ajouter_produit(inventaire):
    """Ajoute un produit, sauf si son nom existe déjà."""
    nom = lire_texte("Nom du produit : ")
    if chercher_produit(inventaire, nom) is not None:
        print(f"Erreur : {nom} existe déjà.")
        return
    produit = {
        "nom": nom,
        "categorie": lire_choix(f"Catégorie ({'/'.join(CATEGORIES)}) : ", CATEGORIES),
        "prix": lire_reel("Prix : "),
        "quantite": lire_entier("Quantité : "),
    }
    inventaire.append(produit)
    sauvegarder_inventaire(CHEMIN_INVENTAIRE, inventaire)
    print(f"{nom} ajouté.")


def vendre_produit(inventaire):
    """Retire une quantité vendue du stock d'un produit."""
    produit = chercher_produit(inventaire, lire_texte("Nom du produit : "))
    if produit is None:
        print("Erreur : produit introuvable.")
        return
    if produit["quantite"] == 0:                   # sortie anticipée
        print(f"Erreur : {produit['nom']} est en rupture de stock.")
        return
    quantite = lire_entier("Quantité vendue : ", 1, produit["quantite"])
    produit["quantite"] -= quantite
    sauvegarder_inventaire(CHEMIN_INVENTAIRE, inventaire)
    print(f"Vente enregistrée : {quantite} × {produit['nom']} = {quantite * produit['prix']:.2f}$")


# ---------------------------------------------------------------------------
# Programme principal (R16, R40)
# ---------------------------------------------------------------------------
def main():
    """Point de départ du programme."""
    inventaire = charger_inventaire(CHEMIN_INVENTAIRE)
    continuer = True
    while continuer:
        print("\n=== Inventaire ===")
        print("1. Afficher l'inventaire")
        print("2. Ajouter un produit")
        print("3. Vendre un produit")
        print("0. Quitter")
        match input("Votre choix : ").strip():
            case "1":
                afficher_inventaire(inventaire)
            case "2":
                ajouter_produit(inventaire)
            case "3":
                vendre_produit(inventaire)
            case "0":
                continuer = False
            case _:
                print("Erreur : choix invalide (0 à 3).")
    print("Au revoir!")


main()
```

> 💡 **Pour t'exercer** : ajoute une option qui affiche les produits en rupture de stock (R53), une option qui retire un produit (R24 adaptée aux dictionnaires), puis remplace le JSON par un CSV (R55 ou R56).

---

## Aide-mémoire : la bonne recette selon le besoin

| Je veux… | Recette |
| --- | --- |
| demander un nombre sans que le programme plante | R17, R18, R38 |
| afficher un beau tableau | R6 |
| choisir parmi plusieurs cas | R9, R10 |
| répéter un menu | R16, R58 |
| additionner, compter, trouver le max | R5, R26, R50 |
| garder certains éléments d'une liste | R27, R53 |
| compter les occurrences de chaque valeur | R51 |
| trier des données | R30, R52, R53 |
| découper mon programme | R36, R40, R41 |
| conserver des données après la fermeture | R45, R55, R56, R57 |
