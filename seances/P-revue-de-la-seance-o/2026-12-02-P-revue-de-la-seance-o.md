--- KERNEL /goedel · 2026-12-02 · prompt-engineering ---

[Contexte]
Projet : extraire de conversations privées une méthode qui mécanise une intention humaine. Séance O finie : premier tour du protocole IA (étapes 0 à 9) appliqué en bootstrap au but « blocs Q/R » ; 6 sommaires écrits dans le vault. Étape 10 non faite, par décision de l'utilisateur (parenthèse, sommaires lus par l'IA).

[Décisions]
D1 : pas de nouveau cycle sur les sommaires. Raison : « On a pas besoin que les sommaires ainsi créé soient parfait. »
D2 : sur un autre projet, l'étape 10 devient un « refinement » qui relance le protocole. Raison : constat de l'utilisateur.
D3 : la status bar mesure, elle ne déclenche pas la clôture ; l'utilisateur décide. Raison : sa demande (mémoire).

[Contraintes]
C1 : repo public : noms de conversations et verdicts des juges hors `seances/`.
C2 : noms et questions en clair dans le chat ; une question à la fois.

[Fichiers à charger]
`seances/O-lire-le-protocole/contrat-O.md` (état, coûts, status bars, citations), `seances/O-lire-le-protocole/etape6-decisions.md`, `seances/O-lire-le-protocole/grille-figee.md`, `findings.md` (section O), `seances/P-revue-de-la-seance-o/a-analyser.md`.

[Action]
Demander à l'utilisateur la forme de la revue de la séance O (durées et coûts par étape et par catégorie, écarts au protocole, leçons), puis la faire.

[Ouvert]
Q1 : durées par étape : relevés seulement à partir de l'étape 4 ; une durée a reculé (3h48m puis 3h11m).
Q2 : corrections du protocole : 6e moment caché (étape 8), part humaine de l'étape 9 sautée en partie, `but.md` figé ou non.
Q3 : `.obsidian/graph.json` et `.obsidian/app.json` non commités.
Q4 : historique git public : noms de conversations depuis `647a501` (étape 0), pas seulement `513978a` ; la décision « b » ne portait que sur `513978a`.
Q5 : isoler les agents fan-out : travailler dans un dossier vierge (sans CLAUDE.md ni autre contexte), puis déposer la sortie au bon endroit. Challenger l'idée, avec de l'altérité par fan-out. Autre sujet : l'étape 5 a déplu à l'utilisateur (il a délégué les « oui » au lieu de challenger). Doute de l'utilisateur : maintenant, ou après plusieurs cycles du protocole ? Texte exact : `seances/P-revue-de-la-seance-o/a-analyser.md`.

[Mesure]
Dernière status bar de O : « 🧠 119% (238k) ⚠ … 💰 $17.54  ⏱ 8h25m · api 45m  Δ +1714/-4 ».
Après compactage automatique (seuil vers 115-120 %) : « 🧠 32% (65k)  🪝 Pre8(Σ195) Post8(Σ314) Sub0(Σ27)  📚 0(Σ6)  💰 $18.01  ⏱ 9h49m · api 46m  Δ +1744/-5 ». Coût du résumé ≈ 0,47 $.
---
