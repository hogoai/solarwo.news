#!/usr/bin/env python3
"""Own cover illustrations for the June 2026 news batch (1200x630 SVG, rendered to JPG for og:image).
Each cover uses a different visual style so the newsroom does not look uniform.

Usage: python3 scripts/news-art-2026-06.py public/images/news
"""
import math, os, random, sys

W, H = 1200, 630
FONT = "Inter, Arial, sans-serif"


def t(x, y, s, size=16, fill="#fff", weight=700, anchor="start", ls=0, op=1, extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" letter-spacing="{ls}" opacity="{op}" {extra}>{s}</text>')


def P(pts):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)


def poly(pts, fill, extra=""):
    return f'<polygon points="{P(pts)}" fill="{fill}" {extra}/>'


def svg(body, defs, alt):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{alt}">'
            f'<title>{alt}</title><defs>{defs}</defs>{body}</svg>')


def lg(id_, stops, x2=0, y2=1, x1=0, y1=0):
    s = "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in [(st + (1,))[:3] for st in stops])
    return f'<linearGradient id="{id_}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{s}</linearGradient>'


def rg(id_, stops, cx=.5, cy=.5, r=.5):
    s = "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in [(st + (1,))[:3] for st in stops])
    return f'<radialGradient id="{id_}" cx="{cx}" cy="{cy}" r="{r}">{s}</radialGradient>'


def star(cx, cy, r, fill, inner=0.42, n=5, rot=-90):
    pts = []
    for k in range(n * 2):
        a = math.radians(rot + k * 180 / n)
        rr = r if k % 2 == 0 else r * inner
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return poly(pts, fill)


SHADOW = '<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-color="#000" flood-opacity=".28"/></filter>'
BLUR = '<filter id="blur"><feGaussianBlur stdDeviation="18"/></filter>'


# ---------------------------------------------------------------------------------------------
# 1 India ALMM List-II: production line in saffron / cream / green, magnified cell, stamp, capacity bars
def india():
    d = lg("sky", [(0, "#ff9a3c"), (.45, "#ffd8a8"), (1, "#fff4e2")]) + lg("cell", [(0, "#1f3f86"), (1, "#0b1f4d")], 1, 1) \
        + lg("floor", [(0, "#1f7a3a"), (1, "#0f4d24")]) + SHADOW + lg("metal", [(0, "#e8ecf2"), (1, "#a9b3c2")])
    b = [f'<rect width="{W}" height="{H}" fill="url(#sky)"/>']
    # factory roof trusses
    for x in range(-40, W + 80, 120):
        b.append(f'<path d="M{x} 0 L{x + 60} 70 L{x + 120} 0" fill="none" stroke="#c0651a" stroke-opacity=".25" stroke-width="3"/>')
    b.append(f'<line x1="0" y1="70" x2="{W}" y2="70" stroke="#c0651a" stroke-opacity=".3" stroke-width="3"/>')
    for x in range(30, W, 120):
        b.append(f'<rect x="{x}" y="70" width="60" height="10" fill="#fff" opacity=".7"/><polygon points="{x},{80} {x + 60},{80} {x + 90},{330} {x - 30},{330}" fill="#fff" opacity=".10"/>')
    # floor
    b.append(f'<polygon points="0,380 {W},380 {W},{H} 0,{H}" fill="url(#floor)"/>')
    for i in range(12):
        y = 380 + i * i * 2.2
        b.append(f'<line x1="0" y1="{y:.0f}" x2="{W}" y2="{y:.0f}" stroke="#fff" stroke-opacity=".06"/>')
    # conveyor in perspective (from back left to front right)
    b.append(poly([(0, 330), (760, 300), (760, 340), (0, 390)], "#3b3f46"))
    b.append(poly([(0, 322), (760, 292), (760, 302), (0, 334)], "url(#metal)"))
    for k in range(18):
        x = k * 44
        y = 330 - x * 0.039
        b.append(f'<circle cx="{x:.0f}" cy="{y + 40 - x * 0.026:.0f}" r="5" fill="#22262c"/>')
    # cells on the conveyor
    for k in range(9):
        x0 = 20 + k * 84
        y0 = 322 - x0 * 0.039
        w = 58
        cell = [(x0, y0), (x0 + w, y0 - 2.2), (x0 + w + 10, y0 - 20), (x0 + 10, y0 - 18)]
        b.append(poly(cell, "url(#cell)", 'stroke="#9fb7e6" stroke-width=".8"'))
        for f in range(1, 5):
            fx = x0 + w * f / 5
            b.append(f'<line x1="{fx:.1f}" y1="{y0 - 1:.1f}" x2="{fx + 10:.1f}" y2="{y0 - 19:.1f}" stroke="#dfe6f2" stroke-width="1" opacity=".8"/>')
    # robot arm
    ax, ay = 420, 285
    b.append(f'<rect x="{ax - 26}" y="{ay - 10}" width="52" height="20" rx="6" fill="#ff8a1e"/>')
    b.append(f'<path d="M{ax} {ay - 10} L{ax - 40} {ay - 120} L{ax + 30} {ay - 190}" fill="none" stroke="#ff8a1e" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>')
    b.append(f'<circle cx="{ax - 40}" cy="{ay - 120}" r="13" fill="#3b3f46"/><circle cx="{ax + 30}" cy="{ay - 190}" r="11" fill="#3b3f46"/>')
    b.append(f'<path d="M{ax + 30} {ay - 190} L{ax + 62} {ay - 150}" stroke="#3b3f46" stroke-width="8" stroke-linecap="round"/>')
    b.append(f'<rect x="{ax + 50}" y="{ay - 150}" width="26" height="12" rx="3" fill="#3b3f46"/>')
    # magnifier over a cell (right)
    mx, my, mr = 960, 250, 150
    b.append(f'<circle cx="{mx}" cy="{my}" r="{mr + 14}" fill="#2b2f36" filter="url(#sh)"/>')
    b.append(f'<clipPath id="lens"><circle cx="{mx}" cy="{my}" r="{mr}"/></clipPath>')
    b.append(f'<g clip-path="url(#lens)"><rect x="{mx - mr}" y="{my - mr}" width="{2 * mr}" height="{2 * mr}" fill="url(#cell)"/>')
    for k in range(-12, 13):
        b.append(f'<line x1="{mx - mr}" y1="{my + k * 12}" x2="{mx + mr}" y2="{my + k * 12}" stroke="#c9d4e6" stroke-width="1.3" opacity=".75"/>')
    for k in (-75, -25, 25, 75):
        b.append(f'<rect x="{mx + k - 4}" y="{my - mr}" width="8" height="{2 * mr}" fill="#e9eef6"/>')
    b.append(f'<rect x="{mx - mr}" y="{my - mr}" width="{2 * mr}" height="{mr * .9}" fill="#fff" opacity=".08"/></g>')
    b.append(f'<line x1="{mx - 106}" y1="{my + 106}" x2="{mx - 190}" y2="{my + 200}" stroke="#2b2f36" stroke-width="26" stroke-linecap="round"/>')
    # stamp
    sx, sy = 1075, 505
    b.append(f'<g transform="rotate(-14 {sx} {sy})" opacity=".95"><circle cx="{sx}" cy="{sy}" r="74" fill="#fff" fill-opacity=".85" stroke="#138808" stroke-width="5"/>'
             f'<circle cx="{sx}" cy="{sy}" r="62" fill="none" stroke="#138808" stroke-width="2" stroke-dasharray="4 4"/>'
             + t(sx, sy - 14, "ALMM", 22, "#138808", 800, "middle", 2) + t(sx, sy + 16, "LIST-II", 26, "#138808", 900, "middle", 1)
             + t(sx, sy + 38, "CELLS · 1 JUNE 2026", 9.5, "#138808", 700, "middle", 1) + '</g>')
    # capacity bars
    bx, by = 60, 450
    b.append(f'<rect x="{bx - 20}" y="{by - 40}" width="560" height="160" rx="18" fill="#08341a" fill-opacity=".72"/>')
    b.append(t(bx, by - 12, "LISTED CAPACITY IN INDIA", 13, "#ffd8a8", 800, ls=1.5))
    b.append(f'<rect x="{bx}" y="{by + 4}" width="480" height="30" rx="6" fill="#ff9a3c"/>' + t(bx + 12, by + 25, "Modules · about 193 GW", 15, "#3a1a00", 800))
    b.append(f'<rect x="{bx}" y="{by + 50}" width="{480 * 31 / 193:.0f}" height="30" rx="6" fill="#fff"/>' + t(bx + 90, by + 71, "Cells · about 31 GW", 15, "#fff", 800))
    b.append(t(bx, by + 106, "Source: Down To Earth, ALMM lists 2026", 11, "#cfe8d6", 500))
    return svg("".join(b), d, "Illustration: a solar cell production line in saffron, white and green, a magnified solar cell, a List-II approval stamp and bars comparing 193 GW of module capacity with 31 GW of cell capacity")


# ---------------------------------------------------------------------------------------------
# 2 SNEC: blueprint floor plan, 6 storage halls vs 4 module halls
def snec():
    d = lg("bp", [(0, "#0b2a4a"), (1, "#123a66")], 1, 1) + SHADOW
    b = [f'<rect width="{W}" height="{H}" fill="url(#bp)"/>']
    for x in range(0, W, 20):
        b.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="#8fc3ff" stroke-opacity="{.13 if x % 100 == 0 else .05}"/>')
    for y in range(0, H, 20):
        b.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#8fc3ff" stroke-opacity="{.13 if y % 100 == 0 else .05}"/>')
    # 10 halls in a 5 x 2 layout around a central boulevard
    halls = []
    for row in range(2):
        for col in range(5):
            x = 70 + col * 170
            y = 90 if row == 0 else 350
            halls.append((x, y))
    kinds = ["S", "S", "P", "S", "P", "S", "P", "S", "S", "P"]
    rr = random.Random(3)
    for (x, y), k in zip(halls, kinds):
        w, h = 150, 190
        col = "#2fd3b5" if k == "S" else "#ffc247"
        b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{col}" fill-opacity=".13" stroke="{col}" stroke-width="2.5"/>')
        b.append(f'<rect x="{x + 6}" y="{y + 6}" width="{w - 12}" height="{h - 12}" rx="4" fill="none" stroke="{col}" stroke-opacity=".35" stroke-dasharray="3 4"/>')
        # booths
        for i in range(4):
            for j in range(5):
                bx, by = x + 14 + i * 32, y + 30 + j * 30
                if rr.random() < .12:
                    continue
                if k == "S":
                    b.append(f'<rect x="{bx}" y="{by}" width="24" height="18" rx="2" fill="{col}" fill-opacity=".55"/><rect x="{bx + 3}" y="{by + 3}" width="4" height="12" fill="#0b2a4a" opacity=".6"/><rect x="{bx + 10}" y="{by + 3}" width="4" height="12" fill="#0b2a4a" opacity=".6"/><rect x="{bx + 17}" y="{by + 3}" width="4" height="12" fill="#0b2a4a" opacity=".6"/>')
                else:
                    b.append(f'<rect x="{bx}" y="{by}" width="24" height="18" rx="2" fill="{col}" fill-opacity=".55"/>' +
                             "".join(f'<line x1="{bx + q * 6}" y1="{by}" x2="{bx + q * 6}" y2="{by + 18}" stroke="#0b2a4a" stroke-opacity=".5"/>' for q in (1, 2, 3)) +
                             f'<line x1="{bx}" y1="{by + 9}" x2="{bx + 24}" y2="{by + 9}" stroke="#0b2a4a" stroke-opacity=".5"/>')
        b.append(t(x + 8, y + 20, ("STORAGE" if k == "S" else "PV MODULES"), 10.5, col, 800, ls=1.2))
    # central boulevard with visitor flows
    b.append('<rect x="60" y="292" width="850" height="46" fill="#8fc3ff" fill-opacity=".06"/>')
    for i in range(90):
        x = 70 + rr.random() * 830
        y = 300 + rr.random() * 30
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1.8" fill="#fff" opacity=".7"/>')
    b.append('<path d="M70 315 C 300 300, 600 330, 900 312" fill="none" stroke="#fff" stroke-opacity=".35" stroke-dasharray="2 6"/>')
    # legend card
    lx, ly = 945, 90
    b.append(f'<rect x="{lx}" y="{ly}" width="215" height="450" rx="14" fill="#071d36" fill-opacity=".85" stroke="#8fc3ff" stroke-opacity=".35"/>')
    b.append(t(lx + 20, ly + 36, "SNEC 2026", 24, "#fff", 800))
    b.append(t(lx + 20, ly + 58, "SHANGHAI · 3–5 JUNE", 11, "#8fc3ff", 700, ls=1.5))
    b.append(t(lx + 20, ly + 140, "6", 72, "#2fd3b5", 800) + t(lx + 74, ly + 112, "halls", 15, "#fff", 700) + t(lx + 74, ly + 132, "storage", 15, "#2fd3b5", 800))
    b.append(t(lx + 20, ly + 240, "4", 72, "#ffc247", 800) + t(lx + 74, ly + 212, "halls", 15, "#fff", 700) + t(lx + 74, ly + 232, "PV modules", 15, "#ffc247", 800))
    b.append(f'<line x1="{lx + 20}" y1="{ly + 272}" x2="{lx + 195}" y2="{ly + 272}" stroke="#8fc3ff" stroke-opacity=".3"/>')
    b.append(t(lx + 20, ly + 312, "90+ GWh", 32, "#fff", 800))
    b.append(t(lx + 20, ly + 334, "storage deals announced", 12, "#8fc3ff", 600))
    b.append(t(lx + 20, ly + 382, "&lt; $0.11/W", 30, "#ffc247", 800))
    b.append(t(lx + 20, ly + 404, "top-tier module export deals", 12, "#8fc3ff", 600))
    # compass + title block
    b.append('<g transform="translate(40 580)"><circle r="18" fill="none" stroke="#8fc3ff" stroke-opacity=".6"/><polygon points="0,-22 5,0 0,6 -5,0" fill="#fff"/></g>')
    b.append(t(70, 586, "FLOOR PLAN · NOT TO SCALE · DRAWN BY SOLARWO.NEWS", 11, "#8fc3ff", 700, ls=1.6, op=.8))
    return svg("".join(b), d, "Illustration: a blueprint-style floor plan of ten exhibition halls at SNEC 2026, six marked for storage and four for PV modules, with booths, visitor paths and key numbers")


# ---------------------------------------------------------------------------------------------
# 3 US court ruling: engraving on parchment
def court():
    ink, red = "#3b2a1a", "#b3261e"
    d = rg("paper", [(0, "#fbf3e1"), (1, "#e7d6b4")], .5, .45, .75) + '<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 .45  0 0 0 0 .35  0 0 0 0 .2  0 0 0 .12 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>' + SHADOW
    b = [f'<rect width="{W}" height="{H}" fill="url(#paper)"/>', f'<rect width="{W}" height="{H}" fill="#000" filter="url(#rough)" opacity=".5"/>']
    # courthouse
    cx, base = 600, 520
    b.append(f'<rect x="{cx - 260}" y="{base}" width="520" height="22" fill="none" stroke="{ink}" stroke-width="2.5"/>')
    b.append(f'<rect x="{cx - 240}" y="{base - 16}" width="480" height="16" fill="none" stroke="{ink}" stroke-width="2.5"/>')
    for k in range(base - 14, base, 4):
        b.append(f'<line x1="{cx - 238}" y1="{k}" x2="{cx + 238}" y2="{k}" stroke="{ink}" stroke-opacity=".25"/>')
    # columns
    for i in range(6):
        x = cx - 200 + i * 80
        b.append(f'<rect x="{x - 18}" y="{base - 196}" width="36" height="180" fill="#f6ead0" stroke="{ink}" stroke-width="2.2"/>')
        for f in (-10, -4, 4, 10):
            b.append(f'<line x1="{x + f}" y1="{base - 190}" x2="{x + f}" y2="{base - 22}" stroke="{ink}" stroke-opacity=".55"/>')
        b.append(f'<rect x="{x - 24}" y="{base - 206}" width="48" height="10" fill="none" stroke="{ink}" stroke-width="2"/>')
        b.append(f'<rect x="{x - 24}" y="{base - 22}" width="48" height="8" fill="none" stroke="{ink}" stroke-width="2"/>')
    # entablature + pediment
    b.append(f'<rect x="{cx - 250}" y="{base - 240}" width="500" height="34" fill="#f6ead0" stroke="{ink}" stroke-width="2.5"/>')
    b.append(t(cx, base - 216, "UNITED STATES DISTRICT COURT", 14, ink, 700, "middle", 3.5))
    ped = [(cx - 268, base - 240), (cx, base - 330), (cx + 268, base - 240)]
    b.append(poly(ped, "#f6ead0", f'stroke="{ink}" stroke-width="2.5"'))
    for k in range(1, 14):
        y = base - 240 - k * 6.5
        half = 268 * (1 - k * 6.5 / 90)
        if half > 10:
            b.append(f'<line x1="{cx - half + 14:.0f}" y1="{y:.0f}" x2="{cx + half - 14:.0f}" y2="{y:.0f}" stroke="{ink}" stroke-opacity=".18"/>')
    # scales of justice in pediment
    b.append(f'<line x1="{cx}" y1="{base - 312}" x2="{cx}" y2="{base - 252}" stroke="{ink}" stroke-width="2.5"/>')
    b.append(f'<line x1="{cx - 44}" y1="{base - 300}" x2="{cx + 44}" y2="{base - 296}" stroke="{ink}" stroke-width="2.5"/>')
    for sx, sy in ((cx - 44, base - 300), (cx + 44, base - 296)):
        b.append(f'<path d="M{sx} {sy} l-12 22 h24 z" fill="none" stroke="{ink}" stroke-width="1.6"/><path d="M{sx - 14} {sy + 22} q14 10 28 0" fill="{ink}" fill-opacity=".25" stroke="{ink}" stroke-width="1.6"/>')
    # document left
    dx, dy = 70, 110
    b.append(f'<g transform="rotate(-6 {dx + 120} {dy + 160})" filter="url(#sh)"><rect x="{dx}" y="{dy}" width="240" height="320" fill="#fffaf0" stroke="{ink}" stroke-width="1.5"/>')
    b.append(t(dx + 20, dy + 36, "IRS NOTICE", 13, ink, 800, ls=2) + t(dx + 20, dy + 66, "2025-42", 28, ink, 800))
    b.append(t(dx + 20, dy + 88, "Beginning of construction", 11, ink, 500))
    for k in range(10):
        w = 200 - (k * 37 % 60)
        b.append(f'<line x1="{dx + 20}" y1="{dy + 112 + k * 17}" x2="{dx + 20 + w}" y2="{dy + 112 + k * 17}" stroke="{ink}" stroke-opacity=".35" stroke-width="3" stroke-linecap="round"/>')
    b.append(f'<g transform="rotate(-18 {dx + 120} {dy + 200})"><rect x="{dx + 18}" y="{dy + 172}" width="204" height="58" rx="6" fill="none" stroke="{red}" stroke-width="5"/>'
             + t(dx + 120, dy + 213, "VACATED", 34, red, 900, "middle", 4) + '</g></g>')
    # calendar countdown right
    rx, ry = 890, 120
    b.append(f'<g filter="url(#sh)"><rect x="{rx}" y="{ry}" width="250" height="250" fill="#fffaf0" stroke="{ink}" stroke-width="1.5"/></g>')
    b.append(t(rx + 125, ry + 34, "JUNE → JULY 2026", 13, ink, 800, "middle", 2))
    days = list(range(1, 31)) + [1, 2, 3, 4]
    for i, dd in enumerate(days):
        c, r = i % 7, i // 7
        x, y = rx + 22 + c * 31, ry + 64 + r * 34
        july = i >= 30
        col = red if (july and dd == 4) else ink
        b.append(t(x + 10, y + 14, str(dd), 12, col, 800 if (dd == 6 and not july) or (july and dd == 4) else 500, "middle", op=1 if i >= 5 else .4))
        if 5 < i < 33:
            b.append(f'<line x1="{x}" y1="{y + 4}" x2="{x + 20}" y2="{y + 18}" stroke="{ink}" stroke-opacity=".3"/>')
    b.append(f'<circle cx="{rx + 22 + 5 * 31 + 10}" cy="{ry + 64 + 0 * 34 + 9}" r="14" fill="none" stroke="{ink}" stroke-width="2"/>')
    b.append(f'<circle cx="{rx + 22 + (33 % 7) * 31 + 10}" cy="{ry + 64 + (33 // 7) * 34 + 9}" r="15" fill="none" stroke="{red}" stroke-width="3"/>')
    # 5% coin
    b.append(f'<g transform="translate(1010 470)"><circle r="62" fill="#e2b85c" stroke="{ink}" stroke-width="2.5"/><circle r="52" fill="none" stroke="{ink}" stroke-opacity=".6" stroke-dasharray="2 3"/>'
             + t(0, 14, "5%", 40, ink, 900, "middle") + t(0, 36, "SAFE HARBOR", 9, ink, 800, "middle", 1.5) + '</g>')
    b.append(t(70, 590, "OREGON ENVIRONMENTAL COUNCIL v. IRS · D.D.C. · 6 JUNE 2026", 13, ink, 700, ls=2, op=.85))
    return svg("".join(b), d, "Illustration in engraving style: a courthouse with scales of justice, an IRS notice stamped vacated, a calendar from 6 June to 4 July 2026 and a coin marked 5 percent safe harbor")


# ---------------------------------------------------------------------------------------------
# 4 Grenergy Elena: Atacama night, Milky Way, battery containers glowing
def atacama():
    d = lg("night", [(0, "#05040f"), (.6, "#1a1540"), (1, "#3a2a55")]) + rg("mw", [(0, "#cdbdff", .55), (.5, "#8f7fe0", .18), (1, "#000", 0)]) \
        + lg("ground", [(0, "#4a2c25"), (1, "#1c110f")]) + lg("cont", [(0, "#f2f4f7"), (1, "#aeb6c4")]) + BLUR + lg("pv", [(0, "#2a3e78"), (1, "#0d1631")])
    b = [f'<rect width="{W}" height="{H}" fill="url(#night)"/>']
    # milky way band
    b.append('<g transform="rotate(-24 600 200)"><ellipse cx="600" cy="200" rx="760" ry="70" fill="url(#mw)" filter="url(#blur)"/></g>')
    rr = random.Random(11)
    for _ in range(520):
        x, y = rr.uniform(0, W), rr.uniform(0, 380)
        # denser near the band
        yb = 200 - (x - 600) * math.tan(math.radians(24))
        if abs(y - yb) > 140 and rr.random() < .55:
            continue
        r = rr.choice([.5, .7, .9, 1.2, 1.6]) if abs(y - yb) < 70 else rr.choice([.5, .8, 1.1])
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#fff" opacity="{rr.uniform(.35, 1):.2f}"/>')
    for _ in range(6):
        x, y = rr.uniform(60, 1140), rr.uniform(20, 300)
        b.append(star(x, y, 5, "#fff", .2, 4, 0))
    b.append('<circle cx="1050" cy="95" r="26" fill="#fff8e6"/><circle cx="1062" cy="88" r="24" fill="url(#night)"/>')
    # Andes silhouettes
    b.append('<path d="M0 360 L120 300 L210 330 L330 270 L420 310 L560 250 L660 300 L760 262 L880 318 L980 276 L1100 312 L1200 285 L1200 420 L0 420Z" fill="#2a2042"/>')
    b.append('<path d="M0 380 L160 340 L300 365 L470 330 L640 362 L820 335 L1000 360 L1200 338 L1200 430 L0 430Z" fill="#3b2a3a"/>')
    # ground
    b.append(f'<rect y="400" width="{W}" height="{H - 400}" fill="url(#ground)"/>')
    # solar field rows (left, receding)
    for r in range(7):
        y = 410 + r * r * 4 + r * 10
        h = 4 + r * 1.8
        x1 = -10
        x2 = 520 - r * 10
        b.append(f'<polygon points="{x1},{y + h} {x2},{y + h} {x2 + 6},{y} {x1 + 6},{y}" fill="url(#pv)" stroke="#8a9ad8" stroke-opacity=".35"/>')
        for xx in range(int(x1) + 30 + r * 6, int(x2), 34 + r * 6):
            b.append(f'<line x1="{xx}" y1="{y + h}" x2="{xx + 6}" y2="{y}" stroke="#05040f" stroke-opacity=".7" stroke-width="1.2"/>')
    # battery containers (right), rows in perspective with glowing LEDs
    for r in range(6):
        y = 418 + r * r * 5 + r * 12
        s = 0.55 + r * 0.14
        cw, ch, gap = 46 * s, 20 * s, 9 * s
        x = 560 + r * 4
        while x < W:
            b.append(f'<rect x="{x:.1f}" y="{y - ch:.1f}" width="{cw:.1f}" height="{ch:.1f}" fill="url(#cont)"/>')
            b.append(f'<rect x="{x:.1f}" y="{y - ch:.1f}" width="{cw:.1f}" height="{ch * .18:.1f}" fill="#ffffff" opacity=".6"/>')
            for q in range(3):
                b.append(f'<line x1="{x + cw * (q + 1) / 4:.1f}" y1="{y - ch:.1f}" x2="{x + cw * (q + 1) / 4:.1f}" y2="{y:.1f}" stroke="#7d8696" stroke-width=".7"/>')
            b.append(f'<circle cx="{x + cw * .85:.1f}" cy="{y - ch * .55:.1f}" r="{1.4 * s + .6:.1f}" fill="#4dffb8"/>')
            b.append(f'<circle cx="{x + cw * .85:.1f}" cy="{y - ch * .55:.1f}" r="{5 * s:.1f}" fill="#4dffb8" opacity=".18"/>')
            x += cw + gap
    # transmission tower
    tx, ty = 520, 300
    b.append(f'<path d="M{tx} {ty} L{tx - 22} {ty + 120} M{tx} {ty} L{tx + 22} {ty + 120} M{tx - 30} {ty + 20} H{tx + 30} M{tx - 22} {ty + 45} H{tx + 22} M{tx - 16} {ty + 70} L{tx + 18} {ty + 100} M{tx + 16} {ty + 70} L{tx - 18} {ty + 100}" stroke="#151022" stroke-width="3" fill="none"/>')
    b.append(f'<path d="M{tx - 30} {ty + 20} Q 300 360 -10 330 M{tx + 30} {ty + 20} Q 860 350 1210 320" stroke="#151022" stroke-width="1.5" fill="none"/>')
    # label
    b.append('<rect x="40" y="520" width="440" height="82" rx="14" fill="#05040f" fill-opacity=".75" stroke="#4dffb8" stroke-opacity=".4"/>')
    b.append(t(62, 560, "3.5 GWh", 36, "#fff", 800) + t(225, 548, "ELENA · ATACAMA, CHILE", 12, "#4dffb8", 800, ls=1.5) + t(225, 568, "624 containers · 6,240 units", 12, "#d9d2f0", 600))
    b.append(t(62, 588, "Solar by day, stored for the night", 12, "#d9d2f0", 500))
    return svg("".join(b), d, "Illustration: the Atacama Desert at night under the Milky Way, with rows of battery containers with green lights beside a solar field and the Andes on the horizon")


# ---------------------------------------------------------------------------------------------
# 5 US Solar Market Insight: infographic dashboard
def smi():
    navy, red, sand = "#0a2540", "#d6453d", "#f4ede2"
    d = lg("bg", [(0, "#f7f4ee"), (1, "#ece3d4")]) + lg("plant", [(0, "#2d4f8a"), (1, "#14284d")]) + SHADOW + lg("sunset", [(0, "#ffcf8a"), (1, "#f39a6b")])
    b = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>']
    # desert plant panorama strip at bottom
    b.append(f'<rect y="470" width="{W}" height="160" fill="url(#sunset)"/>')
    b.append('<path d="M0 520 L140 480 L260 505 L380 470 L520 500 L640 476 L760 505 L900 472 L1040 500 L1200 478 L1200 560 L0 560Z" fill="#c97b5b" opacity=".55"/>')
    b.append(f'<rect y="540" width="{W}" height="90" fill="#d9a47a"/>')
    for r in range(4):
        y = 548 + r * 20
        for x in range(-30 + r * 9, W, 64):
            b.append(f'<polygon points="{x},{y + 12} {x + 54},{y + 12} {x + 60},{y} {x + 6},{y}" fill="url(#plant)" stroke="#9fb7e6" stroke-opacity=".4"/>')
    b.append(t(40, 52, "US SOLAR MARKET INSIGHT · Q2 2026", 15, navy, 800, ls=2))
    b.append(t(40, 74, "SEIA / Wood Mackenzie · published 10 June 2026", 12, navy, 500, op=.7))

    def card(x, y, w, h):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#fff" filter="url(#sh)"/>'
    # card 1: Q1 installs
    b.append(card(40, 96, 300, 340))
    b.append(t(64, 132, "Q1 2026 INSTALLED", 12, navy, 800, ls=1.5, op=.7))
    b.append(t(64, 196, "7.8", 64, navy, 800) + t(176, 196, "GWdc", 20, navy, 700))
    b.append(t(64, 226, "−27% vs Q1 2025 · −42% vs Q4 2025", 12.5, red, 700))
    for i, (lab, h, c) in enumerate([("Q1 25", 150, "#9fb3cc"), ("Q4 25", 186, "#9fb3cc"), ("Q1 26", 108, red)]):
        x = 80 + i * 82
        b.append(f'<rect x="{x}" y="{410 - h * .8:.0f}" width="54" height="{h * .8:.0f}" rx="6" fill="{c}"/>' + t(x + 27, 426, lab, 11, navy, 700, "middle"))
    # card 2: five flat years
    b.append(card(370, 96, 450, 340))
    b.append(t(394, 132, "OUTLOOK 2026–2031", 12, navy, 800, ls=1.5, op=.7))
    b.append(t(394, 170, "Flat", 34, navy, 800) + t(480, 170, "≈ 43 GW a year", 18, navy, 600))
    gx, gy, gw, gh = 400, 200, 390, 190
    for k in range(5):
        b.append(f'<line x1="{gx}" y1="{gy + k * gh / 4:.0f}" x2="{gx + gw}" y2="{gy + k * gh / 4:.0f}" stroke="{navy}" stroke-opacity=".08"/>')
    pts = []
    vals = [43, 44, 42, 43, 44, 43]
    for i, v in enumerate(vals):
        x = gx + 20 + i * (gw - 40) / 5
        y = gy + gh - (v - 20) / 40 * gh
        pts.append((x, y))
        b.append(t(x, gy + gh + 18, str(2026 + i), 11, navy, 600, "middle", op=.7))
    area = pts + [(pts[-1][0], gy + gh), (pts[0][0], gy + gh)]
    b.append(poly(area, navy, 'fill-opacity=".08"'))
    b.append(f'<polyline points="{P(pts)}" fill="none" stroke="{navy}" stroke-width="4" stroke-linejoin="round"/>')
    for x, y in pts:
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="6" fill="#fff" stroke="{navy}" stroke-width="3"/>')
    b.append(t(gx + 20, gy + 22, "illustrative · Wood Mackenzie forecast flat", 10.5, navy, 500, op=.6))
    # card 3: battery ring + permits
    b.append(card(850, 96, 310, 160))
    cx, cy, r = 930, 176, 52
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#e6e0d6" stroke-width="16"/>')
    circ = 2 * math.pi * r
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#2bb39a" stroke-width="16" stroke-dasharray="{circ * .45:.1f} {circ:.1f}" transform="rotate(-90 {cx} {cy})" stroke-linecap="round"/>')
    b.append(t(cx, cy + 9, "45%", 24, navy, 800, "middle"))
    b.append(t(1000, 160, "of new home", 13, navy, 600) + t(1000, 178, "systems with a", 13, navy, 600) + t(1000, 196, "battery (record)", 13, "#2bb39a", 800))
    b.append(card(850, 276, 310, 160))
    for i in range(5):
        b.append(f'<rect x="{878 + i * 10}" y="{312 - i * 6}" width="70" height="90" rx="4" fill="#fff" stroke="{navy}" stroke-opacity=".5"/>')
    b.append(f'<rect x="918" y="288" width="70" height="90" rx="4" fill="#fff" stroke="{navy}" stroke-width="1.5"/>' + "".join(f'<line x1="928" y1="{306 + k * 12}" x2="976" y2="{306 + k * 12}" stroke="{navy}" stroke-opacity=".35" stroke-width="3"/>' for k in range(5)))
    b.append(f'<circle cx="980" cy="370" r="16" fill="{red}"/><path d="M980 362 v9 l6 4" stroke="#fff" stroke-width="2.5" fill="none"/>')
    b.append(t(1012, 334, "457", 34, red, 800) + t(1012, 356, "projects waiting", 12.5, navy, 600) + t(1012, 372, "for permits", 12.5, navy, 600))
    return svg("".join(b), d, "Illustration: an infographic dashboard above a desert solar plant, showing 7.8 GWdc installed in the first quarter of 2026, a flat forecast to 2031, 45 percent of home systems with batteries and 457 projects waiting for permits")


# ---------------------------------------------------------------------------------------------
# 6 The smarter E AWARD: stage, spotlights, five medallions
def award():
    gold = "#f2c14e"
    d = lg("stage", [(0, "#14061f"), (.7, "#2a0f3a"), (1, "#0b0410")]) + lg("goldg", [(0, "#ffe7a3"), (.5, gold), (1, "#a8741a")], 1, 1) \
        + lg("beam", [(0, "#fff6d8", .55), (1, "#fff6d8", 0)]) + lg("floorg", [(0, "#3a1a4a"), (1, "#0b0410")]) + SHADOW
    b = [f'<rect width="{W}" height="{H}" fill="url(#stage)"/>']
    # curtain folds
    for x in range(0, W, 40):
        b.append(f'<rect x="{x}" y="0" width="20" height="440" fill="#5a1630" opacity=".18"/>')
    b.append('<path d="M0 0 H1200 V60 Q1100 100 1000 60 Q900 100 800 60 Q700 100 600 60 Q500 100 400 60 Q300 100 200 60 Q100 100 0 60Z" fill="#7a1d3d"/>')
    # beams
    for sx, ex in ((150, 330), (600, 600), (1050, 870)):
        b.append(f'<polygon points="{sx - 14},0 {sx + 14},0 {ex + 140},470 {ex - 140},470" fill="url(#beam)"/>')
    # floor
    b.append(f'<rect y="440" width="{W}" height="190" fill="url(#floorg)"/>')
    b.append('<ellipse cx="600" cy="470" rx="520" ry="40" fill="#fff6d8" opacity=".08"/>')
    # medallions
    icons = []
    cats = [("PHOTOVOLTAICS", "pv"), ("ENERGY STORAGE", "bat"), ("E-MOBILITY", "car"), ("SMART INTEGRATED", "net"), ("OUTSTANDING PROJECTS", "star")]
    for i, (lab, ic) in enumerate(cats):
        x = 150 + i * 225
        y = 300 if i in (0, 4) else (270 if i in (1, 3) else 250)
        b.append(f'<line x1="{x}" y1="60" x2="{x}" y2="{y - 78}" stroke="{gold}" stroke-opacity=".6" stroke-width="2"/>')
        b.append(f'<g filter="url(#sh)"><circle cx="{x}" cy="{y}" r="78" fill="url(#goldg)"/></g><circle cx="{x}" cy="{y}" r="64" fill="none" stroke="#7a5212" stroke-width="2"/>')
        for k in range(36):
            a = math.radians(k * 10)
            b.append(f'<line x1="{x + 70 * math.cos(a):.1f}" y1="{y + 70 * math.sin(a):.1f}" x2="{x + 76 * math.cos(a):.1f}" y2="{y + 76 * math.sin(a):.1f}" stroke="#7a5212" stroke-width="1.5"/>')
        c = "#5a3a08"
        if ic == "pv":
            for q in range(3):
                for r in range(2):
                    b.append(f'<rect x="{x - 33 + q * 23}" y="{y - 24 + r * 22}" width="20" height="19" fill="{c}"/>')
            b.append(f'<line x1="{x}" y1="{y + 22}" x2="{x}" y2="{y + 38}" stroke="{c}" stroke-width="5"/>')
        elif ic == "bat":
            b.append(f'<rect x="{x - 22}" y="{y - 32}" width="44" height="66" rx="6" fill="none" stroke="{c}" stroke-width="6"/><rect x="{x - 9}" y="{y - 42}" width="18" height="10" fill="{c}"/>')
            b.append(f'<path d="M{x + 4} {y - 22} l-14 26 h12 l-6 22 l18 -30 h-12 z" fill="{c}"/>')
        elif ic == "car":
            b.append(f'<path d="M{x - 42} {y + 12} q2 -18 18 -20 l12 -16 h26 l14 16 q16 2 14 20 z" fill="{c}"/><circle cx="{x - 22}" cy="{y + 16}" r="10" fill="{gold}" stroke="{c}" stroke-width="5"/><circle cx="{x + 22}" cy="{y + 16}" r="10" fill="{gold}" stroke="{c}" stroke-width="5"/>')
        elif ic == "net":
            nodes = [(x, y - 30), (x - 30, y + 18), (x + 30, y + 18), (x, y + 4)]
            for a_ in nodes[:3]:
                b.append(f'<line x1="{a_[0]}" y1="{a_[1]}" x2="{x}" y2="{y + 4}" stroke="{c}" stroke-width="5"/>')
            b.append(f'<polyline points="{P(nodes[:3] + [nodes[0]])}" fill="none" stroke="{c}" stroke-width="3"/>')
            for a_ in nodes:
                b.append(f'<circle cx="{a_[0]}" cy="{a_[1]}" r="9" fill="{c}"/>')
        else:
            b.append(star(x, y, 36, c, .45))
        b.append(f'<rect x="{x - 92}" y="{y + 92}" width="184" height="28" rx="14" fill="#0b0410" fill-opacity=".7" stroke="{gold}" stroke-opacity=".5"/>' + t(x, y + 111, lab, 11, gold, 800, "middle", 1.4))
    # confetti
    rr = random.Random(5)
    for _ in range(90):
        x, y = rr.uniform(0, W), rr.uniform(70, 440)
        col = rr.choice([gold, "#ffffff", "#e86a8a", "#7ad0ff"])
        b.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{rr.uniform(3, 7):.0f}" height="{rr.uniform(6, 12):.0f}" fill="{col}" opacity=".7" transform="rotate({rr.uniform(0, 180):.0f} {x:.0f} {y:.0f})"/>')
    b.append(t(600, 560, "THE SMARTER E AWARD 2026", 30, gold, 800, "middle", 3))
    b.append(t(600, 590, "15 WINNERS · 5 CATEGORIES · ICM MUNICH · 22 JUNE", 13, "#f6e6c8", 600, "middle", 2.5))
    return svg("".join(b), d, "Illustration: an award stage with spotlights, curtains and confetti and five golden medallions with icons for photovoltaics, energy storage, e-mobility, smart integrated energy and outstanding projects")


# ---------------------------------------------------------------------------------------------
# 7 Global Market Outlook: a sun whose rays are annual installation bars
def gmo():
    d = lg("dawn", [(0, "#0e1b3d"), (.55, "#3c3b78"), (1, "#f0a35e")]) + rg("core", [(0, "#fff2c2"), (.6, "#ffc247"), (1, "#f08a2c")]) + rg("halo", [(0, "#ffd27a", .6), (1, "#ffd27a", 0)]) + SHADOW
    b = [f'<rect width="{W}" height="{H}" fill="url(#dawn)"/>']
    rr = random.Random(2)
    for _ in range(80):
        b.append(f'<circle cx="{rr.uniform(0, W):.0f}" cy="{rr.uniform(0, 260):.0f}" r="{rr.uniform(.5, 1.4):.1f}" fill="#fff" opacity="{rr.uniform(.2, .7):.2f}"/>')
    cx, cy = 600, 560
    b.append(f'<circle cx="{cx}" cy="{cy}" r="420" fill="url(#halo)"/>')
    data = [("2023", 452, False), ("2024", 595, False), ("2025", 664, False), ("2026e", 612, True), ("2030e", 864, True)]
    angles = [-160, -128, -96, -64, -32]
    angles = [a + 6 for a in angles]
    r0 = 150
    for (lab, v, est), a in zip(data, angles):
        L = v * 0.42
        ar = math.radians(a)
        w = 26
        x0, y0 = cx + r0 * math.cos(ar), cy + r0 * math.sin(ar)
        x1, y1 = cx + (r0 + L) * math.cos(ar), cy + (r0 + L) * math.sin(ar)
        nx, ny = -math.sin(ar) * w / 2, math.cos(ar) * w / 2
        col = "#ffffff" if not est else "#ffd27a"
        extra = '' if not est else 'stroke="#ffd27a" stroke-width="2" stroke-dasharray="6 5" fill-opacity=".25"'
        b.append(poly([(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)], col, extra if est else 'fill-opacity=".92"'))
        lx, ly = cx + (r0 + L + 34) * math.cos(ar), cy + (r0 + L + 34) * math.sin(ar)
        b.append(t(lx, ly - 4, f"{v} GW", 17, "#fff", 800, "middle"))
        b.append(t(lx, ly + 14, lab, 12, "#ffe3b0", 700, "middle", 1))
    # China share ring
    b.append(f'<circle cx="{cx}" cy="{cy}" r="128" fill="none" stroke="#fff" stroke-opacity=".18" stroke-width="12"/>')
    circ = 2 * math.pi * 128
    b.append(f'<circle cx="{cx}" cy="{cy}" r="128" fill="none" stroke="#e8413a" stroke-width="12" stroke-dasharray="{circ * .57:.1f} {circ:.1f}" transform="rotate(180 {cx} {cy})"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="112" fill="url(#core)"/>')
    b.append(t(cx, cy - 40, "3 TW", 46, "#5a2a00", 900, "middle"))
    b.append(t(cx, cy - 14, "GLOBAL FLEET, EARLY 2026", 11, "#5a2a00", 800, "middle", 1.4))
    b.append(t(cx - 176, cy - 4, "China 57%", 14, "#ffb3ad", 800, "end"))
    # legend
    b.append('<rect x="40" y="40" width="330" height="118" rx="14" fill="#0e1b3d" fill-opacity=".7" stroke="#ffffff" stroke-opacity=".2"/>')
    b.append(t(60, 74, "WORLD SOLAR INSTALLATIONS", 13, "#ffe3b0", 800, ls=1.5))
    b.append('<rect x="60" y="92" width="26" height="14" fill="#fff"/>' + t(96, 104, "installed", 13, "#fff", 600))
    b.append('<rect x="180" y="92" width="26" height="14" fill="#ffd27a" fill-opacity=".25" stroke="#ffd27a" stroke-dasharray="4 3"/>' + t(216, 104, "forecast", 13, "#fff", 600))
    b.append(t(60, 138, "SolarPower Europe, medium scenario", 11.5, "#d6d8f0", 500))
    b.append('<rect x="890" y="40" width="270" height="118" rx="14" fill="#0e1b3d" fill-opacity=".7" stroke="#ffffff" stroke-opacity=".2"/>')
    b.append(t(910, 84, "−8%", 40, "#ffd27a", 900) + t(1010, 72, "in 2026: first", 13, "#fff", 600) + t(1010, 90, "decline in more", 13, "#fff", 600) + t(1010, 108, "than 20 years", 13, "#fff", 600))
    b.append(t(910, 140, "India 45.7 GW · EU 67.2 GW", 12, "#d6d8f0", 600))
    return svg("".join(b), d, "Illustration: a rising sun whose rays are bars for world solar installations, 452 GW in 2023, 595 GW in 2024, 664 GW in 2025, a forecast 612 GW in 2026 and 864 GW in 2030, with a ring showing China's 57 percent share and 3 TW in the centre")


# ---------------------------------------------------------------------------------------------
# 8 Intersolar / The smarter E Europe: Munich skyline inside a 24-hour ring
def munich():
    d = lg("sky", [(0, "#0d1b3a"), (.5, "#28406f"), (1, "#f2a65a")]) + lg("hall", [(0, "#e9edf2"), (1, "#b7c1cf")]) + lg("roofpv", [(0, "#2d4f8a"), (1, "#14284d")]) + SHADOW
    b = [f'<rect width="{W}" height="{H}" fill="url(#sky)"/>']
    cx, cy, R = 600, 300, 250
    # 24h ring segments
    segs = [(0, 5, "#3a6fd8", "STORAGE"), (5, 7, "#7ad0ff", "WIND"), (7, 19, "#ffc247", "SOLAR"), (19, 21, "#7ad0ff", "WIND"), (21, 24, "#3a6fd8", "STORAGE")]

    def arc(h0, h1, r_in, r_out):
        a0 = math.radians(h0 / 24 * 360 + 90)
        a1 = math.radians(h1 / 24 * 360 + 90)
        large = 1 if (h1 - h0) > 12 else 0
        p = [f"M{cx + r_out * math.cos(a0):.1f} {cy + r_out * math.sin(a0):.1f}",
             f"A{r_out} {r_out} 0 {large} 1 {cx + r_out * math.cos(a1):.1f} {cy + r_out * math.sin(a1):.1f}",
             f"L{cx + r_in * math.cos(a1):.1f} {cy + r_in * math.sin(a1):.1f}",
             f"A{r_in} {r_in} 0 {large} 0 {cx + r_in * math.cos(a0):.1f} {cy + r_in * math.sin(a0):.1f}Z"]
        return " ".join(p)
    for h0, h1, col, lab in segs:
        b.append(f'<path d="{arc(h0, h1, R - 26, R)}" fill="{col}" opacity=".92"/>')
    for h in range(24):
        a = math.radians(h / 24 * 360 + 90)
        r1 = R + 6
        r2 = R + (18 if h % 6 == 0 else 11)
        b.append(f'<line x1="{cx + r1 * math.cos(a):.1f}" y1="{cy + r1 * math.sin(a):.1f}" x2="{cx + r2 * math.cos(a):.1f}" y2="{cy + r2 * math.sin(a):.1f}" stroke="#fff" stroke-width="{3 if h % 6 == 0 else 1.5}"/>')
        if h % 6 == 0:
            b.append(t(cx + (R + 36) * math.cos(a), cy + (R + 36) * math.sin(a) + 6, f"{h:02d}:00", 14, "#fff", 800, "middle"))
    # ring icons
    def at(h, r):
        a = math.radians(h / 24 * 360 + 90)
        return cx + r * math.cos(a), cy + r * math.sin(a)
    x, y = at(13, R - 13)
    b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="#fff"/>')
    x, y = at(2.5, R - 13)
    b.append(f'<rect x="{x - 6:.0f}" y="{y - 9:.0f}" width="12" height="18" rx="2" fill="#fff"/>')
    x, y = at(22.5, R - 13)
    b.append(f'<rect x="{x - 6:.0f}" y="{y - 9:.0f}" width="12" height="18" rx="2" fill="#fff"/>')
    for hh in (6, 20):
        x, y = at(hh, R - 13)
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3" fill="#fff"/><path d="M{x:.0f} {y:.0f} l0 -9 M{x:.0f} {y:.0f} l8 5 M{x:.0f} {y:.0f} l-8 5" stroke="#fff" stroke-width="2.5"/>')
    # inner disc with skyline
    b.append(f'<clipPath id="inner"><circle cx="{cx}" cy="{cy}" r="{R - 34}"/></clipPath>')
    b.append(f'<g clip-path="url(#inner)"><rect x="{cx - R}" y="{cy - R}" width="{2 * R}" height="{2 * R}" fill="#14274d"/>')
    b.append(f'<circle cx="{cx - 120}" cy="{cy - 70}" r="34" fill="#ffd27a" opacity=".9"/>')
    sky = "#0a1530"
    base = cy + 120
    # houses
    rr = random.Random(9)
    x = cx - R
    while x < cx + R:
        w = rr.randint(30, 60)
        h = rr.randint(40, 90)
        b.append(f'<rect x="{x}" y="{base - h}" width="{w}" height="{h + 200}" fill="{sky}"/>')
        b.append(poly([(x - 2, base - h), (x + w / 2, base - h - 18), (x + w + 2, base - h)], sky))
        for wy in range(base - h + 12, base, 16):
            for wx in range(x + 6, x + w - 6, 12):
                if rr.random() < .35:
                    b.append(f'<rect x="{wx}" y="{wy}" width="5" height="7" fill="#ffd27a" opacity=".8"/>')
        x += w + 2
    # Frauenkirche: two towers with rounded domes
    for tx in (cx - 30, cx + 22):
        b.append(f'<rect x="{tx - 20}" y="{base - 230}" width="40" height="240" fill="{sky}"/>')
        b.append(f'<path d="M{tx - 22} {base - 230} q0 -40 22 -46 q22 6 22 46z" fill="{sky}"/>')
        b.append(f'<rect x="{tx - 2}" y="{base - 292}" width="4" height="18" fill="{sky}"/>')
        for k in range(4):
            b.append(f'<rect x="{tx - 6}" y="{base - 210 + k * 44}" width="12" height="22" rx="6" fill="#ffd27a" opacity=".55"/>')
    b.append(f'<rect x="{cx - 60}" y="{base - 120}" width="120" height="130" fill="{sky}"/>')
    b.append(poly([(cx - 64, base - 120), (cx, base - 158), (cx + 64, base - 120)], sky))
    # Olympic tower
    ox = cx + 150
    b.append(f'<rect x="{ox - 5}" y="{base - 250}" width="10" height="260" fill="{sky}"/><ellipse cx="{ox}" cy="{base - 190}" rx="22" ry="10" fill="{sky}"/><rect x="{ox - 1.5}" y="{base - 300}" width="3" height="50" fill="{sky}"/>')
    b.append(f'<rect x="{cx - R}" y="{base}" width="{2 * R}" height="200" fill="{sky}"/></g>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{R - 34}" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="2"/>')
    # exhibition halls with PV roofs along the bottom
    for i in range(7):
        hx = 30 + i * 166
        b.append(f'<rect x="{hx}" y="560" width="150" height="70" fill="url(#hall)"/>')
        b.append(poly([(hx - 6, 562), (hx + 75, 538), (hx + 156, 562)], "url(#roofpv)", 'stroke="#9fb7e6" stroke-opacity=".5"'))
        b.append(t(hx + 75, 600, ["A1", "A2", "A3", "A4", "A5", "A6", "B3"][i], 14, "#5a6474", 800, "middle"))
    # side labels
    b.append(t(50, 70, "INTERSOLAR EUROPE", 22, "#fff", 800, ls=1))
    b.append(t(50, 96, "THE SMARTER E EUROPE · MUNICH", 12, "#ffd27a", 700, ls=1.8))
    b.append(t(50, 124, "23–25 JUNE 2026", 12, "#d6def0", 600, ls=1.8))
    b.append(t(1150, 70, "105,000", 34, "#fff", 800, "end") + t(1150, 92, "visitors · 163 countries", 12, "#d6def0", 600, "end"))
    b.append(t(1150, 136, "2,650", 34, "#fff", 800, "end") + t(1150, 158, "exhibitors · 52 countries", 12, "#d6def0", 600, "end"))
    b.append(t(50, 436, "RENEWABLES", 20, "#fff", 900, ls=2) + t(50, 484, "24/7", 44, "#ffc247", 900))
    for i, (col, lab) in enumerate([("#ffc247", "SOLAR"), ("#7ad0ff", "WIND"), ("#3a6fd8", "STORAGE")]):
        b.append(f'<rect x="{50 + i * 92}" y="502" width="14" height="14" rx="3" fill="{col}"/>' + t(70 + i * 92, 514, lab, 11, "#fff", 700, ls=1))
    return svg("".join(b), d, "Illustration: the Munich skyline with the twin towers of the Frauenkirche and the Olympic Tower inside a 24-hour ring split into solar, wind and storage, above exhibition halls with solar roofs")


# ---------------------------------------------------------------------------------------------
# 9 China May installations: paper-cut style
def papercut():
    d = lg("bgr", [(0, "#b0161f"), (1, "#7a0d14")]) + SHADOW + lg("paper", [(0, "#fff6e6"), (1, "#f1dfc2")]) + lg("gold", [(0, "#ffd77a"), (1, "#d99a2b")]) \
        + lg("poly", [(0, "#c9ced6"), (1, "#7d8693")], 1, 1)
    b = [f'<rect width="{W}" height="{H}" fill="url(#bgr)"/>']
    # layered scalloped clouds (paper cut)
    def cloud(x, y, s, col, op=1):
        c = [f'<g transform="translate({x} {y}) scale({s})" opacity="{op}" filter="url(#sh)">']
        c.append(f'<path d="M0 40 q0 -30 30 -30 q8 -28 40 -22 q22 -24 52 -6 q34 -6 40 26 q30 2 30 32 z" fill="{col}"/>')
        c.append(f'<path d="M20 30 q10 -14 26 -8 M70 10 q16 -8 30 4 M120 18 q14 2 18 16" fill="none" stroke="#b0161f" stroke-width="3" stroke-linecap="round" opacity=".5"/>')
        c.append('</g>')
        return "".join(c)
    b.append(cloud(40, 60, 1.1, "#d42a33"))
    b.append(cloud(980, 40, .9, "#d42a33"))
    b.append(cloud(820, 400, 1.2, "#9a1019"))
    # big bar vs small bar (cut paper)
    base = 540
    bx = 120
    h1 = 92.92 * 4.6
    h2 = 8.68 * 4.6
    b.append(f'<g filter="url(#sh)"><rect x="{bx}" y="{base - h1:.0f}" width="170" height="{h1:.0f}" fill="url(#paper)"/></g>')
    for k in range(int(h1 // 26)):
        y = base - h1 + 14 + k * 26
        b.append(f'<path d="M{bx + 20} {y:.0f} h130" stroke="#b0161f" stroke-opacity=".2" stroke-width="2" stroke-dasharray="6 6"/>')
    b.append(t(bx + 85, base - h1 - 16, "92.92 GW", 26, "#fff6e6", 900, "middle"))
    b.append(t(bx + 85, base + 30, "MAY 2025", 15, "#fff6e6", 800, "middle", 2))
    bx2 = 340
    b.append(f'<g filter="url(#sh)"><rect x="{bx2}" y="{base - h2:.0f}" width="170" height="{h2:.0f}" fill="url(#gold)"/></g>')
    b.append(t(bx2 + 85, base - h2 - 16, "8.68 GW", 26, "#ffd77a", 900, "middle"))
    b.append(t(bx2 + 85, base + 30, "MAY 2026", 15, "#ffd77a", 800, "middle", 2))
    b.append(f'<path d="M300 {base - h1 + 30:.0f} C 420 {base - h1 + 60:.0f}, 470 {base - 220}, 440 {base - h2 - 50:.0f}" fill="none" stroke="#ffd77a" stroke-width="4" stroke-dasharray="2 9" stroke-linecap="round"/>')
    b.append(f'<polygon points="430,{base - h2 - 62:.0f} 452,{base - h2 - 58:.0f} 438,{base - h2 - 40:.0f}" fill="#ffd77a"/>')
    b.append(t(560, base - 300, "−90.7%", 64, "#fff6e6", 900))
    b.append(t(564, base - 266, "SOLAR ADDED IN MAY, YEAR ON YEAR", 14, "#ffd77a", 800, ls=1.8))
    # price tag falling
    tx, ty = 920, 190
    b.append(f'<g transform="rotate(16 {tx} {ty})" filter="url(#sh)"><path d="M{tx - 90} {ty - 50} h150 l40 50 l-40 50 h-150 z" fill="url(#paper)"/>'
             f'<circle cx="{tx + 52}" cy="{ty}" r="9" fill="#b0161f"/>'
             + t(tx - 70, ty - 8, "TOPCon MODULE", 12, "#7a0d14", 800, ls=1.2) + t(tx - 70, ty + 26, "¥0.735/W", 30, "#7a0d14", 900) + '</g>')
    b.append(f'<path d="M{tx + 100} {ty - 30} q40 40 10 110" fill="none" stroke="#fff6e6" stroke-width="3" stroke-dasharray="3 7"/>')
    b.append(f'<path d="M1012 268 l14 18 l8 -22" fill="none" stroke="#fff6e6" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    # polysilicon chunks
    rr = random.Random(4)
    for k in range(9):
        x = 640 + k * 62 + rr.uniform(-10, 10)
        y = 560 + rr.uniform(-12, 12)
        s = rr.uniform(18, 34)
        pts = [(x + s * math.cos(math.radians(a + rr.uniform(-14, 14))), y + s * .8 * math.sin(math.radians(a + rr.uniform(-14, 14)))) for a in range(0, 360, 60)]
        b.append(poly(pts, "url(#poly)", 'stroke="#ffffff" stroke-opacity=".5" stroke-width="1.2"'))
        b.append(poly([pts[0], pts[1], (x, y)], "#ffffff", 'opacity=".25"'))
    b.append(t(640, 610, "POLYSILICON PRICES SLIP FOR A THIRD STRAIGHT WEEK", 12, "#fff6e6", 700, ls=1.6, op=.85))
    return svg("".join(b), d, "Illustration in paper-cut style: a tall cream bar for 92.92 GW of solar added in China in May 2025 beside a tiny gold bar for 8.68 GW in May 2026, a falling price tag for TOPCon modules and chunks of polysilicon")


ART = {
    "india-almm-list-ii-domestic-solar-cells-in-force": india,
    "snec-2026-storage-overtakes-modules-shanghai": snec,
    "us-court-vacates-irs-notice-2025-42-five-percent-safe-harbor": court,
    "grenergy-elena-3-5-gwh-battery-chile-atacama": atacama,
    "us-solar-market-insight-q2-2026-flat-outlook": smi,
    "smarter-e-award-2026-winners-munich": award,
    "global-solar-market-outlook-2026-664-gw-3-tw": gmo,
    "intersolar-europe-2026-munich-renewables-24-7": munich,
    "china-may-2026-solar-installations-8-68-gw": papercut,
}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    os.makedirs(out, exist_ok=True)
    for name, fn in ART.items():
        with open(os.path.join(out, f"{name}.svg"), "w") as f:
            f.write(fn())
    print("ok", len(ART))
