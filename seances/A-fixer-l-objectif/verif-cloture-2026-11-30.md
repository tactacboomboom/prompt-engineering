# Vérification de clôture, 2026-11-30 : PASSE AVEC RÉSERVES

Portée : fichiers et git seulement ; la conversation n'a pas été lue.

| # | Défaut | Preuve | Correction proposée |
|---|---|---|---|
| 1 | Raté : aucun but écrit en début de séance ; le résultat n'est jugé que contre les mots cités en cours de séance | noté dans `findings.md` | écrire le but de A avant tout travail |
| 2 | C2 : source inexacte pour `--mirror ""` | absent de `CLAUDE.md` et `.gitignore` ; présent seulement dans `CLAUDE.local.md` | citer `CLAUDE.local.md` (local) |
| 3 | `api_min=77` saisi à la main, sans trace | `notes` vide, `start_time` et `end_time` vides | l'indiquer dans `notes` |
| 4 | Sans appui dans le repo : « communs aux autres projets » (D2), Q2, cible < 70 % (aucune règle ; seul `findings.md` l'énonce) | recherche dans les fichiers | marquer « source : utilisateur » |
| 5 | D1 omet `.gitignore` et `.gitattributes` | `git ls-files` | les ajouter à la liste |
| 6 | Le kernel de la séance 0 porte le nom prévu pour la séance A ; « l'écrire dans ce dossier » ne nomme pas le fichier | convention de `CLAUDE.md` | nommer le fichier du but dans [Action] |

(1) Le reste du kernel est appuyé : repo public, `main` poussé, 22 colonnes, abandon des agents, Q3, Q4 (parent vérifié), Q5.
(2) Démarrage avec le kernel seul : oui, avec la réserve 6.
(3) Changements : exactement `data/ops-ledger.csv` (1 ligne), `findings.md` (section ajoutée), kernel nouveau ; dates 13:46, commits à 13:42. Rien d'autre.
(4) Aucun secret, donnée personnelle, chemin de machine ni contenu d'un autre projet trouvé dans les fichiers à commiter. `CLAUDE.local.md` ignoré, jamais commité.

## Suites données
Réserves 2 à 6 corrigées après ce verdict (kernel et ledger). Réserve 1 : ratée, reportée sur la séance A (`but.md`).
