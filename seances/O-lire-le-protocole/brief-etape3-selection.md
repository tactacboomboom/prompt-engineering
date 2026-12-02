# Brief, étape 3 : sélectionner les critères

Chemins donnés depuis la racine du projet ; la racine t'est donnée dans le message qui accompagne ce brief.

## Ta tâche
Lis quatre fichiers : `seances/O-lire-le-protocole/but-QR.md`, `seances/O-lire-le-protocole/etape2-questions.md`, et deux listes de critères proposées par deux auteurs différents : `etape3-criteres-a.md` et `etape3-criteres-b.md` (même dossier). Produis une liste unique.

## Règles de sélection
- Fusionne les doublons : un critère garde la citation qui le justifie le mieux.
- Garde un critère seulement si sa citation le justifie vraiment. Une ligne de `etape2-questions.md` fait foi seulement si elle commence par `- Réponse :`, `- L'utilisateur :`, `- Proposé par l'IA :` suivi d'une réponse de l'auteur, ou si elle est dans la section « Déductions de l'IA ». Les questions ne font pas foi.
- Marque `Contesté : oui` quand : les deux listes se contredisent ; la citation ne suffit pas ; le critère vient d'une déduction non confirmée ; ou il se recouvre avec un autre sans être identique. Donne la raison en une phrase.
- N'invente aucun critère absent des deux listes.

## Permis
Lire ces quatre fichiers ; écrire un seul fichier, celui indiqué dans le message.

## Interdit
Lire tout autre fichier ; dire comment faire le travail ; toute commande git ou autre modification.

## Format de sortie
Markdown, rien d'autre que ceci, répété pour chaque critère retenu :

    ## N<k> : <critère en une phrase>
    Source : <but-QR.md | etape2-questions.md>
    Citation : « <mots exacts copiés de la source, sur une seule ligne> »
    Vient de : <a | b | a et b>
    Contesté : <non | oui : raison>

Puis une section finale :

    ## Écartés
    - <critère écarté> (vient de a|b) : <raison en une phrase>

## Réponse finale
Seulement : nombre retenus, dont contestés, nombre écartés.
