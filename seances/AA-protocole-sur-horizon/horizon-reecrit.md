# Horizon réécrit après le protocole IA (séance AA, 2026-12-05)

Source : `horizon/2026-12-05.md` (mots de l'utilisateur, inchangé). Ce texte est une réécriture produite par des agents ; ce n'est pas un horizon gravé.

## Horizon réécrit

J'ai beaucoup travaillé dans ce projet, et dépensé beaucoup de temps et d'argent.
Mais entre construire une tour de Babel et construire une pyramide, il n'y a qu'un pas.
Nous avons étudié ensemble des dizaines de choses.
Plus je travaille sur ce projet, plus ma vision s'éclaircit.
Ce que je dis n'est pas défini à 100 % : c'est une esquisse, une essence, qui va se préciser au fur et à mesure.
Ma priorité n'est pas de conserver mon horizon, ni d'ajouter des phrases dans mon horizon : ma priorité, c'est d'assembler toutes les pièces du puzzle en même temps.
Mon horizon actuel reste, mais il n'est plus la priorité.
En même temps veut dire que lorsque tout est prêt, on pourra tout « merge » et faire un test en prod : le code en prod est celui qui possède toutes les couches.
Et chaque couche doit d'abord être fonctionnelle dans son paradigme à elle.
Il faut d'abord commencer par dénombrer les pièces du puzzle ; ensuite, on saura combien de « catégories » on doit assembler.
Une pièce du puzzle, c'est à la fois une des dizaines de choses que nous avons étudiées et un fichier ou un outil déjà fabriqué.
J'ai beaucoup travaillé ces derniers mois : toutes les briques de l'horizon dont je parle existent quelque part dans mon écosystème.
Ces briques se trouvent dans GitHub, dans C:, dans G:, dans Obsidian, et dans les sessions précédentes de mes projets et leurs findings, dans « C:\Users\<utilisateur>\00_MES-PROJETS ».
Il nous faut un kernel à notre projet, pour savoir autour de quoi gravite notre projet.
Voici comment je vois les choses à l'instant t : le kernel, autour duquel gravite le projet, c'est le duo que je forme avec l'agent conversationnel, c'est-à-dire mon utilisation d'un agent conversationnel.
Ce n'est pas un agent précis : c'est ma pratique, avec n'importe quel agent.
C'est ce duo qui permet d'agir.
Ce duo est une catégorie à lui tout seul, et il implique plusieurs responsabilités.
Ensuite, il y a les règles qui nous obligent, l'agent et moi, à bien travailler ensemble.
Ensuite, il y a la couche qui permet de briser le simple fait de parler à l'agent en langage humain.
Parler à l'agent en langage humain est certes une révolution, mais pour construire des projets d'envergure, ça ne sert à rien.
L'agent reste toujours une machine, et une machine a besoin de langage informatique.
Il faut donc un traducteur entre moi, qui parle à l'agent en langage humain, et l'agent, qui reçoit du langage machine.
Car si l'agent reçoit du langage humain, il interprète.
Soit nous avons la même définition des mots, et ça ne fonctionne pas parce que c'est moi qui avais un problème de vocabulaire : l'agent est mon miroir.
Soit l'agent a une autre interprétation, et ça ne marche pas, parce qu'il y a eu quiproquo ou mauvaise communication.
C'est pour ça que nous avons créé la couche de décomposition : éclater, préciser, nommer, définir, attaquer, trancher, exécuter, juger.
Le traducteur, c'est cette décomposition ; mais ce que nous en avons est un pilote, et l'idée est de tendre vers la décomposition avec un résultat en format machine vérifiable.
Donc, nous avons le duo, l'agent et moi ; ensuite les règles qui nous obligent à bien travailler ensemble ; ensuite le traducteur entre l'agent et moi.
Puis vient la couche de l'intention : la distinction entre l'horizon et le présent.
Avec son ingénierie pour découper l'horizon en morceaux tellement petits qu'il est possible de « ship vite + retour réel ».
Un morceau assez petit, c'est un but du jour livré et jugé dans la journée, par mon propre usage.
Ensuite, vient le fait de linéager ce découpage de l'horizon en petits morceaux.
Car si un morceau est une digression de l'horizon, alors on diverge au lieu de converger vers l'horizon.
Linéager vient de la chaîne de documents MRD->Code, où j'ai tenté de fabriquer justement cette chaîne de l'intention linéagée avec preuves par scripts, de l'horizon au micro-but (projet non finalisé).
Un morceau non rattaché à l'horizon est un « fork » : il est exécuté mais compté comme digression.
Je ne sais pas pour le moment ce que ça implique de digresser ; seule la confrontation au réel nous le dira.
Tout autour, il y a donc l'ingénierie de l'intention et de sa convergence jour après jour.
Vient alors le mécanisme qui permet d'organiser le temps qui passe : après avoir découpé l'horizon en morceaux, comment puis-je déterminer une plage de temps et un budget en $ pour atteindre l'horizon ? Ça, c'est scrum et ses rituels.
La plage de temps et le budget sont à définir ; l'objectif à terme est, à l'aide d'un modèle de prédiction basé sur des dizaines de sessions, de pouvoir bien calibrer le budget et le temps alloués au travail.
Et enfin, on retourne à la collaboration humain + IA.
Il y a une ingénierie d'orchestration, que nous n'avons pas vraiment encore démarrée, où je serai plusieurs rôles, et l'instance 1 aussi.
La répartition reste à définir ; en gros, l'agent avec qui je travaille est la « master session », et on envoie au charbon des agents qui font le boulot dans d'autres instances via le pilote que nous avons construit, « atelier ».
Dans l'exécution de l'intention, on devrait pouvoir faire la formation de l'équipe pour le but du jour.
Cette équipe est composée d'un set de rôles choisis dans un pool de 52 rôles, tous enrichis par des théorèmes et des heuristiques de sessions.
Ce pool se trouve sur « https://clairespecs.vercel.app/ecosystem.html », dans les onglets SOLID & Pipeline, Nature, Métiers, Préfecture, Théorèmes et Rôles IT, sauf l'onglet Ecosystem, qui n'a rien à voir.
Ainsi, on sera certain de maximiser le seuil de confiance.
Le seuil de confiance n'est pas encore défini : nous devons construire un système comme l'industrie, avec les règles de l'industrie (on ne réinvente pas la roue, on l'adapte à nous), qui permet d'éviter les fuites à 95 %.
Par exemple, je demande à l'agent sa formation pour faire le but du jour, et il me dit qu'il a besoin d'un producteur, d'un juge et d'un script.
Alors le producteur peut être, par exemple, un data eng ; le juge, un lead tech ; et le script, rédigé par un expert CI.
À l'instant t, je me dis que j'ai besoin des bonnes pratiques pour travailler en instance Claude Code sans contamination ni autres problèmes.
La contamination, c'est quand je parle à l'agent avec mes défauts et qu'il me répond avec un formalisme de plus en plus beau et indétectable qui épouse mes défauts mais qui me fait croire que j'ai raison.
Seule l'altérité peut aider à vraiment avancer, mais cette altérité a des hypothèses à vérifier : l'indépendance des altérités, et la non-contamination entre elles.
Notre système doit être S.O.L.I.D. : personne n'a besoin de savoir ce que font les autres, et tous doivent faire confiance, l'agent orchestrateur y compris.
Pour savoir si je suis dans l'erreur, notre système doit être un isomorphisme de ce qui a prouvé son efficacité : l'industrie (par exemple la supply chain Amazon), la construction de buildings de plus de 100 mètres, la construction de software mondialisé ; la construction de la pyramide, en somme.
J'ai aussi besoin d'avoir mes horizons et mes tickets quotidiens.
J'ai besoin de l'assurance que ceux-ci sont linéagés sans fuites, et donc que je converge presque sûrement vers l'horizon.
J'ai besoin d'avoir fabriqué mon pool de rôles, dans lequel l'agent choisira quand il enverra son équipe faire le travail.
Et j'ai besoin de savoir systématiquement où on en est, si ça avance, et si tout est respecté.
Savoir où on en est, c'est à la fois un état que je consulte et un rapport à chaque rituel : bref, un dashboard de product manager, en somme.
Je reconnaîtrai la réussite à deux choses : ce sera réutilisable pour tous mes projets, et un premier projet d'envergure aura été mené au bout.
Si tout cela est en place, alors je vais pouvoir réellement fabriquer n'importe quoi.
Et Dieu sait que j'ai plein de projets en tête.

## Ambiguïtés

Les 24 ambiguïtés (fusionnées en 14 questions) ont reçu tes réponses, mot pour mot dans `reponses.md` ; ce texte les intègre. Restent les cas limites ci-dessous.
- Cas limite : L'horizon réécrit ne demande pas de dénombrer : il fait lui-même le dénombrement. Il s'ouvre par « Le puzzle compte sept pièces : » suivi de la liste, puis annonce « soit sept catégories à assembler ». Aucune phrase ne dit qu'il faut commencer par compter. (votes : C, B, B)
- Cas limite : L'horizon réécrit écrit : « Les morceaux sont linéagés vers l'horizon, de sorte que je converge presque sûrement vers lui. Une digression reste possible si elle est signalée comme telle. » (votes : C, C, A)
- Cas limite : L'horizon réécrit écrit : « L'orchestration : je tiens plusieurs rôles, l'instance 1 aussi. » Il ne dit rien de l'état d'avancement de cette ingénierie, au motif qu'un horizon décrit une cible et non un état passager. (votes : C, AUCUNE, A)

## Mesures

- Précisions tranchées sans toi (3 sur 3, citation d'une autre phrase) : 0 ; ouvertes : 24.
- Cas limites tranchés 3 sur 3 : 5 ; ouverts : 3.
- Sens gardé par la grille (reconstruction à l'aveugle, référence = majorité des modèles sur l'original) : 10/23 identiques, 2 sens ajoutés, 8 perdus, 3 contraires.
- Sens gardé par ce texte (reconstruction à l'aveugle, référence = tes lettres) : 7/10 retrouvées, 3 silences, 0 contraires.
- Phrases de l'horizon non reprises : 0 ; phrases à source introuvable : 0.
- Juges : accord 12/12, non unanimes : aucun, désaccords : aucun.
- Échantillon tiré au sort : 0/5 phrases ajoutent du sens (attendu écrit avant : 0).
- Coût total : 6.62 $.

## Lecture (orchestrateur)
- Les 3 « silences » sont un défaut du test, pas du texte : le reconstructeur cite la phrase qui contient tes deux options (« à la fois … et … » pour la pièce et pour le dashboard ; « deux choses » pour la réussite), mais son format n'acceptait qu'une lettre, alors il a répondu « aucune ». Lu dans ses citations, c'est 10/10.
- Les juges disent oui à 12/12 depuis le début, même quand le test de sens trouvait 8 écarts : la grille ne couvre que 16 phrases sur 57. Seuls le test de reconstruction et la couverture mesurent ici le sens.
- Versions : tour 1 sans tes réponses (`donnees-tour1/`), tour 2 sans gain (`donnees-tour2/`), tour 3 avec tes réponses (`donnees-tour3/`), tour 4 (ce texte) avec tes réponses 2 et 14 rendues explicites (`donnees/`).

## Traçabilité (chaque phrase → sa source)

1. « J'ai beaucoup travaillé dans ce projet, et dépensé beaucoup de temps et d'argent. » ← « on a beaucoup travaillé dans ce projet, et dépenser beaucoup de temps et d'argent »
2. « Mais entre construire une tour de Babel et construire une pyramide, il n'y a qu'un pas. » ← « entre construire une tour de babel, et construire une pyramide, il n'y a qu'un pas »
3. « Nous avons étudié ensemble des dizaines de choses. » ← « On a étudié ensemble des dizaines de choses. »
4. « Plus je travaille sur ce projet, plus ma vision s'éclaircit. » ← « plus je travail dessus, plus ma vision s'éclaircie »
5. « Ce que je dis n'est pas défini à 100 % : c'est une esquisse, une essence, qui va se préciser au fur et à mesure. » ← « Dis toi que ce que je dis n'est pas à 100 % défini. C'est une esquisse, une escence. Qui va se préciser au fur et à mesure. »
6. « Ma priorité n'est pas de conserver mon horizon, ni d'ajouter des phrases dans mon horizon : ma priorité, c'est d'assembler toutes les pièces du puzzle en même temps. » ← « Ce que je veux en priorité : ce n'est pas conserver mon horizon, ou ajouter des phrase dans mon horizon. Ce que je veux, c'est assembler toutes les pièces du puzzle en même temps. »
7. « Mon horizon actuel reste, mais il n'est plus la priorité. » ← « B »
8. « En même temps veut dire que lorsque tout est prêt, on pourra tout « merge » et faire un test en prod : le code en prod est celui qui possède toutes les couches. » ← « En même temps voulait dire que lorsque tout est prêt, on pourra tout "merge" et faire un test en prod. Le code en prod est celui qui possède toutes les couches. »
9. « Et chaque couche doit d'abord être fonctionnelle dans son paradigme à elle. » ← « Et chaque couche doit d'abord être fonctionnelle dans son paradigme à lui. »
10. « Il faut d'abord commencer par dénombrer les pièces du puzzle ; ensuite, on saura combien de « catégories » on doit assembler. » ← « Il faut déjà commencer par dénombrer les pièces du puzzle. Ensuite, on saura combien de "catégories" on doit assembler. »
11. « Une pièce du puzzle, c'est à la fois une des dizaines de choses que nous avons étudiées et un fichier ou un outil déjà fabriqué. » ← « B et C. »
12. « J'ai beaucoup travaillé ces derniers mois : toutes les briques de l'horizon dont je parle existent quelque part dans mon écosystème. » ← « Toutes les briques de l'horizons dont je te parle existent quelque part dans mon éco-système »
13. « Ces briques se trouvent dans GitHub, dans C:, dans G:, dans Obsidian, et dans les sessions précédentes de mes projets et leurs findings, dans « C:\Users\<utilisateur>\00_MES-PROJETS ». » ← « Les sessions précédentes et leurs findings de mes projets dans : "C:\Users\<utilisateur>\00_MES-PROJETS" »
14. « Il nous faut un kernel à notre projet, pour savoir autour de quoi gravite notre projet. » ← « Et il nous faut un kernel à notre projet. Comme ça on saura autour de quoi gravite notre projet. »
15. « Voici comment je vois les choses à l'instant t : le kernel, autour duquel gravite le projet, c'est le duo que je forme avec l'agent conversationnel, c'est-à-dire mon utilisation d'un agent conversationnel. » ← « Le kernel, c'est toi et moi. Mon utilisation d'un agent conversationnel. »
16. « Ce n'est pas un agent précis : c'est ma pratique, avec n'importe quel agent. » ← « B. »
17. « C'est ce duo qui permet d'agir. » ← « C'est ce duo qui permet d'agir. »
18. « Ce duo est une catégorie à lui tout seul, et il implique plusieurs responsabilités. » ← « ce duo est une catégorie à lui tout seul. Et il implique plusieurs résponsabilités. »
19. « Ensuite, il y a les règles qui nous obligent, l'agent et moi, à bien travailler ensemble. » ← « Ensuite les règles qui nous obliges à bien travailler ensemble. »
20. « Ensuite, il y a la couche qui permet de briser le simple fait de parler à l'agent en langage humain. » ← « Ensuite, il y a la couche qui permet de briser le simple fait de te parler en langage humain. »
21. « Parler à l'agent en langage humain est certes une révolution, mais pour construire des projets d'envergure, ça ne sert à rien. » ← « Car certes, c'est une révolution. Mais pour construire des projets d'envergure, ça ne sert à rien. »
22. « L'agent reste toujours une machine, et une machine a besoin de langage informatique. » ← « Tu reste toujours une machine, et une machine, ça a besoin de langage informatique. »
23. « Il faut donc un traducteur entre moi, qui parle à l'agent en langage humain, et l'agent, qui reçoit du langage machine. » ← « Ainsi, ce qu'il faut, c'est un traducteur entre moi qui te parle en langage humain. Et toi qui reçoit du langage machine. »
24. « Car si l'agent reçoit du langage humain, il interprète. » ← « si tu reçois du langage humain, tu interprète »
25. « Soit nous avons la même définition des mots, et ça ne fonctionne pas parce que c'est moi qui avais un problème de vocabulaire : l'agent est mon miroir. » ← « soit on a la même définition des mots et ça ne fonctionne pas car c'est moi qui avait un problème de vocabulaire (tu es mon miroir). »
26. « Soit l'agent a une autre interprétation, et ça ne marche pas, parce qu'il y a eu quiproquo ou mauvaise communication. » ← « Soit tu as une autre interprétation, et ça ne marche pas. Car il y a eu quiproquo ou mauvaise communication. »
27. « C'est pour ça que nous avons créé la couche de décomposition : éclater, préciser, nommer, définir, attaquer, trancher, exécuter, juger. » ← « C'est pour ça qu'on a créé cette couche de décomposition : éclater, préciser, nommer, definir, attaquer, trancher, executer, juger. »
28. « Le traducteur, c'est cette décomposition ; mais ce que nous en avons est un pilote, et l'idée est de tendre vers la décomposition avec un résultat en format machine vérifiable. » ← « A mais ce qu'on a de A c'est un pilote. L'idée c'est de tendre vers C. »
29. « Donc, nous avons le duo, l'agent et moi ; ensuite les règles qui nous obligent à bien travailler ensemble ; ensuite le traducteur entre l'agent et moi. » ← « Donc, on a toi et moi. Ensuite les règles qui nous obliges à bien travailler ensemble. Ensuite, le traducteur entre toi et moi. »
30. « Puis vient la couche de l'intention : la distinction entre l'horizon et le présent. » ← « Puis vient alors, la couche de l'intention. Cette distinction entre l'horizon, et le présent. »
31. « Avec son ingénierie pour découper l'horizon en morceaux tellement petits qu'il est possible de « ship vite + retour réel ». » ← « Et son ingénierie pour découper l'horizon en morceau tellement petit, qu'il est possible de "ship vite + retour réel". »
32. « Un morceau assez petit, c'est un but du jour livré et jugé dans la journée, par mon propre usage. » ← « A »
33. « Ensuite, vient le fait de linéager ce découpage de l'horizon en petits morceaux. » ← « Ensuite, vient le fait de linéager ce découpage de l'horizon en petits morceaux. »
34. « Car si un morceau est une digression de l'horizon, alors on diverge au lieu de converger vers l'horizon. » ← « Car si un morceau est une digression de l'horizon, alors on diverge au lieu de converger vers l'horizon. »
35. « Linéager vient de la chaîne de documents MRD->Code, où j'ai tenté de fabriquer justement cette chaîne de l'intention linéagée avec preuves par scripts, de l'horizon au micro-but (projet non finalisé). » ← « Ce concept vient de la chaîne de document MRD->Code où j'ai tenté de fabriquer justement cette chaîne de l'intention linéagée avec preuves par scripts (projets non finalisé) de l'horizon au micro-but. »
36. « Un morceau non rattaché à l'horizon est un « fork » : il est exécuté mais compté comme digression. » ← « Je dirais qu'il s'agit d'un "fork". Donc plus vers D. »
37. « Je ne sais pas pour le moment ce que ça implique de digresser ; seule la confrontation au réel nous le dira. » ← « Je ne sais pas ce que ça implique pour le moment de digressé. Seul la confrontation au réel nous le dira. »
38. « Tout autour, il y a donc l'ingénierie de l'intention et de sa convergence jour après jour. » ← « Bref, tout autour, il y a donc l'ingénierie de l'intention et de sa convergence jour après jour. »
39. « Vient alors le mécanisme qui permet d'organiser le temps qui passe : après avoir découpé l'horizon en morceaux, comment puis-je déterminer une plage de temps et un budget en $ pour atteindre l'horizon ? Ça, c'est scrum et ses rituels. » ← « Evidement, vient alors, le mécanisme qui permet d'organiser le temps qui passe. Comment après avoir découpé en morceau l'horizon, je peux déterminer une plage de temps et un budget en $ pour atteindre l'horizon ? Ca c'est scrum et ses rituels. »
40. « La plage de temps et le budget sont à définir ; l'objectif à terme est, à l'aide d'un modèle de prédiction basé sur des dizaines de sessions, de pouvoir bien calibrer le budget et le temps alloués au travail. » ← « Mais disons que l'objectif à terme c'est à l'aide d'un modèle de prédiction, basé sur des dizaines de sessions, pouvoir être en mesure de bien calibrer le budget et le temps alloué au travail. »
41. « Et enfin, on retourne à la collaboration humain + IA. » ← « Et enfin, on retourne à la collaboration humain + IA. »
42. « Il y a une ingénierie d'orchestration, que nous n'avons pas vraiment encore démarrée, où je serai plusieurs rôles, et l'instance 1 aussi. » ← « Et une ingénierie d'orchestration, qu'on a pas vraiment encore démarré, mais où je serais plusieurs rôles et l'instance 1 aussi. »
43. « La répartition reste à définir ; en gros, l'agent avec qui je travaille est la « master session », et on envoie au charbon des agents qui font le boulot dans d'autres instances via le pilote que nous avons construit, « atelier ». » ← « Mais en gros, disons que toi tu es la "master session". Et que on envoie au charbon des agents qui font le boulot dans d'autres instance via le pilote qu'on a construit "atelier". »
44. « Dans l'exécution de l'intention, on devrait pouvoir faire la formation de l'équipe pour le but du jour. » ← « Et dans l'execution de l'intention, on devrait pouvoir faire la formation de l'équipe pour le but du jour. »
45. « Cette équipe est composée d'un set de rôles choisis dans un pool de 52 rôles, tous enrichis par des théorèmes et des heuristiques de sessions. » ← « Et cette équipe est composé d'un set de rôle choisi dans un pool de 52 rôles. Tous enrichi par des théorèmes, et des heuristiques de sessions. »
46. « Ce pool se trouve sur « https://clairespecs.vercel.app/ecosystem.html », dans les onglets SOLID & Pipeline, Nature, Métiers, Préfecture, Théorèmes et Rôles IT, sauf l'onglet Ecosystem, qui n'a rien à voir. » ← « Là : "https://clairespecs.vercel.app/ecosystem.html" et ses onglets »
47. « Ainsi, on sera certain de maximiser le seuil de confiance. » ← « Ainsi, on sera certain de maximiser le seuil de confiance. »
48. « Le seuil de confiance n'est pas encore défini : nous devons construire un système comme l'industrie, avec les règles de l'industrie (on ne réinvente pas la roue, on l'adapte à nous), qui permet d'éviter les fuites à 95 %. » ← « En fait, on doit construire un système comme l'industrie. Avec les règles de l'industrie (on ne réinvente pas la roue, on l'adapte à nous) qui permet d'éviter les fuites à 95%. »
49. « Par exemple, je demande à l'agent sa formation pour faire le but du jour, et il me dit qu'il a besoin d'un producteur, d'un juge et d'un script. » ← « si moi je te demande ta formation pour faire ce but du jour. Et que tu me dis j'ai besoin d'un producteur, d'un juge et d'un script. »
50. « Alors le producteur peut être, par exemple, un data eng ; le juge, un lead tech ; et le script, rédigé par un expert CI. » ← « Alors le producteur peut être par exemple, un data eng. Le juge, un lead tech. Le script rédigé par un expert CI. »
51. « À l'instant t, je me dis que j'ai besoin des bonnes pratiques pour travailler en instance Claude Code sans contamination ni autres problèmes. » ← « Si j'ai les bonnes pratiques pour travailler en instance claude code sans contamination ni autres problèmes. »
52. « La contamination, c'est quand je parle à l'agent avec mes défauts et qu'il me répond avec un formalisme de plus en plus beau et indétectable qui épouse mes défauts mais qui me fait croire que j'ai raison. » ← « La contamination c'est quand moi je te parle avec mes défauts et que toi tu me réponds avec un formalisme de plus en plus beau et indétectable qui épouse mes défaut mais qui me fait croire que j'ai raison. »
53. « Seule l'altérité peut aider à vraiment avancer, mais cette altérité a des hypothèses à vérifier : l'indépendance des altérités, et la non-contamination entre elles. » ← « seul l'altérité peut aider à vraiment avancer. Sauf que cette altérité à des hypothèses à vérifier : indépendance des altérités, et non contamination entre elle. »
54. « Notre système doit être S.O.L.I.D. : personne n'a besoin de savoir ce que font les autres, et tous doivent faire confiance, l'agent orchestrateur y compris. » ← « En fait, notre système doit être S.O.L.I.D. Personne n'a besoin de savoir ce que font les autres. Tous doivent faire confiance toi y compris. »
55. « Pour savoir si je suis dans l'erreur, notre système doit être un isomorphisme de ce qui a prouvé son efficacité : l'industrie (par exemple la supply chain Amazon), la construction de buildings de plus de 100 mètres, la construction de software mondialisé ; la construction de la pyramide, en somme. » ← « il faut que notre système soit un isomorphisme de ce qui a prouvé son efficacité : l'industrie (par exemple la supply chain Amazon), la construction de bulding de plus de 100 mètres, la construction de software mondialisé, La construction de la pyramide en somme. »
56. « J'ai aussi besoin d'avoir mes horizons et mes tickets quotidiens. » ← « Que j'ai mes horizons et tickets quotidien. »
57. « J'ai besoin de l'assurance que ceux-ci sont linéagés sans fuites, et donc que je converge presque sûrement vers l'horizon. » ← « Que j'ai l'assurance que ceux-ci sont linéagés sans fuites. Et donc, que je converge, presque sûrement vers l'horizon. »
58. « J'ai besoin d'avoir fabriqué mon pool de rôles, dans lequel l'agent choisira quand il enverra son équipe faire le travail. » ← « Que j'ai fabriqué mon pool de rôle que tu vas choisir quand tu va envoyé ton équipe faire le travail. »
59. « Et j'ai besoin de savoir systématiquement où on en est, si ça avance, et si tout est respecté. » ← « Et que je sais systématiquement, où on en est, si ça avance, si tout est respecté. »
60. « Savoir où on en est, c'est à la fois un état que je consulte et un rapport à chaque rituel : bref, un dashboard de product manager, en somme. » ← « « Savoir où on en est » A. et B. Bref, un dashboard de product manager en somme. »
61. « Je reconnaîtrai la réussite à deux choses : ce sera réutilisable pour tous mes projets, et un premier projet d'envergure aura été mené au bout. » ← « "à quoi reconnaître la réussite" A et B. »
62. « Si tout cela est en place, alors je vais pouvoir réellement fabriquer n'importe quoi. » ← « Alors je vais pouvoir réellement fabriquer n'importe quoi. »
63. « Et Dieu sait que j'ai plein de projets en tête. » ← « Et Dieu sait que j'ai plein de projets en tête. »
