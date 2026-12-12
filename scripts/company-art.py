#!/usr/bin/env python3
"""Original concept illustrations for solarwo.news company profiles (1200x630 SVG).
No logos or third-party artwork: every shape is drawn here."""
import math, random, os, sys

W, H = 1200, 630
OUT = sys.argv[1] if len(sys.argv) > 1 and __name__ == "__main__" else "out"
FONT = "Inter, 'Segoe UI', Helvetica, Arial, sans-serif"


def svg(body, defs="", title=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">'
            f'<title>{title}</title><defs>{defs}</defs>{body}</svg>\n')


def lin(id_, stops, x1=0, y1=0, x2=0, y2=1):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"{f" stop-opacity={chr(34)}{a}{chr(34)}" if a is not None else ""}/>'
                for o, c, a in [(t + (None,))[:3] for t in stops])
    return f'<linearGradient id="{id_}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{s}</linearGradient>'


def rad(id_, stops, cx=0.5, cy=0.5, r=0.5):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"{f" stop-opacity={chr(34)}{a}{chr(34)}" if a is not None else ""}/>'
                for o, c, a in [(t + (None,))[:3] for t in stops])
    return f'<radialGradient id="{id_}" cx="{cx}" cy="{cy}" r="{r}">{s}</radialGradient>'


def poly(pts, fill, extra=""):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{fill}" {extra}/>'


def text(x, y, s, size=14, fill="#fff", weight=600, anchor="start", op=1, ls=0.08):
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" opacity="{op}" letter-spacing="{ls}em">{s}</text>')


def stars(n, seed, ymax, op=0.7):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.uniform(0, W):.0f}" cy="{r.uniform(0, ymax):.0f}" r="{r.choice([0.8, 1, 1.2, 1.6])}" '
                   f'fill="#fff" opacity="{r.uniform(0.2, op):.2f}"/>' for _ in range(n))


def grain(id_="grain"):
    return (f'<filter id="{id_}"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" stitchTiles="stitch"/>'
            f'<feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 0.05 0"/></filter>')


GRAIN = f'<rect width="{W}" height="{H}" filter="url(#grain)"/>'

# --------------------------------------------------------------------------------------------
# 1. LONGi: sunlight split by a prism into a perovskite-on-silicon tandem cell with back contacts
def longi():
    d = lin("bg", [(0, "#071722"), (1, "#0f3140")], 0, 0, 1, 1) + rad("sun", [(0, "#fff7d6"), (0.25, "#ffd65c"), (1, "#ffd65c", 0)]) \
        + lin("pero", [(0, "#ffb347"), (1, "#e0482f")]) + lin("si", [(0, "#2e4a7a"), (1, "#14233f")]) \
        + lin("beam", [(0, "#fff", 0.95), (1, "#fff", 0.6)], 0, 0, 1, 0) + grain()
    b = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>', stars(60, 1, 260, 0.5)]
    b.append('<circle cx="120" cy="110" r="170" fill="url(#sun)"/><circle cx="120" cy="110" r="38" fill="#fff4c2"/>')
    # beam to prism
    b.append('<polygon points="150,128 372,246 366,262 140,144" fill="url(#beam)" opacity="0.85"/>')
    # prism
    b.append(poly([(330, 330), (420, 170), (510, 330)], "#bfe7ff", 'fill-opacity="0.16" stroke="#dff4ff" stroke-width="2"'))
    # spectrum rays: 7 colours, fan into the cell (cell top at y=300 between x 660..1120)
    cols = ["#7b5cff", "#3f7bff", "#25c3e8", "#3fd47a", "#ffd65c", "#ff8a3d", "#e0482f"]
    stop_y = [318, 318, 318, 318, 430, 430, 430]  # short wavelengths stop in perovskite, long in silicon
    for i, c in enumerate(cols):
        x0, y0 = 452, 238 + i * 4
        x1 = 640 + i * 52
        y1 = stop_y[i]
        b.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="{c}" stroke-width="5" stroke-linecap="round" opacity="0.92"/>')
        b.append(f'<circle cx="{x1}" cy="{y1}" r="9" fill="{c}" opacity="0.35"/><circle cx="{x1}" cy="{y1}" r="4" fill="#fff"/>')
    # tandem cell cross-section (slab with depth)
    x0, x1, dx, dy = 590, 1000, 40, -26
    layers = [(286, 300, "#cfe8f5", 0.35), (300, 346, "url(#pero)", 1), (346, 352, "#ffe9a8", 1), (352, 470, "url(#si)", 1)]
    for top, bot, fill, op in layers:
        b.append(f'<rect x="{x0}" y="{top}" width="{x1 - x0}" height="{bot - top}" fill="{fill}" opacity="{op}"/>')
    b.append(poly([(x0, 286), (x0 + dx, 286 + dy), (x1 + dx, 286 + dy), (x1, 286)], "#e8f6ff", 'fill-opacity="0.28"'))
    b.append(poly([(x1, 286), (x1 + dx, 286 + dy), (x1 + dx, 470 + dy), (x1, 470)], "#0b1830", 'fill-opacity="0.85"'))
    # rear interdigitated back contacts (comb)
    for k in range(15):
        x = x0 + 14 + k * 26.5
        col = "#ffd65c" if k % 2 == 0 else "#c9d3e3"
        b.append(f'<rect x="{x}" y="470" width="12" height="16" rx="2" fill="{col}"/>')
    b.append(f'<rect x="{x0}" y="486" width="{(x1 - x0)//2 - 6}" height="6" fill="#ffd65c"/><rect x="{(x0 + x1)//2 + 6}" y="486" width="{(x1 - x0)//2 - 6}" height="6" fill="#c9d3e3"/>')
    # labels
    b.append(text(x1 + 58, 330, "PEROVSKITE", 15, "#ffc26b", 700))
    b.append(text(x1 + 58, 350, "blue + green light", 13, "#ffffff", 400, op=0.7, ls=0.02))
    b.append(text(x1 + 58, 418, "SILICON", 15, "#9db8ff", 700))
    b.append(text(x1 + 58, 438, "red + infrared", 13, "#ffffff", 400, op=0.7, ls=0.02))
    b.append(text(x0, 530, "BACK CONTACTS · NO GRID LINES ON THE FRONT", 13, "#ffd65c", 600, op=0.9))
    b.append(text(60, 560, "35.5%", 96, "none", 800, op=1, ls=-0.02).replace('fill="none"', 'fill="none" stroke="#ffd65c" stroke-width="1.6" stroke-opacity="0.55"'))
    b.append(text(64, 592, "TANDEM CELL RECORD · CERTIFIED 2026", 13, "#ffffff", 600, op=0.6))
    b.append(GRAIN)
    return svg("".join(b), d, "Sunlight split by a prism into a perovskite-on-silicon tandem cell with back contacts")


# --------------------------------------------------------------------------------------------
# 2. Trinasolar: big-format 210 mm module feeding a row of battery containers at dusk
def trina():
    d = lin("bg", [(0, "#2a0d14"), (0.55, "#5b1a1c"), (1, "#c8502c")]) + rad("sun", [(0, "#ffe2a8"), (0.3, "#ff9a4d", 0.9), (1, "#ff9a4d", 0)]) \
        + lin("cell", [(0, "#22324f"), (1, "#0f1a2e")], 0, 0, 1, 1) + lin("ground", [(0, "#1a0a0e"), (1, "#0b0507")]) \
        + lin("cont", [(0, "#f4f1ec"), (1, "#c9c3bb")]) + grain()
    b = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>', '<circle cx="930" cy="330" r="260" fill="url(#sun)"/>',
         '<circle cx="930" cy="330" r="70" fill="#ffd8a0" opacity="0.9"/>',
         f'<rect y="420" width="{W}" height="{H - 420}" fill="url(#ground)"/>']
    # module in perspective: corners
    A, B, C, Dp = (90, 150), (560, 110), (600, 470), (60, 520)
    def lerp(p, q, t): return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
    def quad(u0, v0, u1, v1):
        def pt(u, v):
            top, bot = lerp(A, B, u), lerp(Dp, C, u)
            return lerp(top, bot, v)
        return [pt(u0, v0), pt(u1, v0), pt(u1, v1), pt(u0, v1)]
    b.append(poly([A, B, C, Dp], "#c9ced6"))
    cols, rows = 6, 10
    for i in range(cols):
        for j in range(rows):
            m = 0.006
            q = quad(i / cols + m, j / rows + m, (i + 1) / cols - m, (j + 1) / rows - m)
            b.append(poly(q, "url(#cell)"))
            # half-cut split line
            mid = quad(i / cols + m, (j + 0.5) / rows, (i + 1) / cols - m, (j + 0.5) / rows)
            b.append(f'<line x1="{mid[0][0]:.1f}" y1="{mid[0][1]:.1f}" x2="{mid[1][0]:.1f}" y2="{mid[1][1]:.1f}" stroke="#4a5d82" stroke-width="0.8"/>')
    # glare
    b.append(poly([lerp(A, B, 0.55), lerp(A, B, 0.8), lerp(Dp, C, 0.45), lerp(Dp, C, 0.2)], "#fff", 'opacity="0.07"'))
    # 210 mm dimension on one cell
    q = quad(0 / cols, 0, 1 / cols, 1 / rows)
    b.append(f'<line x1="{q[0][0]:.0f}" y1="{q[0][1] - 18:.0f}" x2="{q[1][0]:.0f}" y2="{q[1][1] - 18:.0f}" stroke="#ffd65c" stroke-width="2"/>')
    b.append(text((q[0][0] + q[1][0]) / 2, q[0][1] - 26, "210 mm", 14, "#ffd65c", 700, "middle"))
    # legs
    b.append('<line x1="200" y1="505" x2="210" y2="585" stroke="#3a2a2e" stroke-width="8"/><line x1="470" y1="480" x2="480" y2="585" stroke="#3a2a2e" stroke-width="8"/>')
    # energy flow to containers
    b.append('<path d="M600 430 C 690 470, 700 520, 800 520" fill="none" stroke="#ffd65c" stroke-width="4" stroke-dasharray="2 12" stroke-linecap="round"/>')
    # isometric containers
    def container(x, y, w=150, h=62, dpt=38):
        p = []
        p.append(poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], "url(#cont)"))
        p.append(poly([(x, y), (x + dpt, y - dpt * 0.55), (x + w + dpt, y - dpt * 0.55), (x + w, y)], "#ffffff"))
        p.append(poly([(x + w, y), (x + w + dpt, y - dpt * 0.55), (x + w + dpt, y + h - dpt * 0.55), (x + w, y + h)], "#a8a097"))
        for k in range(6):
            p.append(f'<rect x="{x + 10 + k * 23}" y="{y + 12}" width="16" height="{h - 24}" rx="2" fill="#d9d3cb" stroke="#b5aea5"/>')
        p.append(f'<rect x="{x + 8}" y="{y + h - 8}" width="22" height="4" fill="#3fd47a"/>')
        return "".join(p)
    for k, (x, y) in enumerate([(800, 490), (975, 490), (1150 - 175, 400)][:2]):
        b.append(container(x, y))
    b.append(container(870, 410, 150, 56, 34))
    b.append(text(800, 600, "PV + STORAGE", 15, "#ffd65c", 700))
    b.append(text(60, 66, "TOPCON · 210 MM WAFERS · STORAGE SYSTEMS", 13, "#ffffff", 600, op=0.75))
    b.append(GRAIN)
    return svg("".join(b), d, "A large-format solar module made of 210 mm cells feeding a row of battery containers at dusk")


# --------------------------------------------------------------------------------------------
# 3. Sungrow: DC lines become three-phase AC through a converter, with storage charging below
def sungrow():
    d = lin("bg", [(0, "#0d1220"), (1, "#1c2236")], 0, 0, 1, 1) + rad("glow", [(0, "#ff9a3c", 0.55), (1, "#ff9a3c", 0)]) \
        + lin("box", [(0, "#2a3350"), (1, "#151b2c")], 0, 0, 0, 1) + grain()
    b = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>']
    # faint grid
    for x in range(0, W, 40):
        b.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="#fff" stroke-opacity="0.035"/>')
    for y in range(0, H, 40):
        b.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#fff" stroke-opacity="0.035"/>')
    cy = 250
    # DC: flat lines
    for i, off in enumerate([-36, -12, 12, 36]):
        b.append(f'<line x1="40" y1="{cy + off}" x2="470" y2="{cy + off}" stroke="#ffd65c" stroke-width="4" stroke-linecap="round" opacity="{0.95 - i * 0.12}"/>')
    b.append(text(40, cy - 70, "DC", 44, "#ffd65c", 800, ls=0))
    b.append(text(40, cy - 46, "from the solar array", 13, "#fff", 400, op=0.6, ls=0.02))
    # converter
    b.append('<circle cx="560" cy="250" r="170" fill="url(#glow)"/>')
    b.append('<rect x="480" y="150" width="160" height="200" rx="22" fill="url(#box)" stroke="#ff9a3c" stroke-width="2.5"/>')
    b.append('<rect x="500" y="172" width="120" height="8" rx="4" fill="#ff9a3c" opacity="0.8"/>')
    for k in range(6):
        b.append(f'<rect x="{500 + k * 21}" y="196" width="12" height="70" rx="3" fill="#ffffff" opacity="0.08"/>')
    b.append('<path d="M520 300 h30 M520 312 h30" stroke="#ffd65c" stroke-width="4" stroke-linecap="round"/>')
    b.append('<path d="M570 306 q10 -16 20 0 t20 0" fill="none" stroke="#ff9a3c" stroke-width="4" stroke-linecap="round"/>')
    # AC: three phases
    for i, (c, ph) in enumerate([("#ff9a3c", 0), ("#ffd65c", 2 * math.pi / 3), ("#ff5f6d", 4 * math.pi / 3)]):
        pts = []
        for x in range(640, 1170, 4):
            t = (x - 640) / 520
            amp = 52 * min(1, t * 4)
            pts.append(f"{x},{cy + amp * math.sin((x - 640) / 46 + ph):.1f}")
        b.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round" opacity="0.95"/>')
    b.append(text(1160, cy - 76, "AC", 44, "#ff9a3c", 800, "end", ls=0))
    b.append(text(1160, cy - 52, "three-phase to the grid", 13, "#fff", 400, "end", op=0.6, ls=0.02))
    # storage below: link + battery racks charging
    b.append('<path d="M560 350 V 420" stroke="#ff9a3c" stroke-width="3" stroke-dasharray="3 9" stroke-linecap="round"/>')
    levels = [0.95, 0.8, 0.62, 0.45, 0.3, 0.6, 0.85]
    x0 = 560 - (len(levels) * 70) // 2
    for k, lv in enumerate(levels):
        x = x0 + k * 70
        b.append(f'<rect x="{x}" y="430" width="52" height="140" rx="8" fill="#151b2c" stroke="#3a4566" stroke-width="2"/>')
        b.append(f'<rect x="{x + 18}" y="422" width="16" height="10" rx="2" fill="#3a4566"/>')
        hgt = 124 * lv
        col = "#3fd47a" if lv > 0.5 else "#ffd65c"
        b.append(f'<rect x="{x + 6}" y="{430 + 8 + 124 - hgt:.0f}" width="40" height="{hgt:.0f}" rx="5" fill="{col}" opacity="0.85"/>')
    b.append(text(40, 590, "POWER CONVERSION + ENERGY STORAGE", 13, "#fff", 600, op=0.65))
    b.append(GRAIN)
    return svg("".join(b), d, "Direct current from solar panels converted into three-phase alternating current, with battery racks charging below")


# --------------------------------------------------------------------------------------------
# 4. SMA: rooftops and a utility plant tied together by one grid sine wave, European blue sky
def sma():
    d = lin("bg", [(0, "#0b2a66"), (0.6, "#2b5fd9"), (1, "#8fb0ff")]) + rad("sun", [(0, "#fff6d0"), (0.3, "#ffd65c", 0.8), (1, "#ffd65c", 0)]) \
        + lin("pv", [(0, "#1d3d7a"), (1, "#0c1f45")], 0, 0, 1, 1) + grain()
    b = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>', '<circle cx="1010" cy="120" r="200" fill="url(#sun)"/>',
         '<circle cx="1010" cy="120" r="46" fill="#fff6d0"/>']
    # grid sine wave across the sky
    pts = " ".join(f"{x},{230 + 36 * math.sin(x / 70):.1f}" for x in range(0, W + 4, 4))
    b.append(f'<polyline points="{pts}" fill="none" stroke="#ffffff" stroke-width="3" opacity="0.85"/>')
    b.append(f'<polyline points="{pts}" fill="none" stroke="#ffd65c" stroke-width="10" opacity="0.18"/>')
    b.append(text(40, 120, "50 Hz", 40, "#fff", 800, ls=0))
    b.append(text(40, 146, "one grid, many inverters", 13, "#fff", 400, op=0.75, ls=0.02))
    # drop lines from wave to buildings
    # ground
    b.append(f'<rect y="500" width="{W}" height="130" fill="#0a1b3d"/>')
    # houses with gabled roofs and PV
    houses = [(60, 140, 120), (230, 120, 100), (380, 150, 130), (560, 120, 105)]
    for (x, w, h) in houses:
        base = 500
        b.append(f'<rect x="{x}" y="{base - h}" width="{w}" height="{h}" fill="#f3efe6"/>')
        roof = [(x - 12, base - h), (x + w / 2, base - h - 70), (x + w + 12, base - h)]
        b.append(poly(roof, "#b8362f"))
        # PV on right roof slope
        rx0, ry0 = x + w / 2 + 6, base - h - 62
        rx1, ry1 = x + w + 4, base - h - 6
        for k in range(3):
            t0, t1 = 0.08 + k * 0.3, 0.32 + k * 0.3
            p = [(rx0 + (rx1 - rx0) * t0, ry0 + (ry1 - ry0) * t0), (rx0 + (rx1 - rx0) * t1, ry0 + (ry1 - ry0) * t1),
                 (rx0 + (rx1 - rx0) * t1 - 22, ry0 + (ry1 - ry0) * t1 + 6), (rx0 + (rx1 - rx0) * t0 - 22, ry0 + (ry1 - ry0) * t0 + 6)]
            b.append(poly(p, "url(#pv)", 'stroke="#c9d6f5" stroke-width="0.8"'))
        for wx in (x + 18, x + w - 42):
            b.append(f'<rect x="{wx}" y="{base - h + 26}" width="24" height="28" fill="#2b5fd9" opacity="0.5"/>')
        # small inverter box on wall
        b.append(f'<rect x="{x + w / 2 - 10}" y="{base - 52}" width="20" height="26" rx="3" fill="#e2e8f4" stroke="#7a8db8"/>')
        b.append(f'<line x1="{x + w / 2}" y1="{base - h - 70}" x2="{x + w / 2}" y2="{230 + 36 * math.sin((x + w / 2) / 70):.1f}" stroke="#fff" stroke-opacity="0.3" stroke-dasharray="3 6"/>')
    # utility plant on the right: rows + central inverter skid
    for r in range(5):
        y = 420 + r * 18
        b.append(poly([(740 + r * 6, y), (1160, y - 10), (1160, y + 2), (740 + r * 6, y + 12)], "url(#pv)", 'stroke="#c9d6f5" stroke-width="0.6"'))
    b.append('<rect x="880" y="508" width="120" height="50" rx="4" fill="#e2e8f4"/><rect x="890" y="518" width="40" height="30" fill="#2b5fd9" opacity="0.6"/>'
             '<rect x="940" y="518" width="50" height="8" fill="#b8362f"/>')
    b.append('<line x1="940" y1="508" x2="940" y2="250" stroke="#fff" stroke-opacity="0.3" stroke-dasharray="3 6"/>')
    b.append(text(40, 590, "HOMES · BUSINESSES · UTILITY-SCALE", 13, "#fff", 600, op=0.75))
    b.append(GRAIN)
    return svg("".join(b), d, "Rooftop solar homes and a utility-scale plant connected through inverters to one grid sine wave")


# --------------------------------------------------------------------------------------------
# 5. OX2: Nordic night with aurora, wind turbines, solar rows and battery containers
def ox2():
    d = lin("bg", [(0, "#020814"), (0.6, "#0a1f3a"), (1, "#123a5a")]) \
        + lin("aur1", [(0, "#3fd4a0", 0), (0.5, "#3fd4a0", 0.55), (1, "#5fe0ff", 0)], 0, 0, 1, 0) \
        + lin("aur2", [(0, "#8a52de", 0), (0.5, "#8a52de", 0.35), (1, "#3fd4a0", 0)], 0, 0, 1, 0) \
        + lin("snow1", [(0, "#dfe9f5"), (1, "#9fb3cc")]) + lin("snow2", [(0, "#b6c6da"), (1, "#7488a3")]) + grain()
    b = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>', stars(140, 5, 330, 0.9)]
    # aurora ribbons
    for k, (g, y, a) in enumerate([("aur1", 140, 60), ("aur2", 190, 45), ("aur1", 110, 35)]):
        path = f"M -50 {y} C 250 {y - a * 2}, 450 {y + a * 2}, 700 {y} S 1050 {y - a}, 1250 {y + a}"
        b.append(f'<path d="{path}" fill="none" stroke="url(#{g})" stroke-width="{70 - k * 18}" opacity="0.9" filter="url(#blur)"/>')
    d += '<filter id="blur"><feGaussianBlur stdDeviation="14"/></filter>'
    # hills
    b.append(f'<path d="M0 420 C 200 360, 380 380, 560 410 S 900 350, 1200 400 V630 H0Z" fill="url(#snow2)"/>')
    b.append(f'<path d="M0 480 C 260 440, 520 470, 760 455 S 1060 430, 1200 470 V630 H0Z" fill="url(#snow1)"/>')
    # wind turbines
    def turbine(x, y, h, ang, s=1.0):
        out = [f'<polygon points="{x - 3 * s},{y} {x + 3 * s},{y} {x + 1.5 * s},{y - h} {x - 1.5 * s},{y - h}" fill="#eef3f9"/>']
        hx, hy = x, y - h
        for k in range(3):
            a = math.radians(ang + k * 120)
            L = 0.55 * h
            tx, ty = hx + L * math.cos(a), hy + L * math.sin(a)
            nx, ny = -math.sin(a) * 4 * s, math.cos(a) * 4 * s
            out.append(poly([(hx + nx, hy + ny), (tx, ty), (hx - nx, hy - ny)], "#eef3f9"))
        out.append(f'<circle cx="{hx}" cy="{hy}" r="{4 * s}" fill="#ffffff"/>')
        return "".join(out)
    b.append(turbine(760, 420, 150, -80, 1.0))
    b.append(turbine(900, 395, 190, -20, 1.2))
    b.append(turbine(1060, 410, 130, 40, 0.9))
    b.append(turbine(640, 425, 90, 10, 0.7))
    # small falu-red cottage
    b.append('<rect x="150" y="430" width="90" height="50" fill="#9c2f24"/><polygon points="142,432 195,398 248,432" fill="#2b2b33"/>'
             '<rect x="168" y="446" width="16" height="16" fill="#ffd65c"/><rect x="206" y="446" width="16" height="16" fill="#ffd65c"/>')
    # solar rows (snow-covered field foreground)
    for r in range(4):
        y = 520 + r * 24
        b.append(poly([(80 + r * 10, y), (560 - r * 4, y - 12), (560 - r * 4, y), (80 + r * 10, y + 12)], "#1d3d7a", 'stroke="#9fc0ff" stroke-width="0.8"'))
    # battery containers near substation
    for k in range(3):
        x = 700 + k * 120
        b.append(f'<rect x="{x}" y="540" width="100" height="40" fill="#eef3f9"/><rect x="{x}" y="532" width="100" height="8" fill="#ffffff"/>')
        for v in range(4):
            b.append(f'<rect x="{x + 8 + v * 23}" y="548" width="14" height="24" fill="#c8d3e0"/>')
        b.append(f'<rect x="{x + 6}" y="574" width="18" height="3" fill="#3fd47a"/>')
    b.append('<path d="M1080 580 V500 M1060 510 H1100 M1065 525 H1095" stroke="#dfe9f5" stroke-width="3"/>')
    b.append(text(40, 66, "WIND · SOLAR · STORAGE — NORDICS TO AUSTRALIA", 13, "#ffffff", 600, op=0.8))
    b.append(GRAIN)
    return svg("".join(b), d, "A Nordic winter night with aurora above wind turbines, a snow-covered solar field and battery containers")


# --------------------------------------------------------------------------------------------
# 6. Wacker: Siemens bell-jar reactor with glowing U-shaped silicon rods and a diamond lattice
def wacker():
    d = lin("bg", [(0, "#0b0d24"), (1, "#1c1f4a")], 0, 0, 1, 1) + rad("hot", [(0, "#fff3c4"), (0.4, "#ff9a3c", 0.8), (1, "#ff5f1f", 0)]) \
        + lin("glass", [(0, "#cfe3ff", 0.22), (1, "#cfe3ff", 0.05)], 0, 0, 1, 0) + lin("rod", [(0, "#ffe7a3"), (1, "#ff8a3d")], 0, 0, 1, 0) \
        + lin("chunk", [(0, "#c7ccd8"), (1, "#6b7185")], 0, 0, 1, 1) + grain()
    b = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>']
    # diamond-cubic lattice in background (projected)
    r = random.Random(3)
    nodes = []
    for i in range(9):
        for j in range(5):
            x = 640 + i * 64 + (32 if j % 2 else 0)
            y = 80 + j * 64
            nodes.append((x, y))
    for (x, y) in nodes:
        for (u, v) in nodes:
            dd = math.hypot(u - x, v - y)
            if 0 < dd < 80 and (u, v) > (x, y):
                b.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="#8fa0ff" stroke-opacity="0.18" stroke-width="2"/>')
    for (x, y) in nodes:
        b.append(f'<circle cx="{x}" cy="{y}" r="7" fill="#8fa0ff" opacity="0.35"/>')
    # bell jar reactor
    b.append('<ellipse cx="330" cy="560" rx="230" ry="26" fill="#05060f" opacity="0.7"/>')
    b.append('<rect x="110" y="520" width="440" height="40" rx="8" fill="#3b3f63"/>')
    b.append('<circle cx="330" cy="360" r="210" fill="url(#hot)" opacity="0.55"/>')
    b.append('<path d="M140 520 V250 A190 190 0 0 1 520 250 V520 Z" fill="url(#glass)" stroke="#dfe9ff" stroke-opacity="0.6" stroke-width="2.5"/>')
    b.append('<path d="M170 300 A165 165 0 0 1 300 150" fill="none" stroke="#fff" stroke-opacity="0.35" stroke-width="6" stroke-linecap="round"/>')
    # U-shaped rods (thick, glowing)
    for k, x in enumerate([200, 290, 380]):
        b.append(f'<path d="M{x} 520 V230 A28 28 0 0 1 {x + 56} 230 V520" fill="none" stroke="url(#rod)" stroke-width="22" stroke-linecap="round"/>')
        b.append(f'<path d="M{x} 520 V230 A28 28 0 0 1 {x + 56} 230 V520" fill="none" stroke="#fff6dc" stroke-width="5" opacity="0.7"/>')
    # gas swirls
    for k in range(5):
        y = 470 - k * 50
        b.append(f'<path d="M160 {y} q40 -18 80 0 t80 0 t80 0 t80 0" fill="none" stroke="#ffffff" stroke-opacity="0.12" stroke-width="2"/>')
    # polysilicon chunks
    rr = random.Random(9)
    for k in range(14):
        cx, cy = 700 + rr.uniform(0, 420), 500 + rr.uniform(0, 70)
        n = rr.randint(5, 7)
        pts = []
        for t in range(n):
            a = 2 * math.pi * t / n + rr.uniform(-0.25, 0.25)
            rad_ = rr.uniform(18, 40)
            pts.append((cx + rad_ * math.cos(a), cy + rad_ * 0.7 * math.sin(a)))
        b.append(poly(pts, "url(#chunk)", 'stroke="#e9ecf4" stroke-opacity="0.5" stroke-width="1"'))
        b.append(poly([pts[0], pts[1], (cx, cy)], "#ffffff", 'opacity="0.18"'))
    b.append(text(700, 440, "99.9999999 %", 48, "#ffffff", 800, ls=0))
    b.append(text(704, 466, "HYPERPURE POLYSILICON · SOLAR + SEMICONDUCTOR", 13, "#ffd65c", 700))
    b.append(GRAIN)
    return svg("".join(b), d, "A bell-jar reactor with glowing U-shaped silicon rods, polysilicon chunks and a silicon crystal lattice")


# --------------------------------------------------------------------------------------------
# 7. First Solar: exploded thin-film layer stack with a magnifier showing a micrometre-thin absorber
def firstsolar():
    d = lin("bg", [(0, "#140b26"), (1, "#2a1650")], 0, 0, 1, 1) + lin("glass", [(0, "#d9e9ff", 0.55), (1, "#9fc0ff", 0.25)]) \
        + lin("cdte", [(0, "#1a1a1f"), (1, "#3b3a46")]) + rad("lens", [(0, "#ffffff", 0.14), (1, "#ffffff", 0.02)]) + grain()
    b = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>', stars(40, 7, 200, 0.4)]
    # exploded isometric layers
    def slab(y, thick, top, side, label, sub, lx=640):
        x0, w, dx, dy = 110, 420, 120, -70
        out = [poly([(x0, y), (x0 + dx, y + dy), (x0 + dx + w, y + dy), (x0 + w, y)], top),
               poly([(x0, y), (x0 + w, y), (x0 + w, y + thick), (x0, y + thick)], side),
               poly([(x0 + w, y), (x0 + w + dx, y + dy), (x0 + w + dx, y + dy + thick), (x0 + w, y + thick)], side, 'opacity="0.7"')]
        out.append(f'<line x1="{x0 + w + dx + 8}" y1="{y + dy / 2:.0f}" x2="{lx - 10}" y2="{y + dy / 2:.0f}" stroke="#fff" stroke-opacity="0.3" stroke-dasharray="2 5"/>')
        out.append(text(lx, y + dy / 2 + 5, label, 15, "#fff", 700))
        out.append(text(lx, y + dy / 2 + 24, sub, 12, "#fff", 400, op=0.6, ls=0.02))
        return "".join(out)
    b.append(slab(200, 14, "url(#glass)", "#9fb7e6", "FRONT GLASS", "lets light in"))
    b.append(slab(270, 6, "#7fa7d9", "#5b7fb0", "TRANSPARENT CONDUCTOR", "collects current"))
    b.append(slab(330, 4, "url(#cdte)", "#111", "CdTe THIN FILM", "a few micrometres thick"))
    b.append(slab(395, 8, "#9aa0ae", "#6c7180", "BACK CONTACT", ""))
    b.append(slab(460, 14, "url(#glass)", "#9fb7e6", "BACK GLASS", ""))
    # magnifier over absorber
    cx, cy, R = 980, 360, 130
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#lens)" stroke="#ffd65c" stroke-width="5"/>')
    b.append(f'<line x1="{cx + R * 0.7:.0f}" y1="{cy + R * 0.7:.0f}" x2="{cx + R * 1.15:.0f}" y2="{cy + R * 1.15:.0f}" stroke="#ffd65c" stroke-width="14" stroke-linecap="round"/>')
    # inside: hair vs film
    b.append(f'<clipPath id="lc"><circle cx="{cx}" cy="{cy}" r="{R - 4}"/></clipPath>')
    b.append(f'<g clip-path="url(#lc)"><rect x="{cx - R}" y="{cy - 70}" width="{2 * R}" height="110" fill="#c9a36a" opacity="0.85"/>'
             f'<rect x="{cx - R}" y="{cy + 60}" width="{2 * R}" height="5" fill="#1a1a1f"/></g>')
    b.append(text(cx, cy - 10, "HUMAN HAIR", 13, "#2a1650", 800, "middle"))
    b.append(text(cx, cy + 92, "ABSORBER LAYER", 12, "#ffd65c", 700, "middle"))
    # US factory dots
    for k, (name) in enumerate(["OHIO", "ALABAMA", "LOUISIANA", "SOUTH CAROLINA"]):
        x = 640 + k * 132
        b.append(f'<circle cx="{x + 5}" cy="585" r="5" fill="#c4a3f5"/>')
        b.append(text(x + 16, 590, name, 12, "#fff", 600, op=0.75))
    b.append(text(110, 66, "THIN-FILM MODULES · NO POLYSILICON", 13, "#c4a3f5", 700))
    b.append(GRAIN)
    return svg("".join(b), d, "An exploded thin-film solar module with a magnifier comparing the absorber layer to a human hair")


# --------------------------------------------------------------------------------------------
# 8. Nextpower: time-lapse of single-axis trackers following the sun from morning to evening
def nextpower():
    d = lin("bg", [(0, "#0a1630"), (0.55, "#3b2a5c"), (1, "#f08a4b")]) + rad("s", [(0, "#fff6d0"), (0.5, "#ffd65c", 0.6), (1, "#ffd65c", 0)]) \
        + lin("pv", [(0, "#284c8f"), (1, "#0f2246")], 0, 0, 1, 1) + grain()
    b = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>', stars(50, 11, 200, 0.6)]
    cx, cy, R = 600, 470, 400
    b.append(f'<path d="M{cx - R} {cy} A{R} {R} 0 0 1 {cx + R} {cy}" fill="none" stroke="#ffffff" stroke-opacity="0.25" stroke-width="2" stroke-dasharray="4 8"/>')
    n = 7
    times = ["06:00", "08:00", "10:00", "12:00", "14:00", "16:00", "18:00"]
    b.append(f'<rect y="470" width="{W}" height="160" fill="#140c1f"/>')
    for k in range(n):
        th = math.pi - math.pi * (k + 0.5) / n
        sx, sy = cx + R * math.cos(th), cy - R * math.sin(th)
        warm = abs(k - 3) / 3
        col = "#ffb36b" if warm > 0.6 else "#ffd65c"
        b.append(f'<circle cx="{sx:.0f}" cy="{sy:.0f}" r="44" fill="url(#s)"/><circle cx="{sx:.0f}" cy="{sy:.0f}" r="14" fill="{col}"/>')
        # tracker under the arc, tilted to face the sun
        tx, ty = 90 + k * 170, 540
        tilt = max(-60, min(60, 90 - math.degrees(th)))  # trackers turn about ±60°
        b.append(f'<line x1="{tx}" y1="{ty}" x2="{tx}" y2="600" stroke="#8a8fa3" stroke-width="6"/>')
        b.append(f'<g transform="translate({tx} {ty}) rotate({tilt:.1f})"><rect x="-62" y="-6" width="124" height="12" rx="2" fill="url(#pv)" stroke="#9fc0ff" stroke-width="1"/>'
                 f'<circle r="5" fill="#cfd3de"/></g>')
        for q in (-30, 0, 30):
            ox, oy = q * math.sin(th), q * math.cos(th)
            b.append(f'<line x1="{tx + ox + 150 * math.cos(th):.0f}" y1="{ty + oy - 150 * math.sin(th):.0f}" x2="{tx + ox + 40 * math.cos(th):.0f}" y2="{ty + oy - 40 * math.sin(th):.0f}" stroke="#ffd65c" stroke-opacity="0.35" stroke-width="1.5" stroke-dasharray="2 6"/>')
        b.append(text(tx, 622, times[k], 13, "#fff", 600, "middle", op=0.7, ls=0.02))
    b.append(text(40, 44, "ONE ROW, ONE DAY: SINGLE-AXIS TRACKING", 14, "#ffffff", 700, op=0.85))
    b.append(GRAIN)
    return svg("".join(b), d, "A time-lapse of a single-axis solar tracker turning to follow the sun from 6 am to 6 pm")


# --------------------------------------------------------------------------------------------
# 9. Cypress Creek: aerial view of solar blocks and battery yards along a winding river
def cypress():
    d = lin("bg", [(0, "#2f4a2a"), (1, "#22381f")], 0, 0, 1, 1) + lin("river", [(0, "#3f8fd0"), (1, "#2a6aa8")], 0, 0, 1, 0) \
        + lin("pv", [(0, "#203f7a"), (1, "#122550")], 0, 0, 1, 1) + grain()
    b = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>']
    rr = random.Random(21)
    # farmland patches
    for i in range(0, W, 150):
        for j in range(0, H, 126):
            c = rr.choice(["#3a5a31", "#45663a", "#2c4626", "#5a6f3a", "#6b7a43"])
            b.append(f'<rect x="{i + 3}" y="{j + 3}" width="144" height="120" fill="{c}" opacity="0.55"/>')
    # river
    river = "M -20 120 C 200 160, 260 320, 420 330 S 640 220, 760 300 S 900 520, 1220 500"
    b.append(f'<path d="{river}" fill="none" stroke="#1d3d24" stroke-width="64" stroke-linecap="round" opacity="0.6"/>')
    b.append(f'<path d="{river}" fill="none" stroke="url(#river)" stroke-width="40" stroke-linecap="round"/>')
    b.append(f'<path d="{river}" fill="none" stroke="#bfe3ff" stroke-width="2" stroke-opacity="0.5" stroke-dasharray="10 18"/>')
    # solar blocks (top-down rows)
    def block(x, y, w, h):
        out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#2b2f22" opacity="0.5"/>']
        for r in range(0, h - 4, 9):
            out.append(f'<rect x="{x + 4}" y="{y + 4 + r}" width="{w - 8}" height="5" fill="url(#pv)"/>')
        return "".join(out)
    blocks = [(60, 230, 200, 150), (60, 400, 200, 180), (300, 400, 260, 170), (480, 40, 240, 150), (760, 40, 200, 200),
              (1000, 40, 170, 170), (600, 380, 180, 200), (820, 330, 140, 110)]
    for blk in blocks:
        b.append(block(*blk))
    # battery yard
    for k in range(4):
        for m in range(3):
            b.append(f'<rect x="{1000 + k * 42}" y="{230 + m * 22}" width="34" height="14" fill="#eef2f6"/><rect x="{1002 + k * 42}" y="{242 + m * 22}" width="8" height="2" fill="#3fd47a"/>')
    # substation + transmission line
    b.append('<rect x="1010" y="310" width="70" height="50" fill="none" stroke="#e6e6e6" stroke-width="2"/>'
             '<path d="M1018 320 h54 M1018 335 h54 M1018 350 h54" stroke="#e6e6e6" stroke-width="1.5"/>')
    b.append('<path d="M1080 335 L1200 320" stroke="#ffd65c" stroke-width="3" stroke-dasharray="1 10" stroke-linecap="round"/>')
    for x in (1110, 1150, 1190):
        b.append(f'<circle cx="{x}" cy="{335 - (x - 1080) / 8:.0f}" r="4" fill="#ffd65c"/>')
    # steel piles hint: a row of dots
    b.append(text(60, 610, "AERIAL CONCEPT · SOLAR BLOCKS · BATTERY YARD · SUBSTATION", 13, "#ffffff", 700, op=0.85))
    b.append(GRAIN)
    return svg("".join(b), d, "An aerial view of solar blocks and a battery yard along a winding river with a substation")


ART = {"longi": longi, "trinasolar": trina, "sungrow": sungrow, "sma": sma, "ox2": ox2, "wacker": wacker,
       "first-solar": firstsolar, "nextpower": nextpower, "cypress-creek-energy": cypress}
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn in ART.items():
        with open(os.path.join(OUT, f"{name}.svg"), "w") as f:
            f.write(fn())
    print("ok", len(ART))
