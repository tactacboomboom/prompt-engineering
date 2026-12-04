--- KERNEL /goedel · 2026-12-03 · Prompt Engineering ---

[À faire en premier]
Afficher à l'utilisateur, en entier et sans le résumer, le fichier `seances/R-protocole-en-ligne/plan-tri-heuristiques.md` (demande de l'utilisateur), puis lui poser ses 3 questions « À trancher ».

[Contexte]
Séance S close, cycles 4 et 5 atteints. Site https://prompt-engineering-peach.vercel.app/ (repo public `tactacboomboom/prompt-engineering`) : `site/index.html` = barre d'onglets fixe + cadre `/site/vN/index.html` ; onglets « 1 Vierge », « 2 Belle ». Horizon : `seances/R-protocole-en-ligne/horizon.md`.
Après la clôture de S, échange court (2026-12-03) : le rapport est confirmé, c'est `seances/Q-revue-de-la-seance-o/etape7-executer/revue-O.md`. L'utilisateur doute de sa valeur ; le cycle 6 (onglet « 3 Heuristiques ») est suspendu jusqu'au tri des 55 heuristiques sur des cas réels (plan ci-dessus, non validé).

[Décisions]
D1 : méthode en cycles — l'utilisateur donne un petit but, l'IA fait les étapes et range `cycle-N/but.md`.
D2 : chaque réponse commence par « 🎯 but du cycle en 5 mots ».
D3 : site versionné — chaque avancée = un dossier `site/vN/` figé + un onglet ; les anciennes versions ne sont jamais modifiées.
D4 : sous-buts restants de l'horizon v2 en mode courant : l'IA remplit, l'utilisateur vérifie.
D5 : le tri se fait « rien in line » : équipe d'agents isolés + scripts qui calculent (consigne de l'utilisateur).

[Contraintes]
C1 : page publique, rien de privé ; contrôle des fuites avant chaque push ; « fini » = vérifié en ligne par `curl`, relu une seconde fois (cache).
C2 : aucun agent lancé sans accord sur leur nombre et leur coût (plan : 3 agents, environ 1 à 2 $).

[Ouvert]
Q1 : un dossier par séance, ou continuer dans celui de R ? (le plan propose un nouveau dossier)
Q2 : passe heuristiques jamais faite (R et S).
---
