# Architecture des buts (version 2)

## Ce qu'est un fichier de but
- Le but est enregistré dans un fichier pour qu'il ne se perde pas [Q1]
- Le fichier du but est l'objet que l'utilisateur manipule au quotidien [Q5]
- Un fichier de but contient le texte brut de l'utilisateur, sans aucun ajout, ni structure, ni découpage [Q12]

## Deux niveaux, deux rangements
- Le but est rangé en deux niveaux séparés, chaque niveau dans ses propres fichiers [Q6]
- Attracteur global : le texte de l'horizon entier tel quel, rangé dans `horizon/` comme dans l'existant [Q7]
- Micro but : l'intention du jour qui permet de ship aujourd'hui, rangé dans un dossier distinct `micro/` [Q8]
- Les deux dossiers sont la structure de rangement des fichiers de buts, côte à côte à la racine de l'atelier [Q16]
- Les fichiers de `horizon/` changent rarement, ceux de `micro/` changent souvent ["Celles du jour bougent vite. L'attracteur global bougent lentement."]

## Versionnage
- Chaque version est un fichier daté distinct et figé, `AAAA-MM-JJ.md`, dans le dossier de son niveau ; aucune version n'est modifiée après coup ["Ok, le graver ça c'est sûr."]
- Le versionnage repose sur l'arborescence des dossiers et la convention de nommage des fichiers, qu'un mécanisme outillé (dépôt git ou script) peut aussi gérer [Q11]
- L'architecture fixe la structure où les versions sont rangées et la règle qui les fait naître : une nouvelle version d'horizon quand l'utilisateur redonne son but en ses mots, une nouvelle version de micro but chaque jour de travail [Q14]

## Mise en évidence et accès
- Le but courant se voit d'un coup d'œil par son nom (la date la plus récente de chaque dossier fait foi), et ce qui a changé entre deux versions est rendu visible [Q3]
- Le fichier qui fait foi se localise sans chercher (dernier fichier daté de `horizon/` ou de `micro/`), une ancienne version se retrouve par sa date et un passage précis par recherche dans les fichiers [Q4]

## Repères et sommaire
- Aucune navigation n'est ajoutée à l'intérieur d'un fichier de but : tout repère reste hors du texte de l'utilisateur ["Je veux le but pur avec 100% de mes mots."]
- Option a : aucun sommaire, index ni repère (commun ou propre à l'agent) dans cette architecture, tout est renvoyé à plus tard [FINALE Q13]
- Option b : un emplacement hors des fichiers de but est prévu pour un sommaire et un index séparé, aux repères communs à l'utilisateur et à l'agent, rempli plus tard [FINALE Q13]

## Place dans l'atelier
- L'archi de l'atelier couvre l'organisation des dossiers et des étapes, où figurent les dossiers de buts, et le déroulé des séances, chaque séance partant du but qui fait foi [Q15]
- L'architecture de l'atelier est décrite dans `seances/T-trier-les-heuristiques/architecture/architecture.md` et n'est pas réécrite ici ["En fait, il nous faut l'archi de l'atelier, l'archi des buts également."]
