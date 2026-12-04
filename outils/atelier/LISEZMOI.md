# Atelier : lancer une chaîne d'agents depuis un contrat
1. Dans un dossier source, mettez `contrat.json`, `norme-nommage.md` (bloc ```regle), `formats/<nom>.md` (bloc ```format) et, au besoin, `briefs/NN-rôle.md` (la consigne). Copiez `exemple/`.
2. Pour chaque étape, le contrat donne : `numero` (« 01 »), `role`, `entrees` (chemin exact + format d'une sortie déclarée plus haut), `sortie` (`etapes/NN-rôle/sortie/<séance>_NN-<contenu>.<ext>` + format), `outils` (Read, Glob, Grep ; Write/Edit seulement en `(sortie/**)`).
3. Un format : `{"type":"json","champs":{"clé":"texte|nombre|liste|objet|booleen"}}` ou `{"type":"lignes","motif":"<regex>","min":1}`. Un rôle = un seul format.
4. `python atelier.py init <séance> <source>/contrat.json` : vérifie le contrat, crée la séance et les briefs.
5. `python atelier.py chaine <séance>` (ou `lancer <séance> 01`) : arrêt au premier échec.
6. `python atelier.py rapatrier <séance> <destination>` : copie les sorties des étapes OK.
7. `journal.csv` : étape, sortie attendue, chemins écrits, coût, OK/ARRÊT, motif.
8. Tester sans coût : `ATELIER_AGENT="python <chemin absolu>/exemple/faux_agent.py"` (+ `FAUX_AGENT_MODE=absent|hors-format|fuite`).
9. Vérifier un fichier à la main : `python verifier.py <fichier> formats/<nom>.md`.
