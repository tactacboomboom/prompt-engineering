"""Séance AF : fusionne les sorties des agents et assemble le fichier final (aucun appel d'agent).

Usage :
  python -I -X utf8 fusion.py <atelier> <racine_projet> l2      → l2/fusion.json + l2b/entree.json (désaccords)
  python -I -X utf8 fusion.py <atelier> <racine_projet> final   → fichier final + juges/entree.json (30 ajouts tirés au sort)
  python -I -X utf8 fusion.py <atelier> <racine_projet> juges   → compte des verdicts des 2 juges
"""
import json
import random
import re
import sys
from pathlib import Path

AT, PROJET, ETAPE = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
SEANCE = PROJET / "seances/AF-assembler-vault-et-travaux"
AE = PROJET / "seances/AE-comparer-vision-et-systeme"
cibles = {c["id"]: c for c in json.loads((AT / "cibles.json").read_text(encoding="utf-8"))}
notes = json.loads((AT / "l2/notes.json").read_text(encoding="utf-8"))
VAULT = PROJET / "PROMPT ENGINEERING"
texte = {n: (VAULT / v["note"]).read_text(encoding="utf-8", errors="replace") for n, v in notes.items()}


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def lire(nom):
    return json.loads((AT / "agents" / nom / "sortie.json").read_text(encoding="utf-8"))


def contexte(n, citation):
    t = norm(texte[n])
    i = t.find(norm(citation))
    return t[max(0, i - 300): i + len(norm(citation)) + 300]


if ETAPE == "l2":
    stats = {"liens": 0, "citation_absente": 0, "redit_la_piece": 0, "cible_inconnue": 0}
    par_modele = {}
    for m in ("opus", "sonnet"):
        liens = {}
        for j in range(1, 9):
            for x in lire(f"l2-lot{j}-{m}")["notes"]:
                for l in x["liens"]:
                    stats["liens"] += 1
                    n, c, cit = x["note"], l["cible"], l["citation"]
                    if c not in cibles or n not in texte:
                        stats["cible_inconnue"] += 1
                        continue
                    if norm(cit) not in norm(texte[n]):
                        stats["citation_absente"] += 1
                        continue
                    mots = cibles[c]["mots"].lower().lstrip("#")
                    if mots in cit.lower() and len(cit) < len(mots) + 20:
                        stats["redit_la_piece"] += 1
                        continue
                    liens.setdefault((n, c), []).append({"citation": cit, "ajout": l["ajout"], "modele": m})
        par_modele[m] = liens
    o, s = par_modele["opus"], par_modele["sonnet"]
    accords = [{"note": n, "cible": c, "liens": o[(n, c)] + s[(n, c)]} for (n, c) in sorted(o.keys() & s.keys())]
    desaccords = []
    for k, (n, c) in enumerate(sorted(o.keys() ^ s.keys()), 1):
        l = (o.get((n, c)) or s.get((n, c)))[0]
        desaccords.append({"id": f"D{k:04d}", "note": n, "cible": c, "mots_cible": cibles[c]["mots"],
                           "citation": l["citation"], "contexte": contexte(n, l["citation"]), "_lien": l})
    (AT / "l2/fusion.json").write_text(json.dumps({"stats": stats, "accords": accords, "desaccords": desaccords},
                                                  ensure_ascii=False, indent=1), encoding="utf-8")
    (AT / "l2b").mkdir(exist_ok=True)
    (AT / "l2b/entree.json").write_text(json.dumps([{k: v for k, v in d.items() if k != "_lien"} for d in desaccords],
                                                   ensure_ascii=False, indent=1), encoding="utf-8")
    couvertes = {x["note"] for m in ("opus", "sonnet") for j in range(1, 9) for x in lire(f"l2-lot{j}-{m}")["notes"]}
    print(f"notes rendues {len(couvertes & texte.keys())}/{len(texte)} · {stats} · accords {len(accords)} · désaccords {len(desaccords)}")

elif ETAPE == "final":
    fu = json.loads((AT / "l2/fusion.json").read_text(encoding="utf-8"))
    v2b = {v["id"]: v["verdict"] for f in sorted((AT / "agents").glob("l2b-*")) for v in json.loads((f / "sortie.json").read_text(encoding="utf-8"))["verdicts"]}
    assert len(v2b) == len(fu["desaccords"]), f"ARRÊT : {len(v2b)} verdicts pour {len(fu['desaccords'])} désaccords"
    vault_par = {}
    for a in fu["accords"]:
        vault_par.setdefault(a["cible"], []).append((a["note"], a["liens"][0]["citation"], a["liens"][0]["ajout"], "2 modèles"))
    for d in fu["desaccords"]:
        if v2b[d["id"]] == "oui":
            vault_par.setdefault(d["cible"], []).append((d["note"], d["_lien"]["citation"], d["_lien"]["ajout"], "2 sur 3"))
    # travaux : retenus AE + « ? » tranchés oui par le 3e modèle
    l1 = json.loads((AT / "l1/entree.json").read_text(encoding="utf-8"))
    v1 = {v["id"]: v["verdict"] for f in sorted((AT / "agents").glob("l1-*")) for v in json.loads((f / "sortie.json").read_text(encoding="utf-8"))["verdicts"]}
    assert len(v1) == 188, f"ARRÊT : {len(v1)} verdicts L1, 188 attendus"
    travaux_par, piece, dans_r = {}, None, False
    for ligne in (AE / "prive/2026-12-08-AE-travaux-par-bloc.md").read_text(encoding="utf-8").splitlines():
        if m := re.match(r"### (P\d\d) ", ligne):
            piece, dans_r = m[1], False
        elif ligne.startswith("- "):
            dans_r = ligne.startswith("- Retenus")
        elif dans_r and (m := re.match(r"  - `([^`]+)` — « (.*) »$", ligne)):
            travaux_par.setdefault(piece, []).append((m[1], m[2], "2 modèles (AE)"))
    assert sum(len(v) for v in travaux_par.values()) == 378, "ARRÊT : 378 retenus AE attendus"
    oui1 = [x for x in l1 if v1[x["id"]] == "oui"]
    for x in oui1:
        travaux_par.setdefault(x["piece"], []).append((x["fichier"], x["extraits"][0][:200], "2 sur 3 (« ? » tranché)"))
    out = [f"# Séance AF : ma version renforcée par le vault et les travaux (2026-12-08)", "",
           "Une section par pièce (mots de l'utilisateur), puis par tag du vault. Vault : lu par Opus et Sonnet à l'aveugle ; "
           "« 2 modèles » = les deux ont fait le lien ; « 2 sur 3 » = désaccord tranché par Fable. Citations vérifiées mot pour mot par script. "
           f"Travaux : 378 retenus en AE + {len(oui1)} « ? » sur 188 passés à oui par Fable.", ""]
    vides = []
    for cid, c in cibles.items():
        v, t = vault_par.get(cid, []), travaux_par.get(cid, [])
        out += [f"## {cid} « {c['mots']} » ({c['bloc']})", ""]
        if not v and not t:
            out += ["Rien trouvé.", ""]
            vides.append(cid)
            continue
        out.append(f"**Vault ({len(v)})**" if v else "**Vault** : rien trouvé.")
        for n, cit, aj, src in v:
            out.append(f"- {aj} — `{notes[n]['note']}` : « {cit} » ({src})")
        if cid.startswith("P"):
            out.append(f"\n**Travaux ({len(t)})**" if t else "\n**Travaux** : rien trouvé.")
            out += [f"- `{f}` : « {cit} » ({src})" for f, cit, src in t]
        out.append("")
    (SEANCE / "prive").mkdir(exist_ok=True)
    (SEANCE / "prive/2026-12-08-AF-version-renforcee.md").write_text("\n".join(out), encoding="utf-8")
    sans_p = [c for c in vides if c.startswith("P")]
    print(f"cibles {len(cibles)} · vides {len(vides)} (pièces : {sans_p}) · ajouts vault {sum(len(v) for v in vault_par.values())} · « ? » oui {len(oui1)}/188")
    # tirage de 30 ajouts du vault pour les juges
    tous = [(cid, n, cit) for cid, l in vault_par.items() for n, cit, _, _ in l]
    random.seed(20261208)
    tir = random.sample(tous, min(30, len(tous)))
    (AT / "juges").mkdir(exist_ok=True)
    (AT / "juges/entree.json").write_text(json.dumps([{"id": f"J{i:02d}", "cible": c, "mots_cible": cibles[c]["mots"], "citation": cit,
                                                       "contexte": contexte(n, cit)} for i, (c, n, cit) in enumerate(tir, 1)],
                                                     ensure_ascii=False, indent=1), encoding="utf-8")

elif ETAPE == "juges":
    v = {}
    for f in sorted((AT / "agents").glob("juges-*")):
        for x in json.loads((f / "sortie.json").read_text(encoding="utf-8"))["verdicts"]:
            v.setdefault(x["id"], []).append(x["verdict"])
    deux_oui = sum(1 for l in v.values() if l.count("oui") == 2)
    deux_non = sum(1 for l in v.values() if l.count("non") == 2)
    print(f"juges : {len(v)} ajouts · 2 oui {deux_oui} · 2 non {deux_non} · désaccord {len(v) - deux_oui - deux_non}")
