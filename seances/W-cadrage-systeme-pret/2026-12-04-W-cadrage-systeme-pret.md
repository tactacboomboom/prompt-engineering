# Séance W : cadrage du système prêt à l'emploi (2026-12-04)
Type : 🧭 cadrage (D1 : on ne construit rien ici). Début : 17:03.

Parole brute (gravée dans `micro/2026-12-04-W.md` ; la version intacte reste privée, dans `prive/`) :
« Ce que je veux c'est mon système prêt à l'emploi que je peux utiliser lundi prochain à mon projet "projet pilote". »
Lundi prochain = 2026-12-07.

## DoD de W
La séance W est finie quand les trois conditions sont vraies :
1. un micro but et une DoD existent pour la prochaine séance de production ;
2. le micro but passe les 5 oui de la porte (`contrat/porte.md`), jugés par 2 juges (ACCEPTE) ;
3. chaque élément s'appuie sur les mots de l'utilisateur (citations vérifiées par script), et l'utilisateur le valide.

## Méthode
Atelier `../atelier/atelier.py`, racine `~/ateliers/W` (hors de `00_MES-PROJETS`, pour l'isolation).
Contrat `contrat/` calqué sur U : éclater → trancher → produire → 2 juges.
Arrêt : 2 juges ACCEPTE. Au plus 2 passes ; au-delà, on s'arrête et on explique.
Coût estimé : ≈ 1,25 $ par passe (dernier coût réel : U, 2,72 $ pour 11 agents).

## Passe 1 (atelier, 0,59 $, 2 juges ACCEPTE, 0 citation absente)
Sorties : `sorties/`. Micro but proposé : poser le protocole IA écrit dans le dossier du projet pilote.

## Réponses de l'utilisateur (mots exacts)
- Q5 « lundi prochain » : « a dans 3 jours » → lundi 2026-12-07.
- Q2 « mon système » : « Ca veut dire le protocole avec l'aterlier, et le concept de l'horizon et du micro but par séance » → le sens retenu par les agents (méthode écrite seule, sans l'outillage) est **faux**.
- Ajout : « je veux qu'on déploi un onglet attitré sur vercel consultable dès la fin de la séance. » → décision : l'onglet est fait dans la séance de production (X), pas dans W (D1).

## Passe 2 (2 juges seuls, 0,25 $, 0 citation absente)
Entrée : `micro-but-final.md`, déposé par script (`contrat2/deposer.py`), sources dans `demande2.md`. Sorties : `sorties2/`.
- Les deux juges : ACCEPTE, P1 à P5 OUI.
- Le juge B a écrit sa correction dans le mauvais champ : l'atelier l'a arrêté pour format (sur le fond, sa ligne est lisible).
- Même correction des deux juges sur l'élément 2 : « prêts à poser » ne se constate pas, alors que « posés dans le dossier du projet pilote » se juge par oui ou non.

## Hypothèse à tester dans une séance à part : la grille du « plus petit »
Statut : 🔸 hypothèse, non testée.
- Question : comment décider qu'une tranche est « la plus petite » ? Aujourd'hui, c'est un jugement de l'agent, pas une mesure.
- Grille remplie par 2 agents à l'aveugle, pour chaque option : nombre de choses à créer, nombre de choses à changer, réversible (oui ou non), retour du réel dès la séance (oui ou non), dépend d'un travail pas fait (oui ou non). Un script garde les options valides et prend la plus petite somme ; en cas d'égalité, l'utilisateur choisit entre 2.
- Déduction (pas un test) : sur W, l'utilisateur n'a pas pris la plus petite option. Il a élargi le système à protocole + atelier + horizon et micro but, plus l'onglet Vercel. Le test porte donc d'abord sur le filtre « options valides ».
- Coût estimé du test : ≈ 0,30 à 0,50 $ (2 agents et un script).
- Correction des juges validée par l'utilisateur (« correction ok ») : appliquée dans `micro-but-final.md`.

## Backlog de la séance X (production), proposé par Claude en PO
Une seule instance, en séquence. Arrêt à 70 % ou à 2 refus d'un juge.
1. B1 Mode d'emploi, une page (horizon → micro but → porte → atelier → clôture). Preuve : un testeur vierge (1 agent, ≈ 0,15 $) sort un micro but qui passe la porte, sans poser de question.
2. B2 Kit : `horizon/`, `micro/`, lien vers l'atelier, lignes du CLAUDE.md. Preuve : `atelier.py init` marche depuis un dossier vierge.
3. B3 Onglet Vercel « Mon système » sur le site du protocole ; rien du projet pilote (site public). Preuve : l'adresse répond et affiche le titre (relue deux fois, à cause du cache).
4. 2 juges vierges sur la DoD de `micro-but-final.md` (≈ 0,30 $).
5. B4 L'utilisateur ouvre Claude dans le projet pilote, « lis le mode d'emploi et démarre » : le kit y est posé par cette instance. Preuve : il démarre seul, oui ou non.

## Clôture
65 % (KR-OK), 2,80 $ de session + 0,84 $ d'agents, début 17:03. Passe heuristiques impossible : fichier du pool introuvable sur cette machine.
