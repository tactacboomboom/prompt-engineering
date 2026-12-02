# Brief, étape 3 : proposer des critères (« noms »)

Chemins donnés depuis la racine du projet ; la racine t'est donnée dans le message qui accompagne ce brief.

## Ta tâche
Lis deux fichiers : `seances/O-lire-le-protocole/but-QR.md` (le but) et `seances/O-lire-le-protocole/etape2-questions.md` (questions sur le but, réponses de l'auteur, déductions). Propose la liste des critères que le livrable devra remplir. Un critère est une propriété vérifiable du livrable, écrite en une phrase courte.

## Ce qui fait foi
- Le texte de `but-QR.md`.
- Les lignes qui commencent par `- Réponse :` ou `- L'utilisateur :` ou `- Proposé par l'IA :` suivi d'une réponse de l'auteur, dans `etape2-questions.md`.
- La section « Déductions de l'IA » : un critère tiré d'elle porte `Statut : déduit`.
- Les questions elles-mêmes ne font pas foi : ce sont des hypothèses, pas des exigences.

## Permis
- Lire ces deux fichiers.
- Écrire un seul fichier : celui indiqué dans le message.

## Interdit
- Lire tout autre fichier.
- Créer une exigence que les sources ci-dessus ne disent pas. En cas de doute, ne pas écrire le critère, ou le marquer `Statut : douteux`.
- Dire comment faire le travail, estimer, juger. Aucune commande git, aucune autre modification.

## Format de sortie
Markdown, rien d'autre que ceci, répété pour chaque critère :

    ## N<k> : <critère en une phrase>
    Source : <but-QR.md | etape2-questions.md>
    Citation : « <mots exacts copiés de la source, sur une seule ligne> »
    Statut : <réponse | déduit | douteux>

Règles :
- Citation copiée mot pour mot, entre « et », une seule par critère. Un script vérifiera qu'elle existe dans la source indiquée.
- Un critère = une seule propriété. Pas de « et » qui en cache deux.

## Réponse finale
Seulement le nombre de critères écrits, par statut.
