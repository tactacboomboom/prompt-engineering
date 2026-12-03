# Brief, étape 4 : définir la grille oui/non

## Ta tâche
Lis deux fichiers : `bac-0/but.md` et `bac-0/criteres.md` (critères R1 à R59, chacun avec une citation du but). Pour chaque critère, écris exactement une question fermée, à laquelle un juge répondra oui ou non en lisant le livrable de la revue, et le type de preuve qu'il devra citer. Puis répartis les questions en lots de 10 au plus.

## Permis
- Lire les deux fichiers de `bac-0/`.
- Écrire un seul fichier : `bac-1/grille.md`. Tu as l'autorisation de l'écrire sans demander.

## Interdit
- Lire tout autre fichier.
- Ajouter une exigence absente du critère ou du but, fixer un seuil que le but ne donne pas, fusionner deux critères, en oublier un.
- Modifier quoi que ce soit d'autre.

## Format de sortie
Markdown, rien d'autre que ceci, un bloc par critère, dans l'ordre R1 à R59 :

    ## Q<n> (R<n>)
    Question : <question fermée, une seule chose demandée, finit par ?>
    Preuve attendue : <ce que le juge doit citer du livrable : quelle partie, quelle donnée>
    Lot : L<m>

Règles :
- Q<n> porte le même numéro que son critère R<n>.
- Une question fermée se répond par oui ou non : elle ne commence pas par Quel, Quelle, Comment, Combien, Pourquoi, Où, Qui, et ne propose pas d'alternative (« A ou B ? »).
- Un lot regroupe au plus 10 questions qui portent sur la même partie du livrable.

## Sortie
Ta réponse finale : seulement « <n> questions, <m> lots ».
