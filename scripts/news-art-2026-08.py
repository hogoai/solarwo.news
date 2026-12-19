#!/usr/bin/env python3
"""Covers for ten August 2026 news reports (1200x630 SVG, rendered to JPG).
Each cover uses its own visual language; all shapes are original drawings, no logos or third-party art.
Usage: python3 scripts/news-art-2026-08.py OUTDIR"""
import importlib.util, math, os, random, sys

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("na", os.path.join(_here, "news-art-2026-06.py"))
na = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(na)
t, poly, svg, lg, rg, W, H, SHADOW, BLUR = na.t, na.poly, na.svg, na.lg, na.rg, na.W, na.H, na.SHADOW, na.BLUR


def rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" {extra}/>'


def cellgrid(x, y, w, h, rows, cols, fill, line="#fff", lop=.3):
    s = [rect(x, y, w, h, fill)]
    s += [f'<line x1="{x + w * i / cols:.1f}" y1="{y}" x2="{x + w * i / cols:.1f}" y2="{y + h}" stroke="{line}" stroke-opacity="{lop}"/>' for i in range(1, cols)]
    s += [f'<line x1="{x}" y1="{y + h * j / rows:.1f}" x2="{x + w}" y2="{y + h * j / rows:.1f}" stroke="{line}" stroke-opacity="{lop}"/>' for j in range(1, rows)]
    return "".join(s)


def credit(col="#fff", op=.6, x=1150, y=618, anchor="end"):
    return t(x, y, "Illustration: solarwo.news", 11, col, 500, anchor, op=op)


# 1. Section 232: vintage customs ledger with price-floor stamps + toll barrier
def s232():
    d = lg("bg", [(0, "#efe6d2"), (1, "#e0d2b4")], 1, 1) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    # ledger page
    b.append('<g filter="url(#sh)">' + rect(60, 150, 560, 430, "#fbf7ec", 'stroke="#b9a886"') + '</g>')
    for i in range(12):
        y = 200 + i * 32
        b.append(f'<line x1="80" y1="{y}" x2="600" y2="{y}" stroke="#9db4c8" stroke-opacity=".6"/>')
    b.append('<line x1="130" y1="160" x2="130" y2="570" stroke="#c45" stroke-opacity=".6"/>')
    b.append(t(80, 186, "MINIMUM IMPORT PRICES · FROM 4 DEC 2026", 13, "#5a4a2a", 800, ls=1))
    rows = [("Polysilicon", "$21 / kg"), ("Ingots &amp; wafers", "$100 / kg"), ("Solar cells", "$0.22 / W"), ("Solar modules", "$0.38 / W")]
    for i, (k, v) in enumerate(rows):
        y = 240 + i * 80
        b.append(t(145, y, k, 22, "#2b2b2b", 600))
        b.append(f'<line x1="145" y1="{y + 10}" x2="420" y2="{y + 10}" stroke="#2b2b2b" stroke-dasharray="2 5" stroke-opacity=".5"/>')
        rot = [-8, 6, -4, 9][i]
        b.append(f'<g transform="translate(505 {y - 8}) rotate({rot})"><rect x="-80" y="-26" width="160" height="48" rx="6" fill="none" stroke="#b3261e" stroke-width="3.5" opacity=".88"/>'
                 f'<rect x="-74" y="-20" width="148" height="36" rx="4" fill="none" stroke="#b3261e" stroke-width="1.2" opacity=".7"/>'
                 + t(0, 7, v, 20, "#b3261e", 800, "middle") + '</g>')
    # toll barrier and crate
    b.append('<rect x="700" y="470" width="460" height="14" fill="#6b5c45"/>')
    b.append('<rect x="760" y="300" width="26" height="180" fill="#3c4a5c"/>')
    b.append('<g transform="rotate(-6 773 320)">' + "".join(
        f'<rect x="{786 + i * 40}" y="310" width="40" height="20" fill="{"#b3261e" if i % 2 == 0 else "#fbf7ec"}" stroke="#3c4a5c"/>' for i in range(9)) + '</g>')
    b.append('<g transform="translate(1010 250)"><circle r="56" fill="#b3261e"/><circle r="46" fill="none" stroke="#fbf7ec" stroke-width="3"/>'
             + t(0, 14, "15%", 34, "#fbf7ec", 800, "middle") + '</g>')
    b.append('<g filter="url(#sh)" transform="translate(860 360)"><rect width="170" height="110" fill="#c79a5b" stroke="#7a5a2e" stroke-width="3"/>'
             '<line x1="0" y1="36" x2="170" y2="36" stroke="#7a5a2e" stroke-width="2"/><line x1="0" y1="74" x2="170" y2="74" stroke="#7a5a2e" stroke-width="2"/>'
             + cellgrid(30, 44, 110, 24, 1, 5, "#1d3b7a", "#cfe0ff", .5) + t(85, 100, "CELLS · MODULES", 12, "#3a2a10", 800, "middle", ls=1) + '</g>')
    b.append(t(60, 70, "US TRADE POLICY · SECTION 232", 13, "#b3261e", 800, ls=3))
    b.append(t(60, 118, "A price floor for every link of the solar chain", 34, "#2b2b2b", 800))
    b.append(credit("#5a4a2a", .7))
    return svg("".join(b), d, "Customs ledger with minimum import price stamps and a 15% toll barrier")


# 2. Polysilicon pact: eight seal chops on rice paper + polysilicon rods tied with red cord
def polypact():
    d = lg("bg", [(0, "#f6f0e1"), (1, "#ebe0c8")], 1, 1) + lg("rod", [(0, "#8d96a6"), (.5, "#f1f4f8"), (1, "#6f7889")], 1, 0) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    rr = random.Random(2)
    b += [f'<path d="M{rr.uniform(0, W):.0f} {rr.uniform(0, H):.0f} q{rr.uniform(-40, 40):.0f} {rr.uniform(-10, 10):.0f} {rr.uniform(-80, 80):.0f} {rr.uniform(-6, 6):.0f}" stroke="#c9b893" stroke-opacity=".35" fill="none"/>' for _ in range(60)]
    # scroll
    b.append('<g filter="url(#sh)">' + rect(60, 170, 760, 260, "#fffaf0", 'stroke="#d8c9a6"') + '</g>')
    b.append(rect(48, 160, 14, 280, "#7a3b1d") + rect(818, 160, 14, 280, "#7a3b1d"))
    # ink brush line (price stops falling)
    b.append('<path d="M100 220 C190 240 260 300 330 330 S450 370 520 372 S700 372 780 372" stroke="#1d1d1d" stroke-width="7" fill="none" stroke-linecap="round" opacity=".85"/>')
    b.append('<path d="M520 372 H790" stroke="#b3261e" stroke-width="2" stroke-dasharray="6 6"/>' + t(790, 395, "FULL-COST FLOOR", 12, "#b3261e", 800, "end", ls=2))
    # eight seals
    for i in range(8):
        x = 110 + i * 88
        y = 260 if i % 2 == 0 else 236
        rot = [-4, 3, -2, 5, -3, 2, -5, 4][i]
        b.append(f'<g transform="translate({x} {y}) rotate({rot})"><rect x="-30" y="-30" width="60" height="60" rx="5" fill="#b3261e" opacity=".9"/>'
                 f'<rect x="-24" y="-24" width="48" height="48" rx="3" fill="none" stroke="#fffaf0" stroke-width="2.5"/>'
                 f'<path d="M-14 14 V-14 H14 V10 H-8 V-8 H8 V4 H-2" stroke="#fffaf0" stroke-width="2.6" fill="none" opacity=".9"/></g>')
    b.append(t(440, 305, "", 1, "#000", 400))
    # rods bundle
    b.append('<g transform="translate(900 180)" filter="url(#sh)">')
    for i, (x, h) in enumerate([(0, 330), (44, 360), (88, 340), (132, 370), (176, 320)]):
        b.append(f'<rect x="{x}" y="{400 - h}" width="40" height="{h}" rx="8" fill="url(#rod)" stroke="#5a6475"/>')
    b.append('<path d="M-8 220 C60 240 160 240 224 220 M-8 236 C60 256 160 256 224 236" stroke="#b3261e" stroke-width="7" fill="none"/>'
             '<path d="M108 248 l-22 46 M112 248 l20 48" stroke="#b3261e" stroke-width="6"/>')
    b.append('</g>')
    b.append(t(900, 610, "8 producers · &gt;90% of capacity", 14, "#5a2a1a", 700))
    b.append(t(60, 72, "CHINA · POLYSILICON", 13, "#b3261e", 800, ls=3))
    b.append(t(60, 122, "Eight seals against selling below cost", 36, "#1d1d1d", 800))
    b.append(credit("#5a2a1a", .7, 60, 618, "start"))
    return svg("".join(b), d, "Eight red seal stamps on a scroll above a bundle of polysilicon rods tied with red cord")


# 3. Italy FER X: Renaissance ideal-city piazza with a chequered floor of solar panels
def italy():
    d = lg("sky", [(0, "#f3d7a8"), (1, "#f8ecd2")]) + lg("stone", [(0, "#e9d6b6"), (1, "#cdb48c")], 1, 0) + SHADOW
    b = [rect(0, 0, W, 330, "url(#sky)"), rect(0, 330, W, 300, "#d9c4a0")]
    vx, vy = 600, 300
    # floor: perspective grid of panels / travertine
    rows = 9
    for r in range(rows):
        y1 = 330 + (r ** 1.6) * 8.2
        y2 = 330 + ((r + 1) ** 1.6) * 8.2
        if y1 > 640:
            break
        for c in range(-12, 13):
            def px(cc, yy):
                return vx + (cc * 110) * (yy - vy) / (640 - vy)
            p = [(px(c, y1), y1), (px(c + 1, y1), y1), (px(c + 1, y2), y2), (px(c, y2), y2)]
            fill = "#1f3b78" if (r + c) % 2 == 0 else "#efe3c8"
            b.append(poly(p, fill, 'stroke="#8f7a55" stroke-width=".6"'))
    # side colonnades
    for side in (-1, 1):
        for k in range(6):
            sc = 1 - k * 0.14
            x = vx + side * (560 - k * 75)
            h = 230 * sc
            w = 26 * sc
            b.append(rect(x - w / 2, 330 - h, w, h, "url(#stone)", 'stroke="#a88c62" stroke-width=".8"'))
            b.append(rect(x - w * .8, 330 - h - 10 * sc, w * 1.6, 10 * sc, "#cdb48c"))
        b.append(poly([(vx + side * 600, 70), (vx + side * 190, 230), (vx + side * 190, 240), (vx + side * 600, 90)], "#cdb48c", 'opacity=".9"'))
    # central arch temple
    b.append('<g filter="url(#sh)">' + rect(470, 150, 260, 180, "url(#stone)", 'stroke="#a88c62"')
             + '<path d="M530 330 V230 A70 70 0 0 1 670 230 V330 Z" fill="#f8ecd2" stroke="#a88c62"/>'
             + poly([(450, 150), (600, 92), (750, 150)], "#e2cba4", 'stroke="#a88c62"') + '</g>')
    b.append(t(600, 260, "10 GW", 38, "#1f3b78", 800, "middle"))
    b.append(t(600, 292, "solar · €80/MWh", 15, "#5a4528", 700, "middle"))
    b.append('<g transform="translate(40 40)">' + rect(0, 0, 400, 112, "#fbf3e2", 'opacity=".92" stroke="#a88c62"')
             + t(20, 30, "ITALY · FER X DECREE", 13, "#9c2f1f", 800, ls=3) + t(20, 72, "A piazza of auctions", 32, "#2a2218", 800)
             + t(20, 98, "37.15 GW of support until 2030", 15, "#2a2218", 500, op=.8) + '</g>')
    b.append(credit("#fff", .8))
    return svg("".join(b), d, "Renaissance piazza with a chequered floor of solar panels and an arch marked 10 GW")


# 4. Spain RENOINN: trencadís broken-tile mosaic of vines under panels, floating PV and a battery
def spain():
    d = SHADOW
    rr = random.Random(11)
    b = [rect(0, 0, W, H, "#f1ece2")]

    def shards(x0, y0, x1, y1, palette, n):
        out = []
        for _ in range(n):
            cx, cy = rr.uniform(x0, x1), rr.uniform(y0, y1)
            k = rr.randint(4, 6)
            r = rr.uniform(9, 17)
            pts = [(cx + r * math.cos(2 * math.pi * i / k + rr.uniform(-.3, .3)) * rr.uniform(.7, 1.1),
                    cy + r * math.sin(2 * math.pi * i / k + rr.uniform(-.3, .3)) * rr.uniform(.7, 1.1)) for i in range(k)]
            out.append(poly(pts, rr.choice(palette), 'stroke="#f1ece2" stroke-width="2.5"'))
        return "".join(out)
    # sky
    b.append(shards(0, 0, W, 300, ["#7fc4e8", "#9fd3ee", "#5fb0dc", "#b7e0f3"], 900))
    # sun
    b.append(shards(960, 50, 1110, 170, ["#f6c445", "#f2a93b", "#f8d76a"], 120))
    # hills / vineyard ground
    b.append(shards(0, 300, 700, 630, ["#9cbf4e", "#7fa83a", "#b5cf6a", "#c9a25a"], 1100))
    # reservoir
    b.append(shards(720, 330, W, 630, ["#2f7fb8", "#3f93c9", "#1f6aa0", "#5aa7d6"], 700))
    # panels over vines (agrivoltaic)
    for i in range(4):
        x = 70 + i * 150
        b.append(f'<line x1="{x + 10}" y1="420" x2="{x + 10}" y2="520" stroke="#4a3a2a" stroke-width="5"/><line x1="{x + 110}" y1="400" x2="{x + 110}" y2="520" stroke="#4a3a2a" stroke-width="5"/>')
        b.append(f'<g filter="url(#sh)">' + poly([(x, 410), (x + 120, 386), (x + 126, 402), (x + 6, 426)], "#1f3b78", 'stroke="#f1ece2" stroke-width="2"') + '</g>')
        for j in range(3):
            b.append(f'<circle cx="{x + 30 + j * 30}" cy="{545}" r="11" fill="#5b2a6e" stroke="#f1ece2" stroke-width="2"/>')
    # floating PV
    for r in range(3):
        for c in range(5):
            x, y = 780 + c * 76 + r * 16, 420 + r * 50
            b.append(poly([(x, y), (x + 64, y - 6), (x + 70, y + 14), (x + 6, y + 20)], "#1f3b78", 'stroke="#f1ece2" stroke-width="2"'))
    # battery
    b.append('<g filter="url(#sh)" transform="translate(600 300)"><rect width="120" height="70" rx="8" fill="#f1ece2" stroke="#3a3a3a" stroke-width="3"/>'
             '<rect x="120" y="22" width="10" height="26" fill="#3a3a3a"/>' + "".join(f'<rect x="{12 + i * 26}" y="12" width="20" height="46" rx="3" fill="#45b36b"/>' for i in range(4)) + '</g>')
    b.append('<g transform="translate(40 40)">' + rect(0, 0, 470, 118, "#f1ece2", 'opacity=".95" rx="10"')
             + t(20, 32, "SPAIN · RENOINN 2", 13, "#c0392b", 800, ls=3) + t(20, 76, "€433 million, batteries included", 30, "#2a2218", 800)
             + t(20, 102, "524 projects · 1.2 GW · 2.3 GWh storage", 15, "#2a2218", 500, op=.8) + '</g>')
    b.append(credit("#fff", .85))
    return svg("".join(b), d, "Trencadís mosaic with vines under solar panels, floating solar on a reservoir and a battery")


# 5. Tesla Crystal Sun: faceted crystal rising from Texas prairie, facets turning into cells
def tesla():
    d = lg("sky", [(0, "#2a1a3d"), (.6, "#c2553a"), (1, "#f2b366")]) + lg("cr", [(0, "#cfe6ff"), (1, "#4f7fd6")], 0, 1) \
        + lg("cr2", [(0, "#9cc4ff"), (1, "#22448f")], 1, 1) + BLUR + SHADOW
    b = [rect(0, 0, W, H, "url(#sky)")]
    b.append('<circle cx="600" cy="470" r="120" fill="#ffd27a" opacity=".55" filter="url(#blur)"/><circle cx="600" cy="470" r="62" fill="#ffe3a6"/>')
    b.append('<path d="M0 480 C200 460 400 490 600 470 S1000 455 1200 480 V630 H0Z" fill="#5a3a22"/>')
    b.append('<path d="M0 520 C300 505 700 530 1200 510 V630 H0Z" fill="#7a5530"/>')
    rr = random.Random(5)
    for _ in range(40):
        x = rr.uniform(0, W); y = rr.uniform(520, 620)
        b.append(f'<path d="M{x:.0f} {y:.0f} l-4 -14 M{x:.0f} {y:.0f} l4 -12 M{x:.0f} {y:.0f} l0 -16" stroke="#c9a15a" stroke-width="1.5"/>')
    # crystal cluster
    def crystal(cx, base, w, h, tilt):
        tip = (cx + tilt, base - h)
        l, r = (cx - w / 2, base), (cx + w / 2, base)
        m = (cx + w * 0.1, base - h * 0.78)
        return (poly([l, m, tip], "url(#cr)", 'stroke="#e6f2ff" stroke-width="1.5"') + poly([m, r, tip], "url(#cr2)", 'stroke="#e6f2ff" stroke-width="1.5"')
                + poly([l, m, r], "#22448f", 'opacity=".6"'))
    b.append('<g filter="url(#sh)">' + crystal(840, 500, 120, 300, 10) + crystal(940, 505, 90, 220, 20) + crystal(760, 505, 80, 180, -18) + crystal(1010, 510, 60, 130, 14) + '</g>')
    # cell grid overlay on main facet
    b.append('<g opacity=".55">' + "".join(f'<line x1="{790 + i * 12}" y1="{480 - i * 4}" x2="{850 + i * 2}" y2="{230 + i * 22}" stroke="#ffffff" stroke-width=".8"/>' for i in range(6)) + '</g>')
    # factory at the crystal base
    b.append('<g transform="translate(700 500)"><polygon points="0,30 0,0 60,-18 60,0 120,-18 120,0 180,-18 180,0 240,-18 240,30" fill="#1d2433"/>'
             + "".join(f'<rect x="{14 + i * 38}" y="10" width="20" height="10" fill="#ffd27a"/>' for i in range(6)) + '</g>')
    b.append(t(60, 80, "USA · PROJECT CRYSTAL SUN", 13, "#ffd27a", 800, ls=3))
    b.append(t(60, 130, "From silicon to modules,", 40, "#fff", 800))
    b.append(t(60, 176, "under one Texas roof", 40, "#fff", 800))
    b.append('<g transform="translate(60 230)">' + rect(0, 0, 300, 120, "#1d1426", 'opacity=".75" rx="10"')
             + t(20, 54, "$10.1 bn", 44, "#ffd27a", 800) + t(20, 90, "9,712 jobs · production 2029", 15, "#fff", 500, op=.85) + '</g>')
    b.append(credit())
    return svg("".join(b), d, "A faceted crystal rising from the Texas prairie with a factory at its base")


# 6. Eclipse: antique astronomical plate with eclipse phases over a generation curve
def eclipse():
    d = lg("bg", [(0, "#0d1630"), (1, "#1a2448")]) + rg("sun", [(0, "#ffe08a"), (1, "#f2a93b")]) + BLUR
    b = [rect(0, 0, W, H, "url(#bg)")]
    rr = random.Random(9)
    b += [f'<circle cx="{rr.uniform(0, W):.0f}" cy="{rr.uniform(0, 300):.0f}" r="{rr.choice([.8, 1.2, 1.6])}" fill="#fff" opacity="{rr.uniform(.3, .8):.2f}"/>' for _ in range(90)]
    # engraved frame
    b.append('<rect x="24" y="24" width="1152" height="582" fill="none" stroke="#c9b27a" stroke-width="2"/><rect x="34" y="34" width="1132" height="562" fill="none" stroke="#c9b27a" stroke-opacity=".5"/>')
    # phases
    phases = [0, .25, .55, .85, 1.0, .85, .55, .25, 0]
    for i, f in enumerate(phases):
        x = 140 + i * 115
        y = 210
        b.append(f'<clipPath id="ph{i}"><circle cx="{x}" cy="{y}" r="40"/></clipPath><circle cx="{x}" cy="{y}" r="40" fill="url(#sun)"/>')
        if f > 0:
            off = (1 - f) * 80 * (1 if i < 4 else -1)
            b.append(f'<circle cx="{x + off:.0f}" cy="{y}" r="40" fill="#0d1630" clip-path="url(#ph{i})"/>')
        if f == 1.0:
            b.append(f'<circle cx="{x}" cy="{y}" r="52" fill="none" stroke="#ffe08a" stroke-opacity=".7" stroke-width="3" filter="url(#blur)"/>')
        b.append(t(x, 280, ["19:15", "", "", "", "max", "", "", "", "21:30"][i], 12, "#c9b27a", 700, "middle"))
    # generation curve
    pts = []
    for x in range(80, 1121, 6):
        tt = (x - 80) / 1040
        base = 470 - 150 * math.exp(-((tt - .35) / .32) ** 2)
        dip = 60 * math.exp(-((tt - .62) / .06) ** 2)
        pts.append(f"{x},{base + dip:.1f}")
    b.append(f'<polyline points="{" ".join(pts)}" stroke="#ffd65c" stroke-width="3.5" fill="none"/>')
    base_pts = []
    for x in range(80, 1121, 6):
        tt = (x - 80) / 1040
        base_pts.append(f"{x},{470 - 150 * math.exp(-((tt - .35) / .32) ** 2):.1f}")
    b.append(f'<polyline points="{" ".join(base_pts)}" stroke="#ffd65c" stroke-width="1.5" stroke-dasharray="5 6" fill="none" opacity=".6"/>')
    b.append('<line x1="80" y1="560" x2="1120" y2="560" stroke="#c9b27a" stroke-opacity=".6"/>')
    b.append(t(724, 548, "up to −9.7 GW", 16, "#ffd65c", 800, "middle"))
    b.append(t(100, 552, "EUROPE · SOLAR OUTPUT, 12 AUGUST", 12, "#c9b27a", 700, ls=2))
    b.append(t(600, 80, "ECLIPSE OF 12 AUGUST 2026", 14, "#c9b27a", 800, "middle", ls=4))
    b.append(t(600, 130, "Europe's grid meets the shadow", 38, "#f4ead2", 800, "middle"))
    b.append(credit("#c9b27a", .7, 1160, 594))
    return svg("".join(b), d, "Eclipse phases above Europe's solar generation curve with an evening dip")


# 7. SMA: Swiss-style poster — inverter boxes forming a plus, EBITDA bars
def sma():
    d = SHADOW
    b = [rect(0, 0, W, H, "#f4f1ea"), rect(0, 0, 14, H, "#e3301f")]
    # grid lines
    for x in range(60, W, 90):
        b.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="#000" stroke-opacity=".04"/>')
    # plus from inverter boxes
    cells = [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)]
    for cx, cy in cells:
        x, y = 640 + cx * 140, 110 + cy * 140
        b.append(f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="128" height="128" rx="8" fill="#e3301f"/>'
                 f'<rect x="{x + 18}" y="{y + 18}" width="92" height="38" rx="4" fill="#1a1a1a"/>'
                 f'<path d="M{x + 26} {y + 37} q10 -14 20 0 t20 0 t20 0" stroke="#4be08a" stroke-width="3" fill="none"/>'
                 + "".join(f'<rect x="{x + 22 + i * 18}" y="{y + 72}" width="10" height="38" rx="2" fill="#f4f1ea" opacity=".85"/>' for i in range(5)) + '</g>')
    # bars
    b.append(t(60, 330, "EBITDA, FIRST HALF", 13, "#1a1a1a", 800, ls=3))
    b.append(rect(60, 350, 9.1 * 5, 46, "#9a968c") + t(60 + 9.1 * 5 + 12, 382, "€9.1m · 2025", 18, "#1a1a1a", 700))
    b.append(rect(60, 412, 88.3 * 5, 46, "#e3301f") + t(60 + 88.3 * 5 + 12, 444, "€88.3m", 22, "#1a1a1a", 800))
    b.append(t(60, 480, "2026", 14, "#e3301f", 800))
    b.append(t(60, 540, "Net income €72.8m · backlog €1.75bn", 16, "#1a1a1a", 600))
    b.append(t(60, 80, "GERMANY · INVERTERS", 13, "#e3301f", 800, ls=3))
    b.append(t(60, 140, "Back in", 64, "#1a1a1a", 800))
    b.append(t(60, 210, "the plus", 64, "#1a1a1a", 800))
    b.append(credit("#1a1a1a", .6))
    return svg("".join(b), d, "Swiss-style poster: red inverter boxes form a plus beside bars comparing first-half EBITDA")


# 8. India: truck-art panel with a seesaw of modules vs cells
def india():
    d = lg("bg", [(0, "#ffcf3f"), (1, "#ff8f1f")], 1, 1) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    # decorative border
    cols = ["#e6194b", "#3cb44b", "#4363d8", "#f58231", "#911eb4", "#46c0c8"]
    for i in range(0, W, 30):
        b.append(f'<path d="M{i} 0 l15 22 l15 -22 Z" fill="{cols[(i // 30) % 6]}"/><path d="M{i} {H} l15 -22 l15 22 Z" fill="{cols[(i // 30 + 3) % 6]}"/>')
    for j in range(0, H, 30):
        b.append(f'<circle cx="14" cy="{j + 15}" r="7" fill="{cols[(j // 30) % 6]}"/><circle cx="{W - 14}" cy="{j + 15}" r="7" fill="{cols[(j // 30 + 2) % 6]}"/>')
    b.append('<rect x="40" y="36" width="1120" height="558" rx="18" fill="#123a6b"/>')
    # flowers
    rr = random.Random(4)
    for _ in range(14):
        x, y = rr.uniform(70, 1130), rr.choice([rr.uniform(60, 90), rr.uniform(545, 575)])
        c = rr.choice(cols)
        b.append("".join(f'<ellipse cx="{x + 9 * math.cos(k * 1.2566):.0f}" cy="{y + 9 * math.sin(k * 1.2566):.0f}" rx="7" ry="4" fill="{c}" transform="rotate({k * 72} {x + 9 * math.cos(k * 1.2566):.0f} {y + 9 * math.sin(k * 1.2566):.0f})"/>' for k in range(5)) + f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4" fill="#ffcf3f"/>')
    # seesaw
    ang = 9
    b.append('<polygon points="780,500 740,560 820,560" fill="#ffcf3f"/>')
    b.append(f'<g transform="rotate({ang} 780 500)"><rect x="520" y="492" width="520" height="16" rx="6" fill="#f58231" stroke="#ffcf3f" stroke-width="2"/>')
    # modules heavy on right (down)
    for r in range(4):
        for c in range(3):
            b.append(cellgrid(860 + c * 52 + r * 6, 480 - (r + 1) * 30, 48, 26, 2, 4, "#1d4fa0", "#cfe0ff", .5))
    # few cells on left (up)
    for i in range(2):
        b.append(cellgrid(570 + i * 40, 462, 34, 28, 3, 3, "#2e7d32", "#e8ffe8", .6))
    b.append('</g>')
    b.append(t(960, 300, "MODULES", 16, "#ffcf3f", 800, "middle", ls=2))
    b.append(t(600, 410, "CELLS", 16, "#9ee6a0", 800, "middle", ls=2))
    b.append(t(80, 130, "INDIA · ALMM-II", 14, "#ffcf3f", 800, ls=3))
    b.append(t(80, 190, "Record 50 GW year,", 42, "#fff", 800))
    b.append(t(80, 240, "too few local cells", 42, "#fff", 800))
    b.append('<g transform="translate(80 290)">' + rect(0, 0, 330, 150, "#0b2547", 'rx="12" stroke="#ffcf3f" stroke-width="2"')
             + t(20, 46, "34 GWdc in H1", 26, "#ffcf3f", 800) + t(20, 86, "System prices +20% by Q4", 18, "#fff", 600)
             + t(20, 120, "Cell gap ~21 GW in 2027", 18, "#fff", 600) + '</g>')
    b.append(t(1140, 584, "Data: Wood Mackenzie. Illustration: solarwo.news", 11, "#fff", 500, "end", op=.75))
    return svg("".join(b), d, "Truck-art panel with a seesaw weighed down by solar modules against a few solar cells")


# 9. China solar vs coal: red paper-cut with crossing lines
def china():
    d = SHADOW
    red = "#c8161d"
    b = [rect(0, 0, W, H, "#fbf1e1")]
    # paper-cut panel
    b.append(f'<g filter="url(#sh)"><rect x="40" y="40" width="1120" height="550" rx="20" fill="{red}"/></g>')
    # lace border cut-outs
    for i in range(0, 1100, 40):
        b.append(f'<circle cx="{60 + i}" cy="60" r="8" fill="#fbf1e1"/><circle cx="{60 + i}" cy="570" r="8" fill="#fbf1e1"/>')
    for j in range(0, 500, 40):
        b.append(f'<circle cx="60" cy="{80 + j}" r="6" fill="#fbf1e1"/><circle cx="1140" cy="{80 + j}" r="6" fill="#fbf1e1"/>')
    # crossing lines (cut out)
    coal = " ".join(f"{x},{470 - (x - 120) * 0.16 - 18 * math.sin(x / 90):.1f}" for x in range(120, 1081, 10))
    solar = " ".join(f"{x},{560 - ((x - 120) / 960) ** 1.8 * 380:.1f}" for x in range(120, 1081, 10))
    b.append(f'<polyline points="{coal}" stroke="#fbf1e1" stroke-width="10" fill="none" stroke-linecap="round"/>')
    b.append(f'<polyline points="{solar}" stroke="#ffd65c" stroke-width="12" fill="none" stroke-linecap="round"/>')
    # cooling tower cutout on coal line start
    b.append('<path d="M190 380 C205 330 205 300 192 260 H262 C249 300 249 330 264 380 Z" fill="#fbf1e1"/>')
    b.append('<path d="M210 250 c-10 -20 10 -30 0 -50 M236 250 c-10 -20 10 -30 0 -50" stroke="#fbf1e1" stroke-width="5" fill="none"/>')
    # sun + panels cutout near solar line end
    b.append('<circle cx="1000" cy="150" r="42" fill="#ffd65c"/>')
    for k in range(12):
        a = k * math.pi / 6
        b.append(f'<line x1="{1000 + 52 * math.cos(a):.0f}" y1="{150 + 52 * math.sin(a):.0f}" x2="{1000 + 70 * math.cos(a):.0f}" y2="{150 + 70 * math.sin(a):.0f}" stroke="#ffd65c" stroke-width="5" stroke-linecap="round"/>')
    for i in range(3):
        b.append(poly([(890 + i * 70, 260), (950 + i * 70, 248), (958 + i * 70, 270), (898 + i * 70, 282)], "#fbf1e1"))
    # crossing marker
    b.append('<circle cx="845" cy="345" r="16" fill="#fbf1e1"/><circle cx="845" cy="345" r="7" fill="' + red + '"/>')
    b.append('<g transform="translate(860 440)"><rect width="250" height="100" rx="10" fill="#9e1015"/>'
             '<rect x="18" y="26" width="28" height="8" rx="4" fill="#ffd65c"/>' + t(58, 36, "Solar 1,286 GW", 20, "#ffd65c", 800)
             + '<rect x="18" y="64" width="28" height="8" rx="4" fill="#fbf1e1"/>' + t(58, 74, "Coal 1,285 GW", 20, "#fbf1e1", 800) + '</g>')
    b.append(t(100, 120, "CHINA · END OF JULY 2026", 14, "#ffd65c", 800, ls=3))
    b.append(t(100, 172, "The lines cross", 46, "#fbf1e1", 800))
    b.append(t(100, 206, "Solar passes coal in installed capacity", 18, "#fbf1e1", 500, op=.9))
    b.append(t(1140, 618, "Data: NEA. Illustration: solarwo.news", 11, "#7a1a12", 500, "end", op=.8))
    return svg("".join(b), d, "Red paper-cut scene with a coal line and a rising solar line crossing")


# 10. JinkoSolar: relay baton handover on a track made of solar panels
def jinko():
    d = lg("bg", [(0, "#0e3b2e"), (1, "#0a2a22")], 1, 1) + lg("trk", [(0, "#c9502f"), (1, "#a93f22")]) + SHADOW + BLUR
    b = [rect(0, 0, W, H, "url(#bg)")]
    # track (perspective)
    b.append(poly([(0, 380), (1200, 300), (1200, 630), (0, 630)], "url(#trk)"))
    for k in range(1, 5):
        y0, y1 = 380 + k * 50, 300 + k * 66
        b.append(f'<line x1="0" y1="{y0}" x2="1200" y2="{y1}" stroke="#fff" stroke-width="3" opacity=".85"/>')
    # lane of panels
    for i in range(14):
        x = i * 90
        y = 380 - x * 80 / 1200
        b.append(poly([(x, y + 4), (x + 84, y - 1.6), (x + 84, y + 44), (x, y + 50)], "#1d3f8f", 'stroke="#cfe0ff" stroke-opacity=".5"'))
    # runners (stylised)
    def runner(x, y, col, flip=False):
        s = -1 if flip else 1
        return (f'<g transform="translate({x} {y}) scale({s} 1)" filter="url(#sh)">'
                f'<circle cx="0" cy="-150" r="20" fill="{col}"/>'
                f'<path d="M0 -128 L-10 -60 L-40 -10 M-10 -60 L30 -20 L20 20 M0 -120 L40 -90 L70 -100 M0 -120 L-40 -100 L-60 -70" stroke="{col}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none"/></g>')
    b.append(runner(470, 470, "#f4ead2"))
    b.append(runner(640, 450, "#ffd65c", flip=False))
    # baton glow
    b.append('<circle cx="548" cy="355" r="26" fill="#ffd65c" opacity=".55" filter="url(#blur)"/>')
    b.append('<rect x="530" y="348" width="40" height="12" rx="6" fill="#ffd65c" transform="rotate(-12 550 354)"/>')
    # lane marks
    b.append(t(200, 590, "Q2 2025 · 24.3 GW", 16, "#fff", 800, "middle"))
    b.append(t(900, 545, "Q2 2026 · 16.0 GW", 16, "#fff", 800, "middle"))
    b.append(t(60, 80, "JINKOSOLAR · Q2 2026", 13, "#ffd65c", 800, ls=3))
    b.append(t(60, 132, "Handing over the baton", 42, "#fff", 800))
    b.append(t(60, 168, "New CEO Dimi Du · 2026 target cut to 60–70 GW", 17, "#fff", 500, op=.85))
    b.append(credit())
    return svg("".join(b), d, "Relay handover on a running track lined with solar panels")


ART = {
    "us-section-232-polysilicon-tariff-minimum-import-prices": s232,
    "chinese-polysilicon-makers-pledge-no-below-cost-sales": polypact,
    "italy-fer-x-decree-10-gw-solar-auctions": italy,
    "spain-renoinn-2-funding-solar-storage-agrivoltaics": spain,
    "tesla-project-crystal-sun-texas-solar-cell-factory": tesla,
    "europe-solar-eclipse-august-2026-grid-test": eclipse,
    "sma-h1-2026-return-to-profit-record-orders": sma,
    "india-record-50-gw-solar-2026-almm-ii-cell-shortage": india,
    "china-solar-capacity-overtakes-coal-july-2026": china,
    "jinkosolar-q2-2026-results-new-ceo-dimi-du": jinko,
}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/aug"
    os.makedirs(out, exist_ok=True)
    for k, f in ART.items():
        open(os.path.join(out, k + ".svg"), "w").write(f())
    print("wrote", len(ART))
