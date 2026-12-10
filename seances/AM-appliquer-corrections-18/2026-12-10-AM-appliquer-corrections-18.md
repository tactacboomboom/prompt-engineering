# Séance AM — appliquer les corrections de l'étape 18

Date : 2026-12-10 · Type : Exécution · Objectif : appliquer les 18 corrections de `projet/registres/decisions-chaine.md` avant la partie D (Q1 du kernel AM).

Choix de l'utilisateur au daily : corriger d'abord, partie D ensuite.

## Résultat
- MRD, BRD, PRD, SRD corrigés ; empreintes refaites dans l'ordre ; verrous 8/8, linéage OUI (110 nœuds, 0 périmé).
- Détail et changements de décision : section « Application (séance AM) » de `decisions-chaine.md`.
- 2 lignes au registre des fuites (décisions changées ; aucun juge neuf).

## Ouvert
- La justesse des corrections n'est pas jugée (le linéage prouve le squelette, pas la chair).
- Suite : partie D (étapes 19 à 23 d'abord, puis 24 à 27).

## Contrôles (demandés par l'utilisateur)
- Squelette (`controle_am.py`, sans modèle) : 18/21 au 1er passage. Échecs : verrou V-registres cassé par 2 lignes LF ajoutées dans un registre CRLF (corrigé : fins de ligne seules) ; 4 décisions de l'interview non nommées dans l'application (corrigé) ; fenêtre trop étroite du contrôle du code 50 (faute du script). Puis 21/21.
- Chair : 2 juges `claude -p` isolés, sans outils (opus 0,38 $, sonnet 0,17 $ ; total 0,55 $). Sorties : `juge-opus.json`, `juge-sonnet.json`. Toutes les citations retrouvées mot pour mot.
  - Accord des 2 : 11 corrigés (dont F-4, S-4, S-9), 7 reclassements justifiés, O-3 partiel (BRD-4 ne parle pas de routine).
  - Défauts vus par les 2 : O-3 et Hors V1 du PRD sans vrai parent ; S-9 compte en phrases, F-5 en texte.
  - Vus par un seul : S-4 marquée « sourcée » avec un moyen supposé (opus) ; « se verra à l'écoute » non garanti (sonnet) ; nuance de MRD-1 non propagée à BRD-1 (sonnet) ; BRD-23 de l'échantillon non traité (sonnet) ; bilan des décisions non mis à jour, code 40 sans « verdict non », outils de S-21 sans parent (opus).

## Tour 2 (règle d'arrêt : aucun défaut créé, vu par l'un des 2 juges)
- Corrigés : S-9 compte en mots, jugement de F-5 laissé à l'écoute (S-18 et jointure alignés) ; S-4 marquée « supposée », détection limitée au chapitre 1 et aux 3 extraits.
- O-3 et Hors V1 du PRD (routine) : registre des fuites, défaut de structure (les listes Hors V1 n'ont pas d'identifiant).
- Juges `controle_am2.py` (lignes changées seulement) : 3/3 réglés pour les 2, 0 nouveau défaut → arrêt. Coût 0,11 $ (opus 0,07, sonnet 0,03). Agents AM au total : 0,66 $.
- Laissés au registre, sans nouvelle boucle : défauts vus par un seul juge au tour 1 (BRD-1 sans nuance de MRD-1, BRD-23, bilan des décisions, code 40, outils de S-21).

## Clôture
- Status bar : 71 % de contexte, 2,79 $ de session, 2 h 33, +228 lignes ; agents `-p` 0,66 $ en plus (tour 1 : 0,55 $ ; tour 2 : 0,11 $). Annoncé : environ 0,70 $.
- Fichiers : `comprendre-AM.md`, `kernel-AN.md`, findings (séance AM), ligne du ledger.
- But suivant : partie D, étapes 19 à 23 (voir kernel AN).
