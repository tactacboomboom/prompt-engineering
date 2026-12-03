# Brief, fusion des questions d'ambiguïté (avant l'étape 2)

## Contexte
Deux agents ont listé des questions d'ambiguïté sur le but `bac-0/but.md` : `bac-0/questions-A.md` et `bac-0/questions-B.md`. L'auteur du but devra y répondre ; son attention est rare.

## Ta tâche
1. Fusionne en une seule question celles qui portent sur la même ambiguïté.
2. Écarte une question seulement si le but y répond déjà mot pour mot ; cite alors le passage du but qui répond.
3. Ne réponds à aucune question, ne choisis aucun sens, ne recommande rien. N'invente aucune question nouvelle.

## Identifiants
Chaque question d'origine s'écrit `<A ou B>·<terme>·<Qn>`, où <terme> est copié exactement du titre `## <terme>` sous lequel elle se trouve. Exemple : `B·bilan·Q1`.

## Permis
- Lire les trois fichiers de `bac-0/` (sauf ce brief, déjà lu).
- Écrire un seul fichier : `bac-1/questions-fusionnees.md`. Tu as l'autorisation de l'écrire sans demander.

## Interdit
- Lire tout autre fichier. Modifier quoi que ce soit d'autre.

## Format de sortie

    # Questions à trancher

    ## F1
    Question : <question claire, en mots simples, finissant par « ? »>
    Origine : <id>, <id>, ...

    ## F2
    ...

    # Écartées

    - <id> : réponse dans le but : « <passage copié mot pour mot de but.md> »

Règles (un script vérifiera) :
- Chaque question d'origine apparaît exactement une fois : dans une ligne `Origine :` ou dans `# Écartées`.
- Toute citation entre « » de la partie `# Écartées` existe mot pour mot dans `but.md`.

## Sortie
Ta réponse finale : seulement « <n> questions à trancher, <m> écartées ».
