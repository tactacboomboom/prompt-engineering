# Brief, étape 4 : vérifier la grille

Chemins donnés depuis la racine du projet ; la racine t'est donnée dans le message qui accompagne ce brief.

## Ta tâche
Lis trois fichiers :
- `seances/O-lire-le-protocole/etape3-criteres.md` : les critères. La liste finale est dans la section « Décisions de la séance » (26 critères : N1, N4 à N12, N14 à N29 ; N29 est défini dans cette section).
- `seances/O-lire-le-protocole/etape4-grille.md` : la grille, une question `G<k>` par critère.
- `CLAUDE.md` (à la racine du projet) : les règles du projet.

Vérifie trois choses :
1. Chaque critère retenu a exactement une question, et chaque question exactement un critère.
2. Chaque question vérifie la même chose que son critère : ni plus, ni moins, ni autre chose.
3. Aucune question ne contredit une règle de `CLAUDE.md`.

## Permis
Lire ces trois fichiers ; écrire un seul fichier, celui indiqué dans le message.

## Interdit
Lire tout autre fichier ; corriger la grille ; proposer de nouveaux critères ; toute commande git ou autre modification.

## Format de sortie
Markdown, rien d'autre que ceci :

    ## Correspondance
    Critères sans question : <liste ou « aucun »>
    Questions sans critère : <liste ou « aucune »>
    Doublons : <liste ou « aucun »>

    ## Écarts de sens
    - G<k> / N<k> : <plus | moins | autre> : <explication en une phrase>
    (ou « aucun »)

    ## Contradictions avec CLAUDE.md
    - G<k> : <règle citée mot pour mot entre « et »> : <explication en une phrase>
    (ou « aucune »)

## Réponse finale
Seulement le nombre d'écarts trouvés dans chaque section.
