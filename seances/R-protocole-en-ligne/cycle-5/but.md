# Cycle 5 — but (version 1)

But en 5 mots : un onglet par version.

Succès :
1. En ligne, une barre d'onglets fixée en haut : « 1 Vierge » (page du cycle 3) et « 2 Belle » (page du cycle 4).
2. Les deux pages sont identiques à leur version d'origine, vérifié par script.
3. Le site s'ouvre sur la dernière version.

Décision de l'utilisateur : garder chaque version du site visible, une page par avancée, comme un site versionné. Les heuristiques viennent au cycle 6, onglet « 3 ».
Forme choisie : une page cadre (`site/index.html`) porte la barre fixe et affiche la version choisie (`site/vN/index.html`), laissée intacte.

Résultat (2026-12-03) : atteint. En ligne, la racine, v1 et v2 sont identiques aux fichiers (curl) ; v1 et v2 identiques aux pages des cycles 3 et 4 (script). Navigateur, réponse de l'utilisateur : ouverture sur « 2 Belle » oui, clic sur « 1 Vierge » avec barre fixe oui.
