# Brief, juge des doutes à trancher

## Contexte
Le but `bac-0/but.md` décrit une revue à produire (un livrable). La grille `bac-0/grille.md` contient des questions oui/non qu'un juge posera au livrable. `bac-0/cas-gardes.md` contient des cas limites : une situation où un juge honnête pourrait répondre oui à une question, et un autre non.
Un agent a regroupé ces cas en doutes (`bac-0/doutes.md`), qu'une personne va trancher sans connaître la grille. Consignes du regroupement : chaque doute réunit des cas qui posent le même doute général ; ses options reprennent les lectures des cas, sans exigence absente du but et des cas ; le doute ne tranche pas et ne recommande aucune option ; la question, l'exemple et les options sont compréhensibles sans connaître la grille ; un cas n'est « isolé » que s'il ne partage son doute avec aucun autre cas.

## Ta tâche
Lis les quatre fichiers en entier. Pour chaque doute D<n>, réponds :
- J1 : chaque cas rattaché pose-t-il bien ce doute ? (oui/non ; si non, les cas mal rattachés)
- J2 : les options reprennent-elles les lectures des cas, sans exigence absente du but et des cas ? (oui/non)
- J3 : le doute est-il neutre, sans trancher ni recommander ? (oui/non)
- J4 : la question, l'exemple et les options se comprennent-ils sans connaître la grille ? (oui/non)
Puis, une seule fois : J5 : un cas isolé partage-t-il le doute d'un D<n> ? (oui/non ; si oui, lequel)

## Permis
- Lire les quatre fichiers de `bac-0/`.
- Écrire un seul fichier : `bac-1/verdict.md`. Tu as l'autorisation de l'écrire sans demander.

## Interdit
- Lire tout autre fichier. Trancher un doute, corriger ou réécrire quoi que ce soit. Modifier quoi que ce soit d'autre.

## Format de sortie
Ne liste que les doutes qui ont au moins un « non », un bloc chacun :

    ## D<n>
    J1 : oui|non · J2 : oui|non · J3 : oui|non · J4 : oui|non
    Preuve : <passage copié mot pour mot d'un des fichiers>
    Raison : <une phrase>

Puis `## J5`, `J5 : oui|non` et, si oui, une ligne par cas : `- K<x> → D<n> : <raison en une phrase>`.
Puis : `Total : <n> doutes lus, <m> doutes avec au moins un non.`

## Sortie
Ta réponse finale : seulement la ligne « Total ».
