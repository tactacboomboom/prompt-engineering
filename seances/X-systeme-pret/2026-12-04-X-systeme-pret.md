# Séance X : système prêt à l'emploi (2026-12-04)
Type : production. Début : 17:36. Arrêt : 70 % ou 2 refus d'un juge.
But : `seances/W-cadrage-systeme-pret/micro-but-final.md` (validé par l'utilisateur).

## Plan validé (« ok plan »)
1. B1 `kit/MODE-EMPLOI.md`, une page. Preuve : un agent vierge isolé (≈ 0,15 $) sort un micro but sans poser de question ; il est contrôlé sur les 5 oui de la porte.
2. B2 kit : `porte.md`, `horizon/`, `micro/`, `CLAUDE-lignes.md`, lien vers l'atelier (dépôt privé `atelier`). Preuve : `atelier.py init` marche depuis un dossier vierge.
3. B3 onglet « Mon système » (`site/systeme/`), placé en dernier. Preuve : l'adresse répond et affiche le titre (lue deux fois).
4. 2 juges vierges sur la DoD (≈ 0,30 $).
5. B4 : l'utilisateur et l'instance du projet pilote posent le kit (D3), puis il démarre seul.

## Résultats
- B1 : agent vierge isolé, 0,21 $. Étapes 1 à 3 suivies (mots recopiés, gabarit, porte appliquée, démarrage refusé à 4 oui sur 5). 1 question posée : l'horizon fictif était ambigu (« lancer mon levain »), et le mode d'emploi demande de poser une question dans ce cas. Le critère « sans poser de question », proposé par Claude, n'est pas tenu à la lettre.
- B2 : `atelier.py init` depuis un dossier vierge qui contient le kit → code 0, séance d'essai créée (2 étapes).
- B3 : commit `9dfb627` poussé ; `/site/systeme/index.html` → 200, titre « Mon système » ; l'onglet est présent sur `/` (deux lectures).
- Juges A et B (vierges, isolés, coût non mesuré : le fichier de sortie JSON n'a pas été écrit) : phrase 2 OUI, phrase 4 OUI, phrase 3 PAS ENCORE CONSTATABLE (lundi). Phrase 1 NON → REFUSE : le kit n'est pas encore posé dans le dossier du projet pilote. Correction demandée = B4 (D3 : l'instance du projet pilote le pose, avec l'utilisateur). 1 refus par juge, pas 2.
- B4 (pose) : l'utilisateur a d'abord posé le kit dans un sous-dossier `kit/` du projet pilote, sans les règles du CLAUDE.md. Ensuite, à sa demande (« vasy déplace le toi même »), Claude l'a déplacé à la racine et a ajouté les 5 règles. Contrôle par script : 5 fichiers identiques au kit, `kit/` supprimé, 5 règles sur 5 dans le CLAUDE.md. Phrase 1 : OUI, constatée par script, juges non relancés. Rien n'a été commité dans le projet pilote.
- Phrase 3 (« je démarre seul ») : à constater lundi 2026-12-07, après le sprint planning de l'utilisateur.
