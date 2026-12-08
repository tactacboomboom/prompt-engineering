--- KERNEL /goedel · 2026-12-08 · Prompt Engineering ---

[Contexte]
Séance AC (exploration) : n1n4 de la conversation du jogging (vault, `1 - CONVERSATIONS/architecture-decouplage/`), comparaison avec `attentes-avant.md`, sommaire refait en 34 blocs, atelier de 7 agents (`seances/AC-conversation-du-jogging/2026-12-08-AC-elements.md`, 623 éléments). Apports à `couches-systeme.md` repérés, non écrits.

[Décisions]
D1 : un bloc de sommaire = un sujet, avec sa transition, pas un tour de parole. — Raison : 5 blocs ne permettaient pas de dimensionner les producteurs.
D2 : une décomposition à une seule instance n'est pas complète : l'atelier a trouvé 10 oublis dans les 14 surprises. — Raison : passe de vérification à 5 lots + 2 juges (2 modèles).

[Contraintes]
C1 : coût réel atelier 6,62 $ pour 3 $ estimés ; juge Opus 1,76 $.
C2 : la conversation traite presque seulement du présent ; le pilotage (valeur, temps, tâches) y est absent (6 absences relevées).

[Action]
Définir les attributs du système. Mots de l'utilisateur : « Y'a des couches transversent, spécifiques, de nature différentes, de fonction différentes. En fait, y'a des choses qui sont des vues en 2 dimensions, 3 dimensions, 1 dimension. Bref, je me perds et me mélange, car je ne sais pas nommer de quoi on parle. » Commencer par lui demander, une question à la fois, quels axes servent à ranger une couche (nature, fonction, portée, dimension), sans proposer de liste.
Fait quand : un fichier daté contient la liste des axes de classement, dans ses mots, et il a dit oui.

[Ouvert]
Q1 : § 11 de `couches-systeme.md` (fusion manquante, 3 couches par relais, contrat de jointure) : accord non donné.
Q2 : contradiction P7 « CLAUDE.md > contrat » contre « contrat = seule entrée ».
Q3 : passe heuristiques : H1 (sommaire en 5 blocs calé sur les tours), H2 (14 surprises présentées comme complètes).
Q4 : clôture à 122 % (KR-MISS).
---
