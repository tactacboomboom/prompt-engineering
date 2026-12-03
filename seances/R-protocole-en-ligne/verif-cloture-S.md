PASSE AVEC RÉSERVES

Vérification de la clôture de S (2026-12-03), par un vérificateur neuf, en lecture seule (seul ce fichier a été écrit).

1. Appui des phrases du kernel-T : presque toutes appuyées.
   - Contexte, D1 à D3 : commits 92ee6cf (page déplacée vers site/, vercel.json réécrit `/` vers `/site/index.html`), 7a00dd6 et 0298f19 (site/v1, site/v2, barre « 1 Vierge »/« 2 Belle », script qui ouvre sur le dernier lien), cycle-4/but.md et cycle-5/but.md (marqués « atteint »). v1 = page de 92ee6cf (cycle 3), v2 = page de 7a00dd6 (cycle 4) : diff vide.
   - C1 (cache curl) : findings.md, section « Séance S ».
   - Action : revue-O.md existe (613 lignes, partie 6 « Changements », 55 PH distincts).
   - Non appuyée ou contredite : D4 « Q1 tranchée par l'utilisateur ». findings.md dit au contraire que « oui à tout » sur Q1 « ne tranche rien : reposer la question », et aucun fichier ne montre une réponse nette. horizon.md reprend « Q1 tranchée » sans preuve.
   - Sans preuve écrite (règles plutôt que faits) : « l'utilisateur vérifie » (D4), « contrôle des fuites avant chaque push » (C1).
2. Démarrage avec le kernel-T seul : oui. Tous les chemins existent (site/index.html, site/v1, site/v2, vercel.json, horizon.md, cycle-4/5, revue-O.md). L'action est claire : confirmer que le rapport est bien revue-O.md, puis faire valider le but du cycle 6.
3. Fichiers déclarés : les 5 commits existent et touchent bien les fichiers annoncés ; main est à jour avec origin/main. horizon.md (+2 lignes), findings.md (+5) et ops-ledger.csv (+1 ligne S) sont modifiés mais pas commités ; kernel-T.md n'est pas suivi par git. Écart avec la déclaration : .gitignore, vercel.json, site/*, cycle-4/but.md et cycle-5/but.md sont annoncés « non commités », mais ils sont déjà commités (aucun changement en attente). Les 2 fichiers privés de Q sont bien ignorés (.gitignore, lignes 22-23).
4. En ligne : curl sur la racine renvoie « 1 Vierge » et « 2 Belle ».

Réserves : (a) « Q1 tranchée » (D4, horizon.md) n'est appuyé par aucun fichier et contredit findings.md ; (b) la déclaration se trompe sur l'état « non commité » de 7 fichiers ; (c) 4 fichiers de clôture restent à commiter.

Corrections (orchestrateur) : (a) réponse de l'utilisateur à Q1 (« mode courant ») écrite dans findings.md ; (b) erreur dans la consigne donnée au vérificateur, aucun fichier en cause ; (c) fichiers de clôture commités avec ce verdict.
