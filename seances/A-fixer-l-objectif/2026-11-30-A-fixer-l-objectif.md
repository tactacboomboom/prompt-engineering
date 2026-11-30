--- KERNEL /goedel · 2026-11-30 · prompt-engineering ---

[Contexte]
Projet sur la science du prompt engineering, phase création. Séance 0 (exécution) : construire l'architecture du dossier. But fini : repo public `tactacboomboom/prompt-engineering`, branche `main`. Séance suivante : A, fixer l'objectif.

[Décisions]
D1 : architecture minimale (`CLAUDE.md`, `README.md`, `findings.md`, `LICENSE`, `.gitignore`, `.gitattributes`, `data/`, `prompts/`, `seances/`, vault Obsidian). Raison : le reste attend un besoin réel (tableau dans `findings.md`).
D2 : base = éléments communs aux autres projets de l'utilisateur (git, séances, ledger à 22 colonnes) + audits Anthropic. Raison : demande de l'utilisateur (séance 0), après abandon d'un dispositif à 12 agents trop coûteux.
D3 : pas de sous-agent sans accord sur le nombre et le coût. Raison : ce dispositif n'avait rien construit.

[Contraintes]
C1 : repo public, donc aucun secret, donnée personnelle ni contenu d'autre projet. Source : `CLAUDE.md`.
C2 : la commande du ledger est dans `CLAUDE.local.md`, non publié, avec `--mirror ""` obligatoire. Source : `CLAUDE.local.md`.

[Action]
Lire `findings.md`, puis demander à l'utilisateur l'objectif réel du projet et l'écrire dans `seances/A-fixer-l-objectif/but.md` avant tout travail.

[Ouvert]
Q1 : quel est l'objectif du projet ?
Q2 : le « modèle de travail » de l'utilisateur (page claude.ai) (source : utilisateur) n'est pas intégré, au-delà des séances et du ledger. L'ajouter un jour ?
Q3 : le dossier local s'appelle encore `Prompt Engineering`. Le renommer en `prompt-engineering` (à la main) ?
Q4 : le tableau « Projets actifs » du CLAUDE.md parent ne cite pas ce projet.
Q5 : clôture à 84 % de contexte (cible < 70 %, source : skill /goedel).
---
