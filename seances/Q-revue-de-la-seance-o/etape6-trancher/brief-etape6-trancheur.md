# Brief, étape 6 : trancher les doutes

## Contexte
Le but `bac-0/but.md` décrit une revue à produire (un livrable). La grille `bac-0/grille.md` contient les questions oui/non qu'un juge posera au livrable. `bac-0/cas-gardes.md` contient des cas limites (une situation où un juge honnête pourrait répondre oui, un autre non). `bac-0/doutes.md` regroupe ces cas en 10 doutes D1 à D10, avec des options, et un cas isolé.
La personne qui devait trancher t'a délégué la décision. Tes décisions deviendront une jurisprudence ajoutée au but : les juges les appliqueront au livrable.

## Ta tâche
Lis les quatre fichiers en entier. Pour chaque doute D1 à D10, puis pour chaque cas isolé, choisis la lecture la plus fidèle au texte et à l'intention du but. Appuie chaque choix sur un passage du but. Si deux lectures sont aussi fidèles, choisis celle qui protège le mieux la vérifiabilité du livrable.
Les cas rattachés à un doute peuvent porter sur un interdit (par exemple ce que le livrable ne doit pas faire) : vérifie que ta règle donne un verdict cohérent pour chacun de ces cas, et précise-le dans la règle si besoin.

## Permis
- Lire les quatre fichiers de `bac-0/`.
- Écrire un seul fichier : `bac-1/decisions.md`. Tu as l'autorisation de l'écrire sans demander.

## Interdit
- Lire tout autre fichier. Modifier quoi que ce soit d'autre.
- Ajouter une exigence absente du but : une règle précise seulement comment lire une exigence qui y est déjà.
- Utiliser dans la ligne « Règle » un code de la grille ou des cas (R…, Q…, K…).

## Format de sortie
Markdown, rien d'autre que ceci, un bloc par doute puis un bloc par cas isolé :

    ## D<n>   (ou ## K<x> pour un cas isolé)
    Choix : A|B|C   (pour un cas isolé : oui|non, la lecture retenue)
    Règle : <la décision, en une phrase générale, applicable au livrable par un juge>
    Citation : « <passage du but copié mot pour mot, sans guillemets « » à l'intérieur> »
    Raison : <une phrase>

## Sortie
Ta réponse finale : seulement « <n> décisions ».
