# Brief, juge de la sélection des critères

## Contexte
Deux agents ont proposé des critères candidats pour le but `bac-0/but.md` : `bac-0/criteres-A.md` et `bac-0/criteres-B.md` (identifiant d'un candidat : `<A ou B>·C<n>`). Un troisième a retenu des critères (`bac-0/selection.md`).
Consignes de la sélection : regrouper les candidats qui nomment la même chose à vérifier ; écarter un candidat seulement s'il ajoute une exigence absente du but, ou si sa citation ne contient pas ce qu'il nomme ; ne créer aucun critère qu'aucun candidat ne propose ; n'ajouter aucune exigence absente du but.

## Ta tâche
Lis les quatre fichiers en entier. Pour chaque critère retenu R, réponds :
- G1 : sa citation contient-elle ce que le critère nomme ? (oui/non)
- G2 : le critère est-il une exigence présente dans le but, sans rien y ajouter ? (oui/non)
- G3 : ses candidats d'origine nomment-ils tous la même chose que lui ? (oui/non)
Pour chaque candidat écarté :
- G4 : l'écart respecte-t-il la consigne de la sélection ? (oui/non)
Puis, une seule fois pour tout le fichier :
- G5 : chaque exigence du but a-t-elle au moins un critère retenu ? (oui/non ; si non, cite chaque passage du but sans critère)

## Permis
- Lire les quatre fichiers de `bac-0/`.
- Écrire un seul fichier : `bac-1/verdict.md`. Tu as l'autorisation de l'écrire sans demander.

## Interdit
- Lire tout autre fichier. Corriger ou réécrire quoi que ce soit. Modifier quoi que ce soit d'autre.

## Format de sortie
Ne liste que les R ou candidats écartés qui ont au moins un « non », un bloc chacun :

    ## <R<n> ou identifiant du candidat>
    G1 : oui|non · G2 : oui|non · G3 : oui|non     (ou, pour un écarté : G4 : non)
    Preuve : « <passage copié mot pour mot d'un des fichiers> »
    Raison : <une phrase>

Puis `## G5`, `G5 : oui|non`, et un passage cité par exigence sans critère.
Puis : `Total : <n> R lus, <m> écartés lus, <k> blocs avec au moins un non.`

## Sortie
Ta réponse finale : seulement la ligne « Total ».
