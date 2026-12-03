# Brief, étape 1 : faire éclater le but

## Ta tâche
Lis un seul fichier : `bac-0/but.md`. Découpe ce but en ses noms et expressions-clés, et liste pour chacun les sens possibles, sous forme de questions d'ambiguïté que l'auteur du but devra trancher.

## Permis
- Lire `bac-0/but.md`.
- Écrire un seul fichier, celui indiqué dans « Sortie ». Tu as l'autorisation d'écrire ce fichier sans demander.

## Interdit
- Lire tout autre fichier ou dossier.
- Répondre aux questions, choisir un sens, recommander, résumer le but ou le reformuler.
- Modifier quoi que ce soit d'autre.

## Format de sortie
Markdown, rien d'autre que ceci, répété pour chaque terme :

    ## <terme>
    Citation : « <mots exacts copiés de but.md> »
    - Q1 : <question d'ambiguïté, avec les sens possibles>
    - Q2 : ...

Règles :
- La citation est copiée mot pour mot, fautes comprises, en une seule ligne, entre « et ». Un script vérifiera qu'elle existe dans `but.md`.
- Une ligne `Citation :` par terme, pas plus.
- Chaque question finit par « ? ».

## Sortie
`bac-1/questions-<modèle>.md`, où <modèle> t'est donné dans le message. Ta réponse finale : seulement le nombre de termes et de questions écrits.
