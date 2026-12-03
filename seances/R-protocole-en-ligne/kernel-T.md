--- KERNEL /goedel · 2026-12-03 · Prompt Engineering ---

[Contexte]
Séance S close (Exécution), cycles 4 et 5 atteints (`seances/R-protocole-en-ligne/cycle-4/` et `cycle-5/but.md`). Site https://prompt-engineering-peach.vercel.app/ (repo public `tactacboomboom/prompt-engineering`, redéployé à chaque push) : `site/index.html` = page cadre, barre d'onglets fixe + cadre qui affiche `/site/vN/index.html` ; onglets « 1 Vierge » (page du cycle 3) et « 2 Belle » (cycle 4). `vercel.json` réécrit `/` vers `/site/index.html`. Horizon : `seances/R-protocole-en-ligne/horizon.md`.

[Décisions]
D1 : méthode en cycles — l'utilisateur donne un petit but, l'IA fait toutes les étapes et range `cycle-N/but.md` (but, succès, résultat) — Raison : avancer et toucher le réel.
D2 : chaque réponse commence par « 🎯 but du cycle en 5 mots » — Raison : savoir le but sans lire le reste.
D3 : site versionné — chaque avancée = un nouveau dossier `site/vN/` figé et un lien `<a href="#vN">` dans la barre de `site/index.html` ; les anciennes versions ne sont jamais modifiées ; le site s'ouvre sur la dernière — Raison : l'utilisateur veut garder la page vierge et voir l'évolution.
D4 : sous-buts restants de l'horizon v2 (2. heuristiques du rapport ; 3. connaissances des conversations ; 4. les 22 règles IA) en mode courant : l'IA remplit, l'utilisateur vérifie — Raison : Q1 tranchée par l'utilisateur.

[Contraintes]
C1 : page publique, rien de privé ; contrôle des fuites avant chaque push. « Fini » = vérifié en ligne par `curl` ; la première lecture après un push peut renvoyer l'ancienne page (cache) : relire avant de conclure. Les clics (onglets) se vérifient par l'utilisateur dans le navigateur.

[Action]
Ouvrir le cycle 6 « heuristiques du rapport ajoutées » : demander confirmation que le rapport est `seances/Q-revue-de-la-seance-o/etape7-executer/revue-O.md` (partie 6, PH-1 à PH-55, non validées), puis faire valider ce but : onglet « 3 Heuristiques » = copie de v2 + sous chaque étape un bloc dépliable « Heuristiques (non validées) » (titre et texte copiés), PH sans étape dans « Règles communes » en bas, script qui vérifie les 55 PH une fois chacune au texte exact, v1 et v2 intactes.

[Ouvert]
Q1 : la séance S n'a pas de dossier propre ; ses cycles sont dans le dossier de R. Continuer ainsi ou ouvrir un dossier par séance ?
Q2 : passe heuristiques jamais faite (R et S) ; aucun juge neuf sur la page avant de la montrer à d'autres.
---
