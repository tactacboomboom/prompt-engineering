"""Séance AF : prépare les entrées des agents (lecture seule sur le projet).

Usage : python -I -X utf8 prep.py <racine_projet> <dossier_atelier>
Sorties dans <dossier_atelier> : cibles.json, l1/entree.json, l2/lotK.txt, l2/notes.json
"""
import csv
import importlib.util
import json
import re
import sys
from pathlib import Path

projet, atelier = Path(sys.argv[1]), Path(sys.argv[2])
AE = projet / "seances/AE-comparer-vision-et-systeme"
spec = importlib.util.spec_from_file_location("ae", AE / "recherche_mots_cles.py")
ae = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ae)

vault = projet / "PROMPT ENGINEERING"
tags = ae.tags_du_vault(vault)
assert len(tags) == 41, f"ARRÊT : {len(tags)} tags, 41 attendus"
cibles = [{"id": f"P{i:02d}", "bloc": b, "mots": e} for i, (b, e, _) in enumerate(ae.PIECES, 1)]
cibles += [{"id": f"T{i:02d}", "bloc": "Tag du vault", "mots": "#" + t} for i, t in enumerate(tags, 1)]
assert len(cibles) == 68
(atelier / "l1").mkdir(parents=True, exist_ok=True)
(atelier / "l2").mkdir(parents=True, exist_ok=True)
(atelier / "cibles.json").write_text(json.dumps(cibles, ensure_ascii=False, indent=1), encoding="utf-8")
mots = {c["id"]: c["mots"] for c in cibles}

# L1 : les « ? » de AE, avec leurs extraits
travaux = (AE / "prive/2026-12-08-AE-travaux-par-bloc.md").read_text(encoding="utf-8")
paires, piece, dans_q = [], None, False
for ligne in travaux.splitlines():
    if m := re.match(r"### (P\d\d) ", ligne):
        piece, dans_q = m[1], False
    elif ligne.startswith("- "):
        dans_q = ligne.startswith("- À trancher") and "aucun" not in ligne
    elif dans_q and (m := re.match(r"  - `([^`]+)`", ligne)):
        paires.append((piece, m[1]))
assert len(paires) == 188, f"ARRÊT : {len(paires)} « ? », 188 attendus"
extraits = {}
with open(AE / "prive/resultats.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        extraits.setdefault((r["piece"], f'{r["source"]}:{r["fichier"]}'), []).append(f'l.{r["ligne"]} : {r["extrait"]}')
l1 = []
for i, (p, fic) in enumerate(paires, 1):
    ex = extraits.get((p, fic), [])
    assert ex, f"ARRÊT : pas d'extrait pour {p} {fic}"
    l1.append({"id": f"Q{i:03d}", "piece": p, "mots": mots[p], "fichier": fic, "extraits": ex[:8]})
(atelier / "l1/entree.json").write_text(json.dumps(l1, ensure_ascii=False, indent=1), encoding="utf-8")

# L2 : notes non vides du vault, en 8 lots équilibrés, sans couper une note
notes = []
for f in sorted(vault.rglob("*.md")):
    if ".obsidian" in f.parts:
        continue
    t = f.read_text(encoding="utf-8", errors="replace")
    if t.strip():
        notes.append((f.relative_to(vault).as_posix(), t))
lots = [[] for _ in range(8)]
for chemin, t in sorted(notes, key=lambda n: -len(n[1])):
    min(lots, key=lambda l: sum(len(x[1]) for x in l)).append((chemin, t))
index = {}
k = 0
for j, lot in enumerate(lots, 1):
    morceaux = []
    for chemin, t in sorted(lot):
        k += 1
        nid = f"N{k:03d}"
        index[nid] = {"note": chemin, "lot": j}
        morceaux.append(f"=== NOTE {nid} : {chemin} ===\n{t}\n")
    (atelier / f"l2/lot{j}.txt").write_text("\n".join(morceaux), encoding="utf-8")
(atelier / "l2/notes.json").write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"cibles {len(cibles)} · L1 {len(l1)} paires · L2 {len(notes)} notes en 8 lots :",
      [sum(len(x[1]) for x in l) for l in lots])
