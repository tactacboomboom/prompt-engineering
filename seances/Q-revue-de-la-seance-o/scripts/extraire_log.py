"""Étape 7 : extraire un log de session Claude Code (.jsonl) en fichiers lisibles, sans analyse.
Usage : python extraire_log.py <session.jsonl> <dossier_sortie>
Sorties :
- transcript.md : chaque événement horodaté (message utilisateur en entier, texte de l'IA en entier,
  appel d'outil avec son entrée tronquée à 400 caractères, résultat d'outil tronqué à 400 caractères).
- usage.csv : une ligne par réponse de l'API (dédoublonnée par id de message) avec les tokens.
- agents.csv : une ligne par sous-agent (dossier subagents/ à côté du log), avec tokens et bornes horaires.
- cout-session.json : l'enregistrement « cost-state » du log, tel quel, s'il existe.
Rien n'est calculé ni interprété : c'est une copie mise en forme."""
import csv
import json
import os
import sys

src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)


def court(x, n=400):
    s = x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)
    s = s.replace("\r", "")
    return s if len(s) <= n else s[:n] + f" […+{len(s) - n} car.]"


def texte_resultat(c):
    if isinstance(c, list):
        return " ".join(p.get("text", "") for p in c if isinstance(p, dict))
    return c if isinstance(c, str) else json.dumps(c, ensure_ascii=False)


def lire(chemin):
    for ligne in open(chemin, encoding="utf-8"):
        try:
            yield json.loads(ligne)
        except json.JSONDecodeError:
            continue


def usage_lignes(chemin, origine):
    vus, lignes = set(), []
    for d in lire(chemin):
        if d.get("type") != "assistant":
            continue
        m = d.get("message", {})
        u = m.get("usage")
        if not u or m.get("id") in vus:
            continue
        vus.add(m.get("id"))
        e, cr, cc, s = (u.get(k, 0) or 0 for k in
                        ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens", "output_tokens"))
        lignes.append([d.get("timestamp"), origine, m.get("model"), e, cr, cc, s, e + cr + cc])
    return lignes


with open(os.path.join(out, "transcript.md"), "w", encoding="utf-8") as t:
    t.write(f"# Transcript extrait de {os.path.basename(src)}\n\n")
    for d in lire(src):
        ty, ts = d.get("type"), d.get("timestamp", "")
        if ty == "cost-state":
            json.dump(d, open(os.path.join(out, "cout-session.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        if ty not in ("user", "assistant"):
            continue
        c = d.get("message", {}).get("content")
        if isinstance(c, str):
            t.write(f"[{ts}] {ty.upper()} : {c.strip()}\n\n")
            continue
        for p in c or []:
            k = p.get("type")
            if k == "text" and p.get("text", "").strip():
                t.write(f"[{ts}] {ty.upper()} : {p['text'].strip()}\n\n")
            elif k == "tool_use":
                t.write(f"[{ts}] OUTIL {p.get('name')} : {court(p.get('input'))}\n\n")
            elif k == "tool_result":
                t.write(f"[{ts}] RÉSULTAT : {court(texte_resultat(p.get('content')))}\n\n")

entete = ["horodatage", "origine", "modele", "input", "cache_read", "cache_creation", "output", "contexte_entree"]
with open(os.path.join(out, "usage.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(entete)
    w.writerows(usage_lignes(src, "principal"))

dossier_sa = os.path.join(os.path.splitext(src)[0], "subagents")
with open(os.path.join(out, "agents.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["agent", "description", "modele", "debut", "fin", "appels_api", "input", "cache_read",
                "cache_creation", "output"])
    if os.path.isdir(dossier_sa):
        for nom in sorted(os.listdir(dossier_sa)):
            if not nom.endswith(".jsonl"):
                continue
            ch = os.path.join(dossier_sa, nom)
            meta = os.path.join(dossier_sa, nom.replace(".jsonl", ".meta.json"))
            desc = ""
            if os.path.exists(meta):
                mj = json.load(open(meta, encoding="utf-8"))
                desc = mj.get("description") or mj.get("agentType") or ""
            ls = usage_lignes(ch, nom)
            tss = [d.get("timestamp") for d in lire(ch) if d.get("timestamp")]
            w.writerow([nom[:-6], desc, ls[0][2] if ls else "", min(tss) if tss else "", max(tss) if tss else "",
                        len(ls)] + [sum(l[i] for l in ls) for i in (3, 4, 5, 6)])
print("ok")
