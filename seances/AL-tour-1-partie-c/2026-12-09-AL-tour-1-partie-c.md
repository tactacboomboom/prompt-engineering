# Séance AL — tour 1 : le projet « livre audio » dans la partie C du SaaS v1 (2026-12-09)

Kernel d'entrée : `seances/AK-tour-1-partie-b/kernel-AL.md`. Début : 15:12 (donné par l'utilisateur).
Go de l'utilisateur : « Vasy on va bosser un peu je choisi B histoire que je me situe quand-même car cette partie C va être importante pour la suite ».

## Micro but (repris du kernel, [Action])
Faire passer le projet par la partie C du SaaS v1 (Chaîne de doc, étapes 11 à 18 de `seances/AG-ossature-du-systeme/2026-12-08-AG-ossature-v2.md`), dans `projet/`, en notant les étapes qui coincent.
Fait quand : le bouton 18 est franchi à la lettre ou contourné, la liste datée existe et `comprendre-C.md` est écrit.

## DoD
1. Les étapes 11 à 18 ont chacune leur sortie dans `projet/`, ou la raison écrite de leur blocage.
2. Étape 11 : l'utilisateur répond lui-même (choix B) ; ses réponses sont gardées brutes (diff vide avec la saisie).
3. Chaque agent part d'un contrat `contrats/<id>.json` accepté par V-contrat, et d'un accord de V-budget (R-05, R-06).
4. `python -X utf8 tests/verrous/rejouer.py` est relancé avant d'écrire un résultat ; chaque sortie a son linéage (R-08).
5. Étape 16 : le script de linéage est testé avec un lien cassé exprès ; étape 17 : une erreur plantée hors de la copie auditée.
6. Chaque bouton est noté « franchi à la lettre » ou « contourné » ; chaque décision humaine prise par Claude est notée « humain → Claude (mandat) ».
7. La liste datée des étapes qui coincent est en bas de ce fichier, et `comprendre-C.md` est écrit.

## Coût
Annoncé : 8 agents, environ 1,05 $, arrêt à 2,50 $. Choix B : l'interview passe par un agent par question (Sonnet, environ 0,03 $ chacune), en plus.

## Étapes qui coincent (2026-12-09)
| Étape | Ce qui coince | Type |
|---|---|---|
| 11 Interview | Bouton franchi à la lettre (minuteur écoulé à 32 min, 19 contraintes marquées). Mais le contrôle « un seul ? » dit oui aux 4 questions, et le juge neuf trouve plusieurs questions dans chacune, et une question qui souffle (INT-4). | le contrôle par script mesure un objet voisin |
| 11 Interview | L'utilisateur a répondu sur le système, pas sur le projet (INT-4), puis il a corrigé. Il faut une réponse « retirée » sans effacement : le SaaS ne le prévoit pas. | cas non prévu par l'écran |
| 11 Interview | Le minuteur compte le temps de réponse : 4 questions en 30 min. | mesure mal définie |
| 11 Interview | L'interview change l'horizon (95 % du livre lu suffit, au lieu de « chaque mot ») ; l'horizon est figé, rien ne le reprend avant l'étape 48. | boucle trop longue |
| 12 à 15 | Chaîne v1 faite sans les gabarits `references/doc-template-*` ni les tool-templates (forme inventée par Claude) : vu par l'utilisateur, pas par les contrôles. Refaite en v2 avec les gabarits. | exécutant qui simplifie la consigne |
| 12 MRD | Le gabarit MRD (« tête de chaîne, sans ⮌ ») n'a aucune case pour les exigences produit de l'horizon (M4B, chapitres, retraits) : elles ne peuvent pas descendre au PRD. Contourné par Claude sur mandat : l'horizon devient 2e parent du BRD et du PRD. | jointure horizon ↔ MRD absente de l'ossature et des gabarits |
| 13 BRD, 14 PRD, 15 SRD | Le juge par étape (« même fonction ? », « sert-il son parent ? », lead tech) n'est pas lancé à chaque étape ; regroupé à l'étape 17. | contourné |
| 14 PRD | Bouton « tu as validé » : PRD validé par Claude sur mandat ; l'utilisateur trouve les documents « illisibles, dans le sens humain du terme ». | rôle humain délégué ; présentation des docs |
| 16 Liens | Franchi à la lettre (110 nœuds, test du lien cassé vu). Mais le script ne voyait rien de la perte de la moitié de l'horizon en v1 : il prouve le squelette, pas la chair. Il a vu en revanche 3 docs modifiés hors du SaaS, cause non établie (nœuds périmés). | squelette et chair |
| 17 Audit | Contourné : erreur plantée trouvée par les 2 juges, 15/15 réponses, contamination remplie ; mais 30 citations sur 96 ne sont pas mot pour mot (préfixes « CT-14 : »). La grille juge des liens linéaires : le 2e parent (horizon) produit de fausses « digressions ». | contrôle qui ne connaît pas la jointure |
| 18 Arbitrer | Contourné : 46 alertes décidées par Claude sur mandat (24 garder, 14 corriger, 4 supprimer, 4 rien), corrections non appliquées ; échantillon : 1 lien faux sur 2 (recopie BRD-23 ← MRD-11, non vue par les juges) ; pas de git, donc ni fusion ni tag. | rôle humain délégué ; pas de git |

## Bilan face à la DoD
1. Étapes 11 à 18 : sorties présentes (`docs/interview.md`, `docs/{mrd,brd,prd,srd}/`, `registres/lineage.json`, `registres/audit-chaine.md`, `registres/decisions-chaine.md`). Tenu.
2. Réponses brutes : 7 sur 7 identiques à la saisie. Tenu.
3. Contrats : 11 contrats `contrats/C-0*.json`, V-contrat et V-budget avant chaque appel. Tenu.
4. Verrous rejoués avant chaque écriture de résultat ; linéage vert. Tenu.
5. Lien cassé exprès vu ; erreur plantée trouvée (v1 et v2). Tenu.
6. Boutons : 11 et 16 franchis à la lettre ; 12 à 15 faits (sections et liens verts, juges par étape regroupés) ; 17 et 18 contournés. 4 décisions humaines notées « humain → Claude (mandat) ». Tenu.
7. Liste ci-dessus et `comprendre-C.md`. Tenu.

## Coût réel
Agents : 3,13 $ (arrêt relevé de 2,50 à 3,50 $ par le choix A) : interview 0,20 $, chaîne v1 0,50 $, audit v1 0,56 $ (dont un juge au JSON cassé), chaîne v2 1,12 $, audit v2 0,76 $. Annoncé : 1,05 $, puis 1,80 $ pour la v2. Budget du projet : environ 3,60 $ dépensés sur 10 $.

## Après la séance (questions de l'utilisateur)
- « Donc le C n'est pas terminé ? » : C est fait (toutes les sorties existent), pas entièrement franchi (17 et 18 contournés) ; R-12 permet de continuer vers D.
- « La v2 horizon est à faire avant d'avoir fait toutes les lettres jusqu'à J ? » : non ; le retour à l'horizon est l'étape 48 (partie J). Le changer maintenant rendrait toute la chaîne périmée. Les écarts attendent au registre des fuites.

## Clôture
Status bar : « 🧠 104% (209k) ⚠  🪝 Pre0(Σ100) Post0(Σ87) Sub0(Σ3)  📚 0(Σ3)  💰 $5.86  ⏱ 2h54m · api 13m  Δ +715/-7 ». Agents `-p` : 3,13 $ en plus. Kernel suivant : `kernel-AM.md`.
