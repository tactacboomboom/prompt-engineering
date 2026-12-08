# Séance AC — Comparaison des attentes avec la décomposition (2026-12-08)

Ordre suivi : décomposition N1-N4 de la conversation seule (vault, `1 - CONVERSATIONS/architecture-decouplage/`), rattachement au vault ensuite, puis seulement lecture de `attentes-avant.md`. `couches-systeme.md` non ouvert.
Écart déclaré : les listes de `REF/tags.md` (qui contiennent `squelette_et_chair`) ont été parcourues avant l'écriture, pour le format.
« l. » = ligne de `raw.md`. Verdicts : **confirmée** / **absente** / **surprise** (présente, mais autrement que prévu).

## 1. Tes phrases

| Ta phrase | Verdict | Citation |
|---|---|---|
| Les GAFAM ne séparent pas leur repo, tronc unique | confirmée | l. 38 « Il y a un seul dépôt (le _monorepo_) […] Tout le monde intègre directement sur le tronc commun » |
| Décomposer est moins efficace qu'on croit | surprise | l. 36 « Ton idée est juste pour découper l'intention, mais elle devient dangereuse si tu l'appliques aux branches git. » ; l. 52 l'arbre à la bonne place |
| La somme des parties fait rarement le tout, à cause des jointures | confirmée, autre cause | l. 50 « le tout a des propriétés qui n'apparaissent qu'à l'assemblage » ; jointures = lieu des bugs, l. 38 |
| Jointures difficiles à identifier, on oublie toujours quelque chose | confirmée | l. 50 « on ne peut pas lister à l'avance tous les attributs essentiels » ; l. 68 conflit sémantique « invisible pour git » |
| Optimiser non le découpage, mais l'erreur pas chère et tester vite | confirmée | l. 48 « Leur objectif n'est donc pas de minimiser les refactors, mais de les rendre bon marché » |
| Respect des règles communes et propriété | confirmée | l. 109 « Le respect d'autrui, c'est la **propriété** […] La justice, c'est le **juge impartial** » |
| M. Meyer inventeur de la POO | absente | l. 121 « la conception par contrat de Bertrand Meyer » seulement |
| Meyer explique comment rédiger des contrats | confirmée | l. 121 ; l. 265 |
| Une entrée, un milieu et une sortie | surprise | l. 121 préconditions, postconditions, « les invariants sont ce qui doit rester vrai quoi qu'il arrive » : le milieu est une règle, pas une étape |
| Tout doit être hermétique | confirmée | l. 107 « exécution _hermétique_ » ; l. 111 « le contrat doit aussi être la seule entrée » |
| 3 rôles : rédacteur, producteur, juge | surprise | l. 197 « Tu n'as pas trois rôles : tu en as un seul, répété trois fois » |
| Le bureau des contrôles | surprise | l. 147 « bureau des contrats » ; l. 151 corrigé en « bureau de contrôle » = le juge, image du chantier |
| Contrôles sous 3 formes | confirmée + surprise | U en propose deux (l. 169) ; l. 173 « Je te propose trois couches au lieu de deux » |
| Squelette mécanique, déterministe | confirmée | l. 175 « déterministes, binaires, peu coûteux, et surtout ils bloquent » |
| Chair : réflexion sur sa propre intention, et décider | confirmée | l. 177 « conforme à l'intention et au réel » ; l. 189 « La chair valide et décide » |
| Points vitaux : base enrichie séance après séance | confirmée (« signes vitaux ») | l. 179 ; l. 183 « Commence par de simples statistiques descriptives » |
| Préparer le premier tour du pilote | absente | jamais mentionné |

## 2. Prédictions A1-A14

| N° | Verdict | Citation |
|---|---|---|
| A1 | confirmée | l. 42-46 ; l. 52 « des branches qui vivent un jour » |
| A2 | confirmée, au-delà | l. 44 « Rien n'entre sur le tronc sans passer la batterie de tests » ; l. 113 tests tirés du contrat avant le producteur (r6) |
| A3 | confirmée, autre forme | l. 74 « Tout changement de contrat entre modules devient un ticket à part. Tu le fais en premier » ; l. 285 « Il manque le contrat de la jointure » : un contrat avant, pas un test après |
| A4 | confirmée | l. 76 « Les fichiers partagés ont un seul propriétaire » ; l. 111 périmètre par dossier |
| A5 | absente | ni guide de style ni lint ; voisin : l. 117 « Chaque erreur répétée devient un contrôle, pas une règle » |
| A6 | confirmée | l. 121, 143 |
| A7 | absente (voisine) | pas la règle appelant/fournisseur ; l. 221 « à qui la faute, le contrat, le producteur ou le juge ? » |
| A8 | absente | — |
| A9 | confirmée en partie + surprise | l. 151 « celui qui écrit la commande n'est pas celui qui vérifie le travail » ; l. 197 « un seul » rôle ; conflit de l'orchestrateur non abordé |
| A10 | confirmée | l. 175 |
| A11 | confirmée | l. 179 « une troisième couche, qui n'est ni squelette ni chair » |
| A12 | confirmée + surprise | l. 179-183 ; l. 181 « Le juge IA appartient à cette couche » |
| A13 | surprise | l. 135, 151 : l'inspecteur = le juge, pas un audit interne séparé |
| A14 | absente | seul livre cité : _Software Engineering at Google_, l. 263 |

## 3. Absences prévues (§ 3 des attentes)

| Prévision | Verdict | Citation |
|---|---|---|
| Scrum et budget peu présents | confirmée | Scrum cité une fois, l. 32 |
| Horizon et linéage peu présents | surprise : plus présents | l. 30 « l'attracteur global, ou l'horizon » ; l. 205 « épique parente » ; l. 221 « le lien avec l'horizon se coupe en deux » |
| Pilote livres audio | confirmée (absent) | — |
| Part hors système | confirmée, féconde | l. 109 : le mythe donne propriété / juge impartial |

## 4. Surprises (dans la décomposition, absentes des attentes)

1. Conflit sémantique et mesure par fichiers touchés — l. 68, 70
2. Merge un par un, jointure d'abord seule — l. 74, 77
3. PR auto-relue = juge fragile ; goulot = relecture — l. 79
4. Juge IA = signe vital, taux d'accord — l. 181
5. Un seul motif répété — l. 197-199
6. Lien à l'horizon coupé en deux — l. 221
7. Ossification et deux points d'arrêt — l. 223, 225
8. SOLID mauvais outil (contredit `porte_solid_parallelisation`) — l. 121
9. Séparer la fusion de la décision — l. 119
10. Feature flag : déployer ≠ publier, éteint dès le jour 1, date de retrait — l. 157, 165, 287
11. Découper par périmètre, pas par rôle (grille des 52 rôles) — l. 279
12. Trois instances du même modèle ≠ trois avis — l. 281
13. Condition d'arrêt de la boucle, voie courte — l. 289
14. Heuristiques écrites mais non appliquées — l. 117

## Bilan
Tes 17 phrases : 11 confirmées, 4 surprises, 2 absentes. Mes 14 prédictions : 9 confirmées, 4 absentes, 1 surprise. Les surprises se concentrent sur le juge et l'intégration.
