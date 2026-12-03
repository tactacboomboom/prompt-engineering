--- KERNEL /goedel · 2026-12-03 · Prompt Engineering ---

[Contexte]
Séance R close (Exécution) : le protocole v0 (`protocole/protocole-ia.md`, étapes 0 à 10, une phrase chacune) est en ligne sur https://prompt-engineering-peach.vercel.app/. Vercel est relié au repo public `tactacboomboom/prompt-engineering` et redéploie à chaque push ; `vercel.json` (racine) réécrit `/` vers `seances/R-protocole-en-ligne/cycle-1/index.html`. Cycles 1 à 3 atteints ; trace dans `seances/R-protocole-en-ligne/horizon.md` et `cycle-N/but.md`.

[Décisions]
D1 : méthode en cycles — l'utilisateur donne un petit but, l'IA fait toutes les étapes et range `cycle-N/but.md` (but, version, résultat) ; l'horizon évolue au gré des idées de l'utilisateur — Raison : besoin d'avancer et de toucher le réel.
D2 : chaque réponse commence par « 🎯 but du cycle en 5 mots » — Raison : l'utilisateur doit savoir le but sans lire le reste.
D3 : horizon v2, un sous-but par cycle : 1. page lisible et belle ; 2. heuristiques du rapport de 600 lignes ; 3. connaissances des conversations ; 4. les 22 règles IA.

[Contraintes]
C1 : la page est publique. Rien de privé. `detect_fuites.py` et `fuites-script.md` (séance Q) sont non suivis mais pas dans `.gitignore`.
C2 : « fini » = vérifié en ligne par `curl` après redéploiement, pas seulement poussé.

[Action]
Ouvrir la séance S par le cycle 4 « page lisible et belle » : proposer `cycle-4/but.md` (critère de succès) à valider, puis mettre en forme la page et la vérifier en ligne.

[Ouvert]
Q1 : remplir la page (sous-buts 2 à 4) = livrable critique selon le protocole (base montrée à d'autres) → protocole complet ou mode courant ? À trancher avant le sous-but 2.
Q2 : déplacer la page hors de `cycle-1/` vers un dossier stable (mettre `vercel.json` à jour) ?
Q3 : ajouter les 2 fichiers privés à `.gitignore` ? (proposé, sans réponse)
Q4 : en R, le protocole n'a pas été appliqué ; aucune vérification par un agent neuf. Passe heuristiques non faite.
---
