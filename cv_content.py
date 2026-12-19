"""Public CV copy shared by the website and the two A4 downloads."""

TEDX = "https://www.ted.com/tedx/events/48111"

EN = {
    "headline": "Robotics, computer vision and industrial automation",
    "summary": (
        "For three years at ASE in Taiwan, I built software for the semiconductor machines I maintained. "
        "My work on machine vision earned two engineering awards for wafer protection and personnel safety. "
        "I’m completing a master’s in Automation and Robotics, specialising in computer vision and mechatronics. "
        "At FEMTO-ST, I used a wrist camera to guide a robot’s gripper."
    ),
    "sections": [
        ("industry", "Professional experience", [
            dict(title="Industrial Software Engineer", date="Aug 2022 - Aug 2025",
                 place="Advanced Semiconductor Engineering (ASE) · Bumping Department · Kaohsiung, Taiwan",
                 bullets=[
                     "Built a monitoring system that brought alarms from different generations of machines into one view. Engineers received alerts when operating conditions went out of range.",
                     "Installed and serviced wafer-bumping equipment in the cleanroom. Diagnosed and repaired electrical and mechanical faults on flux-cleaning and die pick-and-place machines.",
                     "Automated daily reports in Python. The software gathered production files, flagged missing inputs and highlighted exceptions for engineers to investigate.",
                     "Added a camera check to help prevent wafer breakage on a flux-cleaning machine whose sensors sometimes missed retraction faults.",
                     "Used optical character recognition (OCR) to match wafer IDs to production records and automated recipe updates on pick-and-place machines to reduce manual input.",
                     "Built Python desktop and web applications with databases to track tooling requests and send daily production updates by email.",
                 ],
                 links=[("Equipment monitoring", "equipment-monitoring"), ("Daily reports", "engineering-reporting"), ("Wafer inspection", "wafer-marking-ocr")]),
        ]),
        ("research", "Research internship", [
            dict(title="Robotics and Computer Vision Intern", date="Apr - Jul 2026",
                 place="FEMTO-ST Institute · AS2M Department, ROBIMSS team · Besançon, France",
                 bullets=[
                     "Developed a vision-guided picking system with a research partner. We tested a six-axis Niryo Ned2 on piles of whiteboard markers to simulate sorting used injection pens.",
                     "Trained a YOLO segmentation model, calibrated the wrist camera against the robot and used visual feedback to align the gripper. A RealSense D435 supplied depth for physical picks.",
                     "Built Python tools to compare MoGe-2 depth estimates from single images with RealSense measurements. For 223 distance estimates at the motion-planning stage, a correction fitted to earlier data reduced mean absolute error from 9.82 cm to 1.10 cm.",
                 ],
                 links=[("Experiment and robot video", "monocular-robot-depth")]),
        ]),
        ("education", "Education", [
            dict(title="Master’s in Automation and Robotics (ARMAC)", date="2025 - 2027 (expected)",
                 place="Université Marie et Louis Pasteur · Besançon, France",
                 text="Second year (M2) · Computer vision and mechatronics, with a focus on microtechnologies. Projects in robotic manipulation, embedded control and mechanical design."),
            dict(title="BEng in Intelligent Systems and Automation Engineering", date="2018 - 2022",
                 place="I-Shou University · Kaohsiung, Taiwan",
                 text="International Student Scholarship · GPA 3.51/4.00"),
        ]),
        ("projects", "Selected robotics projects", [
            dict(title="Separating overlapping insulin pens", date="Master’s project",
                 text="When two pens crossed, the model sometimes assigned part of one to the other. I built tools to correct detection boxes and segmentation masks independently.",
                 links=[("Instance segmentation", "overlapping-object-detection")]),
            dict(title="Wrist-camera mount", date="Mechanical design",
                 text="Corrected a blocked screw passage in the 3D model of the camera mount. Checked the exported mesh for clearance while preserving the camera’s position relative to the gripper.",
                 links=[("CAD and print checks", "wrist-camera-mount")]),
            dict(title="Robot and operator interfaces", date="ROBAFIS · ColonyAFIS",
                 text="Drew the competition arena and proposed a MegaPi port map and Bluetooth messages for the robot and its operator console. Our team used Webots to rehearse missions, including stop and resume commands.",
                 links=[("Robot integration", "colonyafis")]),
            dict(title="Autonomous mobile robot", date="Erasmus+ · 2026",
                 text="Assembled and programmed a mobile robot in an international team. Used MicroPython to connect sensor readings to actuator commands for navigation and path-planning challenges."),
        ]),
        ("awards", "Engineering awards", [
            dict(title="Outstanding Equipment Engineer in Safety", date="ASE · 2024",
                 text="ASE’s Machine Technology and Safety Competition recognised my work on camera detection of equipment anomalies and people reaching into older machines.",
                 links=[("Personnel safety", "machine-vision-safeguard")]),
            dict(title="Outstanding Engineer Award", date="ASE Bumping · Q4 2023",
                 text="Recognised for adding a second check on wafer retraction during flux cleaning.",
                 links=[("Wafer protection", "wafer-retraction")]),
        ]),
        ("skills", "Technical skills", [
            dict(label="Software and data", text="Python, FastAPI, SQL, SQLite, NumPy, pandas, C++, Git, Docker"),
            dict(label="Computer vision", text="OpenCV, PyTorch, CUDA, YOLO, instance segmentation, OCR, depth estimation"),
            dict(label="Robotics", text="ROS 2, hand-eye calibration, visual servoing, NVIDIA Jetson, Webots, MATLAB, Fusion 360"),
            dict(label="Manufacturing", text="MES, SECS/GEM, machine integration, fault diagnosis, preventive maintenance, 5S"),
        ]),
        ("leadership", "Training and leadership", [
            dict(label="ASE", text="Coordinated onboarding and technical training for more than 50 international engineers across Mandarin- and English-speaking teams."),
            dict(label="2021", text="Head coordinator for I-Shou University’s first TEDx event.", links=[("TEDxIShouUniversity", TEDX)]),
            dict(label="2021", text="Introduction to Embedded Programming, Shibaura Institute of Technology, Tokyo."),
            dict(label="2020", text="Executive Board President, I-Shou University International Student Union."),
        ]),
        ("languages", "Languages", [
            dict(text="English (fluent, IELTS 8.0/9) and Filipino (fluent) · French and Mandarin Chinese (professional proficiency)"),
        ]),
    ],
}


FR = {
    "headline": "Robotique, vision par ordinateur et automatisation industrielle",
    "summary": (
        "Chez ASE à Taïwan, j’ai développé pendant trois ans des logiciels pour les équipements de production de semi-conducteurs dont j’assurais la maintenance. "
        "Mes travaux en vision industrielle pour protéger les wafers et les opérateurs m’ont valu deux prix. "
        "Après un stage de recherche en robotique à l’Institut FEMTO-ST, je poursuis mon M2 en automatique et robotique, spécialité vision par ordinateur et mécatronique."
    ),
    "sections": [
        ("industry", "Expérience professionnelle", [
            dict(title="Ingénieur en logiciels industriels", date="Août 2022 - août 2025",
                 place="Advanced Semiconductor Engineering (ASE) · Département Bumping · Kaohsiung, Taïwan",
                 bullets=[
                     "Développement d’un logiciel de supervision pour centraliser les alarmes de plusieurs générations de machines et alerter les ingénieurs en cas de dépassement des seuils.",
                     "Installation et maintenance en salle blanche. Dépannage électrique et mécanique des équipements de nettoyage des résidus de flux et de placement de puces.",
                     "Automatisation en Python des rapports quotidiens : collecte des fichiers de production, signalement des données manquantes et mise en évidence des anomalies à examiner.",
                     "Ajout d’un contrôle par caméra pour repérer les défauts de retrait des plaques de silicium (wafers) non détectés par les capteurs de la machine et limiter les risques de casse.",
                     "Lecture des marquages des wafers par reconnaissance optique de caractères (OCR), comparaison avec les données de production et mise à jour automatique des recettes de placement.",
                     "Développement en Python d’applications web et de bureau avec bases de données pour suivre les commandes d’outillage et envoyer les bilans de production par courriel.",
                 ],
                 links=[("Supervision", "equipment-monitoring"), ("Rapports automatisés", "engineering-reporting"), ("Contrôle des wafers", "wafer-marking-ocr")]),
        ]),
        ("research", "Stage de recherche", [
            dict(title="Stagiaire en robotique et vision par ordinateur", date="Avril - juillet 2026",
                 place="Institut FEMTO-ST · Département AS2M, équipe ROBIMSS · Besançon, France",
                 bullets=[
                     "Développement en binôme d’un système de dévracage avec un robot six axes Niryo Ned2. Des feutres ont servi à simuler le tri de stylos injecteurs usagés.",
                     "Entraînement d’un modèle de segmentation YOLO, étalonnage main-œil et alignement de la pince par asservissement visuel. La RealSense D435 fournissait la profondeur lors des essais de prise.",
                     "Comparaison en Python des profondeurs estimées par MoGe-2 à partir d’une image avec les mesures RealSense. Sur 223 estimations de distance à la cible, une correction ajustée sur des données antérieures a réduit l’erreur absolue moyenne de 9,82 cm à 1,10 cm.",
                 ],
                 links=[("Expérience et vidéo du robot", "monocular-robot-depth")]),
        ]),
        ("education", "Formation", [
            dict(title="Master Automatique, robotique - parcours ARMAC", date="2025 - 2027 (prévu)",
                 place="Université Marie et Louis Pasteur · Besançon, France",
                 text="Vision par ordinateur et mécatronique appliquées aux microtechnologies. Projets en manipulation robotique, commande embarquée et conception mécanique."),
            dict(title="Bachelor en systèmes intelligents et automatisation", date="2018 - 2022",
                 place="I-Shou University · Kaohsiung, Taïwan",
                 text="Bachelor of Engineering · Bourse pour étudiants internationaux · Moyenne : 3,51/4,00"),
        ]),
        ("projects", "Projets en robotique", [
            dict(title="Distinguer des stylos à insuline superposés", date="Projet de master",
                 text="Lorsque deux stylos se croisent, le modèle peut attribuer une partie de l’un à l’autre. J’ai créé des outils pour corriger séparément les boîtes de détection et les masques de segmentation.",
                 links=[("Segmentation d’instances", "overlapping-object-detection")]),
            dict(title="Support de caméra au poignet", date="Conception mécanique",
                 text="Correction d’un passage de vis obstrué dans le modèle 3D. Vérification du dégagement sur le maillage exporté, sans déplacer la caméra par rapport à la pince.",
                 links=[("Contrôle du modèle 3D", "wrist-camera-mount")]),
            dict(title="Interface entre le robot et le poste de commande", date="ROBAFIS · ColonyAFIS",
                 text="J’ai dessiné l’arène et proposé une affectation des ports du contrôleur MegaPi ainsi qu’un format de messages Bluetooth. L’équipe a simulé les missions dans Webots, notamment les commandes d’arrêt et de reprise.",
                 links=[("Intégration du robot", "colonyafis")]),
            dict(title="Robot mobile autonome", date="Erasmus+ · 2026",
                 text="Montage et programmation d’un robot mobile en équipe internationale. En MicroPython, j’ai relié les mesures des capteurs aux commandes des actionneurs pour des exercices de navigation et de planification de trajectoire."),
        ]),
        ("awards", "Distinctions", [
            dict(title="Outstanding Equipment Engineer in Safety", date="ASE · 2024",
                 text="Prix du concours Machine Technology and Safety pour la détection par caméra d’anomalies et de gestes à risque, comme le passage d’un bras dans une machine.",
                 links=[("Sécurité des personnes", "machine-vision-safeguard")]),
            dict(title="Outstanding Engineer Award", date="ASE Bumping · T4 2023",
                 text="Prix du département pour le contrôle du retrait des wafers lors du nettoyage des résidus de flux.",
                 links=[("Protection des wafers", "wafer-retraction")]),
        ]),
        ("skills", "Compétences techniques", [
            dict(label="Logiciels et données", text="Python, FastAPI, SQL, SQLite, NumPy, pandas, C++, Git, Docker"),
            dict(label="Vision", text="OpenCV, PyTorch, CUDA, YOLO, segmentation d’instances, OCR, estimation de profondeur"),
            dict(label="Robotique", text="ROS 2, étalonnage main-œil, asservissement visuel, NVIDIA Jetson, Webots, MATLAB, Fusion 360"),
            dict(label="Industrie", text="MES, SECS/GEM, intégration de machines, diagnostic de pannes, maintenance préventive, 5S"),
        ]),
        ("leadership", "Responsabilités et formations complémentaires", [
            dict(label="ASE", text="Coordination de l’intégration et de la formation technique de plus de 50 ingénieurs internationaux dans des équipes travaillant en mandarin et en anglais."),
            dict(label="2021", text="Coordination du premier événement TEDx de l’université I-Shou.", links=[("TEDxIShouUniversity", TEDX)]),
            dict(label="2021", text="Initiation à la programmation embarquée, Shibaura Institute of Technology, Tokyo."),
            dict(label="2020", text="Président du bureau de l’association des étudiants internationaux de l’université I-Shou."),
        ]),
        ("languages", "Langues", [
            dict(text="Anglais courant (IELTS 8/9) et filipino courant · Français et mandarin professionnels"),
        ]),
    ],
}

CV = {"en": EN, "fr": FR}
