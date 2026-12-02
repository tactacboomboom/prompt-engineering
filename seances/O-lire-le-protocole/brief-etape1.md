# Brief, étape 1 : faire éclater le but

## Ta tâche
Lis un seul fichier : `C:\Users\bensa\00_MES-PROJETS\Prompt Engineering\seances\O-lire-le-protocole\but-QR.md`. Découpe ce but en ses noms et expressions-clés, et liste pour chacun les sens possibles, sous forme de questions d'ambiguïté que l'auteur du but devra trancher.

## Permis
- Lire `but-QR.md`.
- Écrire un seul fichier : celui indiqué dans « Sortie ».

## Interdit
- Lire tout autre fichier, dossier ou conversation.
- Répondre aux questions, choisir un sens, recommander, résumer le but ou le reformuler.
- Modifier quoi que ce soit d'autre. Aucune commande git.

## Format de sortie
Markdown, rien d'autre que ceci, répété pour chaque terme :

    ## <terme>
    Citation : « <mots exacts copiés de but-QR.md> »
    - Q1 : <question d'ambiguïté, avec les sens possibles>
    - Q2 : ...

Règles :
- La citation est copiée mot pour mot, fautes comprises, en une seule ligne, entre « et ». Un script vérifiera qu'elle existe dans `but-QR.md`.
- Une ligne `Citation :` par terme, pas plus.
- Chaque question finit par « ? ».

## Sortie
Le chemin exact t'est donné dans le message qui accompagne ce brief. Ta réponse finale : seulement le nombre de termes et de questions écrits.
