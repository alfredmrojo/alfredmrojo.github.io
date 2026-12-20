#!/usr/bin/env python3
"""Rebuild the checked-in static pages with Python 3 (no dependencies)."""
import html
import json
import sys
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
        "software": (tr("Industrial software","Logiciels industriels"), ["equipment-monitoring","engineering-reporting","repair-context","setup-verification","tool-requests","equipment-data-history"]),
        "industrial": (tr("Industrial vision","Vision industrielle"), ["machine-vision-safeguard","wafer-retraction","wafer-marking-ocr","vision-teaching"]),
        "robotics": (tr("Robotics & mechatronics","Robotique et mécatronique"), ["monocular-robot-depth","overlapping-object-detection","wrist-camera-mount","colonyafis","erasmus-mobile-robot"]),
    }
    summaries = {
        "software": tr("At ASE, I developed tools that helped equipment engineers follow a machine from initial setup through daily operation, troubleshooting and repair.",
                       "Chez ASE, j’ai développé des outils pour suivre les machines tout au long de leur utilisation, des premiers réglages au diagnostic des pannes et aux interventions de maintenance."),
        "industrial": tr("On the semiconductor line, I used cameras to check the identity and position of parts and to detect when an operator reached into machinery.",
                         "Sur la ligne de production de semi-conducteurs, j’ai utilisé des caméras pour vérifier l’identité et la position des pièces et pour détecter le passage d’un bras dans une machine."),
        "robotics": tr("My research at FEMTO-ST and my master’s projects explore how robots use sensor data to handle objects and navigate their surroundings.",
                       "Mon stage à FEMTO-ST et mes projets de master portent sur la façon dont les robots exploitent les données de leurs capteurs pour saisir des objets et se déplacer."),
    }
    selected = [key for _, ids in groups.values() for key in ids]
    buckets = {k:g for g, (_, ids) in groups.items() for k in ids}

    originals = {p["id"]: p for p in PROJECTS}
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
        portfolio_css = f'<link rel="stylesheet" href="{root}assets/portfolio.css">' if not cv else ""
        save(path+"index.html", f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
{'<meta name="robots" content="noindex">' if archive else ""}
<title>{e(title)} | Alfred Rojo</title><meta name="description" content="{e(description)}">
<meta property="og:title" content="{e(title)} | Alfred Rojo"><meta property="og:description" content="{e(description)}">
<meta property="og:image" content="{BASE}assets/ned2.webp">
<link rel="canonical" href="{BASE}{path}"><link rel="alternate" hreflang="{lang}" href="{BASE}{path}"><link rel="alternate" hreflang="{switch}" href="{BASE}{target}">
<link rel="icon" href="{root}assets/mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="{root}assets/site.css">{portfolio_css}<script defer src="{root}assets/site.js"></script></head>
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
        # Index both translations so searches survive a language switch.
        source = originals[p["id"]]
        search_words = [source.get("keywords", "")]
        for version in [source, FR[p["id"]]]:
            search_words.extend(version[field] for field in ["title", "context", "skills", "short", "status"])
        summary = p["short"]
        img = photo("ned2",arm,1200,900,prefix) if p.get("kind")=="depth" else f'<img src="{prefix}{tr("", "../")}assets/cover-{diagram(p)}" loading="lazy" width="640" height="360" alt="">'
        return f"""<article class="card" data-category="{buckets[p['id']]}" data-keywords="{e(' '.join(search_words))}">
<figure class="art">{img}</figure><div class="card-inner"><p class="eyebrow">{e(p['context'])}</p>
<h3><a href="{prefix}projects/{p['id']}/">{e(p['title'])}</a></h3>
<p>{e(summary)}</p><span class="skills">{e(p['skills'])}</span></div></article>"""

    all_projects = tr("All projects","Tous les projets")
    def section_link(c):
        name, ids = groups[c]
        count = len(ids)
        return f'<a href="projects/#{c}"><small>{count} {tr("projects","projets")} →</small><strong>{e(name)}</strong></a>'

    role = tr("Industrial automation & robotics", "Automatisation industrielle et robotique")
    intro = tr("I develop software and automation systems to make industrial equipment more reliable and easier to work with. During my three years as an industrial software engineer at ASE in Taiwan, many of the tools I built grew out of challenges I faced myself while installing and maintaining semiconductor equipment.",
               "Je développe des logiciels et des automatismes pour rendre les équipements industriels plus fiables et faciliter le travail des équipes sur le terrain. Chez ASE à Taïwan, j’ai travaillé trois ans comme ingénieur en informatique industrielle dans le secteur des semi-conducteurs. Plusieurs de mes outils sont nés de problèmes que je rencontrais moi-même en installant et en dépannant les machines.")
    now = tr("I’m now in the final year of my master’s in Automation and Robotics in Besançon, specialising in computer vision and mechatronics. During my research internship at FEMTO-ST, I brought that hands-on approach to robotic perception and control.",
             "Je poursuis aujourd’hui ce parcours en M2 Automatique et robotique à Besançon, où je me spécialise en vision par ordinateur et en mécatronique. Dans le cadre de ce master, j’ai effectué un stage de recherche en robotique à l’Institut FEMTO-ST.")
    media = tr("assets/", "../assets/")
    paths = [
        ("industry", tr("Semiconductor manufacturing","Production de semi-conducteurs"), "ASE · " + tr("Taiwan","Taïwan"), "2022–2025"),
        ("research", tr("Robotics research internship","Stage de recherche en robotique"), "FEMTO-ST", "2026"),
        ("masters", tr("Computer vision & mechatronics","Vision et mécatronique"), tr("Master’s · Besançon","Master · Besançon"), "2025–2027"),
    ]
    jump = "".join(f'<a href="#{k}"><strong>{label}</strong><span>{detail} · {year}</span></a>' for k,label,detail,year in paths)
    def jump_links(ids):
        return '<ul class="chapter-links">' + "".join(f'<li><a href="projects/{k}/">{e(projects[k]["title"])}</a></li>' for k in ids) + '</ul>'

    def award_card(project):
        image = f'{media}cover-{diagram(project)}'
        return f"""<article class="card"><figure class="art"><img src="{image}" width="640" height="360" alt="" loading="lazy"></figure>
<div class="card-inner"><p class="eyebrow">{e(project["status"])}</p>
<h3><a href="projects/{project["id"]}/">{e(project["title"])}</a></h3>
<p>{e(project["short"])}</p></div></article>"""

    home = f"""<section class="start">
<div><p class="eyebrow">Besançon, France</p><h1>Alfred Rojo</h1>
<p class="role">{role}</p><p class="lede">{intro}</p><p class="lede">{now}</p>
<div class="actions"><a class="button primary" href="projects/">{tr('Projects','Projets')} →</a>
<a class="button" href="{tr('', '../')}{cv_path}">CV</a>
<a href="{LINKEDIN}">LinkedIn ↗</a></div></div>
<figure class="headshot"><img src="{media}portrait.webp" alt="Alfred Rojo" width="634" height="684" fetchpriority="high"></figure>
</section>
<nav class="journey" aria-label="{tr('On this page','Sur cette page')}">{jump}</nav>
<section class="factory section" id="industry">
<p class="eyebrow">ASE · Kaohsiung · 2022–2025</p>
<h2>{tr("Software for semiconductor production","Des logiciels conçus à partir du travail en salle blanche")}</h2>
<p class="lede">{tr("When a machine stopped at Advanced Semiconductor Engineering, our first question was often what had changed just before the fault. The answer might be in a sensor reading, an alarm or a note from the last repair. My job was to make that information easier to find and use.",
"Chez Advanced Semiconductor Engineering, lorsqu’une machine s’arrêtait, nous cherchions d’abord ce qui avait changé juste avant la panne. L’indice pouvait se trouver dans une mesure, une alarme ou le compte rendu de la dernière intervention. Mon rôle était de rendre ces informations plus faciles à retrouver et à exploiter.")}</p>
<div class="service"><div><h3>{tr("A shared view of the production line","Une vue commune de la ligne de production")}</h3>
<p>{tr("Each generation of machines had its own interface. I brought their measurements and alarms together so an engineer could trace a fault from one screen. I also automated daily reports and linked repair notes to recent alarms so the next engineer could pick up the investigation.",
"Chaque génération de machines avait sa propre interface. J’ai regroupé les mesures et les alarmes pour que l’équipe puisse remonter le fil d’une panne depuis un seul écran. J’ai aussi automatisé les rapports quotidiens et facilité la transmission des comptes rendus d’intervention.")}</p></div>
{jump_links(["equipment-monitoring","repair-context","engineering-reporting"])}</div>
<div class="service"><div><h3>{tr("Computer vision on the production floor","La vision industrielle sur la ligne")}</h3>
<p>{tr("Some checks depended on seeing the part itself. On machines that handle individual chips, I used cameras to verify the identity of a silicon wafer and automated part of the setup that teaches the machine to recognise a chip.",
"Certains contrôles nécessitaient d’observer directement la pièce. Sur les machines de placement de puces, j’ai utilisé la vision pour vérifier l’identité des plaques de silicium et automatisé une partie du réglage qui permet à la machine de reconnaître les puces.")}</p></div>
{jump_links(["wafer-marking-ocr","vision-teaching"])}</div>
<h3 class="award-heading">{tr("Two projects recognised by ASE","Deux projets récompensés par ASE")}</h3>
<div class="recognition">{''.join(award_card(projects[k]) for k in ["machine-vision-safeguard","wafer-retraction"])}</div></section>
<section class="chapter" id="research">
<div><p class="eyebrow">FEMTO-ST · {tr('Research internship','Stage de recherche')} · 2026</p>
<h2>{tr("From inspecting parts to guiding a robot","Du contrôle des pièces au guidage d’un robot")}</h2>
<p>{tr("At ASE, a camera could confirm that a part had moved. During my research internship at FEMTO-ST, we used images to decide how a robot should move next.",
"Chez ASE, une caméra permettait de vérifier qu’une pièce s’était bien déplacée. Lors de mon stage de recherche à FEMTO-ST, nous avons utilisé les images pour déterminer le prochain mouvement du robot.")}</p>
<p>{tr("My research partner and I studied how a robot could sort used injection pens for recycling. We used whiteboard markers in our trials. I trained a model to distinguish each marker and calibrated the camera on the robot’s wrist. Together, we tested how accurately the robot could judge the distance to its target.",
"En binôme, nous avons étudié le tri de stylos injecteurs usagés en vue de leur recyclage. Pour les essais, nous avons utilisé des feutres qu’un bras à six axes devait saisir un à un dans un bac. J’ai entraîné un modèle à distinguer chaque feutre et étalonné la caméra au poignet du robot. Nous avons ensuite mesuré la précision avec laquelle le robot estimait la distance jusqu’au feutre.")}</p>
<div class="actions"><a href="projects/monocular-robot-depth/">{tr("Explore the experiment","Découvrir l’expérience")} →</a>
<a href="{RESEARCH}">{tr("Full study on GitHub","Étude sur GitHub (en anglais)")} ↗</a></div></div>
<figure><video controls playsinline muted preload="none" width="568" height="464" poster="{media}grasp.webp" aria-describedby="trial" aria-label="{tr('Robot grasp trial','Essai de préhension')}" src="{media}grasp.mp4"></video>
<figcaption id="trial">{tr("Early bench test. The Niryo Ned2 aligns its jaws, grips a standing marker and lifts it. Silent video.","Premier essai sur banc. Le Niryo Ned2 aligne sa pince, saisit un feutre debout et le soulève. Vidéo sans son.")}</figcaption></figure></section>
<section class="chapter" id="masters">
<div><p class="eyebrow">M2 · Université Marie et Louis Pasteur</p>
<h2>{tr("Vision and mechanics in robotic grasping","Vision et mécanique de la préhension")}</h2>
<p>{tr("The robot relies on knowing exactly where its camera sits relative to the gripper. When I redesigned part of the wrist mount, keeping the camera in the same position mattered as much as making the screws fit.",
"Pour guider la pince, le robot doit connaître la position exacte de la caméra par rapport à celle-ci. En modifiant le support au poignet, je devais dégager le passage des vis tout en conservant la position de la caméra utilisée lors de l’étalonnage.")}</p>
<p>{tr("For my final-year master’s project, I returned to the sorting problem with images of insulin pens. Where two pens cross, the software can count both correctly and still confuse their outlines. I developed tools to inspect and correct those boundaries before planning a grasp.",
"Pour mon projet de M2, j’ai repris le problème du tri avec des images de stylos à insuline. Lorsque deux stylos se croisent, le modèle peut en compter deux tout en confondant leurs contours. J’ai développé des outils pour vérifier et corriger ces contours avant de préparer la prise.")}</p>
{jump_links(["wrist-camera-mount","overlapping-object-detection"])}</div>
<figure><img src="{media}cover-pens.svg" loading="lazy" width="640" height="360" alt="{tr('Three crossing pens outlined individually','Trois stylos superposés, chacun avec son propre contour')}">
<figcaption>{tr("A bounding box can include pieces of several pens. A segmentation mask follows one pen’s visible outline.", "Une boîte de détection peut contenir des parties de plusieurs stylos. Un masque de segmentation suit le contour visible d’un seul stylo.")}</figcaption></figure>
<div class="other-projects"><h3>{tr("Other robotics projects","Autres projets de robotique")}</h3>
{jump_links(["colonyafis","erasmus-mobile-robot"])}</div></section>
<section class="section closing"><h2>{tr("More of my work","Pour aller plus loin")}</h2>
<div class="fields">{''.join(section_link(c) for c in groups)}</div>
<div class="actions"><a href="experience/">{tr("My background and awards","Mon parcours et mes distinctions")} →</a><a href="contact/">{tr("Get in touch","Me contacter")} →</a></div></section>"""
    page("",role,intro,home)

    search = tr("Search projects","Rechercher un projet")
    filters = "".join(f'<button type="button" data-filter="{k}" aria-pressed="false">{e(label)}</button>' for k,(label,_) in groups.items())
    grids = ""
    for key, (label, ids) in groups.items():
        cards = "".join(card(projects[i], "../") for i in ids)
        grids += f'<section class="category section" id="{key}" data-group="{key}"><h2>{e(label)}</h2><p class="group-summary">{e(summaries[key])}</p><div class="index-grid">{cards}</div></section>'
    index = f"""<section class="intro"><p class="eyebrow">{role}</p><h1>{menu["projects/"]}</h1></section>
<div class="finder" hidden><label for="query" class="sr">{search}</label><input type="search" id="query" placeholder="{tr('Try ASE, camera or Webots','Ex. : ASE, caméra ou Webots')}">
<div class="filters" role="group" aria-label="{menu["projects/"]}"><button type="button" data-filter="all" aria-pressed="true">{tr("All","Tous")}</button>{filters}</div>
<p id="filter-status" aria-live="polite"></p></div>{grids}"""
    page("projects/",menu["projects/"],role,index)

    def monitor_demo():
        examples = [
            ("B", tr("Limit exceeded","Seuil dépassé"), [
                ("09:11", tr("Reading within range","Mesure dans la plage prévue")),
                ("09:14", tr("Reading rising","Hausse de la valeur mesurée")),
                ("09:16", tr("Upper limit exceeded · alert sent","Seuil haut dépassé · alerte envoyée")),
            ],tr("The reading started rising two minutes before the alarm. That gives the engineer a time window to investigate.","La valeur a commencé à augmenter deux minutes avant l’alarme. L’ingénieur sait sur quelle période concentrer ses recherches.")),
            ("A", tr("Normal","Normal"), [
                ("09:10", tr("Cycle started","Début du cycle")),
                ("09:14", tr("Reading within range","Mesure dans la plage prévue")),
                ("09:16", tr("Cycle completed","Fin du cycle")),
            ],tr("This machine finished its cycle while B raised an alarm. The two histories show which machine needs attention first.","Cette machine termine son cycle au moment où B déclenche une alarme. Les deux historiques indiquent quelle machine examiner en priorité.")),
            ("C", tr("No new data","Données absentes"), [
                ("09:10", tr("Reading within range","Mesure dans la plage prévue")),
                ("09:13", tr("Last reading within range","Dernière mesure reçue, dans la plage prévue")),
                ("09:16", tr("No reading at the scheduled check","Aucune mesure au contrôle prévu")),
            ],tr("The last value was normal, but it is three minutes old. Check the data feed before drawing a conclusion about the machine.","La dernière mesure était normale, mais elle date de trois minutes. Il faut vérifier la transmission avant de conclure sur l’état de la machine.")),
        ]
        rows = ""
        for machine, state, events, note in examples:
            timeline = "".join(f'<li><time>{stamp}</time>{text}</li>' for stamp,text in events)
            opened = " open" if machine == "B" else ""
            rows += f'<details name="trace"{opened}><summary>Machine {machine}<span>{state}</span></summary><ol>{timeline}</ol><p>{note}</p></details>'
        return f"""<figure class="art monitor"><p class="eyebrow">{tr("Interactive example","Exemple interactif")}</p>
<h2>{tr("Which machine needs attention?","Quelle machine faut-il vérifier ?")}</h2>
<p>{tr("Select a machine to inspect its recent events.","Sélectionnez une machine pour consulter son historique.")}</p>
{rows}<figcaption>{tr("Fictional events illustrating the workflow. No factory data.","Exemple fictif pour illustrer le fonctionnement, sans données de production.")}</figcaption></figure>"""

    def depth_comparison():
        rows = ""
        for label, error in [(tr("Original estimate","Estimation initiale"),9.82),
                             (tr("After correction","Après correction"),1.10)]:
            formatted = f"{error:.2f}".replace(".", tr(".", ","))
            rows += f'<div><span>{label}</span><strong>{formatted} cm</strong><i style="width:{error*10:.1f}%" aria-hidden="true"></i></div>'
        return f"""<figure class="depth-result"><figcaption>{tr("Mean absolute depth error against RealSense","Erreur absolue moyenne de profondeur par rapport à la RealSense")}</figcaption>
{rows}<p>{tr("223 distance estimates during grasp planning across three test sessions.","223 estimations de distance lors de la planification des prises, sur trois séances.")}</p></figure>"""

    captions = {
        "safeguard":tr("Illustration of the camera’s view of the operator access point.", "La caméra observe la machine et sa zone d’accès. Schéma de principe."),
        "monitor":tr("Example alarm history with fictional machines and events.", "Exemple fictif d’historique des alarmes."),
        "pens":tr("Each outline belongs to one pen, even where the pens cross. Illustration.", "Chaque contour correspond à un seul stylo, même au croisement. Illustration."),
        "mount":tr("A section through the mount shows the obstruction before and after the cut was moved.", "Une coupe du support montre le passage avant et après la modification du perçage."),
    }
    illustrations = {
        "wafer-retraction": tr("The wafer must clear the handling area before the next movement.", "La plaque doit quitter la zone de manutention avant le mouvement suivant."),
        "wafer-marking-ocr": tr("Example: the marking A–037 matches the production record.", "Exemple : le marquage A–037 correspond à la fiche de production."),
        "vision-teaching": tr("The machine compares the chip with the reference set during setup.", "La machine compare la puce à la référence définie lors du réglage."),
        "engineering-reporting": tr("File collection and analysis precede the engineer’s review.", "La collecte et l’analyse des fichiers précèdent la vérification par l’ingénieur."),
        "setup-verification": tr("Setup information and checks feed into an editable record.", "Les données de réglage et les contrôles alimentent un compte rendu modifiable."),
        "repair-context": tr("The alarm history provides context for the engineer’s repair notes.", "La chronologie des alarmes éclaire le compte rendu d’intervention."),
        "tool-requests": tr("Each update stays attached to the original request.", "Chaque changement de statut reste associé à la demande initiale."),
        "equipment-data-history": tr("Comparing past events on the same machine.", "Comparaison des événements successifs sur une même machine."),
        "colonyafis": tr("Mission sequence in the virtual arena.", "Séquence de mission dans l’arène virtuelle."),
        "erasmus-mobile-robot": tr("Illustrative route for the mobile platform.", "Exemple de parcours du robot mobile."),
    }
    for p in data:
        key = p["id"]
        related = p["related"]
        cap = illustrations.get(key) or captions.get(p.get("kind"),tr("Concept sketch","Schéma de principe"))
        visual = f'<figure class="art"><img src="../../assets/{diagram(p)}" alt="" width="640" height="360"><figcaption>{e(cap)}</figcaption></figure>'
        extra = ""
        if key == "equipment-monitoring":
            visual = monitor_demo()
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
        story = ""
        for n, (h,t) in enumerate(p["story"]):
            story += f'<section><h2>{e(h)}</h2><p>{e(t)}</p></section>'
            if key == "monocular-robot-depth" and n == 2:
                story += depth_comparison()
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
        tr("Industrial software and equipment engineering at ASE","Informatique industrielle et maintenance des équipements chez ASE"),
        tr("My team at Advanced Semiconductor Engineering supported the stage of chip production where tiny electrical contacts are formed on silicon wafers. In the cleanroom, I installed and set up machines, carried out preventive maintenance and diagnosed electrical and mechanical faults. This included equipment for removing flux residue and for picking and placing individual chips.",
           "Chez Advanced Semiconductor Engineering, mon équipe intervenait à l’étape de fabrication où l’on forme de minuscules contacts électriques sur les plaques de silicium. En salle blanche, j’assurais l’installation, le réglage, la maintenance préventive et le dépannage électrique et mécanique des équipements, notamment les machines de nettoyage des résidus de flux et de placement de puces."))
    work += entry(tr("Industrial software","Informatique industrielle"),
        tr("Monitoring equipment and automating daily work","Superviser les équipements et automatiser les tâches quotidiennes"),
        tr("The monitoring software I developed gave engineers a common history of measurements and alarms across generations of equipment. I also wrote Python applications for the web and desktop. They took repetitive work out of preparing daily reports, checking machine setups and tracking orders for tools.",
           "Le logiciel de supervision que j’ai développé regroupait les mesures et les alarmes de plusieurs générations de machines. Mes applications web et de bureau en Python ont aussi permis d’automatiser une partie du travail quotidien, de la préparation des rapports au suivi des commandes d’outillage en passant par la vérification des réglages."),
        ["equipment-monitoring","engineering-reporting","setup-verification","repair-context","tool-requests","equipment-data-history"])
    work += entry(tr("Computer vision in production","Vision industrielle"),
        tr("Identifying wafers and locating individual chips","Identifier les plaques de silicium et localiser les puces"),
        tr("Before a pick-and-place machine handles a chip, two checks matter. Does the wafer ID match the production record? Can the machine recognise the individual chip? I integrated optical character recognition for the first check and automated parts of the machine’s existing vision setup for the second.",
           "Avant la prise d’une puce, deux contrôles sont nécessaires. L’identifiant de la plaque de silicium correspond-il au dossier de production ? La machine sait-elle repérer la puce ? J’ai intégré la reconnaissance optique de caractères pour le premier contrôle et automatisé une partie du réglage du système de vision pour le second."),
        ["wafer-marking-ocr","vision-teaching"])
    research = entry(tr("Apr – Jul 2026 · Besançon, France","Avril – juillet 2026 · Besançon, France"),
        tr("Robotics and computer vision at FEMTO-ST","Robotique et vision à l’Institut FEMTO-ST"),
        tr("Sara El Oumami and I studied robotic sorting of used injection pens with the ROBIMSS team in the AS2M department. For our trials with whiteboard markers, I trained a YOLOv8 model to isolate each object and calibrated the wrist camera. We used the position and orientation of each marker to guide the Niryo Ned2 gripper.",
           "Avec Sara El Oumami, j’ai étudié le tri robotisé de stylos injecteurs usagés au sein de l’équipe ROBIMSS du département AS2M. Pour nos essais avec des feutres, j’ai entraîné un modèle YOLOv8 à isoler chaque objet et étalonné la caméra au poignet du robot. La position et l’orientation du feutre nous permettaient de guider la pince du Niryo Ned2."))
    research += entry(tr("Experimental validation","Validation expérimentale"),
        tr("Measuring depth error during grasp planning","Mesurer l’erreur de profondeur avant la prise"),
        tr("I paired each colour image with the robot pose and the depth sensor reading in Python. Across 223 target measurements in three test sessions, our correction reduced the mean absolute error of the image-based estimate from 9.82 cm to 1.10 cm relative to the sensor.",
           "En Python, j’ai associé chaque image couleur à la pose du robot et à la mesure du capteur de profondeur. Sur 223 mesures réparties entre trois séances d’essais, notre correction a ramené l’erreur absolue moyenne par rapport au capteur de 9,82 cm à 1,10 cm."),["monocular-robot-depth"])
    awards = entry("2024 · ASE","Outstanding Equipment Engineer in Safety",
        tr("For developing camera software that detects equipment faults and identifies when an operator enters a machine or reaches into it.","Pour la détection d’anomalies et de situations où une personne entre dans la machine ou y passe le bras."),["machine-vision-safeguard"])
    awards += entry(tr("Q4 2023 · ASE Bumping","4ᵉ trimestre 2023 · ASE Bumping"),"Outstanding Engineer Award",
        tr("Recognised for a camera check designed to prevent wafer damage during retraction on flux-cleaning machines.","Pour le contrôle par caméra du retrait des wafers sur les équipements de nettoyage des résidus de flux."),["wafer-retraction"])
    school = entry(tr("2025 – 2027 (expected) · Besançon, France","2025 – diplôme prévu en 2027 · Besançon, France"),
        tr("Master’s in Automation and Robotics · ARMAC","Master Automatique, robotique · parcours ARMAC"),
        tr("At Université Marie et Louis Pasteur in Besançon, I specialise in computer vision and mechatronics with a focus on microtechnologies. My second-year project investigates how to distinguish individual insulin pens in a pile so a robot can target one pen at a time.",
           "À l’Université Marie et Louis Pasteur de Besançon, je me spécialise en vision par ordinateur et en mécatronique, avec une orientation vers les microtechnologies. Mon projet de M2 porte sur la segmentation de stylos à insuline en vrac afin de permettre au robot de les saisir un à un."),["overlapping-object-detection"])
    school += entry(tr("ROBAFIS and Erasmus+ · 2026","ROBAFIS et Erasmus+ · 2026"),
        tr("Mobile robotics in international and university teams","Robotique mobile en équipe"),
        tr("For the ROBAFIS competition, I drew the arena and proposed how to connect the sensors, controller and operator console. In a separate Erasmus+ robotics programme, I helped assemble and program an autonomous mobile robot in MicroPython with an international team.",
           "Pour le concours ROBAFIS, j’ai dessiné l’arène et proposé une interface entre les capteurs, le contrôleur et le poste de commande. Lors d’une formation Erasmus+ en robotique, j’ai aussi participé au montage et à la programmation en MicroPython d’un robot mobile autonome au sein d’une équipe internationale."),["colonyafis","erasmus-mobile-robot"])
    school += entry(tr("2018 – 2022 · Kaohsiung, Taiwan","2018 – 2022 · Kaohsiung, Taïwan"),"I-Shou University",
        tr("I earned a BEng in Intelligent Systems and Automation Engineering with an International Student Scholarship. In 2021, I also studied embedded programming through Shibaura Institute of Technology in Tokyo.",
           "J’ai obtenu un Bachelor of Engineering en systèmes intelligents et automatisation, avec une bourse pour étudiants internationaux. En 2021, j’ai également suivi une formation en programmation embarquée à l’Institut de technologie de Shibaura, à Tokyo."))
    people = entry(tr("ASE · Training","ASE · Formation"),
        tr("Working across languages","Travailler en plusieurs langues"),
        tr("I helped coordinate onboarding and technical training for more than 50 international engineers across teams working in Mandarin and English. I speak English (IELTS 8/9) and Filipino fluently and use French and Mandarin professionally.",
           "J’ai contribué à coordonner l’intégration et la formation technique de plus de 50 ingénieurs internationaux dans des équipes travaillant en mandarin et en anglais. Je parle couramment anglais (IELTS 8/9) et filipino, et j’utilise le français et le mandarin en contexte professionnel."))
    people += entry("I-Shou University · 2020–2021",
        tr("Student leadership","Engagement associatif"),
        tr("I chaired the International Student Union executive board in 2020 and coordinated the university’s first TEDx event the following year.",
           "J’ai présidé le bureau de l’association des étudiants internationaux en 2020, puis coordonné le premier événement TEDx de l’université l’année suivante.") + ' <a href="https://www.ted.com/tedx/events/48111">TEDxIShouUniversity ↗</a>')
    skills = entry(tr("Python · FastAPI · SQL","Python · FastAPI · SQL"),tr("Industrial software","Logiciels industriels"),
        tr("At ASE, I built internal applications and worked with machine data and SQLite databases. I also trained and integrated YOLO models and used PyTorch, OpenCV and optical character recognition for industrial vision.",
           "Chez ASE, j’ai développé des applications internes et travaillé sur les données des machines et les bases SQLite. J’ai aussi entraîné et intégré des modèles YOLO et utilisé PyTorch, OpenCV et la reconnaissance optique de caractères en vision industrielle."))
    skills += entry(tr("ROS 2 · Webots · Fusion 360","ROS 2 · Webots · Fusion 360"),tr("From camera to gripper","De la caméra à la pince"),
        tr("Calibrating the wrist camera gave us the transformation between camera and robot coordinates. That relationship also constrained my mechanical design in Fusion 360: the mount had to keep the camera in the same position while leaving room for its fasteners.",
           "L’étalonnage permettait de passer du repère de la caméra à celui du robot. Cette relation imposait une contrainte mécanique lors de la conception du support sous Fusion 360 : conserver la position de la caméra tout en dégageant les passages de vis."),["wrist-camera-mount"])
    sections = [(tr("Professional experience","Expérience professionnelle"),work),
                (tr("ASE awards","Distinctions chez ASE"),awards),
                (tr("Research internship","Stage de recherche"),research),
                (tr("Education & projects","Formation et projets"),school),
                (tr("Engineering tools","Outils techniques"),skills),
                (tr("Training & leadership","Formation et engagement"),people)]
    experience = f'<section class="intro identity"><figure class="portrait">{photo("portrait","Alfred Rojo",634,684,"../")}</figure><div><p class="eyebrow">Alfred Rojo</p><h1>{menu["experience/"]}</h1><a href="{tr("../","../../")}{cv_path}">{tr("View CV","Voir mon CV")} →</a></div></section>'
    experience += '<nav class="actions" aria-label="' + tr('On this page','Sur cette page') + '">' + "".join(
        f'<a href="#section-{i}">{title}</a>' for i, (title, _) in enumerate(sections)) + '</nav>'
    for i, (title, text) in enumerate(sections):
        experience += f'<section id="section-{i}" class="section background"><h2>{title}</h2><div class="timeline">{text}</div></section>'
    page("experience/",menu["experience/"],role,experience)

    contact = f"""<section class="intro"><p class="eyebrow">Besançon, France</p><h1>{menu["contact/"]}</h1>
<p class="lede">{tr("Have a question about my work or a role you’d like to discuss? You can reach me on LinkedIn in English or French.","Vous souhaitez échanger sur un projet ou me proposer un poste ? Vous pouvez m’écrire sur LinkedIn en français ou en anglais.")}</p>
<div class="actions"><a class="button primary" href="{LINKEDIN}">LinkedIn ↗</a><a class="button" href="{GITHUB}">GitHub ↗</a></div></section>
<section class="section"><h2>Curriculum vitae</h2><div class="actions">
<a class="button" lang="en" href="{tr('', '../../contact/')}cv-en/">English CV</a><a class="button" lang="fr" href="{tr('', '../../contact/')}cv-fr/">CV en français</a></div></section>"""
    page("contact/",menu["contact/"],role,contact)
    if "--portfolio-only" in sys.argv:
        return
    title, focus, h1, jobs, h2, schools, h3, skills, action = CV[lang]
    sections = "".join(f"<section><h2>{e(h)}</h2>" + "".join(f"<h3>{e(t)}</h3><p>{e(d)}</p>" for t,d in entries) + "</section>" for h, entries in [(h1,jobs),(h2,schools)])
    dl = tr("Download PDF","Télécharger le PDF")
    cv = f'<article class="cv"><header class="intro"><p class="eyebrow">{e(title)}</p><h1>Alfred Rojo</h1><p class="lede">{e(focus)}</p><a href="{LINKEDIN}">LinkedIn</a> · <a href="{GITHUB}">GitHub</a><div class="actions"><a class="button primary" href="Alfred_Rojo_CV_{lang.upper()}.pdf" download>{dl}</a><button type="button" class="button print" hidden>{e(action)}</button></div></header>{sections}<section><h2>{e(h3)}</h2><p>{e(skills)}</p></section></article>'
    page(cv_path,title,focus,cv)


if __name__ == "__main__":
    translate_diagrams()
    render("en")
    render("fr")
