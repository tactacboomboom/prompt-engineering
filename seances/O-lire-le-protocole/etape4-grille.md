## G1 (N1)
Question : Chaque note donne-t-elle le nombre de blocs de questions-réponses de sa conversation ?
Preuve : script et lecture : présence d'un nombre de blocs dans chaque note (script), et que ce nombre désigne bien le compte des blocs de la conversation (lecture)

## G4 (N4)
Question : Chaque bloc du sommaire a-t-il un titre qui résume ce bloc ?
Preuve : lecture : pour chaque bloc, le titre comparé au contenu du bloc dans le `raw.md`

## G5 (N5)
Question : Chaque titre tient-il en quelques mots, comme une étiquette ?
Preuve : script et lecture : nombre de mots de chaque titre (script), et forme d'étiquette plutôt que de phrase (lecture)

## G6 (N6)
Question : Chaque titre résume-t-il la question et la réponse prises comme un seul ensemble ?
Preuve : lecture : pour chaque bloc, le titre comparé au message de l'utilisateur et à la réponse de l'IA réunis

## G7 (N7)
Question : Chaque titre emploie-t-il les mots les plus clairs, quelle qu'en soit la source ?
Preuve : lecture : les mots de chaque titre, jugés sur leur clarté et non sur leur provenance

## G8 (N8)
Question : Chaque transition dit-elle ce qui a déclenché le bloc suivant ?
Preuve : lecture : chaque transition, comparée à la fin du bloc qui précède et au début du bloc qui suit

## G9 (N9)
Question : Chaque transition dit-elle le lien logique entre les deux blocs qu'elle relie ?
Preuve : lecture : chaque transition, comparée aux deux blocs qu'elle relie

## G10 (N10)
Question : Y a-t-il une transition entre chaque paire de blocs consécutifs ?
Preuve : script : nombre de transitions de chaque note, égal au nombre de blocs moins un, sans paire consécutive sans transition

## G11 (N11)
Question : Les transitions ont-elles une forme libre, sans formule imposée ?
Preuve : lecture : l'ensemble des transitions d'une note, à la recherche d'un gabarit répété à l'identique

## G12 (N12)
Question : Chaque transition fait-elle au plus deux phrases ?
Preuve : script : nombre de phrases de chaque transition

## G14 (N14)
Question : Chaque bloc porte-t-il deux plages de lignes du `raw.md`, une pour l'utilisateur et une pour l'IA ?
Preuve : script : pour chaque bloc, présence de deux plages de lignes, l'une marquée utilisateur, l'autre marquée IA

## G15 (N15)
Question : Chaque bloc est-il numéroté ?
Preuve : script : présence d'un numéro devant chaque bloc

## G16 (N16)
Question : Chaque bloc correspond-il à un message de l'utilisateur suivi de la réponse de l'IA ?
Preuve : script et lecture : les plages de chaque bloc confrontées aux limites des messages dans le `raw.md` (script), et que la plage utilisateur couvre un message de l'utilisateur suivi de sa réponse (lecture)

## G17 (N17)
Question : Les `raw.md` sont-ils restés intacts ?
Preuve : script : empreintes des `raw.md` avant et après la production du livrable

## G18 (N18)
Question : Chaque bloc qui revient sur un bloc antérieur porte-t-il un renvoi visible à côté de son titre ?
Preuve : lecture : repérage des blocs qui reviennent sur un bloc antérieur, puis présence d'un renvoi à côté de leur titre

## G19 (N19)
Question : Le sommaire est-il une liste numérotée où la transition est écrite sous le titre de chaque bloc ?
Preuve : script : structure de chaque note : liste numérotée, et transition placée sous le titre de chaque bloc

## G20 (N20)
Question : Le schéma et le sommaire forment-ils un seul objet ?
Preuve : lecture : absence, dans chaque note, d'un schéma distinct du sommaire

## G21 (N21)
Question : Le livrable ne contient-il que l'index (compter, titrer, transitions, schéma, note) ?
Preuve : lecture : tout contenu de chaque note qui ne relève pas du compte, des titres, des transitions, du schéma ou de la note

## G22 (N22)
Question : Le livrable couvre-t-il les 6 dossiers de conversation du vault ?
Preuve : script : pour chacun des 6 dossiers de conversation du vault, présence d'une note de sommaire

## G23 (N23)
Question : Le livrable est-il exempt de sommaire global de toutes les conversations ?
Preuve : script : absence d'un fichier ou d'une section qui réunit les sommaires de plusieurs conversations

## G24 (N24)
Question : Le livrable comprend-il une note dans le vault ?
Preuve : script : présence d'au moins une note de sommaire dans le dossier du vault

## G25 (N25)
Question : Y a-t-il exactement une note par conversation ?
Preuve : script : nombre de notes de sommaire par dossier de conversation, égal à 1

## G26 (N26)
Question : La note de chaque conversation est-elle rangée dans le dossier existant de cette conversation ?
Preuve : script : chemin de chaque note, situé dans un dossier de conversation qui existait avant le livrable

## G27 (N27)
Question : La note contient-elle le sommaire seul ?
Preuve : lecture : tout contenu de chaque note en dehors du sommaire

## G28 (N28)
Question : Aucune métadonnée par conversation n'est-elle ajoutée ?
Preuve : script et lecture : absence d'en-tête de métadonnées (frontmatter, propriétés) dans chaque note (script), et absence d'autres informations descriptives sur la conversation (lecture)

## G29 (N29)
Question : Chaque note porte-t-elle sur un seul `raw.md`, celui du dossier de sa conversation ?
Preuve : script : les plages de lignes de chaque note renvoient toutes au seul `raw.md` du dossier où la note est rangée
