"""Séance AF : écrit la version 2 du système (pièces + verdicts + tags rangés), par script, à partir des sorties.

Usage : python -I -X utf8 v2.py <atelier> <dossier_seance>
Règles : verdict d'une pièce = celui des 2 modèles s'ils sont d'accord, sinon « mixte (désaccord) » ;
erreur affichée seulement si les 2 modèles en relèvent une sur la pièce ; bloc d'un tag = majorité sur 3 (Opus, Sonnet, Fable).
"""
import json
import sys
from collections import Counter
from pathlib import Path

AT, SEANCE = Path(sys.argv[1]), Path(sys.argv[2])
lire = lambda n: json.loads((AT / "agents" / n / "sortie.json").read_text(encoding="utf-8"))
cibles = {c["id"]: c for c in json.loads((AT / "cibles.json").read_text(encoding="utf-8"))}
BLOCS = ["Étape 1", "Étape 2", "Étape 3", "Jointures", "Fuites du tronc", "Humain + IA"]

o4 = {p["piece"]: p for p in lire("l4-opus")["pieces"]}
s4 = {p["piece"]: p for p in lire("l4-sonnet")["pieces"]}
v5 = [{t["tag"]: t for t in lire(f"l5-{m}")["tags"]} for m in ("opus", "sonnet", "fable")]

tags_par_bloc, sans_majorite = {}, []
for tid in sorted(v5[0]):
    b, n = Counter(v[tid]["bloc"] for v in v5).most_common(1)[0]
    p, np_ = Counter(v[tid]["piece"] for v in v5).most_common(1)[0]
    if n < 2:
        sans_majorite.append(tid)
        b = "sans majorité"
    tags_par_bloc.setdefault(b, []).append((tid, p if np_ >= 2 else "?", v5[0][tid]["role"], n))

v6 = [{x["id"]: x for x in lire(f"l6-{m}")["proprietes"]} for m in ("opus", "sonnet", "fable")]
prop_par_bloc = {}
for sid in sorted(v6[0]):
    b, n = Counter(v[sid]["bloc"] for v in v6).most_common(1)[0]
    p, np_ = Counter(v[sid]["piece"] for v in v6).most_common(1)[0]
    prop_par_bloc.setdefault(b if n >= 2 else "sans majorité", []).append((sid, p if np_ >= 2 else "?", v6[0][sid], n))
assert sum(len(v) for v in prop_par_bloc.values()) == 22, "ARRÊT : 22 propriétés attendues"

ico = {"renforce": "✅", "contredit": "❌", "mixte": "⚠️", "trou": "⬜"}
out = ["# Mon système, version 2 (séance AF, 2026-12-08)", "",
       "Version 1 = mes 27 pièces, dites de tête (séance AD). Version 2 = ces pièces jugées contre mes travaux et mon vault, "
       "plus mes tags oubliés, rangés dans les blocs. Tout est produit par des modèles à l'aveugle et assemblé par script.", "",
       "Légende : ✅ les travaux renforcent · ❌ les travaux contredisent · ⚠️ mixte ou désaccord des modèles · ⬜ trou (rien construit) · ➕ tag oublié, ajouté · "
       "📚 propriété des IA (source : `PROMPT ENGINEERING/3 - SOURCES/fiche-sport.md`, 22 propriétés, fiabilité de la fiche)", ""]
for bloc in BLOCS + [b for b in {**tags_par_bloc, **prop_par_bloc} if b not in BLOCS]:
    out += [f"## {bloc}", ""]
    for pid, c in cibles.items():
        if not pid.startswith("P") or c["bloc"] != bloc:
            continue
        a, b = o4[pid], s4[pid]
        v = a["verdict"] if a["verdict"] == b["verdict"] else "mixte"
        out.append(f"- {ico.get(v, '⚠️')} **« {c['mots']} »** — {a['renforts'][0] if a['renforts'] else ''}")
        if a["erreurs"] and b["erreurs"]:
            e = a["erreurs"][0]
            out.append(f"  - ❌ Correction : {e['travaux']} (`{e['source']}`)")
    for tid, p, role, n in tags_par_bloc.get(bloc, []):
        lien = f", renforce « {cibles[p]['mots']} »" if p in cibles else (", pièce nouvelle" if p == "nouvelle" else "")
        out.append(f"- ➕ `{cibles[tid]['mots']}`{lien} — {role}" + ("" if n == 3 else f" (bloc : {n} modèles sur 3)"))
    for sid, p, x, n in prop_par_bloc.get(bloc, []):
        lien = f", renforce « {cibles[p]['mots']} »" if p in cibles else ""
        out.append(f"- 📚 Propriété {int(sid[1:])} « {x['titre']} » ({x['fiabilite']}){lien} — {x['usage']}"
                   + ("" if n == 3 else f" (bloc : {n} modèles sur 3)"))
    out.append("")
nb = sum(len(v) for v in tags_par_bloc.values())
assert nb == 41, f"ARRÊT : {nb} tags rangés, 41 attendus"
(SEANCE / "2026-12-08-AF-systeme-v2.md").write_text("\n".join(out), encoding="utf-8")
print("tags par bloc :", {b: len(v) for b, v in tags_par_bloc.items()}, "· sans majorité :", sans_majorite)
print("propriétés par bloc :", {b: len(v) for b, v in prop_par_bloc.items()})
