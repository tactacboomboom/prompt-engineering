# Séance AK — tour 1 : le projet « livre audio » dans la partie B du SaaS v1 (2026-12-09)

Kernel d'entrée : `seances/AJ-tour-1-etapes-1-a-8/kernel-AK.md`. Go de l'utilisateur : « On fait passer l'étape B ? » (2026-12-09).
Début : à fournir.

## Micro but (repris du kernel, [Action])
Faire passer le projet par la partie B du SaaS v1 (Protocole IA, étapes 9 et 10 de `seances/AG-ossature-du-systeme/2026-12-08-AG-ossature-v2.md`), dans le même dossier `seances/AJ-tour-1-etapes-1-a-8/projet/`, en notant les étapes qui coincent.
Fait quand : le bouton de l'étape 10 est franchi à la lettre ou contourné, la liste datée existe et `comprendre-B.md` est écrit.

## DoD
1. Les étapes 9 et 10 ont chacune leur sortie dans `projet/`, ou la raison écrite de leur blocage.
2. Chaque règle du protocole cite son origine (horizon, contrat, étape du SaaS, finding) : aucune exigence inventée.
3. Les contradictions sont cherchées par une séance neuve (`claude -p`, isolée, hors des projets), comme le demande le contrôle de l'étape 9.
4. Chaque verrou de l'étape 10 est rejoué : refus sur son cas piégé, accord sur son cas sain, preuve dans `registres/preuve-verrous.json`.
5. Chaque bouton est noté « franchi à la lettre » ou « contourné ».
6. La liste datée des étapes qui coincent est en bas de ce fichier, et `comprendre-B.md` est écrit.

## Coût
Agents : 2 agents pour chercher les contradictions, environ 0,20 $, arrêt à 1 $ ; accepté (« Go ! »). Réel : 0,08 $ (contra-opus 0,06 $, contra-sonnet 0,02 $).

## Mandat de l'utilisateur (étape 9)
« je te donne mandat pour trancher à ma place par toi-même mais pas un autre agent -p […] On le note, donc on le sait. Mais certes, à l'avenir ce sera à moi de trancher. »
3 violations notées dans `projet/registres/fuites.jsonl` (règles écrites, plafond, contradictions tranchées et protocole accepté par Claude).

## Étapes qui coincent (2026-12-09)
| Étape | Ce qui coince | Type |
|---|---|---|
| 9 Protocole | Étape 👤 faite par Claude : règles, plafond (« ton plafond ») et accord. Bouton « tu as approuvé » pas franchi à la lettre. | rôle humain délégué (mandat) |
| 9 Protocole | Les 2 séances neuves trouvent 3 conflits réels, dont un dans la méthode du tour : « contourné » (R-12) annulait toutes les serrures. Le script de mots communs (12 puis 16 paires) n'en voyait aucun en propre. | le contrôle par script mesure un objet voisin |
| 9 Protocole | Le contrat-type disait « tous les champs non vides » et « outils vide = aucun outil » : contradiction interne, vue en écrivant le verrou, pas par les juges (ils ne lisaient que les règles). | contrôle qui ne lit pas tout |
| 9 → 10 | « Commit sans ticket » (écran 10) contredit les commits demandés aux étapes 3 à 10, avant que les tickets existent (étape 23). R-09 admet « Etape: n ». | ordre des étapes |
| 10 Verrous | V-lineage, posé à l'étape 10, refuse 5 sorties de la partie A (en-têtes absents). Rattrapage : en-têtes et graphe complétés. Un verrou posé après les fichiers qu'il garde ne garde pas le passé. | ordre des étapes |
| 10 Verrous | Hooks Claude prouvés en simulant leur entrée (JSON sur l'entrée standard), hook git par `sh` sur un message, CI écrite mais jamais lancée : pas de git, donc ni branche, ni PR, ni commit. | condition simulée |
| 10 Verrous | V-budget ne compte que le registre des agents (0,49 $), pas les sessions Claude (environ 3 $ par séance) : le verrou de « 10 $ » mesure un objet voisin. | contrôle qui mesure un objet voisin |
| 10 Verrous | V-perimetre refuse toute écriture sans contrat actif, y compris celle de la séance qui pilote : dans un vrai dépôt, il bloquerait l'orchestrateur. | règle trop large, non tranchée |
| 10 Verrous | Le hook ne voit que les outils d'écriture : une écriture par Bash passe ; seul l'audit d'empreintes la voit après coup (cas testé). Fuite prévue par l'étape. | contournement connu |

**Faite ou franchie ?** Les étapes 9 et 10 sont *faites*. Bouton 9 *contourné* (accord donné par Claude sur mandat). Bouton 10 *franchi à la lettre* : 8 verrous sur 8 refusent leur cas piégé et acceptent leur cas sain (20 cas sur 20), aucune règle « jamais » sans verrou (`projet/registres/preuve-verrous.json`). Le test lui-même a été testé : 2 verrous cassés exprès dans une copie → bouton NON. La partie « Repo » des deux étapes (branche, PR, commit) n'est pas faite.

## DoD
1. Oui : sorties dans `projet/` (`CLAUDE.md`, `protocole/`, `docs/protocole.md`, `scripts/verrous/`, `.claude/settings.json`, `.githooks/commit-msg`, `ci/verrous.yml`, `tests/verrous/rejouer.py`, `registres/preuve-verrous.json`).
2. Oui : colonne « origine » remplie pour les 12 règles (contrôle du script).
3. Oui : 2 séances `claude -p` isolées (`ateliers/AK-tour1`, hors des projets), sans outils, avec les seules règles.
4. Oui : 20 cas sur 20, preuve écrite.
5. Oui : ci-dessus.
6. Oui : cette liste ; `comprendre-B.md`.
