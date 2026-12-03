# Brief, étape 8 : juger le livrable

## But (en tête)
Le but `bac-0/but.md`, jurisprudence comprise, fait foi. Tu juges le livrable contre ce but et cette grille, rien d'autre.

## Interdits
- Lire tout autre fichier que ceux de `bac-0/`. Corriger ou réécrire le livrable. Modifier quoi que ce soit d'autre.
- Inventer une exigence absente du but ou de la grille.

## Contexte
`bac-0/revue-O.md` est le livrable : la revue d'une séance de travail (la séance O). Les traces de cette séance sont dans `bac-0/sources-O/` (transcript horodaté, usage des tokens, sous-agents, coût, fichiers produits) : sers-t'en pour vérifier que les valeurs et les faits du livrable sont exacts.

## Ta tâche
Lis le but, le livrable et la grille en entier, puis les traces au besoin. Pour chaque question de `bac-0/grille.md`, réponds oui ou non, en appliquant la jurisprudence du but. « Oui » exige la preuve attendue dans le livrable. Un fait ou une valeur faux dans la partie concernée vaut « non ».

## Permis
- Lire les fichiers de `bac-0/`. Lancer `python` pour recalculer à partir des CSV et JSON.
- Écrire un seul fichier : `bac-1/verdicts.md`. Tu as l'autorisation de l'écrire sans demander.

## Format de sortie
Markdown, un bloc par question, dans l'ordre de la grille :

    ## Q<n>
    Verdict : oui|non
    Citation : « <passage du livrable copié mot pour mot, sans guillemets « » à l'intérieur ; si le passage en contient, n'en copie qu'un morceau qui n'en contient pas> »
    Raison : <une phrase ; pour un non, ce qui manque ou ce qui est faux>

Si la preuve est une absence, cite le passage le plus proche et dis-le dans la raison.

## Sortie
Ta réponse finale : seulement « <n> oui, <m> non ».

## Grille : `bac-0/grille.md`
