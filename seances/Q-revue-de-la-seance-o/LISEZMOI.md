# Séance Q : où lire quoi

Protocole appliqué : `../../protocole/protocole-ia.md` (v0). Pour chaque étape : **à lire** = le résultat ; preuves = comment il a été obtenu et vérifié.

## Racine
- **`but.md`** : le but (v2).
- **`contrat-Q.md`** : règles, état de chaque étape (coûts, verrous, décisions), prochaine action.
- `2026-12-03-Q-revue-de-la-seance-o.md` : journal d'ouverture de la séance.
- `scripts/` : les verrous par script (citations présentes dans le but, chaque candidat placé une fois).

## Étape 1 : faire éclater le but → `etape1-eclater/`
- **À lire** : `questions-haiku.md`, `questions-opus.md` (questions d'ambiguïté sur le but v1).
- Preuves : `brief-etape1.md`, `brief-etape1-juge.md`, `verdict-etape1-juge.md`, `cle-erreurs-semees-etape1.md`.

## Étape 2 : préciser le but → `etape2-preciser/`
- **À lire** : `etape2-reponses.md` (vos réponses aux 40 questions).
- Preuves : `questions-fusionnees.md` (68 questions), `tri.md` (CHANGE / DÉTAIL), `brief-etape2-fusion.md`, `brief-etape2-tri.md`, `brief-etape2-juge.md`, `verdict-etape2-juge.md`, `cle-erreurs-semees-etape2.md`.

## Étape 3 : nommer → `etape3-nommer/`
- **À lire** : `selection.md` (59 critères retenus, chacun avec sa citation du but).
- Preuves : `criteres-haiku.md`, `criteres-opus.md` (candidats), `brief-etape3.md`, `brief-etape3-selection.md`, `brief-etape3-juge.md`, `verdict-etape3-juge.md`, `cle-erreurs-semees-etape3.md`.

## Étape 4 : définir → `etape4-definir/`
- **À lire** : `grille.md` (59 questions oui/non, en 8 lots).
- Preuves : `brief-etape4.md`, `brief-etape4-juge.md`, `verdict-etape4-juge.md`, `cle-erreurs-semees-etape4.md`.

## Étape 5 : attaquer → `etape5-attaquer/`
- **À lire** : `cas-limites.md` (56 cas ; K2, K32, K36 écartés par le juge) et le G5 de `verdict-etape5-juge.md` (doutes communs).
- Preuves : `brief-etape5.md`, `brief-etape5-juge.md`, `cle-erreurs-semees-etape5.md`.

## Étape 6 : trancher → `etape6-trancher/`
- **À lire** : la section « Jurisprudence » de `../but.md` (11 règles) ; `doutes.md` (les 10 doutes) ; `jurisprudence.md` (règles avec désaccords tranchés).
- Grille figée : `grille-figee.md`, empreintes `empreintes.txt`.
- Preuves : `brief-etape6*.md`, `decisions-opus.md`, `decisions-sonnet.md`, `verdict-etape6-juge*.md`, `cle-erreurs-semees-etape6*.md`.
- Tranché par l'IA à la demande de l'utilisateur, pas par l'utilisateur.

## Étape 7 : exécuter → `etape7-executer/`
- **À lire** : `revue-O.md` (le livrable).
- Preuves : `brief-etape7-script.md`, `brief-etape7-producteur.md`, `detect_fuites.py`, `fuites-ia.md`. `fuites-script.md` reste hors de git (données privées).

## Étape 8 : juger → `etape8-juger/`
- **À lire** : `arbitrage-desaccords.md` (verdict final : 49 oui, 8 non).
- Preuves : `brief-etape8-juge.md`, `ajouts-orchestrateur-etape8.md`, `grille-partie1.md`, `grille-partie2.md`, `verdicts-opus.md`, `verdicts-sonnet.md`.

## Étape 9 : le réel → `etape9-reel/`
- **À lire** : `echantillon.md` (7 exacts, 2 faux).
- Preuves : `attendu-avant-tirage.md`, `tirage.md`, `brief-etape9.md`.

## Étape 10 : boucler → `etape10-boucler/`
- **À lire** : `rapport.md`.
