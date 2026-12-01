# Bilan de la séance K (2026-12-01)

Sans contenu privé. Écrit par la séance qui a fait le travail.

## But : abandonné
Essayer la décomposition des 5 conversations en faisant juger les réponses par l'utilisateur. Il ne se souvient pas de conversations de 80 pages : il ne peut pas trancher. Essai arrêté à sa demande.

## Critères du contrat K
| Critère | Verdict | Preuve |
|---|---|---|
| 1. 20 réponses tirées des notes seules | oui | 5 agents, outil `Read` seul, aucun fichier hors liste (contrôlé par script dans leurs journaux) |
| 2. Chaque réponse cite son passage ou dit « absent » | en partie | citations comparées aux notes par script ; celles non retrouvées revues en partie : surtout des guillemets mal découpés, deux citations retouchées ; lignes décalées dans une réponse, corrigées par son agent |
| 3. L'utilisateur note oui ou non | non | 1 réponse jugée sur 20 : « non ». Seuil jamais confirmé |
| 4. Bilan | oui | ce fichier |

Question 5 : reportée par l'utilisateur, non faite.

## Ce que l'essai a montré
- Une conversation sur 5 a des rubriques « personnes », « disciplines » et « phrases à retenir ». Pour les autres, ces comptes viennent surtout du choix de l'agent.
- Au moins une personne nommée dans une source est absente de ses notes.
- La procédure `n1n4` (`process.md`, 9 novembre) ne demande ni personnes, ni disciplines, ni phrases à retenir. C'est une cause probable, non essayée.

## Fait en plus
- Contrat L écrit, après accord. Groupes de la vue graphique Obsidian corrigés par l'utilisateur lui-même.
- Aucun skill, aucune note du vault modifiés par l'IA.

## Coût
5 agents : 254 066 tokens (42 995 à 60 470 chacun) pour 250 000 à 350 000 annoncés. Clôture à 72 % pour 70 % prévus.
