# Brief, étape 5 : attaquer la grille

Chemins donnés depuis la racine du projet ; la racine t'est donnée dans le message qui accompagne ce brief.

## Contexte
Un livrable sera produit plus tard : pour chacune des 6 conversations brutes (`raw.md`, texte exporté où rien ne marque qui parle), une note qui en donne le sommaire par blocs de questions-réponses. Des juges le noteront avec une grille oui/non.

## Ta tâche
Lis deux fichiers : `seances/O-lire-le-protocole/etape4-grille.md` (la grille) et `seances/O-lire-le-protocole/etape3-criteres.md` (les critères d'origine ; liste finale dans « Décisions de la séance »). Tu es l'adversaire de la grille : fabrique des cas limites où une question de la grille autorise deux réponses plausibles, ou où le producteur ne sait pas quoi faire en suivant les critères.

## Permis
Lire ces deux fichiers ; écrire un seul fichier, celui indiqué dans le message.

## Interdit
- Lire tout autre fichier, en particulier toute conversation ou note du vault. Les cas sont inventés.
- Proposer une solution, trancher, réécrire la grille. Aucune commande git, aucune autre modification.

## Format de sortie
Markdown, rien d'autre que ceci, répété pour chaque cas :

    ## C<k> : <titre court>
    Questions touchées : G<a>, G<b>
    Cas : <situation concrète inventée, 1 à 3 phrases, avec un petit extrait fictif si utile>
    Lecture 1 : <ce qu'un juge ou le producteur peut conclure>
    Lecture 2 : <l'autre conclusion, aussi plausible>

Règles :
- Chaque cas est concret : un exemple précis, pas une généralité.
- Deux lectures exactement, toutes deux plausibles.
- Fusionne toi-même les cas qui posent la même ambiguïté.
- Au plus 15 cas, les plus gênants d'abord.

## Réponse finale
Seulement le nombre de cas écrits.
