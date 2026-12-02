# Contrat de la séance A (2026-11-30)

## Objectif
Faire dire à l'utilisateur l'objectif réel du projet et l'écrire dans `but.md`.

## Format de sortie
Un fichier Markdown, `seances/A-fixer-l-objectif/but.md`, 40 lignes au plus, avec quatre rubriques :
- `## Objectif` : une phrase
- `## Pour qui, pour quoi` : l'usage prévu
- `## Hors sujet` : ce que le projet ne fera pas
- `## Réussi si` : critères numérotés, jugeables par oui ou non

## Outils et sources
Chemins depuis la racine du projet, existence vérifiée le 2026-11-30 :
- `seances/A-fixer-l-objectif/2026-11-30-A-fixer-l-objectif.md` (kernel, 1,8 Ko)
- `findings.md` (3,4 Ko), `CLAUDE.md` (1,8 Ko), `README.md` (0,9 Ko)
- `data/ops-ledger.csv` (0,4 Ko)
- Source de l'objectif : les réponses de l'utilisateur, et rien d'autre

## Périmètre
- On touche : `but.md` (à créer, texte validé par l'utilisateur avant écriture).
- À la clôture seulement : le kernel `/goedel`, une ligne au ledger, `findings.md` si une leçon est apprise.
- On ne touche pas : le vault, `prompts/`, `CLAUDE.md`, `README.md`, le CLAUDE.md parent, les autres projets.
- Hors séance : le modèle de travail (Q2), le nom du dossier (Q3), le tableau parent (Q4).
- Repo public : rien de privé dans `but.md`.

## Environnement
Racine du projet, git oui, branche `main`, remote `origin`. Copie locale d'`origin/main` au même commit (`3d4396a`) ; non revérifié en ligne (réseau indisponible à l'ouverture). Le commit et le push attendent l'accord de l'utilisateur.

## Critères de fin
1. Le fichier existe : `test -s seances/A-fixer-l-objectif/but.md`
2. Les quatre rubriques y sont : `grep -cE '^## (Objectif|Pour qui, pour quoi|Hors sujet|Réussi si)$' seances/A-fixer-l-objectif/but.md` affiche 4.
3. 40 lignes au plus : `wc -l < seances/A-fixer-l-objectif/but.md`
4. L'utilisateur a validé le texte : `but.md` contient la ligne `Validé par l'utilisateur le AAAA-MM-JJ`, ajoutée seulement après son oui.
5. Rien d'autre n'a changé avant la clôture : `git status --short -uall` ne montre que `but.md` et `contrat-A.md`.

## Plan
1. Poser à l'utilisateur, une par une, les questions qui remplissent les quatre rubriques.
2. Lui montrer le brouillon dans la conversation, corriger jusqu'à son oui.
3. Écrire `but.md`, le relire, lancer les critères 1 à 5.
4. Clôturer. Seuil de clôture : 60 % de contexte sur la status bar (proposé, non mesuré).
Toute lecture de plus de 30 Ko ou recherche lourde irait à un agent, après accord sur le nombre et le coût. Aucune n'est prévue.

## Parallèle
Aucun : une seule instance écrit, propriétaire de tous les fichiers de la séance.
