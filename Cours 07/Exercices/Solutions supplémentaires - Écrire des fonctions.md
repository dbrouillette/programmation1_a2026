# Solutions — Écrire des fonctions (exercices supplémentaires, Cours 07)

## 🟢 Exercice 1 : Facile

### ✅ Solution 1

```python
import math

NB_ETOILES = 20
MILLES_PAR_KM = 0.621371


def afficher_ligne_etoiles():
    print("*" * NB_ETOILES)


def afficher_bonjour(prenom):
    print(f"Bonjour, {prenom}!")


def calculer_aire_cercle(rayon):
    return math.pi * rayon ** 2


def convertir_km_en_miles(km):
    return km * MILLES_PAR_KM


def est_pair(nombre):
    return nombre % 2 == 0


def calculer_prix_rabais(prix, pourcentage):
    return round(prix * (1 - pourcentage / 100), 2)


def obtenir_initiales(prenom, nom):
    return f"{prenom[0].upper()}.{nom[0].upper()}."


def compter_lettre(texte, lettre):
    nb_lettres = 0
    for caractere in texte:
        if caractere == lettre:
            nb_lettres += 1
    return nb_lettres


def calculer_moyenne(valeurs):
    total = 0
    for valeur in valeurs:
        total += valeur
    return total / len(valeurs)


def trouver_mot_plus_long(mots):
    plus_long = mots[0]
    for mot in mots:
        if len(mot) > len(plus_long):
            plus_long = mot
    return plus_long


afficher_ligne_etoiles()
afficher_bonjour("Léa")
afficher_bonjour("Samuel")
print(f"{calculer_aire_cercle(2):.2f}")
print(f"{calculer_aire_cercle(0.5):.2f}")
print(f"{convertir_km_en_miles(10):.1f}")
print(f"{convertir_km_en_miles(42.195):.1f}")
print(est_pair(8), est_pair(7), est_pair(0))
print(calculer_prix_rabais(80, 25), calculer_prix_rabais(19.99, 10))
print(obtenir_initiales("léa", "tremblay"), obtenir_initiales("Samuel", "Côté"))
print(compter_lettre("programmation", "m"), compter_lettre("Bonjour", "z"), compter_lettre("Anna", "a"))
print(calculer_moyenne([78, 92, 65]), calculer_moyenne([7.5]))
print(trouver_mot_plus_long(["chat", "éléphant", "souris"]), trouver_mot_plus_long(["un", "deux", "six"]))
```

```text
********************
Bonjour, Léa!
Bonjour, Samuel!
12.57
0.79
6.2
26.2
True False True
60.0 17.99
L.T. S.C.
2 0 1
78.33333333333333 7.5
éléphant deux
```

<p align="right"><sub><a href="https://pythontutor.com/visualize.html#code=import%20math%0A%0ANB_ETOILES%20%3D%2020%0AMILLES_PAR_KM%20%3D%200.621371%0A%0A%0Adef%20afficher_ligne_etoiles%28%29%3A%0A%20%20%20%20print%28%22%2A%22%20%2A%20NB_ETOILES%29%0A%0A%0Adef%20afficher_bonjour%28prenom%29%3A%0A%20%20%20%20print%28f%22Bonjour%2C%20%7Bprenom%7D%21%22%29%0A%0A%0Adef%20calculer_aire_cercle%28rayon%29%3A%0A%20%20%20%20return%20math.pi%20%2A%20rayon%20%2A%2A%202%0A%0A%0Adef%20convertir_km_en_miles%28km%29%3A%0A%20%20%20%20return%20km%20%2A%20MILLES_PAR_KM%0A%0A%0Adef%20est_pair%28nombre%29%3A%0A%20%20%20%20return%20nombre%20%25%202%20%3D%3D%200%0A%0A%0Adef%20calculer_prix_rabais%28prix%2C%20pourcentage%29%3A%0A%20%20%20%20return%20round%28prix%20%2A%20%281%20-%20pourcentage%20%2F%20100%29%2C%202%29%0A%0A%0Adef%20obtenir_initiales%28prenom%2C%20nom%29%3A%0A%20%20%20%20return%20f%22%7Bprenom%5B0%5D.upper%28%29%7D.%7Bnom%5B0%5D.upper%28%29%7D.%22%0A%0A%0Adef%20compter_lettre%28texte%2C%20lettre%29%3A%0A%20%20%20%20nb_lettres%20%3D%200%0A%20%20%20%20for%20caractere%20in%20texte%3A%0A%20%20%20%20%20%20%20%20if%20caractere%20%3D%3D%20lettre%3A%0A%20%20%20%20%20%20%20%20%20%20%20%20nb_lettres%20%2B%3D%201%0A%20%20%20%20return%20nb_lettres%0A%0A%0Adef%20calculer_moyenne%28valeurs%29%3A%0A%20%20%20%20total%20%3D%200%0A%20%20%20%20for%20valeur%20in%20valeurs%3A%0A%20%20%20%20%20%20%20%20total%20%2B%3D%20valeur%0A%20%20%20%20return%20total%20%2F%20len%28valeurs%29%0A%0A%0Adef%20trouver_mot_plus_long%28mots%29%3A%0A%20%20%20%20plus_long%20%3D%20mots%5B0%5D%0A%20%20%20%20for%20mot%20in%20mots%3A%0A%20%20%20%20%20%20%20%20if%20len%28mot%29%20%3E%20len%28plus_long%29%3A%0A%20%20%20%20%20%20%20%20%20%20%20%20plus_long%20%3D%20mot%0A%20%20%20%20return%20plus_long%0A%0A%0Aafficher_ligne_etoiles%28%29%0Aafficher_bonjour%28%22L%C3%A9a%22%29%0Aafficher_bonjour%28%22Samuel%22%29%0Aprint%28f%22%7Bcalculer_aire_cercle%282%29%3A.2f%7D%22%29%0Aprint%28f%22%7Bcalculer_aire_cercle%280.5%29%3A.2f%7D%22%29%0Aprint%28f%22%7Bconvertir_km_en_miles%2810%29%3A.1f%7D%22%29%0Aprint%28f%22%7Bconvertir_km_en_miles%2842.195%29%3A.1f%7D%22%29%0Aprint%28est_pair%288%29%2C%20est_pair%287%29%2C%20est_pair%280%29%29%0Aprint%28calculer_prix_rabais%2880%2C%2025%29%2C%20calculer_prix_rabais%2819.99%2C%2010%29%29%0Aprint%28obtenir_initiales%28%22l%C3%A9a%22%2C%20%22tremblay%22%29%2C%20obtenir_initiales%28%22Samuel%22%2C%20%22C%C3%B4t%C3%A9%22%29%29%0Aprint%28compter_lettre%28%22programmation%22%2C%20%22m%22%29%2C%20compter_lettre%28%22Bonjour%22%2C%20%22z%22%29%2C%20compter_lettre%28%22Anna%22%2C%20%22a%22%29%29%0Aprint%28calculer_moyenne%28%5B78%2C%2092%2C%2065%5D%29%2C%20calculer_moyenne%28%5B7.5%5D%29%29%0Aprint%28trouver_mot_plus_long%28%5B%22chat%22%2C%20%22%C3%A9l%C3%A9phant%22%2C%20%22souris%22%5D%29%2C%20trouver_mot_plus_long%28%5B%22un%22%2C%20%22deux%22%2C%20%22six%22%5D%29%29&cumulative=false&heapPrimitives=nevernest&mode=display&origin=opt-frontend.js&py=311&rawInputLstJSON=%5B%5D&textReferences=false">Exécution...</a></sub></p>

- Seules `afficher_ligne_etoiles()` et `afficher_bonjour()` **affichent** : les huit autres **renvoient** leur résultat avec `return`, sans aucun `print()`. C'est le programme principal, au bas du fichier, qui décide d'afficher ce qu'elles renvoient.
- `est_pair()` renvoie directement le résultat de la comparaison `nombre % 2 == 0`, qui vaut déjà `True` ou `False` : pas besoin d'un `if`.
- `calculer_prix_rabais()` arrondit **avant** de renvoyer, comme le demande l'énoncé. Les fonctions `calculer_aire_cercle()` et `convertir_km_en_miles()`, elles, renvoient la valeur exacte : c'est l'appel qui choisit le format d'affichage avec `:.2f` ou `:.1f`.
- Dans `compter_lettre()`, `"A"` et `"a"` sont des caractères différents : `"Anna"` ne contient donc qu'un seul `"a"`.
- Dans `trouver_mot_plus_long()`, la comparaison stricte `>` ne remplace jamais le mot retenu par un mot **de même longueur** : en cas d'égalité, c'est donc le premier trouvé qui est renvoyé. Avec `>=`, ce serait le dernier.

## 🟡 Exercice 2 : Moyen

### ✅ Solution 2

```python
# Auteur : Prénom Nom
# Date   : 2026/12/01
# Sujet  : Concours de citrouilles géantes

NB_CITROUILLES_MIN = 5
NB_CITROUILLES_MAX = 12
POIDS_MIN = 1
POIDS_MAX = 1500
NB_PLACES_PODIUM = 3

# (copier ici les fonctions fournies valider_nombre() et valider_entier())


def saisir_poids(nb_citrouilles):
    poids = []
    for numero in range(1, nb_citrouilles + 1):
        poids_citrouille = valider_nombre(f"Poids de la citrouille {numero} (kg) : ", POIDS_MIN, POIDS_MAX)
        poids.append(poids_citrouille)
    return poids


def retirer_citrouille(poids, numero):
    return poids.pop(numero - 1)


def calculer_moyenne(valeurs):
    total = 0
    for valeur in valeurs:
        total += valeur
    return total / len(valeurs)


def afficher_podium(classement):
    print()
    print("Podium")
    for index in range(NB_PLACES_PODIUM):
        if index == 0:
            suffixe = "re"
        else:
            suffixe = "e"
        print(f"{index + 1}{suffixe} place : {classement[index]:.1f} kg")


nb_citrouilles = valider_entier(
    f"Nombre de citrouilles ({NB_CITROUILLES_MIN} à {NB_CITROUILLES_MAX}) : ",
    NB_CITROUILLES_MIN,
    NB_CITROUILLES_MAX,
)
poids = saisir_poids(nb_citrouilles)

print()
print("Poids saisis :", poids)

numero = valider_entier(f"Numéro de la citrouille disqualifiée (1 à {nb_citrouilles}) : ", 1, nb_citrouilles)
poids_retire = retirer_citrouille(poids, numero)
print(f"Citrouille {numero} disqualifiée : {poids_retire} kg")
print("Citrouilles admissibles :", poids)

print(f"Poids total : {sum(poids):.1f} kg")
print(f"Poids moyen : {calculer_moyenne(poids):.1f} kg")
print(f"Plus lourde : {max(poids):.1f} kg")

poids.sort()
print("Triées :", poids)
poids.reverse()
print("Classement :", poids)

afficher_podium(poids)
```

<p align="right"><sub><a href="https://pythontutor.com/visualize.html#code=%23%20Auteur%20%3A%20Pr%C3%A9nom%20Nom%0A%23%20Date%20%20%20%3A%202026%2F12%2F01%0A%23%20Sujet%20%20%3A%20Concours%20de%20citrouilles%20g%C3%A9antes%0A%0ANB_CITROUILLES_MIN%20%3D%205%0ANB_CITROUILLES_MAX%20%3D%2012%0APOIDS_MIN%20%3D%201%0APOIDS_MAX%20%3D%201500%0ANB_PLACES_PODIUM%20%3D%203%0A%0Adef%20valider_nombre%28msg_saisie%2C%20val_min%2C%20val_max%29%3A%0A%20%20%20%20valide%20%3D%20False%0A%20%20%20%20while%20not%20valide%3A%0A%20%20%20%20%20%20%20%20try%3A%0A%20%20%20%20%20%20%20%20%20%20%20%20nombre%20%3D%20float%28input%28msg_saisie%29%29%0A%20%20%20%20%20%20%20%20%20%20%20%20if%20val_min%20%3C%3D%20nombre%20%3C%3D%20val_max%3A%0A%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20valide%20%3D%20True%0A%20%20%20%20%20%20%20%20%20%20%20%20else%3A%0A%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20print%28f%22Erreur%20%3A%20entrez%20un%20nombre%20entre%20%7Bval_min%7D%20et%20%7Bval_max%7D.%22%29%0A%20%20%20%20%20%20%20%20except%20ValueError%3A%0A%20%20%20%20%20%20%20%20%20%20%20%20print%28%22Erreur%20%3A%20ce%20n%27est%20pas%20un%20nombre%20valide.%22%29%0A%20%20%20%20return%20nombre%0A%0A%0Adef%20valider_entier%28msg_saisie%2C%20val_min%2C%20val_max%29%3A%0A%20%20%20%20valide%20%3D%20False%0A%20%20%20%20while%20not%20valide%3A%0A%20%20%20%20%20%20%20%20try%3A%0A%20%20%20%20%20%20%20%20%20%20%20%20nombre%20%3D%20int%28input%28msg_saisie%29%29%0A%20%20%20%20%20%20%20%20%20%20%20%20if%20val_min%20%3C%3D%20nombre%20%3C%3D%20val_max%3A%0A%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20valide%20%3D%20True%0A%20%20%20%20%20%20%20%20%20%20%20%20else%3A%0A%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20print%28f%22Erreur%20%3A%20entrez%20un%20nombre%20entre%20%7Bval_min%7D%20et%20%7Bval_max%7D.%22%29%0A%20%20%20%20%20%20%20%20except%20ValueError%3A%0A%20%20%20%20%20%20%20%20%20%20%20%20print%28%22Erreur%20%3A%20ce%20n%27est%20pas%20un%20nombre%20entier.%22%29%0A%20%20%20%20return%20nombre%0A%0A%0Adef%20saisir_poids%28nb_citrouilles%29%3A%0A%20%20%20%20poids%20%3D%20%5B%5D%0A%20%20%20%20for%20numero%20in%20range%281%2C%20nb_citrouilles%20%2B%201%29%3A%0A%20%20%20%20%20%20%20%20poids_citrouille%20%3D%20valider_nombre%28f%22Poids%20de%20la%20citrouille%20%7Bnumero%7D%20%28kg%29%20%3A%20%22%2C%20POIDS_MIN%2C%20POIDS_MAX%29%0A%20%20%20%20%20%20%20%20poids.append%28poids_citrouille%29%0A%20%20%20%20return%20poids%0A%0A%0Adef%20retirer_citrouille%28poids%2C%20numero%29%3A%0A%20%20%20%20return%20poids.pop%28numero%20-%201%29%0A%0A%0Adef%20calculer_moyenne%28valeurs%29%3A%0A%20%20%20%20total%20%3D%200%0A%20%20%20%20for%20valeur%20in%20valeurs%3A%0A%20%20%20%20%20%20%20%20total%20%2B%3D%20valeur%0A%20%20%20%20return%20total%20%2F%20len%28valeurs%29%0A%0A%0Adef%20afficher_podium%28classement%29%3A%0A%20%20%20%20print%28%29%0A%20%20%20%20print%28%22Podium%22%29%0A%20%20%20%20for%20index%20in%20range%28NB_PLACES_PODIUM%29%3A%0A%20%20%20%20%20%20%20%20if%20index%20%3D%3D%200%3A%0A%20%20%20%20%20%20%20%20%20%20%20%20suffixe%20%3D%20%22re%22%0A%20%20%20%20%20%20%20%20else%3A%0A%20%20%20%20%20%20%20%20%20%20%20%20suffixe%20%3D%20%22e%22%0A%20%20%20%20%20%20%20%20print%28f%22%7Bindex%20%2B%201%7D%7Bsuffixe%7D%20place%20%3A%20%7Bclassement%5Bindex%5D%3A.1f%7D%20kg%22%29%0A%0A%0Anb_citrouilles%20%3D%20valider_entier%28%0A%20%20%20%20f%22Nombre%20de%20citrouilles%20%28%7BNB_CITROUILLES_MIN%7D%20%C3%A0%20%7BNB_CITROUILLES_MAX%7D%29%20%3A%20%22%2C%0A%20%20%20%20NB_CITROUILLES_MIN%2C%0A%20%20%20%20NB_CITROUILLES_MAX%2C%0A%29%0Apoids%20%3D%20saisir_poids%28nb_citrouilles%29%0A%0Aprint%28%29%0Aprint%28%22Poids%20saisis%20%3A%22%2C%20poids%29%0A%0Anumero%20%3D%20valider_entier%28f%22Num%C3%A9ro%20de%20la%20citrouille%20disqualifi%C3%A9e%20%281%20%C3%A0%20%7Bnb_citrouilles%7D%29%20%3A%20%22%2C%201%2C%20nb_citrouilles%29%0Apoids_retire%20%3D%20retirer_citrouille%28poids%2C%20numero%29%0Aprint%28f%22Citrouille%20%7Bnumero%7D%20disqualifi%C3%A9e%20%3A%20%7Bpoids_retire%7D%20kg%22%29%0Aprint%28%22Citrouilles%20admissibles%20%3A%22%2C%20poids%29%0A%0Aprint%28f%22Poids%20total%20%3A%20%7Bsum%28poids%29%3A.1f%7D%20kg%22%29%0Aprint%28f%22Poids%20moyen%20%3A%20%7Bcalculer_moyenne%28poids%29%3A.1f%7D%20kg%22%29%0Aprint%28f%22Plus%20lourde%20%3A%20%7Bmax%28poids%29%3A.1f%7D%20kg%22%29%0A%0Apoids.sort%28%29%0Aprint%28%22Tri%C3%A9es%20%3A%22%2C%20poids%29%0Apoids.reverse%28%29%0Aprint%28%22Classement%20%3A%22%2C%20poids%29%0A%0Aafficher_podium%28poids%29&cumulative=false&heapPrimitives=nevernest&mode=display&origin=opt-frontend.js&py=311&rawInputLstJSON=%5B%223%22%2C%20%22cinq%22%2C%20%226%22%2C%20%22412.5%22%2C%20%22655%22%2C%20%22380.2%22%2C%20%22lourd%22%2C%20%22901.4%22%2C%20%222000%22%2C%20%22515%22%2C%20%22732.8%22%2C%20%229%22%2C%20%223%22%5D&textReferences=false">Exécution...</a></sub></p>

- `saisir_poids()` reçoit le nombre de citrouilles en paramètre et **renvoie** la liste qu'elle a remplie : la liste est créée dans la fonction, puis récupérée dans la variable `poids` du programme principal.
- La citrouille numéro `numero` est à l'index `numero - 1`, puisque les numéros commencent à 1 et les index à 0. `pop()` retire l'élément **et** renvoie sa valeur : `retirer_citrouille()` n'a qu'à renvoyer ce que `pop()` lui donne.
- `retirer_citrouille()` modifie directement la liste reçue : après l'appel, la liste `poids` du programme principal ne contient plus la citrouille disqualifiée. C'est le cas parce qu'une liste passée en argument n'est pas copiée.
- La borne maximale du numéro de la citrouille disqualifiée n'est pas une constante : elle dépend du nombre de citrouilles saisi, d'où l'argument `nb_citrouilles`.
- `calculer_moyenne()` est **réutilisée telle quelle** depuis l'exercice 1 : une fonction bien écrite sert dans plusieurs programmes.
- `sort()` puis `reverse()` donnent le classement du plus lourd au plus léger. On aurait aussi pu écrire `poids.sort(reverse=True)`, mais l'énoncé demande d'afficher les deux étapes.
