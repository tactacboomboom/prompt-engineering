--- KERNEL /goedel · 2026-12-04 · Prompt Engineering ---

[Contexte]
Séance V close à 53 % (KR-OK), mélange cadrage + exécution. U commitée (`1af1401`). 31 références importées dans `references/` (copie de claude-prostheses, privé). Micro but de V gravé : `micro/2026-12-04.md`. Les 7 acquis (hypothèses, dont la porte du micro but en 5 questions) : `seances/V-import-references/2026-12-04-V-import-references.md`. Ligne du ledger faite ; V non commitée.

[Décisions]
D1 : deux types de séance : cadrage (parole brute → micro but + DoD) et production (micro but + DoD → DoD remplie, oui ou non), jamais mélangés. — Raison : V a mélangé les deux et sa dérive est restée invisible (porte : 3 critères ❌).
D2 : la parole brute est découpée par l'atelier (agents vierges, fragments cités mot à mot, vérifiés par script) ; Claude présente le résultat, l'utilisateur assemble. — Raison : un découpage in-line hérite du contexte et des biais.
D3 : North Star = % de séances KR-OK, tous projets (chiffres des ledgers seulement). — Raison : mesurer hors du protocole (Goodhart).

[Contraintes]
C1 : `references/` ne se commite jamais (source privée, repo public).
C2 : la mémoire vive de l'utilisateur sature : récap en schéma tous les 3-4 échanges, acquis écrits dans un fichier.

[Action]
Commiter V (`micro/`, `seances/V-import-references/`, ledger ; sans `references/`, `revue-O.md`, `.obsidian/` ; vérifier `git diff --cached`), puis ouvrir la séance W (cadrage) : demander la parole brute de l'utilisateur, écrire la DoD dans le fichier de W, lancer l'atelier `../atelier/atelier.py`, avec un contrat sur le modèle de `seances/U-architecture-des-buts/contrat/` (≈ 5 agents, ≈ 0,50–1 $, arrêt à 2 juges ACCEPTE).

[Ouvert]
Q1 : `references/` au `.gitignore` ?
Q2 : les epics E1…E7 ont été découpés in-line (contaminés) : à refaire par le protocole.
Q3 : passe heuristiques non faite ; C1/C2 de U pas encore dans `findings.md` ; commits non poussés.
---
