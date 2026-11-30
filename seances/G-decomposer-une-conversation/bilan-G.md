# Bilan de la séance G face à `but.md` (2026-11-30)

Sans contenu privé. `but.md` lu en entier en début de séance.

## Critères de fin du contrat
| Critère | Verdict | Preuve |
|---|---|---|
| 1. `cmp` avant de vider l'INBOX | oui | `CMP OK`, 59 735 octets, empreinte `7f4cabe66f7bdfe9…` inchangée ensuite |
| 2. `raw.md` et N1 à N4 non vides | oui | `test -s` |
| 3. INBOX vide | oui | `ls -A` |
| 4. « déduit » dans N1 à N4, section des auteurs incertains dans N1 | oui | `grep` |
| 5. Citations de N1 | oui | 48 exactes, 0 écart après correction (1 écart au premier passage) ; le contrôleur détecte une citation faussée exprès |
| 6. Vault hors git, nom du dossier absent de `seances/` | oui | `git ls-files`, `grep -rF` |
| 7. Accords de l'utilisateur | oui | N1 : « Je valide. » ; concepts et tags : « fais 1 et 2 », en réponse à une recommandation qui écartait un troisième concept, hors du but |
| 8. Un verdict par critère de `but.md` | oui | tableau suivant |

## Critères « Réussi si »
| Critère | Verdict | Preuve |
|---|---|---|
| 1. Chaque conversation retenue est décomposée, chaque concept cite sa source | en cours | 4 conversations décomposées ; 16 concepts, tous avec une source ; il reste au moins une conversation (proposée au kernel) |
| 2. La base répond juste à 10 questions écrites à l'avance | non | pas de base |
| 3. Au moins un skill fait mieux avec que sans | non | aucun skill |
| 4. La page est en ligne, contenu validé | non | pas de page |
| 5. L'utilisateur juge la page montrable | non | pas de page |

## Objectif et hors sujet
- **Méthode** : cette conversation l'essaie par délégation complète à une IA. La séance en tire deux concepts, tous deux déduits, sur ce que la délégation fait perdre. Rien n'est prouvé : un seul cas.
- **Privé** : vault hors git, sauf quatre réglages Obsidian déjà suivis.
- **Essai** : aucun essai de cette décomposition ; sa qualité reste inconnue.

## À savoir
- Status bar non donnée, avant N2 et avant les concepts : dispense explicite de l'utilisateur (« Go sans status bar », « fais 1 et 2 sans status bar »). Mesuré à la clôture seulement : 88 % de contexte, 175 k tokens, 2,65 $ (annoncé : 60 à 100 k tokens) ; le seuil de 60 % a été dépassé sans être vu. Heures absentes du ledger : reprise sans `/debut-session`, le script prenait celles de la préparation.
- Contrôle à l'aveugle : non, choix de l'utilisateur. Aucun agent avant la clôture ; un seul pour la vérification de clôture, demandé par le prompt de clôture.
- Artifacts lus par recherche, sans exécution : « non trouvé » ne veut pas dire « absent ». Une image jointe a été ouverte.
- Le contrôle mécanique porte sur les citations de N1. Pour N2, N3, N4 et les concepts, il vérifie seulement que les lignes citées existent : le sens n'a pas été contrôlé.
- Écarts : une commande d'écriture a échoué avant de rien modifier, refaite ; deux autres conversations ont été lues en partie, l'une comme gabarit, l'autre pour comparer le texte de la méthode ; N1 a été rédigé avec des lectures ciblées d'artifacts.
- Les artifacts ont été copiés dans le dossier temporaire pour tester le contrôleur, puis la copie a été supprimée. Une copie de `tags.md` et les scripts y restent.
- L'utilisateur a dit lire en diagonale : ses accords ne valent pas relecture détaillée.
- Bilan écrit par la séance qui a fait la décomposition.
