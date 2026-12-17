#!/usr/bin/env python3
"""Covers for the second batch of December 2026 technology explainers (1200x630 SVG, rendered to JPG).
All shapes are original drawings; no logos or third-party artwork.
Usage: python3 scripts/news-art-2026-12-tech2.py OUTDIR"""
import importlib.util, math, os, random, sys

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("na", os.path.join(_here, "news-art-2026-06.py"))
na = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(na)
t, poly, svg, lg, rg, W, H, SHADOW, BLUR = na.t, na.poly, na.svg, na.lg, na.rg, na.W, na.H, na.SHADOW, na.BLUR


def bgr(fill):
    return f'<rect width="{W}" height="{H}" fill="{fill}"/>'


def kicker(x, y, s, col):
    return t(x, y, s, 13, col, 800, ls=3)


def grid(x, y, w, h, rows, cols, fill, line="#fff", lop=.25):
    s = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>']
    s += [f'<line x1="{x + w * i / cols:.1f}" y1="{y}" x2="{x + w * i / cols:.1f}" y2="{y + h}" stroke="{line}" stroke-opacity="{lop}"/>' for i in range(1, cols)]
    s += [f'<line x1="{x}" y1="{y + h * j / rows:.1f}" x2="{x + w}" y2="{y + h * j / rows:.1f}" stroke="{line}" stroke-opacity="{lop}"/>' for j in range(1, rows)]
    return "".join(s)


# 1. Tandem: the cell as a two-storey house catching a split beam of light
def tandem():
    d = lg("bg", [(0, "#0b0f24"), (1, "#1b1640")], 1, 1) + lg("beam", [(0, "#fff", .9), (1, "#fff", .15)]) + SHADOW + BLUR
    b = [bgr("url(#bg)")]
    rr = random.Random(5)
    b += [f'<circle cx="{rr.uniform(0, W):.0f}" cy="{rr.uniform(0, 300):.0f}" r="{rr.choice([1, 1.3, 1.8])}" fill="#fff" opacity="{rr.uniform(.2, .7):.2f}"/>' for _ in range(60)]
    # sun + beam
    b.append('<circle cx="1050" cy="70" r="110" fill="#ffd65c" opacity=".25" filter="url(#blur)"/><circle cx="1050" cy="70" r="38" fill="#fff3c4"/>')
    b.append(poly([(1030, 90), (1075, 90), (760, 300), (690, 300)], "url(#beam)", 'opacity=".55"'))
    # house: roof (glass), upper floor perovskite, ground floor silicon
    b.append(poly([(520, 300), (930, 300), (900, 270), (550, 270)], "#cfe6ff", 'opacity=".55"'))
    b.append(f'<g filter="url(#sh)"><rect x="520" y="300" width="410" height="90" fill="#2a3aa8"/></g>')
    b.append(grid(520, 300, 410, 90, 2, 10, "#2a3aa8", "#9fb0ff", .35))
    b.append(f'<rect x="520" y="390" width="410" height="12" fill="#8fd4ff"/>')
    b.append(grid(520, 402, 410, 150, 3, 10, "#3a1f2a", "#ff9c7a", .3))
    b.append('<rect x="520" y="552" width="410" height="14" fill="#c9cdd6"/>')
    for x in range(540, 930, 44):
        b.append(f'<rect x="{x}" y="566" width="22" height="10" fill="#c9cdd6"/>')
    # spectrum fan inside the house
    cols = ["#5b6cff", "#3fa8ff", "#3fd6a0", "#e8e04a", "#ff9a3c", "#ff4f4f", "#a3243b"]
    for i, c in enumerate(cols):
        x = 560 + i * 48
        y2 = 370 if i < 3 else 520
        b.append(f'<line x1="725" y1="300" x2="{x + 20}" y2="{y2}" stroke="{c}" stroke-width="5" opacity=".75"/>')
        b.append(f'<circle cx="{x + 20}" cy="{y2}" r="7" fill="{c}"/>')
    b.append(t(945, 352, "PEROVSKITE", 15, "#9fb0ff", 800, ls=2) + t(945, 372, "catches blue light", 13, "#fff", 500, op=.8))
    b.append(t(945, 480, "SILICON", 15, "#ff9c7a", 800, ls=2) + t(945, 500, "catches red &amp; infrared", 13, "#fff", 500, op=.8))
    # efficiency ladder
    b.append('<g transform="translate(70 300)">')
    for i, (lab, v, c) in enumerate([("SILICON LIMIT", 33.7, "#8a93ad"), ("LAB TANDEM 2026", 35.5, "#ffd65c"), ("TANDEM LIMIT", 43, "#7fd0ff")]):
        w = v * 9
        b.append(f'<rect x="0" y="{i * 70}" width="{w:.0f}" height="34" rx="6" fill="{c}" opacity=".9"/>'
                 + t(10, i * 70 + 23, f"{v}%", 16, "#101428", 800) + t(0, i * 70 + 54, lab, 11, "#fff", 700, ls=2, op=.75))
    b.append('</g>')
    b.append(kicker(70, 80, "SOLAR TECHNOLOGY · CELLS", "#ffd65c"))
    b.append(t(70, 132, "Two storeys of sunlight", 44, "#fff", 800))
    b.append(t(70, 172, "How perovskite-silicon tandem cells split the spectrum", 18, "#fff", 500, op=.8))
    b.append(t(1140, 612, "Illustration: solarwo.news", 11, "#fff", 500, "end", op=.6))
    return svg("".join(b), d, "A two-storey tandem solar cell splitting sunlight between a perovskite top layer and a silicon bottom cell")


# 2. Copper vs silver: Art Deco balance scale over a cell whose fingers change colour
def copper():
    d = lg("bg", [(0, "#1d1a17"), (1, "#2c241c")], 1, 1) + lg("ag", [(0, "#f4f6f9"), (.5, "#b9c0cb"), (1, "#7f8794")], 1, 0) \
        + lg("cu", [(0, "#ffb07a"), (.5, "#d9733c"), (1, "#8f3d18")], 1, 0) + lg("gold", [(0, "#f3d58a"), (1, "#b68a2c")], 1, 0) + SHADOW
    b = [bgr("url(#bg)")]
    # deco sunburst
    for k in range(24):
        a = math.pi + k * math.pi / 23
        b.append(f'<line x1="600" y1="630" x2="{600 + 900 * math.cos(a):.0f}" y2="{630 + 900 * math.sin(a):.0f}" stroke="#f3d58a" stroke-opacity=".06" stroke-width="10"/>')
    # cell at bottom with fingers changing silver -> copper
    b.append('<rect x="260" y="470" width="680" height="120" fill="#13203f" stroke="#3a4a72"/>')
    for i in range(32):
        x = 275 + i * 21
        col = "url(#ag)" if i < 16 else "url(#cu)"
        b.append(f'<rect x="{x}" y="478" width="3" height="104" fill="{col}"/>')
    b.append('<rect x="260" y="515" width="680" height="7" fill="url(#ag)" opacity=".9"/><rect x="600" y="515" width="340" height="7" fill="url(#cu)"/>')
    b.append(t(270, 612, "SILVER CONTACTS", 12, "#c9d0da", 800, ls=2) + t(930, 612, "COPPER CONTACTS", 12, "#ffb07a", 800, "end", ls=2))
    # scale: tilted beam (copper side heavier? no — silver expensive side lifted by cost)
    ang = -9
    b.append('<g transform="translate(160 60) scale(.85)">')
    b.append('<rect x="592" y="140" width="16" height="300" fill="url(#gold)"/><polygon points="540,450 660,450 630,430 570,430" fill="url(#gold)"/>')
    b.append(f'<g transform="rotate({ang} 600 150)"><rect x="300" y="144" width="600" height="12" rx="6" fill="url(#gold)"/>'
             '<circle cx="600" cy="150" r="16" fill="#f3d58a"/>'
             '<line x1="320" y1="150" x2="270" y2="290" stroke="#f3d58a" stroke-width="2"/><line x1="320" y1="150" x2="370" y2="290" stroke="#f3d58a" stroke-width="2"/>'
             '<line x1="880" y1="150" x2="830" y2="290" stroke="#f3d58a" stroke-width="2"/><line x1="880" y1="150" x2="930" y2="290" stroke="#f3d58a" stroke-width="2"/>'
             '<path d="M255 290 h130 q-10 30 -65 30 q-55 0 -65 -30z" fill="url(#gold)"/><path d="M815 290 h130 q-10 30 -65 30 q-55 0 -65 -30z" fill="url(#gold)"/>')
    # silver bars on left pan
    for i, (dx, dy) in enumerate([(-50, 0), (0, 0), (-25, -22), (25, -22) if False else (-25, -22)]):
        b.append(f'<g filter="url(#sh)"><polygon points="{290 + dx},{288 + dy} {350 + dx},{288 + dy} {340 + dx},{268 + dy} {300 + dx},{268 + dy}" fill="url(#ag)" stroke="#6b7380"/></g>')
    b.append(t(320, 240, "Ag", 22, "#e6eaf0", 800, "middle"))
    # copper coils on right pan
    for i in range(3):
        cx = 845 + i * 34
        b.append(f'<g filter="url(#sh)"><ellipse cx="{cx}" cy="275" rx="16" ry="14" fill="none" stroke="url(#cu)" stroke-width="7"/>'
                 f'<ellipse cx="{cx}" cy="275" rx="8" ry="7" fill="none" stroke="url(#cu)" stroke-width="4"/></g>')
    b.append(t(880, 232, "Cu", 22, "#ffb07a", 800, "middle"))
    b.append('</g></g>')
    # price tag
    b.append('<g transform="translate(70 300)"><rect width="250" height="130" rx="10" fill="#0e0c0a" opacity=".8" stroke="#f3d58a" stroke-opacity=".5"/>'
             + t(18, 30, "SILVER, JAN 2026", 12, "#f3d58a", 800, ls=2) + t(18, 82, "$108", 50, "#fff", 800)
             + t(150, 82, "/oz", 18, "#fff", 500, op=.8) + t(18, 112, "record high", 14, "#fff", 500, op=.75) + '</g>')
    b.append(kicker(70, 80, "SOLAR TECHNOLOGY · CELLS", "#f3d58a"))
    b.append(t(70, 132, "The metal swap", 44, "#fff", 800))
    b.append(t(70, 172, "Why cell makers trade silver for copper", 18, "#fff", 500, op=.8))
    b.append(t(1140, 40, "Price: pv magazine. Illustration: solarwo.news", 11, "#fff", 500, "end", op=.6))
    return svg("".join(b), d, "A balance scale weighing silver bars against copper coils above a solar cell whose contact lines turn from silver to copper")


# 3. Large-format LFP cells: a family portrait of cells, plus an opened 20-ft container
def lfp():
    d = lg("bg", [(0, "#f3efe6"), (1, "#e6dfcf")]) + lg("cell", [(0, "#4b5bd6"), (1, "#25307a")], 1, 0) + SHADOW
    b = [bgr("url(#bg)"), '<rect y="470" width="1200" height="160" fill="#d8cfbb"/>']
    # ruler
    b.append('<line x1="70" y1="470" x2="560" y2="470" stroke="#3a3326" stroke-width="2"/>')
    for i in range(0, 50):
        x = 70 + i * 10
        h = 14 if i % 5 == 0 else 7
        b.append(f'<line x1="{x}" y1="470" x2="{x}" y2="{470 + h}" stroke="#3a3326"/>')
    cells = [(80, 130, "280 Ah", "2018"), (200, 150, "314 Ah", "2023"), (340, 250, "587 Ah", "2026")]
    for x, h, lab, yr in cells:
        w = 70 if h < 200 else 110
        b.append(f'<g filter="url(#sh)"><rect x="{x}" y="{470 - h}" width="{w}" height="{h}" rx="6" fill="url(#cell)"/></g>')
        b.append(f'<rect x="{x + 12}" y="{462 - h}" width="14" height="10" fill="#c9cdd6"/><rect x="{x + w - 26}" y="{462 - h}" width="14" height="10" fill="#c9cdd6"/>')
        b.append(f'<rect x="{x + 8}" y="{470 - h + 30}" width="{w - 16}" height="22" fill="#fff" opacity=".85"/>' + t(x + w / 2, 470 - h + 46, lab, 13, "#25307a", 800, "middle"))
        b.append(t(x + w / 2, 512, yr, 15, "#3a3326", 800, "middle"))
    # container cutaway
    b.append('<g transform="translate(610 200)" filter="url(#sh)"><rect width="520" height="270" fill="#fbfbf8" stroke="#6a6a62" stroke-width="3"/>'
             '<rect x="12" y="12" width="496" height="246" fill="#20283f"/></g>')
    for r in range(5):
        for c in range(22):
            b.append(f'<rect x="{632 + c * 22}" y="{224 + r * 48}" width="18" height="40" rx="2" fill="url(#cell)" stroke="#9fb0ff" stroke-opacity=".3"/>')
    b.append('<g transform="translate(870 145)"><rect x="-120" y="-34" width="240" height="56" rx="28" fill="#ff7a3c"/>'
             + t(0, 3, "6.25 MWh", 28, "#fff", 800, "middle") + '</g>')
    b.append(t(870, 512, "ONE 20-FOOT CONTAINER", 14, "#3a3326", 800, "middle", ls=2))
    b.append(t(870, 540, "was 3.72 MWh in 2018", 15, "#3a3326", 500, "middle", op=.8))
    b.append(kicker(70, 80, "SOLAR TECHNOLOGY · STORAGE", "#c2531f"))
    b.append(t(70, 132, "Bigger cells, fuller boxes", 44, "#1d2133", 800))
    b.append(t(70, 172, "How 587 Ah LFP cells reshape grid batteries", 18, "#1d2133", 500, op=.8))
    b.append(t(1140, 612, "Illustration: solarwo.news", 11, "#3a3326", 500, "end", op=.7))
    return svg("".join(b), d, "Three battery cells of growing size, 280, 314 and 587 amp-hours, beside an opened 20-foot container labelled 6.25 MWh")


# 4. Sodium-ion: salt crystals vs lithium in a winter landscape
def sodium():
    d = lg("bg", [(0, "#cfe3f2"), (1, "#f4f8fb")]) + lg("na", [(0, "#2f8fd6"), (1, "#0f4f8f")], 1, 0) + lg("li", [(0, "#a9b1bd"), (1, "#5f6875")], 1, 0) + SHADOW + BLUR
    b = [bgr("url(#bg)")]
    # mountains + snow
    b.append(poly([(0, 420), (140, 300), (260, 380), (420, 250), (600, 400), (760, 290), (930, 390), (1080, 280), (1200, 360), (1200, 630), (0, 630)], "#a7c1d8"))
    b.append(poly([(420, 250), (470, 290), (440, 300), (400, 275)], "#fff"))
    b.append(poly([(1080, 280), (1120, 310), (1090, 318), (1050, 302)], "#fff"))
    b.append('<path d="M0 470 C300 440 700 500 1200 460 V630 H0Z" fill="#f7fbff"/>')
    rr = random.Random(8)
    b += [f'<circle cx="{rr.uniform(0, W):.0f}" cy="{rr.uniform(0, 600):.0f}" r="{rr.uniform(1.5, 3.5):.1f}" fill="#fff" opacity=".85"/>' for _ in range(90)]
    # container in snow
    b.append('<g transform="translate(900 380)" filter="url(#sh)"><rect width="230" height="110" fill="#f2f4f6" stroke="#8a9aa8"/>'
             + "".join(f'<rect x="{14 + i * 54}" y="16" width="40" height="78" fill="#dfe6ec" stroke="#aab6c2"/>' for i in range(4))
             + '<path d="M-6 0 h242 l-8 -12 h-226z" fill="#fff"/></g>')
    b.append(t(1015, 516, "−20 °C", 16, "#0f4f8f", 800, "middle"))
    # split cell
    b.append('<g transform="translate(470 180)" filter="url(#sh)"><rect width="150" height="280" rx="14" fill="url(#na)"/>'
             '<rect x="150" width="150" height="280" rx="14" fill="url(#li)"/><rect x="138" width="24" height="280" fill="#fff" opacity=".9"/></g>')
    # salt crystals (cubes) on sodium side
    for i in range(9):
        x, y = 490 + (i % 3) * 42, 230 + (i // 3) * 64
        b.append(f'<g transform="translate({x} {y})"><polygon points="0,10 16,0 32,10 16,20" fill="#e9f5ff"/><polygon points="0,10 16,20 16,40 0,30" fill="#bcdcf5"/>'
                 f'<polygon points="16,20 32,10 32,30 16,40" fill="#8fc2ea"/></g>')
    for i in range(6):
        b.append(f'<circle cx="{660 + (i % 2) * 60}" cy="{240 + (i // 2) * 76}" r="18" fill="#d9dde3" stroke="#4a525e" stroke-width="2"/>')
        b.append(t(660 + (i % 2) * 60, 246 + (i // 2) * 76, "Li", 14, "#4a525e", 800, "middle"))
    b.append(t(545, 500, "Na", 40, "#0f4f8f", 800, "middle") + t(695, 500, "Li", 40, "#5f6875", 800, "middle"))
    b.append(t(545, 526, "sodium · salt", 13, "#0f4f8f", 600, "middle") + t(695, 526, "lithium", 13, "#5f6875", 600, "middle"))
    # stat card
    b.append('<g transform="translate(70 300)"><rect width="320" height="150" rx="12" fill="#0f2a44" opacity=".9"/>'
             + t(20, 32, "CELL ENERGY DENSITY", 12, "#8fc2ea", 800, ls=2)
             + '<rect x="20" y="52" width="245" height="26" rx="4" fill="#2f8fd6"/>' + t(28, 71, "Sodium-ion ~175 Wh/kg", 14, "#fff", 700)
             + '<rect x="20" y="92" width="287" height="26" rx="4" fill="#8a93a0"/>' + t(28, 111, "Advanced LFP ~205 Wh/kg", 14, "#fff", 700) + '</g>')
    b.append(kicker(70, 80, "SOLAR TECHNOLOGY · STORAGE", "#0f4f8f"))
    b.append(t(70, 132, "Salt instead of lithium", 44, "#0f2a44", 800))
    b.append(t(70, 172, "Are sodium-ion batteries ready for solar storage?", 18, "#0f2a44", 500, op=.8))
    b.append(t(1140, 612, "Data: pv magazine. Illustration: solarwo.news", 11, "#0f2a44", 500, "end", op=.7))
    return svg("".join(b), d, "A battery cell split into a sodium half with salt crystals and a lithium half, in a snowy landscape with a storage container")


# 5. Grid-forming: the inverter as conductor of an orchestra of waves
def gridforming():
    d = lg("bg", [(0, "#2a0f1e"), (1, "#0d0a1a")]) + rg("spot", [(0, "#ffe6a8", .55), (1, "#ffe6a8", 0)]) + SHADOW + BLUR
    b = [bgr("url(#bg)"), '<ellipse cx="420" cy="260" rx="300" ry="380" fill="url(#spot)"/>']
    # stage
    b.append('<path d="M0 520 Q600 480 1200 520 V630 H0Z" fill="#3b1a14"/><path d="M0 520 Q600 480 1200 520" stroke="#c9873a" stroke-width="4" fill="none"/>')
    # curtains
    for side in (0, 1):
        for k in range(5):
            x = 0 + k * 22 if side == 0 else 1200 - k * 22 - 22
            b.append(f'<rect x="{x}" y="0" width="22" height="520" fill="#7a1528" opacity="{0.9 - k * 0.12:.2f}"/>')
    # podium + inverter conductor
    b.append('<rect x="360" y="430" width="120" height="70" fill="#5a2a1c"/><rect x="350" y="420" width="140" height="14" fill="#c9873a"/>')
    b.append('<g filter="url(#sh)"><rect x="370" y="290" width="100" height="130" rx="10" fill="#eef1f4"/><rect x="386" y="310" width="68" height="34" rx="4" fill="#14213d"/>'
             '<path d="M392 327 q8 -14 16 0 t16 0 t16 0" stroke="#5be0a8" stroke-width="3" fill="none"/>'
             + "".join(f'<rect x="{392 + i * 14}" y="360" width="8" height="40" rx="2" fill="#c9cdd6"/>' for i in range(5)) + '</g>')
    # baton arm
    b.append('<line x1="465" y1="300" x2="560" y2="200" stroke="#eef1f4" stroke-width="8" stroke-linecap="round"/><line x1="560" y1="200" x2="640" y2="140" stroke="#fff" stroke-width="3"/>')
    b.append('<circle cx="640" cy="140" r="5" fill="#ffd65c"/>')
    # steady wave (formed)
    pts = " ".join(f"{x},{240 + 40 * math.sin((x - 640) / 46):.1f}" for x in range(640, 1180, 4))
    b.append(f'<polyline points="{pts}" stroke="#ffd65c" stroke-width="5" fill="none"/>')
    b.append(t(1150, 178, "GRID-FORMING", 14, "#ffd65c", 800, "end", ls=2) + t(1150, 198, "sets voltage &amp; frequency", 13, "#fff", 500, "end", op=.8))
    # jittery followers
    rr = random.Random(3)
    for k in range(3):
        y0 = 360 + k * 46
        pts = " ".join(f"{x},{y0 + 18 * math.sin((x - 600) / 46 + 0.4 * k) + rr.uniform(-6, 6):.1f}" for x in range(600, 1180, 8))
        b.append(f'<polyline points="{pts}" stroke="#7fb2ff" stroke-width="2" fill="none" opacity="{0.7 - k * 0.15:.2f}"/>')
    b.append(t(1150, 506, "GRID-FOLLOWING", 13, "#7fb2ff", 800, "end", ls=2))
    # battery orchestra seats
    for i in range(7):
        x = 150 + i * 120
        if 330 < x < 520:
            continue
        b.append(f'<g transform="translate({x} 545)"><rect width="80" height="44" fill="#eef1f4"/><rect x="58" y="10" width="12" height="24" fill="#3fd17f"/></g>')
    b.append(kicker(140, 80, "SOLAR TECHNOLOGY · INVERTERS", "#ffd65c"))
    b.append(t(140, 132, "Keeping the beat", 44, "#fff", 800))
    b.append(t(140, 172, "How grid-forming inverters stabilise the grid", 18, "#fff", 500, op=.8))
    b.append(t(1150, 620, "Illustration: solarwo.news", 11, "#fff", 500, "end", op=.6))
    return svg("".join(b), d, "An inverter on a podium conducting a steady sine wave while grid-following waves jitter, with battery cabinets seated like an orchestra")


# 6. VPP: isometric neighbourhood whose devices rise into one glowing power-plant outline
def vpp():
    d = lg("bg", [(0, "#071226"), (1, "#0f2142")]) + SHADOW + BLUR
    b = [bgr("url(#bg)")]
    # price curve at horizon
    pts = " ".join(f"{x},{300 - 55 * math.exp(-((x - 900) / 120) ** 2) + 40 * math.exp(-((x - 420) / 160) ** 2):.1f}" for x in range(0, 1201, 10))
    b.append(f'<polyline points="{pts}" stroke="#ff8a5c" stroke-width="2.5" fill="none" opacity=".7"/>' + t(1150, 232, "PRICE", 11, "#ff8a5c", 800, "end", ls=2))
    # power-plant ghost outline in sky
    b.append('<g transform="translate(840 60)" opacity=".95"><g filter="url(#blur)" opacity=".5"><rect x="0" y="80" width="260" height="90" fill="#ffd65c"/></g>'
             '<path d="M0 170 V80 H260 V170 M40 80 V20 H80 V80 M120 80 V0 H160 V80 M200 80 V40 H240" stroke="#ffd65c" stroke-width="3" fill="none" stroke-dasharray="7 6"/>'
             + t(130, 135, "VIRTUAL POWER PLANT", 13, "#ffd65c", 800, "middle", ls=2) + '</g>')
    hub = (970, 230)
    # isometric houses
    def house(cx, cy):
        s = []
        s.append(poly([(cx - 40, cy), (cx, cy - 20), (cx + 40, cy), (cx, cy + 20)], "#20355e"))
        s.append(poly([(cx - 40, cy), (cx, cy + 20), (cx, cy + 56), (cx - 40, cy + 36)], "#e9e2d2"))
        s.append(poly([(cx, cy + 20), (cx + 40, cy), (cx + 40, cy + 36), (cx, cy + 56)], "#c9c0ad"))
        s.append(poly([(cx - 34, cy - 2), (cx - 2, cy - 18), (cx + 10, cy - 12), (cx - 22, cy + 4)], "#2f5bd6", 'stroke="#9fb7ff" stroke-width=".8"'))
        s.append(f'<rect x="{cx - 30}" y="{cy + 24}" width="9" height="14" fill="#ffd27a"/>')
        s.append(f'<rect x="{cx + 12}" y="{cy + 22}" width="10" height="16" fill="#fff"/><rect x="{cx + 14}" y="{cy + 30}" width="6" height="6" fill="#3fd17f"/>')
        s.append(f'<rect x="{cx + 26}" y="{cy + 22}" width="10" height="12" fill="#9aa4b2"/>')
        return "".join(s)
    spots = []
    for r in range(4):
        for c in range(7):
            cx = 140 + c * 150 + (r % 2) * 75
            cy = 380 + r * 62
            if cx > 1160:
                continue
            spots.append((cx, cy))
    for cx, cy in spots:
        b.append(f'<path d="M{cx + 17} {cy + 22} Q{(cx + hub[0]) / 2} {min(cy, hub[1]) - 40} {hub[0]} {hub[1]}" stroke="#5be0a8" stroke-opacity=".28" fill="none"/>')
    for cx, cy in spots:
        b.append(house(cx, cy))
    b.append(f'<circle cx="{hub[0]}" cy="{hub[1]}" r="10" fill="#5be0a8"/>')
    # legend
    b.append('<g transform="translate(70 230)"><rect width="300" height="110" rx="10" fill="#0a1830" opacity=".85" stroke="#5be0a8" stroke-opacity=".4"/>'
             + t(18, 30, "EACH HOME", 12, "#5be0a8", 800, ls=2)
             + '<rect x="18" y="48" width="14" height="14" fill="#2f5bd6"/>' + t(40, 60, "solar", 13, "#fff", 500)
             + '<rect x="100" y="48" width="14" height="14" fill="#fff"/>' + t(122, 60, "battery", 13, "#fff", 500)
             + '<rect x="196" y="48" width="14" height="14" fill="#9aa4b2"/>' + t(218, 60, "heat pump", 13, "#fff", 500)
             + t(18, 92, "+ smart meter · dynamic tariff", 13, "#fff", 500, op=.8) + '</g>')
    b.append(kicker(70, 80, "SOLAR TECHNOLOGY · DIGITAL ENERGY", "#5be0a8"))
    b.append(t(70, 132, "A power plant made of homes", 44, "#fff", 800))
    b.append(t(70, 172, "How software links batteries into virtual power plants", 18, "#fff", 500, op=.8))
    b.append(t(1140, 620, "Illustration: solarwo.news", 11, "#fff", 500, "end", op=.6))
    return svg("".join(b), d, "Houses with solar roofs, batteries and heat pumps linked by data lines into a glowing virtual power plant outline above a price curve")


ART = {"perovskite-silicon-tandem-solar-cells-explained-2026": tandem,
       "copper-instead-of-silver-solar-cell-metallisation-explained-2026": copper,
       "large-format-lfp-cells-587ah-6-mwh-battery-containers-explained-2026": lfp,
       "sodium-ion-batteries-stationary-storage-explained-2026": sodium,
       "grid-forming-inverters-explained-2026": gridforming,
       "virtual-power-plants-smart-meters-energy-digitalisation-explained-2026": vpp}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/tech2svg"
    os.makedirs(out, exist_ok=True)
    for k, f in ART.items():
        open(os.path.join(out, k + ".svg"), "w").write(f())
        print("wrote", k)
