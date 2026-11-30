--- KERNEL /goedel · 2026-11-30 · prompt-engineering ---

[Contexte]
Projet : exposer sur une page HTML une méthode qui mécanise une intention humaine, issue de conversations privées. Séance E : une conversation appliquant la méthode mère, décomposée (N1 à N4, concepts, tags). Séance F : exécution.

[Décisions]
D1 : l'application de la méthode prime sur le sujet de la conversation. Raison : demande de l'utilisateur en E.
D2 : qui parle se déduit du style (humain / structuré) ; les cas douteux sont listés.
D3 : essai de la mère reporté, raté (2 oui sur 6) ; ne pas reproposer questions d'essai, base requêtable, agents.

[Contraintes]
C1 : vault `PROMPT ENGINEERING/` hors git, repo public : rien de privé dans `seances/`, ni nom de dossier de conversation.
C2 : une seule demande à la fois. Demander la status bar avant N2 ; clôturer à 60 %.

[Action]
Demander si la conversation et sa suite sur une autre IA font un ou deux fichiers, puis les faire déposer dans `PROMPT ENGINEERING/0 - INBOX/`. Mesurer, annoncer le coût, attendre « go ». Ensuite `~/.claude/skills/n1n4/process.md`, skill intact : lire `PROMPT ENGINEERING/` pour `vault/`, préfixer N1 à N4 d'un nom court de la conversation, vider l'INBOX après `cmp` identique, marquer `[déduit]`, arrêt après N1, accord avant concepts et tags.

[Ouvert]
Q1 : artifacts (versions d'une app) : à ranger dans `3 - SOURCES/` (proposé).
Q2 : séance G proposée, dernière conversation, fille de la mère.
Q3 : bilan face à `but.md` après E : pas fait ; pertes de la décomposition non mesurées ; auteurs incertains de N1 non tranchés.
Q4 : fichiers de A et D, `graph.json` non commités ; commits non poussés ; E close à 70 % (KR-MISS).
Q5 : `CLAUDE.md` et `README.md` disent encore que l'objectif n'est pas fixé.
---
