--- KERNEL /goedel · 2026-12-01 · prompt-engineering ---

[Contexte]
Projet : exposer sur une page HTML une méthode qui mécanise une intention humaine, issue de conversations privées. Daily du 01/12, fini : relecture partielle de la décomposition de G, aucune note du vault modifiée. Ce kernel complète celui du 30/11 (même dossier) ; son dépôt demandé est annoncé fait. Type de H : exécution.

[Décisions]
D1 : les accords donnés en G ne valent pas relecture. Raison : l'utilisateur dit avoir tout accepté pour finir sa journée.
D2 : H commence en contexte neuf. Raison : choix de l'utilisateur, à 49 % de contexte.

[Contraintes]
C1 : vault hors git, donc sans historique ; repo public : ni nom de dossier ni sujet de conversation dans `seances/`.
C2 : une seule demande à la fois, réponses très courtes. Coût de référence, G : 175 k tokens, 2,65 $, clôture à 88 %.

[Action]
Dans la conversation de G (celle dont `raw.md` fait 59 735 octets), demander à l'utilisateur si sa délégation (l. 178, « à trancher ») couvrait aussi l'étape 9. Attendre sa réponse. Si non, proposer les corrections de N1, N2, N4, du concept `reel-delegue` et des passages liés.

[Ouvert]
Q1 : contrôlés dans le code, en partie seulement : juges et tirage écrits en dur (D4:133-141, D4:333), fichiers `.txt` seulement (D5:421). Le reste de G n'est pas recontrôlé.
Q2 : absent de N1 : le manifeste de `SOURCES/DOSSIER 4` cite des adresses `/actions` chez l'autre IA, et D5:11 envoie vers `actions`. Sortie du brouillon : possible, non prouvée.
Q3 : le fichier de l'INBOX faisait 0 octet à 08:51, avant l'annonce du dépôt : mesurer sa taille. Ensuite contrat court, coût, « go ».
Q4 : Q3 et Q4 du kernel du 30/11 restent ouvertes.
---
