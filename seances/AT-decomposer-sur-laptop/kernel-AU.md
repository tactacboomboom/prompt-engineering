# Kernel AU (écrit en fin de séance AT, quota presque vide, sans /goedel)

## État
- Décomposition N1 à N4 faite dans le vault provisoire du Drive (D1 respectée). Rien de son contenu dans le dépôt.
- Chaîne de contrôle en 8 maillons jouée une fois dans `C:\atelier-chaine\` (hors dépôt), environ 10 $. Page des livrables en ligne.
- Skill de compte `/audit-chaine` (`~/.claude/skills/audit-chaine/`) : extraction, script, deux juges, débat en option, tirage, voyants `etat.json`, registre `~/atelier-audits/historique.jsonl`. Un audit réel fait : 40 affirmations, 3 agents, 1,56 $.
- Rien n'est commité : ni ce dossier de séance, ni le dépôt des skills.

## Décisions
- D4 : plus de calcul dans le fil. Tout calcul est borné (résultat, coût, temps), envoyé à une session `-p` en contexte neuf dans un dossier jetable, mesuré, tracé.
- D5 : pas de plafond fixe ; la borne est annoncée et attend un go à chaque envoi.
- D6 : pas de Docker sur le laptop (absent, WSL absent) ; à revoir sur le PC fixe ou quand un agent devra exécuter du code.
- D7 : une session n'écrit pas dans le projet d'une autre ; elle relaie par message.

## En attente de l'utilisateur
- 10 verdicts du tirage : `C:\atelier-chaine\6-tirage\SORTIE\tirage.md`. La clé des lignes fausses reste fermée jusque-là (`C:\atelier-chaine\orchestrateur\`).
- 1 verdict du premier audit réel : `~/atelier-audits/2026-12-13-054221/6-tirage/SORTIE/tirage.md`.
- Go pour le lanceur `calcul.py` et son registre `calculs.jsonl` (1 agent Sonnet, 1 $ au plus, 10 minutes).

## Défauts connus de /audit-chaine
- Un audit arrêté par un voyant rouge n'écrit pas sa ligne au registre.
- L'alerte sur les nombres a été corrigée après le premier audit et n'a pas été rejouée sur un vrai cas.
- Le rapport n'affiche pas les raisons des juges pour les rejets.

## Prochaine action
Clôture de AT : ligne au ledger, leçons dans `findings.md`, puis commit après `git diff --cached`. Ensuite seulement, le lanceur.
