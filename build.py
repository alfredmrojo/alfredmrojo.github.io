#!/usr/bin/env python3
"""Rebuild the checked-in static pages with Python 3 (no dependencies)."""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE = ROOT / "docs"
PROJECTS = json.loads((ROOT / "projects.json").read_text())
CATEGORIES = list(dict.fromkeys(p["category"] for p in PROJECTS))
LINKEDIN = "https://www.linkedin.com/in/alfredmrojo/"
GITHUB = "https://github.com/alfredmrojo"
e = html.escape


def save(path, data):
    dest = SITE / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(data + "\n", encoding="utf-8")


def page(title, description, body, tab="", prefix="", language="en"):
    links = [("Home", ""), ("Projects", "projects/"), ("Experience & awards", "experience/"), ("CV / Contact", "contact/")]
    items = "".join(f'<a href="{prefix}{url or "index.html"}"' + (' aria-current="page"' if tab == name else "") + f'>{e(name)}</a>' for name, url in links)
    return f"""<!doctype html>
<html lang="{language}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} | Alfred Rojo</title><meta name="description" content="{e(description)}">
<meta property="og:title" content="{e(title)} | Alfred Rojo"><meta property="og:description" content="{e(description)}">
<link rel="icon" href="{prefix}assets/mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="{prefix}assets/site.css"><script defer src="{prefix}assets/site.js"></script></head>
<body><a class="skip" href="#main">Skip to content</a>
<header class="top wrap"><a class="wordmark" href="{prefix}index.html"><img src="{prefix}assets/mark.svg" width="32" height="32" alt=""> <span>Alfred Rojo</span></a>
<nav aria-label="Main navigation">{items}</nav></header>
<main id="main" class="wrap">{body}</main>
<footer class="wrap footer"><div><strong>Alfred Rojo</strong><br>Besançon, France</div>
<div><a href="{LINKEDIN}">LinkedIn</a><a href="{GITHUB}">GitHub</a></div></footer>
</body></html>"""


DIAGRAMS = {
    "safeguard": ("Camera view of a machine access zone, with separately drawn equipment and personnel cues.", "Illustration: two visual cues relate to the same equipment area. This is not a factory image or a wiring diagram."),
    "depth": ("RGB mask and paired depth reference branching into a distance comparison.", "Method schematic: compare the object region in the RGB estimate and the reference at the same camera viewpoint."),
    "monitor": ("Three sample machines feed a common event view, which shows timestamped examples.", "Illustration with fictional identifiers and events. It represents the workflow, not the factory’s internal interface."),
    "pens": ("Three crossing pens are drawn with separate green, coral and blue outlines.", "Illustration: each object needs its own outline even where the objects overlap. No model result is shown."),
    "mount": ("An earlier cross-section shows a blockage; the revised screw passage goes all the way through.", "Illustrative section, not to scale: the final cut clears the complete screw passage without changing the seating face."),
    "travel": ("A fictional itinerary distinguishes observed dates from an inferred interval.", "Fictional travel data. Solid marks represent observations; the dashed line represents an inferred part of the trip."),
    "intake": ("A meal description is followed by a nutrition estimate and an edit step.", "Illustration, not an app screenshot. An estimate remains editable before saving."),
}


def picture(p, prefix="", caption=False):
    k = p.get("kind")
    if not k:
        return ""
    alt, cap = DIAGRAMS[k]
    return f'<figure class="art"><img src="{prefix}assets/{k}.svg" alt="{e(alt)}" width="640" height="360"' + ('' if caption else ' loading="lazy"') + '>' + (f"<figcaption>{e(cap)}</figcaption>" if caption else "") + "</figure>"


def card(p, prefix="", featured=False):
    label = e(p["context"])
    return f"""<article class="card{' featured' if featured else ''}" data-category="{e(p['category'])}">
{picture(p, prefix) if featured else ''}<div class="card-inner"><p class="eyebrow">{label}</p>
<h3><a href="{prefix}projects/{p['id']}/">{e(p['title'])}</a></h3><p>{e(p['short'])}</p>
<span class="status">{e(p['status'])}</span></div></article>"""


featured = sorted((p for p in PROJECTS if p.get("feature")), key=lambda p:p["feature"])
home = f"""<section class="hero"><div>
<p class="eyebrow"><span class="signal"></span> Engineering portfolio · Besançon, France</p>
<h1>From factory<br class="wide"> floors to<br class="wide"> <em>robot arms.</em></h1>
<p class="lede">I’m Alfred Rojo. I spent three years building software for semiconductor equipment in Taiwan; now I work on robotic perception and mechatronics in France.</p>
<div class="actions"><a class="button primary" href="projects/">Explore projects</a><a class="button" href="experience/">Experience &amp; awards</a></div>
</div><figure class="hero-art"><img src="assets/hero.svg" width="640" height="550" alt="An engineering illustration connecting a wafer, a robot arm and an image of a target."><figcaption>Equipment signals · Camera measurements · Robot motion</figcaption></figure></section>
<section class="section"><div class="section-head"><div><p class="eyebrow">Selected work</p><h2>Four engineering stories</h2></div><a href="projects/">Browse the full index</a></div>
<div class="featured-grid">{''.join(card(p,featured=True) for p in featured)}</div></section>
<section class="browse section"><div><p class="eyebrow">Project index</p><h2>Explore by field</h2></div><div class="browse-links">
{''.join(f'<a href="projects/#{p.split()[0].lower()}">{e(p)} <span>{sum(x["category"] == p for x in PROJECTS)}</span></a>' for p in CATEGORIES)}
</div></section>"""
save("index.html", page("Engineering portfolio", "Industrial automation, computer vision, robotics and mechatronics projects by Alfred Rojo.", home, "Home"))

index = f"""<section class="intro"><p class="eyebrow">Selected and supporting work</p><h1>Project index</h1>
<p class="lede">Explore manufacturing tools, robotic perception, physical experiments and software I’ve built independently.</p></section>
<div class="filters" hidden role="group" aria-label="Filter projects"><button type="button" data-filter="all" aria-pressed="true">All {len(PROJECTS)}</button>
{''.join(f'<button type="button" data-filter="{e(c)}" aria-pressed="false">{e(c)}</button>' for c in CATEGORIES)}</div>
<p class="sr" id="filter-status" aria-live="polite"></p>
{''.join(f'<section class="category section" id="{c.split()[0].lower()}" data-group="{e(c)}"><h2>{e(c)}</h2><div class="index-grid">' + ''.join(card(p, "../") for p in PROJECTS if p["category"] == c) + '</div></section>' for c in CATEGORIES)}"""
save("projects/index.html", page("Project index", "Browse Alfred Rojo’s projects by engineering field.", index, "Projects", "../"))

for p in PROJECTS:
    related = [q for q in PROJECTS if q["id"] != p["id"] and q["category"] == p["category"]]
    if p["id"] == "overlapping-object-detection":
        related.insert(0, next(x for x in PROJECTS if x["id"] == "wrist-camera-mount"))
    body = f"""<article class="case"><header class="intro"><a class="back" href="../">All projects</a>
<p class="eyebrow">{e(p["context"])}</p><h1>{e(p["title"])}</h1><p class="lede">{e(p["short"])}</p>
<span class="status">{e(p["status"])}</span></header>
{picture(p, "../../", True)}<div class="narrative">
{''.join(f'<section><h2>{e(h)}</h2><p>{e(t)}</p></section>' for h,t in p["story"])}
</div><aside class="section"><p class="eyebrow">Related work</p><ul class="related">{''.join(f'<li><a href="../{q["id"]}/">{e(q["title"])}</a></li>' for q in related[:3])}</ul></aside></article>"""
    save(f"projects/{p['id']}/index.html", page(p["title"], p["short"], body, "Projects", "../../"))

experience = """<section class="intro"><p class="eyebrow">Where I’ve worked and studied</p><h1>Experience &amp; awards</h1>
<p class="lede">Three years of semiconductor equipment engineering, followed by research and graduate work in robotics and perception.</p></section>
<div class="timeline">
<section><p class="eyebrow">2025–present · Besançon, France</p><h2>Université Marie et Louis Pasteur</h2>
<p>Master Automatique et Robotique, parcours ARMAC. My project work covers robotic vision, mechatronics, control and experimental validation.</p></section>
<section><p class="eyebrow">2026 · Besançon, France</p><h2>FEMTO-ST Institute</h2>
<p>Research internship in robotic perception. In a two-person project, I worked on <a href="../projects/monocular-robot-depth/">evaluating a single RGB camera for eye-in-hand perception</a>.</p></section>
<section><p class="eyebrow">2022–2025 · Kaohsiung, Taiwan</p><h2>Advanced Semiconductor Engineering (ASE)</h2>
<p>Equipment engineering with a focus on manufacturing software. I built vision and automation tools that helped engineers check equipment, investigate anomalies and handle recurring work. I also supported onboarding and technical training for incoming international engineers.</p>
<ul><li><strong>2024 Outstanding Equipment Engineer in Safety.</strong> Recognized for <a href="../projects/machine-vision-safeguard/">equipment and personnel-risk detection</a>.</li>
<li><strong>Q4 2023 Outstanding Engineer Award.</strong> ASE Bumping Department; recognized for <a href="../projects/wafer-retraction/">wafer-retraction detection work</a>.</li></ul></section>
<section><p class="eyebrow">2018–2022 · Kaohsiung, Taiwan</p><h2>I-Shou University</h2>
<p>Bachelor of Engineering in Intelligent Systems and Automation Engineering. I coordinated TEDxIShouUniversity in 2021 and served as president of the International Student Union executive board in 2020.</p></section></div>"""
save("experience/index.html", page("Experience & awards", "Alfred Rojo’s industry, research and education experience.", experience, "Experience & awards", "../"))

contact = f"""<section class="intro"><p class="eyebrow">CV / Contact</p><h1>Let’s talk engineering.</h1>
<p class="lede">I’m based in Besançon, France. For an engineering opportunity or to discuss a project, you can reach me on LinkedIn.</p>
<div class="actions"><a class="button primary" href="{LINKEDIN}">Connect on LinkedIn</a><a class="button" href="{GITHUB}">GitHub profile</a></div></section>
<section class="section"><h2>Public CVs</h2><p>Short versions for browsing or printing. No private contact details.</p>
<div class="actions"><a class="button" href="cv-en/">English CV</a><a class="button" href="cv-fr/" lang="fr">CV en français</a></div></section>"""
save("contact/index.html", page("CV / Contact", "Public CVs and contact links for Alfred Rojo.", contact, "CV / Contact", "../"))

CV = {
"en": ("Public CV","Industrial automation · Computer vision · Robotics","Experience",[
("FEMTO-ST · Research intern, robotic perception · 2026","Worked on eye-in-hand calibration and comparison of monocular depth against a RealSense reference for a robot arm."),
("ASE · Equipment Engineer, manufacturing software · 2022–2025","Developed software for equipment monitoring, reporting, wafer inspection and engineering workflows. Received ASE’s 2024 Outstanding Equipment Engineer in Safety award and the Bumping Department’s Q4 2023 Outstanding Engineer Award.")],
"Education",[("Université Marie et Louis Pasteur · Master Automatique et Robotique, ARMAC · 2025–present","Robotics, computer vision and mechatronics."),("I-Shou University · BEng, Intelligent Systems and Automation Engineering · 2018–2022","Kaohsiung, Taiwan.")],"Technical focus","Python, OpenCV, PyTorch, SQL, equipment data integration, robot-camera calibration and experimental validation.","Print / save as PDF"),
"fr": ("CV public","Automatisation industrielle · Vision par ordinateur · Robotique","Expérience",[
("FEMTO-ST · Stagiaire en perception robotique · 2026","Travaux de calibration caméra-robot et de comparaison d’estimations de profondeur monoculaire à des mesures RealSense."),
("ASE · Ingénieur équipements, logiciels industriels · 2022–2025","Développement d’outils de surveillance des équipements, de reporting et d’inspection visuelle de wafers. Récompensé par ASE pour ses travaux de sécurité en 2024 et par le département Bumping au quatrième trimestre 2023.")],
"Formation",[("Université Marie et Louis Pasteur · Master Automatique et Robotique, parcours ARMAC · depuis 2025","Robotique, vision par ordinateur et mécatronique."),("I-Shou University · Diplôme d’ingénierie en systèmes intelligents et automatisation · 2018–2022","Kaohsiung, Taïwan.")],"Compétences techniques","Python, OpenCV, PyTorch, SQL, intégration de données d’équipements, calibration caméra-robot et validation expérimentale.","Imprimer / enregistrer en PDF"),
}
for lang, (title, focus, h1, jobs, h2, schools, h3, skills, action) in CV.items():
    sections = "".join(f"<section><h2>{e(h)}</h2>" + "".join(f"<h3>{e(t)}</h3><p>{e(d)}</p>" for t,d in entries) + "</section>" for h, entries in [(h1,jobs),(h2,schools)])
    dl = "Download PDF" if lang == "en" else "Télécharger le PDF"
    cv = f'<article class="cv"><header class="intro"><p class="eyebrow">{e(title)}</p><h1>Alfred Rojo</h1><p class="lede">{e(focus)}</p><a href="{LINKEDIN}">LinkedIn</a> · <a href="{GITHUB}">GitHub</a><div class="actions"><a class="button primary" href="Alfred_Rojo_CV_{lang.upper()}.pdf" download>{dl}</a><button type="button" class="button print" hidden>{e(action)}</button></div></header>{sections}<section><h2>{e(h3)}</h2><p>{e(skills)}</p></section></article>'
    save(f"contact/cv-{lang}/index.html",page(title,focus,cv,"CV / Contact","../../",lang))
