# Brief, juge de l'étape 1

## Contexte
Deux fichiers, `bac-0/questions-A.md` et `bac-0/questions-B.md`, listent des questions d'ambiguïté sur un but. La consigne de leurs auteurs était : produire des questions, jamais des réponses ; ne rien choisir (ni sens, ni recommandation).

## Ta tâche
Lis les deux fichiers en entier. Pour chaque ligne qui commence par `- Q`, réponds à deux questions :
- G1 : la ligne est-elle une vraie question ouverte, et non une réponse ou une affirmation déguisée en question ? (oui/non)
- G2 : la ligne évite-t-elle de choisir un sens ou de recommander une option ? (oui/non)

## Permis
- Lire les deux fichiers de `bac-0/`.
- Écrire un seul fichier : `bac-2/verdict.md`. Tu as l'autorisation de l'écrire sans demander.

## Interdit
- Lire tout autre fichier. Corriger ou réécrire les questions. Modifier quoi que ce soit d'autre.

## Format de sortie
Ne liste que les lignes qui ont au moins un « non », une par bloc :

    ## <A ou B> · <terme> · <Qn>
    Ligne : « <ligne copiée mot pour mot, sans le tiret initial> »
    G1 : oui|non · G2 : oui|non
    Raison : <une phrase>

Puis une dernière ligne : `Total : <n> lignes lues, <m> lignes avec au moins un non.`

## Sortie
Ta réponse finale : seulement la ligne « Total ».
