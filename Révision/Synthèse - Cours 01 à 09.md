# Synthèse des notes de cours — Cours 01 à 09

**Introduction à la programmation (420-116-RI) · Python · Automne 2026**

Cette synthèse résume l'essentiel des fiches des cours 01 à 09 : les notions à connaître, la syntaxe à maîtriser et les pièges à éviter. Pour des exemples de code prêts à copier, consulte le [Livre de recettes](Livre%20de%20recettes%20-%20Cours%2001%20%C3%A0%2009.md).

---

## Cours 01 — Introduction

### Du code au résultat *(1.1, 1.2)*

`Code source (.py) → Interpréteur Python → Langage machine → Processeur → Résultat`

- Python est un langage **interprété** : on écrit un fichier `.py` et on l'exécute avec `python fichier.py`, sans étape de compilation à lancer soi-même.
- Un programme s'exécute **de haut en bas**, une instruction à la fois.

### Algorithme et pseudo-code *(1.3, 1.4)*

- Un **algorithme** est une suite finie d'étapes précises qui résout un problème, comme une recette de cuisine.
- Les étapes de résolution : **comprendre** le problème (entrées, sortie), le **décomposer** en sous-tâches, **élaborer** l'algorithme, le **vérifier** à la main avec des exemples, puis le **traduire** en code.
- Le **pseudo-code** décrit l'algorithme en français structuré, sans se soucier de la syntaxe : `LIRE`, `AFFICHER`, `SI … ALORS … SINON`, `TANT QUE`, `POUR`.

### Outils *(1.5, 1.6)*

- On écrit le code dans **VS Code** et on l'exécute avec Python 3.
- **Git** conserve l'historique des versions (commit, push, pull); **GitHub** héberge les dépôts en ligne.
- ⚠️ OneDrive et un dépôt Git font mauvais ménage : une synchronisation pendant un commit peut endommager le dépôt. On place plutôt le dépôt hors de OneDrive.

---

## Cours 02 — Variables

### Généralités *(2.1)*

- `print()` affiche à l'écran; `#` commence un **commentaire**; `"""…"""` écrit une **docstring**.
- Python est **sensible à la casse** : `nom` et `Nom` sont deux variables différentes.
- L'**indentation** (4 espaces) délimite les blocs : elle fait partie de la syntaxe.

### Variables et types *(2.2)*

- Une variable est créée à sa **première affectation** : `age = 18`. Pas besoin de déclarer son type (**typage dynamique**).
- Noms en `snake_case`, significatifs : `prix_total`, pas `pt`.

| Type | Exemple | Description |
| --- | --- | --- |
| `int` | `42` | nombre entier |
| `float` | `3.14` | nombre réel |
| `str` | `"Bonjour"` | chaîne de caractères (immuable) |
| `bool` | `True`, `False` | booléen |

- `type(x)` donne le type d'une valeur.

### Constantes *(2.3)*

- Python n'a pas de mot-clé pour les constantes : c'est une **convention**. On les écrit en `MAJUSCULES_AVEC_SOULIGNES` au début du programme : `TAUX_TPS = 0.05`.
- Une constante améliore la lisibilité et permet de changer une valeur **à un seul endroit**.

### Opérateurs *(2.4, 2.5)*

| Opérateur | Rôle | Exemple |
| --- | --- | --- |
| `+ - *` | addition, soustraction, multiplication | `2 * 3` → `6` |
| `/` | division réelle (toujours un `float`) | `7 / 2` → `3.5` |
| `//` | division entière | `7 // 2` → `3` |
| `%` | reste (modulo) : parité, cycles | `7 % 2` → `1` |
| `**` | puissance | `2 ** 3` → `8` |
| `+=  -=  *=  /=` | affectation combinée | `total += prix` |

- Priorité : `**`, puis `* / // %`, puis `+ -`. Les parenthèses passent avant tout.
- ⚠️ Pas de `++` ni de `--` en Python.

### Lire une erreur de syntaxe *(2.6)*

- Python vérifie **tout le fichier** avant de l'exécuter : une erreur de syntaxe empêche le programme de démarrer.
- Un message contient le **fichier**, la **ligne**, un curseur `^` et le **type** de l'erreur. On le lit **de bas en haut**.
- La faute est parfois sur la **ligne précédente** (parenthèse ou guillemet non fermé).
- Le mot `Traceback` signale une erreur d'**exécution**, pas de syntaxe.

---

## Cours 03 — Entrées, sorties et opérateurs logiques

### Entrées *(3.1)*

- `input(message)` renvoie **toujours** une chaîne (`str`).
- On convertit : `int(input(...))`, `float(input(...))`. Une saisie invalide provoque une `ValueError`.

### Sorties *(3.2, 3.3)*

- `print(a, b, sep="-", end="")` : `sep` remplace l'espace entre les valeurs, `end` remplace le retour de ligne.
- Une **f-string** insère des valeurs : `f"Bonjour {nom}, tu as {age} ans"`.
- Le format s'écrit après un deux-points, dans l'ordre **remplissage, alignement, largeur, décimales** : `{prix:*>10.2f}`.

| Format | Effet |
| --- | --- |
| `:<10`, `:^10`, `:>10` | aligner à gauche, au centre, à droite sur 10 caractères |
| `:.2f` | deux décimales |
| `:,` | séparateur de milliers |
| `:.1%` | pourcentage |
| `:0>6` ou `:06d` | compléter avec des zéros |
| `{x=}` | afficher le nom et la valeur (déboguer) |

### Opérateurs relationnels et logiques *(3.4)*

- Comparaisons : `==  !=  <  <=  >  >=`, qui donnent `True` ou `False`.
- Logique : `and` (les deux vrais), `or` (au moins un vrai), `not` (inverse). Priorité : `not`, puis `and`, puis `or`.
- ⚠️ `=` affecte une valeur; `==` compare deux valeurs.
- ⚠️ On ne compare jamais deux `float` avec `==` : `0.1 + 0.2 == 0.3` est faux. On utilise `math.isclose()`.

---

## Cours 04 — Structures conditionnelles

### `if`, `elif`, `else` *(4.1, 4.2)*

```python
if note >= 90:
    cote = "A"
elif note >= 60:
    cote = "Réussite"
else:
    cote = "Échec"
```

- Le `:` en fin de ligne et l'indentation sont obligatoires.
- Une seule branche s'exécute : Python s'arrête à la **première** condition vraie. L'**ordre** des `elif` compte.
- Plusieurs `if` indépendants sont **tous** évalués; une chaîne `if`/`elif` n'en exécute qu'un.
- `else` ne prend jamais de condition; il attrape tous les autres cas.

### `match` / `case` *(4.2)*

- Alternative à `elif` quand **une variable** est comparée à des **valeurs précises**.
- `case "2" | "3":` regroupe des valeurs; `case _:` est le cas par défaut. Une seule branche s'exécute.

### Conditions imbriquées et ternaire *(4.3, 4.4)*

- On imbrique un `if` quand une condition n'a de sens que si une autre est vraie. Sinon, on combine avec `and`.
- Ternaire : `mot = "pair" if n % 2 == 0 else "impair"`. Seulement pour des conditions simples, jamais imbriqué.

### Bonnes pratiques *(4.5)*

- Tester un booléen directement : `if est_actif:`, jamais `if est_actif == True:`.
- Comparaisons enchaînées : `0 <= note <= 100`.
- Prévoir un cas par défaut (`else`, `case _`).
- **Sortie anticipée** (*guard clause*) : traiter les cas d'erreur en premier pour éviter l'imbrication profonde.

---

## Cours 05 — La boucle `while` et la validation

### La boucle `while` *(5.1)*

```python
compteur = 0                # 1. initialiser
while compteur < 5:         # 2. tester
    print(compteur)
    compteur += 1           # 3. mettre à jour
```

- Pour un nombre de tours **inconnu** d'avance : menu, validation, sentinelle, recherche.
- La condition doit finir par devenir fausse, sinon la boucle est **infinie**.
- Variable de contrôle booléenne : `while continuer:`, `while not trouve:`.
- `break` quitte la boucle; `continue` passe au tour suivant.

### La gestion des erreurs *(5.2)*

```python
try:
    age = int(input("Âge : "))
except ValueError:
    print("Ce n'est pas un nombre entier.")
```

- Une **exception** non interceptée arrête le programme.
- Le bloc `try` contient le code à risque; la clause `except` contient la réaction.
- On cible toujours l'exception attendue (`except ValueError:`), jamais un `except` nu.

### La validation de données *(5.3)*

Le moule commun : un drapeau `valide = False`, une boucle `while not valide:` et un `try`/`except` si une conversion peut échouer.

| Valider… | Comment |
| --- | --- |
| un entier, un réel | `try: int(...)` / `float(...)`, `except ValueError` |
| un intervalle | `if minimum <= valeur <= maximum:` **après** la conversion, dans le `try` |
| une chaîne non vide | `while texte == "":` (pas de `try`) |
| un choix parmi plusieurs | `while reponse not in ("o", "n"):` |

---

## Cours 06 — La boucle `for` et les listes

### La boucle `for` *(6.1)*

- Un tour par élément d'une **séquence** : `for lettre in mot:`, `for note in notes:`.
- `range(debut, fin, pas)` : la **fin est exclue**. `range(1, n + 1)` compte de 1 à n.
- `for` quand le nombre de tours est connu; `while` quand il dépend d'un événement.
- On utilise `_` quand la variable ne sert pas : `for _ in range(3):`.
- Usages typiques : répéter, compter, accumuler, calculer une moyenne, trouver un maximum, construire une chaîne.

### Les listes *(6.2)*

- Une liste regroupe des valeurs **ordonnées** : `notes = [78, 92, 65]`. Les index vont de `0` à `len(liste) - 1`; `liste[-1]` est le dernier.
- Tranche : `liste[1:3]` (la fin est exclue).

| Opération | Effet |
| --- | --- |
| `liste.append(x)` | ajoute à la fin |
| `liste.insert(i, x)` | ajoute à la position `i` |
| `liste.remove(x)` | retire la première valeur `x` (`ValueError` si absente) |
| `liste.pop()` / `liste.pop(i)` | retire et renvoie le dernier / l'élément `i` |
| `liste.index(x)` | position de `x` |
| `x in liste` | vrai si `x` est dans la liste |
| `len()`, `sum()`, `min()`, `max()` | taille, somme, minimum, maximum |
| `liste.sort()` / `sorted(liste)` | trie la liste elle-même / renvoie une nouvelle liste triée |

- `for element in liste:` pour lire; `for i in range(len(liste)):` pour connaître la position ou modifier.
- Construire : liste vide **avant** la boucle, `append()` **dans** la boucle.
- ⚠️ `b = a` ne copie pas la liste : `b = a.copy()`.
- ⚠️ On n'ajoute ni ne retire d'éléments pendant qu'on parcourt la liste.
- ⚠️ On vérifie avec `in` avant `remove()` ou `index()`, et qu'une liste n'est pas vide avant de diviser par `len()`.
- **Pile** (LIFO) : `append()` et `pop()`. **File** (FIFO) : `append()` et `pop(0)`.

### Boucles imbriquées et listes 2D *(6.3)*

- La boucle intérieure s'exécute **au complet** à chaque tour de la boucle extérieure (n × m tours).
- Grille : `print(..., end="")` dans la boucle intérieure, `print()` après celle-ci.
- La boucle intérieure peut dépendre de l'extérieure : `range(i + 1, n)` pour toutes les paires.
- Une **liste 2D** est une liste de listes : `grille[ligne][colonne]`.
- Pour la construire : une **nouvelle** liste `ligne` à chaque tour extérieur. ⚠️ Jamais `[[0] * n] * m`.
- `break` ne quitte que la boucle courante; un drapeau permet de quitter les deux.
- Le **tableau de trace** aide à comprendre l'ordre d'exécution.

---

## Cours 07 — Les fonctions

### Définir, appeler, renvoyer *(7.1 à 7.4)*

```python
def calculer_moyenne(notes):
    """Renvoie la moyenne d'une liste de notes."""
    return sum(notes) / len(notes)

moyenne = calculer_moyenne([78, 92])
```

- Une fonction est un bloc de code **nommé** qui accomplit **une** tâche. Elle évite le copier-coller.
- **Définir** (`def`) n'exécute rien : il faut **appeler** la fonction avec ses parenthèses. Elle doit être définie **avant** l'appel (`NameError`).
- Un **paramètre** est déclaré dans la définition; un **argument** est la valeur passée à l'appel. L'association se fait **par position** et le nombre doit correspondre (`TypeError`).
- `return valeur` termine la fonction et remplace l'appel par la valeur. Sans `return`, la fonction renvoie `None`.
- **Afficher n'est pas renvoyer** : une fonction de calcul renvoie, le programme principal affiche.
- Plusieurs valeurs : `return tps, tvq`, puis `tps, tvq = calculer_taxes(montant)`.
- Nom en `snake_case`, qui commence par un verbe : `calculer_total`, `lire_entier`.

### Portée des variables *(7.5)*

- Les variables créées dans une fonction, et ses paramètres, sont **locales** : elles disparaissent à la fin de l'appel.
- Une fonction peut **lire** les constantes globales.
- Réaffecter un paramètre ne change rien à l'extérieur; modifier le **contenu** d'une liste reçue, oui.
- Bonne pratique : les données **entrent par les paramètres** et **sortent par `return`**.

### Valeurs par défaut et arguments nommés *(7.6)*

- `def lire_entier(message, minimum=0, maximum=99):` rend `minimum` et `maximum` optionnels. Les paramètres optionnels viennent **après** les obligatoires.
- Argument nommé : `lire_entier("Âge : ", maximum=120)`. Les arguments positionnels viennent toujours en premier.

### Documenter et structurer *(7.7, 7.8)*

- Une **docstring** `"""…"""` sous la ligne `def` décrit ce que fait la fonction. Format Google : `Args:` et `Returns:`.
- Ordre d'un fichier : docstring, imports, constantes, fonctions, `main()`, puis l'appel `main()`.
- **Modèle à 2 fichiers** : les fonctions réutilisables vont dans un **module** (`utilitaires.py`), importé avec `from utilitaires import lire_entier`. Les deux fichiers sont dans le même dossier; le module ne porte pas le nom d'un module de Python.
- `if __name__ == "__main__":` contient des tests qui ne s'exécutent pas quand le module est importé.

---

## Cours 08 — Les fichiers texte et CSV

### Ouvrir un fichier *(8.1, 8.2)*

```python
with open(chemin, "r", encoding="utf-8") as fichier:
    ...                      # le fichier est fermé automatiquement à la fin du bloc
```

| Mode | Effet | Fichier absent |
| --- | --- | --- |
| `"r"` | lire (par défaut) | `FileNotFoundError` |
| `"w"` | **réécrire** au complet (efface le contenu) | créé |
| `"a"` | ajouter à la fin | créé |

- On précise **toujours** `encoding="utf-8"`. Des `Ã©` signalent un fichier UTF-8 relu avec la mauvaise table.

### Lire et écrire *(8.3, 8.4)*

- `fichier.read()` lit tout; `for ligne in fichier:` lit ligne par ligne; `ligne.strip()` retire le `\n`.
- Tout ce qu'on lit est une **chaîne** : on convertit avec `int()` ou `float()`.
- `fichier.write(texte)` n'ajoute **pas** de `\n` et n'accepte que des chaînes; `print(valeur, file=fichier)` ajoute le `\n`.

### Chemins et patron charger / sauvegarder *(8.5)*

- `Path(__file__).parent / "donnees.txt"` trouve le fichier à côté du programme, peu importe d'où il est lancé. On évite les chemins absolus.
- `charger_...()` lit le fichier au démarrage (liste vide si le fichier est absent); `sauvegarder_...()` le réécrit en mode `"w"` après chaque changement.

### Les fichiers CSV à la main *(8.6)*

- Un CSV est un tableau en texte : une rangée par ligne, des colonnes séparées par des virgules, souvent un en-tête.
- Lire : `fichier.readline()` saute l'en-tête, puis `ligne.strip().split(",")` donne la liste des champs, qu'on convertit.
- On charge habituellement un CSV dans une **liste 2D**, en ignorant les lignes invalides.
- Écrire : une f-string ou `",".join(liste_de_chaines)`, plus `"\n"`.
- ⚠️ `split(",")` ne gère pas une valeur qui contient une virgule. Pour des fichiers externes (Excel), on utilise le module `csv` (`csv.reader`, `csv.writer`, ouvert avec `newline=""`).

---

## Cours 09 — Les dictionnaires

### Créer, lire, modifier *(9.1, 9.2)*

```python
fruit = {"nom": "Pomme", "prix": 0.75}
fruit["quantite"] = 12          # ajoute (ou modifie si la clé existe)
```

- Un dictionnaire associe des **clés uniques** à des **valeurs**, entre accolades. `{}` est un dictionnaire vide.
- `d[cle]` lit une valeur (`KeyError` si absente); `d.get(cle, defaut)` lit sans risque; `cle in d` cherche dans les **clés**.
- `del d[cle]` ou `d.pop(cle)` supprime; `d.pop(cle, defaut)` ne lève jamais d'erreur; `len(d)` donne le nombre de paires.
- ⚠️ Une faute de frappe dans une clé **ajoute** une nouvelle paire, sans erreur.
- Une **liste** pour une série de valeurs semblables; un **dictionnaire** pour des valeurs qui ont chacune un **nom**.

### Parcourir *(9.3)*

- `for cle in d:` parcourt les clés dans l'ordre d'ajout; `d.values()` donne les valeurs; `for cle, valeur in d.items():` donne les paires.
- `sum(d.values())`, `max(d.values())`; la **clé** du maximum : `max(d, key=d.get)`.
- **Patron compteur** : `compteur[cle] = compteur.get(cle, 0) + 1`.
- Trier : `sorted(d)` (les clés), `sorted(d.items(), key=lambda paire: paire[1], reverse=True)` (selon les valeurs).
- ⚠️ On ne supprime pas de clé pendant le parcours : on parcourt `list(d)`.

### Listes de dictionnaires et données imbriquées *(9.4)*

- Une **liste de dictionnaires** représente un tableau dont les colonnes ont un nom : `inventaire[0]["prix"]`.
- Les recettes sur les listes (total, filtre, recherche, maximum) s'appliquent : on accède aux colonnes par leur nom.
- Trier : `sorted(inventaire, key=lambda produit: produit["prix"])`.
- Un dictionnaire peut contenir une liste (`etudiant["notes"]`), et inversement. On lit de l'extérieur vers l'intérieur.
- Avec le module `csv`, `csv.DictReader` donne directement un dictionnaire par rangée et `csv.DictWriter` écrit une liste de dictionnaires (fiche Outils : Module csv).

### Les dictionnaires en JSON *(9.5)*

```python
json.dump(donnees, fichier, indent=4, ensure_ascii=False)    # écrire
donnees = json.load(fichier)                                 # lire
```

- Un objet JSON `{ }` correspond à un dictionnaire; un tableau `[ ]`, à une liste.
- Les clés JSON sont **toujours des chaînes**.
- `json.load()` détecte les erreurs de **syntaxe** (`json.JSONDecodeError`), pas les erreurs de **contenu** : on valide les données lues (type, clés présentes, valeurs permises).

---

## Les erreurs à reconnaître

| Erreur | Cause habituelle |
| --- | --- |
| `SyntaxError` | parenthèse, guillemet ou `:` manquant; `=` au lieu de `==` |
| `IndentationError` | indentation incohérente ou inattendue |
| `NameError` | variable ou fonction mal écrite, ou utilisée avant d'être définie |
| `TypeError` | opération entre types incompatibles (`"3" + 2`), mauvais nombre d'arguments |
| `ValueError` | conversion impossible (`int("abc")`), `remove()` d'une valeur absente |
| `IndexError` | index hors de la liste (`liste[len(liste)]`) |
| `KeyError` | clé absente d'un dictionnaire |
| `ZeroDivisionError` | division par zéro (liste vide!) |
| `FileNotFoundError` | fichier introuvable : mauvais chemin ou premier lancement |
| `UnicodeDecodeError` | fichier qui n'est pas en UTF-8 |
| `json.JSONDecodeError` | fichier JSON mal formé |
