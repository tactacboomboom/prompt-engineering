---
date: 2026-12-10
projet: Prompt Engineering (projet livre audio, séance AR)
mode: session
type_session: Exécution
grain_cible: Fin
signal: partiel — étapes 34 et 35 faites (35 contournée), 36 verte côté script, validation humaine en attente ; un appel d'agent payé sans écriture
note: Drive non monté, pool écrit dans le dossier de la séance
---
# Heuristiques de la séance AR

### H8 — Agent -p qui écrit : mode de permission
Trigger: un lanceur appelle `claude -p` avec des outils d'écriture (Write, Edit).
Action: passer `--permission-mode acceptEdits` (les hooks gardent le périmètre) ; après l'appel, lire `permission_denials` du JSON de sortie et arrêter si non vide.
Source: F · Grain: Fin
Domaine_version: claude-code CLI@2026-12
Score: 2.75/3 · Confirmations: 0
⚠️ Rejeu désaligné: non

### H9 — Règle de script relue contre le contrat
Trigger: un script de contrôle refuse une sortie d'agent, ou accepte des entrées par mot-clé (« consigne », « contrat »).
Action: retrouver la phrase du contrat qui fonde la règle ; aucune phrase → la règle crée une exigence (R-10), la ramener au contrat ; filtre par mot-clé → le remplacer par une liste exacte.
Source: F · Grain: Fin
Domaine_version: —
Score: 2.5/3 · Confirmations: 0
⚠️ Rejeu désaligné: non

### H10 — Séance isolée : contexte du harnais
Trigger: on lance une séance `claude -p` présentée comme isolée, ou on publie sa sortie dans un dépôt public.
Action: faire déclarer à l'agent ses sources avant d'agir ; compter comme contamination le contexte du compte, l'état git et la consigne de mémoire ; retirer prénom et e-mail avant tout commit ; ne jamais publier la réponse brute.
Source: F · Grain: Fin
Domaine_version: claude-code CLI@2026-12
Score: 2.75/3 · Confirmations: 0
⚠️ Rejeu désaligné: non

### H11 — Empreinte sur les octets
Trigger: on compare l'empreinte d'un fichier écrit sous Windows à une empreinte notée ailleurs.
Action: hacher `read_bytes()` des deux côtés, jamais le texte relu (les fins de ligne CRLF disparaissent à la lecture).
Source: F · Grain: Fin
Domaine_version: Python@3.14 Windows
Score: 2.75/3 · Confirmations: 0
⚠️ Rejeu désaligné: non

### H12 — Copie de preuve figée
Trigger: un script de preuve copie le dépôt pour y poser des pièges puis restaure par git.
Action: committer la copie avant le premier piège (sinon `checkout` efface l'état non commité) ; basculer de branche avec `--ignore-other-worktrees`.
Source: F · Grain: Fin
Domaine_version: git@2.x
Score: 2.5/3 · Confirmations: 0
⚠️ Rejeu désaligné: non

## Porte de sortie (pool de la séance AQ)
- H1 registre scellé, mêmes fins de ligne : déclenchée, résolue (ajouts CRLF par Python) → +1.
- H2 relire les findings : déclenchée, findings non relus ; erreur évitée par la contrainte du kernel → neutre.
- H3 le piège crée la situation interdite : déclenchée, résolue (CT-11 refait avec une lecture périmée) → +1.
- H4 état recalculé : pas d'occasion.
- H5 ressource absente : pas d'occasion.
- H6 budget : afficher le reste réel : déclenchée, résolue (0,02 $ affiché avant tout agent) → +1.
- H7 règles dites en clair : déclenchée, résolue → +1.

## Métriques convergence
Pool total : 12 · +5 · −0 · 4 confirmées · Tendance : croissance, aucune dépréciation.
