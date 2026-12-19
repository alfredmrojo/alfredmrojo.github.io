#!/usr/bin/env python3
"""Rebuild the checked-in static pages with Python 3 (no dependencies)."""
import html
import json
from pathlib import Path

from cv_content import CV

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


FR = json.loads((ROOT / "projects.fr.json").read_text())
LABELS = json.loads((ROOT / "diagrams.fr.json").read_text())
RESEARCH = GITHUB + "/vision-guided-bin-picking"
BASE = "https://alfredmrojo.github.io/"
assert set(FR) == {p["id"] for p in PROJECTS}


def diagram(p):
    return p.get("kind", p["id"]) + ".svg"


def translate_diagrams():
    import re
    for p in PROJECTS:
        name = diagram(p)
        xml = (SITE / "assets" / name).read_text()
        for original, replacement in LABELS.items():
            xml = xml.replace(">" + e(original) + "</text>", ">" + e(replacement) + "</text>")
        save("fr/assets/" + name, xml.rstrip())


def render(lang):
    fr = lang == "fr"
    def tr(en, french):
        return french if fr else en

    folder = tr("", "fr/")
    other = tr("fr/", "")
    data = [dict(p, **(FR[p["id"]] if fr else {})) for p in PROJECTS]
    groups = {
        "industrial": (tr("Industrial vision","Vision industrielle"), ["machine-vision-safeguard","wafer-retraction","wafer-marking-ocr"]),
        "robotics": (tr("Robotic perception","Perception robotique"), ["monocular-robot-depth","overlapping-object-detection","wrist-camera-mount"]),
        "software": (tr("Software & integration","Logiciels et intégration"), ["equipment-monitoring","engineering-reporting","colonyafis"]),
    }
    selected = [key for _, ids in groups.values() for key in ids]
    buckets = {k:g for g, (_, ids) in groups.items() for k in ids}

    projects = {p["id"]: p for p in data}
    menu = {"": tr("Home","Accueil"), "projects/":tr("Projects","Projets"),
            "experience/":tr("Experience","Parcours"), "contact/":tr("CV & contact","CV et contact")}
    cv_path = "contact/cv-" + lang + "/"
    def page(route, title, description, body, archive=False):
        # The CV routes predate the French section. Keep both public links.
        cv = route == cv_path
        path = route if cv else folder + route
        root = "../" * path.count("/")
        prefix = root + folder
        target = ("contact/cv-" + tr("fr","en") + "/") if cv else other + route
        active = route.split("/")[0] + "/" if route else ""
        links = "".join(f'<a href="{prefix}{url or "index.html"}"' + (' aria-current="page"' if active == url else "") + f'>{e(name)}</a>' for url,name in menu.items())
        switch = tr("fr","en")
        save(path+"index.html", f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
{'<meta name="robots" content="noindex">' if archive else ""}
<title>{e(title)} | Alfred Rojo</title><meta name="description" content="{e(description)}">
<meta property="og:title" content="{e(title)} | Alfred Rojo"><meta property="og:description" content="{e(description)}">
<meta property="og:image" content="{BASE}assets/ned2.webp">
<link rel="canonical" href="{BASE}{path}"><link rel="alternate" hreflang="{lang}" href="{BASE}{path}"><link rel="alternate" hreflang="{switch}" href="{BASE}{target}">
<link rel="icon" href="{root}assets/mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="{root}assets/site.css"><script defer src="{root}assets/site.js"></script></head>
<body><a class="skip" href="#main">{tr("Skip to content","Aller au contenu")}</a>
<header class="top wrap"><a class="wordmark" href="{prefix}index.html"><img src="{root}assets/mark.svg" width="32" height="32" alt="">Alfred Rojo</a>
<nav aria-label="{tr('Main navigation','Navigation principale')}">{links}</nav>
<a class="language" hreflang="{switch}" lang="{switch}" href="{root}{target or 'index.html'}">{tr("Français","English")}</a></header>
<main id="main" class="wrap">{body}</main>
<footer class="wrap footer"><div><strong>Alfred Rojo</strong><br>Besançon, France</div>
<div><a href="{prefix}contact/">{menu['contact/']}</a><a href="{LINKEDIN}">LinkedIn</a><a href="{GITHUB}">GitHub</a></div></footer>
</body></html>""")

    def photo(name, alt, width, height, prefix=""):
        loading = 'lazy' if name == 'portrait' or (not prefix and name == 'ned2') else 'eager'
        return f'<img src="{prefix}{tr("", "../")}assets/{name}.webp" loading="{loading}" width="{width}" height="{height}" alt="{e(alt)}">'

    arm = tr("Niryo Ned2 and calibration board at FEMTO-ST","Niryo Ned2 et mire d’étalonnage à FEMTO-ST")
    def card(p, prefix=""):
        summary = p["short"]
        if p.get("kind") == "depth":
            summary = tr("We tested whether a single colour image could tell a robot how far to lower its gripper to pick up a marker.", "Nous avons testé si une seule image couleur permettait de déterminer jusqu’où descendre la pince pour saisir un feutre.")
        img = photo("ned2",arm,1200,900,prefix) if p.get("kind")=="depth" else f'<img src="{prefix}{tr("", "../")}assets/cover-{diagram(p)}" loading="lazy" width="640" height="360" alt="">'
        return f"""<article class="card" data-category="{buckets[p['id']]}">
<figure class="art">{img}</figure><div class="card-inner"><p class="eyebrow">{e(p['context'])}</p>
<h3><a href="{prefix}projects/{p['id']}/">{e(p['title'])}</a></h3>
<p>{e(summary)}</p><span class="skills">{e(p['skills'])}</span></div></article>"""

    all_projects = tr("All projects","Tous les projets")
    def section_link(c):
        name, ids = groups[c]
        count = len(ids)
        return f'<a href="projects/#{c}"><small>{count} {tr("projects","projets")} →</small><strong>{e(name)}</strong></a>'

    role = tr("Industrial software & robotic vision","Logiciels industriels et vision robotique")
    intro = tr("For three years at ASE in Taiwan, I maintained semiconductor equipment and built software for the engineers working alongside me. I earned two engineering awards for using cameras to protect silicon wafers and detect people reaching inside machines.",
               "Pendant trois ans chez ASE à Taïwan, j’ai entretenu des équipements de fabrication de semi-conducteurs et développé des logiciels pour mon équipe. Mes travaux de vision sur la manutention des plaques de silicium et la sécurité des personnes m’ont valu deux prix d’ingénierie.")
    now = tr("I’m now in the second year of my master’s in Automation and Robotics. During my research internship at FEMTO-ST, I trained a vision model and calibrated a robot’s wrist camera to help it pick objects from a bin.",
             "Je suis aujourd’hui en M2 Automatique, robotique. Lors de mon stage de recherche à l’Institut FEMTO-ST, j’ai entraîné un modèle de vision et étalonné la caméra au poignet d’un robot pour guider la prise d’objets en vrac.")
    camera = tr("Wrist camera and gripper on the Niryo Ned2","Caméra au poignet et pince du Niryo Ned2")
    home = f"""<section class="hero"><div>
<p class="eyebrow">Besançon, France</p>
<h1>Alfred Rojo</h1><p class="role">{role}</p>
<p class="lede">{intro}</p><p class="lede">{now}</p>
<div class="actions"><a class="button primary" href="#work">{tr('Explore my work','Voir mes projets')} ↓</a><a class="button" href="{tr('', '../')}{cv_path}">{tr('View CV','Voir mon CV')}</a></div></div>
<a class="cover" href="projects/monocular-robot-depth/">
{photo("wrist",camera,920,809)}
<span>FEMTO-ST · {tr("Vision-guided picking","Préhension guidée par vision")} <b>→</b></span></a></section>
<section class="section" id="work"><div class="section-head"><h2>{tr("Selected work","Projets phares")}</h2><a href="projects/">{all_projects} ({len(selected)}) →</a></div>
<div class="featured-grid">{''.join(card(projects[k]) for k in ["machine-vision-safeguard","monocular-robot-depth","equipment-monitoring","colonyafis"])}</div>
<div class="fields">{''.join(section_link(c) for c in groups)}</div></section>
<section class="profile section" id="about"><figure class="portrait">{photo('portrait','Alfred Rojo',634,684)}</figure><div>
<p class="eyebrow">Kaohsiung → Besançon</p><h2>{tr("From Taiwan to France","De Taïwan à la France")}</h2>
<p>{tr("I studied Intelligent Systems and Automation Engineering at I-Shou University before joining ASE. In the cleanroom, I learned to troubleshoot machines. Training new engineers taught me how to explain what I’d found.", "Après mes études en systèmes intelligents et automatisation à l’université I-Shou, j’ai rejoint ASE. En salle blanche, j’ai appris à dépanner les machines. En formant les nouveaux ingénieurs, j’ai aussi appris à expliquer mes diagnostics.")}</p>
<p>{tr("I helped more than 50 international engineers join teams working in Mandarin and English. I also speak Filipino and French. In Besançon, I specialise in computer vision and mechatronics at Université Marie et Louis Pasteur.","J’ai accompagné plus de 50 ingénieurs internationaux au sein d’équipes travaillant en mandarin et en anglais. Je parle également le filipino et le français. À Besançon, je me spécialise en vision par ordinateur et en mécatronique à l’Université Marie et Louis Pasteur.")}</p>
<div class="actions"><a href="experience/">{tr("Experience & awards","Parcours et distinctions")} →</a><a href="{LINKEDIN}">LinkedIn ↗</a></div></div></section>"""
    page("",role,intro,home)

    search = tr("Search projects","Rechercher un projet")
    filters = "".join(f'<button type="button" data-filter="{k}" aria-pressed="false">{e(label)}</button>' for k,(label,_) in groups.items())
    grids = ""
    for key, (label, ids) in groups.items():
        cards = "".join(card(projects[i], "../") for i in ids)
        grids += f'<section class="category section" id="{key}" data-group="{key}"><h2>{e(label)}</h2><div class="index-grid">{cards}</div></section>'
    index = f"""<section class="intro"><p class="eyebrow">{role}</p><h1>{menu["projects/"]}</h1></section>
<div class="finder" hidden><label for="query" class="sr">{search}</label><input type="search" id="query" placeholder="{tr('Try ASE, camera or Webots','Ex. : ASE, caméra ou Webots')}">
<div class="filters" role="group" aria-label="{menu["projects/"]}"><button type="button" data-filter="all" aria-pressed="true">{tr("All","Tous")}</button>{filters}</div>
<p id="filter-status" aria-live="polite"></p></div>{grids}"""
    page("projects/",menu["projects/"],role,index)

    captions = {
        "safeguard":tr("The camera watches both the equipment and the access zone. Concept illustration.", "La caméra observe la machine et sa zone d’accès. Schéma de principe."),
        "monitor":tr("Example alarm history with fictional machines and events.", "Exemple fictif d’historique des alarmes."),
        "pens":tr("Each outline belongs to one pen, even where the pens cross. Illustration.", "Chaque contour correspond à un seul stylo, même au croisement. Illustration."),
        "mount":tr("A section through the mount shows the obstruction before and after the cut was moved.", "Une coupe du support montre le passage avant et après la modification du perçage."),
    }
    for p in data:
        key = p["id"]
        related = [k for k in selected if k != key]
        related.sort(key=lambda k:buckets[k] != buckets.get(key))
        cap = captions.get(p.get("kind"),tr("Concept sketch","Schéma de principe"))
        visual = f'<figure class="art"><img src="../../assets/{diagram(p)}" alt="{e(p["short"])}" width="640" height="360"><figcaption>{e(cap)}</figcaption></figure>'
        extra = ""
        if key == "monocular-robot-depth":
            demo = tr("Early fixed-object trial: the arm approaches an upright marker, closes the jaws around it and lifts it from the table. Silent video.",
                      "Essai préliminaire sur objet fixe : le robot s’approche d’un feutre posé debout, referme la pince et soulève le feutre. Vidéo sans son.")
            media = tr("../../assets/","../../../assets/")
            visual = f"""<div class="photos"><figure class="art">
<video controls playsinline muted preload="none" width="568" height="464" poster="{media}grasp.webp" aria-label="{tr('Marker grasp','Prise du feutre')}" aria-describedby="demo" src="{media}grasp.mp4"></video>
<figcaption id="demo">{demo}</figcaption></figure>
<figure class="art">{photo('ned2',arm,1200,900,'../../')}<figcaption>{arm}</figcaption></figure></div>"""
            extra = f"""<p><a class="button primary" href="{RESEARCH}">{tr("Full study on GitHub","Étude complète sur GitHub (anglais)")} ↗</a></p>
<p>{tr("Joint research by Sara El Oumami and Alfred Marro Rojo, supervised by Prof. Sounkalo Dembele at FEMTO-ST.","Travail de Sara El Oumami et Alfred Marro Rojo, sous la direction du Pr Sounkalo Dembele à FEMTO-ST.")}</p>"""
        story = "".join(f'<section><h2>{e(h)}</h2><p>{e(t)}</p></section>' for h,t in p["story"])
        more = "".join(f'<li><a href="../{k}/">{e(projects[k]["title"])}</a></li>' for k in related[:2])
        body = f"""<article class="case"><header class="intro"><a class="back" href="../">← {all_projects}</a>
<p class="eyebrow">{e(p["context"])}</p><h1>{e(p["title"])}</h1><p class="lede">{e(p["short"])}</p>
<span class="status">{e(p["status"])}</span><span class="skills">{e(p["skills"])}</span></header>
<div class="study">{visual}<div class="narrative">{story}{extra}</div></div>
<section class="section"><h2 class="eyebrow">{tr('Related work','À découvrir aussi')}</h2><ul class="related">{more}</ul></section></article>"""
        page("projects/" + key + "/",p["title"],p["short"],body,archive=key not in selected)

    def entry(date, heading, copy, links=()):
        examples = "".join(f'<li><a href="../projects/{k}/">{e(projects[k]["title"])}</a></li>' for k in links)
        return f'<section><p class="eyebrow">{date}</p><h2>{heading}</h2><p>{copy}</p>' + (f'<ul>{examples}</ul>' if examples else '') + '</section>'

    work = entry(tr("Aug 2022 – Aug 2025 · Kaohsiung, Taiwan","Août 2022 – août 2025 · Kaohsiung, Taïwan"),
        tr("Industrial Software Engineer · ASE","Ingénieur en logiciels industriels · ASE"),
        tr("I wrote Python software for the equipment engineering team in ASE’s Bumping Department. I also installed and repaired the machines in the cleanroom. Different generations of equipment reported faults differently, so I brought their alarms into a single view and built daily reports that flagged missing files and unusual readings.",
           "Chez ASE, j’ai développé des logiciels en Python pour l’équipe chargée des équipements du département Bumping. J’installais et dépannais aussi ces machines en salle blanche. Chaque génération de machines signalait ses défauts différemment. J’ai centralisé les alarmes et automatisé les rapports quotidiens pour faire ressortir les données manquantes et les mesures anormales."),
        ["equipment-monitoring","engineering-reporting","wafer-marking-ocr"])
    work += entry(tr("Apr – Jul 2026 · Besançon, France","Avril – juillet 2026 · Besançon, France"),
        tr("Robotics research intern · FEMTO-ST","Stage de recherche en robotique · FEMTO-ST"),
        tr("In the ROBIMSS team at AS2M, my research partner and I tested how a six-axis robot could pick markers from a bin. I trained a model to distinguish individual markers and calibrated the wrist camera. We used a depth sensor for the physical picks and tested how closely a single colour image could reproduce those measurements.",
           "Dans l’équipe ROBIMSS du département AS2M, nous avons travaillé en binôme sur la prise de feutres en vrac avec un robot six axes. J’ai entraîné un modèle pour distinguer chaque feutre et étalonné la caméra au poignet. Nous avons guidé les prises avec un capteur de profondeur, puis comparé ses mesures aux distances estimées à partir d’une seule image couleur."),["monocular-robot-depth"])
    awards = entry("2024 · ASE","Outstanding Equipment Engineer in Safety",
        tr("Recognised for detecting machine anomalies and people entering or reaching into older equipment.","Pour la détection d’anomalies et de situations où une personne entre dans la machine ou y passe le bras."),["machine-vision-safeguard"])
    awards += entry(tr("Q4 2023 · ASE Bumping","4ᵉ trimestre 2023 · ASE Bumping"),"Outstanding Engineer Award",
        tr("Recognised for a camera check designed to prevent wafer damage during retraction on flux-cleaning machines.","Pour le contrôle par caméra du retrait des wafers sur les équipements de nettoyage des résidus de flux."),["wafer-retraction"])
    school = entry(tr("2025 – 2027 (expected) · Besançon","2025 – diplôme prévu en 2027 · Besançon"),
        "Université Marie et Louis Pasteur",tr("M2 in Automation and Robotics (ARMAC), specialising in computer vision and mechatronics. In 2026 I also joined an Erasmus+ team to assemble and program an autonomous mobile robot in MicroPython.",
        "M2 Automatique et robotique, parcours ARMAC, spécialisation en vision par ordinateur et mécatronique. En 2026, j’ai aussi participé au montage et à la programmation en MicroPython d’un robot mobile autonome dans une équipe Erasmus+."),["colonyafis","overlapping-object-detection"])
    school += entry("2018 – 2022 · Kaohsiung","I-Shou University",
        tr("BEng in Intelligent Systems and Automation Engineering, International Student Scholarship. I chaired the International Student Union executive board in 2020 and led coordination of the university’s first TEDx event in 2021.",
        "Bachelor en ingénierie des systèmes intelligents et de l’automatisation, bourse pour étudiants internationaux. J’ai présidé le bureau de l’association des étudiants internationaux en 2020 et coordonné le premier événement TEDx de l’université en 2021."))
    skills = entry(tr("Engineering tools","Outils techniques"),tr("Industrial software","Logiciels industriels"),
        tr("Python, FastAPI, SQLite and SQL for applications and equipment data. At ASE, I also trained and implemented YOLO models and worked with OpenCV, PyTorch and OCR.",
           "Python, FastAPI, SQLite et SQL pour les applications et les données des machines. Chez ASE, j’ai aussi entraîné et intégré des modèles YOLO et utilisé OpenCV, PyTorch et la reconnaissance optique de caractères."))
    skills += entry(tr("Robotics","Robotique"),tr("From camera to gripper","De la caméra à la pince"),
        tr("Camera calibration, depth evaluation, ROS 2 and Webots. I also use Fusion 360 and check printable parts against mechanical constraints.",
           "Étalonnage de caméras, évaluation de profondeur, ROS 2 et Webots. J’utilise aussi Fusion 360 et je vérifie les contraintes mécaniques des pièces avant impression."),["wrist-camera-mount"])
    skills += entry(tr("Languages","Langues"),tr("Working internationally","Travail en contexte international"),
        tr("Fluent English (IELTS 8.0/9) and Filipino. Professional French and Mandarin. At ASE I supported onboarding and technical training for international engineers across English- and Mandarin-speaking teams.",
           "Anglais courant (IELTS 8/9) et filipino courant. Français et mandarin professionnels. Chez ASE, j’ai participé à l’intégration et à la formation technique des ingénieurs internationaux au sein d’équipes anglophones et sinophones."))
    sections = [(tr("Industry & research","Industrie et recherche"),work),(tr("Awards","Distinctions"),awards),(tr("Education","Formation"),school),(tr("Skills","Compétences"),skills)]
    experience = f'<section class="intro identity"><figure class="portrait">{photo("portrait","Alfred Rojo",634,684,"../")}</figure><div><p class="eyebrow">Alfred Rojo</p><h1>{menu["experience/"]}</h1><a href="{tr("../","../../")}{cv_path}">{tr("View CV","Voir mon CV")} →</a></div></section>'
    for title, text in sections:
        experience += f'<section class="section background"><h2>{title}</h2><div class="timeline">{text}</div></section>'
    page("experience/",menu["experience/"],role,experience)

    contact = f"""<section class="intro"><p class="eyebrow">Besançon, France</p><h1>{menu["contact/"]}</h1>
<p class="lede">{tr("For engineering opportunities or questions about a project, message me on LinkedIn in English or French.","Pour échanger sur un projet ou une opportunité professionnelle, écrivez-moi sur LinkedIn en français ou en anglais.")}</p>
<div class="actions"><a class="button primary" href="{LINKEDIN}">LinkedIn ↗</a><a class="button" href="{GITHUB}">GitHub ↗</a></div></section>
<section class="section"><h2>Curriculum vitae</h2><div class="actions">
<a class="button" lang="en" href="{tr('', '../../contact/')}cv-en/">English CV</a><a class="button" lang="fr" href="{tr('', '../../contact/')}cv-fr/">CV en français</a></div></section>"""
    page("contact/",menu["contact/"],role,contact)
    record = CV[lang]
    title = "Curriculum vitae"
    pdf = f"Alfred_Rojo_CV_{lang.upper()}.pdf"
    dl = tr("Download CV (PDF)", "Télécharger le CV (PDF)")
    cv = f"""<article class="cv"><header class="cv-header">
<div><p class="eyebrow">Curriculum vitae · Besançon, France</p>
<h1>Alfred Rojo</h1><p class="role">{e(record["headline"])}</p></div>
<div class="actions"><a class="button primary" href="{pdf}" download>{dl} ↓</a>
<a href="{LINKEDIN}">LinkedIn ↗</a><a href="{GITHUB}">GitHub ↗</a></div>
<p class="lede">{e(record["summary"])}</p></header>"""
    for key, heading, entries in record["sections"]:
        rows = []
        for row in entries:
            parts = []
            if "title" in row:
                parts.append(f'<div class="cv-title"><h3>{e(row["title"])}</h3><span>{e(row["date"])}</span></div>')
            if "place" in row:
                parts.append(f'<p class="cv-place">{e(row["place"])}</p>')
            if "text" in row:
                label = f'<strong>{e(row["label"])}{tr(":", " :")}</strong> ' if "label" in row else ""
                parts.append(f'<p>{label}{e(row["text"])}</p>')
            if "bullets" in row:
                parts.append("<ul>" + "".join(f"<li>{e(t)}</li>" for t in row["bullets"]) + "</ul>")
            if "links" in row:
                refs = []
                for name, target in row["links"]:
                    href = target if target.startswith("https:") else f"../../{folder}projects/{target}/"
                    refs.append(f'<a href="{e(href)}">{e(name)} →</a>')
                parts.append('<div class="cv-links">' + "".join(refs) + '</div>')
            rows.append('<div class="cv-item">' + "".join(parts) + '</div>')
        cv += f'<section id="{key}"><h2>{e(heading)}</h2><div>{"".join(rows)}</div></section>'
    cv += '</article>'
    page(cv_path, title, record["summary"], cv)


if __name__ == "__main__":
    translate_diagrams()
    render("en")
    render("fr")
