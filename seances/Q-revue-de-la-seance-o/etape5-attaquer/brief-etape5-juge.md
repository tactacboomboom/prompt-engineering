# Brief, juge des cas limites

## Contexte
Le but `bac-0/but.md` décrit une revue à produire (un livrable). La grille `bac-0/grille.md` contient des questions oui/non qu'un juge posera au livrable. Un agent a écrit des cas limites (`bac-0/cas-limites.md`) : pour une question, une situation concrète du livrable où un juge honnête pourrait répondre oui, et un autre non.
Consignes des cas : situation concrète ; deux lectures plausibles, appuyées sur la question et le but, sans exigence absente du but ; le cas ne tranche pas et ne recommande aucune lecture ; le doute est réel (selon la lecture, le verdict sur la question change).

## Ta tâche
Lis les trois fichiers en entier. Pour chaque cas K<n>, réponds :
- G1 : la situation est-elle concrète ? (oui/non)
- G2 : les deux lectures sont-elles plausibles, appuyées sur la question et le but, sans exigence absente du but ? (oui/non)
- G3 : le cas est-il neutre, sans trancher ni recommander ? (oui/non)
- G4 : le doute est-il réel ? (oui/non)
Puis, une seule fois : G5 : des cas posent-ils le même doute (même si les questions diffèrent) ? (oui/non ; si oui, les groupes de cas)

## Permis
- Lire les trois fichiers de `bac-0/`.
- Écrire un seul fichier : `bac-1/verdict.md`. Tu as l'autorisation de l'écrire sans demander.

## Interdit
- Lire tout autre fichier. Trancher un cas, corriger ou réécrire quoi que ce soit. Modifier quoi que ce soit d'autre.

## Format de sortie
Ne liste que les cas qui ont au moins un « non », un bloc chacun :

    ## K<n>
    G1 : oui|non · G2 : oui|non · G3 : oui|non · G4 : oui|non
    Preuve : <passage copié mot pour mot d'un des fichiers>
    Raison : <une phrase>

Puis `## G5`, `G5 : oui|non` et les groupes, un par ligne : `- K<a>, K<b> : <le doute commun en une phrase>`.
Puis : `Total : <n> cas lus, <m> cas avec au moins un non.`

## Sortie
Ta réponse finale : seulement la ligne « Total ».
