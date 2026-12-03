# Brief, étape 5 : attaquer la grille

## Contexte
Le but `bac-0/but.md` décrit une revue à produire (un livrable). La grille `bac-0/grille.md` contient des questions oui/non qu'un juge posera au livrable, chacune avec la preuve attendue.

## Ta tâche
Lis les deux fichiers en entier. Pour chaque question de la grille, cherche un cas limite : une situation concrète du livrable où un juge honnête pourrait répondre oui, et un autre juge honnête non, en lisant la même question. Écris au plus un cas par question, et seulement si le doute est réel. Une question sans doute réel n'a pas de cas.

## Permis
- Lire les deux fichiers de `bac-0/`.
- Écrire un seul fichier : `bac-1/cas-limites.md`. Tu as l'autorisation de l'écrire sans demander.

## Interdit
- Lire tout autre fichier.
- Trancher un cas, recommander une lecture, réécrire une question, ajouter une exigence absente du but.
- Modifier quoi que ce soit d'autre.

## Format de sortie
Markdown, rien d'autre que ceci, un bloc par cas, dans l'ordre des questions :

    ## K<n> (Q<numéro de la question>)
    Cas : <la situation concrète, telle qu'elle apparaîtrait dans le livrable>
    Lecture oui : <pourquoi un juge répondrait oui, en une phrase>
    Lecture non : <pourquoi un juge répondrait non, en une phrase>

Exemple de forme (sujet inventé, sans rapport avec la grille) :

    ## K1 (Q7)
    Cas : le rapport donne la date de livraison « fin mars » sans jour précis.
    Lecture oui : une date est donnée, la question demande seulement une date.
    Lecture non : « fin mars » n'est pas une date vérifiable.

## Sortie
Ta réponse finale : seulement « <n> cas pour <m> questions lues ».
