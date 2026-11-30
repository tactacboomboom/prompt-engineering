--- KERNEL /goedel · 2026-11-30 · prompt-engineering ---

[Contexte]
Projet : exposer sur une page HTML une méthode qui mécanise une intention humaine, issue de conversations privées. Séance G, finie : une conversation et sa suite sur une autre IA décomposées (N1 à N4), 2 concepts créés, 6 enrichis. Contrat et bilan : `seances/G-decomposer-une-conversation/`. Type de H : exécution.

[Décisions]
D1 : l'application de la méthode prime sur le sujet.
D2 : un concept hors du but du projet n'est pas créé, même réutilisable. Raison : recommandation suivie par l'utilisateur en G (`bilan-G.md`, critère 7).
D3 : qui parle se déduit du style, cas douteux listés. Ne pas reproposer questions d'essai, base requêtable, agents d'essai.

[Contraintes]
C1 : vault `PROMPT ENGINEERING/` hors git, repo public : rien de privé dans `seances/`, ni nom de dossier ou sujet de conversation.
C2 : une seule demande à la fois, réponses très courtes : l'utilisateur lit en diagonale. Clôture visée à 60 % ; G a fini à 88 %, status bar refusée deux fois.

[Action]
Demander à l'utilisateur de déposer la conversation suivante dans `PROMPT ENGINEERING/0 - INBOX/` (proposé : la dernière, fille de la mère), puis écrire un contrat court sur le modèle de `contrat-G.md`.

[Ouvert]
Q1 : le sens de N2 à N4 et des concepts de G n'est contrôlé par personne ; aucun essai.
Q2 : doublons d'artifacts non expliqués.
Q3 : après la conversation suivante, quelle étape de la chaîne de `but.md` ? `but.md` interdit de construire une étape avant l'essai de la précédente, et il n'y a pas d'essai (Q1). Un seul critère « Réussi si » est en cours, quatre sont à non.
Q4 : `but.md`, `contrat-A.md`, `contrat-D.md`, `graph.json` non commités ; commits non poussés ; `CLAUDE.md` et `README.md` disent l'objectif non fixé.
---
