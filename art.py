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

# Small multiples: these sketches explain concepts, never measured values.
def sketch(slug, title, drawing, caption):
    svg(slug, t(33,46,title,lime,19)+path("M33 66H607M33 293H607")+drawing+t(33,332,caption,pale,17))

def dot(x,y):
    return circle(x,y,7,cyan,cyan)

def label(x,y,s):
    return t(x,y,s,pale,18,"middle")

wafer = circle(164,177,83,cyan,"#203938")+circle(164,177,74,cyan)
sketch("wafer-retraction","WAFER HANDLING",wafer+circle(475,177,82,lime)+
       path("M273 177H365l-17 -14m17 14l-17 14",lime,4)+label(164,183,"Start")+label(475,183,"Retracted"),
       "Has the disc reached the expected position?")
sketch("wafer-marking-ocr","IDENTITY CHECK",wafer+box(108,155,112,44,cyan)+label(164,184,"A–037")+
       path("M250 177H381",lime,3,"none","6 7")+box(383,115,180,127,lime)+label(473,156,"Record")+label(473,204,"A–037"),
       "Read the marking, then compare it with the record.")
sketch("vision-teaching","VISION SETUP",
       "".join(box(x,y,56,56,cyan if x!=278 or y!=116 else lime,"#243d40",4) for x in range(138,503,70) for y in (116,186))+
       path("M306 87V201M235 144H377",lime,2)+circle(306,144,43,lime),
       "Teach a reference position and verify alignment.")

def workflow(slug,title,steps,caption):
    body = path("M70 166H558",cyan,2,"none","6 5")
    for i,step in enumerate(steps):
        x=119+i*201
        body += box(x-86,117,172,116,cyan if i<2 else lime)+t(x,158,"0"+str(i+1),lime,18,"middle")+label(x,200,step)
    sketch(slug,title,body,caption)

workflow("engineering-reporting","DAILY REPORT",["Machine files","Parse & flag","Review"],"Missing data stays visible in the editable report.")
workflow("setup-verification","SETUP CHECKLIST",["Collect","Check gaps","Setup record"],"Which prerequisites still need attention?")
workflow("repair-context","REPAIR RECORD",["Alarm","Event history","Repair notes"],"Attach the sequence of events to the diagnosis.")
workflow("tool-requests","REQUEST HISTORY",["Request","Update","Notify"],"One shared record follows each request.")
workflow("equipment-data-history","FAULT INVESTIGATION",["Logs","Inspections","Trends"],"Compare recurring events across records.")

sketch("erasmus-mobile-robot","MOBILE ROBOT",path("M132 220H291V128H515",lime,4,"none","7 8")+
       box(79,184,95,72,cyan)+box(98,170,55,14)+box(98,256,55,14)+path("M176 220l60 -30v60Z",cyan)+
       box(211,95,45,72,pink)+box(341,174,111,77,pink)+circle(515,128,23,lime)+dot(515,128),
       "Connect sensor readings to the next turn.")
sketch("colonyafis","MISSION REHEARSAL",box(68,94,311,173,cyan, r=0)+
       path("M110 223V132H224V218H334V122",lime,4,"none","7 8")+dot(110,223)+dot(334,122)+
       path("M441 125l22 12-22 12ZM441 179v20M455 179v20M440 239h25l-9 -10m9 10l-9 10",cyan,4)+
       label(526,144,"Start")+label(526,196,"Pause")+label(526,246,"Resume"),
       "Test operator commands in a virtual arena.")

sketch("scara-characterization","PNEUMATIC JOINT",
       path("M148 231L305 179L470 113",cyan,18)+path("M305 179L473 239",lime,5,"none","6 8")+
       path("M408 139Q427 181 408 214",pink,3)+circle(148,231,28,lime,"#203938")+circle(305,179,22,lime,"#203938")+
       label(511,119,"A")+label(511,245,"B"),"Compare joint angle as pressure rises and falls.")
base=path("M95 107V257",pale,8)
sketch("emio-soft-robot","FLEXIBLE LEG",base+path("M98 153Q364 98 511 250",cyan,8)+
       path("M98 153Q318 229 511 250",lime,4,"none","6 8")+dot(98,153)+dot(252,140)+dot(393,170)+dot(511,250),
       "Same endpoint, different shape along the leg.")
sketch("soft-manipulator","REACHABLE SPACE",path("M227 263Q94 85 323 91Q517 90 493 265Z",cyan,2,"#203938")+
       path("M308 263Q303 162 428 152",lime,12)+path("M208 162Q326 108 428 152",pink,3,"none","5 6")+
       dot(208,162)+dot(428,152),"Plan a tip path inside the reachable region.")
def gear(x,y,r,n,c):
    return circle(x,y,r,c)+circle(x,y,r*.36,c)+"".join(
        f'<g transform="translate({x} {y}) rotate({i*360/n})">'+path(f"M0 {-r}v-10",c,12)+"</g>" for i in range(n))
sketch("printed-gears","GEAR TRAIN",gear(249,182,78,24,cyan)+gear(381,182,40,12,lime)+
       path("M249 182H381",pale,2,"none","4 6"),"Tooth counts set the ratio. Shaft spacing sets fit.")
sketch("topology-optimization","CANTILEVER",base+path("M99 113H494V245H99",faint,2,"none","5 6")+
       path("M102 119L273 239L493 179L273 119L102 239M273 119V239",cyan,10)+
       path("M493 92V162l-12 -14m12 14l12 -14",pink,4),"Where can material be removed under a given load?")
sketch("shape-memory-wire","THERMAL ACTUATOR",path("M85 99H558",pale,5)+path("M173 100V214",cyan,4)+
       path("M463 100V159",pink,4)+box(132,214,82,48,cyan)+box(422,159,82,48,pink)+
       path("M314 235V178l-12 14m12 -14l12 14",lime,3)+label(239,151,"Cool")+label(391,151,"Hot"),
       "Compare how far the load moves at different speeds.")
sketch("piezo-unimorph","PIEZOELECTRIC BENDING",base+path("M98 178H533",faint,2,"none","6 5")+
       path("M98 178Q331 178 527 106",cyan,8)+path("M98 189Q331 189 527 117",lime,7)+
       path("M98 178Q331 178 527 254",pink,3,"none","7 5"),"Track the tip as the voltage changes direction.")
