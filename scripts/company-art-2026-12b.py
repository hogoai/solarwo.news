#!/usr/bin/env python3
"""Original concept illustrations for 20 module, inverter, storage, mounting, developer,
installer and software companies (1200x630 SVG). No logos, product photos or third-party
artwork: every shape is drawn here. Writes to public/images/companies/."""
import importlib.util, math, os, random, sys

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("ca", os.path.join(_here, "company-art.py"))
ca = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(ca)
svg, lin, rad, poly, text, grain, GRAIN, stars, W, H = ca.svg, ca.lin, ca.rad, ca.poly, ca.text, ca.grain, ca.GRAIN, ca.stars, ca.W, ca.H
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(_here, "..", "public", "images", "companies")


def bg(id_="bg"):
    return f'<rect width="{W}" height="{H}" fill="url(#{id_})"/>'


def label(x, y, kicker, name, sub, col="#fff", acc="#ffd65c", anchor="start"):
    return (text(x, y, kicker, 13, acc, 700, anchor, ls=0.22) + text(x, y + 46, name, 42, col, 800, anchor, ls=0.01)
            + text(x, y + 76, sub, 16, col, 500, anchor, op=0.82, ls=0.02))


def card(x, y, w, h, fill="#0d1424", op=0.72, stroke="#fff", sop=0.18, r=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" opacity="{op}" stroke="{stroke}" stroke-opacity="{sop}"/>'


def cells(x, y, w, h, rows, cols, fill, line="#fff", lop=0.2, extra=""):
    s = [f'<g {extra}><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>']
    for i in range(1, cols):
        s.append(f'<line x1="{x + w * i / cols:.1f}" y1="{y}" x2="{x + w * i / cols:.1f}" y2="{y + h}" stroke="{line}" stroke-opacity="{lop}"/>')
    for j in range(1, rows):
        s.append(f'<line x1="{x}" y1="{y + h * j / rows:.1f}" x2="{x + w}" y2="{y + h * j / rows:.1f}" stroke="{line}" stroke-opacity="{lop}"/>')
    s.append('</g>')
    return "".join(s)


# 1. JinkoSolar: tiger stripes made of module rows across rolling hills
def jinkosolar():
    d = lin("bg", [(0, "#ffb347"), (0.6, "#f07b2c"), (1, "#c2461d")]) + rad("sun", [(0, "#fff3c9"), (1, "#ffcf6b", 0)]) + grain()
    b = [bg(), '<circle cx="980" cy="150" r="190" fill="url(#sun)"/><circle cx="980" cy="150" r="58" fill="#fff0c2"/>']
    hills = [(260, "#e9893a"), (330, "#d9702c"), (410, "#c45a22"), (500, "#a94619")]
    for k, (y0, col) in enumerate(hills):
        pts = " ".join(f"{x},{y0 + 34 * math.sin(x / (170 + k * 40) + k):.1f}" for x in range(0, 1201, 20))
        b.append(f'<polygon points="0,630 {pts} 1200,630" fill="{col}"/>')
        # tiger stripes = dark module rows following the hill line
        for i in range(-1, 15):
            x0 = i * 90 + (k % 2) * 45
            yy = y0 + 34 * math.sin(x0 / (170 + k * 40) + k)
            ln = 34 + 14 * ((i * 7 + k * 3) % 4)
            bend = 18 + 6 * k
            b.append(f'<path d="M{x0} {yy + 8:.0f} q{bend} {ln * 0.5:.0f} {bend * 0.4:.0f} {ln:.0f} l14 -4 q{bend * 0.2:.0f} {-ln * 0.5:.0f} {-bend + 10} {-ln + 4:.0f}z" '
                     f'fill="#141a2e" opacity=".88"/>')
            b.append(f'<path d="M{x0 + 4} {yy + 12:.0f} q{bend - 4} {ln * 0.45:.0f} {bend * 0.4:.0f} {ln - 6:.0f}" stroke="#5f7bd6" stroke-opacity=".55" stroke-width="1.5" fill="none"/>')
    # counter badge
    b.append('<g transform="translate(860 300)">' + card(0, 0, 280, 120, "#1a1208", 0.78, "#ffd65c", 0.5)
             + text(22, 34, "CUMULATIVE SHIPMENTS", 12, "#ffd65c", 700, ls=0.2)
             + text(22, 92, "390+ GW", 52, "#fff", 800, ls=0.0) + '</g>')
    b.append(label(60, 80, "MODULE MAKER · CHINA", "JinkoSolar", "TOPCon rows striped across the land", col="#2a1206", acc="#5b1f08"))
    b.append(GRAIN)
    return svg("".join(b), d, "JinkoSolar concept illustration")


# 2. JA Solar: deep-blue ocean of cells with a cross-section showing rear contacts
def ja_solar():
    d = lin("bg", [(0, "#04122e"), (0.5, "#0a2a66"), (1, "#0d4aa6")]) + lin("cs", [(0, "#1e5fd0"), (1, "#0a2a66")]) + grain()
    b = [bg(), stars(50, 7, 230, 0.6)]
    for k in range(9):
        y0 = 250 + k * 42
        amp = 10 + k * 4
        pts = [(x, y0 + amp * math.sin(x / 90 + k * 0.7)) for x in range(-20, 1240, 40)]
        path = "M" + " L".join(f"{x},{y:.1f}" for x, y in pts)
        b.append(f'<path d="{path} L1240,640 L-20,640Z" fill="#0b3c8f" opacity="{0.35 + k * 0.07:.2f}"/>')
        for x, y in pts[::1]:
            b.append(f'<rect x="{x - 17}" y="{y - 3:.1f}" width="34" height="{6 + k * 1.2:.1f}" fill="#123f99" stroke="#7fb2ff" stroke-opacity=".35" stroke-width=".8"/>')
    # cross-section inset
    b.append('<g transform="translate(700 70)">' + card(0, 0, 440, 210, "#020a1c", 0.82, "#7fb2ff", 0.4)
             + text(22, 32, "CELL CROSS-SECTION", 12, "#7fb2ff", 700, ls=0.2)
             + '<rect x="30" y="70" width="380" height="16" fill="#3d7ef0"/><rect x="30" y="86" width="380" height="54" fill="url(#cs)"/>'
             + "".join(f'<path d="M{40 + i * 26} 50 l6 16 l6 -16" stroke="#ffe08a" stroke-width="2" fill="none"/>' for i in range(14))
             + "".join(f'<rect x="{40 + i * 38}" y="140" width="{20}" height="14" fill="{"#ffd65c" if i % 2 else "#c9d3df"}"/>' for i in range(10))
             + text(30, 184, "front: no metal  ·  rear: interleaved contacts", 13, "#fff", 500, op=0.85, ls=0.03) + '</g>')
    b.append(label(60, 80, "MODULE MAKER · CHINA", "JA Solar", "From DeepBlue waves to back-contact cells", acc="#7fb2ff"))
    b.append(GRAIN)
    return svg("".join(b), d, "JA Solar concept illustration")


# 3. Canadian Solar: maple-leaf array + storage containers + factory on plains
def canadian_solar():
    d = lin("bg", [(0, "#dfeef5"), (1, "#f7efe0")]) + lin("gr", [(0, "#c9b98a"), (1, "#a8955f")]) + grain()
    leaf = [(0, -150), (18, -95), (52, -110), (42, -45), (95, -78), (88, -40), (130, -32), (95, 0), (110, 30), (40, 20), (12, 60), (8, 120),
            (-8, 120), (-12, 60), (-40, 20), (-110, 30), (-95, 0), (-130, -32), (-88, -40), (-95, -78), (-42, -45), (-52, -110), (-18, -95)]
    lp = " ".join(f"{x * 1.35 + 330:.0f},{y * 1.35 + 330:.0f}" for x, y in leaf)
    b = [bg(), f'<rect y="430" width="{W}" height="200" fill="url(#gr)"/>',
         f'<clipPath id="lf"><polygon points="{lp}"/></clipPath>',
         f'<polygon points="{lp}" fill="#c8102e" opacity=".12" transform="translate(10 12)"/>',
         '<g clip-path="url(#lf)">' + cells(130, 120, 400, 400, 16, 16, "#1b3a6e", "#a9c4ff", 0.45) + '</g>',
         f'<polygon points="{lp}" fill="none" stroke="#c8102e" stroke-width="5"/>']
    # battery containers
    for i in range(4):
        x = 640 + i * 128
        b.append(f'<g transform="translate({x} 400)"><rect width="112" height="70" fill="#f4f6f8" stroke="#90a0b0"/>'
                 + "".join(f'<rect x="{8 + j * 26}" y="12" width="18" height="46" fill="#dfe5ea" stroke="#b0bcc8"/>' for j in range(4))
                 + f'<rect x="0" y="70" width="112" height="8" fill="#6b7a88"/><rect x="88" y="-12" width="16" height="12" fill="#3fbf7f"/></g>')
    # factory
    b.append('<g transform="translate(700 250)"><polygon points="0,110 0,40 70,0 70,40 140,0 140,40 210,0 210,40 280,0 280,110" fill="#5c6b7a"/>'
             '<rect x="300" y="10" width="16" height="100" fill="#4b5865"/>'
             + "".join(f'<rect x="{18 + i * 44}" y="62" width="30" height="22" fill="#ffd65c" opacity=".85"/>' for i in range(6)) + '</g>')
    b.append(text(640, 520, "MODULES  ·  e-STORAGE  ·  PROJECTS", 14, "#3a2f18", 700, ls=0.2))
    b.append(label(640, 80, "MODULES &amp; STORAGE · GLOBAL", "Canadian Solar", "Panels, batteries and US factories", col="#14223a", acc="#c8102e"))
    b.append(GRAIN)
    return svg("".join(b), d, "Canadian Solar concept illustration")


# 4. Aiko: module seen from behind with glowing interdigitated contact fingers
def aiko():
    d = lin("bg", [(0, "#060606"), (1, "#17140c")]) + lin("gold", [(0, "#ffe9a3"), (1, "#d49b2a")], 0, 0, 1, 0) + grain() \
        + '<filter id="gl"><feGaussianBlur stdDeviation="4"/></filter>'
    b = [bg()]
    ox, oy, cw, ch = 560, 70, 150, 150
    for r in range(3):
        for c in range(4):
            x, y = ox + c * (cw + 8), oy + r * (ch + 8)
            b.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="#101418" stroke="#2a2f36"/>')
            fingers = []
            for i in range(9):
                yy = y + 14 + i * 14.5
                if i % 2 == 0:
                    fingers.append(f'M{x + 10} {yy:.1f} H{x + cw - 26}')
                else:
                    fingers.append(f'M{x + 26} {yy:.1f} H{x + cw - 10}')
            fp = " ".join(fingers)
            b.append(f'<path d="{fp}" stroke="url(#gold)" stroke-width="5" filter="url(#gl)" opacity=".6"/>')
            b.append(f'<path d="{fp}" stroke="url(#gold)" stroke-width="2.4" stroke-linecap="round"/>')
            b.append(f'<line x1="{x + 10}" y1="{y + 12}" x2="{x + 10}" y2="{y + ch - 12}" stroke="#ffe9a3" stroke-width="3"/>'
                     f'<line x1="{x + cw - 10}" y1="{y + 12}" x2="{x + cw - 10}" y2="{y + ch - 12}" stroke="#c9d3df" stroke-width="3"/>')
    # front view thumbnail
    b.append('<g transform="translate(60 330)">' + card(0, 0, 400, 220, "#1a1a1a", 0.9, "#ffe9a3", 0.35)
             + text(22, 32, "FRONT · NOTHING IN THE WAY OF LIGHT", 12, "#ffe9a3", 700, ls=0.16)
             + cells(26, 52, 348, 130, 4, 8, "#0b0d10", "#3a3f46", 0.6)
             + "".join(f'<line x1="{60 + i * 40}" y1="0" x2="{100 + i * 40}" y2="52" stroke="#fff6d0" stroke-opacity=".5"/>' for i in range(8))
             + text(26, 206, "25% module efficiency in mass production", 13, "#fff", 500, op=0.85, ls=0.03) + '</g>')
    b.append(label(60, 80, "MODULE MAKER · CHINA", "Aiko", "All the contacts live on the back", acc="#ffd65c"))
    b.append(GRAIN)
    return svg("".join(b), d, "Aiko concept illustration")


# 5. Qcells: one factory roof, ingot -> wafers -> cells -> modules, Georgia pines
def qcells():
    d = lin("bg", [(0, "#d7ecf1"), (1, "#f5f1e6")]) + lin("ing", [(0, "#c7ccd6"), (0.5, "#f3f5f8"), (1, "#8a93a3")], 0, 0, 1, 0) + grain()
    b = [bg(), '<rect y="500" width="1200" height="130" fill="#7a9a52"/>']
    for i in range(16):
        x = 20 + i * 76 + (i % 3) * 8
        h = 110 + (i * 37 % 50)
        b.append(f'<g transform="translate({x} {500 - h})"><rect x="-4" y="{h - 26}" width="8" height="26" fill="#5b3b22"/>'
                 + "".join(f'<polygon points="0,{k * 26} {-22 + k * 3},{k * 26 + 40} {22 - k * 3},{k * 26 + 40}" fill="#2f5a34"/>' for k in range(int(h / 30)))
                 + '</g>')
    # factory cutaway
    b.append('<g transform="translate(90 230)"><rect width="1020" height="250" fill="#fafbfc" stroke="#6b7a88" stroke-width="3"/>'
             '<polygon points="-20,0 510,-60 1040,0" fill="#e1e7ee" stroke="#6b7a88" stroke-width="3"/>'
             '<rect x="0" y="210" width="1020" height="14" fill="#9aa7b4"/>')
    # stage 1 ingot
    b.append('<rect x="70" y="60" width="60" height="140" rx="30" fill="url(#ing)" stroke="#6b7a88"/>')
    # stage 2 wafers
    b.append("".join(f'<rect x="{300 + i * 10}" y="{110 - i * 6}" width="70" height="70" fill="#9aa3b5" stroke="#566070" opacity=".95"/>' for i in range(5)))
    # stage 3 cells
    b.append("".join(f'<g transform="translate({560 + (i % 3) * 52} {80 + (i // 3) * 52})">' + cells(0, 0, 46, 46, 3, 3, "#1f3f8a", "#c9d3df", 0.6) + '</g>' for i in range(6)))
    # stage 4 module
    b.append(cells(820, 60, 150, 140, 6, 4, "#1a2f6a", "#c9d3df", 0.55))
    for x in (180, 440, 730):
        b.append(f'<path d="M{x} 130 h50 m-14 -12 l14 12 l-14 12" stroke="#e8743b" stroke-width="5" fill="none" stroke-linecap="round"/>')
    for x, t in [(100, "INGOT"), (345, "WAFER"), (630, "CELL"), (895, "MODULE")]:
        b.append(text(x, 240, t, 14, "#fff", 800, "middle", ls=0.2))
    b.append('</g>')
    b.append(label(60, 70, "MODULE MAKER · USA", "Qcells", "Ingot to module under one roof in Georgia", col="#13233d", acc="#e8743b"))
    b.append(GRAIN)
    return svg("".join(b), d, "Qcells concept illustration")


# 6. Tongwei: polysilicon rods and granules pour into a funnel that prints cells; Sichuan peaks
def tongwei():
    d = lin("bg", [(0, "#cfd8e3"), (1, "#eef0ea")]) + lin("rod", [(0, "#8d96a6"), (0.5, "#eef2f7"), (1, "#6f7889")], 0, 0, 1, 0) \
        + lin("fun", [(0, "#4a5464"), (1, "#2a313c")], 0, 0, 1, 0) + grain()
    b = [bg()]
    for k, (col, base) in enumerate([("#a9b6c6", 360), ("#8b99ab", 420), ("#6d7d90", 480)]):
        r = random.Random(k)
        pts = [(0, base)] + [(x, base - r.uniform(40, 170 - k * 40)) for x in range(60, 1200, 90)] + [(1200, base)]
        b.append(poly(pts + [(1200, 630), (0, 630)], col, f'opacity="{0.5 + k * 0.2}"'))
    # rods
    for i, (x, h) in enumerate([(90, 300), (140, 260), (190, 320), (240, 280)]):
        b.append(f'<rect x="{x}" y="{560 - h}" width="38" height="{h}" rx="6" fill="url(#rod)" stroke="#5a6475"/>')
        b.append("".join(f'<circle cx="{x + 8 + (j * 13) % 26}" cy="{560 - h + 14 + j * 22}" r="4" fill="#fff" opacity=".35"/>' for j in range(h // 24)))
    # granules pouring
    rr = random.Random(3)
    for _ in range(140):
        t = rr.random()
        x = 340 + t * 200 + rr.uniform(-12, 12) * (1 - t)
        y = 140 + t * 70 + rr.uniform(-18, 18)
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr.uniform(2.5, 5):.1f}" fill="#d6dce6" stroke="#7d8797" stroke-width=".6"/>')
    b.append('<polygon points="500,190 700,190 630,320 570,320" fill="url(#fun)"/><rect x="570" y="320" width="60" height="40" fill="#2a313c"/>')
    # conveyor of cells
    b.append('<rect x="560" y="360" width="620" height="16" fill="#3a4250"/>')
    for i in range(8):
        b.append(f'<g transform="translate({600 + i * 72} {296})">' + cells(0, 0, 60, 60, 4, 4, "#1d3f8f", "#cfe0ff", 0.55) + '</g>')
    b.append('<g transform="translate(860 70)">' + card(0, 0, 290, 160, "#0e1520", 0.8)
             + text(20, 32, "HALF-YEAR 2025", 12, "#9fd0ff", 700, ls=0.2)
             + text(20, 78, "~30%", 40, "#fff", 800, ls=0) + text(150, 78, "of polysilicon", 14, "#fff", 500, op=0.8, ls=0.02)
             + text(20, 130, "49.9 GW", 40, "#fff", 800, ls=0) + text(212, 130, "of cells", 14, "#fff", 500, op=0.8, ls=0.02) + '</g>')
    b.append(label(320, 450, "WAFERS &amp; CELLS · CHINA", "Tongwei", "Silicon in, cells out, at world scale", col="#10182a", acc="#1d5fd0"))
    b.append(GRAIN)
    return svg("".join(b), d, "Tongwei concept illustration")


# 7. Enphase: roof from above, a microinverter under every panel, wired to a battery
def enphase():
    d = lin("bg", [(0, "#1d2a24"), (1, "#0e1713")]) + grain() + '<filter id="gl"><feGaussianBlur stdDeviation="3"/></filter>'
    b = [bg()]
    # roof planes
    b.append(poly([(470, 80), (1130, 80), (1060, 330), (540, 330)], "#4a3f39"))
    b.append(poly([(540, 330), (1060, 330), (1130, 560), (470, 560)], "#3d342f"))
    b.append('<line x1="540" y1="330" x2="1060" y2="330" stroke="#6b5c53" stroke-width="6"/>')
    pts = []
    for r in range(2):
        for c in range(5):
            x, y = 560 + c * 96, 110 + r * 104
            if (r, c) == (0, 4):
                continue
            b.append(cells(x, y, 86, 94, 4, 3, "#152a5e", "#b6c8ff", 0.4))
            pts.append((x + 43, y + 70))
    for r in range(2):
        for c in range(4):
            x, y = 600 + c * 100, 352 + r * 100
            b.append(cells(x, y, 90, 90, 3, 4, "#1a3270", "#b6c8ff", 0.4))
            pts.append((x + 45, y + 68))
    # shade blob
    b.append('<ellipse cx="1010" cy="460" rx="110" ry="80" fill="#000" opacity=".35"/>')
    # micro dots + wiring
    path = "M" + " L".join(f"{x},{y}" for x, y in pts) + " L330,470"
    b.append(f'<path d="{path}" stroke="#ff8a3d" stroke-width="2" fill="none" opacity=".65"/>')
    for x, y in pts:
        b.append(f'<circle cx="{x}" cy="{y}" r="11" fill="#ff8a3d" filter="url(#gl)" opacity=".8"/><rect x="{x - 8}" y="{y - 6}" width="16" height="12" rx="3" fill="#ffb37a"/>')
    # battery + meter
    b.append('<g transform="translate(240 360)"><rect width="90" height="170" rx="12" fill="#eef1ee"/>'
             + "".join(f'<rect x="20" y="{120 - i * 26}" width="50" height="18" rx="4" fill="#45c486" opacity="{0.4 + i * 0.15}"/>' for i in range(5))
             + '</g><g transform="translate(130 440)"><circle r="38" fill="#eef1ee"/><circle r="28" fill="#1d2a24"/><line x1="0" y1="0" x2="16" y2="-14" stroke="#ff8a3d" stroke-width="4"/></g>')
    b.append(text(140, 572, "PANEL-LEVEL CONVERSION · BATTERY · METER COLLAR", 12, "#ff8a3d", 700, ls=0.18))
    b.append(label(60, 80, "INVERTERS · USA", "Enphase", "One small inverter under every panel", acc="#ff8a3d"))
    b.append(GRAIN)
    return svg("".join(b), d, "Enphase concept illustration")


# 8. SolarEdge: optimizers on each panel, DC streams joining like rivers into one inverter
def solaredge():
    d = lin("bg", [(0, "#eaf3f7"), (1, "#d6e7ee")]) + lin("riv", [(0, "#6fc3e8"), (1, "#1f6fb5")], 0, 0, 1, 0) + grain()
    b = [bg()]
    srcs = []
    for r in range(4):
        for c in range(4):
            x, y = 70 + c * 130, 180 + r * 100
            b.append(cells(x, y, 110, 70, 3, 5, "#1e3b74", "#cfe0ff", 0.45))
            b.append(f'<rect x="{x + 40}" y="{y + 72}" width="30" height="16" rx="3" fill="#ff5a36"/>')
            srcs.append((x + 55, y + 88, r))
    for x, y, r in srcs:
        b.append(f'<path d="M{x} {y} C{x + 60} {y + 20}, {640} {300 + r * 40}, {840} {360}" stroke="url(#riv)" stroke-width="{3 + r}" fill="none" opacity=".75"/>')
    b.append('<g transform="translate(840 280)"><rect width="150" height="170" rx="14" fill="#fff" stroke="#9fb3c2" stroke-width="3"/>'
             '<rect x="22" y="24" width="106" height="44" rx="6" fill="#1e3b74"/><path d="M34 46 q12 -18 24 0 t24 0 t24 0" stroke="#6fc3e8" stroke-width="3" fill="none"/>'
             + text(75, 110, "DC → AC", 18, "#1e3b74", 800, "middle", ls=0.06) + '</g>')
    b.append('<path d="M990 365 C1060 365 1080 300 1160 300" stroke="#ff5a36" stroke-width="5" fill="none"/>')
    b.append('<g transform="translate(1100 220)"><polygon points="0,80 40,40 80,80" fill="#c94f2f"/><rect x="8" y="80" width="64" height="60" fill="#f1e3d3"/></g>')
    b.append(label(60, 70, "INVERTERS · GLOBAL", "SolarEdge", "Optimizers on each panel, one inverter at the end", col="#10233f", acc="#ff5a36"))
    b.append(GRAIN)
    return svg("".join(b), d, "SolarEdge concept illustration")


# 9. Huawei Digital Power: inverter as a circuit-board city, grid-forming sine waves over desert
def huawei():
    d = lin("bg", [(0, "#1a0b10"), (0.55, "#5e1620"), (1, "#d9793c")]) + lin("sand", [(0, "#c98b4d"), (1, "#7a4a24")]) + grain()
    b = [bg(), '<path d="M0 440 C300 400 600 470 900 430 S1150 420 1200 440 V630 H0Z" fill="url(#sand)"/>']
    for k in range(5):
        y = 470 + k * 30
        for i in range(-1, 14):
            x = i * 96 + (k % 2) * 48
            b.append(poly([(x, y), (x + 80, y), (x + 74, y + 14), (x - 6, y + 14)], "#26386e", 'stroke="#9fb2e8" stroke-opacity=".35"'))
    # board city
    b.append('<g transform="translate(560 140)"><rect width="300" height="280" rx="10" fill="#0c3b2e" stroke="#5be0a8" stroke-opacity=".6" stroke-width="2"/>')
    rr = random.Random(9)
    for _ in range(26):
        x, y = rr.randint(14, 250), rr.randint(14, 230)
        w, h = rr.choice([(30, 18), (18, 40), (44, 24), (24, 24)])
        b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#17211f" stroke="#e3c36a" stroke-width="1.2"/>')
    for _ in range(18):
        x1, y1 = rr.randint(10, 290), rr.randint(10, 270)
        b.append(f'<path d="M{x1} {y1} h{rr.randint(-60, 60)} v{rr.randint(-50, 50)}" stroke="#e3c36a" stroke-opacity=".55" fill="none"/>')
    b.append('</g>')
    for k in range(4):
        amp, y = 24 - k * 3, 290
        pts = " ".join(f"{x},{y + amp * math.sin((x - 860) / (40 + k * 6)):.1f}" for x in range(860, 1200, 6))
        b.append(f'<polyline points="{pts}" stroke="#ffd65c" stroke-opacity="{0.9 - k * 0.18}" stroke-width="{3 - k * 0.5}" fill="none"/>')
        pts2 = " ".join(f"{x},{y + amp * math.sin((560 - x) / (40 + k * 6)):.1f}" for x in range(380, 561, 6))
        b.append(f'<polyline points="{pts2}" stroke="#ffd65c" stroke-opacity="{0.9 - k * 0.18}" stroke-width="{3 - k * 0.5}" fill="none"/>')
    for i in range(3):
        b.append(f'<g transform="translate({930 + i * 82} 360)"><rect width="72" height="44" fill="#e9e6df"/><rect x="0" y="44" width="72" height="6" fill="#555"/></g>')
    b.append(text(940, 345, "GRID-FORMING", 12, "#ffd65c", 700, ls=0.22))
    b.append(label(60, 80, "INVERTERS · CHINA", "Huawei Digital Power", "Power electronics at utility scale", acc="#ffb86b"))
    b.append(GRAIN)
    return svg("".join(b), d, "Huawei Digital Power concept illustration")


# 10. Tesla Energy: white battery cabinets in blocks of four, charge bars, evening load curve
def tesla_energy():
    d = lin("bg", [(0, "#0f1a2e"), (0.6, "#2f3b5c"), (1, "#c98a6a")]) + lin("pad", [(0, "#d9c7ad"), (1, "#9e8a6d")]) + grain()
    b = [bg(), stars(40, 4, 200, 0.6)]
    curve = " ".join(f"{x},{230 - 90 * math.exp(-((x - 820) / 140) ** 2) - 25 * math.sin(x / 160):.1f}" for x in range(560, 1180, 8))
    b.append(f'<polyline points="{curve}" stroke="#ff6b6b" stroke-width="3" fill="none"/>' + text(1000, 110, "EVENING PEAK", 12, "#ff9a9a", 700, ls=0.2))
    b.append(poly([(0, 400), (1200, 360), (1200, 630), (0, 630)], "url(#pad)"))
    for blk in range(4):
        for j in range(4):
            x = 90 + blk * 270 + j * 58
            y = 420 - blk * 10 + (j % 2) * 0
            b.append(f'<g transform="translate({x} {y})"><polygon points="0,0 52,0 62,-10 10,-10" fill="#ffffff"/><polygon points="52,0 62,-10 62,90 52,100" fill="#c4c9d1"/>'
                     f'<rect width="52" height="100" fill="#f2f4f6"/><line x1="0" y1="50" x2="52" y2="50" stroke="#d0d5dc"/>'
                     f'<rect x="38" y="{86 - (blk * 4 + j) * 4}" width="6" height="{(blk * 4 + j) * 4 + 6}" fill="#3fd17f"/></g>')
        b.append(text(90 + blk * 270 + 116, 560 - blk * 10, "20 MWh", 14, "#2b2317", 800, "middle", ls=0.1))
    b.append(label(60, 80, "GRID STORAGE · USA", "Tesla Energy", "Megapacks stacked into Megablocks", acc="#ff6b6b"))
    b.append(GRAIN)
    return svg("".join(b), d, "Tesla Energy concept illustration")


# 11. BYD Energy Storage: long blade cells shelved like a library inside a container cutaway
def byd():
    d = lin("bg", [(0, "#f2e7d8"), (1, "#e2cfb6")]) + lin("bl", [(0, "#4fd1c5"), (1, "#1f7f8a")], 0, 0, 1, 0) + grain()
    b = [bg(), '<rect y="520" width="1200" height="110" fill="#c9b08e"/>']
    # small far containers
    for i in range(6):
        b.append(f'<rect x="{700 + i * 82}" y="470" width="74" height="40" fill="#e9eef2" stroke="#8a9aa8"/>')
    # big cutaway container
    b.append('<g transform="translate(70 170)"><rect width="760" height="330" fill="#f8fafb" stroke="#5f6f7e" stroke-width="4"/>'
             '<rect x="14" y="14" width="732" height="302" fill="#24323f"/>')
    for s in range(6):
        y = 28 + s * 48
        b.append(f'<rect x="24" y="{y + 38}" width="712" height="6" fill="#8b6a45"/>')
        for i in range(30):
            x = 30 + i * 23.5
            b.append(f'<rect x="{x:.1f}" y="{y}" width="17" height="38" rx="2" fill="url(#bl)" stroke="#0f4b52" stroke-width=".8"/>')
    b.append('</g>')
    b.append('<g transform="translate(870 140)">' + card(0, 0, 290, 210, "#14232e", 0.86)
             + text(20, 32, "ONE CONTAINER", 12, "#4fd1c5", 700, ls=0.2)
             + text(20, 92, "14.5 MWh", 46, "#fff", 800, ls=0)
             + text(20, 134, "LFP blade cells, 2,710 Ah", 15, "#fff", 500, op=0.85, ls=0.02)
             + text(20, 180, "Top integrator 2025", 15, "#4fd1c5", 700, ls=0.02) + '</g>')
    b.append(label(70, 70, "GRID STORAGE · CHINA", "BYD Energy Storage", "A library of blade cells in every box", col="#1b2a36", acc="#1f7f8a"))
    b.append(GRAIN)
    return svg("".join(b), d, "BYD Energy Storage concept illustration")


# 12. sonnen: Allgäu farmhouses with cellar batteries, joined by a glowing network above the valley
def sonnen():
    d = lin("bg", [(0, "#0d1b33"), (0.6, "#2a3f66"), (1, "#516a8f")]) + lin("al", [(0, "#e8eef6"), (1, "#9fb2c9")]) + grain() \
        + '<filter id="gl"><feGaussianBlur stdDeviation="5"/></filter>'
    b = [bg(), stars(70, 12, 260, 0.8)]
    b.append(poly([(0, 330), (160, 170), (260, 250), (420, 110), (560, 240), (700, 150), (860, 260), (1000, 140), (1200, 300), (1200, 630), (0, 630)], "url(#al)", 'opacity=".55"'))
    b.append('<path d="M0 420 C250 360 500 430 700 390 S1050 360 1200 400 V630 H0Z" fill="#2c5a3c"/>')
    houses = [(140, 430), (360, 410), (590, 420), (820, 395), (1040, 405)]
    for x, y in houses:
        b.append(f'<g transform="translate({x} {y})"><polygon points="-62,0 0,-46 62,0" fill="#7a3d2a"/><rect x="-52" y="0" width="104" height="58" fill="#efe5d2"/>'
                 '<rect x="-38" y="14" width="18" height="18" fill="#ffd27a"/><rect x="20" y="14" width="18" height="18" fill="#ffd27a"/>'
                 '<polygon points="-50,-6 -10,-36 -10,-14 -40,8" fill="#1d3a75" stroke="#9fb7ff" stroke-opacity=".5"/>'
                 '<rect x="-52" y="58" width="104" height="44" fill="#3a2f2a"/>'
                 '<rect x="-14" y="64" width="28" height="34" rx="4" fill="#f4f4f4"/><rect x="-8" y="74" width="16" height="16" fill="#45c486"/></g>')
    for (x1, y1), (x2, y2) in zip(houses, houses[1:]):
        b.append(f'<path d="M{x1} {y1 + 80} Q{(x1 + x2) / 2} {170} {x2} {y2 + 80}" stroke="#ffd65c" stroke-width="5" fill="none" filter="url(#gl)" opacity=".6"/>'
                 f'<path d="M{x1} {y1 + 80} Q{(x1 + x2) / 2} {170} {x2} {y2 + 80}" stroke="#ffe9a3" stroke-width="1.6" fill="none" stroke-dasharray="6 6"/>')
    b.append('<circle cx="600" cy="250" r="16" fill="#ffe9a3"/>' + text(600, 225, "VIRTUAL POWER PLANT", 12, "#ffe9a3", 700, "middle", ls=0.2))
    b.append(label(60, 80, "HOME STORAGE · GERMANY", "sonnen", "Cellar batteries linked into one plant", acc="#ffd65c"))
    b.append(GRAIN)
    return svg("".join(b), d, "sonnen concept illustration")


# 13. Fluence: modular cubes stacking along a transmission line, with a trading dashboard
def fluence():
    d = lin("bg", [(0, "#f3f0fa"), (1, "#dcd6ee")]) + grain()
    b = [bg(), '<rect y="500" width="1200" height="130" fill="#c9c1df"/>']
    # pylons
    for x in (140, 560, 980):
        b.append(f'<g transform="translate({x} 180)"><polygon points="-30,320 0,0 30,320" fill="none" stroke="#5a5470" stroke-width="4"/>'
                 '<line x1="-60" y1="50" x2="60" y2="50" stroke="#5a5470" stroke-width="4"/><line x1="-44" y1="110" x2="44" y2="110" stroke="#5a5470" stroke-width="4"/>'
                 '<line x1="-20" y1="160" x2="20" y2="200" stroke="#5a5470" stroke-width="2"/><line x1="20" y1="160" x2="-20" y2="200" stroke="#5a5470" stroke-width="2"/></g>')
    for y in (230, 290):
        b.append(f'<path d="M80 {y} Q350 {y + 60} 620 {y} T1040 {y} T1200 {y + 30}" stroke="#5a5470" stroke-width="2" fill="none"/>')
    # isometric cubes
    def cube(x, y, s, c1, c2, c3):
        return (poly([(x, y), (x + s, y - s / 2), (x + 2 * s, y), (x + s, y + s / 2)], c1)
                + poly([(x, y), (x + s, y + s / 2), (x + s, y + 1.5 * s), (x, y + s)], c2)
                + poly([(x + s, y + s / 2), (x + 2 * s, y), (x + 2 * s, y + s), (x + s, y + 1.5 * s)], c3))
    for i, hgt in enumerate([1, 2, 3, 2, 4, 3, 2]):
        for j in range(hgt):
            b.append(cube(220 + i * 110, 460 - j * 56 + (i % 2) * 10, 52, "#b9a8ff", "#7a5cff", "#5a3fd6"))
    b.append('<g transform="translate(860 330)">' + card(0, 0, 300, 160, "#1c1640", 0.88)
             + text(20, 30, "BID · DISPATCH · OPTIMISE", 12, "#b9a8ff", 700, ls=0.18)
             + "".join(f'<rect x="{24 + i * 22}" y="{130 - h}" width="14" height="{h}" fill="{"#5be0a8" if h > 50 else "#ff7a7a"}"/>'
                       for i, h in enumerate([30, 52, 66, 40, 22, 58, 80, 70, 36, 62, 74, 48]))
             + '</g>')
    b.append(label(60, 80, "GRID STORAGE · USA", "Fluence", "Building-block batteries for the grid", col="#1c1640", acc="#5a3fd6"))
    b.append(GRAIN)
    return svg("".join(b), d, "Fluence concept illustration")


# 14. Array Technologies: tracker rows linked by one driveline across mesas, tilting to a low sun
def array_tech():
    d = lin("bg", [(0, "#2c1b3d"), (0.5, "#b5524a"), (1, "#f3b26b")]) + grain()
    b = [bg(), '<circle cx="1040" cy="300" r="60" fill="#ffe0a0"/><circle cx="1040" cy="300" r="120" fill="#ffd08a" opacity=".2"/>']
    b.append(poly([(0, 290), (120, 290), (150, 250), (330, 250), (360, 290), (520, 300), (560, 260), (740, 260), (770, 310), (1200, 330), (1200, 630), (0, 630)], "#6d2f2c"))
    b.append(poly([(0, 360), (1200, 380), (1200, 630), (0, 630)], "#8c4a33"))
    for r in range(5):
        y = 400 + r * 44
        sc = 0.75 + r * 0.12
        b.append(f'<line x1="0" y1="{y + 30 * sc:.0f}" x2="1200" y2="{y + 30 * sc:.0f}" stroke="#2a1410" stroke-width="{2 * sc:.1f}"/>')
        for i in range(-1, 15):
            x = i * 88 * sc + r * 20
            b.append(f'<g transform="translate({x:.0f} {y}) scale({sc:.2f})"><line x1="35" y1="10" x2="35" y2="34" stroke="#2a1410" stroke-width="4"/>'
                     f'<g transform="rotate(-24 35 10)"><rect x="0" y="4" width="70" height="12" fill="#22346a" stroke="#ffcf9a" stroke-opacity=".5"/></g></g>')
    b.append('<g transform="translate(60 560)"><circle r="14" fill="#ffd65c"/><circle r="6" fill="#2a1410"/></g>' + text(86, 566, "ONE MOTOR, MANY ROWS", 12, "#ffd65c", 700, ls=0.2))
    b.append(label(60, 80, "MOUNTING · USA", "Array Technologies", "Trackers turning in unison across the mesa", acc="#ffd65c"))
    b.append(GRAIN)
    return svg("".join(b), d, "Array Technologies concept illustration")


# 15. GameChange Solar: tracker rows as a board-game path across terrain, hail cloud being stowed against
def gamechange():
    d = lin("bg", [(0, "#f6efd9"), (1, "#efe2bf")]) + grain()
    b = [bg()]
    zones = [(0, 400, "#e8c27a", "DESERT"), (400, 800, "#a8c97f", "PLAINS"), (800, 1200, "#7fae8f", "HILLS")]
    for x0, x1, col, nm in zones:
        b.append(f'<rect x="{x0}" y="160" width="{x1 - x0}" height="470" fill="{col}"/>' + text(x0 + 20, 610, nm, 12, "#3a3020", 800, ls=0.25))
    path = [(70, 520), (230, 520), (330, 430), (480, 430), (560, 520), (720, 520), (800, 400), (920, 300), (1060, 300), (1130, 220)]
    b.append(f'<polyline points="{" ".join(f"{x},{y}" for x, y in path)}" stroke="#fff" stroke-width="54" fill="none" stroke-linejoin="round" opacity=".55"/>')
    n = 0
    for (x1, y1), (x2, y2) in zip(path, path[1:]):
        steps = max(1, int(math.hypot(x2 - x1, y2 - y1) // 46))
        for s in range(steps):
            t = s / steps
            x, y = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
            tilt = -60 if 840 < x < 1000 else -22
            b.append(f'<g transform="translate({x:.0f} {y:.0f}) rotate({tilt})"><rect x="-18" y="-6" width="36" height="12" fill="#1f3a7a" stroke="#fff" stroke-width="1.5"/></g>')
            n += 1
    b.append('<g transform="translate(70 520)"><circle r="26" fill="#e84a3c"/>' + text(0, 6, "GO", 16, "#fff", 800, "middle", ls=0.1) + '</g>')
    b.append('<g transform="translate(1130 220)"><polygon points="0,-30 9,-9 31,-9 13,5 20,27 0,14 -20,27 -13,5 -31,-9 -9,-9" fill="#ffd65c" stroke="#a6761d" stroke-width="2"/></g>')
    # hail cloud
    b.append('<g transform="translate(920 110)"><ellipse cx="0" cy="0" rx="90" ry="40" fill="#6c7584"/><ellipse cx="-60" cy="12" rx="54" ry="30" fill="#7c8594"/><ellipse cx="62" cy="14" rx="58" ry="30" fill="#5f6876"/>'
             + "".join(f'<circle cx="{-70 + i * 20}" cy="{60 + (i % 3) * 24}" r="5" fill="#fff" stroke="#8a93a3"/>' for i in range(8))
             + text(130, 0, "HAILSTOW", 12, "#3a3020", 800, ls=0.22) + '</g>')
    b.append(label(60, 60, "MOUNTING · USA", "GameChange Solar", "Trackers that move across every terrain", col="#2a2414", acc="#e84a3c"))
    b.append(GRAIN)
    return svg("".join(b), d, "GameChange Solar concept illustration")


# 16. Schletter: exploded blueprint of rails, clamps and roof hooks over a roof and agri-PV field
def schletter():
    d = lin("bg", [(0, "#0f3c6e"), (1, "#0a2a4e")]) + grain() \
        + '<pattern id="gd" width="30" height="30" patternUnits="userSpaceOnUse"><path d="M30 0H0V30" fill="none" stroke="#7fb2e6" stroke-opacity=".18"/></pattern>'
    L = 'stroke="#d8ecff" stroke-width="2" fill="none"'
    b = [bg(), f'<rect width="{W}" height="{H}" fill="url(#pd)"/>'.replace("pd", "gd")]
    # roof section
    b.append(f'<path d="M80 540 L380 380 L680 540" {L}/><path d="M120 520 L380 380" {L} stroke-dasharray="4 6"/>')
    for i in range(8):
        b.append(f'<path d="M{150 + i * 30} {500 - i * 16} l60 30" stroke="#d8ecff" stroke-opacity=".35"/>')
    # exploded parts
    b.append(f'<g transform="translate(250 180)"><path d="M0 0 h360 v18 h-360z M0 18 l10 10 h340 l10 -10" {L}/>' + text(370, 14, "RAIL", 12, "#9fd0ff", 700, ls=0.2) + '</g>')
    b.append(f'<g transform="translate(330 250)"><path d="M0 0 h40 v14 h-10 v20 h-20 v-20 h-10z" {L}/><line x1="20" y1="34" x2="20" y2="60" stroke="#ffd65c" stroke-width="2"/>' + text(52, 20, "CLAMP", 12, "#9fd0ff", 700, ls=0.2) + '</g>')
    b.append(f'<g transform="translate(470 250)"><path d="M0 0 h60 v10 h-50 q-14 0 -14 14 v70 h18 v-60 q0 -10 10 -10 h36" {L}/>' + text(70, 20, "ROOF HOOK", 12, "#9fd0ff", 700, ls=0.2) + '</g>')
    for x in (300, 400, 500):
        b.append(f'<line x1="{x}" y1="210" x2="{x}" y2="{400 - (x - 300) * 0.1:.0f}" stroke="#ffd65c" stroke-dasharray="3 5"/>')
    # agri-PV
    b.append('<g transform="translate(760 300)">')
    for i in range(3):
        x = i * 140
        b.append(f'<line x1="{x + 20}" y1="0" x2="{x + 20}" y2="200" {L}/><line x1="{x + 110}" y1="0" x2="{x + 110}" y2="200" {L}/>'
                 f'<path d="M{x} 0 l130 -30" stroke="#d8ecff" stroke-width="5"/>')
    for i in range(14):
        b.append(f'<path d="M{10 + i * 30} 230 q6 -26 0 -40 m0 14 q12 -6 16 -16 m-16 30 q-12 -6 -16 -14" stroke="#8fe08a" stroke-width="2" fill="none"/>')
    b.append(text(0, 270, "AGRI-PV", 12, "#9fd0ff", 700, ls=0.2) + '</g>')
    b.append('<g transform="translate(900 60)"><rect width="250" height="80" fill="none" stroke="#d8ecff"/><line x1="0" y1="40" x2="250" y2="40" stroke="#d8ecff"/>'
             + text(12, 26, "DWG  SOLAR-MOUNT-01", 12, "#d8ecff", 600, ls=0.12) + text(12, 66, "SCALE 1:10 · SINCE 1968", 12, "#d8ecff", 600, ls=0.12) + '</g>')
    b.append(label(60, 80, "MOUNTING · GERMANY", "Schletter", "Engineered from roof hook to solar park", acc="#ffd65c"))
    b.append(GRAIN)
    return svg("".join(b), d, "Schletter concept illustration")


# 17. Masdar: compass rose made of solar, wind and storage, routes radiating out
def masdar():
    d = rad("bg", [(0, "#f9edd6"), (1, "#e0c79a")], 0.6, 0.5, 0.8) + grain()
    cx, cy = 760, 330
    b = [bg()]
    for r in (235, 180, 125):
        b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#8a6a3a" stroke-opacity=".35" stroke-dasharray="3 7"/>')
    for k in range(16):
        a = k * math.pi / 8
        ln = 215 if k % 4 == 0 else (170 if k % 2 == 0 else 120)
        w = 26 if k % 4 == 0 else 14
        tip = (cx + ln * math.sin(a), cy - ln * math.cos(a))
        l = (cx + w * math.sin(a - math.pi / 2), cy - w * math.cos(a - math.pi / 2))
        r = (cx + w * math.sin(a + math.pi / 2), cy - w * math.cos(a + math.pi / 2))
        b.append(poly([l, tip, (cx, cy)], "#1f3f7a" if k % 2 == 0 else "#2d6a8a"))
        b.append(poly([r, tip, (cx, cy)], "#132a54" if k % 2 == 0 else "#1e4f69"))
    # icons at cardinal tips
    ic = {0: "solar", 4: "wind", 8: "battery", 12: "solar"}
    for k, kind in ic.items():
        a = k * math.pi / 8
        x, y = cx + 252 * math.sin(a), cy - 252 * math.cos(a)
        if kind == "solar":
            b.append(f'<g transform="translate({x - 30:.0f} {y - 18:.0f})">' + cells(0, 0, 60, 36, 3, 5, "#1f3f7a", "#fff", 0.4) + '</g>')
        elif kind == "wind":
            b.append(f'<g transform="translate({x:.0f} {y:.0f})"><line x1="0" y1="0" x2="0" y2="40" stroke="#5a4a30" stroke-width="3"/>'
                     + "".join(f'<path d="M0 0 L-3 -2 L0 -30 L3 -2Z" fill="#5a4a30" transform="rotate({j * 120 + 20})"/>' for j in range(3)) + '</g>')
        else:
            b.append(f'<g transform="translate({x - 28:.0f} {y - 18:.0f})"><rect width="56" height="36" fill="#f4f4f0" stroke="#5a4a30" stroke-width="2"/><rect x="38" y="8" width="10" height="20" fill="#45c486"/></g>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="34" fill="#c9a24a"/><circle cx="{cx}" cy="{cy}" r="20" fill="#f9edd6"/>')
    b.append(text(cx, cy + 6, "AD", 14, "#5a4a30", 800, "middle", ls=0.1))
    b.append('<g transform="translate(60 360)">' + card(0, 0, 330, 200, "#1d2a3a", 0.86)
             + text(20, 32, "PORTFOLIO, JANUARY 2026", 12, "#f3d58a", 700, ls=0.18)
             + text(20, 96, "65 GW", 54, "#fff", 800, ls=0) + text(20, 136, "target: 100 GW by 2030", 16, "#fff", 500, op=0.85, ls=0.02)
             + text(20, 176, "solar · wind · storage", 14, "#f3d58a", 600, ls=0.08) + '</g>')
    b.append(label(60, 80, "DEVELOPER · UAE", "Masdar", "Clean power in every direction", col="#1d2a3a", acc="#8a5a1a"))
    b.append(GRAIN)
    return svg("".join(b), d, "Masdar concept illustration")


# 18. ACWA Power: desert plateau with solar fields, wind, a coastal desalination plant and a hydrogen molecule
def acwa():
    d = lin("bg", [(0, "#a8d8e8"), (1, "#f5e4c1")]) + lin("sea", [(0, "#2d8fb5"), (1, "#16577a")]) + lin("sand", [(0, "#f0cf8f"), (1, "#c99a55")]) + grain()
    b = [bg(), '<circle cx="980" cy="110" r="50" fill="#fff4cf"/>']
    b.append('<path d="M0 300 H1200 V630 H0Z" fill="url(#sea)"/>')
    b.append('<path d="M160 280 C300 250 520 262 760 250 S1080 262 1200 270 V630 H80 C100 540 130 420 160 280Z" fill="url(#sand)"/>')
    for i in range(5):
        b.append(f'<path d="M{300 + i * 170} {560 - i * 10} q60 -30 120 0" stroke="#b58646" stroke-width="2" fill="none" opacity=".5"/>')
    for g, (x0, y0) in enumerate([(420, 330), (700, 360), (900, 300)]):
        for r in range(4):
            for c in range(6):
                b.append(f'<rect x="{x0 + c * 30 + r * 8}" y="{y0 + r * 18}" width="26" height="11" fill="#1f3a78" stroke="#9fb7ff" stroke-opacity=".4"/>')
    for x, y in [(1080, 400), (1130, 430), (1030, 450)]:
        b.append(f'<g transform="translate({x} {y})"><line x1="0" y1="0" x2="0" y2="70" stroke="#fff" stroke-width="3"/>'
                 + "".join(f'<path d="M0 0 L-3 -2 L0 -40 L3 -2Z" fill="#fff" transform="rotate({j * 120 + x % 50})"/>' for j in range(3)) + '</g>')
    # desal plant on coast
    b.append('<g transform="translate(130 420)"><rect width="150" height="70" fill="#eef2f4" stroke="#5c6b7a"/>'
             + "".join(f'<rect x="{12 + i * 34}" y="-30" width="22" height="30" rx="11" fill="#d7e3ea" stroke="#5c6b7a"/>' for i in range(4))
             + '<path d="M0 50 C-40 50 -40 90 -80 90" stroke="#2d8fb5" stroke-width="6" fill="none"/>'
             + "".join(f'<path d="M{20 + i * 40} 100 q6 10 0 16 q-6 -6 0 -16" fill="#5fc3e8"/>' for i in range(3)) + '</g>')
    b.append(text(130, 560, "DESALINATION", 12, "#fff", 700, ls=0.2))
    # H2 molecule
    b.append('<g transform="translate(620 170)"><line x1="-40" y1="0" x2="40" y2="0" stroke="#2a3a4a" stroke-width="6"/>'
             '<circle cx="-48" r="30" fill="#fff" stroke="#2a3a4a" stroke-width="3"/><circle cx="48" r="30" fill="#fff" stroke="#2a3a4a" stroke-width="3"/>'
             + text(-48, 7, "H", 22, "#2a3a4a", 800, "middle", ls=0) + text(48, 7, "H", 22, "#2a3a4a", 800, "middle", ls=0) + '</g>')
    b.append('<g transform="translate(850 170)">' + card(0, 0, 320, 100, "#16324a", 0.85)
             + text(20, 32, "PORTFOLIO END-2025", 12, "#f3d58a", 700, ls=0.18) + text(20, 80, "93 GW", 40, "#fff", 800, ls=0)
             + text(165, 80, "52.3 GW renewable", 14, "#fff", 500, op=0.85, ls=0.02) + '</g>')
    b.append(label(60, 70, "DEVELOPER · SAUDI ARABIA", "ACWA Power", "Power, water and hydrogen from the desert", col="#13283d", acc="#b56a12"))
    b.append(GRAIN)
    return svg("".join(b), d, "ACWA Power concept illustration")


# 19. Sunrun: night map of suburbs, homes glowing with batteries, linked into one power plant
def sunrun():
    d = lin("bg", [(0, "#070b1a"), (1, "#121a33")]) + grain() + '<filter id="gl"><feGaussianBlur stdDeviation="4"/></filter>'
    b = [bg()]
    rr = random.Random(21)
    # streets
    for i in range(7):
        y = 150 + i * 70
        b.append(f'<path d="M0 {y} C300 {y + rr.randint(-30, 30)} 800 {y + rr.randint(-30, 30)} 1200 {y}" stroke="#26314f" stroke-width="10" fill="none"/>')
    for i in range(9):
        x = 520 + i * 80
        b.append(f'<line x1="{x}" y1="120" x2="{x + rr.randint(-40, 40)}" y2="630" stroke="#26314f" stroke-width="8"/>')
    homes = []
    for _ in range(90):
        x, y = rr.uniform(480, 1180), rr.uniform(130, 610)
        lit = rr.random() < 0.6
        b.append(f'<rect x="{x - 9:.0f}" y="{y - 7:.0f}" width="18" height="14" fill="{"#2a3352" if not lit else "#3a4570"}"/>')
        if lit:
            homes.append((x, y))
            b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="#ffb347" filter="url(#gl)" opacity=".9"/><rect x="{x - 3:.0f}" y="{y - 5:.0f}" width="6" height="10" rx="1.5" fill="#ffe1a8"/>')
    hub = (840, 370)
    for x, y in homes[::2]:
        b.append(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{hub[0]}" y2="{hub[1]}" stroke="#ffb347" stroke-opacity=".18"/>')
    b.append(f'<circle cx="{hub[0]}" cy="{hub[1]}" r="26" fill="#ffb347" filter="url(#gl)"/><circle cx="{hub[0]}" cy="{hub[1]}" r="14" fill="#fff3d6"/>')
    b.append('<g transform="translate(60 330)">' + card(0, 0, 360, 220, "#0f1630", 0.92, "#ffb347", 0.35)
             + text(20, 32, "DISTRIBUTED POWER PLANT, 2025", 12, "#ffb347", 700, ls=0.16)
             + text(20, 94, "425 MW", 52, "#fff", 800, ls=0) + text(20, 132, "peak capacity dispatched", 15, "#fff", 500, op=0.85, ls=0.02)
             + text(20, 178, "106,000+ homes in 18 programmes", 15, "#fff", 500, op=0.85, ls=0.02) + '</g>')
    b.append(label(60, 80, "INSTALLER · USA", "Sunrun", "A million homes, one power plant at night", acc="#ffb347"))
    b.append(GRAIN)
    return svg("".join(b), d, "Sunrun concept illustration")


# 20. PVsyst: a loss diagram drawn as a waterfall of light down labelled steps into a pool of kWh
def pvsyst():
    d = lin("bg", [(0, "#f4f7fb"), (1, "#e3ebf4")]) + lin("lt", [(0, "#ffe27a"), (1, "#ffb347")]) + lin("pool", [(0, "#4fa3e0"), (1, "#1d5fa8")]) + grain()
    b = [bg()]
    steps = [("IRRADIANCE", 1.0), ("SHADING", 0.93), ("SOILING", 0.9), ("TEMPERATURE", 0.84), ("MISMATCH", 0.82), ("WIRING", 0.81), ("INVERTER", 0.78)]
    x0, y0, sw = 470, 70, 90
    for i, (nm, f) in enumerate(steps):
        x = x0 + i * sw
        y = y0 + i * 52
        h = 52
        w = 150 * f
        b.append(f'<rect x="{x}" y="{y}" width="{sw}" height="{h}" fill="#c9d6e4"/><rect x="{x}" y="{y}" width="{sw}" height="6" fill="#9fb2c6"/>')
        b.append(f'<rect x="{x + 6}" y="{y - w * 0.35:.0f}" width="{sw - 12}" height="{w * 0.35:.0f}" fill="url(#lt)" opacity=".85"/>')
        b.append(text(x + sw / 2, y + 30, nm, 10, "#33475e", 800, "middle", ls=0.08))
        if i:
            b.append(text(x + sw / 2, y + 46, f"−{round((steps[i - 1][1] - f) * 100)}%", 11, "#c0392b", 700, "middle", ls=0.02))
    # falling light between steps
    for i in range(len(steps)):
        x = x0 + i * sw + sw - 10
        b.append(f'<path d="M{x} {y0 + i * 52 + 6} q10 20 12 52" stroke="#ffcf5c" stroke-width="5" fill="none" opacity=".7"/>')
    b.append(f'<rect x="{x0 + 6 * sw - 40}" y="450" width="240" height="120" rx="14" fill="url(#pool)"/>')
    b.append(f'<path d="M{x0 + 6 * sw - 40} 470 q30 -14 60 0 t60 0 t60 0 t60 0" stroke="#bfe3ff" stroke-width="3" fill="none"/>')
    b.append(text(x0 + 6 * sw + 80, 530, "kWh / year", 20, "#fff", 800, "middle", ls=0.04))
    b.append('<g transform="translate(60 330)">' + card(0, 0, 330, 200, "#ffffff", 0.95, "#33475e", 0.25)
             + text(20, 32, "YIELD REPORT", 12, "#1d5fa8", 700, ls=0.2)
             + '<path d="M30 160 C90 160 110 60 160 60 S230 160 290 160" stroke="#1d5fa8" stroke-width="3" fill="none"/>'
             + '<line x1="160" y1="60" x2="160" y2="160" stroke="#33475e" stroke-dasharray="4 4"/><line x1="214" y1="118" x2="214" y2="160" stroke="#c0392b" stroke-dasharray="4 4"/>'
             + text(160, 182, "P50", 13, "#33475e", 800, "middle", ls=0.06) + text(214, 182, "P90", 13, "#c0392b", 800, "middle", ls=0.06) + '</g>')
    b.append(label(60, 80, "SOFTWARE · SWITZERLAND", "PVsyst", "Every loss, accounted for", col="#14263d", acc="#1d5fa8"))
    b.append(GRAIN)
    return svg("".join(b), d, "PVsyst concept illustration")


ART = {"jinkosolar": jinkosolar, "ja-solar": ja_solar, "canadian-solar": canadian_solar, "aiko": aiko, "qcells": qcells,
       "tongwei": tongwei, "enphase": enphase, "solaredge": solaredge, "huawei-digital-power": huawei, "tesla-energy": tesla_energy,
       "byd-energy-storage": byd, "sonnen": sonnen, "fluence": fluence, "array-technologies": array_tech, "gamechange-solar": gamechange,
       "schletter": schletter, "masdar": masdar, "acwa-power": acwa, "sunrun": sunrun, "pvsyst": pvsyst}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    only = sys.argv[2:]
    for k, f in ART.items():
        if only and k not in only:
            continue
        open(os.path.join(OUT, f"{k}.svg"), "w").write(f())
    print("wrote", len(only) or len(ART))
