#!/usr/bin/env python3
"""Rebuild original portfolio illustrations; no external source material."""
from pathlib import Path
from xml.sax.saxutils import escape

D = Path(__file__).resolve().parent / "docs" / "assets"
lime, cyan, pink, pale, faint = "#d6eeff", "#80c9ff", "#ffbf71", "#eef4e6", "#9ab5ad"

def el(name, **attrs):
    return "<"+name+" "+" ".join(f'{k.replace("_","-")}="{v}"' for k,v in attrs.items())+"/>"

def path(d, stroke=faint, sw=2, fill="none", dash="none"):
    return el("path", d=d, fill=fill, stroke=stroke, stroke_width=sw, stroke_dasharray=dash, stroke_linecap="round", stroke_linejoin="round")

def box(x,y,w,h, stroke=faint, fill="#173054", r=12):
    return el("rect",x=x,y=y,width=w,height=h,rx=r,fill=fill,stroke=stroke,stroke_width=2)

def circle(x,y,r,stroke,fill="none"):
    return el("circle",cx=x,cy=y,r=r,stroke=stroke,stroke_width=2,fill=fill)

def t(x,y,s,c=faint,size=17, anchor="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{c}" font-family="ui-monospace, monospace" font-size="{size}">{escape(s)}</text>'

def svg(name, content, h=360):
    (D / f"{name}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="{h}" viewBox="0 0 640 {h}"><defs><pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#203956" stroke-width="1"/></pattern></defs><rect width="640" height="{h}" fill="#10213b"/><rect width="640" height="{h}" fill="url(#grid)"/>{content}</svg>\n', encoding="utf-8")

svg("hero",
    t(32,46,"MANUFACTURING / ROBOTIC PERCEPTION", lime,18) +
    path("M32 65H608") + path("M32 469H608") +
    circle(129,195,57,cyan,"#183463") + circle(129,195,45,cyan) +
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
    box(290,64,302,215,faint,"#173054") +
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
    box(234,72,370,208,faint,"#173054") + t(255,111,"EVENTS",lime,22) +
    path("M253 125H582m-329 45h329m-329 43h329",faint,1) +
    t(255,155,"09:14   B   State changed",pale,16) + t(255,199,"09:16   C   Alert raised",pink,16) + t(255,242,"09:22   A   Check logged",pale,16) +
    t(29,329,"ILLUSTRATION · FICTIONAL EVENTS",faint,15))

def pen(x,y,angle,c):
    return f'<g transform="translate({x} {y}) rotate({angle})">' + box(-135,-17,270,34,c,"#214376",15) + path("M-91 -15v30m184 -30v30",c,2) + path("M-76 -7h156",c,2) + "</g>"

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

wafer = circle(164,177,83,cyan,"#183463")+circle(164,177,74,cyan)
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
       path("M408 139Q427 181 408 214",pink,3)+circle(148,231,28,lime,"#183463")+circle(305,179,22,lime,"#183463")+
       label(511,119,"A")+label(511,245,"B"),"Compare joint angle as pressure rises and falls.")
base=path("M95 107V257",pale,8)
sketch("emio-soft-robot","FLEXIBLE LEG",base+path("M98 153Q364 98 511 250",cyan,8)+
       path("M98 153Q318 229 511 250",lime,4,"none","6 8")+dot(98,153)+dot(252,140)+dot(393,170)+dot(511,250),
       "Same endpoint, different shape along the leg.")
sketch("soft-manipulator","REACHABLE SPACE",path("M227 263Q94 85 323 91Q517 90 493 265Z",cyan,2,"#183463")+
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

# Text-free editorial covers. Geometry is illustrative; no factory data.
navy, blue, ice, white, amber = "#10213b", "#205ad4", "#dbe9ff", "#ffffff", "#ffb758"

def cover(name, bg, shapes):
    base = el("rect",width=640,height=360,fill=bg)
    (D / f"cover-{name}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 360">{base}{shapes}</svg>\n')

def corners(x,y,w,h,c):
    return path(f"M{x+28} {y}h-28v28m0 {h-56}v28h28m{w-56} 0h28v-28m0 -{h-56}v-28h-28",c,4)

def grid(c):
    return path("".join(f"M{x} 0v360" for x in range(0,641,32))+"".join(f"M0 {y}h640" for y in range(0,361,32)),c,1)

# Access area: camera, field of view, and a reach across a machine boundary.
cover("safeguard",navy,grid("#1b3150")+
    path("M172 153L523 34V326L172 207Z","#588cef",2,"#1c4381")+
    path("M171 180H504","#739fea",2,dash="5 8")+
    box(68,140,97,80,ice,white,9)+box(147,148,35,64,navy,blue,5)+
    path("M88 220v40h64",white,9)+circle(91,159,6,blue,blue)+
    "".join(path(f"M{x} 189v14",navy,3) for x in range(89,130,9))+
    path("M354 48V312",amber,3,dash="10 9")+
    path("M641 147H494L449 118Q437 111 419 111H324C301 111 300 140 324 140H382L254 154C232 157 234 184 256 184L338 179L267 189C244 193 251 219 272 216L347 211L298 220C280 224 284 248 306 246L394 241L452 233L495 215H641",ice,3,"#dbe9ff")+
    path("M517 134H640V228H517Z",white,3,blue)+
    corners(211,83,276,194,amber)+circle(354,180,8,amber,amber))

# Machine histories converge into one event stream.
def machine(y):
    return (box(60,y,128,68,navy,white,7)+box(73,y+11,65,45,navy,ice,3)+
        circle(105,y+33,15,blue,white)+circle(158,y+20,5,blue,blue)+
        path(f"M148 {y+39}h22m-22 8h22",navy,3))

cover("monitor","#deebff",grid("#cfe0fd")+
    path("M169 78H228V282H169M169 180H325",blue,4)+
    "".join(machine(y) for y in [44,146,248])+circle(228,180,9,blue,white)+
    box(286,58,303,245,navy,navy,14)+
    "".join(circle(311+i*16,80,4,ice,ice) for i in range(3))+
    path("M303 102H570",ice,1)+
    "".join(circle(319,135+33*i,6,c,c)+path(f"M344 {135+33*i}h{length}M526 {135+33*i}h33",c,6) for i,(c,length) in enumerate([(ice,119),(amber,155),(ice,89),(ice,128),(ice,100)])))

def rover():
    return (box(370,84,163,192,white,navy,14)+
        "".join(box(x,y,26,63,ice,blue,6) for x in [354,522] for y in [100,201])+
        box(401,112,101,135,ice,"#224579",7)+
        "".join(circle(x,y,5,white) for x in [415,487] for y in [126,233])+
        box(430,154,44,52,white,navy,3)+
        "".join(path(f"M422 {y}h8m44 0h8",white,3) for y in range(161,205,10))+
        path("M411 84V39H428M491 84V39H474",white,8))
cover("colonyafis","#1446a8",grid("#2354b2")+rover()+
    box(55,111,163,114,white,navy,9)+path("M136 225v22m-40 0h80",white,7)+
    path("M73 169h25l11 -21 18 49 17 -68 17 40h37",amber,4)+
    path("M242 143H324l-13 -12m13 12l-13 12M324 196H242l13 12m-13 -12l13 -12",ice,4))

# Two wafer use cases: physical motion and identity.
def disc(x):
    return (circle(x,180,125,ice,blue)+circle(x,180,116,white,navy)+
        "".join(path(f"M{x-i} {180-j}v{2*j}M{x-j} {180+i}h{2*j}", "#6fa2ff",2)
                for i in range(-96,97,24) for j in [int((114**2-i*i)**.5)]))
cover("wafer-retraction",navy,grid("#1b3150")+circle(419,180,125,ice)+disc(208)+
      path("M299 180H469l-29 -29m29 29l-29 29",amber,8))
cover("wafer-marking-ocr","#e9f1ff",disc(214)+box(220,131,312,98,white,white,8)+
      corners(208,120,336,119,blue)+t(372,197,"A–037",navy,48,"middle")+
      path("M496 178l12 12 29 -33",blue,7))
cover("pens",navy,grid("#1b3150")+pen(305,148,-19,amber)+pen(339,197,21,cyan)+pen(271,205,-41,white)+corners(153,77,337,222,cyan))
cover("mount","#e9f1ff",
    path("M78 96h74v153h-74zM190 96h74v153h-74zM152 180h38v38h-38z",navy,3,"#b2c9eb")+
    path("M371 96h74v153h-74zM483 96h74v153h-74z",navy,3,"#b2c9eb")+
    path("M171 61v107m293 -107v235m-12 -14l12 14 12 -14",blue,5)+
    path("M153 181h36v36h-36z",navy,2,amber)+path("M298 172h42l-14 -14m14 14l-14 14",navy,4))
cover("engineering-reporting",navy,grid("#1b3150")+
    "".join(box(x,y,143,187,white,blue,6)+path(f"M{x+23} {y+35}h78m-78 25h90m-90 25h64",ice,5) for x,y in [(62,58),(93,89),(124,120)])+
    path("M292 179h49l-14 -14m14 14l-14 14",white,4)+box(369,60,206,238,ice,white,9)+
    "".join(box(394,y,18,18,blue,c,2)+path(f"M435 {y+9}h98",navy,6) for y,c in [(103,ice),(147,ice),(191,amber),(235,ice)]))

cover("vision-teaching",blue,grid("#3269d2")+
      "".join(box(x,y,58,58,ice,navy,3) for x in range(138,512,78) for y in (72,150,228))+
      corners(201,135,88,88,amber)+path("M245 108V250M174 179H316",white,3))
cover("erasmus-mobile-robot",navy,grid("#1b3150")+
      '<g transform="translate(-174 50) scale(.7)">'+rover()+'</g>'+
      path("M218 180H310V80H518V236",cyan,5,dash="9 10")+
      box(369,142,72,125,white,blue,4)+circle(518,245,21,amber)+circle(518,245,7,amber,amber))
cover("setup-verification",ice,grid("#cfe0fd")+
      box(184,54,272,258,navy,white,9)+box(248,39,144,28,navy,blue,7)+
      "".join(box(219,y,30,30,blue,white,4)+path(f"M278 {y+15}h135",navy,6) for y in [97,164,231])+
      path("M224 109l11 10 22 -29M224 177l11 10 22 -29",blue,5)+circle(234,246,6,amber,amber))
cover("equipment-data-history",navy,grid("#1b3150")+
      "".join(path(f"M84 {y}h93l24 -17 28 21 18 -4 30 -66 17 87 28 -21h61l22 -11 26 13 21 -2 29 -65 20 82 22 -17h44",c,5) for y,c in [(151,cyan),(263,white)])+
      corners(255,57,52,246,amber)+corners(459,57,54,246,amber))
cover("tool-requests",blue,grid("#3269d2")+path("M104 180H538",white,4)+
      "".join(circle(x,180,56,white,navy) for x in (130,320,510))+
      path("M107 180h46m-23 -23v46M295 180l18 14 33 -35M486 162h48v36h-48ZM486 162l24 21 24 -21",white,5))
cover("repair-context",ice,grid("#cfe0fd")+box(96,53,448,255,navy,white)+
      path("M136 141h70l21 -45 23 73 23 -55 32 27h188",blue,5)+
      path("M136 200h349M136 228h308M136 256h205",navy,5)+circle(250,169,9,navy,amber))
