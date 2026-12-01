#!/usr/bin/env python3
"""Rebuild the public CV downloads from the same safe content as the HTML CV."""
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
from xml.sax.saxutils import escape
from build import CV, SITE, LINKEDIN, GITHUB

navy, teal, gray = "#172326", "#186654", "#364c49"


def style(name, size, leading, color, bold=False, after=0):
    return ParagraphStyle(name, fontName="Helvetica-Bold" if bold else "Helvetica", fontSize=size,
                          leading=leading, textColor=colors.HexColor(color), spaceAfter=after)


tag = style("tag", 9, 13, teal, True, 6)
name = style("name", 33, 37, navy, True, 4)
sub = style("sub", 12, 16, gray, False, 8)
body = style("body", 10.5, 15, gray, False, 12)
role = style("role", 11.5, 15, navy, True, 3)
section = style("section", 15, 20, teal, True, 8)

for lang, (title, focus, h1, jobs, h2, schools, h3, skills, _) in CV.items():
    dest = SITE / "contact" / ("cv-"+lang) / f"Alfred_Rojo_CV_{lang.upper()}.pdf"
    d = SimpleDocTemplate(str(dest), pagesize=A4, topMargin=42, leftMargin=48, rightMargin=48,
                          bottomMargin=42, title=f"Alfred Rojo - {title}", author="Alfred Rojo",
                          subject=focus, pageCompression=1, invariant=True, lang=lang)
    doc = [Paragraph(title.upper(), tag), Paragraph("Alfred Rojo", name), Paragraph(escape(focus), sub),
           Paragraph(f'Besançon, France  ·  <a href="{LINKEDIN}" color="{teal}">LinkedIn</a>  ·  <a href="{GITHUB}" color="{teal}">GitHub</a>', body),
           HRFlowable(width="100%", color=colors.HexColor("#abc3bc")), Spacer(1,18)]
    for header, entries in [(h1, jobs), (h2, schools)]:
        doc.append(Paragraph(escape(header), section))
        for heading, text in entries:
            doc += [Paragraph(escape(heading),role), Paragraph(escape(text),body)]
        doc.append(Spacer(1,9))
    doc += [Paragraph(escape(h3),section), Paragraph(escape(skills),body)]
    d.build(doc)
