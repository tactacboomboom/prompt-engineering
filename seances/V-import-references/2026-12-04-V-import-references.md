# Séance V — import des références (2026-12-04)

Micro but (gravé dans `micro/2026-12-04.md`) : « télécharger les doc et analyser en quoi il sert nos intérêts. »

## Fait
- Séance U commitée (`1af1401`).
- 31 documents importés dans `references/` (copie de `claude-prostheses/.claude/skills/pipeline/references`, identique au master). **Non commité** : la source est privée, ce repo est public.
- Premier fichier de `micro/` créé.

## Acquis
Statut : 🔸 hypothèse tant que ce n'est pas testé sur des séances réelles.

1. **Chaîne des buts** : horizon → epics → sprint (1 semaine) → séance (micro but). Epic = axe « quoi », sprint = axe « quand » : un epic s'étale sur plusieurs sprints, un sprint mélange plusieurs epics.
2. **Références utiles** pour cette chaîne : north-star, okrs, impact-mapping, usm, go-product-roadmap, moscow, backlog-refinement, gate-dor, sprint-planning/review/retrospective, daily-scrum, gate-dod, volatilite. Plus tard, pour chaque objet : jtbd, pr-faq, c4, event-storming, adr, risk-register. Hors sujet pour l'instant : porter, tam-sam-som, stakeholder-analysis.
3. **Piège de Goodhart** : mesurer le protocole avec le protocole (« étapes remplies ») tourne en rond. Parade : mesurer hors du système, ne modifier le protocole que quand un objet a cassé (tirer, pas pousser), chaque modification nomme l'échec réel qu'elle corrige.
4. **North Star** : % de séances, tous projets confondus, qui livrent leur micro but (KR-OK du ledger). Mesures d'entrée : coût, % de contexte à la clôture. Plus tard : les objets du portfolio. Étanchéité : seuls les chiffres des ledgers sont utilisés, jamais le contenu des autres projets.
5. **Porte du micro but** : 5 oui pour démarrer.
   1. relié à un epic et à l'horizon ;
   2. tient en une séance (≤ 70 %) ;
   3. la preuve vient du réel (et non « j'ai rempli ») ;
   4. la preuve se juge par oui ou non ;
   5. on peut échouer.
   - Gabarit : « Aujourd'hui je [verbe] [objet], pour [epic], c'est fait quand [preuve visible]. »
   - Test sur le micro but de V : 1 🟨, 2 ✅, 3 ❌, 4 ❌, 5 ❌.
6. **Découpe de la parole brute** : par le protocole (atelier, agents vierges) et non in-line, sinon le tri hérite des biais et du contexte de la séance. Les fragments sont cités mot à mot et vérifiés par script, puis l'utilisateur choisit ou assemble. Le but reste à 100 % ses mots (D1).
7. **Deux types de séance** :
   - 🧭 cadrage : parole brute → micro but + DoD, par le protocole ;
   - 🔨 production : micro but + DoD → DoD remplie, oui ou non.
   - Ne plus les mélanger : la séance V a cadré et produit à la fois.

## Points d'attention
- Les epics E1…E7 proposés en séance (voir, nourrir, faiblesses, v2, étager, construire, montrer) sont un découpage **in-line, donc contaminé** : à refaire par le protocole.
- Le plan actuel (nourrir toutes les étapes, puis v2) est une tranche verticale. USM propose plutôt un squelette ambulant : 1 étape nourrie → 1 verrou → 1 petit objet → en ligne.
- `references/` : à ajouter au `.gitignore` ou non (en attente).

## Suite
Séance W = première séance de **cadrage**. Brut de l'utilisateur → atelier (≈ 5 agents, ≈ 0,50–1 $, arrêt à 2 juges ACCEPTE) → micro but + DoD. DoD écrite dans le fichier de séance avant de lancer les agents (C2).
