PASSE AVEC RÉSERVES

## Défauts
1. **D2 du kernel n'est pas démontrée et un fait la met en doute.** Preuve : le N2 de la conversation, créé à 15:53:23, a été remodifié à 16:09:52, juste avant le bilan (16:10), alors que N1, N3, N4 et les concepts ne bougent plus après 15:53. L'heure de l'essai n'est écrite nulle part, et le contenu n'a pas été ouvert : la nature de la retouche est inconnue. Correction : dire dans `bilan-C.md` ce qui a changé dans N2 et si c'est avant ou après l'essai ; sinon, corriger D2.
2. **Q4 du kernel (« demandé, pas fait ») n'a aucun appui** : ni contrat, ni bilan, ni `findings.md` (recherche de « hasard » et « grille » : rien). Correction : l'écrire dans le bilan, ou indiquer que c'est une demande orale.
3. **Notes par bloc** : le contrat prévoyait de noter dans N1 après chaque bloc. Le bilan déclare l'écart. Les dates (N1 : création = modification, 15:48:41) ne montrent qu'une écriture, mais ne prouvent rien sur les notes tenues ailleurs. Correction : aucune.

## 1. Phrases du kernel
- Appuyées : contexte (contrat, bilan, fichiers) ; 6 créés et 4 enrichis (dates) ; essai 2 sur 6 ; D1 ; C1 (`.gitignore`) ; C2 (`CLAUDE.md`) ; Q1 (`but.md`, bilan) ; Q2 et Q7 (bilan, ledger) ; Q3 (bilan : parties non marquées ; aucun `[déduit]` dans les 12 concepts) ; Q6.
- Q5 : `but.md` et `contrat-A.md` non suivis par git, branche en avance d'un commit : vérifié. La relecture de `but.md` par l'utilisateur n'est appuyée que par le kernel d'entrée.
- D3 : le préfixe et l'arrêt sont dans le contrat ; « skill intact » non vérifié (hors du dossier).
- Non appuyées : D2 (défaut 1) et Q4 (défaut 2).
- « Séance C : la mère » : c'est l'utilisateur qui désigne la mère ; aucun fichier public ne le prouve.

## 2. Démarrer avec le kernel seul
Oui : 288 mots (toute la sortie, en-tête compris), une action, un point d'arrêt. Il renvoie à `bilan-C.md`, présent sur disque mais non commité. Le kernel ne nomme pas la conversation, ce qui est voulu ; la retrouver dans le vault reste possible.

## 3. Fichiers déclarés
- `findings.md` (3 leçons) et le ledger (1 ligne, en-tête intact) : `git diff` le confirme. Contrat, bilan et kernel : nouveaux. Le contrat date de 15:47 et ne porte pas de retouche après.
- Vault : N1 à N4 et `raw.md` créés entre 15:47 et 15:53 ; 6 concepts créés à 15:53, 4 antérieurs modifiés à 15:53 ; 2 autres inchangés ; les 6 termes sont dans `REF/tags.md` (« ajouts seulement » non vérifiable, vault hors git) ; INBOX vide.
- Non déclaré : la retouche tardive de N2 (défaut 1), et `.obsidian/workspace.json` (15:56, ignoré par git, écrit par Obsidian). Le reste de git est d'avant la séance (`but.md`, `contrat-A.md`, non commités).
- Limite : l'attribution par dates est indirecte.

## 4. Critères de fin
- 1 PASSE (rien affiché). 3 PASSE (10 concepts). 4 PASSE (rien affiché). 5 PASSE (rien affiché). 6 PASSE (4 réglages Obsidian). 7 PASSE.
- 2 : `raw.md` fait 88423 octets. Le `cmp` avant suppression n'est pas vérifiable : INBOX vide, aucune trace.
- 8 (non demandé) : le bilan porte un résultat. « Questions écrites avant N1 » repose sur la parole de l'utilisateur.

## 5. Fichiers destinés à git
Sept fichiers modifiés ou non suivis examinés : aucun secret, aucun nom de dossier de conversation, aucun chemin absolu de machine, aucun contenu d'un autre projet trouvé. Restent `~/.claude/skills/n1n4/process.md` (chemin générique, sans nom d'utilisateur) et les noms de deux pièces jointes dans `contrat-C.md`, à laisser ou non au choix de l'utilisateur. Ne pas y voir une garantie : recherche par motifs et lecture, non exhaustive.

## Suites données (par la séance, après le verdict)
- Défaut 1 : N2 comparé à sa copie de 15:57 : seule la mise en forme du tableau a changé, sans changement de mots. Écrit dans `bilan-C.md`.
- Défaut 2 : la demande de Q4 est écrite dans `bilan-C.md`. « Skill intact » : la séance ne l’a pas modifié, non vérifiable ici.
- Pièces jointes : noms retirés de `contrat-C.md`.
