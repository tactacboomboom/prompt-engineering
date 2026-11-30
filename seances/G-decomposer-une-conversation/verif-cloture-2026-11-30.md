# Vérification à l'aveugle de la clôture de G (2026-11-30)

**Verdict : PASSE AVEC RÉSERVES**

## 1. Appui des phrases du kernel H
- Appuyé : contexte (2 concepts créés, 6 enrichis), D1, D3, C1, C2 (88 %, refus de status bar, lecture en diagonale), Action, Q1, Q3, Q4 (4 commits non poussés, `CLAUDE.md` et `README.md` inchangés).
- Non appuyé : D2, « accord de l'utilisateur en G » sur un concept hors du but. Ni le bilan ni `findings.md` n'en parlent ; le bilan dit seulement « fais 1 et 2 ».
- Q3 évoque l'étape suivante de la chaîne ; `but.md` l'exclut tant que la précédente n'a pas passé son essai (Q1 : aucun essai).
- Q2 vient du kernel d'entrée (Q1), à peine repris dans le bilan.

## 2. Démarrage de H
- Oui avec le kernel seul, 279 mots (`wc -w`), < 300. Il faut d'abord que l'utilisateur dépose le fichier.

## 3. Fichiers déclarés
- `data/ops-ledger.csv` (+1 ligne) et `findings.md` (+5 lignes) : diff conforme. `bilan-G.md`, `contrat-G.md`, kernel H : non suivis, modifiés à 18:03 ; l'encadré de `contrat-G.md` n'est donc pas vérifiable par diff.
- Vault : `raw.md` (17:29), quatre N (17:49 à 18:01), 8 concepts et `tags.md` (18:01) datent bien de la séance.
- Hors liste, anciens et non liés : `graph.json` (16:15), `but.md`, `contrat-A.md`, `contrat-D.md` (non commités avant G). `workspace.json` à 18:01 : état Obsidian, hors git.

## 4. Affirmations du bilan
- Critère 2 : vrai, par taille non nulle (le contenu de `raw.md` n'a pas été lu). Critère 3 : INBOX vide, vrai. Critère 4 : « déduit » présent dans N1 à N4, section « Auteurs incertains » présente. Critère 6 : quatre fichiers suivis dans le vault, aucun hors `.obsidian/`.
- 4 dossiers de conversation, 16 concepts (contrat : 14, +2) : vrai. Chacun contient au moins un renvoi de source (grep large, pas une vérification de fond).
- Critères 1 et 5 : non vérifiables sans lire `raw.md`.

## 5. Privé
- Aucun nom de dossier, sujet de conversation ni secret dans les cinq fichiers, par lecture intégrale de `bilan-G.md`, `contrat-G.md` et kernel H et du diff des deux autres, et recherche de mots.

## Corrigé après ce verdict
- D2 et Q3 du kernel, critère 7 du bilan. Corrections non revues par le vérificateur.
