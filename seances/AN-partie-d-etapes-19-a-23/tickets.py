# Séance AN, étape 23 : écrit backlog/tickets/T-xxx.md selon backlog/gabarit-ticket.md (Claude, à la place d'un agent).
import sys
from pathlib import Path
R = Path(sys.argv[1]); sys.path.insert(0, str(R / "scripts/verrous"))
from commun import sha
DOR = sha((R / "backlog/DoR.md").read_bytes())[:12]
T = [
("T-001", "E-01", "S-2, S-15, S-17, S-18", "F-1", "Admettre un livre : attestation de libre disposition",
 "En tant que moi, je veux que l'outil exige une attestation de libre disposition avant toute étape, afin de ne traiter que des livres libres de droits",
 ["Étant donné un dossier de livre sans licence.json, quand je lance une commande autre que `attester` (S-17), alors l'outil s'arrête-t-il avec le code 10 et un message en français qui nomme l'attestation manquante ?",
  "Étant donné un licence.json avec titre, motif, source et date, créé par `attester <pdf>` puis rempli par moi, dont le motif est « domaine public » ou une licence qui autorise l'adaptation, quand je lance `extraire`, alors l'étape démarre-t-elle ?",
  "Étant donné un licence.json dont le motif est une licence CC ND, ou dont un des quatre champs manque, quand je lance `extraire`, alors l'outil s'arrête-t-il avec le code 10 ?",
  "Étant donné un PDF, quand je lance `attester <pdf>`, alors livre.json (id, titre, chemin du PDF) et un licence.json à remplir sont-ils créés dans le dossier de travail du livre ?"],
 ["Juger soi-même le statut juridique du livre : l'attestation est remplie par moi.", "Livres achetés ou non libres de droits (P-001/O-2)."],
 ["outil/cli.py", "outil/erreurs.py", "outil/licence.py", "outil/tests/test_licence.py"], ["aucune"],
 ["Interroger une base de droits en ligne : aucun parent ne la porte et l'outil tourne hors ligne (S-21)."]),
("T-002", "E-01", "S-3, S-12, S-18", "F-2", "Extraction du texte d'un PDF à couche de texte",
 "En tant que moi, je veux extraire par page les blocs de texte du PDF, avec leurs coordonnées et leur police, afin que les étapes suivantes travaillent sur le texte du livre",
 ["Étant donné un PDF à couche de texte et une attestation valide, quand je lance `extraire`, alors blocs.json, produit avec PyMuPDF, contient-il, pour chaque page, ses blocs de texte avec coordonnées et police ?",
  "Étant donné un PDF dont aucune page n'a de texte (scan), quand je lance `extraire`, alors l'outil s'arrête-t-il avec le code 20 et un message en français qui nomme la cause, sans tenter d'OCR ?"],
 ["OCR d'un PDF scanné (exclu par l'horizon).", "Tri des blocs gardés ou retirés (T-004)."],
 ["outil/extraction.py", "outil/cli.py", "outil/tests/test_extraction.py", "outil/tests/donnees/"], ["T-001 (l'extraction exige l'attestation)"],
 ["Extraction par pdftotext : perd les coordonnées et la police dont le filtre a besoin (S-3, S-12)."]),
("T-003", "E-01", "S-4, S-16, S-18", "F-3", "Chapitres de premier niveau",
 "En tant que moi, je veux la liste ordonnée des chapitres de premier niveau du livre, afin que l'audio soit découpé comme le livre",
 ["Étant donné un PDF dont les signets de premier niveau sont A, B, C, quand je lance `extraire`, alors chapters.json contient-il exactement 3 chapitres numérotés 1, 2, 3, intitulés « Chapitre 1 - A », « Chapitre 2 - B », « Chapitre 3 - C », avec leur page de début ?",
  "Étant donné un PDF qui a des signets de deuxième niveau, quand je lance `extraire`, alors ces signets sont-ils absents de chapters.json ?",
  "Étant donné un PDF sans signets exploitables, quand je lance `extraire`, alors l'outil s'arrête-t-il avec le code 30 et un message en français qui nomme la cause ?"],
 ["Lire la table des matières imprimée quand les signets manquent (dette S-20).", "Contrôler l'écart entre signets et table imprimée : il se voit à l'écoute."],
 ["outil/chapitres.py", "outil/cli.py", "outil/tests/test_chapitres.py", "outil/tests/donnees/"], ["T-002 (lit le même PDF après l'attestation)"],
 ["Analyser le texte de la table des matières imprimée : plus fragile que les signets au tour 1 (S-4, moyen supposé)."]),
("T-004", "E-02", "S-5, S-16", "F-4, F-5", "Filtre : garder le texte de l'auteur, rien d'autre",
 "En tant que moi, je veux que seuls les mots de l'auteur soient gardés, chaque passage retiré étant noté avec sa page et sa règle, afin d'écouter le livre sans marges, notes ni index",
 ["Étant donné un PDF de test qui contient une marge haute et une marge basse (blocs répétés dans une bande de page), un numéro de page, un appel de note, une note, un tableau, une figure, une liste longue, une table des matières, un index, une bibliographie, une mention légale et la préface d'une autre personne, quand je lance `filtrer`, alors chacun est-il dans removed.json avec sa page et sa règle, et absent de kept.json ?",
  "Étant donné le même PDF, qui contient aussi un titre de chapitre, une préface et une dédicace de l'auteur et une citation dans le texte, quand je lance `filtrer`, alors chacun est-il dans kept.json ?",
  "Étant donné blocs.json, quand le filtre a tourné, alors chaque bloc est-il dans kept.json (rangé par chapitre) ou dans removed.json, jamais dans les deux, et le texte d'un bloc gardé est-il identique à celui de blocs.json ?",
  "Étant donné rules.yaml, quand je l'ouvre, alors porte-t-il un numéro de version et une règle nommée pour chaque catégorie citée dans les deux premiers critères ?"],
 ["Réécrire les renvois (T-005).", "Résumer, raccourcir ou reformuler un passage gardé.", "Produire removed.md (T-006)."],
 ["outil/filtre.py", "outil/rules.yaml", "outil/cli.py", "outil/tests/test_filtre.py", "outil/tests/donnees/"], ["T-003 (le texte gardé est rangé par chapitre)"],
 ["Un modèle de langue qui choisit les passages : non rejouable et peut résumer (horizon : « sans résumé ni coupe »)."]),
("T-005", "E-02", "S-6", "F-6", "Renvois vers un élément retiré réécrits",
 "En tant que moi, je veux que les renvois vers un tableau, une figure ou une note retirés soient réécrits, afin que l'audio ne cite pas un élément absent",
 ["Étant donné un passage gardé « comme le montre le tableau 3, la récolte baisse » dont le tableau 3 est retiré, quand je lance `filtrer`, alors la phrase gardée ne contient-elle plus « tableau 3 », par une règle de remplacement nommée dans rules.yaml ?",
  "Étant donné un passage gardé qui contient « (note 4) » dont la note est retirée, quand je lance `filtrer`, alors la parenthèse est-elle supprimée ?",
  "Étant donné un passage gardé « voir figure 5 » dont la figure est retirée, quand je lance `filtrer`, alors la formule de renvoi est-elle supprimée ?",
  "Étant donné un renvoi repéré sans règle de remplacement applicable, quand je lance `filtrer`, alors removed.json contient-il ce passage avec la mention « renvoi non réécrit » ?"],
 ["Réécrire autre chose que la formule de renvoi.", "Renvois vers un élément gardé : laissés tels quels."],
 ["outil/renvois.py", "outil/rules.yaml", "outil/cli.py", "outil/tests/test_renvois.py"], ["T-004 (agit sur kept.json)"],
 ["Supprimer toute la phrase qui contient un renvoi : coupe du texte de l'auteur (F-5)."]),
("T-006", "E-01", "S-7", "F-7", "Liste des passages retirés, en lecture seule, avant la synthèse",
 "En tant que moi, je veux lire la liste des passages retirés avant la synthèse, afin de repérer un retrait faux",
 ["Étant donné removed.json, quand je lance `filtrer`, alors removed.md range-t-il les passages retirés par chapitre, chacun avec sa page et sa règle ?",
  "Étant donné removed.md produit, quand je tente de l'écrire, alors le système refuse-t-il l'écriture (fichier en lecture seule) ?",
  "Étant donné un dossier sans removed.md, quand je lance `synthetiser`, alors l'outil refuse-t-il de démarrer la synthèse ?"],
 ["Modifier un retrait depuis la liste : un retrait se corrige par la règle (T-007).", "Juger les retraits à part : ils sont vus, pas jugés."],
 ["outil/liste.py", "outil/cli.py", "outil/tests/test_liste.py"], ["T-005 (la liste comprend les renvois non réécrits)"],
 ["Une page HTML interactive : la lecture seule suffit et un fichier texte s'ouvre partout."]),
("T-007", "E-03", "S-8, S-16, S-18", "F-8, F-9", "Relance après changement de règle, 3 au plus",
 "En tant que moi, je veux corriger un retrait faux en changeant rules.yaml puis en relançant, sans dépasser 3 relances ni le 2026-12-20, afin d'obtenir un livre écoutable dans le budget",
 ["Étant donné un passage retiré à tort par une règle, quand je retire cette règle de rules.yaml et lance `relancer`, alors le passage est-il absent de removed.md et présent dans kept.json ?",
  "Étant donné state.json à 1 relance, quand je lance `relancer`, alors le compteur passe-t-il à 2 et l'outil l'affiche-t-il ?",
  "Étant donné state.json à 3 relances sans verdict « oui », quand je lance `relancer`, alors l'outil refuse-t-il avec le code 40 et un message en français qui nomme la cause ?",
  "Étant donné une date système postérieure au 2026-12-20, quand je lance `relancer`, alors l'outil refuse-t-il avec le code 40 et un message en français qui nomme la cause ?",
  "Étant donné state.json, quand je lance `etat`, alors l'outil affiche-t-il le nombre de relances et la date limite ?",
  "Étant donné une relance qui a rétabli un passage, quand je lance ensuite `synthetiser`, alors le journal compte-t-il ce passage parmi les phrases synthétisées ?"],
 ["Décider de l'arrêt : c'est ma décision.", "Relancer la synthèse audio (T-008 la rejoue sur commande)."],
 ["outil/relance.py", "outil/cli.py", "outil/tests/test_relance.py"], ["T-006 (la relance rejoue filtre, renvois et liste)", "T-011 (journal de la synthèse)"],
 ["Corriger un retrait à la main dans kept.json : non rejouable, contraire à l'horizon (« en changeant la règle »)."]),
("T-008", "E-01", "S-9, S-13, S-21", "F-2", "Voix de synthèse française, locale et hors ligne",
 "En tant que moi, je veux que le texte gardé soit lu en voix de synthèse française sur ma machine, afin d'avoir l'audio de chaque chapitre sans abonnement",
 ["Étant donné kept.json et removed.md produit, quand je lance `synthetiser`, alors chaque chapitre a-t-il un fichier audio produit par Piper avec une voix française, phrase par phrase ?",
  "Étant donné la machine sans accès au réseau, quand je lance `synthetiser`, alors la synthèse aboutit-elle ?"],
 ["Juger la qualité de la voix : seule mon écoute la juge (R-01).", "Compter les écarts de synthèse (T-011).", "Assembler le M4B (T-009)."],
 ["outil/synthese.py", "outil/cli.py", "outil/tests/test_synthese.py"], ["T-006 (la synthèse ne démarre qu'après la liste)"],
 ["Service de synthèse en ligne payant : abonnement et coût par relance (S-13)."]),
("T-011", "E-02", "S-9, S-16, S-18", "F-5", "Aucune phrase gardée sautée en silence",
 "En tant que moi, je veux que la synthèse rende compte de chaque phrase gardée, afin que tout le texte gardé soit lu, sans coupe",
 ["Étant donné une phrase dont la synthèse échoue, quand `synthetiser` tourne, alors la phrase est-elle inscrite au journal au lieu d'être sautée ?",
  "Étant donné un écart de 5 % ou plus entre les mots gardés et les mots synthétisés, quand la synthèse se termine, alors l'outil s'arrête-t-il avec le code 50 et un message en français qui nomme la cause ?",
  "Étant donné une synthèse sans erreur, quand je lis le journal, alors le nombre de phrases synthétisées est-il égal au nombre de phrases gardées ?"],
 ["Juger la tolérance de 95 % à l'écoute : c'est moi (R-01).", "Produire la voix (T-008)."],
 ["outil/synthese.py", "outil/journal.py", "outil/tests/test_journal.py"], ["T-008 (la synthèse à compter)"],
 ["Sauter les phrases en échec pour finir quand même : coupe silencieuse du texte (F-5)."]),
("T-009", "E-01", "S-10, S-14", "F-2, F-3", "Un seul M4B à repères de chapitre",
 "En tant que moi, je veux un seul fichier M4B avec un repère par chapitre, afin de l'écouter et d'y naviguer dans un lecteur audio ordinaire",
 ["Étant donné les audios de chapitre et chapters.json à N chapitres, quand je lance `empaqueter`, alors un seul fichier .m4b en AAC est-il produit ?",
  "Étant donné ce fichier, quand je lis ses métadonnées avec ffprobe, alors a-t-il N repères intitulés « Chapitre N - Titre » dans l'ordre de chapters.json ?",
  "Étant donné le code d'empaquetage, quand je le lis, alors la concaténation, l'encodage AAC et les repères passent-ils par ffmpeg et un fichier de métadonnées ?"],
 ["Vérifier la compatibilité avec mon lecteur : elle se voit à l'écoute.", "Couverture, illustrations ou autres métadonnées que les chapitres."],
 ["outil/empaquetage.py", "outil/cli.py", "outil/tests/test_empaquetage.py"], ["T-008 (audios de chapitre)", "T-003 (chapters.json)"],
 ["Un fichier MP3 par chapitre : l'horizon demande un seul M4B à chapitres."]),
("T-010", "E-01", "S-11, S-16", "F-10", "Protocole d'écoute et verdict",
 "En tant que moi, je veux le chapitre 1 en entier et 3 extraits tirés au hasard, puis enregistrer mon verdict, afin de juger seul le livre audio",
 ["Étant donné le M4B produit, quand je lance `ecouter`, alors un fichier du chapitre 1 en entier et 3 extraits tirés au hasard sont-ils produits, et la graine du tirage est-elle journalisée ?",
  "Étant donné les extraits écoutés, quand je lance `verdict oui` ou `verdict non` avec ma décision de continuer ou d'arrêter, alors verdict.json contient-il ce verdict, la date et la décision ?",
  "Étant donné un verdict avec la décision d'arrêter, quand je lance `verdict non` avec cette décision, alors verdict.json contient-il la date et le motif que je donne ?",
  "Étant donné un dossier sans M4B, quand je lance `verdict`, alors l'outil refuse-t-il d'écrire un verdict ?",
  "Étant donné le code de l'outil, quand on cherche ce qui écrit verdict.json, alors la seule source est-elle la commande `verdict` que je tape ?"],
 ["Toute mesure automatique de la qualité qui produirait ou remplacerait le verdict.", "Intégrer l'écoute à ma routine quotidienne (P-001/O-3)."],
 ["outil/ecoute.py", "outil/cli.py", "outil/tests/test_ecoute.py"], ["T-009 (M4B)"],
 ["Écouter le livre entier avant le verdict : le contrat de l'horizon fixe chapitre 1 + 3 extraits."]),
("T-012", "E-01", "S-17", "F-2", "Parcours de bout en bout sur un livre de ma liste",
 "En tant que moi, je veux dérouler tout le parcours sur un vrai livre libre de droits de ma liste, afin d'avoir le M4B à écouter avant le 2026-12-16",
 ["Étant donné un livre libre de droits de ma liste et son PDF, quand je lance dans l'ordre `attester`, `extraire`, `filtrer`, `synthetiser`, `empaqueter` et `ecouter`, alors un M4B à chapitres et les fichiers d'écoute sont-ils produits sans code d'erreur ?",
  "Étant donné un PDF scanné, quand je déroule le même parcours, alors s'arrête-t-il à `extraire` avec le code 20 ?",
  "Étant donné le parcours déroulé, quand je lis le code de l'outil, alors l'interface est-elle une ligne de commande, sans endpoint HTTP ?"],
 ["Écouter et donner le verdict : c'est moi (T-010).", "Traiter un second livre (hors PG-001)."],
 ["outil/cli.py", "outil/tests/test_parcours.py"], ["T-010 (écoute)", "T-007 (relance)"],
 ["Un tableau de bord graphique : le SRD fixe une ligne de commande (S-17)."]),
]
def puces(l): return "\n".join(f"- {x}" for x in l)
for (i, ep, srd, prd, titre, recit, crit, hors, fich, dep, alt) in T:
    (R / f"backlog/tickets/{i}.md").write_text(f"""---
id: {i}
parent: {ep}
parent_hash: A_SCELLER
srd: {srd}
prd: {prd}
dor: {DOR}
taille:
date: 2026-12-10
provenance: Claude (séance AN), étape 23 du SaaS v1, gabarit GAB-T-001 ; rédigé par Claude à la place d'un agent (fuite notée)
---
# {i} — {titre}

## Récit
{recit}.

## Critères
{puces(crit)}

## Hors périmètre
{puces(hors)}

## Fichiers autorisés
{puces(fich)}

## Dépendances
{puces(dep)}

## Alternatives rejetées
{puces(alt)}

## Questions ouvertes
- aucune
""", encoding="utf-8")
print(len(T), "tickets")
