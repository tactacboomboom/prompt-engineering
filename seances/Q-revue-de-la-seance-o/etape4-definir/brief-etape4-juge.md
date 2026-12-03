# Brief, juge de la grille

## Contexte
Un agent a reçu le but `bac-0/but.md` et des critères `bac-0/criteres.md` (R1 à R59). Il a écrit une grille `bac-0/grille.md` : pour chaque critère R<n>, une question fermée Q<n> et le type de preuve attendu.
Consignes de la grille : exactement une question par critère ; la question demande la même chose que son critère, rien de plus, rien de moins ; aucune exigence ni aucun seuil absent du but ; une seule chose demandée par question ; la question se répond par oui ou non.

## Ta tâche
Lis les trois fichiers en entier. Pour chaque question Q<n>, réponds :
- G1 : Q<n> demande-t-elle la même chose que R<n>, rien de plus, rien de moins ? (oui/non)
- G2 : Q<n> est-elle sans exigence ni seuil absent du but ? (oui/non)
- G3 : Q<n> demande-t-elle une seule chose, et se répond-elle par oui ou non ? (oui/non)
- G4 : la preuve attendue permet-elle de répondre à Q<n> ? (oui/non)
Puis, une seule fois : G5 : deux questions demandent-elles la même chose ? (oui/non ; si oui, lesquelles)

## Permis
- Lire les trois fichiers de `bac-0/`.
- Écrire un seul fichier : `bac-1/verdict.md`. Tu as l'autorisation de l'écrire sans demander.

## Interdit
- Lire tout autre fichier. Corriger ou réécrire quoi que ce soit. Modifier quoi que ce soit d'autre.

## Format de sortie
Ne liste que les Q qui ont au moins un « non », un bloc chacune :

    ## Q<n>
    G1 : oui|non · G2 : oui|non · G3 : oui|non · G4 : oui|non
    Preuve : <passage copié mot pour mot d'un des fichiers>
    Raison : <une phrase>

Puis `## G5`, `G5 : oui|non` et les questions concernées.
Puis : `Total : <n> Q lues, <m> Q avec au moins un non.`

## Sortie
Ta réponse finale : seulement la ligne « Total ».
