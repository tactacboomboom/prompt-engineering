# Séance Y — Scrum pour une équipe humain + agent (2026-12-04)

Séance imprévue : une discussion, en direct, partie d'une question sur les micro buts.
Rien n'a été produit par le protocole (pas d'agents, pas de juges) : **tout ce qui vient de Claude est 🔸 hypothèse, contaminé au sens de la D2 de V**. Coût : gratuit (en direct), plus une lecture web.

Le chemin : micro but → fiches de `references/` → chaîne des buts → verrou CI parent-enfant → conjecture 95 % → mesure mécanique → le réel → adoption → PO → Scrum humain + agent → métiers IT.

---

## 1. Tes mots, dans l'ordre (100 % tes mots, copiés tels quels)

1. « en quoi notre concept des micros but peut se plug auxfichier téléchargés du repo claude protheses »
2. « impoissible de lire. résumé moi tout ça en ultra condensé »
3. « tu peux me retro ingénieurer comment on arrive à attracteur global en partant de micro but avec tous les outils de references/ ? schéma coilorés condensé encadré »
4. « imagine on vérouille toute cette chaine avec des scripts et du CI. T'as vu entre la chaîne de document. Y'avait le concept de parent enfant etc. »
5. « Du coup, si pour chaque projet, on rempli le MRD BRD PRD SRD et que au Code on démarre le micro-but linéagé à tout ce qu'il y a au dessus. Et que dans une session de micro-but, on ne fasse rien in line mais qu'on orchestre des producteurs et des juges et des scripts pour avoir un sueil de 95% de confiance du micro-but. Conjecture »
6. « "ALORS ≥ 95 % des micro buts « OK » le sont aussi dans le réel" comment est-ce que ça se démontre mécaniquement ? pcq là ce ne sont que des mots à plusieurs définitions possibles. »
7. « En fait le réel c'est l'utilisateur c'est ça ? »
8. « "tu es l'utilisateur. Tu ne fais que constater si tu t'en sers" c'est pas ce qu'on appelle "le taux d'adoption" ? »
9. « c'est marrant ça me fait penser au travail d'un PO. En fait, les humains avaient déjà tout inventé ? »
10. « "Ce qui reste à inventer, c'est la façon de les adapter à une équipe rapide, peu coûteuse et sans mémoire" très intéressant. On réinvente scrum mais pour un team Humain + Agent IA conversationnel. PS : c'est quoi QA ? »
11. « En fait, l'horizon, c'est scrum mais adapter à une équipe rapide, peu coûteuse et sans mémoire »
12. « sauf que cet horizon découle du raisonnement eu dans cette conversation. Or, si on utilise cette phrase comme horizon. Je vais oublié comment on en est arrivé là et notre protocole de décomposition des attribus, définition etc va partir en cacahuète. Alors que tout était gratuit ici. | PS : Tu dis que QA c'est les juges et les scripts. Mais si on a une bijection entre le monde IT et nous. Pourquoi on définierai pas l'ensemble des métiers et un isomorphisme avec notre protocole ? Pcq si on veut notre process carré de chez carré, ça veut dire qu'il doit avoir tous les rôle d'une équipe IT en vrai non ? »
13. « J'avais justement commencé à travailler sur ce sujet ici : "https://clairespecs.vercel.app/ecosystem.html". » (onglets cités : Ecosystem, SOLID & Pipeline, Nature, Métiers, Préfecture, Théorèmes, Rôles IT)
14. « oui grave la trace je pars ce WE et reviens lundi. Il faut que ce qu'on vient de faire on le fasse persister. »

---

## 2. Le chemin (propositions de Claude, 🔸 hypothèse)

### 2.1 Micro but ↔ fiches de `references/`
| Notre concept | Fiche |
|---|---|
| Porte du micro but (5 oui) | `gate-dor` : porte d'entrée, même verdict si on rejuge sans rien changer |
| « c'est fait quand… » + DoD | `gate-dod` : oui ou non, tous les critères (ET), « fait » = utilisable dans le réel |
| Micro but | `sprint-planning` : pourquoi (micro but) / quoi (DoD) / comment (plan) |
| Horizon | `north-star` (mesure) + `jtbd` (pourquoi) |
| Micro but gravé avant | `okrs` : cible fixée avant le travail, sinon elle habille au lieu de mesurer |
| Horizon daté et figé | `volatilite` : déclencheurs de révision vérifiables |
| Clôture | `sprint-review` + `retrospective` |

### 2.2 De la brique à la maison (attracteur global)
```
🟥 ATTRACTEUR GLOBAL (maison)   jtbd · north-star · pr-faq · volatilite
🟧 OBJECTIFS (gros œuvre)       okrs · impact-mapping
🟨 EPICS (4 murs) ⚠ manquant    usm (squelette ambulant) · moscow · go-product-roadmap
🟩 SPRINT (1 semaine)           backlog-refinement · sprint-planning · sprint-review · retrospective
🟦 MICRO BUT (brique)           entrée gate-dor · sortie gate-dod
   ▼
🟪 RÉEL → ledger → nourrit la north-star (la brique corrige la maison)
```
Une brique qui casse est la seule raison de toucher à l'étage du dessus.

### 2.3 Verrou CI parent-enfant (repris de la chaîne de documents de claude-prostheses)
Chaque enfant déclare son parent : `⮌ hérite: <fichier>#<section>`. Le CI refuse si :
1. un enfant n'a pas de parent ;
2. le parent cité n'existe pas ;
3. un étage est sauté ;
4. un enfant est « fini » alors que son parent ne l'est pas ;
5. la porte n'a pas ses 5 oui, ou la DoD est vide ;
6. un horizon figé a été modifié.

Leçon de la chaîne de documents : **le script voit le lien, pas sa vérité** (un jour, tout était vert sur un faux parent). Un orphelin assumé vaut mieux qu'un parent inventé ; le script juge la forme, un juge vierge juge le sens.

### 2.4 Conjecture
> SI MRD → BRD → PRD → SRD sont remplis et reliés parent-enfant, ET le micro but (étage Code) hérite de tout ce qui est au-dessus avec un CI vert, ET la séance ne fait rien en direct (producteurs → juges vierges → scripts), ALORS ≥ 95 % des micro buts « OK » le sont aussi dans le réel.

Failles :
1. Juges = même modèle → ils se trompent ensemble (3 juges à 80 % ≠ 99 %).
2. Remplir 4 documents avant la brique repousse le réel (« Rome… ») → une page par document, en squelette.
3. Le haut de la chaîne bouge → parent périmé → `volatilite`.
4. Si la preuve n'est pas réelle, 95 % ne mesure que la forme (Goodhart).

### 2.5 Démonstration mécanique
1. **Avant la séance** : chaque phrase de la DoD porte `preuve:` (🤖 commande + résultat attendu, ou 👤 question oui/non) et `quand:` (date du contrôle). Le CI interdit de modifier ce bloc après le démarrage.
2. **Fin de séance** : `verdict.json` = lien parent + juges + scripts. OK_système = tout est vert.
3. **À la date prévue** : 🤖 le script relance la commande ; 👤 tu réponds oui/non, tes mots copiés. OK_réel = toutes les preuves sont oui.
4. **Calcul** : borne basse de Clopper-Pearson à 95 % ≥ 0,95 → il faut 59 OK sur 59 (environ 2 mois à une séance par jour). Un seul échec dans la série → on cherche la faille.

### 2.6 Le réel, l'adoption
- Le réel = ce que le système ne contrôle pas : 🤖 le monde (le site répond, un test passe) et 👤 ton usage (tu démarres seul). Pas le réel : « j'ai rempli », « le juge a dit oui ».
- Tu n'es pas le contrôleur du travail (juges + scripts) : tu témoignes seulement de ton usage.
- **Correct** (fait ce que dit la DoD) ≠ **adopté** (tu t'en sers). Il faut les deux.
- Taux d'adoption = livrables utilisés à la date fixée ÷ livrables déclarés OK. Candidat North Star, parce qu'il mesure hors du système (le KR-OK actuel reste dans le système).

### 2.7 Scrum humain + agent
| Scrum | Chez nous |
|---|---|
| Product Owner | toi : pourquoi, priorités, adoption |
| Scrum Master | Claude : orchestre, ne produit pas |
| Dev Team | agents producteurs |
| QA (*Quality Assurance* : vérifier avant de déclarer fini) / DoD | juges + scripts |

Ce qui est nouveau, ce sont les contraintes : ⚡ rapide (cycle = 1 séance) · 💸 peu coûteux (plusieurs producteurs et plusieurs juges) · 🧠 sans mémoire (kernel + lignage). Le goulot n'est plus la production, c'est ton attention.

### 2.8 Métiers IT → protocole
- Une correspondance (avec ses trous), pas un isomorphisme : un même agent cumule plusieurs rôles.
- « Carré » ≠ tous les rôles : Scrum s'est volontairement limité à 3. Règle de V : **tirer, pas pousser** ; un rôle n'entre que quand son absence a fait casser quelque chose de réel.
- Première table (improvisée) : PO ✅ · SM ✅ · dev ✅ · QA ✅ · architecte 🟨 · DevOps/CI ❌ · sécurité 🟨 · mémoire 🟨 · UX ❓ · data/mesure 🟨.
- Travail existant (projet Claire, lien seulement, étanchéité) : https://clairespecs.vercel.app/ecosystem.html. Onglets « Métiers » (54 rôles en 6 familles → étape du pipeline, couche d'architecture, zone) et « Rôles IT ». **La colonne qui manque : `rôle IT → pièce du protocole`.** L'onglet « Préfecture » affirme une bijection : elle reste à démontrer, avec la même rigueur que la conjecture des 95 %.

---

## 3. Ouvert (à trancher par toi)
- Q1 : **horizon**. Candidat dans tes mots (message 11). A = remplacer `horizon/2026-12-04.md` ; B = le compléter. Dans les deux cas, l'horizon hérite de ce fichier (message 12 : ne pas perdre le chemin).
- Q2 : North Star = taux d'adoption, ou rester sur KR-OK ?
- Q3 : graver le format « preuve + date » dans `kit/` ?
- Q4 : par quoi commencer : l'étage des epics (manquant) ou la colonne métiers → protocole ?
