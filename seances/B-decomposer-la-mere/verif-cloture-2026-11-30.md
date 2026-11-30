PASSE AVEC RÉSERVES

Portée : fichiers et git seulement ; aucune conversation ni transcription lue.

## Défauts
| # | Défaut | Preuve | Correction proposée |
|---|---|---|---|
| 1 | Le kernel dit « la mère passe après » sans signaler que `but.md` dit « la mère d'abord » | kernel D1 ; `but.md`, « Le rythme » | une phrase dans D1 ou [Ouvert] |
| 2 | Le contrat se contredit : « on ne touche pas » aux deux pièces jointes, mais elles ont été déplacées (avec accord, dit le contrat) ; `3 - SOURCES/` et le bilan privé n'y sont pas au périmètre. Contrat modifié à 15:17, après l'exécution | `contrat-B.md`, sections Outils et Périmètre ; dates | écrire l'exception dans Périmètre |
| 3 | Le bilan publié résume en une phrase ce que la conversation privée éclaire ou non, alors que le contrat le veut « sans contenu privé » ; Q3 du kernel en dérive. À trancher par l'utilisateur | `bilan-B.md`, « Méthode » ; `contrat-B.md` | généraliser, ou faire valider avant commit |
| 4 | « 2 termes » ajoutés aux tags : non vérifiable (vault hors git) | pas d'historique | le dire, ou noter la liste dans le vault |
| 5 | Clôture à 63 %, seuil proposé 60 % ; pas noté dans `findings.md` | ledger, `contrat-B.md` | aucune obligation : le noter si utile |

## Réponses
(1) Toutes les phrases ont un appui, défaut 1 à part. Appuyées sur la parole de l'utilisateur rapportée, sans être un échec : choix de l'ordre (D1), accord sur N1, accord sur le déplacement (D2), relecture partielle de `but.md` (Q4). « Skill intact » (D3) : hors du dossier, non vérifiable ici. Q3 repose sur le vault privé et sur `bilan-B.md`. Dans Q4, « fichiers de A non commités » : vrai pour `but.md` et `contrat-A.md`, le kernel de A est déjà commité.
(2) Oui : action et chemins présents, contrat renvoyant au détail. Non bloquant : le préfixe de la mère reste à choisir.
(3) Modifiés ou créés, tous après 14:34 : bilan et kernel C (15:17), contrat (créé 14:38, modifié 15:17), `findings.md` (section B ajoutée en bas du bloc des ratés) et ledger (ligne B), vault (12 notes, tags à 14:53, deux pièces jointes déplacées à 15:12, tailles identiques à celles du contrat, INBOX vide depuis 14:53). Aucun changement non déclaré hors `.obsidian` ; kernel d’entrée de B daté 14:34 (créé 14:33), à la limite de la fenêtre, non attribué à B. Le diff contient aussi `.gitignore`, la ligne A du ledger et les ratés de A : `.gitignore` date de 14:29 et la ligne A se termine à 14:33 ; pour les ratés de A, la date ne permet pas de trancher.
(4) Critères 1, 3, 4, 5, 6 rejoués : passent. Critère 2 : plus rejouable, l'INBOX est vidée ; `raw.md` fait 30 063 octets et 149 lignes, comme le contrat l'annonce, ce qui n'est pas une preuve d'identité.
(5) Aucun secret, donnée personnelle, chemin de machine ni contenu d'un autre projet trouvé ; le dossier et le préfixe de la conversation n'apparaissent pas dans les fichiers publiables. Seule réserve : défaut 3. Les tailles en octets du contrat ne révèlent pas le contenu.

## Suites données (par la séance, après le verdict)
- Corrigé : dérogation à `but.md` dite en D1, passage sur les pièces jointes du contrat, modifications du contrat signalées, résumé de méthode retiré du bilan et du kernel.
- Non corrigé : clôture à 63 % pour un seuil proposé de 60 %, visible dans le ledger ; critère 2 non rejouable.
