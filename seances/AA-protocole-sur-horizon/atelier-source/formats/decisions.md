# Format decisions

Un objet JSON : `seance` (texte, « aa ») et `decisions` (liste).
Exemple : `{"seance": "aa", "decisions": [{"id": "1", "choix": "A", "citation": "…"}]}`

```format
{"type": "json", "champs": {"seance": "texte", "decisions": "liste"}}
```
