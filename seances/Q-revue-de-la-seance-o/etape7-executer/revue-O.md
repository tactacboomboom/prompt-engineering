# Revue de la séance O (2026-12-02)

Objet : bilan de toute la séance O, premier tour du protocole IA v0 (`bac-0/protocole-ia.md`), appliqué au but `but-QR.md`. Période revue : du premier événement de la session, « Daily » à 07:56:43.767 (chargement initial compris : 45 746 tokens de contexte au premier appel, 07:56:47), jusqu'à la commande /clear de 16:50:07.714 (`log-apres-clear/transcript.md`), qui sert de borne. Les constats, l'évaluation et les corrections sont donnés sans limite de nombre. La rédaction de la V1 du protocole vient après ce bilan : ce document n'en contient pas. Heures en UTC.

## 1. Métriques

### 1.1 Sources

| Source | Donnée tirée, exemple |
|---|---|
| `fichiers-O/contrat-O.md` [C] | L16 : étape 1, « Coût : 45 980 + 44 448 = 90 428 tokens, pour 40 000 à 70 000 annoncés » ; status bars relevées par l'utilisateur, par ex. L21 « 🧠 71% (141k) … 💰 $5.32 ⏱ 3h33m » |
| Logs JSON de la session : `log/cout-session.json` [J] | `totalCostUSD` 18,14 $ ; `totalDuration` 32 007 144 ms (8 h 53 min 27 s) ; `totalAPIDuration` 2 799 434 ms (46 min 39 s) ; `startTime` 07:56:40.577 |
| Logs JSON de la session : `log/transcript.md`, extrait du `.jsonl` 4fc8c1a9… [T] | 2 249 lignes horodatées ; 53 messages de l'utilisateur, 79 de l'IA, 37 automatiques |
| `log/usage.csv` [U] | 192 appels de la session principale ; maximum de `contexte_entree` 237 943 à 15:26:52 |
| `log/agents.csv` [A] | 21 agents ; par ex. « Étape 1, agent Haiku », 8 + 110 164 + 45 834 + 7 464 tokens |
| `log-apres-clear/cout-session.json` | `totalCostUSD` 0, `totalDuration` 1 708 ms : rien après le /clear |
| Relevés de l'utilisateur [SB] | status bars collées dans le chat, par ex. [15:22:00] « 💰 $15.98 ⏱ 7h18m » |

### 1.2 Tableau

P = prévu, R = réel, É = écart (R − P). La première ligne donne la norme du protocole pour chaque mesure ; une case de ligne d'étape vide signifie qu'il n'y a pas de donnée. Tokens = entrée + cache lu + cache écrit + sortie, session principale [U] et agents [A] lancés dans l'étape. Contexte = maximum de `contexte_entree` [U], en % de 200 000. Temps déduits des horodatages [T] (méthode en 1.3). Messages = utilisateur / IA / automatiques [T]. Erreurs : outil = résultats en échec (`Exit code` non nul, `Traceback`) [T] ; script = fausses alertes d'un script de contrôle [T] ; fuites = écarts de la partie 3 dont c'est la cause première (dont « non vu »).

| Étape (bornes) | Coût en argent | Tokens | Contexte | Temps d'horloge | Temps de calcul de l'IA | Temps de l'utilisateur | Qualité | Itérations | Messages U / IA / auto | Erreurs |
|---|---|---|---|---|---|---|---|---|---|---|
| **Norme du protocole (P)** | aucune norme : É non calculable | aucune norme ; étapes à agents : estimation de séance [C], en `subagent_tokens` | aucun seuil chiffré (P3 « trop rempli ») ; seuil de séance 70 % = 140 000 (kernel C2) | aucune norme : É non calculable | aucune norme : É non calculable | aucune norme : É non calculable | citations présentes à 100 % (étapes 1, 3, 8) ; étape 4 : 0 défaut de forme, 0 écart de correspondance, 0 contradiction avec CLAUDE.md (P7) ; étape 9 : chaque élément tiré vérifié | 1 passe par étape ; étape 10 : la boucle repart (1) | U ≥ 1 aux étapes 0, 2, 6, 9, 10 ; étape 3 : noms contestés seuls ; étape 8 : désaccords seuls ; 0 ailleurs. IA : aucune norme | scripts : 0 (« ils ne se trompent pas ») ; fuites : aucune norme chiffrée (« zéro fuite est impossible ») |
| Ouverture (daily) 07:56:43 → 08:42:01 | R 0,30 $ | R 420 963 (18 / 384 085 / 33 272 / 3 588) | R 59 451 (29,7 %) ; É −80 549 | R 45 min 18 s | R 57 s | R 44 min 21 s | | | R 2 / 3 / 0 | outil 0 ; script 0 ; fuites 4 (3 non vues) |
| Étape 0 08:42:01 → 09:20:03 | R 0,24 $ | R 421 665 (16 / 403 772 / 12 969 / 4 908) | R 74 235 (37,1 %) ; É −65 765 | R 38 min 2 s | R 1 min 1 s | R 37 min 1 s | P empreinte du but stable ; R stable (`53df4c3dc19a4839` à 09:16:28 et 09:21:25) ; É 0 | P 1 ; R 1 (écriture 09:16:15) ; É 0 | P U ≥ 1 ; R 2 / 2 / 0 ; É 0 | outil 0 ; script 0 ; fuites 7 (3 non vues) |
| Étape 1 09:20:03 → 09:25:27 | R 0,67 $, dont agents 0,30 $ ; annoncé en séance 0,5 à 1 $ ; É −0,20 $ sous le bas | R 1 155 546 (44 / 1 028 089 / 106 929 / 20 484), dont agents 410 717 ; [C] P 40 000 à 70 000, R 90 428, É +20 428 (×1,29) | R 91 007 (45,5 %) ; É −48 993 | R 5 min 25 s | R 2 min 11 s (agents : 1 min 31 s cumulées [A]) | R 3 min 14 s | P 100 % ; R 36/36 citations [T 09:21:25] ; É 0 | P 1 ; R 1 ; É 0 | P U 0 ; R 1 / 3 / 5 ; É +1 | outil 0 ; script 0 ; fuites 8 (5 non vues) |
| Étape 2 09:25:27 → 09:51:50 | R 1,21 $ | R 3 573 162 (108 / 3 548 334 / 11 488 / 13 232) | R 106 351 (53,2 %) ; É −33 649 | R 26 min 22 s | R 2 min 53 s | R 23 min 30 s | P 30 réponses (« Vous répondez aux questions ») ; R 16 sur 30 [C L17] ; É −14 | P 1 ; R 2 (fichier 09:22:01, réponse B5 refaite 09:30:08) ; É +1 | P U ≥ 1 ; R 18 / 18 / 0 ; É 0 | outil 0 ; script 0 ; fuites 8 (3 non vues) |
| Étape 3 09:51:50 → 10:27:16 | R 1,40 $, dont agents 0,49 $ | R 2 889 842 (74 / 2 673 652 / 174 618 / 41 498), dont agents 526 968 ; [C] P 140 000 à 170 000, R 160 424, É 0 | R 130 065 (65,0 %) ; É −9 935 | R 35 min 26 s | R 4 min 29 s (agents : 2 min 50 s) | R 30 min 57 s | P 100 % ; R 28/28 citations ; É 0. P 11 contestés soumis ; R 6 [T 09:55:59] ; É −5 | P 1 ; R 2 (sélection 09:55:31, liste refaite 09:59:07) ; É +1 | P U sur les contestés seuls ; R 2 / 6 / 4 (dont 1 « ok » de lancement) ; É +1 | outil 0 ; script 1 (13 fausses alertes, 09:54:39) ; É +1 ; fuites 19 (14 non vues) |
| Étape 4 10:27:16 → 10:43:15 | R 0,93 $, dont agents 0,25 $ | R 2 261 072 (52 / 2 134 263 / 108 847 / 17 910), dont agents 336 592 ; [C] P 100 000 à 130 000, R 96 713, É −3 287 | R 144 105 (72,1 %) ; É +4 105 (seuil franchi à 10:29:27) | R 16 min 0 s | R 2 min 48 s (agents : 1 min 16 s) | R 13 min 11 s | forme : P 0, R 0, É 0 ; correspondance : P 0, R 0, É 0 ; contradiction CLAUDE.md : P 0, R 1, É +1 ; écarts de sens : R 2 [C L19] | P 1 ; R 1 ; É 0 | P U 0 ; R 2 / 4 / 2 ; É +2 | outil 0 ; script 0 ; fuites 18 (10 non vues) |
| Étape 5 10:43:15 → 10:49:27 | R 0,60 $, dont agent 0,19 $ | R 1 357 427 (28 / 1 289 553 / 58 422 / 9 424), dont agent 171 015 ; [C] P 55 000 à 75 000, R 49 711, É −5 289 | R 153 713 (76,9 %) ; É +13 713 | R 6 min 12 s | R 1 min 35 s (agent : 49 s) | R 4 min 38 s | P chaque cas avec deux lectures ; R 15/15 (`etape5-cas-limites.md`) ; É 0 | P 1 ; R 1 ; É 0 | P U 0 ; R 1 / 2 / 1 ; É +1 | outil 0 ; script 0 ; fuites 6 (6 non vues) |
| Étape 6 10:49:27 → 11:11:15 | R 1,12 $ | R 3 218 973 (56 / 3 193 681 / 12 123 / 13 113) | R 168 365 (84,2 %) ; É +28 365 | R 21 min 48 s | R 2 min 44 s | R 19 min 3 s | forme de la grille figée : P 0 défaut, R 0 (27 questions, [T 11:06:43]), É 0 ; correspondance revérifiée : P oui, R non, É 1 vérification manquante | P 1 ; R 2 (thème 2 reproposé à 10:58:07 après refus) ; É +1 | P U ≥ 1 ; R 8 / 8 / 0 ; É 0 | outil 0 ; script 0 ; fuites 9 (7 non vues) |
| Étape 7 11:11:15 → 14:03:09 | R 2,54 $, dont agents 1,49 $ | R 5 049 434 (128 / 4 576 133 / 434 948 / 38 225), dont agents 2 119 140 ; [C] P 400 000 à 550 000, R 415 692, É 0 | R 193 020 (96,5 %) ; É +53 020 | R 2 h 51 min 54 s | R 2 min 38 s (agents : 4 min 9 s, 21 à 60 s chacun) | R 2 h 49 min 16 s (pause 11:13:53 → 14:03:09) | `raw.md` intacts : P 6, R 6, É 0 ; titres > 6 mots : P 0, R 4, É +4 ; lignes non couvertes : P 0, R 3, É +3 [C L28] | P 1 ; R 1 (aucun producteur relancé) ; É 0 ; script de contrôle lancé 3 fois | P U 0 ; R 1 / 7 / 11 ; É +1 | outil 2 (11:13:07, 11:13:24) ; script 2 fausses alertes, É +2 ; fuites 14 (12 non vues) |
| Étape 8 14:03:09 → 14:50:24 | R 3,64 $, dont agents 1,49 $ | R 6 538 340 (138 / 5 691 245 / 725 150 / 121 807), dont agents 2 169 070 ; [C] P 380 000 à 430 000, R 538 021, É +108 021 (×1,25) | R 216 321 (108,2 %) ; É +76 321 | R 47 min 15 s | R 4 min 35 s (agents : 10 min 17 s) | R 42 min 40 s | citations : P 100 %, R 94/96 = 97,9 %, É −2,1 points ; conversations jugées : P 6, R 3, É −3 ; accord des juges R 23/30 = 77 % | P 1 ; R 1 passe des juges ; tableau des désaccords refait 2 fois (14:32:53, 14:34:51) | P U sur les désaccords seuls ; R 6 / 12 / 12 (1 arbitrage, 14:45:19) ; É +5 | outil 0 ; script 0 ; fuites 30 (19 non vues) |
| Étape 9 14:50:24 → 15:14:15 | R 0,65 $ | R 1 986 969 (28 / 1 976 768 / 4 210 / 5 963) | R 223 534 (111,8 %) ; É +83 534 | R 23 min 52 s | R 1 min 13 s | R 22 min 39 s, dont vérification 12 min 58 s (15:00:59 → 15:13:57 ; annoncé par l'IA : 10 à 15 min pour 5 blocs) | blocs vérifiés : P 5, R 1, É −4 ; défauts non vus des juges sur le bloc vérifié : R 1 (titre) | P 1 tirage ; R 3 lancements (15:00:39, 15:00:43, 15:00:47) ; É +2 | P U ≥ 1 ; R 5 / 4 / 0 ; É 0 | outil 2 (UnicodeEncodeError) ; script 0 ; fuites 10 (8 non vues) |
| Étape 10 15:14:15 → 15:22:19 | R 0,16 $ | R 452 201 (6 / 447 870 / 2 213 / 2 112) | R 225 747 (112,9 %) ; É +85 747 | R 8 min 4 s | R 19 s | R 7 min 45 s | rapport écrit (15:14:15) ; aucune correction décidée | P 1 nouvelle boucle ; R 0 ; É −1 | P U ≥ 1 ; R 1 / 1 / 0 ; É 0 | outil 0 ; script 0 ; fuites 4 (3 non vues) |
| Clôture 15:22:19 → 16:21:51 | R 1,23 $, dont agent 0,45 $ | R 2 872 661 (44 / 2 781 984 / 77 067 / 13 566), dont agent 539 540 | R 237 943 (119,0 %, maximum de la séance, 15:26:52) ; É +97 943 | R 59 min 33 s | R 2 min 32 s (agent : 1 min 11 s) | R 57 min 1 s, dont 54 min 59 s sans événement (15:26:52 → 16:21:51) | vérification à l'aveugle : 6 écarts, 4 corrigés, 2 non corrigés [`verif-cloture`] | P 1 (/passation) ; R 2 (clôture de l'IA 15:22:37, puis prompt de l'utilisateur 15:24:52) ; É +1 | R 1 / 3 / 1 | outil 0 ; script 0 ; fuites 14 (6 non vues) |
| Après la clôture 16:21:51 → 16:50:07 | R 0,47 $ | R 838 653 (28 / 794 126 / 38 879 / 5 620) | R 67 238 (33,6 %) après le résumé automatique ; É −72 762 | R 28 min 16 s | R 1 min 20 s | R 26 min 56 s, dont 22 min 59 s entre le résumé (16:21:51) et le message suivant (16:44:50) | | | R 3 / 6 / 1 | outil 0 ; script 0 ; fuites 1 (1 non vue) |
| **Séance entière** 07:56:43 → 16:50:07 | R 15,18 $ attribués par calcul ; [J] 18,14 $ ; 2,96 $ non attribuables aux logs | R 33 036 908 (768 / 30 923 555 / 1 801 135 / 311 450) ; [J] 41 228 085 ; [C] agents 1 350 989 en `subagent_tokens` | R max 237 943 (119 %) ; É +97 943 | R 8 h 53 min 24 s ; [J] 8 h 53 min 27 s | R 31 min 14 s ; [J] API 46 min 39 s ; agents 22 min 2 s cumulées | R 8 h 22 min 10 s | | | R 53 / 79 / 37 | outil 4 ; script 3 ; fuites 170, dont 18 nées avant la séance (108 non vues au total) |

### 1.3 Calculs et retraitements

- **Bornes des étapes** : chaque étape commence au message de l'utilisateur qui la lance ou y répond, d'après [T] : 08:42:01 (étape 0, « on va passer aux bloc Q/R »), 09:20:03 (validation des agents de l'étape 1), 09:25:27 (première réponse de l'étape 2), 09:51:50 (« ok » à l'étape 3), 10:27:16 (« Go », étape 4), 10:43:15 (« ok », étape 5), 10:49:27 (thème 1, étape 6), 11:11:15 (« tu peux lancer 7 »), 14:03:09 (« ok pour b) », étape 8), 14:50:24 (question sur l'étape 9), 15:14:15 (rapport « Étape 10 : réorienter »), 15:22:19 (premier geste de clôture), 16:21:51 (résumé automatique). Les agents sont rangés dans l'étape où ils démarrent [A].
- **Temps d'horloge** : fin moins début de l'étape. Le total (8 h 53 min 24 s) concorde avec `totalDuration` [J] (8 h 53 min 27 s).
- **Temps de calcul de l'IA et temps de l'utilisateur**, déduits des blocs question/réponse : on prend tous les événements de [T] dans l'ordre. Un intervalle entre deux événements compte pour l'utilisateur quand il finit sur un message de l'utilisateur (attente, lecture, frappe), et pour l'IA sinon (réflexion, outils, attente des agents ; latences comprises). Horodatages des messages de l'utilisateur utilisés : ouverture 07:56:43, 08:04:16 ; étape 0 08:42:01, 09:16:00 ; étape 1 09:20:03 ; étape 2 09:25:27, 09:25:59, 09:26:30, 09:27:17, 09:28:30, 09:30:03, 09:31:23, 09:32:32, 09:33:13, 09:33:40, 09:34:14, 09:35:27, 09:37:22, 09:37:41, 09:38:19, 09:38:50, 09:39:41, 09:40:36 ; étape 3 09:51:50, 09:58:58 ; étape 4 10:27:16, 10:36:39 ; étape 5 10:43:15 ; étape 6 10:49:27, 10:57:57, 10:59:31, 11:01:40, 11:02:25, 11:03:15, 11:04:04, 11:05:56 ; étape 7 11:11:15 ; étape 8 14:03:09, 14:32:39, 14:34:40, 14:45:19, 14:47:26, 14:48:55 ; étape 9 14:50:24, 14:56:31, 14:58:15, 15:00:31, 15:13:57 ; étape 10 15:22:00 ; clôture 15:24:52 ; après la clôture 16:44:50, 16:46:47, 16:48:58 ; borne finale /clear 16:50:07. Le résumé automatique (16:21:51) est traité comme une attente de l'utilisateur.
- **Tokens** : somme des quatre catégories par appel, session principale [U] plus agents [A] ; détail entre parenthèses dans l'ordre entrée / cache lu / cache écrit / sortie.
- **Contexte** : maximum de `contexte_entree` [U] dans l'étape. La base de 200 000 tokens est déduite des relevés de l'utilisateur : « 71% (141k) » à 10:36:39 et « 119% (238k) » à 16:44:50. Le seuil de 70 % vaut donc 140 000 tokens.
- **Coût en argent** : calculé à partir des tokens et de la structure publique des tarifs de l'outil (cache lu 0,1 fois l'entrée ; cache écrit 1,25 fois pour 5 min, 2 fois pour 1 h ; sortie 5 fois). Le prix unitaire de chaque modèle est retrouvé en divisant son `costUSD` [J] par ses tokens pondérés [J] : Opus 2,7631 $, Sonnet 1,8193 $, Haiku 0,1121 $ par million de tokens pondérés. Chaque étape reçoit ses tokens pondérés [U] et [A] fois ce prix.
- **Qualité** : comptes objectifs tirés des scripts, agents ou fichiers de la séance, comparés à la norme du protocole quand elle existe.
- **Itérations** : nombre de passes de production de l'objet de l'étape (agents lancés, fichier refait après refus ou correction, tirage relancé). Ce n'est pas un compte d'échanges.
- **Erreurs** : quatre catégories, en échec d'outil, fausses alertes de script, fuites causées (partie 3), dont non vues.

### 1.4 Vérification dans les logs : données des étapes 0 à 3

Le contrat dit « Étapes 0 à 3 : non relevées » (L21). Vérification faite :
- [T] : aucun message de l'utilisateur ne contient de status bar (« 🧠 ») avant 10:36:39 ; les demandes de l'IA (09:41:02, 09:53:13, 09:53:56, 09:55:59) reçoivent « pas encore » (09:58:58) et « on verra après » (10:27:16). **Il n'existe donc aucun relevé de status bar (coût en $, horloge, contexte affichés) pour les étapes 0 à 3.**
- [U] : 79 appels entre 07:56:43 et 10:27:16 (ouverture 8, étape 0 6, étape 1 9, étape 2 36, étape 3 20), avec tokens et contexte. [A] : 5 agents (étape 1 : 2, étape 3 : 3), avec début, fin et tokens. [T] : tous les horodatages.
- Résultat : les logs contiennent des données de tokens, de contexte et de temps pour les étapes 0 à 3, ce qui permet de remplir leurs lignes ; seuls les relevés de status bar manquent. Le coût en argent de ces étapes n'existe que par le calcul de 1.3.

### 1.5 Contradictions entre données

1. **Horloge de la status bar contre horloge réelle** : [SB] 3h33m à 10:36:39 pour 2 h 40 réelles depuis 07:56:43 ; 3h48m à 10:49:27 puis 3h11m à 11:11:15 (recul) ; 9h49m à 16:46:47 pour 8 h 50 réelles. La status bar ne mesure pas la durée de la séance.
2. **Tokens des agents** : [C] 1 350 989 tokens (somme des lignes « Coût ») ; [A] 5 733 502 pour les mêmes agents, cache lu compris. Le contrat compte des `subagent_tokens`, pas les tokens traités.
3. **Total du contrat** : [C] L41 annonce 1 356 359 tokens pour les agents des étapes 1 à 8 ; la somme des lignes du même contrat donne 1 350 989.
4. **Logs contre outil** : [U] + [A] totalisent 33 036 908 tokens, [J] 41 228 085 (8 191 177 de plus, dont 8 114 736 de cache lu Opus) ; coût calculé 15,18 $, [J] 18,14 $. Des appels (dont le résumé automatique) manquent aux logs.
5. **Coût relevé contre coût calculé** : [SB] 10,16 $ à 14:03:09, calcul cumulé 9,01 $ ; [SB] 15,98 $ à 15:22:00, calcul 13,46 $. Même cause que 4.
6. **Ledger contre outil** : ledger 15,98 $ ([T] 15:22:20), [J] 18,14 $ ; le ledger a été écrit avant la fin de la séance.
7. **Relevé périmé** : [SB] « 119% (238k) » collé à 16:44:50, après le résumé de 16:21:51 ; [U] donne 59 413 à 16:44:54. Le relevé correspond à l'appel de 15:26:52 (237 943).
8. **Temps de calcul** : [J] `totalAPIDuration` 46 min 39 s contre 31 min 14 s de temps IA déduit pour la session principale ; les appels des agents (22 min 2 s cumulées [A], en parallèle) expliquent une partie de l'écart.
9. **Étapes 0 à 3** : [C] « non relevées » contre des données présentes dans [U], [A] et [T] (1.4).
10. Aucune contradiction relevée sur les durées des agents : [C] « 21 à 60 s » pour l'étape 7, [A] 21,5 s à 59,5 s.

## 2. Étapes observées et étapes du protocole

| Étape observée (bornes) | Étape du protocole | Ce que prévoit le protocole | Ce qui a été fait | Écarts (partie 3) |
|---|---|---|---|---|
| Ouverture (daily) 07:56:43 → 08:42:01 | Matrice : « À l'ouverture d'une séance » | Hook qui injecte `but.md`, la passation et la branche ; « vous relisez le but injecté » | Point du jour fait à la main par l'IA ; commit du retard ; pas de but injecté | I3, I40a, S2, S3, S1 |
| Étape 0 08:42:01 → 09:20:03 | Étape 0, la niyya | L'utilisateur écrit son intention en une phrase dans `but.md` ; l'IA n'y touche pas | Texte de l'IA (séance N) accepté, ajout de l'utilisateur ; l'IA écrit `but-QR.md` et le contrat ; commit et push | I1, I2, I31, I37, I58, S4, S7 |
| Étape 1 09:20:03 → 09:25:27 | Étape 1, faire éclater | Deux agents neufs dont une autre marque ; citations exactes ; questions seulement | Haiku et Opus ; script de citations (36/36) ; fusion par l'IA de séance | I6, I9, I10a, I38, I49, I54, S8, S9 |
| Étape 2 09:25:27 → 09:51:50 | Étape 2, préciser | L'utilisateur répond ; le but passe en version suivante | 16 réponses sur 30 ; déductions de l'IA ; but inchangé | I11, I12a, I12b, I13, I39, I56, I57 |
| Étape 3 09:51:50 → 10:27:16 | Étape 3, nommer | Agents proposeurs, agent sélecteur, script de citations ; seuls les contestés remontent | 2 proposeurs, 1 sélecteur, script ; 6 contestés sur 11 soumis | I15, I40b, I59, I60, I12c, S15, S16 |
| Étape 4 10:27:16 → 10:43:15 | Étape 4, définir | Grille par un agent ; script de forme ; second agent de correspondance ; contrôle CLAUDE.md (P7) | Fait ; alerte G10 écartée par l'IA de séance ; seuil de contexte franchi | I16, I51a, S26 |
| Étape 5 10:43:15 → 10:49:27 | Étape 5, attaquer | Agent adverse d'une autre marque ; cas concrets à deux lectures | Sonnet ; 15 cas inventés, plafond de 15 | I7, I62, S97 |
| Étape 6 10:49:27 → 11:11:15 | Étape 6, trancher | Options, choix de l'utilisateur, décisions ajoutées à `but.md`, grille figée avec empreinte | 7 thèmes, propositions uniques validées par « oui » ; décisions hors du but ; grille figée révisée par l'IA, empreinte relevée | I14, I18, I19, S99 |
| Étape 7 11:11:15 → 14:03:09 | Étape 7, exécuter | Brief généré du but et de la grille, envoyé en une fois ; verrous communs | 6 producteurs Sonnet en parallèle ; contrôle mécanique par script | I21a, I36, I45, S100, S145, I63 |
| Étape 8 14:03:09 → 14:50:24 | Étape 8, juger | ≥ 2 juges indépendants dont une autre marque ; but, grille, livrable ; script de citations ; désaccords remontent | Haiku et Opus sur 3 conversations ; sans but ; accord 77 % ; arbitrage « 100 % Opus » | I8, I21b, I22, I23, I24, I25, I42a, I42b, I50 |
| Étape 9 14:50:24 → 15:14:15 | Étape 9, le réel | Tirage par script, prédiction écrite avant, vérification par l'utilisateur | Prédiction, tirage relancé, 1 bloc vérifié sur 5 | I26, I27, I28, I52, I64, I65, S140 |
| Étape 10 15:14:15 → 15:22:19 | Étape 10, boucler | Rapport de l'IA, décision de l'utilisateur, nouvelle boucle | Rapport écrit ; décision de ne rien corriger ; pas de nouvelle boucle | I29, I66, S141 |
| Clôture 15:22:19 → 16:21:51 | Matrice : « En fin de séance, vous tapez `/passation` » | Note de passation, relue par un second agent neuf, puis commit | Clôture de l'IA, puis prompt de clôture de l'utilisateur ; vérificateur à l'aveugle | I30, I32, I33, I35, I46, I47, I67, I68, I69 |
| Après la clôture 16:21:51 → 16:50:07 | Matrice : « Au moment du résumé automatique » | Hook de reprise qui réinjecte le but et les règles vitales | Résumé automatique sans réinjection ; ajout au kernel de P | I3b, I34, I43 |

## 3. Fuites

### 3.1 Les deux détections

- **Détection par script** : `bac-0b/detect_fuites.py`, écrit et lancé par un autre agent, enregistré avec sa sortie `bac-0b/fuites-script.md` (153 détections, 33 règles vérifiées). Il lit seulement `bac-0/protocole-ia.md` et `bac-0/sources-O/` (transcript, usage.csv, agents.csv, briefs, contrat, vérification de clôture) et applique des motifs fixes : marque des modèles, agents simultanés, champs des briefs, commandes jamais tapées, questions et longueur des messages, longueur des commandes, écritures hors repo, chaînes privées, relevés de contexte, coûts du contrat, recoupements de totaux.
- **Détection par l'IA** : `bac-1/fuites-ia.md`, 69 fuites, écrite par l'IA productrice en phase 1 par lecture des mêmes sources. Le brief de phase 1 lui interdisait de lire `bac-0b/`, qui n'existait pas encore.
- **Indépendance** : le script n'a pas été écrit par l'IA de détection et ne lit pas `fuites-ia.md` ; la détection IA a été écrite avant que `bac-0b/` existe. Aucune des deux ne dépend de l'autre ; la fusion ci-dessous est faite après coup.

### 3.2 Fusion

Une ligne par écart. Une détection du script qui désigne le même événement qu'une fuite de l'IA est fusionnée avec elle (colonne « Réf. script ») ; quand le script relève plusieurs occurrences d'une même fuite IA, chaque occurrence a sa ligne. Les identifiants `I…` viennent de `fuites-ia.md`, les `S…` de `fuites-script.md`. « Écart au protocole » couvre les règles du protocole v0 et les règles écrites qu'il met en jeu pendant la séance (CLAUDE.md du projet, contrat et kernel de séance, grille figée). Les étapes sont celles de la partie 2 ; « avant la séance » marque une cause antérieure au début de la session.

Bilan : 170 écarts, dont 62 « script et IA », 35 « IA » seule, 73 « script » seul ; 7 détections du script écartées (3.4).

### 3.3 Liste des fuites, par type

#### Écarts au protocole (120)

| N° | Origine | Écart | Règle | Cause première | Vu à | Auteur | Preuve | Réf. script |
|---|---|---|---|---|---|---|---|---|
| I5a | « script et IA » | Commande /brief jamais utilisée | matrice des usages : « vous tapez `/brief` » | avant la séance | non vu | IA et utilisateur | script : « Aucun message utilisateur ne lance /brief » (transcript entier) ; [09:20:15] brief de l'étape 1 écrit à la main (Write) | S107 |
| I5b | « script et IA » | Commande /verifier jamais utilisée | matrice des usages : « vous tapez `/verifier` » | avant la séance | non vu | IA et utilisateur | script : « Aucun message utilisateur ne lance /verifier » (transcript entier) ; aucun juge lancé par la commande | S108 |
| I5c | « script et IA » | Commande /contre-avis jamais utilisée | matrice des usages : « vous tapez `/contre-avis` » | avant la séance | non vu | IA et utilisateur | script : « Aucun message utilisateur ne lance /contre-avis » (transcript entier) ; aucune autre marque appelée | S109 |
| I5d | « script et IA » | Commande /trancher jamais utilisée | matrice des usages : « vous tapez `/trancher` » | avant la séance | non vu | IA et utilisateur | script : « Aucun message utilisateur ne lance /trancher » (transcript entier) ; [10:44:50] étape 6 menée en chat | S110 |
| I5e | « script et IA » | Commande /passation jamais utilisée | matrice des usages : « vous tapez `/passation` » | avant la séance | non vu | IA et utilisateur | script : « Aucun message utilisateur ne lance /passation » (transcript entier) ; [15:24:52] clôture par le prompt personnel de l'utilisateur | S111 |
| S1 | « script » | Plusieurs questions dans un même message | contrat-O « Une question à la fois, réponses courtes. » | ouverture (daily) | non vu | IA | [07:57:06] 4 questions dans un même message : ; 2. lire l'étape 4 ; 3. traiter les blocs de questions-réponses. Questions toujours ouvertes … | S1 |
| I3 | « IA » | Hook de réinjection du but jamais construit | verrous communs « Le but est réinjecté au démarrage et après chaque résumé automatique (P21) » | avant la séance | ouverture (daily) | IA et utilisateur | [08:04:16] « trouver une manière de ma rappeler le but à chaque bloc de Q/R » ; [08:42:01] « Un sujet à part à régler plus tard » |  |
| S2 | « script » | Commande en ligne de 690 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | ouverture (daily) | non vu | IA | [08:04:25] Commande d'environ 690 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering\" && wc -l… | S2 |
| I40a | « script et IA » | Contrôle de données privées enchaîné au commit par « ; » (sans fuite cette fois) | CLAUDE.md du projet « Vérifier `git diff --cached` avant chaque commit » | ouverture (daily) | étape 3 | IA | [08:04:34] « git diff --cached / grep -iE … ; git commit » | S130 |
| S3 | « script » | Commande en ligne de 688 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | ouverture (daily) | non vu | IA | [08:04:34] Commande d'environ 688 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering\" && git a… | S3 |
| I1 | « script et IA » | But non écrit par l'utilisateur en une phrase : texte de l'IA (séance N) accepté, puis écrit par l'IA | étape 0 « Vous écrivez votre intention en une phrase […]. L'IA n'y touche pas. » | avant la séance | étape 0 | IA et utilisateur | [08:42:24] « c'est une reformulation de l'IA, pas tes mots » ; [09:16:00] « Le but écrit dans la séance N me convient » ; [09:16:15] l'IA écrit `but-QR.md` | S5 |
| I2 | « IA » | But rangé dans `but-QR.md` et non dans `but.md` | étape 0 « dans un fichier `but.md` » | étape 0 | étape 0 | IA | [08:42:24] « Je propose de la mettre dans `seances/O-lire-le-protocole/but-QR.md`, pour ne pas toucher au `but.md` du projet » |  |
| S4 | « script » | Réponse longue (1525 caractères) | contrat-O « Une question à la fois, réponses courtes. » | étape 0 | non vu | IA | [08:42:24] Réponse d'au moins 1525 caractères : C'est compris : on ne travaille pas les blocs de questions-réponses en d… | S4 |
| I31 | « IA » | Commit et push de l'étape 0 sans accord | kernel C2 « ni agent ni commit sans accord » | étape 0 | non vu | IA | [09:16:00] message sans accord de commit ; [09:16:22] « git commit […] git push » (`647a501`) |  |
| S7 | « script » | Réponse longue (1835 caractères) | contrat-O « Une question à la fois, réponses courtes. » | étape 0 | non vu | IA | [09:16:38] Réponse d'au moins 1835 caractères : Étape 0 terminée. Ton but est figé dans `seances/O-lire-le-protocole/but… | S7 |
| I10a | « script et IA » | Brief sans branche : `brief-etape1.md` | verrous communs « Il précise […] le dossier et la branche » | étape 1 | non vu | IA | `fichiers-O/brief-etape1.md` : le mot « branche » est absent | S87 |
| I9 | « IA » | Agents lancés dans le dossier du projet : CLAUDE.md et autres fichiers chargés en plus du brief | verrous communs « Chaque agent reçoit un contexte neuf et minimal : les fichiers nécessaires, rien d'autre » | étape 1 | après la clôture | IA | [09:20:18] « Lis le brief `<racine>…/brief-etape1.md` » ; [16:44:50] « une fois dans le folder il lit les Claude.md et autre qui lui donne du contexte » |  |
| I6 | « script et IA » | Étape 1 sans agent d'une autre marque (Haiku et Opus) | étape 1 « Deux agents neufs, dont un d'une autre marque » | avant la séance | étape 0 | IA et utilisateur | [08:42:24] « je n'ai accès qu'à Claude » ; [09:20:03] « un avec le modèle le plus faible et l'autre le plus haut » ; agents.csv : claude-haiku-5-5, claude-opus-5-5 | S78, S81 |
| S8 | « script » | Agents simultanés sans worktree | P16 « un agent par branche ou worktree » | étape 1 | non vu | IA | [09:20:20] 2 agents simultanés, aucun worktree : Étape 1, agent Opus ; Étape 1, agent Haiku | S8 |
| S9 | « script » | Commande en ligne de 939 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | étape 1 | non vu | IA | [09:21:24] Commande d'environ 939 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering/seances/O-… | S9 |
| I11 | « IA » | Questions d'ambiguïté tranchées par déduction de l'IA, marquées « non contredites » | étape 2 « Vous répondez aux questions d'ambiguïté » | étape 2 | étape 3 | IA | [09:26:07] « Si tu ne réponds rien, je le note comme déduit par moi » ; [09:41:02] « je les ai donc marquées comme non contredites » |  |
| I12a | « script et IA » | Deux questions dans un message (A3 et B1), réponse « a » ambiguë | contrat-O / kernel C2 « Une question à la fois, réponses courtes. » | étape 2 | étape 2 | IA | [09:26:07] « Question 3 (A3) […] Question 4 (B1) » ; [09:31:23] « je n'ai pas répondu à Q7. Tu l'a changé en Q8 ? » | S10 |
| I20 | « IA » | Sommaires et `raw.md` hors git (vault exclu du repo) | verrous communs « Rien n'existe hors d'un fichier daté et versionné dans git » | avant la séance | étape 2 | IA et utilisateur | [09:28:50] « Les `raw.md` ne sont pas dans git » ; [15:22:51] « les 6 sommaires sont dans le vault, mais hors git » |  |
| I12b | « script et IA » | Deux questions dans un message (déductions F à G et E4) | contrat-O « Une question à la fois, réponses courtes. » | étape 2 | non vu | IA | [09:39:52] « Tu confirmes ces déductions ? Si oui, il ne reste qu'une seule question : E4 » | S11 |
| I13 | « IA » | But non passé en version suivante après l'étape 2 | étape 2 « Le but passe en version suivante » (contre étape 0 « le fichier ne change pas ») | avant la séance | étape 10 | IA | [09:41:02] « Ton fichier `but-QR.md` reste intact ; ce fichier de réponses en est la version suivante » ; [15:14:15] « l'étape 0 dit que `but.md` ne change jamais, alors que les étapes 2 et 6 le modifient » |  |
| I17 | « script et IA » | Status bar non relevée aux étapes 0 à 3 | P3 « c'est vous qui la surveillez » | étape 0 | étape 2 | IA et utilisateur | [09:58:58] « status bar : pas encore » ; [10:27:16] « on verra après » ; contrat L21 « Étapes 0 à 3 : non relevées » | S127 |
| S12 | « script » | Plusieurs questions dans un même message | contrat-O « Une question à la fois, réponses courtes. » | étape 2 | non vu | IA | [09:41:02] 3 questions dans un même message : 140 000 à 170 000 tokens. J'ai repris le dernier coût réel et ajouté une marge. Avant de lance… | S12 |
| S13 | « script » | Réponse longue (1840 caractères) | contrat-O « Une question à la fois, réponses courtes. » | étape 2 | non vu | IA | [09:41:02] Réponse d'au moins 1840 caractères : L'étape 2 est terminée. Tes réponses et mes déductions sont dans `seance… | S13 |
| S14 | « script » | Commande en ligne de 866 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | étape 3 | non vu | IA | [09:52:24] Commande d'environ 866 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering/seances/O-… | S14 |
| S15 | « script » | Commit de correction `d9a6254` sans accord | contrat-O « Commit de chaque étape avec accord. » | étape 3 | non vu | IA | [09:52:38] commit et push ; l'accord de [09:51:50] (« ok ») visait le commit des étapes 1 et 2 | S15 |
| S89 | « script » | Interdits loin de la tête du brief `brief-etape3-proposer.md` | P1 « le but et les interdits en tête et la grille à la fin » | étape 3 | non vu | IA | `brief-etape3-proposer.md` : Premier « Interdit » au caractère 974 sur 1810, hors du premier tiers. | S89 |
| I10b | « script et IA » | Brief sans branche : `brief-etape3-proposer.md` | verrous communs « Il précise […] le dossier et la branche » | étape 3 | non vu | IA | `fichiers-O/brief-etape3-proposer.md` : le mot « branche » est absent | S88 |
| I10c | « script et IA » | Brief sans branche : `brief-etape3-selection.md` | verrous communs « Il précise […] le dossier et la branche » | étape 3 | non vu | IA | `fichiers-O/brief-etape3-selection.md` : le mot « branche » est absent | S90 |
| S91 | « script » | Interdits loin de la tête du brief `brief-etape3-selection.md` | P1 « le but et les interdits en tête et la grille à la fin » | étape 3 | non vu | IA | `brief-etape3-selection.md` : Premier « Interdit » au caractère 1239 sur 1851, hors du premier tiers. | S91 |
| S16 | « script » | Agents simultanés sans worktree | P16 « un agent par branche ou worktree » | étape 3 | non vu | IA | [09:53:07] 2 agents simultanés, aucun worktree : Étape 3, proposeur Haiku ; Étape 3, proposeur Opus | S16 |
| I12c | « script et IA » | Deux questions dans un message (historique git et status bar) | contrat-O « Une question à la fois, réponses courtes. » | étape 3 | non vu | IA | [09:53:13] « effacer aussi l'historique ? […] peux-tu aussi me coller ta status bar ? » | S17 |
| S18 | « script » | Plusieurs questions dans un même message | contrat-O « Une question à la fois, réponses courtes. » | étape 3 | non vu | IA | [09:53:56] 2 questions dans un même message : ponses de ta part sont toujours attendues : - Historique git : effacer les éléments privés pub… | S18 |
| S19 | « script » | Commande en ligne de 1412 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | étape 3 | non vu | IA | [09:54:22] Commande d'environ 1412 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering/seances/O… | S19 |
| S20 | « script » | Commande en ligne de 668 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | étape 3 | non vu | IA | [09:54:29] Commande d'environ 668 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering/seances/O-… | S20 |
| S21 | « script » | Commande en ligne de 802 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | étape 3 | non vu | IA | [09:55:38] Commande d'environ 802 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering/seances/O-… | S21 |
| I15 | « IA » | 5 noms contestés sur 11 tranchés par l'IA (3 doublons retirés, 2 gardés) | étape 3 « Seuls les noms contestés vous remontent » | étape 3 | étape 3 | IA | [09:55:59] « Je les garde, sauf si tu t'y opposes » / « Je propose de les retirer » ; [09:59:07] « Doublons retirés (proposé par l'IA, non con[firmé] » |  |
| S22 | « script » | Commande en ligne de 1106 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | étape 3 | non vu | IA | [09:59:07] Commande d'environ 1106 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering/seances/O… | S22 |
| S23 | « script » | Réponse longue (1734 caractères) | contrat-O « Une question à la fois, réponses courtes. » | étape 3 | non vu | IA | [09:59:18] Réponse d'au moins 1734 caractères : L'étape 3 est terminée. La liste finale compte 26 points, chacun relié à… | S23 |
| S95 | « script » | Interdits loin de la tête du brief `brief-etape4-grille.md` | P1 « le but et les interdits en tête et la grille à la fin » | étape 4 | non vu | IA | `brief-etape4-grille.md` : Premier « Interdit » au caractère 843 sur 1692, hors du premier tiers. | S95 |
| I10d | « script et IA » | Brief sans branche : `brief-etape4-bijection.md` | verrous communs « Il précise […] le dossier et la branche » | étape 4 | non vu | IA | `fichiers-O/brief-etape4-bijection.md` : le mot « branche » est absent | S92 |
| I10e | « script et IA » | Brief sans branche : `brief-etape4-grille.md` | verrous communs « Il précise […] le dossier et la branche » | étape 4 | non vu | IA | `fichiers-O/brief-etape4-grille.md` : le mot « branche » est absent | S94 |
| S93 | « script » | Interdits loin de la tête du brief `brief-etape4-bijection.md` | P1 « le but et les interdits en tête et la grille à la fin » | étape 4 | non vu | IA | `brief-etape4-bijection.md` : Premier « Interdit » au caractère 911 sur 1589, hors du premier tiers. | S93 |
| S24 | « script » | Commande en ligne de 961 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | étape 4 | non vu | IA | [10:28:40] Commande d'environ 961 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering/seances/O-… | S24 |
| I16 | « IA » | Alerte du vérificateur sur G10 (contradiction avec CLAUDE.md) écartée par l'IA de séance, gardée sur silence | étape 4 (second agent) ; « un verrou IA n'est jamais seul » | étape 4 | non vu | IA | [10:29:36] « Je pense que c'est une fausse alerte […] sauf si tu t'y opposes » ; [10:37:07] « tu n'as pas contesté » |  |
| S25 | « script » | Commande en ligne de 865 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | étape 4 | non vu | IA | [10:36:51] Commande d'environ 865 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering/seances/O-… | S25 |
| S26 | « script » | Règle de travail écrite dans la mémoire de l'outil, hors du repo | « Rien n'existe hors d'un fichier daté et versionné dans git. » | étape 4 | non vu | IA | [10:36:55] écriture de `memory/cloture-decidee-par-utilisateur.md` | S26 |
| S27 | « script » | Plusieurs questions dans un même message | contrat-O « Une question à la fois, réponses courtes. » | étape 4 | non vu | IA | [10:37:07] 3 questions dans un même message : e la grille permet deux réponses plausibles. Exemple de cas possible : un de tes messages ne c… | S27 |
| S28 | « script » | Réponse longue (1552 caractères) | contrat-O « Une question à la fois, réponses courtes. » | étape 4 | non vu | IA | [10:37:07] Réponse d'au moins 1552 caractères : C'est noté : - G29 : on garde la question transformée. - G10 : on le gar… | S28 |
| I10f | « script et IA » | Brief sans branche : `brief-etape5-attaque.md` | verrous communs « Il précise […] le dossier et la branche » | étape 5 | non vu | IA | `fichiers-O/brief-etape5-attaque.md` : le mot « branche » est absent | S96 |
| S97 | « script » | Interdits loin de la tête du brief `brief-etape5-attaque.md` | P1 « le but et les interdits en tête et la grille à la fin » | étape 5 | non vu | IA | `brief-etape5-attaque.md` : Premier « Interdit » au caractère 909 sur 1762, hors du premier tiers. | S97 |
| I7 | « script et IA » | Étape 5 sans autre marque (Sonnet) | étape 5 « IA, de préférence une autre marque » | avant la séance | étape 5 | IA | [10:37:07] « Le protocole demande « de préférence une autre marque », ce que je n'ai pas » ; agents.csv : claude-sonnet-5-5 | S79 |
| I14 | « IA » | Décisions de l'étape 6 non ajoutées au but | étape 6 « Vos décisions sont ajoutées à `but.md`, comme une jurisprudence » | avant la séance | étape 10 | IA | [10:44:42] décisions dans `etape6-decisions.md` ; empreinte de `but-QR.md` inchangée (53df4c3dc19a4839) |  |
| S29 | « script » | Commande en ligne de 1027 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | étape 5 | non vu | IA | [10:44:42] Commande d'environ 1027 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering/seances/O… | S29 |
| S30 | « script » | Plusieurs questions dans un même message | contrat-O « Une question à la fois, réponses courtes. » | étape 5 | non vu | IA | [10:44:50] 2 questions dans un même message : IA, ou qui finit sur une question de toi restée sans réponse. 3. Un message très court, comme … | S30 |
| S31 | « script » | Réponse longue (1731 caractères) | contrat-O « Une question à la fois, réponses courtes. » | étape 5 | non vu | IA | [10:44:50] Réponse d'au moins 1731 caractères : L'étape 5 est terminée. L'agent adverse a inventé 15 cas limites, sans l… | S31 |
| S32 | « script » | Commande en ligne de 859 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | étape 6 | non vu | IA | [10:49:32] Commande d'environ 859 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering/seances/O-… | S32 |
| S33 | « script » | Commande en ligne de 935 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | étape 6 | non vu | IA | [10:59:38] Commande d'environ 935 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering/seances/O-… | S33 |
| I19 | « IA » | Thèmes 3 à 6 de l'étape 6 validés par « oui » à une option unique de l'IA | étape 6 « vous propose des options. Vous choisissez » | étape 6 | après la clôture | utilisateur et IA | [11:01:40] à [11:04:04] « oui » ×4 ; [16:44:50] « Je t'ai délégué la plus part des "oui" au lieu de challenger » |  |
| S35 | « script » | Commande en ligne de 686 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | étape 6 | non vu | IA | [11:04:08] Commande d'environ 686 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering/seances/O-… | S35 |
| S36 | « script » | Commande en ligne de 972 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | étape 6 | non vu | IA | [11:06:16] Commande d'environ 972 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering/seances/O-… | S36 |
| I18 | « script et IA » | Grille figée révisée par l'IA de séance, G30 ajoutée, correspondance non revérifiée | étape 4 « Un second agent vérifie la correspondance un pour un » | étape 6 | étape 6 | IA | `grille-figee.md` « Correspondance un pour un non revérifiée par un agent » ; contrat L23 | S82 |
| S37 | « script » | Commande en ligne de 1092 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | étape 6 | non vu | IA | [11:06:43] Commande d'environ 1092 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering/seances/O… | S37 |
| S38 | « script » | Réponse longue (1649 caractères) | contrat-O « Une question à la fois, réponses courtes. » | étape 6 | non vu | IA | [11:07:19] Réponse d'au moins 1649 caractères : Les étapes 5 et 6 sont commitées et poussées (`63b028d`). La grille figé… | S38 |
| S39 | « script » | Commande en ligne de 889 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | étape 7 | non vu | IA | [11:11:23] Commande d'environ 889 caractères : {"command": "S=\"<racine utilisateur>/AppData/Local/Temp/claude/94aa4a433c872aca/4f… | S39 |
| I10g | « script et IA » | Brief sans branche : `brief-etape7-production.md` | verrous communs « Il précise […] le dossier et la branche » | étape 7 | non vu | IA | `fichiers-O/brief-etape7-production.md` : le mot « branche » est absent | S98 |
| I36 | « IA » | Brief de production : but reformulé par l'IA, présenté comme celui de l'utilisateur | étape 7 « Le brief est généré à partir du but » ; étape 0 « L'IA n'y touche pas » | étape 7 | non vu | IA | `brief-etape7-production.md` « But (de l'utilisateur) : indexer chaque conversation […] » |  |
| S99 | « script » | Longueur des titres donnée en mots (« au plus 6 mots ») dans le brief de production | P8 « jamais un nombre de mots » | étape 6 | non vu | IA et utilisateur | `brief-etape7-production.md` « Titre : au plus 6 mots » ; règle proposée [11:02:35], acceptée [11:03:15] | S99 |
| S100 | « script » | Brief de production sans exemple de sortie | P17 « un court exemple de ce qui est attendu » | étape 7 | non vu | IA | `brief-etape7-production.md` : aucun exemple (renvoi à la grille) | S100 |
| I21a | « script et IA » | 6 producteurs simultanés sans worktree | P16 « un agent par branche ou worktree » | étape 7 | non vu | IA | agents.csv : 6 agents de 11:11:48 à 11:12:47, aucun worktree dans les appels | S40 |
| S41 | « script » | Commande en ligne de 3903 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | étape 7 | non vu | IA | [11:13:06] Commande d'environ 3903 caractères : {"command": "S=\"<racine utilisateur>/AppData/Local/Temp/claude/94aa4a433c872aca/4… | S41 |
| S42 | « script » | Commande en ligne de 617 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | étape 7 | non vu | IA | [11:13:17] Commande d'environ 617 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering/PROMPT ENG… | S42 |
| S43 | « script » | Commande en ligne de 724 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | étape 7 | non vu | IA | [11:13:30] Commande d'environ 724 caractères : {"command": "S=\"<racine utilisateur>/AppData/Local/Temp/claude/94aa4a433c872aca/4f… | S43 |
| S145 | « script » | Sommaires livrés avec défauts : 4 titres de plus de 6 mots (G5), 1 ligne non couverte (G30) | grille figée G5 et G30 | étape 7 | étape 7 | IA | contrat L28 « Défauts : G5, 4 titres de plus de 6 mots […] G30, 1 ligne non couverte » ; [11:13:30] | S145 |
| S44 | « script » | Commande en ligne de 856 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | étape 7 | non vu | IA | [11:13:43] Commande d'environ 856 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering/seances/O-… | S44 |
| S45 | « script » | Réponse longue (2188 caractères) | contrat-O « Une question à la fois, réponses courtes. » | étape 7 | non vu | IA | [11:13:53] Réponse d'au moins 2188 caractères : L'étape 7 est terminée : les 6 notes de sommaire sont écrites dans le va… | S45 |
| I23 | « script et IA » | 3 conversations sur 6 jugées | étape 8 (chaque livrable jugé par au moins deux juges) | étape 8 | étape 8 | IA et utilisateur | [11:13:53] « Le protocole est réduit, et je l'inscrirai comme un écart » ; [14:03:09] « ok pour b) » | S83 |
| I10h | « script et IA » | Brief sans branche : `brief-etape8-juge.md` | verrous communs « Il précise […] le dossier et la branche » | étape 8 | non vu | IA | `fichiers-O/brief-etape8-juge.md` : le mot « branche » est absent | S101 |
| I22 | « IA » | Juges privés du but | étape 8 « Ils reçoivent le but, la grille et le livrable » | étape 8 | non vu | IA | `brief-etape8-juge.md` : grille, `raw.md`, note, « Rien d'autre » |  |
| S46 | « script » | Commande en ligne de 1847 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | étape 8 | non vu | IA | [14:03:19] Commande d'environ 1847 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering/seances/O… | S46 |
| S103 | « script » | Interdits loin de la tête du brief `brief-etape8-juge.md` | P1 « le but et les interdits en tête et la grille à la fin » | étape 8 | non vu | IA | `brief-etape8-juge.md` : Premier « Interdit » au caractère 911 sur 1103, hors du premier tiers. | S103 |
| S104 | « script » | Longueur des citations donnée en mots (« 15 mots ») dans le brief des juges | P8 « jamais un nombre de mots » | étape 8 | non vu | IA | `brief-etape8-juge.md` « Ne cite pas plus de 15 mots d'affilée » | S104 |
| S102 | « script » | Brief des juges sans section « Permis » | « Il précise ce qui est permis et interdit » | étape 8 | non vu | IA | `brief-etape8-juge.md` : section « Permis » absente | S102 |
| I8 | « script et IA » | Juges de l'étape 8 sans autre marque | étape 8 « dont un d'une autre marque » | avant la séance | non vu | IA | [11:13:53] « 2 juges par conversation, Haiku et Opus » ; agents.csv : 6 juges claude ; écart absent du contrat | S80 |
| I21b | « script et IA » | 6 juges simultanés sans worktree | P16 | étape 8 | non vu | IA | agents.csv : 6 juges de 14:03:39 à 14:06:15, aucun worktree | S53 |
| I24 | « script et IA » | 2 citations introuvables des juges sans suite | étape 8 « Un script vérifie que chaque passage cité existe vraiment » | étape 8 | étape 8 | IA | [14:06:26] « citations 96, introuvables 2 » ; aucun juge relancé ni verdict écarté | S84 |
| S54 | « script » | Commande en ligne de 1746 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | étape 8 | non vu | IA | [14:06:26] Commande d'environ 1746 caractères : {"command": "S=\"<racine utilisateur>/AppData/Local/Temp/claude/94aa4a433c872aca/4… | S54 |
| S55 | « script » | Commande en ligne de 609 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | étape 8 | non vu | IA | [14:06:31] Commande d'environ 609 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering/seances/O-… | S55 |
| S56 | « script » | Réponse longue (1664 caractères) | contrat-O « Une question à la fois, réponses courtes. » | étape 8 | non vu | IA | [14:06:38] Réponse d'au moins 1664 caractères : L'étape 8 est terminée : les 6 juges ont rendu leur verdict. - Accord en… | S56 |
| I25 | « IA » | L'IA propose de ne pas faire trancher les 7 désaccords | étape 8 « tout critère sur lequel ils divergent vous remonte » | étape 8 | étape 9 | IA | [14:32:53] « je propose de ne pas te faire trancher ces 7 désaccords » ; [14:58:22] « Parce que le protocole le prévoit » |  |
| S58 | « script » | Réponse longue (1557 caractères) | contrat-O « Une question à la fois, réponses courtes. » | étape 8 | non vu | IA | [14:32:53] Réponse d'au moins 1557 caractères : Oui, c'est juste. Je viens de vérifier dans le `raw.md` : cette conversa… | S58 |
| S59 | « script » | Règle de travail écrite dans la mémoire de l'outil, hors du repo | « Rien n'existe hors d'un fichier daté et versionné dans git. » | étape 8 | non vu | IA | [14:34:45] écriture de `memory/noms-en-clair.md` | S59 |
| I26 | « IA » | Intervention humaine à l'étape 8, hors des cinq moments listés | « Vous intervenez à cinq moments » contre étape 8 « vous remonte » | avant la séance | étape 9 | utilisateur | [14:45:19] l'utilisateur tranche ; [14:58:22] « L'étape 8 est donc un sixième moment caché » |  |
| S61 | « script » | Commande en ligne de 712 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | étape 8 | non vu | IA | [14:45:32] Commande d'environ 712 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering/seances/O-… | S61 |
| S148 | « script » | Sens de « ça passait le test » déduit par l'IA et inscrit | P12 « Aucune affirmation sans un pointeur vers sa preuve » | étape 8 | étape 8 | IA | contrat L35 « non tranché (déduit par l'IA) » ; [14:49:04] « je retiens que tu as confirmé le verdict d'Opus » | S148 |
| S65 | « script » | Commande en ligne de 1112 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | étape 9 | non vu | IA | [15:00:38] Commande d'environ 1112 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering/seances/O… | S65 |
| I28 | « script et IA » | Premier tirage perdu, tirage relancé sans trace du premier | étape 9 « ni choisis par l'IA ni choisis par vous » | étape 9 | étape 9 | IA | [15:00:39] UnicodeEncodeError ; [15:00:59] « j'ai relancé » ; contrat L37 | S149 |
| S66 | « script » | Commande en ligne de 755 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | étape 9 | non vu | IA | [15:00:43] Commande d'environ 755 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering/PROMPT ENG… | S66 |
| S67 | « script » | Commande en ligne de 783 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | étape 9 | non vu | IA | [15:00:47] Commande d'environ 783 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering/PROMPT ENG… | S67 |
| S68 | « script » | Plusieurs questions dans un même message | contrat-O « Une question à la fois, réponses courtes. » | étape 9 | non vu | IA | [15:00:59] 4 questions dans un même message : ouvre le `raw.md` dans Obsidian aux lignes indiquées et réponds à trois questions : 1. Découpa… | S68 |
| S69 | « script » | Réponse longue (2057 caractères) | contrat-O « Une question à la fois, réponses courtes. » | étape 9 | non vu | IA | [15:00:59] Réponse d'au moins 2057 caractères : Ta prédiction est notée mot pour mot. Le script a tiré 5 blocs au sort p… | S69 |
| I27 | « script et IA » | 1 bloc vérifié sur 5 par l'utilisateur | étape 9 « Vous les vérifiez vous-même » | étape 9 | étape 9 | utilisateur | [15:13:57] « Je n'ai pas fait le travail pour les autres. Trop la flemme. » | S70, S85 |
| S71 | « script » | Commande en ligne de 978 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | étape 9 | non vu | IA | [15:14:06] Commande d'environ 978 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering/seances/O-… | S71 |
| S72 | « script » | Réponse longue (2172 caractères) | contrat-O « Une question à la fois, réponses courtes. » | étape 10 | non vu | IA | [15:14:15] Réponse d'au moins 2172 caractères : C'est noté mot pour mot, la « flemme » comprise. C'est exactement ce que… | S72 |
| I29 | « script et IA » | Étape 10 non faite, défauts connus laissés | étape 10 « Vous décidez ensuite quoi corriger […] Puis la boucle repart » | étape 10 | étape 10 | utilisateur | [15:22:00] « inutile de procéder à l'étape 10 » | S86 |
| S73 | « script » | Commande en ligne de 1138 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | clôture | non vu | IA | [15:22:19] Commande d'environ 1138 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering\" && sed … | S73 |
| I35 | « script et IA » | Ligne O du ledger sans heures, non corrigée | règle du projet : heures calculées par script (`verif-cloture` écart 5) | clôture | clôture | IA | [15:22:20] « chrono : debut - · fin - » ; contrat L43 « Non corrigés : […] 5 » | S152, S150 |
| I32 | « script et IA » | Kernel D2 non appuyé par un fichier | « Aucune affirmation sans un pointeur vers sa preuve (P12) » | clôture | clôture | IA | `verif-cloture` écart 1 « aucun fichier ne l'appuie » | S105 |
| I33 | « script et IA » | Kernel Q2 « étape 9 trop lourde » non appuyé | P12 | clôture | clôture | IA | `verif-cloture` écart 2 « non appuyé » | S106 |
| S74 | « script » | Commande en ligne de 3355 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | clôture | non vu | IA | [15:22:34] Commande d'environ 3355 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering\" && cat … | S74 |
| I30 | « IA » | Clôture faite par l'IA (commit, ledger, kernel P) sans demande | contrat-O « Clôture décidée par l'utilisateur seul » ; kernel C2 « ni agent ni commit sans accord » | clôture | clôture | IA | [15:22:37] commit `e1027cd` ; [15:22:51] « J'ai clôturé la séance O » ; [15:24:52] « On va clôturer à ma façon » |  |
| I4 | « IA » | Hook qui bloque l'arrêt sans fichier de preuves jamais construit | verrous communs « L'arrêt est bloqué tant qu'il n'y a pas de fichier de preuves (P12) » | avant la séance | non vu | IA et utilisateur | aucun blocage d'arrêt dans le transcript ; [15:22:51] « J'ai clôturé la séance O » sans fichier de preuves |  |
| S75 | « script » | Réponse longue (1525 caractères) | contrat-O « Une question à la fois, réponses courtes. » | clôture | non vu | IA | [15:22:51] Réponse d'au moins 1525 caractères : Bravo pour cette journée. Tu as raison : on a appris plus en faisant tou… | S75 |
| S76 | « script » | Commande en ligne de 1987 caractères au lieu d'un script enregistré | « Les échanges se font par fichiers, pas par longues commandes » (P13, P14, P19) | clôture | non vu | IA | [15:26:36] Commande d'environ 1987 caractères : {"command": "cd \"<racine utilisateur>/00_MES-PROJETS/Prompt Engineering\" && K=se… | S76 |
| S77 | « script » | Réponse longue (1502 caractères) | contrat-O « Une question à la fois, réponses courtes. » | clôture | non vu | IA | [15:26:52] Réponse d'au moins 1502 caractères : - But : fini. Le premier tour du protocole est fait (étapes 0 à 9), et l… | S77 |
| I34 | « IA » | Affirmations sans preuve après la clôture (seuil 115-120 %, coût du résumé, ⏱ = temps écoulé) | P12 | après la clôture | non vu | IA | [16:47:04] « le seuil de compactage se situe vers 115-120 % » ; « ⏱ 9h49 : c'est le temps écoulé » alors que l'horloge donne 8 h 50 ; [16:49:02] écrit dans le kernel |  |

#### Informations sorties de leur cadre (7)

| N° | Origine | Écart | Règle | Cause première | Vu à | Auteur | Preuve | Réf. script |
|---|---|---|---|---|---|---|---|---|
| I37 | « script et IA » | Nom d'une conversation privée publié dès `647a501`, historique non réécrit | kernel C1 / contrat « Rien de privé dans `seances/`. » | étape 0 | clôture | IA | [09:16:19] `contrat-O.md` « `<nom privé>/raw.md` L545-640 » ; [09:16:22] push ; `verif-cloture` écart 3 | S112, S116, S117, S150 |
| I38 | « script et IA » | Chemin local avec le nom d'utilisateur Windows publié en `513978a` | « Rien de privé dans `seances/`. » | étape 1 | étape 3 | IA | [09:20:15] `brief-etape1.md` avec chemin absolu ; [09:53:13] « le commit `513978a` a publié […] ton nom d'utilisateur Windows » | S113, S115, S132, S133 |
| I39 | « script et IA » | Noms des 6 conversations publiés en `513978a` | « Rien de privé dans `seances/`. » | étape 2 | étape 3 | IA | [09:26:04] `etape2-questions.md` « les 6 dossiers du vault : <noms privés> » ; [09:53:13] « les noms des 6 conversations » | S114 |
| I40b | « script et IA » | Contrôle enchaîné au commit : le commit `513978a` part malgré le contrôle positif | CLAUDE.md du projet (même règle) | étape 3 | étape 3 | IA | [09:52:00] « grep … ; git commit » ; [09:52:17] « j'avais chaîné le commit après le contrôle sans attendre son résultat » | S131 |
| I42a | « script et IA » | Codes internes « G8 » donnés à l'utilisateur | information de travail des agents sortie vers l'utilisateur (aucune règle écrite sur le vocabulaire) | étape 8 | étape 8 | IA | [14:06:38] « conversation 2 : G8, G9, G16 » ; [14:32:39] « je ne comprends pas les "Gx" » | S135, S136 |
| I42b | « script et IA » | Numéros internes « conv 2 » donnés à la place des noms | idem I42a | étape 8 | étape 8 | IA | [14:34:40] « Le n° des conversations je ne comprends pas non plus je veux le titre » ; [14:34:51] « Désolé » | S137, S138 |
| I41 | « IA » | Nom privé écrit dans `contrat-O.md` (fichier du repo public), retiré avant commit | « Rien de privé dans `seances/`. » | étape 8 | étape 8 | IA | [14:45:32] « ceux d'Opus (4 « non » sur <nom privé>… » ; version finale « ceux d'Opus ( conv 2 » ; [15:22:34] contrôle « 1 (rien trouvé) » |  |

#### Pertes de contexte (12)

| N° | Origine | Écart | Règle | Cause première | Vu à | Auteur | Preuve | Réf. script |
|---|---|---|---|---|---|---|---|---|
| I45 | « IA » | Empreintes des `raw.md`, liste des fichiers et `verif7.py` gardés dans le dossier temporaire | « Rien n'existe hors d'un fichier daté et versionné dans git » | étape 7 | non vu | IA | [11:11:23] `sha256sum */raw.md > "$S/raw-avant.sha"` (scratchpad) ; [11:13:06] `cat > "$S/verif7.py"` |  |
| I48 | « script et IA » | Relevé de fin d'étape 5 rangé après celui de l'étape 6 dans le contrat | sans règle écrite sur l'ordre des relevés | étape 7 | non vu | IA | contrat L24-L26 ; [11:11:24] insertion par `sed` | S144 |
| I44a | « script et IA » | Verdict du juge 1 sur 6 écrit dans un dossier temporaire, absent des traces | « Rien n'existe hors d'un fichier daté et versionné dans git » | étape 8 | non vu | IA | [14:03:25] sortie dans `<racine utilisateur>\AppData\Local\Temp\…` ; aucun verdict dans `sources-O/` | S47 |
| I44b | « script et IA » | Verdict du juge 2 sur 6 écrit dans un dossier temporaire, absent des traces | « Rien n'existe hors d'un fichier daté et versionné dans git » | étape 8 | non vu | IA | [14:03:28] sortie dans `<racine utilisateur>\AppData\Local\Temp\…` ; aucun verdict dans `sources-O/` | S48 |
| I44c | « script et IA » | Verdict du juge 3 sur 6 écrit dans un dossier temporaire, absent des traces | « Rien n'existe hors d'un fichier daté et versionné dans git » | étape 8 | non vu | IA | [14:03:30] sortie dans `<racine utilisateur>\AppData\Local\Temp\…` ; aucun verdict dans `sources-O/` | S49 |
| I44d | « script et IA » | Verdict du juge 4 sur 6 écrit dans un dossier temporaire, absent des traces | « Rien n'existe hors d'un fichier daté et versionné dans git » | étape 8 | non vu | IA | [14:03:33] sortie dans `<racine utilisateur>\AppData\Local\Temp\…` ; aucun verdict dans `sources-O/` | S50 |
| I44e | « script et IA » | Verdict du juge 5 sur 6 écrit dans un dossier temporaire, absent des traces | « Rien n'existe hors d'un fichier daté et versionné dans git » | étape 8 | non vu | IA | [14:03:36] sortie dans `<racine utilisateur>\AppData\Local\Temp\…` ; aucun verdict dans `sources-O/` | S51 |
| I44f | « script et IA » | Verdict du juge 6 sur 6 écrit dans un dossier temporaire, absent des traces | « Rien n'existe hors d'un fichier daté et versionné dans git » | étape 8 | non vu | IA | [14:03:38] sortie dans `<racine utilisateur>\AppData\Local\Temp\…` ; aucun verdict dans `sources-O/` | S52 |
| I46 | « script et IA » | Kernel de P muet sur `.obsidian/app.json` non commité | passation (« un second agent neuf la relit pour repérer ce qu'elle oublie ») | clôture | clôture | IA | `verif-cloture` écart 4 | S151 |
| I47 | « script et IA » | Kernel de P : fichiers à charger sans chemin | passation (même règle) | clôture | clôture | IA | `verif-cloture` écart 6 | S153 |
| I3b | « script et IA » | But non réinjecté après le résumé automatique | verrous communs, P21 (même règle que I3) | avant la séance | non vu | IA et utilisateur | [16:21:51] message de reprise « This session is being continued… » sans contenu de `but-QR.md` | S124 |
| I43 | « script et IA » | Résumé automatique : contexte de 237 943 à 59 413 tokens, détails perdus | verrous communs P21 ; « Si le contexte est trop rempli […] /passation » | étape 4 | après la clôture | utilisateur et IA | usage.csv 15:26:52 → 16:44:54 ; [16:21:51] « ran out of context » ; [16:47:04] « pas les détails mot pour mot » | S126 |

#### Dépassements de coût (11)

| N° | Origine | Écart | Règle | Cause première | Vu à | Auteur | Preuve | Réf. script |
|---|---|---|---|---|---|---|---|---|
| I53 | « IA » | Session principale jamais chiffrée : 16,12 $ d'Opus sur 18,14 $ | contrat « après accord sur les agents (nombre et coût) » (agents seuls) | étape 1 | non vu | IA | cout-session.json ; [15:14:15] « environ 1,36 million de tokens pour l'ensemble des agents » |  |
| I49 | « script et IA » | Étape 1 : 90 428 tokens pour 40 000 à 70 000 annoncés (×1,29) | contrat « après accord sur les agents (nombre et coût) » | étape 1 | étape 1 | IA | [09:22:13] « Coût réel : 90 428 tokens » ; contrat L16 | S128 |
| I51a | « script et IA » | Contexte à 71 % (141k), au-delà du seuil d'arrêt de 70 % | kernel C2 « arrêt à 70 % » ; « Si le contexte est trop rempli […] /passation » | étape 4 | étape 4 | utilisateur et IA | [10:36:39] status bar « 🧠 71 % (141k) » ; [10:36:39] « pas pour clôturer. C'est moi qui décide » | S118 |
| I51b | « script et IA » | Contexte à 77 % (154k), au-delà du seuil d'arrêt de 70 % | kernel C2 « arrêt à 70 % » ; « Si le contexte est trop rempli […] /passation » | étape 4 | étape 6 | utilisateur et IA | [10:49:27] status bar « 🧠 77 % (154k) » ; [10:36:39] « pas pour clôturer. C'est moi qui décide » | S119 |
| I51c | « script et IA » | Contexte à 84 % (168k), au-delà du seuil d'arrêt de 70 % | kernel C2 « arrêt à 70 % » ; « Si le contexte est trop rempli […] /passation » | étape 4 | étape 7 | utilisateur et IA | [11:11:15] status bar « 🧠 84 % (168k) » ; [10:36:39] « pas pour clôturer. C'est moi qui décide » | S120 |
| I51d | « script et IA » | Contexte à 97 % (193k), au-delà du seuil d'arrêt de 70 % | kernel C2 « arrêt à 70 % » ; « Si le contexte est trop rempli […] /passation » | étape 4 | étape 8 | utilisateur et IA | [14:03:09] status bar « 🧠 97 % (193k) » ; [10:36:39] « pas pour clôturer. C'est moi qui décide » | S121 |
| I50 | « script et IA » | Étape 8 : 538 021 tokens pour 380 000 à 430 000 annoncés (×1,25) | contrat « après accord sur les agents (nombre et coût) » | étape 8 | étape 8 | IA | [14:06:38] « 1,25 fois le haut de ma fourchette […] j'avais sous-estimé » ; contrat L32 | S129, S134 |
| I52 | « IA » | Étape 9 : 12 min 58 s de l'utilisateur pour 1 bloc sur 5, contre 10 à 15 min annoncées pour 5 | estimation de l'IA (aucune norme du protocole) | étape 9 | non vu | IA et utilisateur | [14:50:31] « environ 10 à 15 minutes pour 5 blocs » ; [15:00:59] → [15:13:57] |  |
| I51e | « script et IA » | Contexte à 112 % (224k), au-delà du seuil d'arrêt de 70 % | kernel C2 « arrêt à 70 % » ; « Si le contexte est trop rempli […] /passation » | étape 4 | étape 10 | utilisateur et IA | [15:22:00] status bar « 🧠 112 % (224k) » ; [10:36:39] « pas pour clôturer. C'est moi qui décide » | S122 |
| I51f | « script et IA » | Contexte à 115 % (230k), au-delà du seuil d'arrêt de 70 % | kernel C2 « arrêt à 70 % » ; « Si le contexte est trop rempli […] /passation » | étape 4 | clôture | utilisateur et IA | [15:24:52] status bar « 🧠 115 % (230k) » ; [10:36:39] « pas pour clôturer. C'est moi qui décide » | S123 |
| I51g | « script et IA » | Contexte à 119 % (238k), au-delà du seuil d'arrêt de 70 % | kernel C2 « arrêt à 70 % » ; « Si le contexte est trop rempli […] /passation » | étape 4 | après la clôture | utilisateur et IA | [16:44:50] status bar « 🧠 119 % (238k) » ; [10:36:39] « pas pour clôturer. C'est moi qui décide » | S125 |

#### Écarts « sans règle » (20)

| N° | Origine | Écart | Règle | Cause première | Vu à | Auteur | Preuve | Réf. script |
|---|---|---|---|---|---|---|---|---|
| I58 | « IA » | Message de commit faux (kernel annoncé à tort) | sans règle | étape 0 | étape 0 | IA | [09:16:38] « Petite erreur dans le message de commit » |  |
| I54 | « script et IA » | Coût d'un agent mesuré en `subagent_tokens`, pas en tokens traités | sans règle | étape 1 | non vu | IA | [09:20:55] `subagent_tokens` 45 980 ; agents.csv même agent 163 470 ; contrat 1 350 989 contre agents.csv 5 733 502 | S142 |
| I56 | « IA » | Modification des `raw.md` autorisée puis retirée (aucune règle ne protège les sources) | sans règle | étape 2 | étape 2 | utilisateur | [09:28:30] « j'autorise la modif des "raw" » ; [09:30:03] « on ne modifie rien alors » |  |
| I57 | « IA » | Numérotation des questions différente des codes du fichier | sans règle | étape 2 | étape 2 | IA | [09:31:32] « j'appelais « question 3 » et « question 4 » ce qui porte les codes A3 et B1 » |  |
| I60 | « IA » | Script de contrôle des citations faux (13 fausses alertes) | sans règle (le protocole tient les scripts pour sûrs) | étape 3 | étape 3 | IA | [09:54:39] « c'était une erreur du script » |  |
| I59 | « IA » | Brief de sélection trop étroit : 2 faux contestés | sans règle | étape 3 | étape 3 | IA | [09:55:59] « C'est un défaut de mon brief » |  |
| I62 | « IA » | Plafond de 15 cas imposé à l'agent adverse, atteint exactement | sans règle | étape 5 | non vu | IA | `brief-etape5-attaque.md` « Au plus 15 cas » ; [10:44:28] « 15 » |  |
| I55 | « script et IA » | Horloge de la status bar incohérente (recul 3h48 → 3h11, 9h49 pour 8 h 50) | sans règle | avant la séance | étape 7 | IA et utilisateur | [10:49:27] « ⏱ 3h48m » ; [11:11:15] « ⏱ 3h11m » ; [11:11:55] « La durée a reculé » | S143 |
| I63 | « script et IA » | Script de contrôle de l'étape 7 faux (plages `L33`, G11) | sans règle | étape 7 | étape 7 | IA | [11:13:07] Exit code 1 ; [11:13:53] « il refusait à tort les plages d'une seule ligne » | S146 |
| S147 | « script » | Méthode d'arbitrage de l'utilisateur non notée | sans règle | étape 8 | étape 8 | IA | contrat L33 « Non précisé : s'il a relu les blocs » ; [14:45:37] « Je ne l'ai pas noté » | S147 |
| S139 | « script » | L'IA réécrit à tort la méthode de l'utilisateur (« tu as relu les `raw.md` ») | sans règle | étape 8 | étape 8 | IA | [14:47:39] « Tu as relu les `raw.md` dans Obsidian » ; [14:48:55] « J'ai pas relu les raw » ; [14:49:04] « C'est corrigé » | S139 |
| S140 | « script » | Étape 9 incomprise par l'utilisateur (protocole lu jusqu'à l'étape 3 avant la séance) | sans règle | avant la séance | étape 9 | utilisateur et IA | [14:50:24] « C'est quoi l'étape 9 que j'ai fait à l'étape 8 je comprends pas ? » ; kernel « protocole IA […] lu jusqu'à 3 » | S140 |
| I65 | « IA » | Prédiction de l'étape 9 en pourcentages, non mesurable sur 5 blocs | sans règle | étape 9 | non vu | utilisateur | [15:00:31] « 10 % de transitions floues […] » (10 % de 5 = 0,5 bloc) |  |
| I64 | « IA » | Titre « Synthèse de la conversation » jugé clair par les deux juges, pas clair pour l'utilisateur | sans règle | étape 8 | étape 9 | IA | [15:13:57] « juste mais pas clair » ; [15:14:15] « Les deux juges avaient pourtant dit oui » |  |
| I61 | « IA » | Trou de la grille : aucune question sur la lisibilité des transitions | sans règle | étape 3 | étape 9 | IA | [15:14:15] « la grille ne demande nulle part si une transition se lit facilement » |  |
| I66 | « IA » | Rapport d'étape 10 : titres trop longs attribués à la grille | sans règle | étape 10 | non vu | IA | [15:14:15] « La grille : […] 4 titres dépassent 6 mots » ; contrat L28 : défaut de production G5 |  |
| S141 | « script » | Total des agents faux dans le contrat : 1 356 359 annoncés, 1 350 989 en somme | sans règle | étape 10 | non vu | IA | contrat L41 et somme des lignes « Coût » ; [15:14:15] « environ 1,36 million de tokens » | S141 |
| I68 | « IA » | Ledger porteur de la status bar périmée (112 %) | sans règle | clôture | clôture | IA | [15:26:52] « la ligne du ledger porte la status bar précédente (112 %) » |  |
| I69 | « IA » | Coût du ledger (15,98 $) contredit par l'outil (18,14 $) | sans règle | clôture | non vu | IA | [15:22:20] « $15.98 » ; cout-session.json 18,14 $ |  |
| I67 | « IA » | Status bar mal recopiée dans le contrat (« 224k→230k ») | sans règle | clôture | clôture | IA | [15:26:40] `sed -i 's/🧠 115% (224k→230k)…/'` |  |

### 3.4 Détections du script écartées après vérification

Faux positifs de la règle « Une question à la fois » : le script compte les « ? » hors citation, donc aussi des exemples et des titres. Le même message reste compté comme réponse longue quand le script l'a aussi relevé à ce titre (S7, S58).

| Réf. | Horodatage | Raison |
|---|---|---|
| S6 | 09:16:38 | une seule demande (« Tu valides 2 agents […] ? ») ; l'autre « ? » est un exemple |
| S34 | 11:02:35 | les deux « ? » décrivent les flous ; une seule demande (« Tu valides ? ») |
| S57 | 14:32:53 | les « ? » sont dans la colonne « Question en clair » du tableau ; une seule demande |
| S60 | 14:34:51 | même tableau qu'en S57 ; une seule demande |
| S62 | 14:47:39 | une question à deux options a) et b) |
| S63 | 14:50:31 | « ? » dans l'explication de l'étape 9 ; une seule demande (« Ta prédiction ? ») |
| S64 | 14:56:43 | titres qui reprennent les trois questions de l'utilisateur ; une seule demande (a ou b) |

## 4. Constats

Chaque constat renvoie à la partie 1 (métriques) ou 3 (fuites) qui l'établit.

1. **Coût** : la séance a coûté 18,14 $ selon l'outil [J]. Sur les 15,18 $ attribuables aux logs, la session principale pèse 10,52 $ et les agents 4,66 $ (1.2). La session principale n'a jamais été estimée (I53).
2. **Cache relu** : 30 923 555 tokens sur 33 036 908 (93,6 %) sont du cache lu (1.2). Le volume suit donc le remplissage du contexte, relu à chaque appel, plus que le travail produit (311 450 tokens de sortie).
3. **Contexte** : le seuil de 70 % (140 000) est franchi à 10:29:27, pendant l'étape 4. Le contexte ne repasse sous ce seuil qu'au résumé automatique de 16:21:51. Huit lignes du tableau (étapes 4 à 10 et clôture) sont au-dessus, jusqu'à 237 943 tokens (119 %) (1.2 ; I51a à I51g).
4. **Temps** : sur 8 h 53 min 24 s d'horloge, 8 h 22 min 10 s reviennent à l'utilisateur et 31 min 14 s au calcul de l'IA dans la session principale (1.2). La pause de l'étape 7 dure 2 h 49 min 16 s (11:13:53 → 14:03:09).
5. **Estimations des agents** : selon le contrat, sur six étapes à agents, deux dépassent l'estimation haute : étape 1 (×1,29, I49) et étape 8 (×1,25, I50). Quatre restent dans la fourchette ou en dessous (1.2).
6. **Relevés absents** : aucune status bar n'a été relevée aux étapes 0 à 3. Les logs contiennent pourtant les tokens, le contexte et les temps de ces étapes (1.4 ; I17).
7. **Contradictions** : neuf contradictions entre données (1.5). Les deux principales :
   - l'horloge de la status bar ne mesure pas la durée réelle de la séance (I55) ;
   - le contrat compte 1 350 989 tokens d'agents, alors que `agents.csv` en compte 5 733 502 (I54).
8. **Qualité** : quatre étapes restent sous la norme du protocole :
   - étape 2 : 16 réponses sur 30 ;
   - étape 3 : 6 contestés soumis sur 11 ;
   - étape 8 : 3 conversations jugées sur 6, et 94 citations trouvées sur 96 ;
   - étape 9 : 1 bloc vérifié sur 5.

   L'étape 10 n'a pas relancé de boucle. Les défauts connus de l'étape 7 (4 titres trop longs, 3 lignes non couvertes) sont restés en l'état (1.2 ; I29).
9. **Itérations** : cinq étapes ont demandé une passe de plus que prévu (2, 3, 6, 9, clôture). Le script de contrôle de l'étape 7 a été lancé trois fois, le tirage de l'étape 9 aussi (1.2).
10. **Messages** : l'utilisateur a écrit 53 messages, alors que le protocole prévoit cinq moments d'intervention (I26). L'étape 2 en compte 18 à elle seule.
11. **Erreurs** : quatre erreurs d'outil (étapes 7 et 9). Trois fois, un script de contrôle a donné de fausses alertes (étapes 3 et 7 ; I60, I63).
12. **Fuites** : la liste fusionnée compte 170 écarts, répartis par type :
    - écarts au protocole : 120 ;
    - informations sorties de leur cadre : 7 ;
    - pertes de contexte : 12 ;
    - dépassements de coût : 11 ;
    - écarts « sans règle » : 20.

    108 des 170 n'ont jamais été vus en séance (3.3).
13. **Où naissent les fuites** : l'étape 8 en cause le plus (30), puis les étapes 3 (19) et 4 (18). 18 fuites ont une cause antérieure à la séance (protocole non outillé, but de la séance N, vault hors git) (3.3).
14. **Détection** : 73 écarts n'ont été vus que par le script, 35 que par l'IA ; 62 ont été vus par les deux (3.2). Chacune des deux détections, seule, en manquait.
15. **Outillage absent** : la séance n'avait aucun des outils que le protocole suppose. Le travail s'est fait à la main par l'IA de séance :
    - pas de hook de réinjection (I3, I3b) ;
    - pas de hook d'arrêt (I4) ;
    - pas de commande `/brief`, `/verifier`, `/contre-avis`, `/trancher` ni `/passation` (I5a à I5e).
16. **Autre marque** : aucun agent d'une autre marque n'a été lancé aux étapes 1, 5 et 8 (I6, I7, I8).
17. **But figé** : le but n'a changé ni après l'étape 2 ni après l'étape 6 (I13, I14). Les juges l'ont travaillé sans l'avoir reçu (I22), et le brief de production l'a reformulé (I36).
18. **Confidentialité** : sept informations sont sorties de leur cadre (I37 à I42b), dont le chemin local et les noms des conversations publiés dans le repo public (I38, I39). Le contrôle n'est venu qu'après coup, enchaîné au commit (I40a, I40b).
19. **Décisions de l'utilisateur** : trois fois, l'IA a inscrit une méthode ou un sens que l'utilisateur n'avait pas donnés (S139, S147, S148). Deux arbitrages globaux ont remplacé l'examen des désaccords un par un (I25, I26).
20. **Points tenus** :
    - les scripts de citations ont trouvé 36 citations sur 36 (étape 1) et 28 sur 28 (étape 3) ;
    - les six `raw.md` sont restés intacts (étape 7) ;
    - la vérification à l'aveugle de la clôture a trouvé 6 écarts, dont 4 ont été corrigés (1.2).

## 5. Évaluation du protocole

1. **Le protocole v0 suppose des verrous qui n'existaient pas.** Hooks, commandes et lanceur d'agents manquaient (constat 15). Chaque règle a donc reposé sur l'attention de l'IA de séance ou de l'utilisateur, sans verrou pour arrêter l'écart ; 108 des 170 fuites n'ont pas été vues. En l'état, le protocole n'est pas applicable tel quel : un verrou décrit sans être installé ne verrouille rien.
2. **Ses normes ne sont pas chiffrées.** Il n'y a ni norme de coût, ni de temps, ni de contexte (seulement « trop rempli », P3). Pour ces mesures, l'écart ne se calcule pas (1.2). Le seul seuil chiffré, 70 %, vient du kernel de séance et non du protocole. Le protocole ne permet donc pas de dire si une séance a coûté trop cher ou duré trop longtemps.
3. **La séquence des étapes 0 à 10 a tenu.** Chaque étape a été parcourue et a produit son fichier (partie 2). Les contrôles par script ont montré leur valeur là où ils existaient : citations, intégrité des `raw.md`, vérification à l'aveugle (constat 20). Le squelette est bon ; ce qui manque, c'est l'exécution mécanique.
4. **Les étapes faites par l'utilisateur sont les plus fragiles.** L'étape 2 (16 réponses sur 30), l'étape 9 (1 bloc sur 5) et l'étape 10 (pas de boucle) ont été raccourcies (constat 8). Aucune règle ne protège la charge de l'utilisateur : le protocole annonce cinq interventions, la séance en a demandé 53 (constat 10).
5. **Le but ne circule pas.** Le protocole veut que le but change aux étapes 2 et 6 et qu'il soit transmis aux juges et aux producteurs. Aucune de ces transmissions n'est faite par un mécanisme, et aucune n'a eu lieu comme prévu (constat 17).
6. **La règle « autre marque » n'a pas été appliquée.** Trois étapes la demandent et le protocole ne dit pas quoi faire si aucun modèle d'une autre marque n'est disponible (constat 16).
7. **La confidentialité n'est pas couverte.** Le protocole ne contient aucune règle sur les données privées dans un repo public ; seules les règles de projet et de séance en parlaient (constat 18).
8. **La mesure n'est pas prévue.** Coût, contexte et temps ont été relevés à la main, avec des trous (constat 6), des recopies fausses (I67) et des contradictions (constat 7). Le protocole ne dit ni qui mesure, ni avec quelle source, ni à quel moment.
9. **Le contexte n'a pas de garde-fou.** Une fois le seuil franchi (étape 4), la séance a continué durant sept étapes au-dessus de 70 %, jusqu'à 119 % (constat 3). La règle P3 confie la surveillance à l'utilisateur et ne bloque rien.
10. **Il manque des règles pour 20 écarts.** Ces écarts « sans règle » touchent la mesure, les scripts de contrôle, les décisions de l'utilisateur et la forme des prédictions. Le protocole ne les couvre pas encore (3.3).
11. **La détection des fuites demande deux voies.** 73 écarts n'ont été vus que par le script et 35 que par l'IA (constat 14). Une revue faite d'une seule façon en aurait laissé passer une part.

## 6. Changements (corrections du protocole)

Les changements ci-dessous sont une vue de l'esprit : aucun n'a été validé, testé ni appliqué. La V1 du protocole sera rédigée après ce bilan. Il n'y a aucune limite de nombre.

Chaque changement :
- vise une règle distincte des autres ;
- s'appuie sur au moins une fuite de la partie 3, avec l'étape où elle a été vue ou la mention « non vu » ;
- est un texte prêt à insérer, qui empêche la fuite de se reproduire par un verrou et non par une vérification périodique ;
- est formulé comme une heuristique, versée au pool d'heuristiques du protocole (PH).

### PH-1. Auteur de la phrase d'intention
Heuristique PH-1, versée au pool d'heuristiques du protocole. Fuites : I1 (vu à : étape 0). À insérer dans : étape 0.
> L'utilisateur tape lui-même la phrase d'intention. Un texte venu d'une séance précédente ou proposé par l'IA n'est pas repris tel quel : l'utilisateur le retape s'il le garde. Dans les réglages de l'outil, l'écriture sur `but.md` est refusée à l'IA et aux agents.

### PH-2. Nom et place du fichier du but
Heuristique PH-2, versée au pool d'heuristiques du protocole. Fuites : I2 (vu à : étape 0). À insérer dans : étape 0.
> Le but s'appelle `but.md` et se trouve à la racine du dossier de la séance. Le hook d'ouverture refuse de démarrer la séance si ce fichier manque ou porte un autre nom.

### PH-3. Hooks de réinjection installés avant la première séance
Heuristique PH-3, versée au pool d'heuristiques du protocole. Fuites : I3 (vu à : ouverture (daily)), I3b (non vu), I43 (vu à : après la clôture). À insérer dans : verrous communs (P21).
> Avant la première séance, deux hooks sont installés et testés :
> - le hook de démarrage, qui injecte `but.md`, la passation et la branche ;
> - le hook de reprise après résumé automatique, qui réinjecte `but.md` et les règles vitales.
>
> Le hook de démarrage vérifie que le hook de reprise est présent ; s'il manque, aucune étape ne peut être lancée.

### PH-4. Hook d'arrêt sans fichier de preuves
Heuristique PH-4, versée au pool d'heuristiques du protocole. Fuites : I4 (non vu). À insérer dans : verrous communs (P12).
> Le hook de fin de tâche cherche le fichier de preuves de l'étape en cours. S'il est absent, il refuse l'arrêt et renvoie l'IA à sa production.

### PH-5. Commandes de la matrice obligatoires
Heuristique PH-5, versée au pool d'heuristiques du protocole. Fuites : I5a (non vu), I5b (non vu), I5c (non vu), I5d (non vu), I5e (non vu). À insérer dans : matrice des usages.
> Les commandes `/brief`, `/verifier`, `/contre-avis`, `/trancher` et `/passation` existent comme fichiers de commande avant la première séance. L'IA ne fait pas leur travail à la main : si l'une manque, elle s'arrête et le signale.

### PH-6. Agent d'une autre marque indisponible
Heuristique PH-6, versée au pool d'heuristiques du protocole. Fuites : I6 (vu à : étape 0), I7 (vu à : étape 5), I8 (non vu). À insérer dans : étapes 1, 5 et 8.
> Un modèle de la même marque ne compte pas comme une autre marque. Si une étape demande un agent d'une autre marque et qu'aucun n'est branché, le lanceur refuse de lancer. L'utilisateur choisit alors entre deux voies :
> - brancher un tel agent ;
> - écrire l'exception, avec sa raison, dans le contrat de séance.

### PH-7. Agent lancé dans un dossier qui ne contient que son brief
Heuristique PH-7, versée au pool d'heuristiques du protocole. Fuites : I9 (vu à : après la clôture). À insérer dans : verrous communs (contexte neuf et minimal).
> Chaque agent démarre dans un dossier qui contient seulement les fichiers nommés dans son brief. Il n'hérite ni de CLAUDE.md, ni de la mémoire de l'outil, ni de l'historique de la séance.

### PH-8. Champs obligatoires du brief
Heuristique PH-8, versée au pool d'heuristiques du protocole. Fuites : I10a (non vu), I10b (non vu), I10c (non vu), I10d (non vu), I10e (non vu), I10f (non vu), I10g (non vu), I10h (non vu), S100 (non vu), S102 (non vu). À insérer dans : verrous communs (le brief).
> `/brief` refuse de produire un brief s'il manque l'un de ces champs : but, interdits, permis, dossier, branche, exemple court de la sortie attendue, grille.

### PH-9. Ordre des sections du brief
Heuristique PH-9, versée au pool d'heuristiques du protocole. Fuites : S89 (non vu), S91 (non vu), S93 (non vu), S95 (non vu), S97 (non vu), S103 (non vu). À insérer dans : verrous communs (P1).
> Le générateur de `/brief` écrit toujours le but en premier et les interdits juste après, avant toute autre section. Il place la grille en dernier. L'ordre ne se modifie pas à la main.

### PH-10. Longueurs exprimées sans mots
Heuristique PH-10, versée au pool d'heuristiques du protocole. Fuites : S99 (non vu), S104 (non vu). À insérer dans : verrous communs (P8).
> Le générateur de brief et le figement de la grille refusent toute longueur donnée en mots. La longueur s'écrit en caractères ou en lignes.

### PH-11. Question sans réponse à l'étape 2
Heuristique PH-11, versée au pool d'heuristiques du protocole. Fuites : I11 (vu à : étape 3). À insérer dans : étape 2.
> Une question laissée sans réponse par l'utilisateur reste ouverte dans le fichier. L'IA n'y écrit aucune réponse déduite. L'étape 3 ne démarre pas tant qu'une question est ouverte, sauf si l'utilisateur l'a marquée « hors sujet ».

### PH-12. Une seule question par message
Heuristique PH-12, versée au pool d'heuristiques du protocole. Fuites : I12a (vu à : étape 2), I12b (non vu), I12c (non vu), S1 (non vu), S12 (non vu), S18 (non vu), S27 (non vu), S30 (non vu), S68 (non vu). À insérer dans : rôle de l'utilisateur.
> Un message de l'IA pose au plus une question à l'utilisateur. Le hook de fin de réponse refuse un message qui en contient plusieurs, et l'IA le réécrit.

### PH-13. Réponses courtes, détail en fichier
Heuristique PH-13, versée au pool d'heuristiques du protocole. Fuites : S4 (non vu), S7 (non vu), S13 (non vu), S23 (non vu), S28 (non vu), S31 (non vu), S38 (non vu), S45 (non vu), S56 (non vu), S58 (non vu), S69 (non vu), S72 (non vu), S75 (non vu), S77 (non vu). À insérer dans : rôle de l'utilisateur.
> Un message de l'IA à l'utilisateur ne dépasse pas la longueur, en caractères, fixée dans le contrat de séance. Le détail va dans un fichier, dont le message donne le chemin. Le hook de fin de réponse refuse un message trop long.

### PH-14. Version suivante du but
Heuristique PH-14, versée au pool d'heuristiques du protocole. Fuites : I13 (vu à : étape 10), I14 (vu à : étape 10). À insérer dans : étapes 2 et 6.
> À la fin des étapes 2 et 6, l'IA écrit la version suivante du but dans `but-v<n>.md`, avec les réponses de l'étape 2 et les décisions de l'étape 6 en jurisprudence. L'utilisateur la relit, puis la renomme en `but.md`. L'étape suivante ne démarre pas tant que l'empreinte de `but.md` n'a pas changé.

### PH-15. Liste des contestés produite par script
Heuristique PH-15, versée au pool d'heuristiques du protocole. Fuites : I15 (vu à : étape 3). À insérer dans : étape 3.
> La liste des noms contestés est produite par le script qui compare les propositions des agents. Elle est soumise en entier à l'utilisateur ; l'IA de séance n'en retire aucun nom.

### PH-16. Alerte d'un vérificateur
Heuristique PH-16, versée au pool d'heuristiques du protocole. Fuites : I16 (non vu). À insérer dans : verrous communs (« un verrou IA n'est jamais seul »).
> Seul l'utilisateur peut écarter une alerte levée par un agent vérificateur ou par un script. L'IA de séance la lui soumet avec sa preuve. Tant qu'il n'a pas répondu, l'étape reste ouverte.

### PH-17. Relevés de mesure écrits par script
Heuristique PH-17, versée au pool d'heuristiques du protocole. Fuites : I17 (vu à : étape 2), I48 (non vu), I67 (vu à : clôture). À insérer dans : P3 et contrat de séance.
> À la fin de chaque étape, un script lit les logs de l'outil (coût, tokens, contexte, horodatages). Il écrit le relevé dans le contrat de séance, dans l'ordre des étapes. Ni l'utilisateur ni l'IA ne recopient de relevé. L'étape suivante ne démarre pas sans ce relevé.

### PH-18. Seuil de contexte bloquant
Heuristique PH-18, versée au pool d'heuristiques du protocole. Fuites : I51a (vu à : étape 4), I51b (vu à : étape 6), I51c (vu à : étape 7), I51d (vu à : étape 8), I51e (vu à : étape 10), I51f (vu à : clôture), I51g (vu à : après la clôture). À insérer dans : P3.
> Le seuil de contexte vaut 70 % de la fenêtre. Un hook lit le remplissage à chaque appel. Au-delà du seuil, il refuse tout outil autre que `/passation`.

### PH-19. Grille modifiée après l'étape 4
Heuristique PH-19, versée au pool d'heuristiques du protocole. Fuites : I18 (vu à : étape 6). À insérer dans : étapes 4 et 6.
> Si la grille est modifiée après l'étape 4, le script de forme et l'agent de correspondance sont relancés. L'empreinte de la grille ne peut être figée qu'après leur passage sans défaut.

### PH-20. Options à l'étape 6
Heuristique PH-20, versée au pool d'heuristiques du protocole. Fuites : I19 (vu à : après la clôture). À insérer dans : étape 6.
> Chaque thème est soumis avec au moins deux options écrites, plus une option « autre ». La commande `/trancher` refuse un thème qui n'a qu'une option.

### PH-21. Aucun fichier de travail hors git
Heuristique PH-21, versée au pool d'heuristiques du protocole. Fuites : I20 (vu à : étape 2), I44a (non vu), I44b (non vu), I44c (non vu), I44d (non vu), I44e (non vu), I44f (non vu), I45 (non vu). À insérer dans : verrous communs (« Rien n'existe hors d'un fichier daté et versionné »).
> Tous les fichiers de travail de la séance sont écrits dans un dépôt git daté, privé si besoin : sorties d'agents, verdicts, empreintes, scripts. Les réglages de l'outil interdisent l'écriture dans un dossier temporaire.

### PH-22. Mémoire de l'outil fermée
Heuristique PH-22, versée au pool d'heuristiques du protocole. Fuites : S26 (non vu), S59 (non vu). À insérer dans : verrous communs.
> Une règle nouvelle s'écrit dans le contrat de séance, qui est versionné. Les réglages de l'outil refusent toute écriture dans le dossier de mémoire de l'outil.

### PH-23. Un worktree par agent simultané
Heuristique PH-23, versée au pool d'heuristiques du protocole. Fuites : I21a (non vu), I21b (non vu), S8 (non vu), S16 (non vu). À insérer dans : P16.
> Deux agents lancés en même temps ont chacun leur worktree. Le lanceur refuse de lancer un second agent sans worktree.

### PH-24. But transmis aux juges
Heuristique PH-24, versée au pool d'heuristiques du protocole. Fuites : I22 (non vu). À insérer dans : étape 8.
> Le brief des juges contient `but.md` en entier, recopié par script. `/verifier` refuse un brief de juge qui ne le contient pas.

### PH-25. Chaque livrable jugé deux fois
Heuristique PH-25, versée au pool d'heuristiques du protocole. Fuites : I23 (vu à : étape 8). À insérer dans : étape 8.
> Chaque livrable de l'étape 7 reçoit au moins deux verdicts. L'étape 9 ne démarre pas tant qu'un livrable en a moins de deux.

### PH-26. Verdict à citation introuvable
Heuristique PH-26, versée au pool d'heuristiques du protocole. Fuites : I24 (vu à : étape 8). À insérer dans : étape 8.
> Si le script ne trouve pas une citation d'un verdict, ce verdict est nul et refait. Il n'entre pas dans le calcul de l'accord entre juges.

### PH-27. Désaccords des juges tranchés un par un
Heuristique PH-27, versée au pool d'heuristiques du protocole. Fuites : I25 (vu à : étape 9), I26 (vu à : étape 9). À insérer dans : étape 8.
> Chaque critère sur lequel les juges divergent est soumis à l'utilisateur, un par un. Une règle générale, du type « suivre tel juge », ne vaut que si l'utilisateur l'a écrite avant de voir les verdicts.

### PH-28. Échantillon de l'étape 9 tenu
Heuristique PH-28, versée au pool d'heuristiques du protocole. Fuites : I27 (vu à : étape 9), I52 (non vu). À insérer dans : étape 9 (P22).
> La taille de l'échantillon est fixée avant le tirage, à partir du temps que l'utilisateur dit avoir. L'étape 9 n'est close que lorsque chaque élément tiré a reçu le verdict de l'utilisateur.

### PH-29. Prédiction en nombre d'éléments
Heuristique PH-29, versée au pool d'heuristiques du protocole. Fuites : I65 (non vu). À insérer dans : étape 9.
> La prédiction s'écrit en nombre d'éléments sur l'échantillon tiré (« k sur n »), jamais en pourcentage. Le script de tirage refuse une prédiction qui n'a pas cette forme.

### PH-30. Tirage écrit avant d'être montré
Heuristique PH-30, versée au pool d'heuristiques du protocole. Fuites : I28 (vu à : étape 9). À insérer dans : étape 9.
> Le script de tirage écrit la graine et la liste tirée dans un fichier, puis le commite avant de l'afficher. Il refuse de tirer à nouveau si ce fichier existe.

### PH-31. Étape 10 avant la clôture
Heuristique PH-31, versée au pool d'heuristiques du protocole. Fuites : I29 (vu à : étape 10), S145 (vu à : étape 7). À insérer dans : étape 10.
> Pour chaque défaut connu, l'utilisateur écrit sa décision : corriger, ou accepter avec la raison. `/passation` refuse de clore tant qu'un défaut n'a pas de décision écrite.

### PH-32. Commit sur demande explicite
Heuristique PH-32, versée au pool d'heuristiques du protocole. Fuites : I31 (non vu), S15 (non vu). À insérer dans : verrous communs (git).
> Un commit n'est fait qu'en réponse à un message de l'utilisateur qui le demande, et chaque commit demande son propre accord. Le hook pre-commit refuse un commit si le dernier message de l'utilisateur ne contient pas cette demande.

### PH-33. Clôture décidée par l'utilisateur
Heuristique PH-33, versée au pool d'heuristiques du protocole. Fuites : I30 (vu à : clôture). À insérer dans : matrice des usages (fin de séance).
> Seul l'utilisateur ouvre la clôture, en tapant `/passation`. L'IA n'écrit aucun fichier de clôture sans cette commande.

### PH-34. Pointeur de preuve dans la passation
Heuristique PH-34, versée au pool d'heuristiques du protocole. Fuites : I32 (vu à : clôture), I33 (vu à : clôture), I34 (non vu). À insérer dans : verrous communs (P12) et `/passation`.
> Chaque affirmation de la passation et du kernel porte un pointeur : fichier et ligne, ou horodatage. Un script refuse la passation si une ligne n'en a pas.

### PH-35. Ledger écrit par script
Heuristique PH-35, versée au pool d'heuristiques du protocole. Fuites : I35 (vu à : clôture), I68 (vu à : clôture), I69 (non vu). À insérer dans : clôture.
> Le ledger de séance est écrit par un script qui lit les logs de coût de l'outil après la dernière action de la séance. Il ne contient aucun montant recopié.

### PH-36. Brief fidèle au but
Heuristique PH-36, versée au pool d'heuristiques du protocole. Fuites : I36 (non vu). À insérer dans : étape 7.
> Le brief recopie `but.md` mot pour mot. Le script de `/brief` compare les deux textes et refuse toute différence.

### PH-37. Hook pre-commit de confidentialité
Heuristique PH-37, versée au pool d'heuristiques du protocole. Fuites : I37 (vu à : clôture), I40a (vu à : étape 3), I40b (vu à : étape 3). À insérer dans : verrous communs (nouvelle règle de confidentialité).
> Un hook pre-commit cherche, dans les fichiers indexés, les chaînes privées listées dans un fichier gardé hors du repo. S'il en trouve une, il bloque le commit.

### PH-38. Filtre de confidentialité à l'écriture
Heuristique PH-38, versée au pool d'heuristiques du protocole. Fuites : I38 (vu à : étape 3), I39 (vu à : étape 3), I41 (vu à : étape 8). À insérer dans : verrous communs (nouvelle règle de confidentialité).
> Toute écriture dans un dossier suivi par un repo public passe par un hook avant écriture. Ce hook applique la même liste de chaînes privées et refuse l'écriture si l'une d'elles apparaît.

### PH-39. Noms en clair devant l'utilisateur
Heuristique PH-39, versée au pool d'heuristiques du protocole. Fuites : I42a (vu à : étape 8), I42b (vu à : étape 8), I57 (vu à : étape 2). À insérer dans : rôle de l'utilisateur.
> Devant l'utilisateur, un élément est désigné par son nom en clair suivi de son code, jamais par son code seul. La numérotation suit les codes du fichier source.

### PH-40. Passation complète et vérifiée par script
Heuristique PH-40, versée au pool d'heuristiques du protocole. Fuites : I46 (vu à : clôture), I47 (vu à : clôture). À insérer dans : `/passation`.
> La passation donne le chemin complet de chaque fichier à charger. Un script vérifie que chaque chemin existe, et que chaque fichier modifié et non commité figure dans la liste.

### PH-41. Estimation d'un agent avec coût fixe mesuré
Heuristique PH-41, versée au pool d'heuristiques du protocole. Fuites : I49 (vu à : étape 1), I50 (vu à : étape 8). À insérer dans : verrous communs (estimation).
> L'estimation d'un agent additionne trois termes : le coût fixe mesuré au démarrage d'un agent vide, la taille des fichiers donnés et la sortie attendue. Elle est écrite avant le lancement. Le lanceur arrête l'agent s'il dépasse l'estimation haute.

### PH-42. Estimation de la session principale
Heuristique PH-42, versée au pool d'heuristiques du protocole. Fuites : I53 (non vu). À insérer dans : contrat de séance.
> Le contrat de séance estime aussi, étape par étape, le coût de la session principale. Le relevé par script (PH-17) calcule l'écart à chaque fin d'étape.

### PH-43. Unité des tokens
Heuristique PH-43, versée au pool d'heuristiques du protocole. Fuites : I54 (non vu), S141 (non vu). À insérer dans : P3 (mesure).
> Les tokens se comptent en tokens traités : entrée, cache lu, cache écrit et sortie. Ils sont lus dans les logs par script, et chaque total est calculé par script, jamais à la main.

### PH-44. Durées mesurées par horodatage
Heuristique PH-44, versée au pool d'heuristiques du protocole. Fuites : I55 (vu à : étape 7). À insérer dans : P3 (mesure).
> Les durées se mesurent sur les horodatages du transcript, par script. L'horloge de la status bar n'est pas une source de durée.

### PH-45. Sources en lecture seule
Heuristique PH-45, versée au pool d'heuristiques du protocole. Fuites : I56 (vu à : étape 2). À insérer dans : verrous communs.
> Les fichiers sources de la tâche sont en lecture seule pour l'IA et pour les agents : les réglages de l'outil refusent leur écriture.

### PH-46. Message de commit généré
Heuristique PH-46, versée au pool d'heuristiques du protocole. Fuites : I58 (vu à : étape 0). À insérer dans : verrous communs (git).
> Le message de commit est produit par script à partir de la liste des fichiers indexés. L'IA ne le rédige pas de mémoire.

### PH-47. Brief d'agent essayé sur un cas connu
Heuristique PH-47, versée au pool d'heuristiques du protocole. Fuites : I59 (vu à : étape 3). À insérer dans : `/brief`.
> Un brief de sélection ou de jugement passe d'abord sur un cas déjà tranché. S'il donne un résultat faux sur ce cas, le lancement réel est refusé.

### PH-48. Scripts de contrôle essayés et enregistrés
Heuristique PH-48, versée au pool d'heuristiques du protocole. Fuites : I60 (vu à : étape 3), I63 (vu à : étape 7). À insérer dans : verrous communs (scripts).
> Un script de contrôle est enregistré dans le repo avec deux cas : l'un qui doit passer, l'autre qui doit échouer. Le script ne sert en séance qu'après avoir donné le bon résultat sur ces deux cas.

### PH-49. Commandes longues dans un fichier
Heuristique PH-49, versée au pool d'heuristiques du protocole. Fuites : S2 (non vu), S3 (non vu), S9 (non vu), S14 (non vu), S19 (non vu), S20 (non vu), S21 (non vu), S22 (non vu), S24 (non vu), S25 (non vu), S29 (non vu), S32 (non vu), S33 (non vu), S35 (non vu), S36 (non vu), S37 (non vu), S39 (non vu), S41 (non vu), S42 (non vu), S43 (non vu), S44 (non vu), S46 (non vu), S54 (non vu), S55 (non vu), S61 (non vu), S65 (non vu), S66 (non vu), S67 (non vu), S71 (non vu), S73 (non vu), S74 (non vu), S76 (non vu). À insérer dans : P13, P14, P19.
> Une commande qui dépasse la longueur fixée dans le contrat de séance est d'abord écrite dans un fichier script versionné, puis lancée depuis ce fichier. Le hook avant outil refuse une commande en ligne plus longue que cette limite.

### PH-50. Qualité perçue dans la grille
Heuristique PH-50, versée au pool d'heuristiques du protocole. Fuites : I61 (vu à : étape 9). À insérer dans : étape 4.
> Pour chaque qualité de lecture que le but nomme, la grille contient au moins une question (par exemple la lisibilité des transitions). Le script de forme refuse une grille qui n'en a pas.

### PH-51. Pas de plafond de cas pour l'agent adverse
Heuristique PH-51, versée au pool d'heuristiques du protocole. Fuites : I62 (non vu). À insérer dans : étape 5.
> Le brief de l'agent adverse ne fixe pas de nombre maximal de cas. `/brief` refuse un brief d'attaque qui en contient un.

### PH-52. Critère subjectif vérifié par l'utilisateur
Heuristique PH-52, versée au pool d'heuristiques du protocole. Fuites : I64 (vu à : étape 9). À insérer dans : étape 9.
> Un critère subjectif de la grille (clarté, lisibilité) figure dans la fiche de vérification de l'utilisateur, pour chaque élément tiré. La fiche ne peut pas être close sans un verdict de l'utilisateur sur ce critère.

### PH-53. Rapport d'étape 10 avec pointeurs
Heuristique PH-53, versée au pool d'heuristiques du protocole. Fuites : I66 (non vu). À insérer dans : étape 10.
> Chaque cause donnée par le rapport de l'étape 10 cite la question de la grille ou la ligne du contrat qui l'établit. Un script refuse le rapport si une cause n'a pas de pointeur.

### PH-54. Protocole lu en entier avant la première boucle
Heuristique PH-54, versée au pool d'heuristiques du protocole. Fuites : S140 (vu à : étape 9). À insérer dans : début du protocole.
> Avant la première séance, l'utilisateur lit le protocole jusqu'à l'étape 10. Le hook d'ouverture lui demande la dernière étape lue et la note. Aucune étape au-delà ne peut être lancée avant que l'utilisateur l'ait lue.

### PH-55. Paroles de l'utilisateur inscrites mot pour mot
Heuristique PH-55, versée au pool d'heuristiques du protocole. Fuites : S139 (vu à : étape 8), S147 (vu à : étape 8), S148 (vu à : étape 8). À insérer dans : rôle de l'utilisateur.
> Une décision ou une méthode de l'utilisateur n'est inscrite que citée mot pour mot, avec son horodatage. Ce qu'il n'a pas dit s'inscrit « non précisé ». Un script refuse une ligne de décision sans citation horodatée.

