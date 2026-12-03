# Brief, étape 3 : nommer les critères

## Ta tâche
Lis un seul fichier : `bac-0/but.md`. Propose des critères candidats : les noms de ce qu'il faudra vérifier dans le livrable pour savoir si le but est atteint. Chaque critère renvoie à un passage précis du but.

## Permis
- Lire `bac-0/but.md`.
- Écrire un seul fichier, celui indiqué dans « Sortie ». Tu as l'autorisation d'écrire ce fichier sans demander.

## Interdit
- Lire tout autre fichier ou dossier.
- Ajouter une exigence absente du but, interpréter un passage ambigu, recommander, juger le but.
- Écrire la grille : pas de question oui/non, pas de seuil, pas de méthode de vérification.
- Modifier quoi que ce soit d'autre.

## Format de sortie
Markdown, rien d'autre que ceci, répété pour chaque critère :

    ## C<n> : <nom court du critère>
    Citation : « <mots exacts copiés de but.md> »
    Désigne : <une phrase : ce que le critère nomme, sans rien ajouter au but>

Règles :
- La citation est copiée mot pour mot, fautes comprises, en une seule ligne, entre « et ». Un script vérifiera qu'elle existe dans `but.md`.
- Un critère = une seule chose à vérifier. Deux choses distinctes dans une même phrase du but = deux critères.
- Couvre tout le but : chaque exigence du but a au moins un critère.

## Sortie
`bac-1/criteres-<modèle>.md`, où <modèle> t'est donné dans le message. Ta réponse finale : seulement le nombre de critères écrits.
