# Séance AP, étape 30 : 1 agent claude -p (opus) découpe T-001, T-002, T-003 en tickets du jour ; puis 1 juge aveugle (sonnet).
"""Usage : python -X utf8 decoupe_ap.py agent|juge [tour] — brut écrit avant le parsing ; les fichiers tickets/ sont écrits par ce script."""
import json, re, subprocess, sys
from pathlib import Path
ICI = Path(__file__).resolve().parent
P = ICI.parents[1] / "projet-livre-audio"
sys.path.insert(0, str(P / "scripts/verrous"))
from commun import sha
MODE = sys.argv[1]; TOUR = sys.argv[2] if len(sys.argv) > 2 else "t1"
SEL = ["T-001", "T-002", "T-003"]
lire = lambda rel: (P / rel).read_text(encoding="utf-8").replace("\r\n", "\n")
corps = lambda t: re.sub(r"^---\n.*?\n---\n", "", t, count=1, flags=re.S).strip()


def numerote(t):
    """Numérote les critères du parent C1, C2… pour que la couverture soit vérifiable."""
    m = re.search(r"(## Critères\n)(.*?)(?=^## )", t, re.S | re.M); i = 0; out = []
    for l in m.group(2).splitlines():
        if l.startswith("- "):
            i += 1; l = f"- C{i} : {l[2:]}"
        out.append(l)
    return t[:m.start(2)] + "\n".join(out) + "\n" + t[m.end(2):]


def appeler(nom, modele, contrat, entree, budget):
    d = ICI / "agents" / f"{TOUR}-{nom}"; d.mkdir(parents=True, exist_ok=True)
    if not (d / "sortie.json").exists():
        if subprocess.run([sys.executable, "-X", "utf8", str(P / "scripts/verrous/v_contrat.py"), f"contrats/{contrat}.json"], cwd=P).returncode:
            sys.exit(f"ARRÊT : contrat {contrat} refusé")
        (d / "entree.txt").write_text(entree, encoding="utf-8")
        p = subprocess.run(["claude", "-p", "Suis la consigne reçue sur l'entrée standard.", "--model", modele, "--tools", "",
                            "--strict-mcp-config", "--no-session-persistence", "--disable-slash-commands",
                            "--max-budget-usd", str(budget), "--output-format", "json"],
                           input=entree, capture_output=True, text=True, encoding="utf-8", cwd=d, timeout=1800)
        (d / "brut-meta.txt").write_text(p.stdout, encoding="utf-8")
        if p.returncode != 0:
            sys.exit(f"ARRÊT {nom} : {p.stderr[:300]} {p.stdout[:300]}")
        meta = json.loads(p.stdout)
        (d / "brut.txt").write_text(meta["result"], encoding="utf-8")
        (d / "cout.json").write_text(json.dumps({"cout_usd": meta.get("total_cost_usd")}), encoding="utf-8")
        m = re.search(r"\{.*\}", meta["result"], re.S)
        (d / "sortie.json").write_text(json.dumps(json.loads(m.group(0)), ensure_ascii=False, indent=1), encoding="utf-8")
        with open(P / "registres/appels-agent.jsonl", "ab") as f:
            f.write((json.dumps({"agent": f"{nom}-ap-{TOUR}", "modele": modele, "cout_usd": meta.get("total_cost_usd"),
                                 "date": "2026-12-10"}, ensure_ascii=False) + "\r\n").encode("utf-8"))
    print(f"{nom} : {json.loads((d / 'cout.json').read_text())['cout_usd']:.2f} $")
    return json.loads((d / "sortie.json").read_text(encoding="utf-8"))


if MODE == "agent":
    E = f"""Tu es l'équipe de Developers d'un sprint Scrum (Sprint Planning, sujet 3 : comment). Tu ne connais rien d'autre que ce texte. N'ouvre aucun fichier.
Découpe chacun des 3 tickets sélectionnés ci-dessous en tickets du jour : chacun fait une journée de travail d'un agent de code au plus (taille 1, 2 ou 3 points ; 1 = une heure, 2 = une demi-journée, 3 = une journée).
Règles (contrôlées par un script) :
1. Chaque ticket du jour a un seul parent parmi T-001, T-002, T-003.
2. Couverture : l'union des tickets du jour d'un parent couvre TOUS ses critères numérotés C1, C2… (règle des 100 %) ; chaque ticket du jour dit lesquels il couvre. Aucun travail hors des critères du parent.
3. Périmètre : chaque ticket du jour liste les fichiers qu'il crée ou modifie, pris parmi les « Fichiers autorisés » de son parent (un dossier autorisé terminé par « / » permet un fichier dedans).
4. Les périmètres de TOUS les tickets du jour sont disjoints : aucun fichier dans deux tickets du jour, même de parents différents. Attention : outil/cli.py est autorisé pour les 3 parents, et outil/tests/donnees/ pour T-002 et T-003. Si un partage ne peut pas être évité sans sortir des fichiers autorisés, ne l'invente pas : décris-le dans « blocages ».
5. Chaque ticket du jour a des critères oui/non (questions finissant par « ? ») qu'on peut juger le jour même, et un ordre d'exécution (1, 2, 3… uniques, sur tout le sprint) compatible avec les dépendances.
Tu ne crées pas d'exigence : seuls les tickets parents font foi.

== SPRINT GOAL ==
{re.search(r"^\*\*SG-01\*\* : .*$", lire("sprints/S-01/sprint-backlog.md"), re.M).group(0)}

{(chr(10) * 2).join("== " + t + " ==" + chr(10) + numerote(corps(lire(f"backlog/tickets/{t}.md"))) for t in SEL)}

Réponds UNIQUEMENT par un JSON :
{{"tickets_du_jour": [{{"parent": "T-00x", "titre": "<court>", "ordre": 1, "taille": 2, "couvre": ["C1"], "criteres": ["<question oui/non ?>"], "perimetre": ["outil/..."]}}],
 "blocages": [{{"texte": "<une phrase>"}}]}}
Phrases courtes, en français."""
    x = appeler("decoupeur-opus", "opus", "C-030-decoupeur", E, 0.6)
    (P / "tickets").mkdir(exist_ok=True)
    n = {}
    for j in sorted(x["tickets_du_jour"], key=lambda j: j["ordre"]):
        p = j["parent"]; n[p] = n.get(p, 0) + 1; tid = f"{p}-{n[p]}"
        txt = (f"---\nid: {tid}\nparent: {p}\nparent_hash: {sha((P / f'backlog/tickets/{p}.md').read_bytes())}\nsprint: S-01\n"
               f"ordre: {j['ordre']}\ntaille: {j['taille']}\ndate: 2026-12-10\n"
               f"provenance: agent claude -p decoupeur-opus (contrat C-030-decoupeur, séance AP), étape 30 du SaaS v1\n---\n"
               f"# {tid} — {j['titre']}\n\n## Critères\n" + "".join(f"- {c}\n" for c in j["criteres"]) +
               "\n## Couvre\n" + "".join(f"- {c}\n" for c in j["couvre"]) +
               "\n## Périmètre\n" + "".join(f"- {c}\n" for c in j["perimetre"]))
        (P / f"tickets/{tid}.md").write_bytes(txt.encode("utf-8"))
        print(f"{tid} (ordre {j['ordre']}, {j['taille']} pts) couvre {j['couvre']} : {j['perimetre']}")
    for b in x["blocages"]:
        print("BLOCAGE :", b["texte"])
else:
    jours = sorted((P / "tickets").glob("T-*-*.md"))
    E = f"""Tu es juge aveugle. Tu ne connais rien d'autre que ce texte. N'ouvre aucun fichier.
Voici des tickets de travail d'une journée, pour un agent de code. Pour chacun, une seule question : ce ticket est-il jugeable le jour même ? C'est-à-dire : à la fin de la journée, peut-on répondre oui ou non à chacun de ses critères sans attendre un autre ticket, une donnée absente ou un avis humain non prévu ?
Un défaut sans citation copiée mot pour mot du ticket ne compte pas. Tu ne crées pas d'exigence.

{(chr(10) * 2).join("== " + f.stem + " ==" + chr(10) + corps(f.read_text(encoding="utf-8")) for f in jours)}

Réponds UNIQUEMENT par un JSON :
{{"tickets": [{{"id": "T-xxx-n", "jugeable_le_jour_meme": "oui|non", "raison": "<une phrase>", "citation": "<extrait exact ou vide>"}}]}}"""
    x = appeler("juge-aveugle-sonnet", "sonnet", "C-030-juge-aveugle", E, 0.4)
    for t in x["tickets"]:
        print(f"{t['id']} : {t['jugeable_le_jour_meme']} — {t['raison']}" + (f" « {t['citation'][:90]} »" if t["citation"] else ""))
