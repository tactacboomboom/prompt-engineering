# Séance AP : tour 1, partie E (étapes 28 à 30)

- Date : 2026-12-10 · début 14:26 (fourni par l'utilisateur) · type : Exécution
- Kernel : `seances/AO-partie-d-etapes-24-a-27/kernel-AP.md`
- But : faire passer le projet « livre PDF en livre audio » (`projet-livre-audio/`, dépôt public `tactacboomboom/projet-livre-audio`) par les étapes 28 à 30 du SaaS v1 (ossature v2, lignes 366 à 405), un commit par étape, en notant les étapes qui coincent.
- Fait quand : bouton 30 franchi à la lettre ou contourné, et les commits sur GitHub.

## Hors projet : skill /debut-session
À la demande de l'utilisateur, le brief d'ouverture passe en tableau (10 rubriques, carrés de couleur, encadré d'action) dans `~/.claude/skills/debut-session/SKILL.md` (hors git ; ancienne version gardée dans le dossier temporaire de la séance). Contrôle : un script squelette (12 sur 12) rejoué par une session -p haiku, un juge -p sonnet (5 remarques : 3 corrigées, 2 gardées car venues des règles de l'utilisateur que le juge ne connaissait pas). 0,06 $.

## Sorties (dans `projet-livre-audio/`)
| étape | sortie | bouton |
|---|---|---|
| 28 Capacité, vélocité, budget | `scripts/velocite.py` (6 règles, 7 cas piégés), `sprints/S-01/capacite.json`, `registres/velocite.jsonl` (vide), `ci/velocite.yml` | contourné : capacité déclarée, charge d'essai T-001, T-002, T-003 (6 sur 12) choisie sur mandat ; recalcul en local seulement (CI inactive) |
| 29 Sprint Planning, pourquoi et quoi | `sprints/S-01/sprint-backlog.md` (SG-01, 3 tickets, 11 au 16/12, 0,72 $), `scripts/planning.py` (7 cas piégés), branche `sprint/S-01`, tag `S-01-debut` | franchi par script ; SG-01 fixé par Claude sur mandat |
| 30 Découpe en tickets du jour | `tickets/T-00x-n.md` (9), `scripts/decoupe.py` (8 règles, 9 cas piégés) | contourné : partage de `outil/cli.py` entre 3 tickets du jour exécutés l'un après l'autre, accepté par l'utilisateur (« faut juste le tracer ») ; lecture du plan par l'utilisateur : plan présenté, lecture non confirmée |

Commits : `f98c427` (28, sur main), `0bcf14c` (29), `cb71f57` (30), `e8bd950` (30, décision tracée), sur `sprint/S-01`. Vérifié sur un clone neuf depuis GitHub (tous les contrôles et tous les pièges).
Outils de séance ici : `juges_ap.py`, `decoupe_ap.py` ; sorties brutes dans `juges/` et `agents/`.

## Contrôle (règle D2)
- Juges des étapes 28 et 29, tour 1 (opus, sonnet, 0,23 $) : 2 défauts vus par les deux, corrigés : coût projeté jusqu'à PG-001 vide ; « on le sait 5 jours avant » faux (le sprint finit le jour de l'échéance).
- Tour 2 (0,22 $) : aucun défaut vu par les deux : arrêt. Défauts vus par un seul juge, au registre des fuites.
- Étape 30 : agent découpeur opus (0,13 $) ; juge aveugle sonnet (0,06 $ puis 0,05 $) : 7 sur 9 puis 9 sur 9 jugeables le jour même.
- Coût agents du projet : 0,69 $ (annoncé : environ 0,70 $). Total du projet : 6,72 $ sur 10 $.

## Étapes qui coincent (2026-12-10)
1. **28, la dépense bouge** : chaque appel d'agent change la dépense, donc `capacite.json` ne se recalculait plus. Dépense figée au planning ; correction entrée dans le commit de l'étape 29.
2. **28, coût projeté** : sans point Done, aucun coût par point mesuré ; écrit comme hypothèse, avec le plafond qui tient le budget (0,1206 $ par point).
3. **28, CI** : `ci/velocite.yml` écrit, mais `ci/` n'est pas `.github/workflows/` (déjà vu en AO).
4. **30, périmètres disjoints impossibles** : les 3 parents autorisent `outil/cli.py`. Vu par l'agent, pas par le script. Partage déclaré et séquentiel, accepté par l'utilisateur.
5. **30, couverture** : le script disait OUI avec 7 tickets alors que le branchement manquait ; il voit des numéros de critères, pas la faisabilité.
6. **30, numéros de critères** : C1… n'existent que dans l'entrée de l'agent ; le juge aveugle l'a vu.
7. **Erreur de ma part** : premier piège de couverture faible (un ticket redondant supprimé ne crée pas de trou).
8. **Erreur de ma part** : coût des agents annoncé 0,93 $ dans la conversation, réel 0,69 $.

## Questions ouvertes
- 33 points pour 12 de capacité : la date du 16/12 ne tiendra pas ; à trancher par l'utilisateur (arrêt au 2026-12-20 selon le contrat).
- La CI ne tourne pas (`ci/` → `.github/workflows/`).
- Lecture du plan de l'étape 30 par l'utilisateur non confirmée.
