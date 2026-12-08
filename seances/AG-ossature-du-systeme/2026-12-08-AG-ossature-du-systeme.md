# Séance AG : ossature du système, étape par étape (2026-12-08)

Micro but (mots de l'utilisateur) : `micro/2026-12-08-AG.md`. Suit la séance AF dans la même conversation.

## Contrat (validé par l'utilisateur : « GOOOOOOOOOOOOO »)

« Aujourd'hui je fais bâtir l'ossature du système, de l'horizon à la mise en œuvre avec Claude Code, par des agents vierges, pour ["une version 1 du SaaS du système"], c'est fait quand un fichier daté donne au moins 15 étapes, chacune avec sa fuite, son contrôle, son repo, son linéage et son lien Scrum, et que chaque notion de l'utilisateur y est reliée. »

Notions de l'utilisateur (ses mots, extraits de son message) : `notions.json` (24).

DoD :
1. Au moins 15 étapes ["Si y'a pas au moins 15 étapes c'est que c'est pas ça"] (script).
2. Chaque étape dit si elle est déterministe ou passe par un agent, et pour un agent nomme la fuite et le contrôle ["dès que ça utilise un agent conversationnel, il y a de la fuite"] (script : champs remplis).
3. Les 24 notions sont reliées à au moins une étape, selon 2 juges à l'aveugle ["avec les notions que je veux"] (compté par script).
4. Les producteurs n'ont pas vu l'ossature de l'IA (34 étapes, proposée dans la conversation) ["sans contamination"] : leurs entrées sont listées et commitées.
5. L'utilisateur dit oui.

## Équipe et contrôles

- 1 agent web : Scrum Guide 2020 (source publique). Contrôle de forme : la source lue est nommée.
- 4 producteurs vierges (2 Opus, 2 Sonnet). Entrées : horizon 2026-12-05, micro AG, système v2 (`seances/AF-assembler-vault-et-travaux/2026-12-08-AF-systeme-v2.md`), Scrum Guide. Pas l'ossature de l'IA.
- 1 fusion (Opus) : les 4 ossatures + celle de l'IA → ossature v2 ; chaque étape cite les producteurs qui l'ont.
- 2 juges (Opus, Sonnet) à l'aveugle : notion ↔ étapes de l'ossature v2 ; compté par script.
- Erreur en cascade : une notion oubliée par la fusion → absente du SaaS. Parade : couverture des 24 notions par 2 juges.
- Coût estimé : 8 agents, ~5 $ (3 à 8 $).

## Résultat (en attente du oui de l'utilisateur)

Livrable : `2026-12-08-AG-ossature-v2.md` (lisible) et `ossature-v2.json` (pour le SaaS). Ossature de l'IA : `ossature-ia.txt`, vue seulement par la fusion ; ordre anonyme : `fusion-ordre.json`.

| Étape | Agents | Coût | Contrôle |
|---|---|---|---|
| Scrum Guide par agent web | 1 | 0,03 $ | échec (résumé seulement) → texte officiel téléchargé par script (scrumguides.org, CC BY-SA 4.0) |
| 4 producteurs vierges | 4 | 2,11 $ | 30 à 39 étapes chacun ; champs complets ; étape agent ⇒ fuite + contrôle (script) |
| Fusion (5 ossatures anonymes) | 1 | 1,75 $ | 48 étapes, 19 transverses ; 42 étapes présentes dans au moins 4 ossatures sur 5 |
| 2 juges (couverture des notions) | 2 | 0,53 $ | 23/24 couvertes par les 2 ; N24 (« au moins 15 étapes ») vérifiée par script : 48 |
| **Total** | **8** | **4,42 $** | estimé ~5 $ |

Étapes absentes de l'ossature de l'IA et présentes chez les producteurs : socle du dépôt (1), protocole IA et verrous (9, 10), audit de la chaîne (17), rôles Scrum et Product Goal (19), priorisation (25), affinage (26), Sprint Planning « pourquoi, quoi » (29), Daily (31), production sous contrat (38), commit et trailer de linéage (39), fusion (44), clôture (45), Sprint Review (46).
