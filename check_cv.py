#!/usr/bin/env python3
"""Verify that the web pages and two-page CV downloads contain the same record."""
import re
from html import unescape
from pypdf import PdfReader
from build import BASE, SITE, LINKEDIN, GITHUB
from cv_content import CV


def compact(text):
    return "".join(text.split())


for lang, content in CV.items():
    folder = SITE / "contact" / ("cv-" + lang)
    web = unescape(re.sub("<[^>]*>", " ", (folder / "index.html").read_text()))
    pdf = PdfReader(folder / f"Alfred_Rojo_CV_{lang.upper()}.pdf")
    assert len(pdf.pages) == 2
    assert all(abs(float(p.mediabox.width)-595) < 1 and abs(float(p.mediabox.height)-842) < 1
               for p in pdf.pages)
    text = " ".join(page.extract_text() for page in pdf.pages)
    assert not re.search(r"/Users/|file://|yahoo\.com|@|\ufffd", text)
    home = BASE + ("fr/" if lang == "fr" else "")
    wanted = {LINKEDIN, GITHUB, home}
    strings = [content["headline"], content["summary"]]
    for key, heading, entries in content["sections"]:
        strings.append(heading)
        for item in entries:
            strings.extend(v for v in item.values() if isinstance(v, str))
            strings.extend(item.get("bullets", []))
            for name, slug in item.get("links", []):
                strings.append(name)
                wanted.add(slug if slug.startswith("https:") else home + "projects/" + slug + "/")
    actual = {a.get_object()["/A"]["/URI"] for p in pdf.pages for a in p.get("/Annots", [])}
    assert actual == wanted, actual ^ wanted
    for source in [web, text]:
        body = compact(source)
        for s in strings:
            assert compact(s) in body, (lang, s)
    print(lang, len(strings), "matching fields;", len(wanted), "distinct PDF links; 2 A4 pages.")
