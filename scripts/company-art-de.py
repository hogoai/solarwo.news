#!/usr/bin/env python3
"""Original concept illustrations for nine German solar companies (1200x630 SVG). No logos, no third-party art."""
import math, random, os, sys
import importlib.util as _ilu
_here = os.path.dirname(os.path.abspath(__file__))
_base = os.path.join(_here, "company-art.py") if os.path.exists(os.path.join(_here, "company-art.py")) else os.path.join(_here, "make_art.py")
_spec = _ilu.spec_from_file_location("company_art_base", _base)
_m = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m)
W, H, svg, lin, rad, poly, text, stars, grain, GRAIN = _m.W, _m.H, _m.svg, _m.lin, _m.rad, _m.poly, _m.text, _m.stars, _m.grain, _m.GRAIN

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"


def grid_bg(step=40, op=0.05, col="#fff"):
    out = [f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="{col}" stroke-opacity="{op}"/>' for x in range(0, W, step)]
    out += [f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{col}" stroke-opacity="{op}"/>' for y in range(0, H, step)]
    return "".join(out)


# isometric helpers
def iso(x, y, z, ox=600, oy=360, s=1.0):
    return (ox + (x - y) * 0.866 * s, oy + (x + y) * 0.5 * s - z * s)


def iso_poly(pts3, fill, extra="", **k):
    return poly([iso(*p, **k) for p in pts3], fill, extra)


# ------------------------------------------------------------------------------------------
# 1. Valentin Software: 3D design view with sun path, shading and yield simulation
def valentin():
    d = lin("bg", [(0, "#0b1d3a"), (1, "#123a6b")], 0, 0, 1, 1) + lin("pv", [(0, "#2d5fb8"), (1, "#173a7a")], 0, 0, 1, 1) \
        + lin("heat", [(0, "#ffd65c"), (0.6, "#ff9a3c"), (1, "#e0482f")], 0, 0, 1, 0) + lin("heatv", [(0, "#e0482f"), (1, "#ffd65c")]) + rad("sun", [(0, "#fff3c4"), (0.4, "#ffd65c", 0.7), (1, "#ffd65c", 0)]) + grain()
    b = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>', grid_bg(30, 0.06, "#8fb0ff")]
    k = dict(ox=430, oy=262, s=1.15)
    # sun path arc + three suns
    b.append('<path d="M110 330 Q 470 -70 900 250" fill="none" stroke="#ffd65c" stroke-width="2" stroke-dasharray="5 9" opacity="0.7"/>')
    for (x, y, r) in [(170, 250, 16), (520, 70, 22), (830, 190, 16)]:
        b.append(f'<circle cx="{x}" cy="{y}" r="{r * 3}" fill="url(#sun)"/><circle cx="{x}" cy="{y}" r="{r}" fill="#ffe08a"/>')
    L, Wd, Hh, R = 220, 150, 100, 70
    st = 'stroke="#cfe0ff" stroke-width="1.5"'
    # hidden back slope as dashed outline
    b.append(iso_poly([(0, 0, Hh), (L, 0, Hh), (L, Wd / 2, Hh + R), (0, Wd / 2, Hh + R)], "none", 'stroke="#cfe0ff" stroke-opacity="0.35" stroke-dasharray="4 5"', **k))
    b.append(iso_poly([(0, Wd, 0), (L, Wd, 0), (L, Wd, Hh), (0, Wd, Hh)], "#ffffff", 'fill-opacity="0.07" ' + st, **k))
    b.append(iso_poly([(L, 0, 0), (L, Wd, 0), (L, Wd, Hh), (L, 0, Hh)], "#ffffff", 'fill-opacity="0.13" ' + st, **k))
    b.append(iso_poly([(L, 0, Hh), (L, Wd, Hh), (L, Wd / 2, Hh + R)], "#ffffff", 'fill-opacity="0.13" ' + st, **k))
    b.append(iso_poly([(0, Wd / 2, Hh + R), (L, Wd / 2, Hh + R), (L, Wd, Hh), (0, Wd, Hh)], "#ffffff", 'fill-opacity="0.09" ' + st, **k))
    # windows + door wireframe on the front wall
    for (x1, x2, z1, z2) in [(25, 65, 45, 80), (150, 195, 45, 80), (95, 125, 0, 65)]:
        b.append(iso_poly([(x1, Wd, z1), (x2, Wd, z1), (x2, Wd, z2), (x1, Wd, z2)], "none", 'stroke="#8fb0ff" stroke-width="1"', **k))
    def P(u, v):
        return (L * u, Wd / 2 + Wd / 2 * v, Hh + R - R * v)
    cols, rows = 7, 3
    for i in range(cols):
        for j in range(rows):
            u0, u1 = 0.05 + i * 0.13, 0.05 + i * 0.13 + 0.12
            v0, v1 = 0.1 + j * 0.28, 0.1 + j * 0.28 + 0.25
            shade = max(0.0, 1 - (i * 0.42 + j * 0.3))
            col = ["#ffd65c", "#ffb347", "#ff8a3d", "#e0482f"][min(3, int(shade * 4))] if shade > 0.05 else "url(#pv)"
            b.append(iso_poly([P(u0, v0), P(u1, v0), P(u1, v1), P(u0, v1)], col, 'stroke="#e6efff" stroke-width="0.8"', **k))
    # chimney near the ridge, left: casts the shade
    cx0, cy0 = 8, Wd / 2 + 4
    ch = [(cx0, cy0, Hh + R - 4), (cx0 + 22, cy0, Hh + R - 4), (cx0 + 22, cy0, Hh + R + 45), (cx0, cy0, Hh + R + 45)]
    b.append(iso_poly(ch, "#cfe0ff", 'fill-opacity="0.45" stroke="#cfe0ff"', **k))
    b.append(iso_poly([(cx0 + 22, cy0, Hh + R - 4), (cx0 + 22, cy0 - 18, Hh + R - 4), (cx0 + 22, cy0 - 18, Hh + R + 45), (cx0 + 22, cy0, Hh + R + 45)], "#cfe0ff", 'fill-opacity="0.25" stroke="#cfe0ff"', **k))
    # legend
    b.append(f'<rect x="60" y="430" width="16" height="70" rx="3" fill="url(#heatv)"/>')
    b.append(text(86, 442, "SHADING LOSS", 11, "#cfe0ff", 700) + text(86, 498, "FULL SUN", 11, "#cfe0ff", 700))
    # dimension line
    a, c = iso(0, Wd + 20, 0, **k), iso(L, Wd + 20, 0, **k)
    b.append(f'<line x1="{a[0]:.0f}" y1="{a[1]:.0f}" x2="{c[0]:.0f}" y2="{c[1]:.0f}" stroke="#8fb0ff" stroke-width="1.5"/>')
    b.append(text((a[0] + c[0]) / 2 - 10, (a[1] + c[1]) / 2 + 30, "12.4 m", 13, "#8fb0ff", 600, "middle"))
    # yield chart (12 months)
    x0, y0 = 870, 560
    vals = [30, 45, 75, 100, 120, 125, 128, 112, 85, 58, 32, 24]
    b.append(f'<rect x="{x0 - 20}" y="{y0 - 190}" width="330" height="220" rx="14" fill="#0b1d3a" fill-opacity="0.75" stroke="#2d5fb8"/>')
    for m, v in enumerate(vals):
        b.append(f'<rect x="{x0 + m * 24}" y="{y0 - v}" width="16" height="{v}" rx="3" fill="url(#heat)"/>')
    b.append(text(x0, y0 - 160, "SIMULATED YIELD · KWH PER MONTH", 12, "#cfe0ff", 700))
    b.append(text(x0, y0 + 22, "J  F  M  A  M  J  J  A  S  O  N  D", 11, "#cfe0ff", 600, op=0.6, ls=0.2))
    b.append(text(60, 590, "3D DESIGN · SHADING ANALYSIS · YIELD SIMULATION", 13, "#ffffff", 700, op=0.8))
    b.append(GRAIN)
    return svg("".join(b), d, "A 3D wireframe house with roof modules coloured by shading, a sun path and a monthly yield chart")


# ------------------------------------------------------------------------------------------
# 2. meteocontrol: a monitoring hub connected to many plants, with live production curves and an alarm
def meteocontrol():
    d = lin("bg", [(0, "#001020"), (1, "#05243f")], 0, 0, 1, 1) + rad("hub", [(0, "#0098da", 0.6), (1, "#0098da", 0)]) + grain()
    b = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>', grid_bg(40, 0.04)]
    cx, cy = 300, 320
    b.append(f'<circle cx="{cx}" cy="{cy}" r="160" fill="url(#hub)"/>')
    for r_ in (70, 110, 150):
        b.append(f'<circle cx="{cx}" cy="{cy}" r="{r_}" fill="none" stroke="#0098da" stroke-opacity="0.25" stroke-dasharray="3 7"/>')
    b.append(f'<rect x="{cx - 48}" y="{cy - 34}" width="96" height="68" rx="12" fill="#0b2f52" stroke="#5fd0ff" stroke-width="2"/>')
    for i in range(4):
        b.append(f'<circle cx="{cx - 28 + i * 18}" cy="{cy + 18}" r="3.5" fill="{["#3fd47a", "#3fd47a", "#ffd65c", "#3fd47a"][i]}"/>')
    b.append(f'<path d="M{cx - 30} {cy - 2} l14 -14 l12 10 l18 -18" fill="none" stroke="#5fd0ff" stroke-width="3" stroke-linecap="round"/>')
    # plants around the hub
    def plant(x, y, kind):
        out = []
        if kind == "field":
            for r_ in range(3):
                out.append(poly([(x - 28 + r_ * 4, y + r_ * 9), (x + 28, y - 6 + r_ * 9), (x + 28, y - 1 + r_ * 9), (x - 28 + r_ * 4, y + 5 + r_ * 9)], "#2d5fb8", 'stroke="#9fc0ff" stroke-width="0.6"'))
        elif kind == "roof":
            out.append(f'<rect x="{x - 22}" y="{y}" width="44" height="26" fill="#cfe0ff" fill-opacity="0.85"/>')
            out.append(poly([(x - 28, y), (x, y - 22), (x + 28, y)], "#2d5fb8", 'stroke="#9fc0ff"'))
        else:  # battery
            out.append(f'<rect x="{x - 26}" y="{y - 10}" width="52" height="28" rx="3" fill="#e9f2fb"/>')
            for v in range(4):
                out.append(f'<rect x="{x - 21 + v * 12}" y="{y - 5}" width="8" height="18" fill="#b7c9dc"/>')
        return "".join(out)
    kinds = ["field", "roof", "battery", "field", "roof", "field", "battery", "roof"]
    for n in range(8):
        a = -math.pi / 2 + n * 2 * math.pi / 8
        x, y = cx + 215 * math.cos(a), cy + 215 * math.sin(a) * 0.85
        alarm = n == 3
        b.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.0f}" y2="{y:.0f}" stroke="{"#ff5f6d" if alarm else "#5fd0ff"}" stroke-opacity="0.5" stroke-width="1.5" stroke-dasharray="2 6"/>')
        b.append(plant(x, y, kinds[n]))
        if alarm:
            b.append(f'<circle cx="{x + 30:.0f}" cy="{y - 24:.0f}" r="10" fill="#ff5f6d"/><text x="{x + 30:.0f}" y="{y - 19.5:.0f}" font-family="sans-serif" font-size="13" font-weight="800" fill="#fff" text-anchor="middle">!</text>')
    # live production curves
    px, py, pw, ph = 640, 120, 500, 330
    b.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="16" fill="#061a30" stroke="#0b4a7a"/>')
    for g in range(1, 5):
        b.append(f'<line x1="{px + 20}" y1="{py + g * ph / 5:.0f}" x2="{px + pw - 20}" y2="{py + g * ph / 5:.0f}" stroke="#fff" stroke-opacity="0.06"/>')
    rr = random.Random(4)
    for k_, (col, amp) in enumerate([("#5fd0ff", 0.9), ("#3fd47a", 0.75), ("#ffd65c", 0.6), ("#9fc0ff", 0.45)]):
        pts = []
        for i in range(0, 101):
            t = i / 100
            v = amp * math.exp(-((t - 0.5) ** 2) / 0.035)
            if k_ == 0 and 0.58 < t < 0.66:
                v *= 0.35  # dip = fault
            v *= 1 + rr.uniform(-0.03, 0.03)
            pts.append(f"{px + 30 + t * (pw - 60):.1f},{py + ph - 30 - v * (ph - 80):.1f}")
        b.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="2.5" stroke-linejoin="round"/>')
    b.append(f'<circle cx="{px + 30 + 0.62 * (pw - 60):.0f}" cy="{py + ph - 30 - 0.9 * 0.35 * (ph - 80) * 0.96:.0f}" r="8" fill="none" stroke="#ff5f6d" stroke-width="2.5"/>')
    b.append(text(px + 24, py + 34, "LIVE PRODUCTION · 4 PLANTS", 12, "#cfe0ff", 700))
    b.append(text(px + pw - 24, py + 34, "ALARM: STRING FAULT", 12, "#ff5f6d", 700, "end"))
    b.append(text(640, 520, "140", 64, "#ffffff", 800, ls=-0.01))
    b.append(text(644, 548, "COUNTRIES WHERE THE MONITORING CLOUD IS IN USE", 13, "#5fd0ff", 700))
    b.append(GRAIN)
    return svg("".join(b), d, "A monitoring hub connected to solar fields, rooftops and batteries, with live production curves and an alarm")


# ------------------------------------------------------------------------------------------
# 3. Reonic: installer workflow from enquiry to installation, assisted by AI agents
def reonic():
    d = lin("bg", [(0, "#1a1430"), (1, "#2c2060")], 0, 0, 1, 1) + lin("card", [(0, "#ffffff", 0.14), (1, "#ffffff", 0.05)]) + grain()
    b = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>', stars(30, 3, 630, 0.35)]
    steps = [("ENQUIRY", "chat"), ("SITE SURVEY", "house"), ("DESIGN", "roof"), ("QUOTE", "doc"), ("INSTALL", "tool")]
    y = 300
    xs = [130 + i * 235 for i in range(5)]
    # flowing connector
    b.append(f'<path d="M{xs[0]} {y} ' + " ".join(f"Q {(xs[i] + xs[i + 1]) / 2} {y - 70 if i % 2 == 0 else y + 70} {xs[i + 1]} {y}" for i in range(4)) + '" fill="none" stroke="#a78bfa" stroke-width="3" stroke-dasharray="1 10" stroke-linecap="round"/>')
    def icon(kind, x, y):
        if kind == "chat":
            return f'<rect x="{x - 26}" y="{y - 20}" width="52" height="34" rx="10" fill="#a78bfa"/><polygon points="{x - 10},{y + 14} {x - 18},{y + 26} {x + 2},{y + 14}" fill="#a78bfa"/><circle cx="{x - 12}" cy="{y - 3}" r="3.5" fill="#fff"/><circle cx="{x}" cy="{y - 3}" r="3.5" fill="#fff"/><circle cx="{x + 12}" cy="{y - 3}" r="3.5" fill="#fff"/>'
        if kind == "house":
            return f'<polygon points="{x - 28},{y} {x},{y - 26} {x + 28},{y}" fill="#ffd65c"/><rect x="{x - 20}" y="{y}" width="40" height="26" fill="#fff"/><circle cx="{x + 18}" cy="{y + 18}" r="10" fill="none" stroke="#a78bfa" stroke-width="3"/><line x1="{x + 25}" y1="{y + 25}" x2="{x + 32}" y2="{y + 32}" stroke="#a78bfa" stroke-width="3"/>'
        if kind == "roof":
            cells = "".join(f'<rect x="{x - 24 + i * 12}" y="{y - 14 + j * 12}" width="10" height="10" fill="#2d5fb8" stroke="#cfe0ff" stroke-width="0.6"/>' for i in range(4) for j in range(3))
            return f'<polygon points="{x - 32},{y + 26} {x - 28},{y - 20} {x + 28},{y - 20} {x + 32},{y + 26}" fill="#fff" fill-opacity="0.2"/>' + cells
        if kind == "doc":
            return f'<rect x="{x - 20}" y="{y - 28}" width="40" height="52" rx="4" fill="#fff"/>' + "".join(f'<line x1="{x - 12}" y1="{y - 16 + i * 9}" x2="{x + 12}" y2="{y - 16 + i * 9}" stroke="#c4b5fd" stroke-width="3"/>' for i in range(3)) + f'<text x="{x}" y="{y + 18}" font-family="sans-serif" font-size="16" font-weight="800" fill="#2c2060" text-anchor="middle">€</text>'
        return f'<path d="M{x - 22} {y + 22} L{x + 6} {y - 6}" stroke="#fff" stroke-width="8" stroke-linecap="round"/><circle cx="{x + 12}" cy="{y - 12}" r="14" fill="none" stroke="#fff" stroke-width="6"/><rect x="{x + 8}" y="{y - 32}" width="8" height="14" fill="#2c2060"/>'
    for i, ((label, kind), x) in enumerate(zip(steps, xs)):
        b.append(f'<rect x="{x - 80}" y="{y - 70}" width="160" height="150" rx="22" fill="url(#card)" stroke="#a78bfa" stroke-opacity="0.6"/>')
        b.append(icon(kind, x, y - 8))
        b.append(text(x, y + 58, label, 13, "#ffffff", 700, "middle"))
        b.append(f'<circle cx="{x - 62}" cy="{y - 52}" r="12" fill="#a78bfa"/>' + text(x - 62, y - 47.5, str(i + 1), 12, "#1a1430", 800, "middle", ls=0))
    # AI agents: sparkles above, connected to cards
    for i, x in enumerate([245, 600, 955]):
        sy = 130
        b.append(f'<path d="M{x} {sy - 22} L{x + 6} {sy - 6} L{x + 22} {sy} L{x + 6} {sy + 6} L{x} {sy + 22} L{x - 6} {sy + 6} L{x - 22} {sy} L{x - 6} {sy - 6} Z" fill="#ffd65c"/>')
        for xx in (xs[i * 2 if i < 2 else 3], xs[min(4, i * 2 + 1)]):
            b.append(f'<line x1="{x}" y1="{sy + 24}" x2="{xx}" y2="{y - 74}" stroke="#ffd65c" stroke-opacity="0.35" stroke-dasharray="2 6"/>')
    b.append(text(600, 72, "AI AGENTS", 13, "#ffd65c", 800, "middle"))
    b.append(text(60, 470, "SOLAR · BATTERY · HEAT PUMP · WALLBOX", 15, "#ffffff", 800, op=0.9))
    b.append(text(60, 494, "one workflow for the installer, from first enquiry to handover", 13, "#ffffff", 400, op=0.6, ls=0.02))
    # small house energy system at bottom right
    hx, hy = 960, 520
    b.append(f'<rect x="{hx - 60}" y="{hy - 40}" width="120" height="70" fill="#ffffff" fill-opacity="0.9"/><polygon points="{hx - 74},{hy - 40} {hx},{hy - 96} {hx + 74},{hy - 40}" fill="#2d5fb8" stroke="#cfe0ff"/>')
    b.append(f'<rect x="{hx + 76}" y="{hy - 4}" width="44" height="34" rx="4" fill="#e8e4ff"/><circle cx="{hx + 98}" cy="{hy + 13}" r="11" fill="none" stroke="#7c6cd6" stroke-width="3"/>')
    b.append(f'<rect x="{hx - 52}" y="{hy - 26}" width="20" height="40" rx="3" fill="#3fd47a"/><rect x="{hx + 34}" y="{hy - 24}" width="16" height="26" rx="3" fill="#ffd65c"/>')
    b.append(GRAIN)
    return svg("".join(b), d, "Five workflow cards from enquiry to installation, linked by AI agents, with a home energy system")


# ------------------------------------------------------------------------------------------
# 4. Krannich Solar: global distribution arcs from southern Germany to 30+ locations, with pallets
def krannich():
    d = lin("bg", [(0, "#0d1420"), (1, "#1d2a3c")], 0, 0, 1, 1) + rad("glo", [(0, "#24364f"), (1, "#101a28")], 0.4, 0.35, 0.7) + grain()
    b = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>', stars(60, 8, 630, 0.4)]
    cx, cy, R = 430, 330, 250
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#glo)" stroke="#3b5272" stroke-width="2"/>')
    for k in range(-2, 3):
        ry = R * math.cos(math.radians(k * 30))
        y = cy + R * math.sin(math.radians(k * 30))
        b.append(f'<ellipse cx="{cx}" cy="{y:.0f}" rx="{ry:.0f}" ry="{ry * 0.12:.0f}" fill="none" stroke="#3b5272" stroke-opacity="0.7"/>')
    for k in range(-3, 4):
        b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{abs(R * math.sin(math.radians(k * 25))):.0f}" ry="{R}" fill="none" stroke="#3b5272" stroke-opacity="0.7"/>')
    hub = (cx + 10, cy - 120)
    b.append(f'<circle cx="{hub[0]}" cy="{hub[1]}" r="16" fill="#ffcc00" opacity="0.3"/><circle cx="{hub[0]}" cy="{hub[1]}" r="7" fill="#ffcc00"/>')
    rr = random.Random(12)
    pts = [(cx - 200, cy - 60), (cx - 150, cy + 40), (cx - 60, cy - 160), (cx + 120, cy - 150), (cx + 180, cy - 40), (cx + 90, cy + 90),
           (cx - 30, cy + 170), (cx + 210, cy + 60), (cx - 220, cy + 120), (cx + 40, cy - 40), (cx - 110, cy - 110), (cx + 150, cy + 170)]
    for (x, y) in pts:
        mx, my = (hub[0] + x) / 2, min(hub[1], y) - 70 - rr.uniform(0, 40)
        b.append(f'<path d="M{hub[0]} {hub[1]} Q {mx:.0f} {my:.0f} {x} {y}" fill="none" stroke="#ffcc00" stroke-width="2" stroke-opacity="0.8"/>')
        b.append(f'<circle cx="{x}" cy="{y}" r="5" fill="#ffffff"/>')
    b.append(f'<rect x="{hub[0] - 72}" y="{hub[1] - 62}" width="144" height="26" rx="13" fill="#0d1420" stroke="#ffcc00"/>')
    b.append(text(hub[0], hub[1] - 44, "WEIL DER STADT", 12, "#ffcc00", 800, "middle"))
    # pallets of goods on the right
    def pallet(x, y, kind):
        out = [f'<rect x="{x}" y="{y + 70}" width="120" height="10" fill="#8a6b45"/><rect x="{x + 8}" y="{y + 80}" width="14" height="8" fill="#6d5333"/><rect x="{x + 53}" y="{y + 80}" width="14" height="8" fill="#6d5333"/><rect x="{x + 98}" y="{y + 80}" width="14" height="8" fill="#6d5333"/>']
        if kind == "modules":
            for i in range(7):
                out.append(f'<rect x="{x + 4}" y="{y + 62 - i * 9}" width="112" height="7" fill="#1f3c74" stroke="#9fb7e6" stroke-width="0.8"/>')
        elif kind == "inverters":
            for i in range(2):
                for j in range(3):
                    out.append(f'<rect x="{x + 6 + j * 38}" y="{y + 36 - i * 34}" width="32" height="32" rx="3" fill="#e9eef5" stroke="#9aa6b8"/><circle cx="{x + 22 + j * 38}" cy="{y + 52 - i * 34}" r="4" fill="#3fd47a"/>')
        else:
            for j in range(3):
                out.append(f'<rect x="{x + 6 + j * 38}" y="{y + 4}" width="32" height="64" rx="4" fill="#f4f1ec" stroke="#b9b2a8"/><rect x="{x + 12 + j * 38}" y="{y + 54}" width="20" height="4" fill="#ffcc00"/>')
        return "".join(out)
    b.append(pallet(760, 160, "modules"))
    b.append(pallet(920, 160, "inverters"))
    b.append(pallet(840, 330, "storage"))
    b.append(text(760, 470, "30+ LOCATIONS", 44, "#ffffff", 800, ls=-0.01))
    b.append(text(762, 498, "MODULES · INVERTERS · STORAGE · MOUNTING", 13, "#ffcc00", 700))
    b.append(text(762, 520, "for installers and EPCs in 27 countries", 13, "#ffffff", 400, op=0.6, ls=0.02))
    b.append(GRAIN)
    return svg("".join(b), d, "A globe with delivery arcs from southern Germany to locations worldwide, beside pallets of modules, inverters and batteries")


# ------------------------------------------------------------------------------------------
# 5. Memodo: storage-specialist warehouse with racks of battery units and a delivery van
def memodo():
    d = lin("bg", [(0, "#06222e"), (1, "#0b3d50")], 0, 0, 1, 1) + lin("floor", [(0, "#0a2f3d"), (1, "#041820")]) + lin("bat", [(0, "#ffffff"), (1, "#d6e8ef")]) + grain()
    b = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>', f'<rect y="470" width="{W}" height="160" fill="url(#floor)"/>']
    # roof beams
    for x in range(0, W + 1, 150):
        b.append(f'<line x1="{x}" y1="0" x2="{x + 60}" y2="120" stroke="#0fd5ff" stroke-opacity="0.08" stroke-width="3"/>')
    # racks
    for r in range(3):
        rx = 70 + r * 270
        b.append(f'<rect x="{rx}" y="110" width="8" height="360" fill="#0fd5ff" fill-opacity="0.5"/><rect x="{rx + 222}" y="110" width="8" height="360" fill="#0fd5ff" fill-opacity="0.5"/>')
        for lvl in range(3):
            y = 200 + lvl * 120
            b.append(f'<rect x="{rx}" y="{y}" width="230" height="8" fill="#0091c0"/>')
            for u in range(4):
                bx = rx + 14 + u * 52
                h = 72 if (u + lvl + r) % 3 else 58
                b.append(f'<rect x="{bx}" y="{y - h}" width="44" height="{h}" rx="5" fill="url(#bat)"/>')
                b.append(f'<rect x="{bx + 8}" y="{y - h + 10}" width="28" height="4" rx="2" fill="#03b8e2"/>')
                b.append(f'<circle cx="{bx + 22}" cy="{y - 14}" r="3.5" fill="#3fd47a"/>')
    # delivery van
    vx, vy = 870, 470
    b.append(f'<rect x="{vx}" y="{vy - 120}" width="210" height="110" rx="12" fill="#ffffff"/><path d="M{vx + 210} {vy - 90} h60 l40 45 v35 h-100 Z" fill="#e6f6fb"/>')
    b.append(f'<rect x="{vx + 222}" y="{vy - 80}" width="40" height="30" rx="4" fill="#0b3d50"/>')
    b.append(f'<circle cx="{vx + 50}" cy="{vy - 6}" r="22" fill="#0a1a22"/><circle cx="{vx + 50}" cy="{vy - 6}" r="9" fill="#9aa6b8"/><circle cx="{vx + 260}" cy="{vy - 6}" r="22" fill="#0a1a22"/><circle cx="{vx + 260}" cy="{vy - 6}" r="9" fill="#9aa6b8"/>')
    b.append(f'<path d="M{vx + 92} {vy - 100} l-22 40 h20 l-12 34 l34 -46 h-20 l14 -28 Z" fill="#ffd65c"/>')
    b.append(f'<rect x="{vx + 120}" y="{vy - 96}" width="70" height="8" rx="4" fill="#03b8e2"/><rect x="{vx + 120}" y="{vy - 80}" width="50" height="8" rx="4" fill="#0fd5ff" fill-opacity="0.6"/>')
    b.append(text(70, 560, "STORAGE · PV · HEAT PUMPS · EV CHARGING", 15, "#ffffff", 800, op=0.9))
    b.append(text(70, 584, "wholesale for installers, shipped from stock", 13, "#ffffff", 400, op=0.6, ls=0.02))
    b.append(GRAIN)
    return svg("".join(b), d, "A warehouse with racks of home battery units and a delivery van with a lightning bolt")


# ------------------------------------------------------------------------------------------
# 6. IBC SOLAR: three mounting systems: pitched roof, flat roof and green roof
def ibc():
    d = lin("bg", [(0, "#f6efe8"), (1, "#efe2d6")], 0, 0, 1, 1) + lin("pv", [(0, "#22427d"), (1, "#0f2246")], 0, 0, 1, 1) + grain()
    b = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>']
    red = "#df4432"
    panels = [(40, "PITCHED ROOF"), (420, "FLAT ROOF"), (800, "GREEN ROOF")]
    for x0, label in panels:
        b.append(f'<rect x="{x0}" y="70" width="360" height="440" rx="24" fill="#ffffff" stroke="#e6d3c3"/>')
        b.append(text(x0 + 30, 115, label, 16, red, 800))
    # pitched roof cross-section: tiles, hooks, rail, module
    x0 = 40
    b.append(poly([(x0 + 30, 460), (x0 + 330, 230), (x0 + 330, 260), (x0 + 30, 490)], "#b85c3c"))
    for i in range(10):
        t = i / 10
        x, y = x0 + 30 + 300 * t, 460 - 230 * t
        b.append(f'<path d="M{x:.0f} {y:.0f} q15 -2 30 -23" fill="none" stroke="#8c3f26" stroke-width="2"/>')
    for t in (0.25, 0.7):
        x, y = x0 + 30 + 300 * t, 460 - 230 * t
        b.append(f'<path d="M{x:.0f} {y + 6:.0f} v-22 h18" fill="none" stroke="#9aa3b1" stroke-width="6" stroke-linecap="round"/>')
    b.append(poly([(x0 + 80, 398), (x0 + 300, 230), (x0 + 304, 236), (x0 + 84, 404)], "#9aa3b1"))
    b.append(poly([(x0 + 70, 392), (x0 + 310, 208), (x0 + 318, 220), (x0 + 78, 404)], "url(#pv)", 'stroke="#cfe0ff"'))
    b.append(text(x0 + 30, 140, "roof hooks + rails", 13, "#6b5a4e", 500, ls=0.02))
    # flat roof: aerodynamic triangles in rows, ballast
    x0 = 420
    b.append(f'<rect x="{x0 + 20}" y="430" width="320" height="16" fill="#c9c2b8"/>')
    for i in range(3):
        bx = x0 + 40 + i * 100
        b.append(poly([(bx, 430), (bx + 80, 430), (bx + 80, 380)], "#9aa3b1", 'fill-opacity="0.5"'))
        b.append(poly([(bx, 428), (bx + 84, 378), (bx + 88, 386), (bx + 4, 434)], "url(#pv)", 'stroke="#cfe0ff"'))
        b.append(f'<rect x="{bx + 10}" y="420" width="26" height="10" fill="#7b746c"/>')
    b.append(f'<path d="M{x0 + 30} 330 q60 -20 120 0 t120 0 t60 0" fill="none" stroke="#9fc0ff" stroke-width="2" stroke-dasharray="4 8"/>')
    b.append(text(x0 + 30, 140, "ballasted, aerodynamic, no drilling", 13, "#6b5a4e", 500, ls=0.02))
    # green roof: soil + plants under raised modules
    x0 = 800
    b.append(f'<rect x="{x0 + 20}" y="440" width="320" height="22" fill="#6d4c33"/><rect x="{x0 + 20}" y="428" width="320" height="14" fill="#5f8f3e"/>')
    rr = random.Random(5)
    for i in range(36):
        x = x0 + 26 + i * 9
        h = rr.uniform(10, 30)
        b.append(f'<path d="M{x} 430 q{rr.uniform(-6, 6):.0f} {-h / 2:.0f} {rr.uniform(-4, 4):.0f} {-h:.0f}" fill="none" stroke="#3f8a2e" stroke-width="3" stroke-linecap="round"/>')
    for i in range(2):
        bx = x0 + 50 + i * 150
        b.append(f'<line x1="{bx + 10}" y1="430" x2="{bx + 10}" y2="350" stroke="#9aa3b1" stroke-width="5"/><line x1="{bx + 110}" y1="430" x2="{bx + 110}" y2="320" stroke="#9aa3b1" stroke-width="5"/>')
        b.append(poly([(bx - 4, 356), (bx + 124, 318), (bx + 128, 328), (bx, 366)], "url(#pv)", 'stroke="#cfe0ff"'))
    for (fx, fy) in [(x0 + 70, 400), (x0 + 190, 405), (x0 + 270, 398)]:
        b.append("".join(f'<circle cx="{fx + 6 * math.cos(a):.0f}" cy="{fy + 6 * math.sin(a):.0f}" r="4" fill="#ffd65c"/>' for a in [k * math.pi / 2.5 for k in range(5)]) + f'<circle cx="{fx}" cy="{fy}" r="3" fill="{red}"/>')
    b.append(text(x0 + 30, 140, "modules above the planting", 13, "#6b5a4e", 500, ls=0.02))
    b.append(text(40, 568, "OWN MOUNTING SYSTEMS SINCE 2001 · WHOLESALE FOR INSTALLERS", 14, "#3b2f28", 800))
    b.append(GRAIN)
    return svg("".join(b), d, "Three cross-sections of solar mounting systems: a pitched roof with hooks and rails, a ballasted flat roof and a green roof")


# ------------------------------------------------------------------------------------------
# 7. Enpal: a home energy system: PV roof, battery, heat pump, wallbox and EV, with energy flows
def enpal():
    d = lin("bg", [(0, "#083357"), (1, "#0d4d80")], 0, 0, 1, 1) + rad("sun", [(0, "#fff3c4"), (0.4, "#ffc229", 0.8), (1, "#ffc229", 0)]) \
        + lin("pv", [(0, "#1d3d7a"), (1, "#0c1f45")], 0, 0, 1, 1) + grain()
    b = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>', '<circle cx="1040" cy="110" r="190" fill="url(#sun)"/><circle cx="1040" cy="110" r="44" fill="#ffd977"/>']
    b.append(f'<rect y="500" width="{W}" height="130" fill="#062a47"/>')
    # house
    hx, hy, hw, hh = 330, 500, 380, 200
    b.append(f'<rect x="{hx}" y="{hy - hh}" width="{hw}" height="{hh}" fill="#f4f1ea"/>')
    top = hy - hh - 130
    roof = [(hx - 30, hy - hh), (hx + 70, top), (hx + hw - 70, top), (hx + hw + 30, hy - hh)]
    b.append(poly(roof, "#2b3440"))
    rows, cols = 3, 7
    for j in range(rows):
        y0 = top + 14 + j * 38
        y1 = y0 + 32
        def xl(y):
            t = (y - top) / (hy - hh - top)
            return hx + 70 - 100 * t + 18
        def xr(y):
            t = (y - top) / (hy - hh - top)
            return hx + hw - 70 + 100 * t - 18
        for i in range(cols):
            fa, fb = i / cols, (i + 1) / cols
            pa = (xl(y0) + (xr(y0) - xl(y0)) * fa + 2, y0)
            pb = (xl(y0) + (xr(y0) - xl(y0)) * fb - 2, y0)
            pc = (xl(y1) + (xr(y1) - xl(y1)) * fb - 2, y1)
            pd = (xl(y1) + (xr(y1) - xl(y1)) * fa + 2, y1)
            b.append(poly([pa, pb, pc, pd], "url(#pv)", 'stroke="#cfe0ff" stroke-width="0.8"'))
    # windows/door
    b.append(f'<rect x="{hx + 40}" y="{hy - 150}" width="70" height="60" fill="#0d4d80" fill-opacity="0.35"/><rect x="{hx + 270}" y="{hy - 150}" width="70" height="60" fill="#0d4d80" fill-opacity="0.35"/><rect x="{hx + 160}" y="{hy - 110}" width="60" height="110" fill="#c9b79c"/>')
    # battery inside (shown on wall)
    b.append(f'<rect x="{hx + 120}" y="{hy - 180}" width="34" height="56" rx="5" fill="#ffffff" stroke="#9fb7e6"/><rect x="{hx + 126}" y="{hy - 150}" width="22" height="20" rx="2" fill="#3fd47a"/>')
    # heat pump unit
    b.append(f'<rect x="{hx + hw + 30}" y="{hy - 80}" width="110" height="80" rx="8" fill="#e9eef5"/><circle cx="{hx + hw + 72}" cy="{hy - 40}" r="28" fill="none" stroke="#9aa6b8" stroke-width="4"/>')
    for a in range(4):
        ang = math.radians(a * 90 + 20)
        b.append(f'<line x1="{hx + hw + 72}" y1="{hy - 40}" x2="{hx + hw + 72 + 22 * math.cos(ang):.0f}" y2="{hy - 40 + 22 * math.sin(ang):.0f}" stroke="#9aa6b8" stroke-width="3"/>')
    # wallbox + car
    wx = hx - 160
    b.append(f'<rect x="{wx + 100}" y="{hy - 120}" width="26" height="40" rx="5" fill="#ffffff"/><circle cx="{wx + 113}" cy="{hy - 106}" r="5" fill="#ffc229"/>')
    b.append(f'<path d="M{wx - 90} {hy - 20} q0 -40 40 -46 l40 -30 h70 l40 30 q30 4 30 46 Z" fill="#dfe8f3"/><circle cx="{wx - 40}" cy="{hy - 14}" r="18" fill="#0a1a2b"/><circle cx="{wx + 70}" cy="{hy - 14}" r="18" fill="#0a1a2b"/>')
    b.append(f'<path d="M{wx + 113} {hy - 80} C {wx + 113} {hy - 40}, {wx + 60} {hy - 70}, {wx + 50} {hy - 56}" fill="none" stroke="#ffffff" stroke-width="3"/>')
    # energy flows
    flows = [(f"M{hx + hw / 2 - 40} {hy - hh - 50} C {hx + hw / 2 + 20} {hy - 200}, {hx + 180} {hy - 220}, {hx + 137} {hy - 182}"),
             (f"M{hx + hw - 40} {hy - hh - 30} C {hx + hw + 60} {hy - 220}, {hx + hw + 90} {hy - 140}, {hx + hw + 85} {hy - 82}"),
             (f"M{hx + 120} {hy - 150} C {hx - 20} {hy - 180}, {wx + 160} {hy - 160}, {wx + 126} {hy - 100}")]
    for fpath in flows:
        b.append(f'<path d="{fpath}" fill="none" stroke="#ffc229" stroke-width="4" stroke-dasharray="2 12" stroke-linecap="round"/>')
    b.append(text(60, 70, "SOLAR · BATTERY · HEAT PUMP · WALLBOX — ONE SYSTEM", 14, "#ffffff", 800, op=0.9))
    b.append(text(60, 590, "home electrification, installed and managed as a package", 13, "#ffffff", 400, op=0.65, ls=0.02))
    b.append(GRAIN)
    return svg("".join(b), d, "A house with a solar roof, wall battery, heat pump, wallbox and electric car connected by energy flows")


# ------------------------------------------------------------------------------------------
# 8. 1KOMMA5°: many homes pooled into a virtual power plant, drawn as a heartbeat that becomes a price curve
def komma5():
    d = lin("bg", [(0, "#1c0630"), (1, "#3d0c63")], 0, 0, 1, 1) + lin("beat", [(0, "#ff9ad5"), (0.5, "#ffffff"), (1, "#ffd65c")], 0, 0, 1, 0) + grain()
    b = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>', stars(40, 15, 630, 0.3)]
    homes = []
    rr = random.Random(7)
    for row in range(3):
        for col in range(11):
            x = 70 + col * 106 + (53 if row % 2 else 0)
            y = 90 + row * 70 if row < 3 else 0
            if x > 1150:
                continue
            homes.append((x, y))
    for (x, y) in homes:
        b.append(f'<polygon points="{x - 18},{y} {x},{y - 16} {x + 18},{y}" fill="#c48ae6"/><rect x="{x - 13}" y="{y}" width="26" height="18" fill="#ffffff" fill-opacity="0.9"/>')
        b.append(f'<circle cx="{x + 16}" cy="{y + 16}" r="4" fill="{rr.choice(["#3fd47a", "#ffd65c", "#3fd47a"])}"/>')
        b.append(f'<line x1="{x}" y1="{y + 20}" x2="{x + (600 - x) * 0.25:.0f}" y2="{y + 20 + (360 - y) * 0.6:.0f}" stroke="#c48ae6" stroke-opacity="0.18"/>')
    # heartbeat that turns into a price curve
    pts = []
    for x in range(40, 640, 4):
        t = (x - 40) % 150
        v = 0
        if 60 < t < 70: v = -20
        elif 70 <= t < 78: v = 70
        elif 78 <= t < 88: v = -40
        elif 88 <= t < 96: v = 10
        pts.append(f"{x},{400 - v}")
    for x in range(640, 1170, 4):
        v = 45 * math.sin((x - 640) / 60) + 25 * math.sin((x - 640) / 23)
        pts.append(f"{x},{400 - v:.1f}")
    b.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="url(#beat)" stroke-width="4" stroke-linejoin="round"/>')
    b.append(f'<line x1="640" y1="300" x2="640" y2="500" stroke="#ffffff" stroke-opacity="0.25" stroke-dasharray="3 6"/>')
    b.append(text(60, 470, "HEARTBEAT", 13, "#ff9ad5", 800))
    b.append(text(660, 470, "ELECTRICITY PRICE", 13, "#ffd65c", 800))
    # charge when cheap markers
    for x, lab in [(720, "charge"), (905, "discharge")]:
        b.append(f'<circle cx="{x}" cy="{400 - (45 * math.sin((x - 640) / 60) + 25 * math.sin((x - 640) / 23)):.0f}" r="9" fill="none" stroke="#ffffff" stroke-width="2.5"/>')
    b.append(text(60, 560, "1 GW+", 56, "#ffffff", 800, ls=-0.01))
    b.append(text(250, 548, "OF HOME BATTERIES, HEAT PUMPS AND EV CHARGERS", 13, "#c48ae6", 800))
    b.append(text(250, 568, "steered together as a virtual power plant", 13, "#ffffff", 400, op=0.65, ls=0.02))
    b.append(GRAIN)
    return svg("".join(b), d, "Rows of homes pooled into a virtual power plant, drawn as a heartbeat line that turns into an electricity price curve")


# ------------------------------------------------------------------------------------------
# 9. Enviria: aerial view of a logistics park with large rooftop solar arrays and a power flow to the business
def enviria():
    d = lin("bg", [(0, "#0e3a3d"), (1, "#0a2a2c")], 0, 0, 1, 1) + lin("pv", [(0, "#1f3f7a"), (1, "#122a57")], 0, 0, 1, 1) + grain()
    b = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>']
    # roads
    b.append(f'<rect x="0" y="300" width="{W}" height="40" fill="#2b3a3b"/><rect x="560" y="0" width="40" height="{H}" fill="#2b3a3b"/>')
    b.append(''.join(f'<rect x="{x}" y="318" width="24" height="4" fill="#d9d2b0"/>' for x in range(10, W, 60)))
    # warehouses with PV
    def warehouse(x, y, w, h, fill_ratio=0.86):
        out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#c9cfd1"/>', f'<rect x="{x}" y="{y + h}" width="{w}" height="10" fill="#7d8a8c"/>']
        m = 12
        rows = int((h - 2 * m) / 14)
        for r in range(rows):
            out.append(f'<rect x="{x + m}" y="{y + m + r * 14}" width="{(w - 2 * m) * fill_ratio:.0f}" height="10" fill="url(#pv)"/>')
        for k in range(int(w / 40)):
            out.append(f'<rect x="{x + 10 + k * 40}" y="{y + h + 10}" width="26" height="12" fill="#3f4b4d"/>')
        return "".join(out)
    b.append(warehouse(40, 40, 480, 220))
    b.append(warehouse(640, 40, 520, 220, 0.9))
    b.append(warehouse(40, 380, 480, 180, 0.8))
    # factory / business on the right bottom with load
    b.append('<rect x="640" y="380" width="300" height="180" fill="#d7dcdc"/><rect x="660" y="400" width="80" height="60" fill="#ffd65c" fill-opacity="0.85"/><rect x="760" y="400" width="80" height="60" fill="#ffd65c" fill-opacity="0.85"/><rect x="860" y="400" width="60" height="140" fill="#9aa6a8"/>')
    # battery + chargers
    for k in range(3):
        b.append(f'<rect x="{980 + k * 50}" y="420" width="40" height="60" rx="4" fill="#eef3f6"/><rect x="{986 + k * 50}" y="468" width="16" height="4" fill="#3fd47a"/>')
    for k in range(4):
        b.append(f'<rect x="{985 + k * 40}" y="520" width="12" height="26" rx="3" fill="#ffffff"/><circle cx="{991 + k * 40}" cy="{528}" r="3" fill="#008b95"/>')
    # trucks
    for (x, y) in [(120, 278), (330, 278), (760, 278)]:
        b.append(f'<rect x="{x}" y="{y}" width="70" height="18" fill="#ffffff"/><rect x="{x + 70}" y="{y + 3}" width="18" height="15" fill="#008b95"/>')
    # power flows from roofs to business
    for (sx, sy) in [(280, 150), (900, 150), (280, 470)]:
        b.append(f'<path d="M{sx} {sy} C {sx} {sy + 120}, 700 {sy + 60 if sy < 300 else sy - 60}, 760 430" fill="none" stroke="#ffd65c" stroke-width="3" stroke-dasharray="2 10" stroke-linecap="round"/>')
    b.append('<rect x="40" y="585" width="620" height="34" rx="17" fill="#008b95"/>')
    b.append(text(60, 608, "C&amp;I ROOFTOP SOLAR · ROOF RENTAL · ON-SITE POWER SUPPLY", 13, "#ffffff", 800))
    b.append(GRAIN)
    return svg("".join(b), d, "An aerial view of logistics buildings with large rooftop solar arrays supplying a business with batteries and EV chargers")


ART = {"valentin-software": valentin, "meteocontrol": meteocontrol, "reonic": reonic, "krannich-solar": krannich, "memodo": memodo,
       "ibc-solar": ibc, "enpal": enpal, "1komma5": komma5, "enviria": enviria}
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn in ART.items():
        with open(os.path.join(OUT, f"{name}.svg"), "w") as f:
            f.write(fn())
    print("ok", len(ART))
