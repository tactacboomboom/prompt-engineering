# Norme de nommage (unique, commune à tous les agents)

Le nom d'un fichier dit son contenu réel, la séance et l'étape qui l'a produit :
`<séance>_<NN>-<contenu>.<ext>`, par exemple `exemple_01-liste-fruits.json`.
Un dossier d'étape s'appelle `<NN>-<rôle>`, par exemple `01-producteur`.
Un nom trompeur (qui ne dit pas le contenu réel) est une faute.

Règle lue par atelier.py (ne pas changer les noms de groupes `seance` et `etape`) :

```regle
{
  "fichier": "(?P<seance>[a-z0-9]+(?:-[a-z0-9]+)*)_(?P<etape>[0-9]{2})-(?P<contenu>[a-z0-9]+(?:-[a-z0-9]+)*)[.](md|json|txt|csv)",
  "etape": "[0-9]{2}-[a-z0-9]+(?:-[a-z0-9]+)*"
}
```
