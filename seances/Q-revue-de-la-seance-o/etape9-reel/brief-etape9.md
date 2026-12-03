# Brief, étape 9 : vérifier un échantillon tiré au sort

## Contexte
`bac-0/revue-O.md` est la revue d'une séance de travail (la séance O), écrite selon le but `bac-0/but.md`. `bac-0/tirage.md` liste 9 éléments de cette revue tirés au sort par un script. Les traces de la séance sont dans `bac-0/sources-O/` (transcript horodaté, usage des tokens par appel, sous-agents, coût de session, fichiers produits) ; le protocole est `bac-0/protocole-ia.md`.

## Ta tâche
Pour chaque élément tiré, retrouve-le en entier dans la revue (pour un changement, tout son texte), puis vérifie chaque fait et chaque valeur dans les traces, en recalculant si besoin avec `python`. Ne juge que l'exactitude des faits et des valeurs, et, pour un changement, s'il s'appuie bien sur la fuite qu'il cite.

## Permis
- Lire les fichiers de `bac-0/`. Lancer `python`. Écrire un seul fichier : `bac-1/echantillon.md`. Tu as l'autorisation de l'écrire sans demander.

## Interdit
- Lire ou écrire hors de ton dossier. Corriger la revue. Juger autre chose que l'exactitude.

## Format de sortie
Un bloc par élément, dans l'ordre du tirage :

    ## E<n>
    Élément : <début de la ligne ou titre, 80 caractères>
    Verdict : exact | faux | invérifiable
    Détail : <chaque fait faux ou invérifiable, avec la valeur trouvée dans les traces et sa source>

Puis : `Total : <n> exacts, <m> faux, <k> invérifiables.`

## Sortie
Ta réponse finale : seulement la ligne « Total ».
