#!/usr/bin/env python3
"""Covers for the July 2026 gap-filling reports and Weekly #5–#8 (1200x630 SVG, rendered to JPG).
Every cover shows its story (number, object, place) in its own visual language; original drawings only.
Usage: python3 scripts/news-art-2026-07e.py OUTDIR"""
import importlib.util, math, os, random, sys

_here = os.path.dirname(os.path.abspath(__file__))


def _load(name, file):
    spec = importlib.util.spec_from_file_location(name, os.path.join(_here, file))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


na = _load("na", "news-art-2026-06.py")
s9 = _load("s9", "news-art-2026-09.py")
t, poly, svg, lg, rg, W, H, SHADOW, BLUR = na.t, na.poly, na.svg, na.lg, na.rg, na.W, na.H, na.SHADOW, na.BLUR
rect, line, panel, credit, sun = s9.rect, s9.line, s9.panel, s9.credit, s9.sun


# 1. China standards: safety-sign style factory gate with a 630 W height gauge
def cnstd():
    d = lg("bg", [(0, "#fff7d6"), (1, "#f5e3a1")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    b.append(rect(0, 520, W, 110, "#3b3b3b"))
    for x in range(0, W, 80):
        b.append(rect(x, 566, 40, 8, "#f6d43a"))
    # gate posts + barrier with stripes
    b.append(rect(560, 200, 24, 330, "#d62828") + rect(1120, 200, 24, 330, "#d62828"))
    b.append(rect(584, 214, 536, 26, "#fff"))
    for x in range(584, 1120, 40):
        b.append(poly([(x, 214), (x + 20, 214), (x + 40, 240), (x + 20, 240)], "#d62828"))
    # height gauge on post
    b.append(rect(1150, 230, 34, 290, "#fff", 'stroke="#222" stroke-width="2"'))
    for i in range(0, 290, 18):
        b.append(line(1150, 230 + i, 1162 if i % 36 else 1170, 230 + i, "#222", 2))
    b.append(t(1167, 190, "630 W", 16, "#d62828", 800, "middle"))
    # modules: tall pass, short stopped
    for i, (h, ok) in enumerate([(270, True), (250, True), (150, False), (130, False)]):
        x = 620 + i * 125
        y = 520 - h
        g = '<g filter="url(#sh)">' + panel(x, y, 86, h, max(3, h // 28), 4, "#1d3f8f" if ok else "#4b5a73", "#cfe0ff", .4, "#dfe6ee") + '</g>'
        b.append(g)
        b.append(f'<circle cx="{x + 43}" cy="{y - 26}" r="16" fill="{"#2a9d55" if ok else "#d62828"}"/>')
        b.append(t(x + 43, y - 20, "✓" if ok else "✕", 18, "#fff", 800, "middle"))
        b.append(t(x + 43, y + h / 2 + 6, ["650 W", "640 W", "PERC", "old"][i], 14, "#fff", 800, "middle"))
    # warning triangle sign
    b.append('<g filter="url(#sh)">' + poly([(60, 500), (200, 270), (340, 500)], "#f6d43a", 'stroke="#222" stroke-width="10" stroke-linejoin="round"') + '</g>')
    b.append(t(200, 450, "2027", 46, "#222", 800, "middle"))
    b.append(t(200, 482, "1 JAN", 18, "#222", 800, "middle", ls=3))
    b.append(t(60, 100, "CHINA · MANDATORY STANDARDS", 16, "#d62828", 800, ls=3))
    b.append(t(60, 160, "No entry", 58, "#222", 800))
    b.append(t(60, 206, "below 630 W", 40, "#222", 700))
    b.append(t(60, 244, "Polysilicon ≤ 6.4 kgce/kg · wafers, modules, inverters", 16, "#222", 600))
    b.append(credit("#fff"))
    return svg("".join(b), d, "Factory gate with a 630 watt height gauge letting tall modern modules pass and stopping old ones, from 1 January 2027")


# 2. Oman: topographic contour map with two reservoirs, a penstock and a solar field
def oman():
    d = lg("bg", [(0, "#f4ead8"), (1, "#e8d7b5")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    # contour lines around a mountain at (820,230)
    for k in range(14):
        rx, ry = 60 + k * 34, 40 + k * 22
        b.append(f'<ellipse cx="{820 + k * 6}" cy="{230 + k * 8}" rx="{rx}" ry="{ry}" fill="none" stroke="#a0714a" stroke-width="{2 if k % 4 == 0 else 1}" opacity=".55"/>')
    b.append(t(1000, 120, "1,000 m", 11, "#a0714a", 700))
    # upper reservoir
    b.append('<ellipse cx="820" cy="230" rx="70" ry="34" fill="#3a86b8" stroke="#1f5f8b" stroke-width="3"/>')
    b.append(t(820, 236, "UPPER", 13, "#fff", 800, "middle", ls=2))
    # lower reservoir
    b.append('<ellipse cx="760" cy="520" rx="110" ry="40" fill="#3a86b8" stroke="#1f5f8b" stroke-width="3"/>')
    b.append(t(760, 526, "LOWER", 13, "#fff", 800, "middle", ls=2))
    # penstock + turbine
    b.append('<path d="M810 262 C 800 340, 780 420, 770 482" stroke="#1f2d3d" stroke-width="10" fill="none"/>')
    b.append('<path d="M810 262 C 800 340, 780 420, 770 482" stroke="#7fc1e8" stroke-width="4" fill="none" stroke-dasharray="10 8"/>')
    b.append('<g filter="url(#sh)"><circle cx="785" cy="400" r="30" fill="#fff" stroke="#1f2d3d" stroke-width="3"/></g>')
    for a in range(0, 360, 45):
        r = math.radians(a)
        b.append(line(785, 400, 785 + 22 * math.cos(r), 400 + 22 * math.sin(r), "#1f2d3d", 3))
    b.append(t(830, 405, "2 GW", 26, "#1f2d3d", 800))
    # solar field grid on plain
    for r_ in range(4):
        for c in range(6):
            b.append(panel(900 + c * 46, 440 + r_ * 30, 40, 22, 1, 4, "#1d3f8f", "#cfe0ff", .5, "#f4ead8"))
    b.append(t(1038, 586, "Al Kamil · 500 MW solar", 15, "#1f2d3d", 800, "middle"))
    b.append(sun(1110, 70, 26, "#e07a2e", 12, 12))
    # map legend / title cartouche
    b.append('<g filter="url(#sh)">' + rect(50, 70, 420, 260, "#fffaf0", 'stroke="#a0714a" stroke-width="3"') + '</g>')
    b.append(rect(62, 82, 396, 236, "none", 'stroke="#a0714a" stroke-width="1"'))
    b.append(t(80, 120, "SULTANATE OF OMAN · SHEET 2030", 13, "#a0714a", 800, ls=2))
    b.append(t(80, 180, "Sun by day,", 40, "#1f2d3d", 800))
    b.append(t(80, 226, "water by night", 40, "#1f2d3d", 800))
    b.append(t(80, 266, "Jabal Abyad pumped hydro + Al Kamil", 16, "#5a4a3a", 600))
    b.append(t(80, 292, "solar, both led by EDF Power Solutions", 16, "#5a4a3a", 600))
    b.append(t(60, 590, "Target: ~30% renewable power by 2030", 17, "#1f2d3d", 700))
    b.append(credit("#1f2d3d", .55))
    return svg("".join(b), d, "Contour map of an Omani mountain with upper and lower reservoirs, a 2 GW turbine and a 500 MW solar field")


# 3. Europe 614 GW: radial 24-hour demand clock with solar bulge touching the demand ring
def eu614():
    d = rg("bg", [(0, "#16213e"), (1, "#0b1020")], .7, .5, .8) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    cx, cy = 840, 315
    dem = [0.72, 0.68, 0.66, 0.65, 0.66, 0.70, 0.78, 0.86, 0.92, 0.94, 0.95, 0.95, 0.94, 0.93, 0.92, 0.92, 0.93, 0.96, 0.98, 0.97, 0.93, 0.87, 0.80, 0.75]
    for h_ in range(24):
        a = math.radians(-90 + h_ * 15)
        a2 = math.radians(-90 + h_ * 15 + 13)
        r0, r1 = 90, 90 + dem[h_] * 170
        pts = [(cx + r0 * math.cos(a), cy + r0 * math.sin(a)), (cx + r1 * math.cos(a), cy + r1 * math.sin(a)),
               (cx + r1 * math.cos(a2), cy + r1 * math.sin(a2)), (cx + r0 * math.cos(a2), cy + r0 * math.sin(a2))]
        b.append(poly(pts, "#3d5a99", 'opacity=".85"'))
        lab = f"{h_:02d}"
        rl = 285
        am = math.radians(-90 + h_ * 15 + 6.5)
        if h_ % 3 == 0:
            b.append(t(cx + rl * math.cos(am), cy + rl * math.sin(am) + 5, lab, 13, "#9fb3dd", 700, "middle"))
    # solar wedge (6-20h), peak at 13h touches demand
    sol = []
    for k in range(0, 141):
        hh = 6 + k * 0.1
        v = max(0, math.sin(math.pi * (hh - 6) / 14)) ** 1.6 * 0.93
        a = math.radians(-90 + hh * 15)
        r = 90 + v * 170
        sol.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    a0, a1 = math.radians(-90 + 6 * 15), math.radians(-90 + 20 * 15)
    path = f'M{cx + 90 * math.cos(a0):.1f} {cy + 90 * math.sin(a0):.1f} ' + " ".join(f"L{x:.1f} {y:.1f}" for x, y in sol) + \
           f' L{cx + 90 * math.cos(a1):.1f} {cy + 90 * math.sin(a1):.1f} A90 90 0 1 0 {cx + 90 * math.cos(a0):.1f} {cy + 90 * math.sin(a0):.1f} Z'
    b.append(f'<path d="{path}" fill="#ffc83d" opacity=".9"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="86" fill="#0b1020" stroke="#ffc83d" stroke-width="2"/>')
    b.append(t(cx, cy - 6, "614", 42, "#ffc83d", 800, "middle"))
    b.append(t(cx, cy + 22, "GWp", 16, "#ffc83d", 700, "middle", ls=2))
    # touch marker at 13h
    a = math.radians(-90 + 13 * 15)
    r = 90 + .93 * 170
    b.append(f'<circle cx="{cx + r * math.cos(a):.1f}" cy="{cy + r * math.sin(a):.1f}" r="9" fill="none" stroke="#fff" stroke-width="3"/>')
    b.append(t(60, 110, "EUROPE · 38 COUNTRIES", 16, "#ffc83d", 800, ls=3))
    b.append(t(60, 176, "Where the sun", 52, "#fff", 800))
    b.append(t(60, 236, "meets demand", 52, "#fff", 800))
    b.append(t(60, 290, "614 GWp of solar, 678 TWh a year,", 19, "#c8d3ee", 500))
    b.append(t(60, 316, "without a single hour of surplus", 19, "#c8d3ee", 500))
    b.append(rect(60, 380, 18, 18, "#3d5a99") + t(88, 395, "Hourly electricity demand (schematic)", 15, "#c8d3ee", 600))
    b.append(rect(60, 412, 18, 18, "#ffc83d") + t(88, 427, "Solar output at the hourly limit", 15, "#c8d3ee", 600))
    b.append(credit())
    return svg("".join(b), d, "Radial 24-hour clock of European electricity demand with a golden solar curve touching it at midday, labelled 614 GWp")


# 4. India 85 GW: rangoli-framed staircase in saffron, white and green
def india85():
    d = lg("bg", [(0, "#fff3e0"), (1, "#ffe0b8")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    # rangoli corner motifs (dots + petals)
    for (cx, cy) in [(1120, 80), (80, 560)]:
        for k in range(12):
            a = math.radians(k * 30)
            b.append(f'<ellipse cx="{cx + 38 * math.cos(a):.0f}" cy="{cy + 38 * math.sin(a):.0f}" rx="16" ry="7" transform="rotate({k*30} {cx + 38 * math.cos(a):.0f} {cy + 38 * math.sin(a):.0f})" fill="{["#e2711d", "#d1335b", "#1d8a4f"][k % 3]}"/>')
        b.append(f'<circle cx="{cx}" cy="{cy}" r="18" fill="#f2c14e"/>')
        for k in range(24):
            a = math.radians(k * 15)
            b.append(f'<circle cx="{cx + 66 * math.cos(a):.0f}" cy="{cy + 66 * math.sin(a):.0f}" r="3" fill="#7a3e00"/>')
    steps = [("FY27", 50, "#e2711d"), ("FY28", 60, "#f4a259"), ("FY29", 72, "#ffffff"), ("FY30", 85, "#1d8a4f")]
    for i, (lab, v, c) in enumerate(steps):
        x = 520 + i * 150
        h = v * 4.4
        y = 540 - h
        b.append('<g filter="url(#sh)">' + rect(x, y, 150, h, c, 'stroke="#7a3e00" stroke-width="2"') + '</g>')
        b.append(t(x + 75, y + 40, f"{v} GW" if i in (0, 3) else "", 28, "#fff" if i != 2 else "#7a3e00", 800, "middle"))
        b.append(t(x + 75, 566, lab, 16, "#7a3e00", 800, "middle"))
    # icons on upper steps
    # data centre
    x, y = 820 + 45, 540 - 72 * 4.4 - 70
    b.append(rect(x, y, 60, 60, "#2b2d42") + "".join(rect(x + 8, y + 8 + k * 16, 44, 8, "#8ecae6") for k in range(3)))
    # hydrogen tank
    x, y = 970 + 30, 540 - 85 * 4.4 - 90
    b.append(rect(x, y, 34, 70, "#8ecae6", 'rx="17" stroke="#2b2d42" stroke-width="3"') + t(x + 17, y + 42, "H₂", 16, "#2b2d42", 800, "middle"))
    # moon
    b.append('<circle cx="1110" cy="' + f'{540 - 85 * 4.4 - 55:.0f}' + '" r="22" fill="#2b2d42"/><circle cx="1120" cy="' + f'{540 - 85 * 4.4 - 62:.0f}' + '" r="20" fill="#ffe0b8"/>')
    b.append(line(520, 540, 1120, 540, "#7a3e00", 3))
    b.append(t(60, 140, "INDIA · EQUIRUS OUTLOOK", 16, "#c4560f", 800, ls=3))
    b.append(t(60, 210, "50 → 85 GW", 64, "#2b2d42", 800))
    b.append(t(60, 256, "a year by FY2030", 30, "#2b2d42", 700))
    b.append(t(60, 302, "Data centres, green hydrogen and", 19, "#5a3a1a", 500))
    b.append(t(60, 328, "night-time power add 15–20 GW a year", 19, "#5a3a1a", 500))
    b.append(t(60, 380, "FY28 and FY29 steps schematic", 13, "#5a3a1a", 500, op=.7))
    b.append(credit("#7a3e00", .55))
    return svg("".join(b), d, "Staircase in saffron, white and green rising from 50 GW in FY27 to 85 GW in FY30 with a data centre, hydrogen tank and moon")


# 5. Australia: 70s sunset stripes, battery birthday cake with one candle, counter 457,439
def austbat():
    d = SHADOW
    b = []
    cols = ["#f9c74f", "#f8961e", "#f3722c", "#e05a2b", "#90323d", "#3d1f4a"]
    for i, c in enumerate(cols):
        b.append(rect(0, i * 105, W, 105, c))
    b.append('<circle cx="900" cy="330" r="190" fill="#ffe8a3" opacity=".9"/>')
    # houses with rooftop solar silhouette
    for i in range(7):
        x = 470 + i * 104
        b.append(rect(x, 470, 90, 70, "#2b1530"))
        b.append(poly([(x - 8, 470), (x + 45, 430), (x + 98, 470)], "#2b1530"))
        b.append(poly([(x + 52, 446), (x + 80, 466), (x + 52, 466)], "#3d6fb6"))
    b.append(rect(0, 540, W, 90, "#2b1530"))
    # battery cake
    g = ['<g filter="url(#sh)" transform="translate(0 -50)">']
    g.append(rect(760, 250, 280, 220, "#f7f7f2", 'rx="20"'))
    g.append(rect(760, 250, 280, 50, "#ff8fab", 'rx="20"'))
    g.append(rect(760, 280, 280, 22, "#ff8fab"))
    for k in range(7):
        g.append(f'<circle cx="{780 + k * 40}" cy="{306}" r="12" fill="#ff8fab"/>')
    g.append(rect(800, 340, 200, 80, "#2b1530", 'rx="10"'))
    for k in range(4):
        g.append(rect(812 + k * 47, 352, 38, 56, "#7bd389" if k < 3 else "#3a5a40", 'rx="4"'))
    g.append(rect(890, 216, 20, 40, "#7bd389") + '<path d="M900 216 q -12 -18 0 -32 q 12 14 0 32" fill="#ffd166"/>')
    g.append('</g>')
    b.append("".join(g))
    b.append(t(900, 400, "1 YEAR", 18, "#2b1530", 800, "middle", ls=4))
    b.append(t(60, 100, "AUSTRALIA · CHEAPER HOME BATTERIES", 16, "#3d1f4a", 800, ls=2))
    b.append(t(60, 180, "457,439", 78, "#fff", 800))
    b.append(t(60, 226, "home batteries in a year", 30, "#fff", 700))
    b.append(t(60, 270, "About one home in 17 now has one", 20, "#fff", 500))
    b.append(credit())
    return svg("".join(b), d, "Seventies sunset poster with a home battery birthday cake and one candle above Australian rooftops, 457,439 installations")


# 6. Vikram Solar: kolam pattern frame, ceremonial plate with first module and marigolds, integration roadmap
def vikram():
    d = lg("bg", [(0, "#7b1e3a"), (1, "#4a0f24")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    # kolam dots grid with loops (left-bottom band)
    for gx in range(40, 1200, 60):
        for gy in (30, 600):
            b.append(f'<circle cx="{gx}" cy="{gy}" r="3" fill="#fff" opacity=".8"/>')
            b.append(f'<path d="M{gx - 22} {gy} Q {gx} {gy - 22} {gx + 22} {gy} Q {gx} {gy + 22} {gx - 22} {gy}" fill="none" stroke="#fff" stroke-width="1.5" opacity=".55"/>')
    # brass plate
    b.append('<g filter="url(#sh)"><ellipse cx="820" cy="430" rx="250" ry="70" fill="#c9962b"/><ellipse cx="820" cy="420" rx="230" ry="58" fill="#e8bd55"/></g>')
    # module on plate
    b.append('<g filter="url(#sh)">' + f'<g transform="translate(700 180) skewX(-6)">' + panel(0, 0, 240, 240, 6, 6, "#1a3a8a", "#cfe0ff", .45, "#e7ecf3") + '</g></g>')
    # marigold garland along the plate rim
    for k in range(19):
        a = math.radians(k * 10)
        x, y = 820 + 236 * math.cos(a), 432 + 62 * math.sin(a)
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="12" fill="{"#f77f00" if k % 2 else "#fcbf49"}"/>')
    b.append(t(820, 545, "615–640 W · TOPCon G12R", 18, "#fff", 800, "middle"))
    # roadmap
    stages = ["MODULE", "CELL", "WAFER", "INGOT"]
    for i, s in enumerate(stages):
        x = 70 + i * 100
        done = i == 0
        b.append(f'<circle cx="{x + 20}" cy="430" r="18" fill="{"#fcbf49" if done else "none"}" stroke="#fcbf49" stroke-width="3"/>')
        b.append(t(x + 20, 470, s, 12, "#fff", 800, "middle", ls=1))
        if i < 3:
            b.append(line(x + 40, 430, x + 100, 430, "#fcbf49", 2, 'stroke-dasharray="5 5"'))
    b.append(t(60, 520, "Roadmap for the Gangaikondan campus", 13, "#ffd8a8", 600))
    b.append(t(60, 110, "VIKRAM SOLAR · TAMIL NADU", 16, "#fcbf49", 800, ls=3))
    b.append(t(60, 178, "The first", 56, "#fff", 800))
    b.append(t(60, 238, "module", 56, "#fff", 800))
    b.append(t(60, 286, "Gangaikondan starts production", 20, "#ffd8a8", 500))
    b.append(t(60, 312, "as India pushes for domestic cells", 20, "#ffd8a8", 500))
    b.append(credit())
    return svg("".join(b), d, "First solar module on a brass ceremonial plate with a marigold garland, next to a roadmap from module to cell, wafer and ingot")


# 7. China polysilicon: shan shui ink wash, dam, silver chunks, red brush price line
def cnpoly():
    d = lg("paper", [(0, "#f2efe6"), (1, "#e4dfd0")]) + BLUR
    b = [rect(0, 0, W, H, "url(#paper)")]
    rnd = random.Random(7)
    # mountains layers
    for layer, (base, col, op) in enumerate([(330, "#8a8a8a", .35), (390, "#5c5c5c", .5), (450, "#2f2f2f", .7)]):
        pts = [(0, H)]
        x = 0
        while x <= W:
            pts.append((x, base - rnd.uniform(40, 160) * (1 if layer < 2 else .6)))
            x += rnd.uniform(60, 120)
        pts.append((W, H))
        b.append(f'<path d="M' + " L".join(f"{px:.0f} {py:.0f}" for px, py in pts) + f' Z" fill="{col}" opacity="{op}"/>')
    # rain
    for _ in range(120):
        x, y = rnd.uniform(0, W), rnd.uniform(0, 300)
        b.append(line(x, y, x - 8, y + 30, "#6b6b6b", 1, 'opacity=".35"'))
    # dam
    b.append(poly([(120, 470), (360, 470), (340, 560), (140, 560)], "#d9d4c4", 'stroke="#2f2f2f" stroke-width="3"'))
    for k in range(4):
        b.append(rect(160 + k * 48, 500, 26, 60, "#7fa6b8", 'opacity=".8"'))
    b.append(rect(0, 560, W, 70, "#9fb8c4", 'opacity=".7"'))
    # polysilicon chunks pile
    for _ in range(70):
        x, y = rnd.gauss(820, 90), 560 - abs(rnd.gauss(0, 45))
        s = rnd.uniform(10, 22)
        b.append(poly([(x, y - s), (x + s * .8, y - s * .3), (x + s * .5, y + s * .4), (x - s * .6, y + s * .3), (x - s * .8, y - s * .4)],
                      rnd.choice(["#b8c2cc", "#9aa6b2", "#d5dde4", "#7f8b97"]), 'stroke="#55606b" stroke-width=".8"'))
    # red brush price line
    pts = [(560, 130), (680, 170), (780, 200), (880, 260), (1000, 300), (1120, 330)]
    b.append('<path d="M' + " L".join(f"{x} {y}" for x, y in pts) + '" stroke="#c0392b" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".9"/>')
    b.append(f'<circle cx="1120" cy="330" r="12" fill="#c0392b"/>')
    b.append(t(1120, 372, "CNY 32.3/kg", 22, "#c0392b", 800, "end"))
    # seal-like stamp text block (rect only, no glyph mimicry)
    b.append(t(60, 100, "CHINA · POLYSILICON · JULY", 16, "#c0392b", 800, ls=3))
    b.append(t(60, 166, "Rain, cheap power,", 46, "#1e1e1e", 800))
    b.append(t(60, 220, "falling prices", 46, "#1e1e1e", 800))
    b.append(t(60, 266, "June output ~93,000 t · capacity ~2.5 Mt", 18, "#3a3a3a", 600))
    b.append(t(60, 292, "vs demand just over 1 Mt (SMM)", 18, "#3a3a3a", 600))
    b.append(credit("#1e1e1e", .55))
    return svg("".join(b), d, "Ink-wash landscape with rain, a hydropower dam and a pile of polysilicon while a red price line slides to CNY 32.3 per kg")


# 8. Canadian Solar: transit-map from Jeffersonville IN to Mesquite TX
def csiq():
    d = SHADOW
    b = [rect(0, 0, W, H, "#f7f7f2")]
    # faint grid
    for x in range(0, W, 40):
        b.append(line(x, 0, x, H, "#000", 1, 'opacity=".04"'))
    for y in range(0, H, 40):
        b.append(line(0, y, W, y, "#000", 1, 'opacity=".04"'))
    # route: IN (1060,150) -> down -> diagonal -> TX (640,500)
    path = "M1060 150 L1060 260 L900 420 L640 420 L640 500"
    b.append(f'<path d="{path}" stroke="#d62828" stroke-width="16" fill="none" stroke-linejoin="round" stroke-linecap="round"/>')
    # stations
    def station(x, y, name, sub, anchor="start", dx=26):
        return (f'<circle cx="{x}" cy="{y}" r="20" fill="#fff" stroke="#1d1d1d" stroke-width="6"/>' +
                t(x + (dx if anchor == "start" else -dx), y - 2, name, 22, "#1d1d1d", 800, anchor) +
                t(x + (dx if anchor == "start" else -dx), y + 20, sub, 14, "#555", 600, anchor))
    b.append(station(1060, 150, "Jeffersonville, IN", "HJT cells", "end", 30))
    b.append(station(640, 500, "Mesquite, TX", "Modules", "start", 30))
    for x, y in [(1060, 260), (900, 420)]:
        b.append(f'<circle cx="{x}" cy="{y}" r="10" fill="#fff" stroke="#1d1d1d" stroke-width="4"/>')
    # cells travelling along line
    for (x, y) in [(1060, 210), (980, 340), (780, 420)]:
        b.append('<g filter="url(#sh)">' + panel(x - 18, y - 18, 36, 36, 3, 3, "#1a3a8a", "#cfe0ff", .5, "#fff") + '</g>')
    # capacity gauge
    b.append(rect(60, 380, 440, 40, "#e6e6e0", 'rx="20"'))
    b.append(rect(60, 380, 440 * 2.1 / 6, 40, "#d62828", 'rx="20"'))
    b.append(t(60, 446, "Phase one ~2.1 GW", 15, "#d62828", 800))
    b.append(t(500, 446, ">6 GW planned", 15, "#1d1d1d", 800, "end"))
    b.append(t(60, 110, "USA · CS POWERTECH", 16, "#d62828", 800, ls=3))
    b.append(t(60, 176, "Cell line opens:", 50, "#1d1d1d", 800))
    b.append(t(60, 236, "Indiana to Texas", 50, "#1d1d1d", 800))
    b.append(t(60, 284, "First US factory for heterojunction", 19, "#444", 500))
    b.append(t(60, 310, "cells, ~$1 billion, 1,200+ jobs", 19, "#444", 500))
    b.append(credit("#1d1d1d", .5))
    return svg("".join(b), d, "Transit map line from a heterojunction cell factory in Indiana to a module factory in Texas with a 2.1 of 6 GW capacity gauge")


# ---------------- Weekly covers ----------------
def card(x, y, w, h, rot, title, draw, col="#fff"):
    return (f'<g transform="rotate({rot} {x + w / 2} {y + h})" filter="url(#sh)">' + rect(x, y, w, h, col, 'rx="14" stroke="#222" stroke-width="2"') +
            draw(x, y, w, h) + t(x + w / 2, y + h - 18, title, 15, "#222", 800, "middle") + '</g>')


# Weekly 5: fanned playing cards on green felt
def wk5():
    d = rg("felt", [(0, "#2d7a4b"), (1, "#16432a")], .5, .6, .8) + SHADOW
    b = [rect(0, 0, W, H, "url(#felt)")]
    def g630(x, y, w, h):
        return rect(x + w / 2 - 12, y + 40, 24, 150, "#fff", 'stroke="#d62828" stroke-width="3"') + rect(x + 30, y + 120, 40, 70, "#1d3f8f") + t(x + w / 2, y + 32, "630 W", 18, "#d62828", 800, "middle")
    def stairs(x, y, w, h):
        return "".join(rect(x + 20 + k * 30, y + 190 - (k + 1) * 34, 30, (k + 1) * 34, c) for k, c in enumerate(["#e2711d", "#f4a259", "#ddd", "#1d8a4f"])) + t(x + w / 2, y + 32, "85 GW", 18, "#1d8a4f", 800, "middle")
    def mount(x, y, w, h):
        return poly([(x + 15, y + 190), (x + w / 2, y + 60), (x + w - 15, y + 190)], "#a0714a") + f'<ellipse cx="{x + w / 2}" cy="{y + 95}" rx="22" ry="9" fill="#3a86b8"/>' + f'<ellipse cx="{x + w / 2 - 10}" cy="{y + 180}" rx="34" ry="10" fill="#3a86b8"/>' + t(x + w / 2, y + 32, "2 GW", 18, "#1f5f8b", 800, "middle")
    def cake(x, y, w, h):
        return rect(x + 25, y + 100, w - 50, 90, "#ff8fab", 'rx="10"') + rect(x + w / 2 - 4, y + 70, 8, 30, "#7bd389") + '<circle cx="%d" cy="%d" r="7" fill="#ffd166"/>' % (x + w / 2, y + 64) + t(x + w / 2, y + 32, "457k", 18, "#d1335b", 800, "middle")
    def clock(x, y, w, h):
        cx, cy = x + w / 2, y + 125
        return f'<circle cx="{cx}" cy="{cy}" r="62" fill="#16213e"/>' + f'<path d="M{cx - 50} {cy} A50 50 0 0 1 {cx + 50} {cy} Z" fill="#ffc83d"/>' + t(cx, y + 32, "614 GW", 18, "#16213e", 800, "middle")
    items = [("China", g630, -24), ("India", stairs, -12), ("Oman", mount, 0), ("Australia", cake, 12), ("Europe", clock, 24)]
    for i, (n, f, rot) in enumerate(items):
        b.append(card(470 + i * 110, 160, 170, 260, rot, n, f))
    b.append(t(60, 110, "WEEK 27 · 29 JUNE – 3 JULY 2026", 16, "#f6d77a", 800, ls=3))
    b.append(t(60, 180, "Weekly #5", 64, "#fff", 800))
    b.append(t(60, 230, "Five cards on the table", 28, "#fff", 600))
    b.append(t(60, 520, "China standards · India 85 GW · Oman", 18, "#e8f2ea", 600))
    b.append(t(60, 548, "Australia batteries · Europe 614 GW", 18, "#e8f2ea", 600))
    b.append(credit())
    return svg("".join(b), d, "Five playing cards fanned on a green table, each picturing one story of Weekly 5")


# Weekly 6: split-flap departure board
def wk6():
    d = lg("bg", [(0, "#1b1b1b"), (1, "#2a2a2a")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    b.append(rect(40, 150, 1120, 420, "#111", 'rx="14" stroke="#444" stroke-width="3"'))
    head = [("TIME", 70), ("DESTINATION", 230), ("STORY", 560), ("STATUS", 960)]
    for h_, x in head:
        b.append(t(x, 190, h_, 14, "#f2c14e", 800, ls=3))
    rows = [("07:04", "USA", "Tax-credit deadline", "PASSED"), ("07:07", "CHINA", "Polysilicon CNY 32.3/kg", "FALLING"),
            ("07:06", "INDIA", "Vikram first module", "ON TIME"), ("07:09", "SWEDEN", "Trina 209 MWh battery", "BOARDING"),
            ("07:09", "REVIEW", "Fronius GEN24 Plus", "SPI 95.3%")]
    for i, r in enumerate(rows):
        y = 230 + i * 64
        for j, (txt, x) in enumerate(zip(r, [70, 230, 560, 960])):
            wcol = 150 if j == 0 else (300 if j == 1 else (380 if j == 2 else 170))
            b.append(rect(x - 8, y - 6, wcol, 48, "#222", 'rx="4"'))
            b.append(line(x - 8, y + 18, x - 8 + wcol, y + 18, "#000", 2))
            col = "#7bd389" if (j == 3 and r[3] in ("ON TIME", "PASSED", "SPI 95.3%")) else ("#ff6b6b" if j == 3 else "#f7f7f2")
            b.append(t(x, y + 29, txt, 22 if j < 3 else 20, col, 700, ls=1))
    b.append(t(60, 80, "WEEK 28 · 6–10 JULY 2026", 16, "#f2c14e", 800, ls=3))
    b.append(t(60, 130, "Weekly #6 · Departures", 40, "#fff", 800))
    b.append(credit())
    return svg("".join(b), d, "Split-flap departure board listing the five stories of Weekly 6")


# Weekly 7: museum display case with five exhibits
def wk7():
    d = lg("wall", [(0, "#3c2a4d"), (1, "#22162e")]) + lg("glass", [(0, "#ffffff", .18), (1, "#ffffff", .04)], 1, 1) + SHADOW
    b = [rect(0, 0, W, H, "url(#wall)")]
    for x in (300, 600, 900):
        b.append(f'<path d="M{x} 0 L{x - 90} 600 L{x + 90} 600 Z" fill="#fff6d8" opacity=".06"/>')
    b.append(rect(80, 250, 1040, 260, "#1a1020", 'stroke="#c9a54a" stroke-width="4"'))
    b.append(rect(80, 510, 1040, 70, "#5a3e2b"))
    ex = []
    def sunmoon(x, y):
        return f'<circle cx="{x - 18}" cy="{y}" r="26" fill="#ffc83d"/><circle cx="{x + 22}" cy="{y}" r="22" fill="#cfd8ff"/><circle cx="{x + 32}" cy="{y - 8}" r="20" fill="#1a1020"/>'
    def trophy(x, y):
        return poly([(x - 30, y - 30), (x + 30, y - 30), (x + 18, y + 10), (x - 18, y + 10)], "#c9a54a") + rect(x - 6, y + 10, 12, 20, "#c9a54a") + rect(x - 22, y + 30, 44, 10, "#c9a54a") + t(x, y - 8, "35.5", 14, "#1a1020", 800, "middle")
    def farm(x, y):
        return "".join(panel(x - 48 + c * 34, y - 30 + r_ * 26, 30, 20, 1, 3, "#1d3f8f", "#cfe0ff", .5, "#ddd") for c in range(3) for r_ in range(3))
    def pie(x, y):
        return f'<circle cx="{x}" cy="{y}" r="36" fill="#3d5a99"/><path d="M{x} {y} L{x} {y - 36} A36 36 0 0 1 {x + 36} {y} Z" fill="#ffc83d"/>'
    def bar(x, y):
        return rect(x - 30, y - 40, 20, 70, "#111") + rect(x - 8, y - 20, 20, 50, "#d62828") + rect(x + 14, y - 50, 20, 80, "#f2c14e")
    labels = [("Abu Dhabi 24/7", sunmoon), ("35.5% tandem", trophy), ("Steel River", farm), ("EU June 25%", pie), ("Germany 7.4 GW", bar)]
    for i, (lab, f) in enumerate(labels):
        x = 180 + i * 210
        b.append(rect(x - 70, 420, 140, 90, "#2e1f38", 'stroke="#c9a54a" stroke-width="2"'))
        b.append(f(x, 360))
        b.append(rect(x - 60, 528, 120, 34, "#f3ead2", 'rx="3"'))
        b.append(t(x, 551, lab, 13, "#22162e", 800, "middle"))
        b.append(t(x, 460, f"No. {i + 1}", 14, "#c9a54a", 700, "middle"))
    b.append(rect(80, 250, 1040, 260, "url(#glass)"))
    b.append(t(60, 100, "WEEK 29 · 13–17 JULY 2026", 16, "#c9a54a", 800, ls=3))
    b.append(t(60, 170, "Weekly #7 · The record collection", 46, "#fff", 800))
    b.append(t(60, 212, "Five exhibits from a week of records", 20, "#d8cce6", 500))
    b.append(credit())
    return svg("".join(b), d, "Museum display case with five exhibits, one for each story of Weekly 7")


# Weekly 8: sheet of five perforated postage stamps
def wk8():
    d = lg("bg", [(0, "#e9e2cf"), (1, "#d8cfb6")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    def stamp(x, y, w, h, bg, draw, val, cap):
        s = ['<g filter="url(#sh)">', rect(x, y, w, h, "#fffdf6")]
        for k in range(0, int(w), 14):
            s.append(f'<circle cx="{x + k + 7}" cy="{y}" r="5" fill="#e0d8c2"/><circle cx="{x + k + 7}" cy="{y + h}" r="5" fill="#e0d8c2"/>')
        for k in range(0, int(h), 14):
            s.append(f'<circle cx="{x}" cy="{y + k + 7}" r="5" fill="#e0d8c2"/><circle cx="{x + w}" cy="{y + k + 7}" r="5" fill="#e0d8c2"/>')
        s.append(rect(x + 12, y + 12, w - 24, h - 24, bg))
        s.append(draw(x + w / 2, y + h / 2 - 10))
        s.append(t(x + w - 20, y + 40, val, 18, "#fff", 800, "end"))
        s.append(t(x + w / 2, y + h - 24, cap, 13, "#fff", 800, "middle", ls=1))
        s.append('</g>')
        return "".join(s)
    def chbar(x, y):
        return rect(x - 50, y - 50, 30, 90, "#fff", 'opacity=".5"') + rect(x - 10, y + 10, 30, 30, "#fff") + t(x + 40, y - 30, "−66%", 22, "#fff", 800, "middle")
    def factory(x, y):
        return rect(x - 50, y - 10, 100, 50, "#fff") + poly([(x - 50, y - 10), (x - 25, y - 35), (x, y - 10), (x + 25, y - 35), (x + 50, y - 10)], "#fff") + rect(x - 30, y + 5, 60, 18, "#1a3a8a")
    def battsun(x, y):
        return f'<circle cx="{x - 25}" cy="{y - 20}" r="20" fill="#ffd166"/>' + rect(x - 5, y - 20, 50, 70, "#fff", 'rx="6"') + rect(x + 10, y - 28, 20, 10, "#fff")
    def wire(x, y):
        return line(x - 60, y - 20, x + 60, y - 20, "#fff", 3) + line(x - 60, y + 5, x + 60, y + 5, "#fff", 3) + f'<path d="M{x - 10} {y - 40} l20 70 M{x + 10} {y - 40} l-20 70" stroke="#ffd166" stroke-width="4"/>'
    def tag(x, y):
        return poly([(x - 50, y - 30), (x + 30, y - 30), (x + 55, y), (x + 30, y + 30), (x - 50, y + 30)], "#fff") + t(x - 8, y + 7, "€596k", 16, "#c0392b", 800, "middle")
    data = [("#c0392b", chbar, "CN", "H1 72 GW"), ("#1d4e89", factory, "US", "INDIANA HJT"), ("#e07a2e", battsun, "AU", "2.2 GWh"),
            ("#1d8a4f", wire, "BR", "CURTAILMENT"), ("#8e44ad", tag, "ES", "€/MW")]
    for i, (bg, f, v, cap) in enumerate(data):
        x = 430 + (i % 3) * 245
        y = 120 + (i // 3) * 250
        b.append(stamp(x, y, 220, 230, bg, f, v, cap))
    b.append(t(60, 110, "WEEK 30 · 20–24 JULY 2026", 16, "#8a2b1f", 800, ls=3))
    b.append(t(60, 180, "Weekly #8", 64, "#2b2b2b", 800))
    b.append(t(60, 226, "Five stamps, five stories", 26, "#2b2b2b", 600))
    b.append(t(60, 520, "China H1 −66% · Indiana HJT cells", 17, "#3a3a3a", 600))
    b.append(t(60, 546, "Ark Energy · Brazil · Spain", 17, "#3a3a3a", 600))
    b.append(credit("#2b2b2b", .55))
    return svg("".join(b), d, "Sheet of five postage stamps, each picturing one story of Weekly 8")


ART = {
    "china-mandatory-energy-standards-polysilicon-modules-2027": cnstd,
    "oman-edf-al-kamil-500-mw-solar-jabal-abyad-pumped-hydro": oman,
    "europe-614-gw-solar-hourly-demand-study": eu614,
    "india-solar-installations-85-gw-fy30-equirus": india85,
    "australia-cheaper-home-batteries-457000-first-year": austbat,
    "vikram-solar-gangaikondan-module-plant-first-module": vikram,
    "china-polysilicon-prices-fall-july-2026-rainy-season-output": cnpoly,
    "canadian-solar-cs-powertech-indiana-hjt-cell-factory": csiq,
    "weekly-2026-27-china-standards-india-85-gw-oman": wk5,
    "weekly-2026-28-july-4-deadline-polysilicon-vikram": wk6,
    "weekly-2026-29-masdar-24-7-longi-35-5-steel-river": wk7,
    "weekly-2026-30-china-h1-minus-66-indiana-hjt-ark": wk8,
}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/jul"
    os.makedirs(out, exist_ok=True)
    for k, f in ART.items():
        open(os.path.join(out, k + ".svg"), "w").write(f())
    print("wrote", len(ART))
