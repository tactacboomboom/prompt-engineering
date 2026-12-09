# Comprendre la partie C (Chaîne de doc), comme un enfant de 5 ans

En A, tu as dit **quel gâteau** tu veux. En B, on a écrit **le règlement de la cuisine** et posé les serrures.
La partie C, c'est **le cahier de recettes** : 4 pages qui descendent l'une de l'autre. Pour qui ? → de quoi a-t-on besoin ? → quoi exactement ? → comment ? Chaque page dit de quelle ligne de la page d'avant elle vient.

Squelette = la forme de l'étape, la même pour tous les projets. Chair = ce que tu y mets pour CE projet.

---

**11. L'interview** : un robot te pose une question à la fois, pendant 30 minutes, et garde tes mots tels quels.
- Fait : 4 questions, tes réponses gardées à la lettre (7 sur 7). Puis un robot range tes mots en 19 phrases auxquelles tu réponds oui ou non. Tu as répondu.
- Ça sert à : que les pages suivantes partent de **tes** mots, pas de ceux de l'IA.
- Squelette : une question à la fois, le minuteur, les mots bruts, le oui/non. Chair : tes réponses (courir, pas d'abonnement, 95 % lu suffit, apprendre sans la complaisance de l'IA).
- **Fuites** : chaque question en cachait deux. Le compteur de « ? » a dit oui, mais un juge neuf a vu le problème. Le minuteur compte aussi ton temps de réponse.

**12 à 15. Les 4 pages** (MRD, BRD, PRD, SRD) : chaque page est écrite par un robot, avec **ton gabarit** (`references/`).
- Fait : 2 fois. La 1re fois, sans tes gabarits : c'est toi qui l'as vu, pas les contrôles. La 2e fois, avec : toutes les sections sont là, et les outils (North Star, JTBD, MoSCoW, ADR…) ont servi.
- Ça sert à : passer de « je veux » à « voici comment on le construit », sans rien perdre ni inventer en route.
- Squelette : les 4 gabarits, la règle « chaque ligne cite sa ligne parente ». Chair : M4B à chapitres, liste des retraits, ffmpeg…
- **Trou trouvé** : le gabarit MRD parle du marché, il n'a **aucune case** pour « fichier M4B à chapitres ». Ces exigences de ton horizon ne pouvaient donc pas descendre. J'ai branché l'horizon directement sur le BRD et le PRD (mandat). C'est la jointure à réparer dans l'ossature.
- **Fuite** : les documents sont illisibles pour un humain (tes mots). La présentation reste à inventer.

**16. Les liens** : un script vérifie que chaque fil entre les pages existe, et que personne n'a changé une page après coup.
- Fait : 110 nœuds, 0 trou. Testé avec un fil cassé exprès : il le voit. Il a aussi vu 3 pages modifiées après coup, sans savoir par qui.
- Limite : il voit le **squelette** (le fil existe), pas la **chair** (le fil est-il juste ?). En v1, la moitié de l'horizon était perdue et il disait « vert ».

**17. L'audit** : 2 juges (Opus, Sonnet) qui n'ont rien vu avant relisent toute la chaîne. J'ai caché une erreur exprès dans leur copie.
- Fait : les 2 juges ont trouvé l'erreur cachée, en v1 comme en v2. En v1, ils ont vu la moitié perdue de l'horizon.
- **Fuite** : 1 citation sur 3 n'est pas recopiée mot pour mot. Et ils ne savaient pas que l'horizon était un 2e parent : environ 10 fausses alertes.

**18. Arbitrer** : pour chaque alerte, garder, corriger ou supprimer. Puis vérifier soi-même 2 fils tirés au sort.
- Fait par moi, sur ton mandat : 46 alertes décidées. Sur les 2 fils tirés au sort, 1 est faux : une page **recopie** la précédente au lieu de la transformer, et aucun juge ne l'a vu.
- Pas encore fait : appliquer les corrections (14 à corriger, 4 à supprimer), et l'horizon v2 (95 % lu, mesure sur tout le livre).

---

**En une image** : le cahier de recettes est écrit, avec ton modèle de cahier. Les fils entre les pages tiennent. Mais une page du modèle n'avait pas de case pour une partie de ta commande, et un humain ne peut pas encore le lire.
