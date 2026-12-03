# Brief, étape 3 : sélectionner les critères

## Contexte
Deux agents ont proposé des critères candidats pour le but `bac-0/but.md` : `bac-0/criteres-A.md` et `bac-0/criteres-B.md`. Identifiant d'un candidat : `<A ou B>·C<n>`.

## Ta tâche
Lis les trois fichiers en entier. Retiens une liste de critères : chaque candidat est soit regroupé dans un critère retenu, soit écarté.
- Regroupe les candidats qui nomment la même chose à vérifier.
- Écarte un candidat seulement s'il ajoute une exigence absente du but, ou si sa citation ne contient pas ce qu'il nomme.

## Permis
- Lire les trois fichiers de `bac-0/`.
- Écrire un seul fichier : `bac-1/selection.md`. Tu as l'autorisation de l'écrire sans demander.

## Interdit
- Lire tout autre fichier.
- Créer un critère qu'aucun candidat ne propose. Ajouter une exigence absente du but. Écrire des questions oui/non, des seuils ou des méthodes de vérification.
- Modifier quoi que ce soit d'autre.

## Format de sortie
Markdown, rien d'autre que ceci. D'abord les critères retenus :

    ## R<n> : <nom court>
    Citation : « <mots exacts copiés de but.md> »
    Désigne : <une phrase>
    Origine : <identifiants des candidats regroupés, séparés par des virgules>

Puis une section `## Écartés`, une ligne par candidat écarté :

    - <identifiant> : <raison en une phrase>

Règles :
- La citation est copiée mot pour mot de `but.md`, en une seule ligne, entre « et ». Un script vérifiera qu'elle existe.
- Chaque candidat de A et de B apparaît exactement une fois : dans une ligne `Origine :` ou dans `## Écartés`. Un script le vérifiera.

## Sortie
Ta réponse finale : seulement « <n> retenus, <m> écartés ».
