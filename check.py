#!/usr/bin/env python3
"""Verify generated page structure, category totals, and local navigation."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
from xml.etree import ElementTree
import json
import re

root = Path(__file__).resolve().parent
site = root / "docs"
projects = json.loads((root / "projects.json").read_text())


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.refs, self.h1, self.lang = set(), [], 0, None

    def handle_starttag(self, name, attributes):
        a = dict(attributes)
        if a.get("id"):
            assert a["id"] not in self.ids
            self.ids.add(a["id"])
        if name == "h1":
            self.h1 += 1
        if name == "html":
            self.lang = a.get("lang")
        if name == "img":
            assert "alt" in a
        for key in ("href", "src", "poster"):
            if a.get(key):
                self.refs.append(a[key])


pages = {}
for file in sorted(site.rglob("*.html")):
    content = file.read_text()
    assert not re.search(r"/Users/|file://|yahoo\.com|PLACEHOLDER|RED-ASE", content), file
    p = Page()
    p.feed(content)
    assert p.h1 == 1 and p.lang in {"en", "fr"} and "main" in p.ids, file
    pages[file] = p

assert len({p["id"] for p in projects}) == len(projects)
assert sorted(p["feature"] for p in projects if p.get("feature")) == [1, 2, 3, 4]
assert len(pages) == 2 * (len(projects) + 5)
for lang in ["en","fr"]:
    directory = site / ("fr" if lang == "fr" else "")
    index = (directory / "projects/index.html").read_text()
    assert index.count('class="card"') == 15
    for project in projects:
        path = directory / "projects" / project["id"] / "index.html"
        assert pages[path].lang == lang
        assert ('content="noindex"' in path.read_text()) == (f'projects/{project["id"]}/' not in index)
local = 0
for source,p in pages.items():
    for ref in p.refs:
        u = urlsplit(ref)
        if u.scheme or u.netloc:
            assert u.scheme == "https", ref
            continue
        dest = (source.parent / unquote(u.path)).resolve() if u.path else source
        if dest.is_dir():
            dest /= "index.html"
        assert dest.is_relative_to(site) and dest.is_file(), (source, ref)
        if u.fragment:
            assert unquote(u.fragment) in pages[dest].ids, (source, ref)
        local += 1

for f in site.rglob("*.svg"):
    ElementTree.parse(f)
for f in site.rglob("*"):
    assert not f.is_symlink()
    if f.is_file():
        assert f.suffix in {".html",".svg",".js",".css"} or f.name == ".nojekyll" or f.relative_to(site).as_posix() in {
            "assets/grasp.webp","assets/grasp.mp4","assets/portrait.webp","assets/ned2.webp","assets/wrist.webp",
            "contact/cv-en/Alfred_Rojo_CV_EN.pdf", "contact/cv-fr/Alfred_Rojo_CV_FR.pdf"}, f
print(f"{len(projects)} projects; {len(pages)} HTML pages; {local} local links/assets verified.")
