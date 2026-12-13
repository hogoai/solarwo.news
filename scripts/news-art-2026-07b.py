#!/usr/bin/env python3
"""Own cover illustrations for three July 2026 reports that only had generated default covers.
Styles: lacquer-red abacus still life, isometric twin solar fields, Gulf-port dusk with geometric frame.

Usage: python3 scripts/news-art-2026-07b.py public/images/news
"""
import importlib.util, math, os, random, sys

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("june_art", os.path.join(_here, "news-art-2026-06.py"))
_m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_m)
W, H, t, P, poly, svg, lg, rg, star, SHADOW, BLUR = _m.W, _m.H, _m.t, _m.P, _m.poly, _m.svg, _m.lg, _m.rg, _m.star, _m.SHADOW, _m.BLUR
SERIF = "Georgia, 'DejaVu Serif', serif"


# ---------------------------------------------------------------------------------------------
# 1 SAMR price compliance: an abacus whose beads are solar cells, a price tag and a vermilion seal
def abacus():
    d = (lg("lac", [(0, "#5a0f12"), (1, "#2a0507")]) + rg("glow", [(0, "#ffb347", .35), (1, "#ffb347", 0)])
         + lg("wood", [(0, "#8a5a2b"), (.5, "#6b4220"), (1, "#4a2c14")]) + lg("rod", [(0, "#d9c29a"), (1, "#9c8458")], x2=1, y2=0)
         + lg("cell", [(0, "#3d6fd1"), (1, "#173a8a")], x2=1, y2=1) + lg("cellOff", [(0, "#4b5160"), (1, "#2a2e38")], x2=1, y2=1)
         + lg("tag", [(0, "#fbf3e0"), (1, "#e8dcc0")]) + SHADOW + BLUR)
    b = [f'<rect width="{W}" height="{H}" fill="url(#lac)"/>', f'<ellipse cx="600" cy="300" rx="560" ry="300" fill="url(#glow)"/>']
    # faint cloud-scroll pattern
    for cx, cy in [(120, 90), (1080, 560), (1100, 110), (90, 560)]:
        for k in range(3):
            b.append(f'<path d="M{cx - 60 + k * 40} {cy} a20 20 0 1 1 40 0" fill="none" stroke="#e0b25a" stroke-opacity=".18" stroke-width="3"/>')
    # abacus frame
    fx, fy, fw, fh = 150, 120, 720, 400
    b.append(f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" rx="14" fill="none" stroke="url(#wood)" stroke-width="26" filter="url(#sh)"/>')
    b.append(f'<rect x="{fx + 13}" y="{fy + 13}" width="{fw - 26}" height="{fh - 26}" fill="#1b0405" fill-opacity=".55"/>')
    beam_y = fy + 120
    b.append(f'<rect x="{fx}" y="{beam_y - 9}" width="{fw}" height="18" fill="url(#wood)"/>')
    cols = 9
    rnd = random.Random(7)
    lit = 0
    for c in range(cols):
        x = fx + 60 + c * (fw - 120) / (cols - 1)
        b.append(f'<line x1="{x:.0f}" y1="{fy + 13}" x2="{x:.0f}" y2="{fy + fh - 13}" stroke="url(#rod)" stroke-width="4"/>')
        # upper (heaven) bead
        b.append(f'<rect x="{x - 30:.0f}" y="{beam_y - 52}" width="60" height="34" rx="6" fill="url(#cellOff)" stroke="#0b0d12"/>')
        # lower (earth) beads: three cells per rod pushed up = "counted"; 27 counted in total
        for k in range(4):
            on = k < 3
            y = beam_y + 12 + k * 40 if on else fy + fh - 54
            fill = "url(#cell)" if on else "url(#cellOff)"
            b.append(f'<rect x="{x - 30:.0f}" y="{y}" width="60" height="34" rx="6" fill="{fill}" stroke="#0b0d12"/>')
            if on:
                lit += 1
                for gx in (-15, 0, 15):
                    b.append(f'<line x1="{x + gx:.0f}" y1="{y + 3}" x2="{x + gx:.0f}" y2="{y + 31}" stroke="#a8c4ff" stroke-opacity=".55" stroke-width="1"/>')
                b.append(f'<line x1="{x - 27:.0f}" y1="{y + 17}" x2="{x + 27:.0f}" y2="{y + 17}" stroke="#a8c4ff" stroke-opacity=".35" stroke-width="1"/>')
    b.append(t(fx + fw / 2, fy + fh + 50, f"{lit} MANUFACTURERS AT THE TABLE · YANCHENG · 31 JULY 2026", 16, "#f3d9a4", 800, "middle", 3))
    # price tag hanging on string
    b.append(f'<path d="M870 140 C 920 150, 940 170, 958 200" fill="none" stroke="#f3d9a4" stroke-width="2.5"/>')
    tx, ty = 930, 190
    b.append(f'<g transform="rotate(10 {tx} {ty})" filter="url(#sh)">'
             + poly([(tx, ty), (tx + 210, ty), (tx + 210, ty + 220), (tx, ty + 220), (tx - 30, ty + 110)], "url(#tag)", 'stroke="#c9b98f" stroke-width="2"')
             + f'<circle cx="{tx - 4}" cy="{ty + 110}" r="9" fill="#5a0f12"/>'
             + t(tx + 105, ty + 50, "PRICE", 18, "#5a0f12", 800, "middle", 4)
             + t(tx + 105, ty + 112, "&#8805; COST", 40, "#1b1b1b", 800, "middle")
             + f'<line x1="{tx + 25}" y1="{ty + 140}" x2="{tx + 185}" y2="{ty + 140}" stroke="#5a0f12" stroke-width="2"/>'
             + t(tx + 105, ty + 168, "cost-accounting", 15, "#5a0f12", 600, "middle")
             + t(tx + 105, ty + 188, "standard · 27 July", 15, "#5a0f12", 600, "middle")
             + '</g>')
    # vermilion seal (abstract square chop, no real emblem)
    sx, sy = 1075, 525
    b.append(f'<g transform="rotate(-6 {sx} {sy})" opacity=".92"><rect x="{sx - 62}" y="{sy - 62}" width="124" height="124" rx="10" fill="#d7261e"/>'
             f'<rect x="{sx - 52}" y="{sy - 52}" width="104" height="104" rx="6" fill="none" stroke="#fbe3c8" stroke-width="4"/>'
             + t(sx, sy - 6, "价格", 34, "#fbe3c8", 800, "middle") + t(sx, sy + 34, "合规", 34, "#fbe3c8", 800, "middle") + '</g>')
    return svg("".join(b), d, "Illustration: on a lacquer-red background, a wooden abacus whose beads are blue solar cells, 27 of them pushed up as if counted, next to a hanging price tag reading price at least cost and a red square seal reading price compliance in Chinese")


# ---------------------------------------------------------------------------------------------
# 2 China H1 installations -66%: two isometric solar fields, area proportional to GW
def isofields():
    d = (lg("sky", [(0, "#0f1b2d"), (1, "#1d3350")]) + lg("pv", [(0, "#2f5fb8"), (1, "#16346f")], x2=1, y2=1)
         + lg("soilT", [(0, "#c9a86a"), (1, "#b28d4e")]) + lg("soilL", [(0, "#8e6c36"), (1, "#6f5228")]) + lg("soilR", [(0, "#a88044"), (1, "#86642f")])
         + rg("sun", [(0, "#ffd36b"), (1, "#ffd36b", 0)]) + SHADOW)
    b = [f'<rect width="{W}" height="{H}" fill="url(#sky)"/>', '<circle cx="1060" cy="110" r="150" fill="url(#sun)" opacity=".5"/>']
    for i in range(70):
        r = random.Random(i)
        b.append(f'<circle cx="{r.randint(0, 1200)}" cy="{r.randint(0, 260)}" r="{r.choice([1, 1, 1.5])}" fill="#fff" opacity="{r.uniform(.2, .6):.2f}"/>')
    c30, s30 = math.cos(math.radians(30)), math.sin(math.radians(30))

    def iso(ox, oy, u, v, z=0):  # u along right-down, v along left-down
        return (ox + (u - v) * c30, oy + (u + v) * s30 - z)

    def field(ox, oy, side, depth=26, rows=None, dim=False):
        out = []
        A, B, C, D = iso(ox, oy, 0, 0), iso(ox, oy, side, 0), iso(ox, oy, side, side), iso(ox, oy, 0, side)
        out.append(poly([D, C, (C[0], C[1] + depth), (D[0], D[1] + depth)], "url(#soilL)"))
        out.append(poly([C, B, (B[0], B[1] + depth), (C[0], C[1] + depth)], "url(#soilR)"))
        out.append(poly([A, B, C, D], "url(#soilT)"))
        n = rows or max(3, int(side / 22))
        step = side / n
        for i in range(n):
            u0 = i * step + step * .18
            u1 = u0 + step * .6
            for j in range(n):
                v0 = j * step + step * .08
                v1 = v0 + step * .84
                p = [iso(ox, oy, u0, v0, 0), iso(ox, oy, u1, v0, 7), iso(ox, oy, u1, v1, 7), iso(ox, oy, u0, v1, 0)]
                out.append(poly(p, "url(#pv)" if not dim else "#4a5568", 'stroke="#0b1a33" stroke-width=".6"'))
        return "".join(out)
    big = 330
    small = big * math.sqrt(72.07 / 212.21)
    b.append(f'<g filter="url(#sh)">{field(330, 170, big)}</g>')
    b.append(f'<g filter="url(#sh)">{field(860, 250, small)}</g>')
    # ghost outline of last year's size around the small field
    gA = iso(860 - (big - small) / 2 * 0, 250, 0, 0)
    gp = [iso(860, 250, 0, 0), iso(860, 250, big, 0), iso(860, 250, big, big), iso(860, 250, 0, big)]
    b.append(f'<polygon points="{P(gp)}" fill="none" stroke="#ffd36b" stroke-width="2" stroke-dasharray="8 7" opacity=".7"/>')
    # labels
    b.append(t(330, 120, "H1 2025", 18, "#c9d6ea", 800, "middle", 3))
    b.append(t(330, 98, "212.21 GW", 40, "#ffffff", 800, "middle"))
    b.append(t(860, 200, "H1 2026", 18, "#ffd36b", 800, "middle", 3))
    b.append(t(860, 178, "72.07 GW", 40, "#ffd36b", 800, "middle"))
    # minus badge
    b.append(f'<circle cx="640" cy="215" r="58" fill="#d64545" filter="url(#sh)"/>')
    b.append(t(640, 226, "&#8722;66%", 28, "#fff", 800, "middle"))
    b.append(t(600, 606, "NEW SOLAR CAPACITY IN CHINA, FIRST HALF · FIELD AREA PROPORTIONAL TO GW · DATA: CPIA / NEA", 13, "#c9d6ea", 700, "middle", 2))
    return svg("".join(b), d, "Illustration: two isometric solar fields at night. The large one on the left is labelled 212.21 gigawatts for the first half of 2025, the smaller one on the right 72.07 gigawatts for the first half of 2026, inside a dashed outline of last year's size, with a red badge reading minus 66 percent")


# ---------------------------------------------------------------------------------------------
# 3 Oman Sohar: Gulf port at dusk, a factory turning cells into modules, geometric star frame
def sohar():
    d = (lg("dusk", [(0, "#1b2a55"), (.45, "#c4566b"), (.75, "#f29e5c"), (1, "#f6c97c")]) + lg("sea", [(0, "#2d4a7a"), (1, "#14284a")])
         + lg("sand", [(0, "#e7b77a"), (1, "#c98f52")]) + lg("fac", [(0, "#f2efe8"), (1, "#cfc8ba")]) + lg("cellB", [(0, "#3b6fd6"), (1, "#173a8a")], x2=1, y2=1)
         + '<pattern id="girih" width="60" height="60" patternUnits="userSpaceOnUse">'
         + star(30, 30, 24, "none", inner=.62, n=8).replace('fill="none"', 'fill="none" stroke="#f6c97c" stroke-opacity=".55" stroke-width="1.6"')
         + '<rect x="0" y="0" width="60" height="60" fill="none" stroke="#f6c97c" stroke-opacity=".2"/></pattern>' + SHADOW)
    b = [f'<rect width="{W}" height="{H}" fill="#0e1a36"/>', f'<rect width="{W}" height="{H}" fill="url(#girih)"/>']
    # arch window
    ax, ay, aw, ah = 70, 40, 1060, 550
    clip = f'M{ax} {ay + ah} L{ax} {ay + 190} Q{ax} {ay} {ax + aw / 2} {ay} Q{ax + aw} {ay} {ax + aw} {ay + 190} L{ax + aw} {ay + ah} Z'
    d += f'<clipPath id="arch"><path d="{clip}"/></clipPath>'
    b.append(f'<g clip-path="url(#arch)">')
    b.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="url(#dusk)"/>')
    b.append('<circle cx="840" cy="330" r="70" fill="#ffe2a6" opacity=".95"/>')
    # sea
    b.append(f'<rect x="0" y="360" width="{W}" height="300" fill="url(#sea)"/>')
    for k in range(10):
        b.append(f'<line x1="{760 + (k % 3) * 20}" y1="{372 + k * 9}" x2="{920 - (k % 3) * 20}" y2="{372 + k * 9}" stroke="#ffe2a6" stroke-opacity="{.5 - k * .04:.2f}" stroke-width="3"/>')
    # port cranes (silhouettes)
    for cx in (900, 1010):
        b.append(f'<path d="M{cx} 360 L{cx} 230 L{cx + 14} 230 L{cx + 14} 360 Z M{cx - 70} 230 L{cx + 90} 230 L{cx + 90} 240 L{cx - 70} 240 Z M{cx + 7} 230 L{cx + 7} 205" fill="#1b1730" stroke="#1b1730" stroke-width="3"/>')
        b.append(f'<line x1="{cx - 60}" y1="240" x2="{cx - 60}" y2="300" stroke="#1b1730" stroke-width="2"/>')
    # container ship
    b.append(poly([(940, 372), (1130, 372), (1110, 398), (955, 398)], "#1b1730"))
    for i in range(7):
        b.append(f'<rect x="{960 + i * 22}" y="356" width="20" height="16" fill="{["#c4566b", "#3b6fd6", "#f29e5c", "#2f8f83"][i % 4]}" opacity=".85"/>')
    # dhow
    b.append(poly([(640, 392), (720, 392), (705, 404), (650, 404)], "#1b1730") + poly([(678, 392), (678, 330), (720, 385)], "#f2efe8", 'opacity=".85"'))
    # sand quay
    b.append(f'<path d="M0 420 L640 402 C 720 400, 760 430, 790 470 C 815 510, 820 600, 840 660 L0 660 Z" fill="url(#sand)"/>')
    # factory
    fx, fy = 150, 290
    b.append(f'<g filter="url(#sh)"><rect x="{fx}" y="{fy}" width="430" height="150" fill="url(#fac)"/>')
    for i in range(5):  # saw-tooth roof
        b.append(poly([(fx + i * 86, fy), (fx + i * 86 + 86, fy), (fx + i * 86 + 86, fy - 40)], "#e3ddd0", 'stroke="#b9b1a1"'))
        b.append(poly([(fx + i * 86 + 60, fy - 28), (fx + i * 86 + 86, fy - 40), (fx + i * 86 + 86, fy - 10)], "#7fb0e8", 'opacity=".8"'))
    b.append('</g>')
    b.append(t(fx + 215, fy + 40, "CELLS 6 GW · MODULES 3 GW", 16, "#14284a", 800, "middle", 2))
    # rooftop PV on factory
    for i in range(10):
        b.append(f'<rect x="{fx + 20 + i * 40}" y="{fy + 58}" width="34" height="18" fill="url(#cellB)" stroke="#0b1a33"/>')
    # conveyor: wafers -> cells -> module
    cy = 500
    b.append(f'<rect x="60" y="{cy}" width="660" height="14" rx="7" fill="#3b3346"/>')
    for i in range(14):
        b.append(f'<circle cx="{74 + i * 47}" cy="{cy + 7}" r="5" fill="#8c8599"/>')
    for i in range(5):  # wafers (grey squares)
        b.append(f'<rect x="{80 + i * 40}" y="{cy - 26}" width="26" height="26" rx="3" fill="#9aa3b2" stroke="#59606d"/>')
    for i in range(5):  # cells (blue with fingers)
        x = 300 + i * 40
        b.append(f'<rect x="{x}" y="{cy - 26}" width="26" height="26" rx="3" fill="url(#cellB)" stroke="#0b1a33"/>'
                 f'<line x1="{x + 9}" y1="{cy - 25}" x2="{x + 9}" y2="{cy - 1}" stroke="#cfe0ff" stroke-width=".8"/><line x1="{x + 17}" y1="{cy - 25}" x2="{x + 17}" y2="{cy - 1}" stroke="#cfe0ff" stroke-width=".8"/>')
    b.append(f'<rect x="530" y="{cy - 44}" width="150" height="44" rx="3" fill="#0f2147" stroke="#c9d3e6" stroke-width="3"/>')
    for i in range(6):
        for j in range(2):
            b.append(f'<rect x="{536 + i * 24}" y="{cy - 39 + j * 20}" width="21" height="17" fill="url(#cellB)"/>')
    b.append(t(150, cy + 50, "WAFER", 13, "#14284a", 800, "middle", 2) + t(390, cy + 50, "CELL", 13, "#14284a", 800, "middle", 2) + t(605, cy + 50, "MODULE", 13, "#14284a", 800, "middle", 2))
    b.append('</g>')
    b.append(f'<path d="{clip}" fill="none" stroke="#f6c97c" stroke-width="6"/>')
    b.append(t(600, 620, "SOHAR PORT &amp; FREEZONE · ORION SOLAR · FUTURE FUND OMAN", 14, "#f6c97c", 800, "middle", 3))
    return svg("".join(b), d, "Illustration: through a pointed arch framed by an eight-point star pattern, a Gulf port at dusk with cranes, a container ship and a dhow; on the quay a factory labelled cells 6 GW, modules 3 GW, and a conveyor turning grey wafers into blue cells and a finished solar module")


ART = {
    "china-samr-solar-price-compliance-meeting-yancheng": abacus,
    "china-solar-installations-fall-66-percent-h1-2026-cpia": isofields,
    "oman-orion-solar-6-gw-cell-module-factory-sohar": sohar,
}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    os.makedirs(out, exist_ok=True)
    for name, fn in ART.items():
        with open(os.path.join(out, f"{name}.svg"), "w") as f:
            f.write(fn())
    print("ok", len(ART))
