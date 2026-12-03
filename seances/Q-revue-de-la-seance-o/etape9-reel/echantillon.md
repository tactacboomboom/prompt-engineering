## E1
Élément : | Ouverture (daily) 07:56:43 → 08:42:01 | R 0,30 $ | R 420 963 (18 / 384 085 /
Verdict : exact
Détail : tokens, contexte, durées, messages, erreurs et fuites recalculés depuis usage.csv, transcript.md et la partie 3 ; coût retrouvé avec la méthode 1.3 (0,30 $).

## E2
Élément : | Étape 5 10:43:15 → 10:49:27 | R 0,60 $, dont agent 0,19 $ | R 1 357 427 (28
Verdict : exact
Détail : valeurs recalculées ou retrouvées dans usage.csv, agents.csv, transcript.md, contrat-O.md, etape5-cas-limites.md et la partie 3.

## E3
Élément : | Clôture 15:22:19 → 16:21:51 | R 1,23 $, dont agent 0,45 $ | R 2 872 661 (44 /
Verdict : exact
Détail : valeurs recalculées ou retrouvées dans usage.csv, agents.csv, transcript.md, verif-cloture-2026-12-02.md et la partie 3.

## E4
Élément : | I30 | « IA » | Clôture faite par l'IA (commit, ledger, kernel P) sans demande
Verdict : exact
Détail : règles citées, horodatages, commit `e1027cd` et citations retrouvés ; le message de 15:22:00 ne demande pas de clôture.

## E5
Élément : | S46 | « script » | Commande en ligne de 1847 caractères au lieu d'un script e
Verdict : faux
Détail : longueur trouvée : 1833 caractères, et non 1847 (transcript.md, 14:03:19 : 400 caractères affichés + 1433 masqués). L'écart de 14 correspond à la longueur du marqueur « […+1433 car.] » et de son espace, comptés comme du texte. Cette longueur est celle de toute l'entrée de l'outil (commande, description et enveloppe JSON).

## E6
Élément : | S42 | « script » | Commande en ligne de 617 caractères au lieu d'un script en
Verdict : faux
Détail : longueur trouvée : 604 caractères, et non 617 (transcript.md, 11:13:17 : 400 caractères affichés + 204 masqués). L'écart de 13 correspond au marqueur « […+204 car.] » et à son espace, comptés comme du texte.

## E7
Élément : ### PH-41. Estimation d'un agent avec coût fixe mesuré
Verdict : exact
Détail : I49 (90 428 tokens pour 40 000 à 70 000, vu à l'étape 1) et I50 (538 021 pour 380 000 à 430 000, vu à l'étape 8) sont confirmées par contrat-O.md ; le changement s'appuie sur ces dépassements d'estimation.

## E8
Élément : ### PH-8. Champs obligatoires du brief
Verdict : exact
Détail : I10a à I10h (aucun des 8 briefs ne contient « branche »), S100 (pas d'exemple) et S102 (pas de section « Permis ») sont confirmées par fichiers-O ; toutes « non vu » ; le changement s'appuie sur elles.

## E9
Élément : ### PH-23. Un worktree par agent simultané
Verdict : exact
Détail : I21a, I21b, S8 et S16 sont confirmées par agents.csv et transcript.md (agents simultanés, aucun worktree) ; toutes « non vu » ; le changement s'appuie sur elles.

Total : 7 exacts, 2 faux, 0 invérifiables.
