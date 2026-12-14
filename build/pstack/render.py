"""Render the pstack reference from a single editorial data source."""
import json
from html import escape
import discovery
import siteconf as S

def render(root):
    src = root / "build" / "pstack"
    out = root / "pstack"
    data = json.loads((src / "pstack-data.json").read_text(encoding="utf-8"))
    groups = data["groups"]
    assert sum(len(g["items"]) for g in groups) == 85
    assert len({i["name"] for g in groups for i in g["items"]}) == 85
    e = lambda s: escape(s, quote=False)
    sections = ['<section><h2>' + e(s["title"]) + '</h2><p>' + e(s["body"]) + '</p></section>' for s in data["sections"]]
    cards = []
    for g in groups:
        rows = []
        for i in g["items"]:
            n, k = i["name"], g["kind"]
            rows.append(f'<article id="{n}" data-kind="{k}"><h3><a href="#{n}">{n}</a> <small>{k}</small></h3><p><b>When:</b> {e(i["when"])}</p><p><b>Result:</b> {e(i["output"])}</p><a class="source" href="{i["source"]}">Pinned source</a></article>')
        cards.append('<section class="group"><h2>' + e(g["title"]) + ' <small>' + str(len(rows)) + '</small></h2><div class="cards">' + "\n".join(rows) + '</div></section>')
    template = (src / "pstack.html").read_text(encoding="utf-8")
    assert template.count("<!-- CONTENT -->") == 1
    page = template.replace("<!-- CONTENT -->", "\n".join(sections) + "\n" + "\n".join(cards))
    page = page.replace("</head>", f"""
<link rel="alternate" type="application/atom+xml" href="{S.FEED}" title="AI Snacks updates">
<link rel="alternate" type="text/markdown" href="skills.md" title="pstack guide">
<link rel="alternate" type="application/json" href="skills.json" title="pstack inventory">
<meta property="og:image" content="{S.PSTACK}og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="pstack skill map with 60 skills, 22 playbooks and 3 Benny skills">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{S.PSTACK}og.png">
</head>""")
    page = discovery.reference(page, S.PSTACK)
    md = "# " + data["title"] + "\n\n" + data["description"] + "\n\nSource: " + data["upstream"] + "\n\nUpdated: " + data["date"] + "\n\n"
    md += "\n".join("## " + s["title"] + "\n\n" + s["body"] + "\n" for s in data["sections"]) + "\n"
    md += "\n".join("## " + g["title"] + "\n\n" + "\n".join("- [" + i["name"] + "](" + i["source"] + "): **When:** " + i["when"] + " **Result:** " + i["output"] for i in g["items"]) + "\n" for g in groups)
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(page, encoding="utf-8")
    (out / "skills.md").write_text(md, encoding="utf-8")
    (out / "skills.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return md
