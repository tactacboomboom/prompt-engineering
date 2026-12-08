"""Séance AF : convertit 2026-12-08-AF-systeme-v2.md en page du site (site/systeme-v2/index.html), même style que Attributs.

Usage : python -I -X utf8 page.py <racine_projet>
"""
import html
import re
import sys
from pathlib import Path

R = Path(sys.argv[1])
md = (R / "seances/AF-assembler-vault-et-travaux/2026-12-08-AF-systeme-v2.md").read_text(encoding="utf-8")


def enligne(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"`(.+?)`", r"<code>\1</code>", t)
    t = re.sub(r"« (.+?) »", r"<q>\1</q>", t)
    return t


sections, titre, intro = [], "", []
for l in md.splitlines():
    if l.startswith("# "):
        titre = l[2:]
    elif l.startswith("## "):
        sections.append([l[3:], []])
    elif sections and l.strip():
        sections[-1][1].append(l)
    elif l.strip():
        intro.append(l)

# grille de synthèse : un symbole par élément, par bloc
grille = []
for nom, lignes in sections:
    pieces = "".join(l[2] for l in lignes if l.startswith("- ") and not l.startswith(("- ➕", "- 📚")))
    tags = sum(l.startswith("- ➕") for l in lignes)
    props = sum(l.startswith("- 📚") for l in lignes)
    grille.append(f"<tr><th>{html.escape(nom)}</th><td class='sym'>{pieces or '—'}</td><td>{tags}</td><td>{props}</td></tr>")

corps = []
for nom, lignes in sections:
    items, ouvert = [], False
    for l in lignes:
        if l.startswith("  - "):
            items[-1] = items[-1][:-5] + f"<ul><li class='corr'>{enligne(l[4:])}</li></ul></li>"
        elif l.startswith("- "):
            cls = "tag" if l.startswith("- ➕") else "prop" if l.startswith("- 📚") else "piece"
            items.append(f"<li class='{cls}'>{enligne(l[2:])}</li>")
    corps.append(f"<section><h2>{html.escape(nom)}</h2><ul>{''.join(items)}</ul></section>")

page = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mon système, version 2</title>
<style>
  :root {{ --fond: #faf8f4; --texte: #222; --doux: #6b6b6b; --toi: #b4532a; --trait: #e6e1d8; --tag: #2a6fb4; --prop: #5b7a2a; }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; background: var(--fond); color: var(--texte); font-family: Georgia, "Times New Roman", serif; font-size: 1.02rem; line-height: 1.55; }}
  main {{ max-width: 56rem; margin: 0 auto; padding: 3rem 1.25rem 4rem; }}
  h1 {{ font-size: 2.1rem; margin: 0 0 0.3rem; }}
  .legende {{ color: var(--doux); margin: 0 0 1.2rem; font-size: 0.95rem; }}
  section {{ border-top: 1px solid var(--trait); padding: 1.1rem 0 0.3rem; }}
  h2 {{ font-size: 1.3rem; margin: 0 0 0.4rem; }}
  ul {{ margin: 0.3rem 0 0.8rem; padding-left: 1.3rem; }}
  li {{ margin: 0.25rem 0; }}
  li.piece strong {{ color: var(--toi); }}
  li.tag code {{ color: var(--tag); }}
  li.prop {{ color: #333; }}
  li.corr {{ list-style: none; background: #fbeaea; padding: 0.2rem 0.5rem; border-radius: 4px; }}
  q {{ quotes: "« " " »"; }}
  code {{ font-size: 0.88rem; }}
  table {{ border-collapse: collapse; margin: 0.6rem 0 1.6rem; font-family: system-ui, sans-serif; font-size: 0.95rem; }}
  th, td {{ border: 1px solid var(--trait); padding: 0.35rem 0.7rem; text-align: left; }}
  thead th {{ background: #efebe3; font-size: 0.85rem; }}
  td.sym {{ letter-spacing: 0.15rem; }}
</style>
</head>
<body>
<main>
<h1>{enligne(titre)}</h1>
{''.join(f"<p class='legende'>{enligne(l)}</p>" for l in intro)}
<table><thead><tr><th>Bloc</th><th>Mes pièces</th><th>➕ tags</th><th>📚 propriétés</th></tr></thead><tbody>{''.join(grille)}</tbody></table>
{''.join(corps)}
</main>
</body>
</html>
"""
(R / "site/systeme-v2").mkdir(exist_ok=True)
(R / "site/systeme-v2/index.html").write_text(page, encoding="utf-8")
print(f"{len(sections)} sections · {md.count(chr(10) + '- ')} éléments · {len(page)} octets")
