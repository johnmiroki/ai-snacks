"""Smoke tests for the generated static site. Run after build.py."""
import base64
from html.parser import HTMLParser
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import urljoin
from xml.etree import ElementTree as ET
import zipfile

import siteconf as S

ROOT = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links = []
        self.anchors = set()
        self.meta = {}
        self.examples = {}
        self.card = self.reading = None
        self.feed((ROOT / path).read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            self.anchors.add(a['id'])
        if tag == 'article':
            self.card = a['id']
        if tag == 'pre':
            self.reading = self.examples.setdefault(self.card, [])
            self.reading.append('')
        if tag == 'a' and 'href' in a:
            self.links.append(a['href'])
        if tag == 'link':
            self.meta[a.get('type') if a.get('rel') == 'alternate' else a.get('rel')] = a.get('href')
        if tag == 'meta' and 'property' in a:
            self.meta[a['property']] = a['content']
        if tag == 'script' and a.get('src'):
            raise ValueError("External script on a self-contained page")

    def handle_endtag(self, tag):
        if tag == 'pre':
            self.reading = None

    def handle_data(self, data):
        if self.reading is not None:
            self.reading[-1] += data


class SiteTest(unittest.TestCase):
    def test_discovery(self):
        feed = ET.parse(ROOT / "feed.xml")
        site = ET.parse(ROOT / "sitemap.xml")
        entries = [e.text for e in feed.findall("{*}entry/{*}id")]
        urls = [e.text for e in site.findall("{*}url/{*}loc")]
        self.assertEqual(len(entries), len(set(entries)))
        self.assertEqual(set(entries), set(urls) - {S.BASE})
        pages = {url: Page(url.removeprefix(S.BASE) + 'index.html') for url in urls}
        for url, page in pages.items():
            self.assertEqual(page.meta["canonical"], url)
            self.assertEqual(urljoin(url, page.meta["application/atom+xml"]), S.FEED)
            self.assertEqual(page.meta["og:image"], url + "og.png")
            self.assertIn(S.FEEDBACK, page.links)
            self.assertIn(S.BMC, page.links)
            if url != S.KIT:
                self.assertIn(S.KIT, (urljoin(url, href) for href in page.links))
            for href in page.links:
                if href.startswith(('data:', 'mailto:')):
                    continue
                dest, _, anchor = urljoin(url, href).partition('#')
                if dest.startswith(S.BASE) and dest != url:
                    if dest.endswith('/'):
                        self.assertIn(dest, pages)
                        if anchor:
                            self.assertIn(anchor, pages[dest].anchors)
                    else:
                        self.assertTrue((ROOT / dest.removeprefix(S.BASE)).is_file(), dest)

    def test_pstack_examples(self):
        page = Page("pstack/index.html")
        data = json.loads((ROOT / "pstack/skills.json").read_text(encoding="utf-8"))
        items = [(g["kind"], i) for g in data["groups"] for i in g["items"]]
        self.assertLessEqual({i["name"] for _, i in items}, page.anchors)
        self.assertEqual({i["name"]: [x["prompt"] for x in i["examples"]] for k, i in items if k == "Skill"}, page.examples)

    def test_pstack_coffee_button(self):
        head, body = (ROOT / "pstack/index.html").read_text(encoding="utf-8").split("</head>")
        button = (f'<a class="coffee" href="{S.BMC}" target="_blank" rel="noopener noreferrer">'
                  '<span class="cup" aria-hidden="true">&#9749;</span>Buy me a coffee</a>')
        self.assertEqual(head.count(".coffee{"), 1)
        self.assertEqual(body.split("</header>")[0].count(button), 1)
        self.assertEqual(body.split("<footer>")[1].count(button), 1)
        self.assertEqual(Page("pstack/index.html").links.count(S.BMC), 2)

    def test_offline_kit(self):
        page = Page("team-kit/index.html")
        data = json.loads((ROOT / "team-kit/trial.json").read_text(encoding="utf-8"))
        encoded, = [link.split(',', 1)[1] for link in page.links if link.startswith('data:application/zip;base64,')]
        direct = "ai-snacks-team-trial.zip"
        self.assertIn(S.KIT + direct, page.links)
        blob = base64.b64decode(encoded, validate=True)
        self.assertEqual(blob, (ROOT / "team-kit" / direct).read_bytes())
        with zipfile.ZipFile(io.BytesIO(blob)) as z, tempfile.TemporaryDirectory() as tmp:
            self.assertIsNone(z.testzip())
            self.assertCountEqual(z.namelist(), ['claude/usage.py', 'codex/usage.py', 'prompt.txt',
                                                  'README.md', 'check.py', 'scorecard.html'])
            self.assertIn(S.KIT.encode(), z.read('scorecard.html'))
            self.assertNotIn(b'data:application/zip', z.read('scorecard.html'))
            self.assertEqual(z.read('prompt.txt').decode().strip(), data['prompt'])
            self.assertEqual(z.read('check.py').decode(), data['checks'])
            z.extractall(tmp)
            for folder in ('claude', 'codex'):
                starter = Path(tmp) / folder / 'usage.py'
                self.assertEqual(starter.read_text(encoding="utf-8"), data['starter'])
                for score, solution in [
                    (4, data['starter']),
                    (8, 'def billable_minutes(sessions):\n    return len({i for a,b in sessions for i in range(a,b)})\n'),
                    (3, 'def billable_minutes(sessions):\n    sessions.sort()\n    return len({i for a,b in sessions for i in range(a,b)})\n'),
                ]:
                    starter.write_text(solution, encoding="utf-8")
                    proc = subprocess.run([sys.executable, "-B", "check.py", folder], cwd=tmp,
                                          text=True, capture_output=True, timeout=5)
                    if 'sort()' in solution:
                        self.assertIn('changed the input', proc.stdout)
                    self.assertIn(f'{folder} scored {score}/8', proc.stdout)
                    self.assertEqual(proc.returncode, 0 if score == 8 else 1)


if __name__ == '__main__':
    unittest.main()
