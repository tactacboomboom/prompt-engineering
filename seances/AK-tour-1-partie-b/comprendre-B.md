# Comprendre la partie B (Protocole IA), comme un enfant de 5 ans

Dans la partie A, tu as dit **quel gâteau** tu veux.
La partie B, c'est **le règlement de la cuisine** : qui a le droit de faire quoi. Puis on pose **des serrures**, pour que les règles importantes ne dépendent pas de la mémoire de quelqu'un.

Squelette = la forme de l'étape, la même pour tous les projets. Chair = ce que tu y mets pour CE projet.

---

**9. Le règlement** : on écrit peu de règles, et on range chacune dans une boîte.
- Boîte « serrure » : une machine dit non, toujours. Exemple : « jamais toucher à la phrase sous verre ».
- Boîte « jugement » : quelqu'un décide. Exemple : « toi seul dis si le livre audio est réussi ».
- Fait : 12 règles. 8 serrures, 4 jugements. Chaque règle dit d'où elle vient.
- Puis deux inconnus ont relu le règlement pour trouver les règles qui se marchent dessus. Ils en ont trouvé 3. La plus grosse : « au tour 1, on passe quand même » permettait de passer à côté de *toutes* les serrures. Corrigé : on peut passer à côté d'un bouton, **jamais d'une serrure**.
- Ça sert à : que l'IA sache ce qu'elle peut toucher, et que toi tu saches ce qui est garanti et ce qui ne l'est pas.
- Squelette : les deux boîtes, le compteur de règles, les deux relecteurs. Chair : les règles elles-mêmes et ton « oui ».
- **Fuite** : c'est moi qui ai écrit les règles et dit « oui », avec ton mandat. Noté 3 fois dans le cahier des fuites.

**10. Les serrures** : une règle écrite, ça s'oublie. Une serrure, non. Et une serrure qu'on n'a jamais essayée, on ne sait pas si elle ferme.
- Fait : 8 serrures. Pour chacune, on a essayé d'entrer avec une **fausse clé** : elle doit dire non. Puis avec la **bonne clé** : elle doit dire oui. 20 essais sur 20 réussis.
- Puis on a **cassé exprès** 2 serrures dans une copie : le test a bien vu qu'elles ne fermaient plus.
- Surprise : la serrure « chaque fichier dit d'où il vient » a refusé 5 fichiers de la partie A. Elle est arrivée après eux. On les a réparés.
- Ça sert à : que « jamais » veuille vraiment dire jamais.
- Squelette : 100 %. Aucune chair, aucune décision humaine.
- Limite : une serrure ne garde que la porte qu'on lui a montrée. Écrire par une fenêtre (Bash) passe, et seul le contrôle d'après le voit.

---

## Fait ou franchi ?
- 9 : **faite**, bouton **contourné**. Le bouton voulait *ton* accord, il a eu le mien, avec ton mandat.
- 10 : **faite**, bouton **franchi à la lettre** : toutes les serrures ferment, et chaque « jamais » a la sienne.
- Pas fait dans les deux : les commits, la branche, la PR. Le projet n'a pas de git.

## Ce qu'il faut retenir en une ligne
La partie B transforme **« l'IA devrait… »** en **« la machine refuse… »**. Ce qui reste à toi, ce sont seulement les règles de jugement, et il n'y en a que 4.

## Pour t'entraîner (une minute, sans notes)
Dis à voix haute : *règlement, deux boîtes, relecteurs, serrures, fausse clé, bonne clé.*
