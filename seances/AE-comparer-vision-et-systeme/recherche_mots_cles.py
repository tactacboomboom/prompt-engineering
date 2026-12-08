"""Séance AE : cherche les mots-clés des 27 pièces et des tags de concepts du vault dans les 3 sources.

Lecture seule. Usage :
    python recherche_mots_cles.py <racine_projet> <depot_outils_skills> <depot_roles> <dossier_sortie>
Sorties (dans <dossier_sortie>, non publié) : resultats.csv (une ligne par occurrence), resume.md.
"""
import csv
import re
import sys
from pathlib import Path

PIECES = [  # (bloc, expression de l'utilisateur, mots-clés proposés par l'IA et validés)
    ("Étape 1", "découper l'horizon en EPIC", ["epic"]),
    ("Étape 1", "métrics de references", ["métrique", "metric"]),
    ("Étape 1", "la versionner", ["version"]),
    ("Étape 1", "désambiguiser", ["désambigu"]),
    ("Étape 1", "la chaîne de documents MRD->Code", [r"\bMRD\b"]),
    ("Étape 1", "interview/brainstorming", ["interview", "brainstorm"]),
    ("Étape 2", "le découpage des EPICs en sprints et en tickets", ["sprint"]),
    ("Étape 2", "Jira", ["jira"]),
    ("Étape 2", "data visualisation, des dashboard/whiteboard", ["dashboard", "whiteboard"]),
    ("Étape 2", "réunion simulée", ["réunion"]),
    ("Étape 2", "plusieurs PO", [r"\bPO\b", "product owner"]),
    ("Étape 3", "un ensemble de producteurs", ["producteur"]),
    ("Étape 3", "contrats désambiguisé", ["contrat"]),
    ("Étape 3", "M. Meyer en POO", ["meyer"]),
    ("Étape 3", "le SRD", [r"\bSRD\b"]),
    ("Jointures", "PRD et SRD", [r"\bPRD\b"]),
    ("Jointures", "les métrics dans references", ["references"]),
    ("Jointures", "on donne le go du ticket du jour", ["ticket du jour"]),
    ("Fuites du tronc", "sans fuites", ["fuite"]),
    ("Fuites du tronc", "le ticket linéagé à l'horizon", ["linéag", "lineage"]),
    ("Fuites du tronc", "les scripts CI", [r"\bCI\b"]),
    ("Fuites du tronc", "les mesures qui vont déterminer des heuristiques", ["heuristique"]),
    ("Humain + IA", "L'humain et ses défauts", ["humain"]),
    ("Humain + IA", "L'IA et ses défauts", ["défaut"]),
    ("Humain + IA", "mon attention", ["attention"]),
    ("Humain + IA", "un set d'axiomes, mécanisable via hook", ["axiome", r"\bhook"]),
    ("Humain + IA", "ce qui nécessite désambiguisation", ["mécanisable"]),
]
EXTENSIONS = {".md", ".json", ".csv", ".py", ".html", ".txt", ".yaml", ".yml", ".sh", ".js", ".toml"}
TAG_CONCEPT = re.compile(r"(?:^|\s)#([a-z][a-z0-9_]*)")  # tags de concepts : commencent par une minuscule


def tags_du_vault(vault: Path) -> list[str]:
    tags = set()
    for f in vault.rglob("*.md"):
        if ".obsidian" in f.parts:
            continue
        tags.update(TAG_CONCEPT.findall(f.read_text(encoding="utf-8", errors="replace")))
    return sorted(tags)


def fichiers(source: str, racine: Path, exclus: tuple[str, ...] = ()):
    for f in sorted(racine.rglob("*")):
        rel = f.relative_to(racine).as_posix()
        if f.is_file() and f.suffix.lower() in EXTENSIONS and ".git" not in f.parts \
                and not any(rel.startswith(e) for e in exclus):
            yield source, rel, f


def main():
    projet, outils, roles, sortie = map(Path, sys.argv[1:5])
    sortie.mkdir(parents=True, exist_ok=True)
    tags = tags_du_vault(projet / "PROMPT ENGINEERING")
    if len(tags) != 41:
        sys.exit(f"ARRÊT : {len(tags)} tags de concepts trouvés, 51 attendus")
    cles = [(f"P{i:02d}", b, e, k) for i, (b, e, ks) in enumerate(PIECES, 1) for k in ks]
    cles += [(f"T{i:02d}", "Tag du vault", "#" + t, re.escape(t) + "|" + re.escape(t.replace("_", " ")))
             for i, t in enumerate(tags, 1)]
    motifs = [(pid, b, e, re.compile(k, re.IGNORECASE)) for pid, b, e, k in cles]

    # Périmètre validé ; exclus : vault, references/, et les séances AD/AE (côté « tête », pas « construit »).
    corpus = [x for x in fichiers("projet", projet)
              if x[1].split("/")[0] in {"seances", "kit", "protocole", "outils", "site"} or x[1] == "findings.md"]
    corpus = [x for x in corpus if not x[1].startswith(("seances/AD-", "seances/AE-"))]
    for skill in ["pipeline", "pm", "product-owner", "stakeholder"]:
        corpus += [("outils", f"{skill}/{r}", f) for _, r, f in fichiers("outils", outils / skill)]
    corpus += list(fichiers("roles", roles))

    lignes = []
    for source, rel, f in corpus:
        for n, ligne in enumerate(f.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            for pid, b, e, m in motifs:
                if m.search(ligne):
                    lignes.append([pid, b, e, m.pattern, source, rel, n, ligne.strip()[:160]])
    with open(sortie / "resultats.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["piece", "bloc", "expression", "motif", "source", "fichier", "ligne", "extrait"])
        w.writerows(lignes)

    nb_fichiers = {s: sum(1 for x in corpus if x[0] == s) for s in ("projet", "outils", "roles")}
    out = [f"# Résumé (corpus : {nb_fichiers})", "",
           "| Pièce | Bloc | Expression | Fichiers projet | Fichiers outils | Fichiers rôles |", "|---|---|---|---|---|---|"]
    vides = 0
    for pid, b, e in dict.fromkeys((p, b, e) for p, b, e, _ in cles):
        compte = {s: len({l[5] for l in lignes if l[0] == pid and l[4] == s}) for s in ("projet", "outils", "roles")}
        vides += sum(compte.values()) == 0
        out.append(f"| {pid} | {b} | {e} | {compte['projet']} | {compte['outils']} | {compte['roles']} |")
    out += ["", f"Pièces ou tags sans aucun fichier : {vides} sur {len(dict.fromkeys(p for p, *_ in cles))}"]
    (sortie / "resume.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
