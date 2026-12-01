#!/usr/bin/env python3
"""Rebuild original portfolio illustrations; no external source material."""
from pathlib import Path
from xml.sax.saxutils import escape

D = Path(__file__).resolve().parent / "docs" / "assets"
lime, cyan, pink, pale, faint = "#d9fc91", "#83dcd4", "#ffa58e", "#eef4e6", "#9ab5ad"

def el(name, **attrs):
    return "<"+name+" "+" ".join(f'{k.replace("_","-")}="{v}"' for k,v in attrs.items())+"/>"

def path(d, stroke=faint, sw=2, fill="none", dash="none"):
    return el("path", d=d, fill=fill, stroke=stroke, stroke_width=sw, stroke_dasharray=dash, stroke_linecap="round", stroke_linejoin="round")

def box(x,y,w,h, stroke=faint, fill="#192a2d", r=12):
    return el("rect",x=x,y=y,width=w,height=h,rx=r,fill=fill,stroke=stroke,stroke_width=2)

def circle(x,y,r,stroke,fill="none"):
    return el("circle",cx=x,cy=y,r=r,stroke=stroke,stroke_width=2,fill=fill)

def t(x,y,s,c=faint,size=17, anchor="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{c}" font-family="ui-monospace, monospace" font-size="{size}">{escape(s)}</text>'

def svg(name, content, h=360):
    (D / f"{name}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="{h}" viewBox="0 0 640 {h}"><defs><pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#304544" stroke-width="1"/></pattern></defs><rect width="640" height="{h}" fill="#152225"/><rect width="640" height="{h}" fill="url(#grid)"/>{content}</svg>\n', encoding="utf-8")

svg("hero",
    t(32,46,"MANUFACTURING / ROBOTIC PERCEPTION", lime,18) +
    path("M32 65H608") + path("M32 469H608") +
    circle(129,195,57,cyan,"#203938") + circle(129,195,45,cyan) +
    path("M90 172h78m-81 19h85m-84 19h83m-73 19h61m-58 -75v83m18 -85v87m19 -87v87m18 -81v78",cyan,1) +
    path("M202 195H243V297H273",cyan,2,dash="5 6") +
    path("M104 429H529",faint,2) + box(143,389,163,40,lime,"#293e31") +
    path("M218 389L253 280 363 181 460 226",lime,31) +
    path("M218 389L253 280 363 181 460 226", "#31483b", 25) +
    "".join(circle(x,y,16,lime,"#172628") for x,y in [(218,389),(253,280),(363,181),(460,226)]) +
    box(449,236,48,31,cyan,"#1b3338",6) + path("M465 267l-10 18v12m23 -30 11 18v12",lime,4) +
    path("M459 271L397 418m93 -146 50 146",cyan,2,dash="7 7") +
    el("rect",x=430,y=384,width=69,height=23,rx=5,fill="#85d7cd",transform="rotate(-13 465 395)") +
    path("M432 372H418v14m80 -14h14v14m-80 31h-14v-14m80 14h14v-14",lime,2) +
    t(83,273,"WAFER",cyan,16) + t(425,451,"GRASP TARGET",lime,15) +
    t(34,510,"01 / EQUIPMENT",cyan,14) + t(243,510,"02 / PERCEPTION",cyan,14) + t(453,510,"03 / MOTION",cyan,14), 550)

svg("safeguard",
    t(28,38,"VISION SAFEGUARD",lime,18) + box(51,99,140,82,cyan) +
    t(120,147,"CAMERA",cyan,17,"middle") +
    path("M190 115L290 67M190 163L290 274",cyan,2,dash="5 6") +
    box(290,64,302,215,faint,"#182e31") +
    path("M310 102h258m-258 136h258",faint,2) +
    box(314,139,112,72,lime,"#314535") + circle(371,176,16,lime) +
    path("M469 198v-41q11-20 23 0v17l11-13q12-9 16 4l-2 14 14-8q11-3 15 7l-6 28-22 23h-35Z",pink,3) +
    t(312,261,"EQUIPMENT",lime,17) + t(457,261,"PERSONNEL",pink,17) +
    t(29,326,"ILLUSTRATIVE · NOT A FACTORY IMAGE",faint,15))

svg("depth",
    t(28,38,"SAME VIEW, TWO DEPTH PATHS",lime,18) +
    box(29,135,138,88,cyan) + t(97,168,"RGB",cyan,22,"middle") + t(97,197,"OBJECT MASK",faint,13,"middle") +
    path("M167 180h31v-72h32m-32 72v73h32",cyan) +
    box(231,66,182,85,lime) + t(322,104,"MONOCULAR",lime,18,"middle") + t(322,130,"ESTIMATE",faint,15,"middle") +
    box(231,211,182,85,cyan) + t(322,249,"REALSENSE",cyan,18,"middle") + t(322,275,"REFERENCE",faint,15,"middle") +
    path("M413 109h31v71h33m-64 71h31v-71",faint) +
    box(478,136,135,87,pink) + t(546,175,"COMPARE",pink,17,"middle") + t(546,199,"DISTANCE",faint,15,"middle") +
    t(29,328,"ILLUSTRATIVE METHOD SCHEMATIC",faint,15))

svg("monitor",
    t(28,38,"EQUIPMENT EVENTS / ONE VIEW",lime,18) +
    "".join(box(34,y,137,51,cyan) + t(51,y+32,m,cyan,16) + path(f"M171 {y+25}H201V177H233",cyan) for y,m in [(72,"MACHINE A"),(146,"MACHINE B"),(220,"MACHINE C")]) +
    box(234,72,370,208,faint,"#1c3031") + t(255,111,"EVENTS",lime,22) +
    path("M253 125H582m-329 45h329m-329 43h329",faint,1) +
    t(255,155,"09:14   B   State changed",pale,16) + t(255,199,"09:16   C   Alert raised",pink,16) + t(255,242,"09:22   A   Check logged",pale,16) +
    t(29,329,"ILLUSTRATION · FICTIONAL EVENTS",faint,15))

def pen(x,y,angle,c):
    return f'<g transform="translate({x} {y}) rotate({angle})">' + box(-135,-17,270,34,c,"#233638",15) + path("M-91 -15v30m184 -30v30",c,2) + path("M-76 -7h156",c,2) + "</g>"

svg("pens",t(28,38,"ONE OUTLINE PER OBJECT",lime,18) +
    pen(305,153,-19,pink)+pen(339,199,21,cyan)+pen(271,205,-41,lime) +
    t(29,329,"ILLUSTRATIVE OVERLAP · NO MODEL OUTPUT",faint,15))

svg("mount",t(28,38,"VERIFY THE EXPORTED PART",lime,18) +
    t(100,103,"EARLIER SECTION",pink,17) + t(394,103,"REVISED SECTION",lime,17) +
    path("M68 142h74v120h-74zM173 142h74v120h-74zM142 201h31v33h-31z",pink,2,"#503530") +
    path("M380 142h74v120h-74zM485 142h74v120h-74z",lime,2,"#334a39") +
    path("M157 129v62m312 -62v149",cyan,3,dash="7 7") +
    t(83,298,"BLOCKED PASSAGE",pink,15) + t(395,298,"THROUGH PASSAGE",lime,15))

svg("travel",t(28,38,"OBSERVATIONS / INFERRED TRIP",lime,18) +
    path("M84 190H549",cyan,3,dash="7 8") +
    circle(119,190,10,cyan,cyan)+circle(319,190,10,lime,lime)+circle(512,190,10,cyan,cyan) +
    t(119,233,"MAY 03",cyan,16,"middle")+t(319,233,"MAY 05",lime,16,"middle")+t(512,233,"MAY 07",cyan,16,"middle") +
    t(28,327,"ILLUSTRATION · FICTIONAL TRAVEL DATA",faint,15))

svg("intake",t(28,38,"AN ESTIMATE YOU CAN CORRECT",lime,18) +
    box(45,133,156,91,cyan)+box(241,133,156,91,lime)+box(437,133,156,91,pink) +
    path("M201 178h40m156 0h40",faint) +
    t(123,185,"DESCRIBE",cyan,19,"middle")+t(319,185,"ESTIMATE",lime,19,"middle")+t(515,185,"EDIT",pink,19,"middle") +
    t(28,327,"ILLUSTRATIVE WORKFLOW · NOT A SCREENSHOT",faint,15))
