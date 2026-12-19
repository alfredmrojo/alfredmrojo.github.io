#!/usr/bin/env python3
"""Typeset the same bilingual CV as the HTML, with one reading column per page."""
from pathlib import Path
from sys import argv
from xml.sax.saxutils import escape

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase.pdfmetrics import stringWidth, registerFont, registerFontFamily
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph

from build import BASE, SITE, GITHUB, LINKEDIN
from cv_content import CV

NAVY, BLUE, GRAY, RULE = "#10213b", "#124ebe", "#34485f", "#c3d0e0"
WIDTH, HEIGHT = A4
MARGIN = 37
SPAN = WIDTH - 2 * MARGIN
REG, BOLD = "LiberationSans", "LiberationSans-Bold"


def use_fonts(folder):
    registerFont(TTFont(REG, str(folder / "LiberationSans-Regular.ttf")))
    registerFont(TTFont(BOLD, str(folder / "LiberationSans-Bold.ttf")))
    registerFontFamily(REG, normal=REG, bold=BOLD)


def link(label, url):
    return f'<a color="{BLUE}" href="{escape(url)}">{escape(label)}</a>'


def render(lang, data):
    site = BASE + ("fr/" if lang == "fr" else "")
    target = SITE / "contact" / f"cv-{lang}" / f"Alfred_Rojo_CV_{lang.upper()}.pdf"
    pdf = Canvas(str(target), pagesize=A4, invariant=1, lang=lang)
    pdf.setTitle("Alfred Rojo | " + data["headline"])
    pdf.setAuthor("Alfred Rojo")
    pdf.setSubject(data["summary"])

    def line(y, width=0.65):
        pdf.setStrokeColor(HexColor(RULE))
        pdf.setLineWidth(width)
        pdf.line(MARGIN, y, WIDTH-MARGIN, y)

    def at(text, size, pos, color=NAVY, font=REG, right=False):
        pdf.setFillColor(HexColor(color))
        pdf.setFont(font, size)
        if right:
            pdf.drawRightString(WIDTH-MARGIN, pos, text)
        else:
            pdf.drawString(MARGIN, pos, text)

    def paragraph(markup, size=10.4, leading=13.5, color=GRAY, bold=False, bullet=False):
        nonlocal y
        fmt = ParagraphStyle("cv", fontName=BOLD if bold else REG, fontSize=size,
                             leading=leading, textColor=HexColor(color), splitLongWords=False)
        content = Paragraph(markup, fmt)
        inset = 12 if bullet else 0
        _, h = content.wrap(SPAN-inset, HEIGHT)
        if bullet:
            pdf.setFillColor(HexColor(BLUE))
            pdf.circle(MARGIN+3, y-size*0.68, 1.65, fill=1, stroke=0)
        y -= h
        content.drawOn(pdf, MARGIN+inset, y)

    split = next(i for i, (key, _, _) in enumerate(data["sections"]) if key == "projects")
    for n, sections in enumerate((data["sections"][:split], data["sections"][split:]), 1):
        y = HEIGHT - 30
        if n == 1:
            paragraph("Alfred Rojo", 28, 31, NAVY, True)
            y -= 3
            paragraph(escape(data["headline"]), 15, 19, BLUE, True)
            y -= 5
            contact = [link("linkedin.com/in/alfredmrojo", LINKEDIN),
                       link("github.com/alfredmrojo", GITHUB), link(site[8:].rstrip("/"), site)]
            paragraph("Besançon, France  ·  " + "  ·  ".join(contact), 10, 13)
            y -= 11
            paragraph(escape(data["summary"]), 10.7, 14.1, NAVY)
        else:
            at("Alfred Rojo", 18, y-16, NAVY, BOLD)
            at("Besançon, France", 10.4, y-14, GRAY, right=True)
            y -= 20

        for key, heading, entries in sections:
            y -= 14
            line(y)
            y -= 7
            paragraph(escape(heading), 14.7, 17, BLUE, True)
            for i, entry in enumerate(entries):
                y -= (8 if i else 6) if "title" in entry else 4
                if "title" in entry:
                    title, date = entry["title"], entry["date"]
                    assert stringWidth(title, BOLD, 11.5) + stringWidth(date, BOLD, 10) + 12 <= SPAN, title
                    at(title, 11.5, y-10, NAVY, BOLD)
                    at(date, 10, y-10, GRAY, BOLD, right=True)
                    y -= 15
                if "place" in entry:
                    paragraph(escape(entry["place"]), 10, 12.5)
                    y -= 2
                links = []
                for label, path in entry.get("links", []):
                    url = path if path.startswith("https:") else site + "projects/" + path + "/"
                    links.append(link(label, url))
                if "text" in entry:
                    colon = " :" if lang == "fr" else ":"
                    lead = f'<b>{escape(entry["label"])}{colon}</b> ' if "label" in entry else ""
                    paragraph(lead + escape(entry["text"]))
                for item in entry.get("bullets", []):
                    y -= 3.3
                    paragraph(escape(item), bullet=True)
                if links:
                    y -= 3
                    paragraph("   ·   ".join(links), 10, 12.5, BLUE, True)
        print(lang, n, "points above footer:", round(y-43, 1))
        assert y > 43, f"CV overflows on page {n} ({lang})"
        line(38)
        y = 32
        paragraph("Alfred Rojo  ·  " + link(site[8:].rstrip("/"), site), 9.4, 12)
        at(f"{n} / 2", 9.4, 23, GRAY, right=True)
        pdf.showPage()
    pdf.save()


if __name__ == "__main__":
    use_fonts(Path(argv[1]) if len(argv) > 1 else Path("/usr/share/fonts/truetype/liberation2"))
    for language, content in CV.items():
        render(language, content)
