# Comprendre la partie D, suite (étapes 24 à 27), pour un enfant de 5 ans

Le projet : transformer un livre PDF en livre audio. Il est rangé dans `projet-livre-audio/` et sur GitHub (public). Le **Product Backlog** (la liste ordonnée de tout ce qu'il reste à fabriquer) est dans `projet-livre-audio/backlog/`.

| | Étape | Ce qu'on a fait, en mots simples | Image | Squelette ou chair | Où c'est rangé |
|---|---|---|---|---|---|
| 🟩 | 24 Forme des tickets | Un script relit chaque petite tâche (ticket) : tous les champs remplis, des critères en question oui/non, des fichiers précis, pas deux tâches sur le même fichier en même temps. | Le maître qui vérifie que chaque copie a un nom, une date et des réponses. | Squelette | `scripts/check_ticket.py` |
| 🟨 | 25 L'ordre | Les 14 tickets rangés du premier au dernier, avec une raison pour chacun. C'est Claude qui a choisi, sur ton mandat ; la règle voulait toi. | La file d'attente au toboggan. | Chair (ton choix), contourné | `backlog/ordre.md` |
| 🟨 | 26 Préciser et mesurer | 3 IA ont dit, chacune sans voir les autres, combien de temps prend chaque ticket. Un ticket trop gros a été coupé en 3. Les flous ont été précisés. | Trois amis qui devinent le poids d'un sac ; on garde la réponse du milieu. | Chair | `backlog/estimations.md`, `backlog/tickets/` |
| 🟩 | 27 Prêt à commencer ? | Un script dit, pour chaque ticket, s'il est prêt. Les 14 le sont, maintenant que tu as choisi le livre. | Le feu vert avant de traverser. | Squelette | `backlog/ready.md` |

Le livre test : le Guide Scrum 2020 en français. Il n'avait pas de signets (la liste de chapitres cliquable du PDF) ; Claude en a ajouté 10 sur une copie, rangée à côté de l'original, hors du dépôt.

🟥 Ce qui coince : 33 points de travail pour 12 possibles d'ici le 16/12, donc la date ne tiendra pas ; le dépôt GitHub était cassé depuis la séance d'avant (fins de ligne), réparé ; la vérification automatique écrite à l'étape 24 ne tourne pas (mauvais dossier).
