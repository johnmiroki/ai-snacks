"""Render the pstack reference from a single editorial data source."""
import json
import re
from html import escape
import discovery
import siteconf as S

SLASH = re.compile(r'(?:(?<=^)|(?<=[\s(]))/([a-z][a-z0-9-]*(?:<[a-z]+>)?)')
OUTSIDE_PSTACK = {"deslop", "verify-<app>"}
CHECKED = {"run", "source"}


def check_examples(groups):
    names = {i["name"] for g in groups for i in g["items"]}
    for g in groups:
        for i in g["items"]:
            examples = i.get("examples", [])
            if (g["kind"] == "Skill") != bool(examples):
                raise SystemExit(f'{i["name"]}: every Skill card needs examples and no other card takes them')
            if not examples:
                continue
            leads = set()
            for x in examples:
                if "\n" in x["prompt"] or "`" in x["prompt"] or x["checked"] not in CHECKED or not x["then"]:
                    raise SystemExit(f'{i["name"]}: malformed example {x["prompt"]!r}')
                leads.add(SLASH.match(x["prompt"]).group(1))
            if i["name"] not in leads or leads - {i["name"], "poteto-mode"}:
                raise SystemExit(f'{i["name"]}: examples must start with /{i["name"]}, or with /poteto-mode around it')
            for text in [i.get("notFor", "")] + [t for x in examples for t in (x["prompt"], x["then"])]:
                unknown = set(SLASH.findall(text)) - names - OUTSIDE_PSTACK
                if unknown:
                    raise SystemExit(f'{i["name"]}: {sorted(unknown)} is not a pstack skill')
    return names


def render(root):
    src = root / "build" / "pstack"
    out = root / "pstack"
    data = json.loads((src / "pstack-data.json").read_text(encoding="utf-8"))
    groups = data["groups"]
    assert sum(len(g["items"]) for g in groups) == 85
    assert len({i["name"] for g in groups for i in g["items"]}) == 85
    names = check_examples(groups)
    e = lambda s: escape(s, quote=False)

    def linked(text, own):
        parts, at = [], 0
        for m in SLASH.finditer(text):
            name = m.group(1)
            parts.append(e(text[at:m.start()]))
            parts.append(f'<a class="cmd" href="#{name}">/{name}</a>' if name in names and name != own else e(m.group(0)))
            at = m.end()
        return "".join(parts) + e(text[at:])

    def example(x, own):
        head = "<b>Example</b>" + (" · " + e(x["label"]) if x.get("label") else "")
        ran = '<span class="ran" title="Sent once to Claude Code with the pinned plugin loaded">✓ run</span>' if x["checked"] == "run" else ""
        return (f'<div class="ex"><p class="ex-h"><span class="ex-l">{head}</span>{ran}</p>'
                f'<pre><code>/<span class="ns"></span>{e(x["prompt"][1:])}</code></pre>'
                f'<p class="ex-then">{linked(x["then"], own)}</p></div>')

    sections = ['<section><h2>' + e(s["title"]) + '</h2><p>' + e(s["body"]) + '</p></section>' for s in data["sections"]]
    cards = []
    for g in groups:
        rows = []
        for i in g["items"]:
            n, k = i["name"], g["kind"]
            examples = "".join(example(x, n) for x in i.get("examples", []))
            not_for = f'<p><b>Not for:</b> {linked(i["notFor"], n)}</p>' if i.get("notFor") else ""
            rows.append(f'<article id="{n}" data-kind="{k}"><h3><a href="#{n}">{n}</a> <small>{k}</small></h3><p><b>When:</b> {e(i["when"])}</p>{not_for}<p><b>Result:</b> {e(i["output"])}</p>{examples}<a class="source" href="{i["source"]}">Pinned source</a></article>')
        cards.append('<section class="group"><h2>' + e(g["title"]) + ' <small>' + str(len(rows)) + '</small></h2><div class="cards">' + "\n".join(rows) + '</div></section>')
    template = (src / "pstack.html").read_text(encoding="utf-8")
    assert template.count("<!-- CONTENT -->") == 1
    assert template.count(f'"dateModified":"{S.PSTACK_UPDATED}"') == 1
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

    prose = lambda s: s.replace("<", "\\<")

    def entry(i):
        line = "- [" + i["name"] + "](" + i["source"] + "): **When:** " + i["when"]
        if i.get("notFor"):
            line += " **Not for:** " + prose(i["notFor"])
        line += " **Result:** " + i["output"]
        for x in i.get("examples", []):
            label = "Example" + (", run" if x["checked"] == "run" else "")
            if x.get("label"):
                label += " (" + x["label"][0].lower() + x["label"][1:] + ")"
            line += "\n  - " + label + ": `" + x["prompt"] + "` " + prose(x["then"])
        return line

    md = "# " + data["title"] + "\n\n" + data["description"] + "\n\nSource: " + data["upstream"] + "\n\nSnapshot: " + data["date"] + "\n\nUpdated: " + S.PSTACK_UPDATED + "\n\n"
    md += "\n".join("## " + s["title"] + "\n\n" + s["body"] + "\n" for s in data["sections"]) + "\n"
    md += "\n".join("## " + g["title"] + "\n\n" + "\n".join(entry(i) for i in g["items"]) + "\n" for g in groups)
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(page, encoding="utf-8")
    (out / "skills.md").write_text(md, encoding="utf-8")
    (out / "skills.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return md
