--- KERNEL /goedel · 2026-12-09 · Prompt Engineering ---

[Contexte]
Séance AK close (73 % de contexte ; 3,01 $ + 0,55 $ d'agents `-p`). Type : Exécution. Tour 1 du SaaS v1, partie B (étapes 9 et 10) faite sur le projet « livre PDF en livre audio », dans `seances/AJ-tour-1-etapes-1-a-8/projet/` (sans git). Étape 9 : bouton contourné (accord donné par Claude sur mandat). Étape 10 : 8 verrous sur 8, 20 cas sur 20, franchi à la lettre en local (CI jamais lancée). Liste des étapes qui coincent, `comprendre-B.md` et verdict des 2 juges dans `seances/AK-tour-1-partie-b/`.

[Décisions]
D1 : mandat de l'utilisateur. Au tour 1, Claude tranche lui-même les décisions humaines (jamais un agent `-p`) et note chaque cas dans `projet/registres/fuites.jsonl` comme « humain → Claude (mandat) ». — Raison : « On le note, donc on le sait. Mais certes, à l'avenir ce sera à moi de trancher. »
D2 : R-12 : un bouton d'étape peut être « contourné », une serrure (verrou) jamais. — Raison : conflit trouvé par 2 agents, tranché par Claude sur mandat.

[Contraintes]
C1 : avant d'écrire un résultat, lancer `python -X utf8 tests/verrous/rejouer.py` (depuis `projet/`) ; une sortie `.md` doit avoir son en-tête de linéage (id, parent, parent_hash, provenance) ; un verrou ne se contourne pas.
C2 : l'utilisateur ne lit pas les paragraphes. Il faut des réponses courtes, une image pour enfant de 5 ans, puis un encadré d'action.

[Action]
Faire passer le projet par la partie C du SaaS v1 (Chaîne de doc, étapes 11 à 18 de `seances/AG-ossature-du-systeme/2026-12-08-AG-ossature-v2.md`), dans `projet/`, en notant les étapes qui coincent.
Fait quand : le bouton 18 est franchi à la lettre ou contourné, la liste datée existe et `comprendre-C.md` est écrit.

[Ouvert]
Q1 : les règles R-01, R-02 et R-12 ont été corrigées mais jamais relues par une séance neuve. Le plafond de 12 règles a été fixé par Claude.
Q2 : pas de git dans `projet/`, donc ni CI, ni branche, ni PR. La serrure du budget ne compte pas le coût des séances Claude.
Q3 : ledger AK : 73 % (KR-MISS), violations non évaluées.
---
