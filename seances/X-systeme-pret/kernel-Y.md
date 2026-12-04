--- KERNEL /goedel · 2026-12-04 · Prompt Engineering ---

[Contexte]
Séance X (production) close à 57 % : 2,02 $ de session, ≈ 0,67 $ d'agents (testeur 0,21 $ mesuré, 2 juges ≈ 0,46 $ estimés). Kit `kit/` + onglet « Mon système » en ligne (commit `9dfb627`, poussé) : https://prompt-engineering-peach.vercel.app/. Kit posé à la racine du projet pilote, avec 5 règles dans son CLAUDE.md (rien n'est commité là-bas). Bilan : `seances/X-systeme-pret/2026-12-04-X-systeme-pret.md`. DoD : phrases 1, 2 et 4 OUI ; phrase 3 (« je démarre seul ») prévue lundi 2026-12-07, après le sprint planning de l'utilisateur.

[Décisions]
D1 : l'onglet « Mon système » est le dernier, donc le site s'ouvre dessus. — Raison : plan validé (« ok plan »).
D2 : le kit a été posé dans le projet pilote par cette instance, sur ordre explicite de l'utilisateur (« vasy déplace le toi même »), et non par l'instance du projet pilote comme prévu par la D3 de W. — Raison : demande de l'utilisateur.
D3 : les 31 références (`references/`, hors git) restent en place ; elles servent à la chaîne horizon → epics → sprint, pas au kit. — Raison : hors du micro but de X.

[Contraintes]
C1 : `claude -p` : le prompt vient avant `--allowedTools`. Lancer les juges un par un, sinon `resultat.json` (et donc le coût) se perd. — Source : `findings.md`, séance X.

[Action]
Ouvrir la séance Y : demander à l'utilisateur si, lundi, il a démarré seul une séance dans le projet pilote avec « lis MODE-EMPLOI.md et démarre ». Noter oui/non et ce qui a bloqué dans le fichier de X.
Fait quand : la phrase 3 de la DoD de X porte OUI ou NON dans le fichier de X, avec les mots de l'utilisateur.

[Ouvert]
Q1 : `CLAUDE-lignes.md` ne sert plus à rien à la racine du projet pilote : le supprimer ? (choix de l'utilisateur)
Q2 : passe heuristiques non faite (pool introuvable) : violations non évaluées.
Q3 : epics à refaire par le protocole ; grille du « plus petit » à tester ; C1/C2 de U et de W pas encore dans `findings.md`.
---
