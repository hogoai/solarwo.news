#!/usr/bin/env python3
"""Own cover illustrations for Weekly #2 (8-12 June 2026) and the reports added for it.
Styles: split-flap board, two-colour risograph print, low-poly origami, vintage broadsheet.

Usage: python3 scripts/news-art-weekly-02.py public/images/news
"""
import importlib.util, math, os, random, sys

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("june_art", os.path.join(_here, "news-art-2026-06.py"))
_m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_m)
W, H, t, P, poly, svg, lg, rg, star, SHADOW = _m.W, _m.H, _m.t, _m.P, _m.poly, _m.svg, _m.lg, _m.rg, _m.star, _m.SHADOW
MONO = "'DejaVu Sans Mono', 'Courier New', monospace"


# ---------------------------------------------------------------------------------------------
# 1 Solar beats coal: split-flap departure board
def flapboard():
    d = lg("bg", [(0, "#16181d"), (1, "#0b0c0f")]) + lg("flap", [(0, "#2a2d34"), (.5, "#22252b"), (.5, "#1a1c21"), (1, "#202329")]) + SHADOW
    b = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>']
    # board frame
    b.append('<rect x="60" y="70" width="1080" height="490" rx="14" fill="#0f1013" stroke="#3a3d44" stroke-width="3" filter="url(#sh)"/>')
    b.append(t(90, 112, "US ELECTRICITY · MAY 2026 · SHARE OF GENERATION", 15, "#f5c542", 800, ls=2.5))
    b.append(t(1110, 112, "SOURCE: EMBER / EIA", 12, "#8a8f99", 700, "end", 2))
    rows = [("1", "GAS", "", "#9aa3af"), ("2", "NUCLEAR", "", "#9aa3af"), ("3", "SOLAR", "12.8%", "#f5c542"), ("4", "COAL", "12.2%", "#c7ccd4")]

    def flaps(x, y, text, n, col, size=34, w=40):
        out = []
        for i in range(n):
            ch = text[i] if i < len(text) else " "
            xx = x + i * (w + 4)
            out.append(f'<rect x="{xx}" y="{y}" width="{w}" height="56" rx="4" fill="url(#flap)"/>')
            out.append(f'<line x1="{xx}" y1="{y + 28}" x2="{xx + w}" y2="{y + 28}" stroke="#000" stroke-width="2"/>')
            out.append(f'<text x="{xx + w / 2}" y="{y + 41}" font-family="{MONO}" font-size="{size}" font-weight="700" fill="{col}" text-anchor="middle">{ch}</text>')
        return "".join(out)
    for i, (rank, name, share, col) in enumerate(rows):
        y = 140 + i * 78
        hi = name in ("SOLAR",)
        if hi:
            b.append(f'<rect x="76" y="{y - 8}" width="1048" height="72" rx="8" fill="#f5c542" fill-opacity=".08" stroke="#f5c542" stroke-opacity=".5"/>')
        b.append(flaps(90, y, rank, 1, col))
        b.append(flaps(150, y, name, 8, col))
        b.append(flaps(560, y, share if share else "··", 5, col))
        status = {"SOLAR": "UP  ▲", "COAL": "DOWN▼"}.get(name, "")
        if status:
            b.append(flaps(820, y, status, 5, "#4ade80" if name == "SOLAR" else "#f87171"))
    # sun and coal icons
    b.append('<circle cx="1090" cy="300" r="22" fill="#f5c542"/>' + "".join(f'<line x1="{1090 + 30 * math.cos(a):.0f}" y1="{300 + 30 * math.sin(a):.0f}" x2="{1090 + 40 * math.cos(a):.0f}" y2="{300 + 40 * math.sin(a):.0f}" stroke="#f5c542" stroke-width="4" stroke-linecap="round"/>' for a in [k * math.pi / 4 for k in range(8)]))
    b.append(poly([(1070, 395), (1092, 380), (1112, 392), (1108, 412), (1080, 416)], "#3a3d44", 'stroke="#6b7280"'))
    b.append(t(600, 600, "FIRST MONTH ON RECORD: SOLAR ABOVE COAL · RECORD 45.5 TWh FROM SOLAR", 13, "#c7ccd4", 700, "middle", 2))
    return svg("".join(b), d, "Illustration: a split-flap departure board ranking US power sources for May 2026, with solar at 12.8 percent placed above coal at 12.2 percent, plus a sun and a lump of coal")


# ---------------------------------------------------------------------------------------------
# 2 China overcapacity: two-colour risograph print
def riso():
    pink, blue, paper = "#ff4f6d", "#2b59c3", "#f4efe4"
    d = (f'<pattern id="dotP" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(15)"><circle cx="4.5" cy="4.5" r="2.6" fill="{pink}"/></pattern>'
         f'<pattern id="dotB" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><circle cx="4" cy="4" r="2.2" fill="{blue}"/></pattern>'
         f'<pattern id="dotBs" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><circle cx="3.5" cy="3.5" r="1.1" fill="{blue}"/></pattern>'
         '<filter id="mis"><feOffset dx="3" dy="2"/></filter>'
         '<filter id="paperg"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="2"/><feColorMatrix values="0 0 0 0 .4  0 0 0 0 .35  0 0 0 0 .3  0 0 0 .12 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>')
    b = [f'<rect width="{W}" height="{H}" fill="{paper}"/>']
    mult = 'style="mix-blend-mode:multiply"'
    # big sun/moon circle in pink halftone
    b.append(f'<circle cx="1030" cy="130" r="105" fill="url(#dotP)" {mult}/>')
    # factory silhouette in blue halftone
    fac = "M60 470 V300 l90 -50 v50 l90 -50 v50 l90 -50 v50 l90 -50 V470 Z"
    b.append(f'<path d="{fac}" fill="url(#dotB)" {mult}/>')
    for x in (100, 190, 280):
        b.append(f'<rect x="{x}" y="150" width="30" height="130" fill="url(#dotB)" {mult}/>')
        b.append(f'<rect x="{x}" y="150" width="30" height="12" fill="{pink}" {mult}/>')
    b.append(t(190, 135, "IDLE", 26, pink, 900, "middle", 6))
    # stacks of inventory (pallets) - pink + blue overprint
    for k in range(4):
        x = 470 + k * 90
        hgt = 90 + k * 45
        b.append(f'<rect x="{x}" y="{470 - hgt}" width="70" height="{hgt}" fill="url(#dotBs)" {mult}/>')
        for r in range(int(hgt // 22)):
            b.append(f'<line x1="{x}" y1="{470 - r * 22}" x2="{x + 70}" y2="{470 - r * 22}" stroke="{blue}" stroke-width="2" {mult}/>')
        b.append(f'<rect x="{x + 3}" y="{470 - hgt + 3}" width="70" height="{hgt}" fill="none" stroke="{pink}" stroke-width="3" {mult}/>')
    b.append(t(605, 260, "STOCK ↑ 10 MONTHS", 14, blue, 900, "middle", 2))
    # gauge
    gx, gy, R = 1010, 380, 115
    b.append(f'<path d="M{gx - R} {gy} A{R} {R} 0 0 1 {gx + R} {gy}" fill="none" stroke="{blue}" stroke-width="22" {mult}/>')
    a35 = math.pi * (1 - .355)
    b.append(f'<path d="M{gx - R} {gy} A{R} {R} 0 0 1 {gx + R * math.cos(a35):.1f} {gy - R * math.sin(a35):.1f}" fill="none" stroke="{pink}" stroke-width="22" {mult}/>')
    b.append(f'<line x1="{gx}" y1="{gy}" x2="{gx + (R - 30) * math.cos(a35):.1f}" y2="{gy - (R - 30) * math.sin(a35):.1f}" stroke="{blue}" stroke-width="6" stroke-linecap="round"/><circle cx="{gx}" cy="{gy}" r="10" fill="{pink}"/>')
    b.append(t(gx, gy + 50, "35%", 52, pink, 900, "middle") + t(gx, gy + 76, "POLYSILICON OPERATING RATE", 12, blue, 900, "middle", 2))
    # ground line + misregistered title
    b.append(f'<rect x="0" y="470" width="{W}" height="8" fill="{blue}" {mult}/>')
    for col, dx in ((pink, 3), (blue, 0)):
        b.append(f'<g transform="translate({dx} {dx * .6})" {mult}>' + t(60, 560, "TWO MORE LEAN YEARS?", 44, col, 900, ls=1) + '</g>')
    b.append(t(62, 594, "China's solar makers after SNEC 2026", 15, blue, 700))
    b.append(f'<rect width="{W}" height="{H}" fill="#000" filter="url(#paperg)"/>')
    return svg("".join(b), d, "Illustration in two-colour risograph style: idle factory chimneys, stacks of stored materials, and a gauge at 35 percent for the polysilicon operating rate, with the title Two more lean years")


# ---------------------------------------------------------------------------------------------
# 3 Masdar / Repsol: low-poly origami
def origami():
    teal, coral = "#1aa39a", "#f26b3a"
    d = lg("bg", [(0, "#f7f3ec"), (1, "#ebe3d6")], 1, 1) + SHADOW
    b = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>']
    rr = random.Random(13)

    def shade(hexc, f):
        r, g, bb = int(hexc[1:3], 16), int(hexc[3:5], 16), int(hexc[5:7], 16)
        return "#%02x%02x%02x" % tuple(max(0, min(255, int(v * f))) for v in (r, g, bb))

    def tri(a, bpt, c, base, f=None):
        f = f if f is not None else rr.uniform(.78, 1.12)
        return poly([a, bpt, c], shade(base, f), f'stroke="{shade(base, f * .92)}" stroke-width=".6"')
    # paper ground
    b.append(poly([(0, 520), (W, 470), (W, H), (0, H)], "#e2d8c6"))
    # wind turbine (teal side) - folded tower + blades
    tx, ty = 330, 500
    b.append(f'<g filter="url(#sh)">')
    b.append(tri((tx - 18, ty), (tx, ty), (tx - 4, ty - 300), teal, .9))
    b.append(tri((tx, ty), (tx + 18, ty), (tx - 4, ty - 300), teal, 1.1))
    hub = (tx - 4, ty - 300)
    for k in range(3):
        a = math.radians(-90 + k * 120 + 10)
        tip = (hub[0] + 190 * math.cos(a), hub[1] + 190 * math.sin(a))
        n = (-math.sin(a) * 22, math.cos(a) * 22)
        mid = (hub[0] + 60 * math.cos(a), hub[1] + 60 * math.sin(a))
        b.append(tri(hub, (mid[0] + n[0], mid[1] + n[1]), tip, teal, 1.15))
        b.append(tri(hub, (mid[0] - n[0] * .4, mid[1] - n[1] * .4), tip, teal, .85))
    b.append(f'<circle cx="{hub[0]}" cy="{hub[1]}" r="14" fill="{shade(teal, .7)}"/>')
    b.append('</g>')
    # solar panel (coral side) - folded sheet
    px, py = 640, 470
    b.append(f'<g filter="url(#sh)">')
    corners = [(px, py - 150), (px + 330, py - 200), (px + 380, py - 40), (px + 40, py)]
    cen = (px + 190, py - 100)
    for i in range(4):
        b.append(tri(corners[i], corners[(i + 1) % 4], cen, coral))
    for k in range(1, 4):
        a = (corners[0][0] + (corners[1][0] - corners[0][0]) * k / 4, corners[0][1] + (corners[1][1] - corners[0][1]) * k / 4)
        c = (corners[3][0] + (corners[2][0] - corners[3][0]) * k / 4, corners[3][1] + (corners[2][1] - corners[3][1]) * k / 4)
        b.append(f'<line x1="{a[0]:.0f}" y1="{a[1]:.0f}" x2="{c[0]:.0f}" y2="{c[1]:.0f}" stroke="#fff" stroke-opacity=".5" stroke-width="1.5"/>')
    b.append(tri((px + 170, py - 10), (px + 210, py - 20), (px + 200, py + 60), coral, .7))
    b.append('</g>')
    # diagonal fold line splitting the scene
    b.append(f'<line x1="560" y1="40" x2="520" y2="600" stroke="#8b7f6a" stroke-width="2" stroke-dasharray="10 8"/>')
    # stake ring
    cx, cy, r = 1010, 140, 72
    circ = 2 * math.pi * r
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{coral}" stroke-width="20"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{teal}" stroke-width="20" stroke-dasharray="{circ * .4999:.1f} {circ:.1f}" transform="rotate(-90 {cx} {cy})"/>')
    b.append(t(cx, cy + 6, "49.99%", 22, "#2b2b2b", 900, "middle"))
    b.append(t(cx, cy + 108, "stake sold", 13, "#2b2b2b", 700, "middle"))
    b.append(t(60, 560, "705 MW · SPAIN", 30, "#2b2b2b", 900))
    b.append(t(60, 588, "13 wind farms (402 MW) + 6 solar parks (303 MW)", 15, "#5b5346", 600))
    b.append(t(60, 610, "valued at €849 million", 15, "#5b5346", 600))
    return svg("".join(b), d, "Illustration in low-poly origami style: a folded paper wind turbine in teal and a folded solar panel in orange, separated by a fold line, with a ring showing a 49.99 percent stake")


# ---------------------------------------------------------------------------------------------
# 4 Weekly #2: vintage broadsheet front page
def broadsheet():
    ink, paper = "#1e1a16", "#efe6d2"
    d = rg("pap", [(0, "#f6efde"), (1, "#e2d5b8")], .5, .45, .8) + '<filter id="np"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="3" seed="9"/><feColorMatrix values="0 0 0 0 .3  0 0 0 0 .25  0 0 0 0 .18  0 0 0 .16 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>' + SHADOW
    b = [f'<rect width="{W}" height="{H}" fill="#2a2622"/>']
    b.append(f'<g transform="rotate(-1.5 600 315)" filter="url(#sh)"><rect x="70" y="20" width="1060" height="640" fill="url(#pap)"/>')
    b.append(f'<rect x="70" y="20" width="1060" height="640" fill="#000" filter="url(#np)"/>')
    serif = "Georgia, 'DejaVu Serif', serif"
    b.append(f'<text x="600" y="98" font-family="{serif}" font-size="58" font-weight="700" fill="{ink}" text-anchor="middle" letter-spacing="2">The Solar Weekly</text>')
    b.append(f'<line x1="100" y1="114" x2="1100" y2="114" stroke="{ink}" stroke-width="3"/><line x1="100" y1="120" x2="1100" y2="120" stroke="{ink}" stroke-width="1"/>')
    b.append(t(100, 138, "No. 2", 13, ink, 800, ls=2) + t(600, 138, "WEEK OF 8–12 JUNE 2026", 13, ink, 800, "middle", 3) + t(1100, 138, "SOLARWO", 13, ink, 800, "end", 2))
    b.append(f'<line x1="100" y1="148" x2="1100" y2="148" stroke="{ink}" stroke-width="1"/>')
    heads = [("COURT RESTORES", "SAFE HARBOUR"), ("SOLAR OUTSHINES", "COAL"), ("3.5 GWh UNDER", "DESERT STARS"), ("TWO LEAN YEARS", "FOR FACTORIES"), ("GULF MONEY FOR", "SPANISH WIND")]
    colw = 1000 / 5
    for i, (h1, h2) in enumerate(heads):
        x = 100 + i * colw
        if i:
            b.append(f'<line x1="{x}" y1="160" x2="{x}" y2="640" stroke="{ink}" stroke-width="1"/>')
        cx = x + colw / 2
        b.append(f'<text x="{cx}" y="186" font-family="{serif}" font-size="17" font-weight="700" fill="{ink}" text-anchor="middle">{h1}</text>')
        b.append(f'<text x="{cx}" y="208" font-family="{serif}" font-size="17" font-weight="700" fill="{ink}" text-anchor="middle">{h2}</text>')
        # engraved vignette box
        vx, vy, vw, vh = x + 16, 222, colw - 32, 150
        b.append(f'<rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" fill="none" stroke="{ink}" stroke-width="1.2"/>')
        for k in range(0, int(vh), 5):
            b.append(f'<line x1="{vx}" y1="{vy + k}" x2="{vx + vw}" y2="{vy + k}" stroke="{ink}" stroke-opacity=".08"/>')
        mx, my = vx + vw / 2, vy + vh / 2
        if i == 0:  # gavel
            b.append(f'<rect x="{mx - 40}" y="{my - 30}" width="56" height="26" rx="4" fill="{ink}" transform="rotate(-25 {mx} {my})"/><rect x="{mx - 6}" y="{my - 10}" width="70" height="8" fill="{ink}" transform="rotate(-25 {mx} {my})"/><rect x="{mx - 50}" y="{my + 40}" width="70" height="12" fill="{ink}"/>')
        elif i == 1:  # sun over a lump
            b.append(f'<circle cx="{mx}" cy="{my - 20}" r="24" fill="none" stroke="{ink}" stroke-width="3"/>' + "".join(f'<line x1="{mx + 30 * math.cos(a):.0f}" y1="{my - 20 + 30 * math.sin(a):.0f}" x2="{mx + 42 * math.cos(a):.0f}" y2="{my - 20 + 42 * math.sin(a):.0f}" stroke="{ink}" stroke-width="2.5"/>' for a in [k * math.pi / 6 for k in range(12)]))
            b.append(poly([(mx - 30, my + 56), (mx - 10, my + 38), (mx + 18, my + 44), (mx + 28, my + 60)], ink))
        elif i == 2:  # containers under stars
            for k in range(8):
                b.append(f'<circle cx="{vx + 12 + k * 20}" cy="{vy + 18 + (k % 3) * 9}" r="1.8" fill="{ink}"/>')
            for k in range(4):
                b.append(f'<rect x="{vx + 14 + k * 40}" y="{my + 20}" width="34" height="22" fill="none" stroke="{ink}" stroke-width="2"/><line x1="{vx + 22 + k * 40}" y1="{my + 20}" x2="{vx + 22 + k * 40}" y2="{my + 42}" stroke="{ink}"/>')
            b.append(f'<path d="M{vx} {my + 16} l30 -30 l25 18 l35 -40 l40 30 l30 -14 V{my + 16}" fill="none" stroke="{ink}" stroke-width="2"/>')
        elif i == 3:  # idle chimneys + gauge
            for k in range(3):
                b.append(f'<rect x="{mx - 50 + k * 30}" y="{my - 40}" width="14" height="70" fill="none" stroke="{ink}" stroke-width="2.5"/>')
            b.append(f'<rect x="{mx - 60}" y="{my + 30}" width="120" height="30" fill="none" stroke="{ink}" stroke-width="2.5"/>')
            b.append(f'<path d="M{mx + 30} {my - 10} a26 26 0 0 1 52 0" fill="none" stroke="{ink}" stroke-width="3"/><line x1="{mx + 56}" y1="{my - 10}" x2="{mx + 40}" y2="{my - 26}" stroke="{ink}" stroke-width="3"/>')
        else:  # turbine + panel
            b.append(f'<line x1="{mx - 30}" y1="{my + 60}" x2="{mx - 30}" y2="{my - 30}" stroke="{ink}" stroke-width="3"/>' + "".join(f'<line x1="{mx - 30}" y1="{my - 30}" x2="{mx - 30 + 40 * math.cos(math.radians(a)):.0f}" y2="{my - 30 + 40 * math.sin(math.radians(a)):.0f}" stroke="{ink}" stroke-width="3"/>' for a in (-80, 40, 160)))
            b.append(poly([(mx + 4, my + 50), (mx + 60, my + 50), (mx + 50, my + 20), (mx + 14, my + 20)], "none", f'stroke="{ink}" stroke-width="2.5"'))
        # fake body copy lines
        for k in range(12):
            w = colw - 40 - (k * 13 % 30)
            b.append(f'<line x1="{x + 20}" y1="{392 + k * 19}" x2="{x + 20 + w}" y2="{392 + k * 19}" stroke="{ink}" stroke-opacity=".45" stroke-width="5"/>')
    b.append('</g>')
    return svg("".join(b), d, "Illustration: a vintage broadsheet newspaper front page titled The Solar Weekly, Number 2, with five columns, each headed by a headline and an engraved picture for one of the week's stories")


ART = {
    "us-solar-overtakes-coal-may-2026-ember": flapboard,
    "china-solar-overcapacity-recovery-years-away-snec": riso,
    "masdar-repsol-705-mw-spain-portfolio-stake": origami,
    "weekly-2026-24-solar-beats-coal-court-safe-harbor": broadsheet,
}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    os.makedirs(out, exist_ok=True)
    for name, fn in ART.items():
        with open(os.path.join(out, f"{name}.svg"), "w") as f:
            f.write(fn())
    print("ok", len(ART))
