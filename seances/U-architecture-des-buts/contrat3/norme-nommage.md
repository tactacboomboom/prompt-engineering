# Norme de nommage (unique, commune à tous les agents)

Le nom d'un fichier dit son contenu réel, la séance et l'étape qui l'a produit :
`<séance>_<NN>-<contenu>.<ext>`, par exemple `u-buts3_01-architecture-buts.md`.
Un dossier d'étape s'appelle `<NN>-<rôle>`, par exemple `01-reviser`.
Un nom trompeur (qui ne dit pas le contenu réel) est une faute.
`<contenu>` est le nom du format déclaré pour ce fichier dans le contrat, et l'extension
est `.json` si et seulement si ce format est de type json. Un JSON qui porte un champ
`seance` doit dire la séance de son nom.

Règle lue par atelier.py (ne pas changer les noms de groupes `seance`, `etape` et `contenu`) :

```regle
{
  "fichier": "(?P<seance>[a-z0-9]+(?:-[a-z0-9]+)*)_(?P<etape>[0-9]{2})-(?P<contenu>[a-z0-9]+(?:-[a-z0-9]+)*)[.](md|json|txt|csv)",
  "etape": "[0-9]{2}-[a-z0-9]+(?:-[a-z0-9]+)*"
}
```
