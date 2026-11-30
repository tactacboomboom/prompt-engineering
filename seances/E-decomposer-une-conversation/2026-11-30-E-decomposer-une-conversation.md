--- KERNEL /goedel · 2026-11-30 · prompt-engineering ---

[Contexte]
Projet : exposer sur une page HTML une méthode qui mécanise une intention humaine, issue de conversations privées. Séance D (exploration) : but « réparer la décomposition de la mère » reporté, rien exécuté, vault inchangé par Claude. Séance E : exécution, une nouvelle conversation.

[Décisions]
D1 : réparation et nouvel essai de la mère reportés. Raison : pas indispensables pour décomposer la suivante ; `raw.md` est intact.
D2 : l'essai de la mère reste raté (2 oui sur 6) ; pas de base avant un essai réussi. Raison : `but.md`.
D3 : questions d'essai, base requêtable et agents : ne pas les reproposer en E. Raison : l'utilisateur sature et a refusé.

[Contraintes]
C1 : vault `PROMPT ENGINEERING/` hors git, repo public : rien de privé dans `seances/`.
C2 : réponses courtes, une seule chose demandée à la fois. Clôturer à 60 % de contexte (proposé).

[Action]
Demander à l'utilisateur de déposer la conversation dans `PROMPT ENGINEERING/0 - INBOX/`, puis la mesurer (taille, marques de qui parle), annoncer le coût et attendre « go ». Ensuite `~/.claude/skills/n1n4/process.md`, skill intact : lire `PROMPT ENGINEERING/` pour `vault/`, préfixer N1 à N4 d'un nom court de la conversation, vider l'INBOX seulement après `cmp` identique, marquer `[déduit]` ce qui vient de l'IA, arrêt après N1 pour accord.

[Ouvert]
Q1 : sans changement du procédé, les mêmes pertes sont probables (personnes, disciplines, phrases, messages de l'humain).
Q2 : `raw.md` de la mère ne marque pas qui parle.
Q3 : analyser un message de l'humain au hasard : demandé en C, pas fait.
Q4 : non commités : `but.md`, `contrat-A.md`, fichiers de D et E, `findings.md`, `graph.json` ; 2 commits non poussés.
Q5 : `CLAUDE.md` et `README.md` disent encore que l'objectif n'est pas fixé.
---
