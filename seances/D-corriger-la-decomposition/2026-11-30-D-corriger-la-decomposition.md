--- KERNEL /goedel · 2026-11-30 · prompt-engineering ---

[Contexte]
Projet : exposer sur une page HTML une méthode qui mécanise une intention humaine, issue de conversations privées. Séance C (exécution) : la mère est décomposée (N1-N4, 6 concepts créés, 4 enrichis) ; l'essai est RATÉ, 2 oui sur 6. Détail : `seances/C-decomposer-la-mere/bilan-C.md`.

[Décisions]
D1 : l'essai est maintenu comme porte. Raison : `but.md` interdit l'étape suivante sans essai réussi.
D2 : la décomposition n'a pas été complétée après l'essai. Raison : ça fausserait le résultat.
D3 : fichiers préfixés, skill `/n1n4` intact, arrêt après N1 pour accord.

[Contraintes]
C1 : vault `PROMPT ENGINEERING/` hors git, repo public : rien de privé dans `seances/`.
C2 : pas d'agent sans accord sur le nombre et le coût.

[Action]
Lire `bilan-C.md`, puis proposer à l'utilisateur comment la décomposition gardera ce qui a manqué (personnes et métiers, disciplines, phrases à retenir, messages de l'humain) : corriger les notes de la mère, ou ajouter une étape au procédé. Attendre son choix, sans rien écrire dans le vault. Ensuite, nouvel essai avec de nouvelles questions de l'utilisateur.

[Ouvert]
Q1 : concepts en prose, alors que `but.md` annonce théorèmes, formules, algorithmes.
Q2 : 6 questions pour un seuil « 4 sur 5 » : quel seuil pour le prochain essai ?
Q3 : marquer `[déduit]` dans les concepts (Applications, Limites) ?
Q4 : analyser un message de l'humain, tiré au hasard par script avec une grille écrite avant : demandé, pas fait.
Q5 : `but.md` pas relu en entier par l'utilisateur ; `but.md` et `contrat-A.md` non commités ; commit local non poussé.
Q6 : `CLAUDE.md` et `README.md` disent encore que l'objectif n'est pas fixé.
Q7 : clôture à 88 % (seuil proposé 60 %).
---
