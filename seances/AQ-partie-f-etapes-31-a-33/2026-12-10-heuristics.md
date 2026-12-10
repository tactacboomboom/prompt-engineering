---
date: 2026-12-10
projet: Prompt Engineering (séance AQ, projet livre audio, étapes 31 à 33)
mode: session
type_session: Exécution
grain_cible: Fin
signal: succès (bouton 33 franchi à la lettre, 3 commits sur GitHub, clone neuf vert) ; échecs partiels : registre CRLF cassé, piège GO-4 inopérant au 1er essai
destination: dossier de la séance, car le Drive `G:\Mon Drive\10 - Claude\vault\sessions\` n'était pas monté ; à recopier dans le pool quand il le sera
---
# Heuristiques de la séance AQ (/fin-session)

Source : kernel `kernel-AR.md`, fiche de séance et findings, pas la transcription brute.

### H1 — Registre scellé : mêmes fins de ligne
Trigger: on ajoute une ligne à un fichier registre protégé par une empreinte d'octets (sceau).
Action: compter les `\r` du fichier, écrire l'ajout en binaire avec le même séparateur, puis rejouer le test du verrou avant le commit.
Source: F · Grain: Fin
Domaine_version: Windows + Python write_text (newline par défaut)
Score: 3.0/3 · Confirmations: n/a (pool hors d'atteinte)
⚠️ Rejeu désaligné: non

### H2 — Relire les findings du fichier touché
Trigger: une séance va modifier un fichier déjà cité dans `findings.md`.
Action: avant de planifier, chercher le nom du fichier dans `findings.md` et appliquer chaque finding trouvé.
Source: F · Grain: Fin
Domaine_version: —
Score: 2.75/3 · Confirmations: n/a
⚠️ Rejeu désaligné: non

### H3 — Le piège crée la situation interdite
Trigger: on écrit un cas piégé pour une règle d'unicité ou de plafond (« un seul en cours », « au plus 3 »).
Action: le piège ajoute l'élément en trop (deux en cours, quatre rôles). Il ne se contente pas de modifier l'élément unique. Exécuter le piège et le voir échouer avant le commit.
Source: F · Grain: Fin
Domaine_version: —
Score: 2.75/3 · Confirmations: n/a
⚠️ Rejeu désaligné: non

### H4 — État de suivi recalculé à sa révision
Trigger: un document de suivi recopie un état calculé depuis git (fait, restant, bloqué).
Action: noter la révision git dans le document et vérifier en recalculant l'état à cette révision, pas à HEAD.
Source: S · Grain: Fin
Domaine_version: git
Score: 2.5/3 · Confirmations: n/a
⚠️ Rejeu désaligné: non

### H5 — Ressource du plan absente : demander où
Trigger: une étape exige une ressource (pool, liste, fichier source) et le dossier prévu est vide.
Action: poser une seule question à l'utilisateur, « où est-elle, ou je contourne ? », avec le contournement recommandé. Sa source prime sur le chiffre du plan.
Source: S · Grain: Fin
Domaine_version: —
Score: 2.75/3 · Confirmations: n/a
⚠️ Rejeu désaligné: non

### H6 — Budget de période : afficher le reste réel
Trigger: un budget de période est fixé à une étape, puis des appels payants de la même période alimentent le registre des coûts.
Action: au premier écran d'état, afficher la dépense depuis le gel et le reste. S'il reste moins que le coût d'un appel, poser la question du budget avant tout agent.
Source: F · Grain: Fin
Domaine_version: —
Score: 2.5/3 · Confirmations: n/a
⚠️ Rejeu désaligné: non

### H7 — Ne pas compter des règles sans les dire
Trigger: un message à l'utilisateur annonce « N règles » ou « N contrôles ».
Action: écrire chaque règle en une ligne, en clair, dans le même message.
Source: F · Grain: Fin
Domaine_version: —
Score: 2.5/3 · Confirmations: n/a
⚠️ Rejeu désaligné: non

Écartée : « tenir le daily la veille du sprint », reproductibilité basse (liée à ce calendrier).

## Métriques convergence
Pool total : inconnu (pool du Drive hors d'atteinte) · +7 · -0 · 0 confirmées · Tendance : n/a. Porte de sortie non passée : le dernier fichier du pool n'était pas lisible.
