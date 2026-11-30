--- KERNEL /goedel · 2026-11-30 · prompt-engineering ---

[Contexte]
Projet : exposer sur une page HTML une méthode qui mécanise une intention humaine, issue de conversations privées. Séance A (exploration) : fixer l'objectif. But fini : `seances/A-fixer-l-objectif/but.md` (26 lignes, validé « disons que oui », révisable). Séance suivante : B, décomposer la conversation mère.

[Décisions]
D1 : conversations à la file, la mère d'abord, bilan face à `but.md` après chacune. Raison : les filles en dépendent, et six agents écriraient en même temps dans `REF/tags.md`.
D2 : vault privé (conversations, N1-N4, concepts, `REF/`) hors git. Raison : repo public, conversations privées (`.gitignore`, testé).
D3 : statut de chaque idée : affirmée, appliquée ou constatée. Raison : ne pas présenter une affirmation comme prouvée (source : séance A ; `but.md` n'a que l'interdit).

[Contraintes]
C1 : `/n1n4` vide l'INBOX après copie ; l'utilisateur garde ses originaux. Source : `process.md` du skill.
C2 : tout chemin `vault/` du skill = `PROMPT ENGINEERING/`.

[Action]
Attendre que l'utilisateur ait déposé `0 - INBOX/mere.md` et `0 - INBOX/mere-fichiers/`, mesurer leur taille (`wc -c`), puis proposer comment la décomposer (entière ou par parties) avant toute exécution.

[Ouvert]
Q1 : `/n1n4` nomme tout `N1.md` à `N4.md` (liens ambigus entre conversations) et ne prévoit ni liens mère/fille/application, ni artifacts, ni source `meta.ai`. Adapter quoi, et dans le skill ou dans le projet ?
Q2 : le contenu de `REF/` n'a pas été lu : convient-il ?
Q3 : `CLAUDE.md` et `README.md` disent encore que l'objectif n'est pas fixé. À mettre à jour ?
Q4 : des passages de `but.md` n'ont pas été relus par l'utilisateur (voir `findings.md`). Contrôle à l'aveugle de clôture refusé, donc fichiers de A non commités : relire puis décider.
---
