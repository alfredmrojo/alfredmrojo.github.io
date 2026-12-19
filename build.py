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
<div><a href="{prefix}contact/">CV / Contact</a><a href="{LINKEDIN}">LinkedIn</a><a href="{GITHUB}">GitHub</a></div></footer>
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
    if k:
        alt, cap = DIAGRAMS[k]
    else:
        k = p["id"]
        alt, cap = p["short"], "Concept sketch · " + p["skills"]
    return f'<figure class="art"><img src="{prefix}assets/{k}.svg" alt="{e(alt)}" width="640" height="360"' + ('' if caption else ' loading="lazy"') + '>' + (f"<figcaption>{e(cap)}</figcaption>" if caption else "") + "</figure>"


def card(p, prefix="", featured=False):
    label = e(p["context"])
    return f"""<article class="card{' featured' if featured else ''}" data-category="{e(p['category'])}">
{picture(p, prefix)}<div class="card-inner"><p class="eyebrow">{label}</p>
<h3><a href="{prefix}projects/{p['id']}/">{e(p['title'])}</a></h3><p>{e(p['short'])}</p>
<span class="skills">{e(p['skills'])}</span></div></article>"""


featured = sorted((p for p in PROJECTS if p.get("feature")), key=lambda p:p["feature"])
fields = {
    "Industrial automation": "Machine vision, reporting and equipment software",
    "Robotics & vision": "Depth sensing, object recognition and motion",
    "Mechatronics & experiments": "CAD, actuators and bench tests",
    "Independent software": "Offline and on-device iOS applications",
}
def field_link(c):
    count = sum(p["category"] == c for p in PROJECTS)
    return f'<a href="projects/#{c.split()[0].lower()}"><small>{count:02} projects ↗</small><strong>{e(c)}</strong>{e(fields[c])}</a>'

home = f"""<section class="hero"><div>
<p class="eyebrow"><span class="signal"></span> Besançon, France</p>
<h1>Alfred Rojo</h1>
<h2>Industrial automation<br> &amp; <em>robotic vision</em></h2>
<p class="lede">I spent three years at ASE in Taiwan building software to monitor semiconductor equipment and spot problems on the factory floor. Now I study how robots see and handle objects as a second-year master’s student in Automation and Robotics in France.</p>
<div class="actions"><a class="button primary" href="projects/">Explore {len(PROJECTS)} projects →</a><a class="button" href="contact/">CV &amp; contact</a></div>
</div><figure class="hero-art"><img src="assets/hero.svg" width="640" height="550" alt="A wafer, a robot arm and its camera target."></figure></section>
<section class="fields" aria-label="Browse by field">{''.join(field_link(c) for c in CATEGORIES)}</section>
<section class="section"><div class="section-head"><div><p class="eyebrow">ASE · FEMTO-ST · Master’s projects</p><h2>Selected work</h2></div><a href="projects/">All projects →</a></div>
<div class="featured-grid">{''.join(card(p,featured=True) for p in featured)}</div></section>
<section class="section background"><div><p class="eyebrow">Taiwan → France</p><h2>Engineering background</h2>
<a href="experience/">Experience, education &amp; awards →</a></div>
<div><p><strong>2025–present · Besançon</strong><br>Master’s in Automation and Robotics at Université Marie et Louis Pasteur. At FEMTO-ST, I worked on calibrating a robot’s wrist camera and testing its distance estimates.</p>
<p><strong>2022–2025 · Kaohsiung</strong><br>Equipment Engineer at ASE. My work on wafer handling and personnel safety earned engineering awards in 2023 and 2024.</p>
<p><strong>2018–2022 · Kaohsiung</strong><br>BEng in Intelligent Systems and Automation Engineering at I-Shou University.</p></div></section>"""
save("index.html", page("Engineering portfolio", "Industrial automation, computer vision, robotics and mechatronics projects by Alfred Rojo.", home, "Home"))

index = f"""<section class="intro"><p class="eyebrow">Engineering portfolio</p><h1>Projects</h1>
<p class="lede">Browse by field or search for a tool, technique or organisation.</p></section>
<div class="finder" hidden><label for="query" class="sr">Search projects</label><input type="search" id="query" placeholder="Try MATLAB, ASE or camera">
<div class="filters" role="group" aria-label="Filter projects"><button type="button" data-filter="all" aria-pressed="true">All {len(PROJECTS)}</button>
{''.join(f'<button type="button" data-filter="{e(c)}" aria-pressed="false">{e(c)}</button>' for c in CATEGORIES)}</div>
<p id="filter-status" aria-live="polite"></p></div>
{''.join(f'<section class="category section" id="{c.split()[0].lower()}" data-group="{e(c)}"><h2>{e(c)}</h2><div class="index-grid">' + ''.join(card(p, "../") for p in PROJECTS if p["category"] == c) + '</div></section>' for c in CATEGORIES)}"""
save("projects/index.html", page("Project index", "Browse Alfred Rojo’s projects by engineering field.", index, "Projects", "../"))

for p in PROJECTS:
    related = [q for q in PROJECTS if q["id"] != p["id"] and q["category"] == p["category"]]
    if p["id"] == "overlapping-object-detection":
        related.insert(0, next(x for x in PROJECTS if x["id"] == "wrist-camera-mount"))
    related.sort(key=lambda q: -len(set(q["skills"].split(" · ")) & set(p["skills"].split(" · "))))
    body = f"""<article class="case"><header class="intro"><a class="back" href="../">All projects</a>
<p class="eyebrow">{e(p["context"])}</p><h1>{e(p["title"])}</h1><p class="lede">{e(p["short"])}</p>
<span class="status">{e(p["status"])}</span><span class="skills">{e(p["skills"])}</span></header>
<div class="study">{picture(p, "../../", True)}<div class="narrative">
{''.join(f'<section><h2>{e(h)}</h2><p>{e(t)}</p></section>' for h,t in p["story"])}
</div></div><aside class="section"><p class="eyebrow">Related work</p><ul class="related">{''.join(f'<li><a href="../{q["id"]}/">{e(q["title"])}</a></li>' for q in related[:3])}</ul></aside></article>"""
    save(f"projects/{p['id']}/index.html", page(p["title"], p["short"], body, "Projects", "../../"))

experience = """<section class="intro"><p class="eyebrow">Where I’ve worked and studied</p><h1>Experience &amp; awards</h1>
<p class="lede">Three years of semiconductor equipment engineering, followed by research and graduate work in robotics and perception.</p></section>
<div class="timeline">
<section><p class="eyebrow">2025–present · Besançon, France</p><h2>Université Marie et Louis Pasteur</h2>
<p>I’m in the second year of the Automation and Robotics master’s programme (ARMAC), specialising in computer vision and mechatronics. My work ranges from <a href="../projects/overlapping-object-detection/">separating objects in a pile</a> to <a href="../projects/scara-characterization/">measuring the response of a pneumatic robot</a>.</p></section>
<section><p class="eyebrow">2026 · Besançon, France</p><h2>FEMTO-ST Institute</h2>
<p>Research internship in robotic perception. In a two-person project, I worked on <a href="../projects/monocular-robot-depth/">evaluating a single RGB camera for eye-in-hand perception</a>.</p></section>
<section><p class="eyebrow">2022–2025 · Kaohsiung, Taiwan</p><h2>Advanced Semiconductor Engineering (ASE)</h2>
<p>As an Equipment Engineer, I combined hands-on machine work with software development for smart manufacturing. I built tools for <a href="../projects/equipment-monitoring/">monitoring alarms</a>, <a href="../projects/wafer-marking-ocr/">checking wafer IDs</a> and <a href="../projects/engineering-reporting/">automating daily reports</a>. I also supported onboarding and technical training for incoming international engineers.</p>
<ul><li><strong>2024 Outstanding Equipment Engineer in Safety.</strong> Recognized for <a href="../projects/machine-vision-safeguard/">equipment and personnel-risk detection</a>.</li>
<li><strong>Q4 2023 Outstanding Engineer Award.</strong> ASE Bumping Department; recognized for <a href="../projects/wafer-retraction/">wafer-retraction detection work</a>.</li></ul></section>
<section><p class="eyebrow">2018–2022 · Kaohsiung, Taiwan</p><h2>I-Shou University</h2>
<p>Bachelor of Engineering in Intelligent Systems and Automation Engineering. I coordinated TEDxIShouUniversity in 2021 and served as president of the International Student Union executive board in 2020.</p></section></div>
<section class="section background"><div><p class="eyebrow">Technical skills</p><h2>Tools in practice</h2></div>
<div><p><strong>Computer vision · Python, OpenCV, PyTorch</strong><br>From <a href="../projects/wafer-marking-ocr/">reading markings on wafers</a> to <a href="../projects/overlapping-object-detection/">reviewing object masks</a>, my focus is on what an image can reliably tell a machine.</p>
<p><strong>Industrial software · SQL, data integration</strong><br>Connecting <a href="../projects/equipment-data-history/">equipment records</a> with the reports and troubleshooting tools engineers use.</p>
<p><strong>Robotics · MicroPython, Webots, RealSense</strong><br>Programming <a href="../projects/erasmus-mobile-robot/">mobile robots</a>, rehearsing missions and comparing camera measurements.</p>
<p><strong>Mechanical design · Fusion 360, MATLAB</strong><br>Modelling <a href="../projects/printed-gears/">gear trains</a>, analysing load paths and preparing parts for printing.</p>
<p><strong>iOS · SwiftUI, PhotoKit</strong><br>Building <a href="../projects/travel-history/">offline travel timelines</a> and editable meal logs.</p></div></section>"""
save("experience/index.html", page("Experience & awards", "Alfred Rojo’s industry, research and education experience.", experience, "Experience & awards", "../"))

contact = f"""<section class="intro"><p class="eyebrow">CV / Contact</p><h1>Get in touch</h1>
<p class="lede">I’m based in Besançon, France. For an engineering opportunity or to discuss a project, you can reach me on LinkedIn.</p>
<div class="actions"><a class="button primary" href="{LINKEDIN}">Connect on LinkedIn</a><a class="button" href="{GITHUB}">GitHub profile</a></div></section>
<section class="section"><h2>Curriculum vitae</h2><p>Read online or download a PDF in English or French.</p>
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
