--- KERNEL /goedel · 2026-12-04 · Prompt Engineering ---

[Contexte]
Séance T close à 91 % (Exécution). Tri des 55 heuristiques sur cas réels : 5 servent, 50 jamais (`seances/T-trier-les-heuristiques/sorties/bilan.md`). Horizon gravé : `horizon/2026-12-04.md`. Lanceur d'agents isolés construit, attaqué par 3 juges, versionné : repo privé `tactacboomboom/atelier` dans `00_MES-PROJETS/atelier/`, CI verte, 6 fuites ouvertes en issues (niveau système, Docker requis ; Docker et WSL2 absents). Architecture validée par le protocole : `seances/T-trier-les-heuristiques/architecture/`.

[Décisions]
D1 : l'utilisateur ne garantit que le but et l'horizon ; il ne vérifie rien et ne tranche au plus qu'une finale à 2 options. L'orchestrateur ne produit et ne tranche rien inline : il délègue tout à des agents vierges, des juges et des scripts. — Raison : un contexte contaminé fait dériver les réponses.
D2 : stratégie écrite dans le chat avant chaque envoi d'agents ; l'action de l'utilisateur dans un encadré coloré, une phrase de 5 mots maximum. — Raison : préserver son attention.
D3 : `horizon/AAAA-MM-JJ.md` = 100 % des mots de l'utilisateur, un fichier figé par version. — Raison : source unique de l'intention.

[Contraintes]
C1 : avant les agents, fixer le contrat (formats, noms, chemins) ; la chaîne s'arrête au premier fichier manquant. — Source : 3 fautes de copie de l'orchestrateur pendant T.
C2 : un seul juge ne prouve rien (juge 1 : 0 fuite, juge 2 : 12) ; trancher exige une citation autre que la phrase ambiguë. — Source : `findings.md`, séance T.

[Action]
Lancer l'architecture des buts (budget validé : 3 $) avec `../atelier/atelier.py`. Entrée : `~/ateliers/T4/commun/demande-buts.md` (mots exacts) + `horizon/2026-12-04.md`. Chaîne : éclater, trancher, produire, juger.

[Ouvert]
Q1 : le tableau de l'instance master n'a pas le projet `atelier` (à faire par le master).
Q2 : séance T commitée (4ae40d2), non poussée ; `revue-O.md` (fins de ligne + 4 lignes) et `.obsidian/` laissés hors commit.
Q3 : protocole IA v1 (leçons de T) non rédigé ; passe heuristiques non faite.
---
