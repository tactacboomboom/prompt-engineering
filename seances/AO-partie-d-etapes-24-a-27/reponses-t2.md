Réponses du PO (Claude sur mandat de l'utilisateur) aux questions bloquantes du tour 1. « SRD » = la réponse est déjà écrite dans le SRD ; « mandat » = décision du PO.

- T-001, motif : liste fermée, « domaine public » ou « licence autorisant l'adaptation : <nom de la licence> » ; refus si le nom de la licence contient « ND ». (mandat, depuis S-2)
- T-001, dossier de travail : à côté du PDF, même nom que le PDF sans « .pdf ». (mandat)
- T-003, signets exploitables : au moins un signet de premier niveau qui pointe vers une page ; sinon code 30. Tous les signets de premier niveau sont des chapitres ; si leur texte n'est pas de l'auteur (index, bibliographie), c'est le filtre qui le retire. (mandat, depuis S-4)
- T-004, préface d'une autre personne : désignée par son titre dans rules.yaml ; pas de détection automatique. (mandat)
- T-004, liste longue : seuil réglable dans rules.yaml, valeur de départ « plus de 5 éléments ». (mandat)
- T-004, appel de note dans un bloc gardé : c'est un renvoi ; il est réécrit par T-005 (S-6), pas retiré par le filtre, qui ne retire que des blocs entiers. (SRD, S-5 et S-6)
- T-004 : découpé en trois tickets (proposition commune des trois estimateurs) : T-004 socle et marges, T-013 éléments dans la page, T-014 sections hors auteur.
- T-005, renvoi non réécrit : la phrase reste dans kept.json ; removed.json le signale seulement. (SRD, S-5 : le texte gardé n'est jamais raccourci)
- T-005, lien « tableau 3 » → bloc retiré : le filtre retire tous les tableaux, figures et notes, donc tout renvoi de ces trois types vise un élément retiré. (SRD, S-5)
- T-006, removed.md en lecture seule : la relance lève la lecture seule, réécrit le fichier, puis la remet. (mandat)
- T-007, rules.yaml relu : outil/rules.yaml, le seul fichier de règles. (mandat)
- T-008, Piper : paquet Python installé par le développeur (l'installation est permise par S-21) ; voix française au choix du développeur, nom et chemin du modèle passés en option `--voix`, avec une valeur par défaut. Le PO la changera après écoute s'il le faut. (mandat)
- T-010, durée d'un extrait : 60 secondes. (mandat)
- T-011, compter un mot : une suite de caractères entre deux espaces, hors ponctuation seule ; mots synthétisés = mots des phrases dont la synthèse a réussi. (mandat, depuis S-9)
- T-012, quel livre et où est son PDF : **sans réponse**, seul l'utilisateur le sait. La question reste ouverte dans le ticket.
- T-012, défaut trouvé sur le vrai livre : il devient un nouveau ticket ; pas de correction hors des fichiers autorisés. (gabarit, « Fichiers autorisés »)

## Correction après les juges (tour 1, les deux juges)
- T-004, appel de note : l'étiquette « SRD » était fausse. S-5 dit que le filtre retire les appels de note, et aussi qu'il ne retire que des blocs entiers : le SRD se contredit. Décision (mandat) : l'appel est retiré par la réécriture des renvois (T-005), qui le note dans removed.json avec sa page et sa règle.
