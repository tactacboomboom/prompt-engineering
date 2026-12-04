--- KERNEL /goedel · 2026-12-04 · Prompt Engineering ---

[Contexte]
Séance U close à 72 % (Exécution). Architecture des buts produite avec `../atelier/atelier.py` en 3 passes (5 + 3 + 3 agents, 6 juges, les 2 derniers : ACCEPTE). Coût des agents ≈ 2,72 $, plus 3,03 $ de session orchestrateur. Livrable : `seances/U-architecture-des-buts/architecture-buts.md`. Rejouable : `contrat/`, `contrat2/`, `contrat3/` (contrat, formats, consignes, `generer_briefs.py`), sorties dans `sorties/`. Rien de commité.

[Décisions]
D1 : le but n'est jamais réécrit. `horizon/AAAA-MM-JJ.md` = attracteur global, 100 % mots de l'utilisateur ; `micro/AAAA-MM-JJ.md` = but du jour, un par jour de travail ; le fichier daté le plus récent fait foi. — Raison : but pur + versionnage par nom daté.
D2 : sommaire = emplacement hors des fichiers de but, rempli plus tard (finale tranchée par l'utilisateur : b).
D3 : une correction de juge s'applique seulement si les 2 juges la demandent (E15 « index » non appliqué). — Raison : C2 de T.

[Contraintes]
C1 : atelier : `Write(sortie/**)` seul est refusé par Claude Code ; il faut `Edit(sortie/**)`. Les fichiers externes passent par les briefs générés par script. — Source : premier lancement de U à vide (0,14 $).
C2 : DoD écrite dans le fichier de séance avant les agents, avec le critère d'arrêt (ex. « 2 juges ACCEPTE »). — Source : DoD restée dans le chat, 2 passes ajoutées hors DoD.

[Action]
Commiter la séance U (vérifier `git diff --cached`), puis demander à l'utilisateur son but du jour et le graver tel quel dans `micro/2026-MM-JJ.md`.

[Ouvert]
Q1 : KR-MISS (72 %) : clôturer plus tôt.
Q2 : C1 et C2 à noter dans `findings.md` (accord de l'utilisateur requis) ; issue à ouvrir sur `tactacboomboom/atelier` : refuser Write sans Edit, tester le chemin nominal avec le vrai claude.
Q3 : 2 commits non poussés (4ae40d2, 88ccaab) ; `revue-O.md` et `.obsidian/` hors commit.
Q4 : passe heuristiques non faite ; protocole IA v1 non rédigé ; projet `atelier` absent du tableau master.
---
