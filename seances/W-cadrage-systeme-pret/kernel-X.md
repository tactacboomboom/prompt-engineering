--- KERNEL /goedel · 2026-12-04 · Prompt Engineering ---

[Contexte]
Séance W (cadrage) close à 65 % (KR-OK) : 2,80 $ de session, 0,84 $ d'agents. V commitée (`b622e9d`). Micro but de X validé par l'utilisateur : `seances/W-cadrage-systeme-pret/micro-but-final.md` (porte 5 oui, 2 juges ACCEPTE). Échéance : lundi 2026-12-07.

[Décisions]
D1 : « mon système » = le protocole + l'atelier + le concept horizon et micro but par séance (mots de l'utilisateur). — Raison : le sens « méthode écrite seule » des agents était faux.
D2 : l'onglet attitré sur Vercel est fait dans X et consultable à la fin de X. — Raison : une séance de cadrage ne produit rien.
D3 : dans tout fichier publié, le projet cible s'appelle « projet pilote » ; le kit se prépare ici, et c'est l'instance du projet pilote qui le pose, avec l'utilisateur (B4). — Raison : repo public et étanchéité.

[Contraintes]
C1 : l'atelier coupe `ATELIER_AGENT` à l'espace : script hors du dossier « Prompt Engineering », chemins passés par variable d'environnement. — Source : passe 2 de W.
C2 : `prive/` et `references/` sont ignorés par git ; parole brute intacte dans `seances/<séance>/prive/`.

[Action]
Ouvrir la séance X (production) : relire `micro-but-final.md` et la section « Backlog » du fichier de W, trouver le dépôt du site Vercel, exécuter B1 → B2 → B3 → 2 juges → B4 en séquence (arrêt : 70 % ou 2 refus d'un juge).

[Ouvert]
Q1 : passe heuristiques impossible (fichier du pool introuvable sur cette machine) : violations non évaluées.
Q2 : grille du « plus petit » à tester dans une séance à part (≈ 0,30–0,50 $), notée dans le fichier de W.
Q3 : epics E1…E7 à refaire par le protocole ; C1/C2 de U et de W pas encore dans `findings.md` ; commits non poussés.
---
