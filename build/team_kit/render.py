"""Generate a self-contained page and a deterministic, offline workshop archive."""
from base64 import b64encode
from html import escape
from io import BytesIO
import json
from pathlib import Path
from string import Template
from zipfile import ZipFile, ZipInfo

import siteconf as S


def score_rows(labels):
    controls = [
        '<input maxlength="96" placeholder="Model / version">',
        '<input type="number" min="0" max="8" step="1" placeholder="0–8">',
        '<input type="number" min="0" step="1">',
        '<input type="number" min="0" step="0.01">',
        '<input type="number" min="0" step="0.01">',
        '<select><option value="">Choose…</option><option>Ready</option>'
        '<option>Rework</option><option>Unfinished</option></select>',
    ]
    assert len(controls) == len(labels)
    rows = []
    for label, control in zip(labels, controls):
        cells = []
        for name in ('Claude Code', 'Codex CLI'):
            attrs = ' aria-label="' + escape(f"{name} {label}") + '"'
            cells.append('<td>' + control.replace('>', attrs + '>', 1) + '</td>')
        rows.append('<tr><th scope="row">' + escape(label) + '</th>' + ''.join(cells) + '</tr>')
    return '\n'.join(rows)


def render(root, head_builder):
    src = Path(__file__).parent
    out = root / "team-kit"
    out.mkdir(exist_ok=True)
    d = json.loads((src / "brief.json").read_text(encoding="utf-8"))
    title, desc = d["title"], d["description"]
    starter = (src / "usage.py").read_text(encoding="utf-8")
    checks = (src / "check.py").read_text(encoding="utf-8")
    commands = "\n".join(d["commands"])
    guide = ["# " + title, desc, "Requires Python 3.9+ and your own access to both tools.",
             "## Setup", *d["setup"], "## Prompt", d["prompt"], "## Review", *d["review"],
             "```sh\n" + commands + "\n```", "## Scorecard",
             "| Metric | Claude Code | Codex CLI |\n| --- | --- | --- |\n"
             + "\n".join("| " + label + " | | |" for label in d["fields"]),
             "Write down one thing that changed your decision. One small trial cannot rank entire tools.",
             f"[Interactive scorecard and ZIP]({S.KIT}) · [AI Snacks]({S.BASE}) · [Support the project]({S.BMC})"]
    markdown = "\n\n".join(guide) + "\n"
    (out / "trial.md").write_text(markdown, encoding="utf-8")
    data = dict(d, url=S.KIT, updated=S.KIT_UPDATED, starter=starter, checks=checks)
    (out / "trial.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    ld = [{"@context": "https://schema.org", "@type": "LearningResource",
           "name": title, "description": desc, "url": S.KIT, "dateModified": S.KIT_UPDATED,
           "author": {"@type": "Person", "name": S.AUTHOR, "url": "https://github.com/" + S.AUTHOR},
           "isAccessibleForFree": True, "learningResourceType": "Exercise", "inLanguage": "en"},
          {"@context": "https://schema.org", "@type": "BreadcrumbList",
           "itemListElement": [{"@type": "ListItem", "position": 1, "name": S.SITE_NAME, "item": S.BASE},
                               {"@type": "ListItem", "position": 2, "name": title, "item": S.KIT}]}]
    head = head_builder(title=title + " kit | AI Snacks", desc=desc, url=S.KIT, ld=ld,
                        updated=S.KIT_UPDATED, ogtitle=title + " kit",
                        ogalt="Two overlapping browser sessions add up to 22 minutes but cover only 20.",
                        icon="%E2%8F%B1", alts=[("text/markdown", "trial.md", "Printable trial"),
                        ("application/json", "trial.json", "Exercise, starter and checks")])
    def items(lines):
        return "\n".join("<li>" + escape(line) + "</li>" for line in lines)

    page = Template((src / "trial.html").read_text(encoding="utf-8"))
    values = dict(head=head, home=S.BASE, feed=S.FEED, bmc=S.BMC, url=S.KIT, feedback=S.FEEDBACK,
                  compare=S.COMPARE, repo=S.REPO, setup=items(d["setup"]), prompt=escape(d["prompt"]),
                  review=items(d["review"]), commands=escape(commands), rows=score_rows(d["fields"]),
                  script=(src / "trial.js").read_text(encoding="utf-8"))
    offline = page.substitute(values, download='<a class="primary" href="' + S.KIT + '">Open live kit</a>')
    pack = BytesIO()
    with ZipFile(pack, "w") as archive:
        for name, content in [("README.md", markdown), ("scorecard.html", offline),
                              ("prompt.txt", d["prompt"] + "\n"), ("check.py", checks),
                              ("claude/usage.py", starter), ("codex/usage.py", starter)]:
            entry = ZipInfo(name, tuple(map(int, S.KIT_UPDATED.split("-"))) + (0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, content.encode("utf-8"))
    (out / "ai-snacks-team-trial.zip").write_bytes(pack.getvalue())
    download = ('<a class="primary" download="ai-snacks-team-trial.zip" '
                'href="data:application/zip;base64,' + b64encode(pack.getvalue()).decode("ascii")
                + '">Download free kit ↓</a>')
    (out / "index.html").write_text(page.substitute(values, download=download), encoding="utf-8")
    return markdown, title, desc
