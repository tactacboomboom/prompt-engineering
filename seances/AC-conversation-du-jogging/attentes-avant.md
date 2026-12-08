# Attentes écrites avant la lecture de la conversation du jogging (2026-12-08)

Figé dès le commit. Ce fichier n'est jamais modifié ; il sert au tri après la décomposition à l'aveugle (attendu / surprise), pas à la lecture.
Repère : `couches-systeme.md` (vault, `carnet-couches/`), état du 2026-12-07 (§ 1 à 10).

---

## 1. Tes attentes (100 % tes mots, copiés tels quels)

« Ce que je m'attends à trouver : Hier, lors de mon jogging, j'ai voulu creuser la notion d'organisation d'un repository. J'ai appris que les gros des GAFAM ne séparaient pas leur repo. Tout le monde travail sur un tronc unique. En fait, décomposer en parties étaient moins efficaces que ce qu'on croit à priori. Car, la sommes des parties fait rarement le tout à cause notamment des jointures. Déjà, elles sont compliqués à identifier, et on oubli toujours quelque chose lorsqu'on cherche à découper un domain en noms essentiels. Alors, ce que l'expérience à montré, c'est que ce qu'il fallait optimiser ce n'était pas le découpage du tronc. Mais de rendre l'erreur pas cher et de pouvoir tester vite. Aussi, des notions comme le respects des règles communes et la priopriété était très important. Ensuite, j'ai aussi appris que un certain M. Meyer inventeur de la POO à expliqué comment rédiger des contrats. Ultra intéressant, et très utile pour nous. Car on ne fait que ça de rédiger des contrats. Donc il faut une entrée, un milieu et une sortie. TOut doit être hermétique. Et il y a 3 "rôle" : le rédacteur du contrat, le producteur, juge. Aussi, il y avait le bureau des contrôles. Les contrôles existent sous 3 formes, le squelette (mécanique/déterministe), la chair (réflexion de l'humain vis à vis de sa propre intention et décider), les points vitaux (des contrôles qui alimentent une base de données à enrichir séance après séance). Enfin bref, je pense qu'il y a dans cette conversation plusieurs éléments qui vont nous permettent d'alimenter notre système et mieux le préparer au premier tour du pilote. »

---

## 2. Prédictions de Claude, relais par relais

Biais déclaré : Claude a lu tes attentes avant d'écrire, donc ces prédictions ne sont pas indépendantes des tiennes. Elles mesurent ce que le système actuel laisse prévoir, en plus de ce que tu as dit.

Classement prévu : **R** = renforce le schéma · **C** = contredit ou corrige · **N** = nouveau (absent du schéma).

| N° | Prédiction | Relais / brique visés | Classe |
|---|---|---|---|
| A1 | Le tronc unique est décrit avec ses mécanismes : branches courtes, interrupteurs (feature flags), revue obligatoire, tests avant fusion, fichiers `OWNERS`. | § 10.4 (arborescence) | R |
| A2 | « Rendre l'erreur pas chère » s'appuie sur une intégration continue et des tests rapides, lancés avant chaque fusion. | r6 (tests écrits avant, n'existe pas encore) ; motif fuite → script | R, et une priorité plus haute pour r6 |
| A3 | Les jointures entre les parties sont l'endroit où le travail fuit. Il faut donc un contrôle qui porte sur les liaisons entre les contrats, pas seulement sur chacun d'eux. | règle des 100 % (`∪Kᵢ = D`, aucun chevauchement) ; N2 « fuite par les interfaces » | C : la partition seule ne suffit pas, il manque un test d'intégration entre les `Kᵢ` |
| A4 | La propriété : chaque partie a un propriétaire nommé qui valide les changements. | colonne « décide » du § 3 | R, avec une extension : un propriétaire par fichier ou par dossier, pas seulement par relais |
| A5 | Les règles communes passent par un guide de style partagé et une vérification automatique (outils de lint, revue de lisibilité). | invariants I1 à I10 ; « règle écrite = rappel, hook = verrou » | R |
| A6 | Meyer, la conception par contrat : précondition, postcondition, invariant. | `Kᵢ` (entrée, sortie, forme) | R, plus un ajout : l'invariant (ce qui reste vrai pendant l'exécution) |
| A7 | Si la précondition est violée, la faute revient à l'appelant ; si c'est la postcondition, elle revient au fournisseur. Cela donne une règle pour attribuer une fuite. | r10 (fuite d'intention ≠ fuite d'exécution) | N : la fuite d'intention relève du rédacteur, la fuite d'exécution du producteur |
| A8 | La sous-traitance : un sous-contrat peut assouplir la précondition et durcir la postcondition, jamais l'inverse. | délégation entre rôles, τ₂ | N |
| A9 | Les trois rôles sont distincts. Le rédacteur du contrat n'est ni le producteur ni le juge. | I2, I6 ; finding de la séance Q (« un orchestrateur qui écrit des briefs y glisse des exigences ») | R, avec une correction : aujourd'hui, c'est l'orchestrateur qui rédige (τ₂). Ça le place en conflit de rôle. |
| A10 | Le squelette est un contrôle mécanique et déterministe. | I8, A₁ | R |
| A11 | La chair est la réflexion de l'humain sur sa propre intention, et sa décision. | I8 dit « la chair est mesurée » | C : la chair est une décision humaine, pas une mesure |
| A12 | Les points vitaux forment une base de contrôles, enrichie à chaque séance. | `C` (carte des risques), r11, `Hist` | R, avec une précision : `C` prend la forme d'une base de données, pas de fichiers en vrac |
| A13 | Le bureau des contrôles est une fonction séparée de la production et de l'orchestration, comme un audit interne. | I6, r9 | N : un relais ou un rôle de contrôle hors de l'orchestrateur |
| A14 | La source Google citée de mémoire (Potvin et Levenberg, 2016) est évoquée. | question ouverte de la séance AB : sources à vérifier | R, encore à vérifier |

## 3. Ce que Claude prédit peu présent ou absent
- Les rituels Scrum (sprint, daily, rétro) et le budget en temps et en $ : peu ou pas présents.
- L'horizon et le linéage (r0, r2) : peu présents.
- Le pilote des livres audio : cité au plus en conclusion, sans détails.
- Une part hors système (le jogging, des digressions) : présente, à classer « hors système ».
