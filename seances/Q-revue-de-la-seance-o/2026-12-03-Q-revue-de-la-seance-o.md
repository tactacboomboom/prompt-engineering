--- KERNEL /goedel · 2026-12-03 · prompt-engineering ---

[Contexte]
Projet : extraire une méthode qui mécanise une intention humaine (protocole IA). Séance P : chaîne de dossiers vierges essayée, `/n1n4` fait hors protocole. La revue de la séance O, but d'entrée de P, n'est pas faite.

[Décisions]
D1 : feuille de route après la revue : protocole V1 écrit → remplir ses étapes (conversations, séances, 22 règles) en suivant le protocole → arrêt fixé d'avance → présentation → déploiement sur d'autres instances → mécanisation. Raison : demande de l'utilisateur.
D2 : GitHub seule source de vérité ; copies Drive et claude.ai régénérées à chaque version. Raison : « 2 ok ».
D3 : mesure de l'écart Vn → Vn+1 définie avant la V2 ; viser la convergence. Raison : « 3 ok ».

[Contraintes]
C1 : isoler un agent = `claude -p --disable-slash-commands` depuis un dossier hors de `00_MES-PROJETS` ; l'outil Agent hérite de tout le contexte.
C2 : un travail fait in-line, sans grille ni juge séparé, ne permet pas de mesurer ses fuites.

[Fichiers à charger]
`seances/P-revue-de-la-seance-o/2026-12-03-P-bilan.md` (6 apports pour la revue, chaîne vierge), `seances/P-revue-de-la-seance-o/2026-12-02-P-revue-de-la-seance-o.md` (questions ouvertes sur O), `seances/O-lire-le-protocole/contrat-O.md`, `findings.md` (sections O et P).

[Action]
Écrire le contrat de la revue de O dans un fichier, en proposant le format de méta-analyse du bilan de P (point 6), puis la faire.

[Ouvert]
Q1 : corrections du protocole vues en O (6e moment humain, étape 9 sautée en partie, `but.md` figé ou non).
Q2 : logs visibles sans contrainte pour l'utilisateur, mais le CLAUDE.md interdit les données personnelles sur le repo public : règle à ajuster quand on rangera les logs.
Q3 : skilliser le sommaire (dans `/n1n4` ou à part), après un usage de la chaîne vierge.
Q4 : N1 à N4 de « protocole-transmissible » : cas de test pour une future grille de `/n1n4`.

[Mesure]
Clôture de P : 100 % de contexte (201k), 4,78 $, api 14 min ; cible de 70 % dépassée (KR-MISS).
---
