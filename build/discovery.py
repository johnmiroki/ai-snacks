"""Navigation and update feed for readers arriving on individual references."""
from html import escape
from xml.etree import ElementTree as ET

import siteconf as S


RELATED = {
    S.CHEATSHEET: (S.SKILLS, "See the built-in prompts"),
    S.SKILLS: (S.PSTACK, "Explore pstack skills"),
    S.CODEX: (S.COMPARE, "Find the Claude Code equivalent"),
    S.COMPARE: (S.MEMORY, "Compare memory storage"),
    S.MEMORY: (S.COMPARE + "#pair-compact", "Compare context commands"),
    S.PSTACK: (S.SKILLS, "Compare built-in Claude skills"),
}

NAV_STYLE = """
  .snack-links {display:flex; flex-wrap:wrap; gap:8px 20px; margin-top:20px; font-size:14px}
  .snack-links a {color:var(--accent); text-decoration:underline; text-underline-offset:3px}
  .snack-links a:first-child {font-weight:600}
  .snack-links a:hover {text-decoration-thickness:2px}
"""


def nav(url):
    other, label = RELATED[url]
    links = [(S.KIT, "Run the Claude Code vs Codex trial"), (other, label), (S.FEED, "Follow updates")]
    return '<nav class="snack-links" aria-label="Related guides">' + "\n".join(
        f'<a href="{escape(href.replace(S.BASE, "../"))}">{escape(text)}</a>'
        for href, text in links) + '</nav>'


def byline():
    return (f'<nav class="snack-links" aria-label="About AI Snacks">'
            f'<a href="{S.REPO}">How John built this</a>'
            f'<a href="{S.FEEDBACK}">Suggest a test on GitHub (public)</a>'
            f'<a href="{S.FEED}">Subscribe via Atom</a></nav>')


def reference(page, url):
    for anchor in ("</style>", "</header>", "</footer>"):
        if page.count(anchor) != 1:
            raise ValueError(f"Ambiguous navigation anchor {anchor} on {url}")
    return (page.replace("</style>", NAV_STYLE + "</style>")
            .replace("</header>", nav(url) + "\n  </header>")
            .replace("</footer>", byline() + "\n  </footer>"))


def write_feed(root, pages, kit_title, kit_desc):
    articles = {
        S.KIT: (kit_title, kit_desc),
        S.PSTACK: ("pstack skill map and playbooks",
                   "Choose a workflow from 60 skills, 22 playbooks and three Benny skills. Each workflow skill has an "
                   "example prompt to copy. Check each against its pinned source."),
        S.MEMORY: (S.MEM_TITLE, S.MEM_DESC),
        S.COMPARE: (S.CMP_TITLE, S.CMP_DESC),
        S.CODEX: (S.CX_TITLE, S.CX_DESC),
        S.SKILLS: (S.SK_TITLE, S.SK_DESC),
        S.CHEATSHEET: (S.CS_TITLE, S.CS_DESC),
    }
    dates = {url: date for url, _, date in pages if url != S.BASE}
    if articles.keys() != dates.keys():
        raise ValueError("Feed and sitemap disagree on the article list")
    feed = ET.Element("feed", xmlns="http://www.w3.org/2005/Atom")
    add = ET.SubElement
    add(feed, "title").text = S.SITE_NAME
    add(feed, "id").text = S.BASE
    add(feed, "updated").text = S.SITE_UPDATED + "T00:00:00Z"
    add(feed, "link", rel="self", href=S.FEED, type="application/atom+xml")
    add(feed, "link", rel="alternate", href=S.BASE)
    add(add(feed, "author"), "name").text = S.AUTHOR
    for url in sorted(articles, key=dates.get, reverse=True):
        item = add(feed, "entry")
        add(item, "title").text, add(item, "summary").text = articles[url]
        add(item, "link", rel="alternate", href=url)
        add(item, "id").text = url
        add(item, "updated").text = dates[url] + "T00:00:00Z"
    ET.indent(feed)
    ET.ElementTree(feed).write(root / "feed.xml", encoding="utf-8", xml_declaration=True)
