#!/usr/bin/env python3
"""Own cover illustrations for Weekly #3 and #4 (June 2026) and the reports added for them.
Styles: Bauhaus poster, cutaway engineering drawing, Persian miniature, Indian block print,
Sicilian ceramic plate, board-game map, trade-fair lanyard with enamel pins.

Usage: python3 scripts/news-art-weekly-03-04.py OUTDIR   (writes <slug>.svg)
"""
import importlib.util, math, os, random, sys

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("june_art", os.path.join(_here, "news-art-2026-06.py"))
_m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_m)
W, H, t, P, poly, svg, lg, rg, star, SHADOW = _m.W, _m.H, _m.t, _m.P, _m.poly, _m.svg, _m.lg, _m.rg, _m.star, _m.SHADOW
SERIF = "Georgia, 'Times New Roman', serif"
GEO = "'Futura', 'Century Gothic', 'Avenir', 'DejaVu Sans', sans-serif"


def tf(x, y, s, size=16, fill="#000", weight=700, anchor="start", ls=0, op=1, font=SERIF, extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" letter-spacing="{ls}" opacity="{op}" {extra}>{s}</text>')


def arc(cx, cy, r, a0, a1):
    x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
    large = 1 if (a1 - a0) % 360 > 180 else 0
    return f"M{x0:.1f} {y0:.1f} A{r} {r} 0 {large} 1 {x1:.1f} {y1:.1f}"


# ---------------------------------------------------------------------------------------------
# 1 Europe inverters 100 GW — Bauhaus poster
def bauhaus():
    CREAM, RED, BLK, YEL, BLU = "#efe7d6", "#d7332b", "#16140f", "#f2b705", "#1d4e89"
    b = [f'<rect width="{W}" height="{H}" fill="{CREAM}"/>']
    # big diagonal band and circle
    b.append(poly([(0, 630), (0, 520), (760, 0), (900, 0)], BLK))
    b.append(f'<circle cx="300" cy="250" r="170" fill="{RED}"/>')
    b.append(f'<rect x="60" y="430" width="380" height="24" fill="{BLK}"/><rect x="60" y="466" width="260" height="10" fill="{RED}"/>')
    # stack of inverter boxes (squares) — blocks
    for i, (x, y, w, h, c) in enumerate([(170, 170, 150, 110, YEL), (200, 290, 150, 110, CREAM), (230, 410, 150, 110, BLU)]):
        b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="{BLK}" stroke-width="6"/>')
        b.append(f'<rect x="{x + 18}" y="{y + 18}" width="44" height="26" fill="{BLK}"/>')
        wave = " ".join(f"{x + 76 + k * 2:.0f},{y + 31 + 10 * math.sin(k / 3):.1f}" for k in range(28))
        b.append(f'<polyline points="{wave}" fill="none" stroke="{RED if c != BLU else YEL}" stroke-width="4"/>')
        for k in range(5):
            b.append(f'<rect x="{x + 18 + k * 24}" y="{y + h - 32}" width="14" height="14" fill="{BLK}"/>')
    # gauge (semicircle) on the right
    cx, cy, R = 880, 400, 230
    b.append(f'<path d="{arc(cx, cy, R, 180, 360)} Z" fill="{BLK}"/>')
    b.append(f'<path d="{arc(cx, cy, R - 34, 180, 360)} Z" fill="{CREAM}"/>')
    for v in range(0, 121, 10):
        a = 180 + v / 120 * 180
        r0 = R - 34; r1 = R - (64 if v % 50 == 0 else 50)
        b.append(f'<line x1="{cx + r0 * math.cos(math.radians(a)):.1f}" y1="{cy + r0 * math.sin(math.radians(a)):.1f}" x2="{cx + r1 * math.cos(math.radians(a)):.1f}" y2="{cy + r1 * math.sin(math.radians(a)):.1f}" stroke="{BLK}" stroke-width="{6 if v % 50 == 0 else 3}"/>')
        if v % 50 == 0:
            lx, ly = cx + (R - 100) * math.cos(math.radians(a)), cy + (R - 100) * math.sin(math.radians(a)) - 16
            b.append(tf(lx, ly + 8, str(v), 22, BLK, 800, "middle", font=GEO))
    # zone colours
    b.append(f'<path d="{arc(cx, cy, R - 17, 180 + 100 / 120 * 180, 360)}" fill="none" stroke="{RED}" stroke-width="34"/>')
    b.append(f'<path d="{arc(cx, cy, R - 17, 180 + 70 / 120 * 180, 180 + 100 / 120 * 180)}" fill="none" stroke="{YEL}" stroke-width="34"/>')
    # needle just past 100
    a = math.radians(180 + 102 / 120 * 180)
    b.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + (R - 40) * math.cos(a):.1f}" y2="{cy + (R - 40) * math.sin(a):.1f}" stroke="{RED}" stroke-width="10" stroke-linecap="square"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="22" fill="{BLK}"/><circle cx="{cx}" cy="{cy}" r="8" fill="{YEL}"/>')
    b.append(f'<rect x="{cx - R}" y="{cy}" width="{2 * R}" height="18" fill="{BLK}"/>')
    # shield + padlock
    sx, sy = 1080, 90
    b.append(f'<path d="M{sx} {sy} l46 16 v34 q0 40 -46 58 q-46 -18 -46 -58 v-34z" fill="{BLU}"/>'
             f'<rect x="{sx - 16}" y="{sy + 44}" width="32" height="26" fill="{CREAM}"/><path d="M{sx - 10} {sy + 44} v-10 a10 10 0 0 1 20 0 v10" fill="none" stroke="{CREAM}" stroke-width="5"/>')
    # typography
    b.append(tf(cx, cy + 92, "100 GW", 78, BLK, 800, "middle", -2, font=GEO))
    b.append(tf(cx, cy + 126, "INVERTER CAPACITY · EUROPE", 18, RED, 800, "middle", 5, font=GEO))
    b.append(tf(585, 172, "MADE IN EUROPE", 40, CREAM, 800, "middle", 8, font=GEO, extra='transform="rotate(-34.7 585 172)"'))
    return svg("".join(b), "", "Bauhaus poster with inverter blocks and a gauge passing 100 GW")


# ---------------------------------------------------------------------------------------------
# 2 Energy Dome CO2 battery — cutaway engineering drawing at dusk in the Arizona high desert
def co2dome():
    d = (lg("sky", [(0, "#2d2a5a"), (.55, "#b5577a"), (1, "#f2a35e")]) + lg("ground", [(0, "#b0683d"), (1, "#5c2f1c")])
         + lg("dome", [(0, "#ffffff"), (1, "#cfd8e3")]) + lg("liq", [(0, "#8fd3ff"), (1, "#2f7bd1")]) + SHADOW
         + '<marker id="ar" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#fff"/></marker>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#sky)"/>']
    # mesas
    b.append(poly([(0, 400), (90, 400), (110, 360), (260, 360), (280, 400), (520, 400), (540, 380), (640, 380), (660, 400), (1200, 400), (1200, 630), (0, 630)], "#6e3a2a", 'opacity=".75"'))
    b.append(f'<rect y="430" width="{W}" height="200" fill="url(#ground)"/>')
    # dome (cutaway half)
    cx, cy, R = 330, 440, 210
    b.append(f'<g filter="url(#sh)"><path d="M{cx - R} {cy} A{R} {R * .78:.0f} 0 0 1 {cx + R} {cy} Z" fill="url(#dome)"/></g>')
    b.append(f'<path d="M{cx} {cy} L{cx} {cy - R * .78:.0f} A{R} {R * .78:.0f} 0 0 1 {cx + R} {cy} Z" fill="#0f1b33" opacity=".86"/>')
    b.append(f'<path d="M{cx - R} {cy} A{R} {R * .78:.0f} 0 0 1 {cx + R} {cy}" fill="none" stroke="#fff" stroke-width="3"/>')
    r = random.Random(3)
    for _ in range(46):
        a = r.uniform(0, math.pi / 2); rr = r.uniform(20, R - 20)
        x, y = cx + rr * math.cos(a), cy - rr * .78 * math.sin(a)
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(3, 6):.1f}" fill="none" stroke="#9fe0ff" stroke-width="1.5" opacity=".8"/>')
    b.append(t(cx + 100, cy - 60, "CO₂ GAS", 14, "#9fe0ff", 800, "middle", 2))
    b.append(t(cx - 100, cy - 60, "DOME", 14, "#33425c", 800, "middle", 3))
    # pipes to compressor/turbine and tanks
    b.append(f'<path d="M{cx + R - 10} {cy - 20} H640" stroke="#e8edf5" stroke-width="10" fill="none"/>')
    b.append(f'<path d="M{cx + R - 10} {cy - 50} H640" stroke="#9fb3c8" stroke-width="6" fill="none" stroke-dasharray="14 8"/>')
    # machine house
    b.append('<g filter="url(#sh)"><rect x="640" y="330" width="170" height="110" fill="#2b3448"/></g>')
    b.append('<circle cx="690" cy="385" r="30" fill="none" stroke="#ffd166" stroke-width="5"/>' + "".join(f'<line x1="690" y1="385" x2="{690 + 26 * math.cos(k * math.pi / 3):.0f}" y2="{385 + 26 * math.sin(k * math.pi / 3):.0f}" stroke="#ffd166" stroke-width="3"/>' for k in range(6)))
    b.append('<path d="M740 360 L800 345 V425 L740 410Z" fill="#7cc4ff"/>')
    b.append(t(725, 460, "COMPRESSOR · TURBINE", 12, "#fff", 800, "middle", 2))
    # liquid CO2 tanks
    for i in range(4):
        x = 860 + i * 78
        b.append(f'<g filter="url(#sh)"><rect x="{x}" y="300" width="56" height="140" rx="28" fill="#e9eef5"/></g>'
                 f'<rect x="{x + 8}" y="{360 - i * 8}" width="40" height="{72 + i * 8}" rx="18" fill="url(#liq)"/>')
    b.append(f'<path d="M810 380 H860" stroke="#e8edf5" stroke-width="8"/>')
    b.append(t(1000, 470, "LIQUID CO₂ TANKS", 12, "#fff", 800, "middle", 2))
    # thermal store
    b.append('<rect x="870" y="480" width="260" height="48" fill="#d9553f"/>' + t(1000, 510, "HEAT STORE", 12, "#fff", 800, "middle", 3))
    # flow arrows: charge (day sun) / discharge (moon)
    b.append('<circle cx="1080" cy="90" r="30" fill="#ffe08a"/><path d="M1060 140 C960 160 860 230 820 320" fill="none" stroke="#fff" stroke-width="3" marker-end="url(#ar)"/>')
    b.append(t(880, 112, "CHARGE: compress &amp; liquefy", 13, "#fff", 700, "middle"))
    b.append('<path d="M650 420 C560 560 420 600 230 590" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="7 6" marker-end="url(#ar)"/>')
    b.append(t(420, 528, "DISCHARGE: expand through turbine · 10 h", 13, "#fff", 700, "middle"))
    # SRP grid tower
    b.append('<path d="M600 430 L620 250 L640 430 M606 370 H634 M612 310 H628 M588 270 H652" stroke="#1d1d2b" stroke-width="5" fill="none"/>')
    b.append(t(60, 70, "ST. JOHNS · ARIZONA", 15, "#ffe0c2", 800, ls=4) + t(60, 112, "19 MW × 10 h", 42, "#fff", 800) + t(60, 140, "CO₂ BATTERY · GOOGLE-BACKED PILOT", 13, "#ffe0c2", 700, ls=2))
    return svg("".join(b), d, "Cutaway drawing of a CO2 battery dome, compressor and tanks in Arizona")


# ---------------------------------------------------------------------------------------------
# 3 Iran — Persian miniature with tile border
def persian():
    TQ, LAP, GLD, RED, CR, GRN = "#2aa7a1", "#1f3a8a", "#d4a237", "#b23a48", "#f3e9d2", "#4f8a3c"
    d = lg("sky", [(0, "#56c7c1"), (1, "#bfe9e2")]) + SHADOW
    b = [f'<rect width="{W}" height="{H}" fill="{LAP}"/>']
    # border with arabesque tiles
    for x in range(0, W, 60):
        for y in (0, H - 60):
            b.append(f'<rect x="{x}" y="{y}" width="60" height="60" fill="{LAP}"/>' + star(x + 30, y + 30, 24, TQ, .5, 8, -90) + star(x + 30, y + 30, 10, CR, .5, 8, -67.5))
    for y in range(60, H - 60, 60):
        for x in (0, W - 60):
            b.append(f'<rect x="{x}" y="{y}" width="60" height="60" fill="{LAP}"/>' + star(x + 30, y + 30, 24, TQ, .5, 8, -90) + star(x + 30, y + 30, 10, CR, .5, 8, -67.5))
    b.append(f'<rect x="60" y="60" width="{W - 120}" height="{H - 120}" fill="{GLD}"/><rect x="68" y="68" width="{W - 136}" height="{H - 136}" fill="url(#sky)"/>')
    # stylised sun with face-less rays
    sx, sy = 980, 150
    for k in range(16):
        a = math.radians(k * 22.5)
        b.append(poly([(sx + 44 * math.cos(a - .12), sy + 44 * math.sin(a - .12)), (sx + 78 * math.cos(a), sy + 78 * math.sin(a)), (sx + 44 * math.cos(a + .12), sy + 44 * math.sin(a + .12))], GLD))
    b.append(f'<circle cx="{sx}" cy="{sy}" r="42" fill="{GLD}"/><circle cx="{sx}" cy="{sy}" r="30" fill="#f5c84c"/>')
    # stacked hills in miniature style
    b.append('<path d="M68 330 Q200 250 340 310 Q470 220 620 300 Q760 240 900 310 Q1020 260 1132 300 V562 H68Z" fill="#c9b27c"/>')
    b.append('<path d="M68 400 Q260 340 460 390 Q700 330 920 390 Q1040 360 1132 380 V562 H68Z" fill="#d9c79a"/>')
    # houses with flat roofs and solar kits (stacked perspective)
    def house(x, y, w, h, col, dome=False):
        s = [f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}" stroke="#7a5a2a" stroke-width="2"/></g>']
        s.append(f'<path d="M{x + w * .35} {y + h} v-{h * .45} a{w * .15} {w * .15} 0 0 1 {w * .3} 0 v{h * .45}" fill="{LAP}"/>')
        s.append(f'<rect x="{x + 8}" y="{y + 12}" width="{w * .2}" height="{h * .2}" fill="{TQ}"/><rect x="{x + w - 8 - w * .2}" y="{y + 12}" width="{w * .2}" height="{h * .2}" fill="{TQ}"/>')
        if dome:
            s.append(f'<path d="M{x + w * .2} {y} a{w * .3} {w * .3} 0 0 1 {w * .6} 0Z" fill="{TQ}" stroke="{GLD}" stroke-width="2"/>')
        else:
            for k in range(3):
                s.append(f'<polygon points="{x + 8 + k * w / 3.4},{y - 2} {x + 8 + k * w / 3.4 + w / 4},{y - 2} {x + 8 + k * w / 3.4 + w / 4 - 6},{y - 16} {x + 2 + k * w / 3.4},{y - 16}" fill="{LAP}" stroke="#bcd" stroke-width="1"/>')
            s.append(f'<rect x="{x + w - 26}" y="{y + h - 30}" width="18" height="24" fill="{CR}" stroke="#7a5a2a"/><rect x="{x + w - 22}" y="{y + h - 18}" width="10" height="9" fill="{GRN}"/>')
        return "".join(s)
    b.append(house(150, 360, 150, 110, CR) + house(330, 330, 130, 100, "#f1d9b5") + house(500, 370, 170, 120, CR, dome=False))
    b.append(house(720, 350, 140, 110, "#f1d9b5") + house(880, 380, 150, 100, CR))
    # bazaar arch row bottom
    for k in range(9):
        x = 110 + k * 112
        b.append(f'<path d="M{x} 562 V500 a40 40 0 0 1 80 0 V562Z" fill="{RED}" stroke="{GLD}" stroke-width="3"/>'
                 f'<path d="M{x + 14} 562 V506 a26 26 0 0 1 52 0 V562Z" fill="#6a1f2b"/>')
    # orchard trees (cypress) and a walled garden with panels
    for x in (110, 690, 1070):
        b.append(f'<path d="M{x} 470 q-14 -60 0 -120 q14 60 0 120Z" fill="{GRN}"/>')
    b.append(f'<rect x="90" y="96" width="420" height="104" rx="6" fill="{CR}" stroke="{GLD}" stroke-width="4"/>')
    b.append(t(110, 140, "15 GW", 40, LAP, 800) + t(250, 140, "SOLAR IN A BOX", 18, RED, 800, ls=2) + t(110, 178, "PANELS · HYBRID INVERTER · BATTERY", 14, "#5a4a2a", 800, ls=2))
    return svg("".join(b), d, "Persian miniature of houses with solar kits under a turquoise sky")


# ---------------------------------------------------------------------------------------------
# 4 India cells — block print on cotton
def blockprint():
    d = ('<filter id="cot"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="11"/><feColorMatrix values="0 0 0 0 0.6  0 0 0 0 0.5  0 0 0 0 0.35  0 0 0 0.12 0"/></filter>'
         '<filter id="ink"><feTurbulence type="fractalNoise" baseFrequency="0.6" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.5"/></filter>')
    IND, MAD, MAR, OCH, CR = "#23306b", "#b5372d", "#e8962b", "#c98b2b", "#f4ead6"
    b = [f'<rect width="{W}" height="{H}" fill="{CR}"/>', f'<rect width="{W}" height="{H}" filter="url(#cot)"/>']
    # paisley/marigold borders top and bottom
    def paisley(x, y, s, col):
        return f'<path d="M{x} {y} c{18 * s} {-26 * s} {44 * s} {-8 * s} {36 * s} {14 * s} c{-6 * s} {18 * s} {-30 * s} {24 * s} {-44 * s} {10 * s} c{-6 * s} {-6 * s} {-4 * s} {-14 * s} {8 * s} {-24 * s}Z" fill="{col}"/>'
    g = ['<g filter="url(#ink)">']
    for x in range(30, W, 90):
        g.append(paisley(x, 38, 1, MAD) + f'<circle cx="{x + 50}" cy="40" r="12" fill="{MAR}"/><circle cx="{x + 50}" cy="40" r="5" fill="{MAD}"/>')
        g.append(paisley(x + 40, 602, 1, IND) + f'<circle cx="{x + 2}" cy="598" r="12" fill="{MAR}"/><circle cx="{x + 2}" cy="598" r="5" fill="{IND}"/>')
    g.append(f'<rect x="0" y="66" width="{W}" height="6" fill="{MAD}"/><rect x="0" y="566" width="{W}" height="6" fill="{IND}"/>')
    # rows of stamped cells (indigo squares with busbars) — 'printed' fabric
    r = random.Random(6)
    for row in range(5):
        for col in range(9):
            x, y = 70 + col * 66, 110 + row * 88
            if row * 9 + col > 38:
                continue
            op = r.uniform(.82, 1)
            g.append(f'<rect x="{x}" y="{y}" width="54" height="54" rx="6" fill="{IND}" opacity="{op:.2f}"/>'
                     f'<line x1="{x + 18}" y1="{y + 4}" x2="{x + 18}" y2="{y + 50}" stroke="{CR}" stroke-width="2"/><line x1="{x + 36}" y1="{y + 4}" x2="{x + 36}" y2="{y + 50}" stroke="{CR}" stroke-width="2"/>'
                     f'<circle cx="{x + 27}" cy="{y + 27}" r="5" fill="{MAR}"/>')
    g.append('</g>')
    b.append("".join(g))
    # carved wooden block stamp lifting from the last row
    bx, by = 340, 560
    b.append(f'<g transform="rotate(-12 {bx} {by})"><rect x="{bx - 50}" y="{by - 120}" width="100" height="70" rx="8" fill="#8a5a33"/><rect x="{bx - 16}" y="{by - 160}" width="32" height="44" rx="10" fill="#6b4224"/>'
             f'<rect x="{bx - 46}" y="{by - 50}" width="92" height="16" fill="{IND}"/></g>')
    # factory outline on the right, printed in madder
    fx = 820
    b.append(f'<g filter="url(#ink)"><path d="M{fx} 470 V330 L{fx + 60} 290 V330 L{fx + 120} 290 V330 L{fx + 180} 290 V330 L{fx + 240} 290 V470Z" fill="none" stroke="{MAD}" stroke-width="7"/>'
             f'<rect x="{fx + 30}" y="250" width="22" height="70" fill="none" stroke="{MAD}" stroke-width="6"/>'
             + "".join(f'<rect x="{fx + 20 + k * 52}" y="380" width="30" height="40" fill="{MAD}"/>' for k in range(4)) + '</g>')
    # stamped numbers
    b.append(f'<g filter="url(#ink)">' + t(820, 150, "9 GW", 72, IND, 800) + t(1060, 150, "VIKRAM", 18, MAD, 800, ls=3)
             + t(820, 230, "1.2 GW", 46, MAD, 800) + t(990, 230, "HVR", 18, IND, 800, ls=3) + t(820, 530, "CELLS · MADE IN INDIA", 18, IND, 800, ls=4) + '</g>')
    return svg("".join(b), d, "Indian block print of solar cells on cotton with paisley borders")


# ---------------------------------------------------------------------------------------------
# 5 Fénix, Sicily — painted ceramic plate
def ceramic():
    CO, YE, GR, OR, WH = "#1f4fa3", "#f2c230", "#3f8f3a", "#e57a22", "#fbf7ee"
    d = rg("glaze", [(0, "#ffffff"), (.85, "#f6f0e2"), (1, "#e6dcc6")]) + lg("table", [(0, "#c46a3c"), (1, "#8b4426")]) + SHADOW
    b = [f'<rect width="{W}" height="{H}" fill="url(#table)"/>']
    # lemon branches on the table
    for (x, y, rot) in [(120, 520, -20), (1080, 120, 160)]:
        b.append(f'<g transform="translate({x} {y}) rotate({rot})"><path d="M-80 0 Q0 -20 100 0" stroke="#5b3a1e" stroke-width="5" fill="none"/>'
                 + "".join(f'<ellipse cx="{-60 + k * 40}" cy="{-14 if k % 2 else 12}" rx="20" ry="9" fill="{GR}" transform="rotate({20 if k % 2 else -20} {-60 + k * 40} {-14 if k % 2 else 12})"/>' for k in range(5))
                 + f'<ellipse cx="10" cy="26" rx="26" ry="20" fill="{YE}"/><ellipse cx="60" cy="-30" rx="22" ry="17" fill="{YE}"/></g>')
    cx, cy, R = 600, 315, 290
    b.append(f'<g filter="url(#sh)"><circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#glaze)"/></g>')
    # rim pattern
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{R - 10}" fill="none" stroke="{CO}" stroke-width="10"/>')
    for k in range(36):
        a = math.radians(k * 10)
        x, y = cx + (R - 34) * math.cos(a), cy + (R - 34) * math.sin(a)
        b.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="11" ry="6" fill="{YE if k % 2 else GR}" transform="rotate({k * 10 + 90} {x:.1f} {y:.1f})"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{R - 52}" fill="none" stroke="{CO}" stroke-width="4"/>')
    # inner scene clipped
    b.append(f'<clipPath id="plate"><circle cx="{cx}" cy="{cy}" r="{R - 56}"/></clipPath><g clip-path="url(#plate)">')
    b.append(f'<rect x="{cx - R}" y="{cy - R}" width="{2 * R}" height="{2 * R}" fill="{WH}"/>')
    # Etna
    b.append(f'<path d="M{cx - 260} {cy + 40} L{cx - 60} {cy - 120} Q{cx - 40} {cy - 134} {cx - 20} {cy - 120} L{cx + 200} {cy + 40}Z" fill="{CO}" opacity=".85"/>')
    b.append(f'<path d="M{cx - 60} {cy - 120} Q{cx - 40} {cy - 134} {cx - 20} {cy - 120} L{cx} {cy - 100} L{cx - 30} {cy - 90} L{cx - 70} {cy - 102}Z" fill="{WH}"/>')
    b.append(f'<path d="M{cx - 40} {cy - 136} q-10 -30 10 -50 q20 -20 0 -44" stroke="#9aa9c9" stroke-width="8" fill="none" stroke-linecap="round"/>')
    # rows of panels (painted)
    for k in range(5):
        y = cy + 50 + k * 34
        b.append(poly([(cx - 260 + k * 10, y), (cx + 260 - k * 10, y), (cx + 250 - k * 10, y + 22), (cx - 250 + k * 10, y + 22)], CO))
        b.append("".join(f'<line x1="{cx - 240 + j * 40}" y1="{y + 2}" x2="{cx - 242 + j * 40}" y2="{y + 20}" stroke="{WH}" stroke-width="2"/>' for j in range(13)))
    b.append('</g>')
    # phoenix with panel wings rising
    px, py = cx + 60, cy - 40
    def wing(sign):
        s = []
        for k in range(5):
            ang = sign * (20 + k * 14)
            s.append(f'<g transform="translate({px} {py}) rotate({ang})"><rect x="{8 if sign > 0 else -128}" y="-10" width="120" height="20" rx="3" fill="{CO}" stroke="{YE}" stroke-width="3"/>'
                     + "".join(f'<line x1="{(8 if sign > 0 else -128) + m * 24}" y1="-10" x2="{(8 if sign > 0 else -128) + m * 24}" y2="10" stroke="{WH}" stroke-width="1.5"/>' for m in range(1, 5)) + '</g>')
        return "".join(s)
    b.append(wing(-1).replace('rotate(-', 'rotate(-') + wing(1))
    b.append(f'<ellipse cx="{px}" cy="{py + 20}" rx="24" ry="44" fill="{OR}" stroke="{YE}" stroke-width="3"/>')
    b.append(f'<circle cx="{px}" cy="{py - 34}" r="16" fill="{OR}" stroke="{YE}" stroke-width="3"/><polygon points="{px + 14},{py - 36} {px + 34},{py - 30} {px + 14},{py - 26}" fill="{YE}"/><circle cx="{px + 5}" cy="{py - 37}" r="3" fill="#222"/>')
    for k in range(5):
        b.append(f'<path d="M{px} {py + 60} q{-30 + k * 15} 40 {-40 + k * 20} 80" stroke="{[OR, YE, "#d1495b", OR, YE][k]}" stroke-width="7" fill="none" stroke-linecap="round"/>')
    b.append(t(1130, 590, "FÉNIX · 243 MW", 26, WH, 800, "end", 3))
    b.append(t(80, 80, "SICILY", 18, WH, 800, ls=6) + t(80, 112, "Italy's largest", 22, YE, 700))
    return svg("".join(b), d, "Sicilian ceramic plate with a solar-winged phoenix over Etna")


# ---------------------------------------------------------------------------------------------
# 6 Weekly #3 — board-game map
def boardgame():
    d = lg("sea", [(0, "#cfe6e8"), (1, "#a9d2d6")]) + SHADOW
    PAPER, INK = "#f1e6c8", "#3b2f22"
    b = [f'<rect width="{W}" height="{H}" fill="#7a4b2a"/>', f'<g filter="url(#sh)"><rect x="30" y="30" width="{W - 60}" height="{H - 60}" rx="14" fill="url(#sea)"/></g>']
    # continents (very stylised blobs)
    lands = [
        ("M120 140 C200 90 330 110 360 170 C380 240 300 300 220 290 C150 280 90 210 120 140Z", "#e8d6a3"),  # N America
        ("M520 120 C600 90 700 110 720 150 C740 200 680 230 620 220 C560 215 500 170 520 120Z", "#e8d6a3"),  # Europe
        ("M560 250 C640 230 740 260 760 330 C770 420 690 500 620 480 C560 460 520 330 560 250Z", "#e8d6a3"),  # Africa / ME
        ("M760 150 C880 110 1060 130 1100 210 C1130 290 1040 360 930 350 C850 340 760 260 760 150Z", "#e8d6a3"),  # Asia
    ]
    for dpath, c in lands:
        b.append(f'<path d="{dpath}" fill="{c}" stroke="{INK}" stroke-width="3"/>')
    # dotted path squares
    stops = [(250, 200, "#d1495b", "1", "Arizona"), (600, 160, "#2f6fd0", "2", "Europe"), (720, 240, "#2a9d8f", "3", "Iran"), (860, 300, "#e9a23b", "4", "India"), (1010, 230, "#6a4c93", "5", "Review")]
    path = [(250, 200), (330, 330), (450, 380), (560, 300), (600, 160), (660, 200), (720, 240), (790, 290), (860, 300), (940, 260), (1010, 230)]
    for i in range(len(path) - 1):
        (x1, y1), (x2, y2) = path[i], path[i + 1]
        n = 6
        for k in range(n):
            u = k / n
            x, y = x1 + (x2 - x1) * u, y1 + (y2 - y1) * u
            b.append(f'<rect x="{x - 9:.0f}" y="{y - 9:.0f}" width="18" height="18" rx="3" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
    for (x, y, c, n, lab) in stops:
        b.append(f'<g filter="url(#sh)"><circle cx="{x}" cy="{y}" r="30" fill="{c}" stroke="{INK}" stroke-width="3"/></g>'
                 + t(x, y + 9, n, 26, "#fff", 800, "middle") + t(x, y + 52, lab.upper(), 12, INK, 800, "middle", 2))
    # tokens: small icons next to stops
    b.append('<g transform="translate(180 250)"><path d="M0 30 A30 24 0 0 1 60 30Z" fill="#fff" stroke="#3b2f22" stroke-width="2"/></g>')  # CO2 dome
    b.append('<g transform="translate(470 120)"><rect width="40" height="30" fill="#2f6fd0" stroke="#3b2f22" stroke-width="2"/><path d="M6 15 q6 -10 12 0 t12 0" stroke="#fff" stroke-width="2" fill="none"/></g>')  # inverter
    b.append('<g transform="translate(700 300)"><rect width="34" height="26" fill="#f1d9b5" stroke="#3b2f22" stroke-width="2"/><polygon points="2,0 30,0 26,-10 6,-10" fill="#1f3a8a"/></g>')  # rooftop
    b.append('<g transform="translate(900 330)"><rect width="30" height="30" rx="4" fill="#23306b"/><line x1="10" y1="3" x2="10" y2="27" stroke="#fff"/><line x1="20" y1="3" x2="20" y2="27" stroke="#fff"/></g>')  # cell
    # dice
    def die(x, y, n, rot):
        pips = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)]}[n]
        return (f'<g transform="translate({x} {y}) rotate({rot})" filter="url(#sh)"><rect x="-26" y="-26" width="52" height="52" rx="10" fill="#fffdf6" stroke="{INK}" stroke-width="2"/>'
                + "".join(f'<circle cx="{px * 14}" cy="{py * 14}" r="5" fill="#d1495b"/>' for px, py in pips) + '</g>')
    b.append(die(1000, 470, 3, 14) + die(1075, 500, 5, -10))
    # title cartouche
    b.append(f'<g filter="url(#sh)"><rect x="70" y="440" width="520" height="130" rx="10" fill="{PAPER}" stroke="{INK}" stroke-width="3"/></g>')
    b.append(t(94, 482, "THE SOLAR WEEKLY · NO. 3", 15, "#d1495b", 800, ls=3) + t(94, 524, "15–19 June 2026", 32, INK, 800) + t(94, 554, "Five stops around the solar world", 15, "#6b5a3e", 600))
    return svg("".join(b), d, "Board-game world map with five numbered stops for the week's stories")


# ---------------------------------------------------------------------------------------------
# 7 Weekly #4 — trade-fair lanyard with enamel pins over Munich skyline
def lanyard():
    d = (lg("sky", [(0, "#0f2a4a"), (.6, "#2d5b8a"), (1, "#f0a35e")]) + lg("strap", [(0, "#ffd21f"), (1, "#f2a705")], 1, 0)
         + lg("card", [(0, "#ffffff"), (1, "#e9eef4")]) + SHADOW)
    b = [f'<rect width="{W}" height="{H}" fill="url(#sky)"/>']
    # Munich skyline silhouette: Frauenkirche onion domes, town hall tower, trade-fair halls, Olympic tower
    sk = "#0b1a2e"
    b.append(f'<rect y="520" width="{W}" height="110" fill="{sk}"/>')
    b.append(f'<path d="M80 520 V380 h50 V520Z M150 520 V380 h50 V520Z" fill="{sk}"/>'
             f'<path d="M80 380 q25 -70 50 0Z M150 380 q25 -70 50 0Z" fill="{sk}"/>')
    b.append(f'<path d="M260 520 V420 h70 V520Z M285 420 V330 h20 V420Z M290 330 l5 -30 l5 30Z" fill="{sk}"/>')
    b.append(f'<path d="M960 520 V250 h10 V520Z M945 300 h40 v20 h-40Z" fill="{sk}"/>')
    for k in range(5):
        x = 420 + k * 120
        b.append(f'<path d="M{x} 520 V470 L{x + 50} 450 L{x + 100} 470 V520Z" fill="{sk}"/>')
    # lanyard strap from top, crossing to badge
    b.append('<path d="M450 -10 L560 230 L640 230 L750 -10 L700 -10 L600 200 L500 -10Z" fill="url(#strap)"/>')
    for k in range(10):
        y = 10 + k * 22
        b.append(t(500 + k * 5.5, y, "INTERSOLAR", 9, "#6b4a00", 800, "middle", 1, .8, f'transform="rotate(66 {500 + k * 5.5} {y})"'))
    b.append('<rect x="580" y="222" width="40" height="34" rx="6" fill="#9aa6b2"/><rect x="590" y="250" width="20" height="20" rx="4" fill="#5d6b78"/>')
    # badge
    bx, by, bw, bh = 470, 268, 260, 330
    b.append(f'<g filter="url(#sh)" transform="rotate(-4 {bx + bw / 2} {by})"><rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="14" fill="url(#card)"/>'
             f'<rect x="{bx}" y="{by}" width="{bw}" height="70" rx="14" fill="#ffd21f"/><rect x="{bx}" y="{by + 50}" width="{bw}" height="20" fill="#ffd21f"/>'
             + t(bx + bw / 2, by + 44, "WEEK 26 · 2026", 22, "#0b1a2e", 800, "middle", 2)
             + t(bx + bw / 2, by + 120, "SOLAR", 30, "#0b1a2e", 800, "middle", 6) + t(bx + bw / 2, by + 156, "WEEKLY", 30, "#0b1a2e", 800, "middle", 6)
             + t(bx + bw / 2, by + 196, "No. 4 · 22–26 June", 16, "#4a5868", 700, "middle")
             + f'<rect x="{bx + 30}" y="{by + 220}" width="{bw - 60}" height="70" fill="#0b1a2e"/>'
             + "".join(f'<rect x="{bx + 38 + k * 8}" y="{by + 228}" width="{2 + (k * 7) % 4}" height="54" fill="#fff"/>' for k in range(23))
             + t(bx + bw / 2, by + 314, "VISITOR · MUNICH", 12, "#4a5868", 800, "middle", 3) + '</g>')
    # enamel pins around the strap
    def pin(x, y, inner, col, label):
        return (f'<g filter="url(#sh)"><circle cx="{x}" cy="{y}" r="46" fill="#c9a227"/><circle cx="{x}" cy="{y}" r="40" fill="{col}"/></g>{inner}'
                + t(x, y + 66, label, 11, "#fff", 800, "middle", 2))
    trophy = f'<path d="M180 122 h40 v14 q0 24 -20 28 q-20 -4 -20 -28z M196 164 h8 v14 h-8z M186 178 h28 v6 h-28z" fill="#ffd21f"/>'
    globe = f'<circle cx="340" cy="150" r="24" fill="#2a9d8f"/><path d="M316 150 h48 M340 126 q-14 24 0 48 q14 -24 0 -48" stroke="#fff" stroke-width="2" fill="none"/>'
    ticket = f'<rect x="842" y="134" width="56" height="32" rx="4" fill="#fff"/><line x1="880" y1="134" x2="880" y2="166" stroke="#d1495b" stroke-dasharray="3 3"/>'
    arrow = f'<path d="M985 130 L1005 165 L1018 150 L1040 178" stroke="#fff" stroke-width="6" fill="none"/><polygon points="1040,178 1024,176 1036,164" fill="#fff"/>'
    phoenix = f'<path d="M1100 300 q-20 -30 -40 -20 q20 -6 26 10 q-10 -30 14 -36 q24 6 14 36 q6 -16 26 -10 q-20 -10 -40 20z" fill="#ffd21f"/>'
    b.append(pin(200, 150, trophy, "#d1495b", "AWARD") + pin(340, 150, globe, "#1d4e89", "3 TW") + pin(870, 150, ticket, "#2a9d8f", "105,000")
             + pin(1012, 152, arrow, "#b23a48", "CHINA −90%") + pin(1090, 300, phoenix, "#e57a22", "FÉNIX"))
    return svg("".join(b), d, "Intersolar lanyard badge with five enamel pins over Munich")


ART = {
    "europe-inverter-manufacturing-capacity-passes-100-gw": bauhaus,
    "energy-dome-srp-google-co2-battery-arizona": co2dome,
    "iran-15-gw-small-scale-solar-plan": persian,
    "india-solar-cell-factories-vikram-hvr-almm": blockprint,
    "iberdrola-fenix-243-mw-sicily-italy-largest-solar": ceramic,
    "weekly-2026-25-inverters-co2-battery-iran-cells": boardgame,
    "weekly-2026-26-intersolar-664-gw-china-slump": lanyard,
}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/wk34"
    os.makedirs(out, exist_ok=True)
    only = sys.argv[2:] or list(ART)
    for k in only:
        open(os.path.join(out, k + ".svg"), "w").write(ART[k]())
        print("wrote", k)
