#!/usr/bin/env python3
"""Covers for ten September 2026 news reports (1200x630 SVG, rendered to JPG).
Each cover shows the story itself (the number, object or place it is about) in its own visual language.
All shapes are original drawings, no logos or third-party art.
Usage: python3 scripts/news-art-2026-09.py OUTDIR"""
import importlib.util, math, os, random, sys

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("na", os.path.join(_here, "news-art-2026-06.py"))
na = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(na)
t, poly, svg, lg, rg, W, H, SHADOW, BLUR = na.t, na.poly, na.svg, na.lg, na.rg, na.W, na.H, na.SHADOW, na.BLUR


def rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" {extra}/>'


def line(x1, y1, x2, y2, col, w=1, extra=""):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}" {extra}/>'


def panel(x, y, w, h, rows, cols, fill="#1d3f8f", lc="#cfe0ff", lop=.35, frame="#c9d2de"):
    s = [rect(x, y, w, h, fill, f'stroke="{frame}" stroke-width="2"')]
    s += [line(x + w * i / cols, y, x + w * i / cols, y + h, lc, 1, f'stroke-opacity="{lop}"') for i in range(1, cols)]
    s += [line(x, y + h * j / rows, x + w, y + h * j / rows, lc, 1, f'stroke-opacity="{lop}"') for j in range(1, rows)]
    return "".join(s)


def credit(col="#fff", op=.6, x=1150, y=618, anchor="end"):
    return t(x, y, "Illustration: solarwo.news", 11, col, 500, anchor, op=op)


def sun(cx, cy, r, col, rays=16, ray_len=None, op=1):
    rl = ray_len or r * .55
    s = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" opacity="{op}"/>']
    for k in range(rays):
        a = 2 * math.pi * k / rays
        s.append(line(cx + (r + 6) * math.cos(a), cy + (r + 6) * math.sin(a), cx + (r + 6 + rl) * math.cos(a),
                      cy + (r + 6 + rl) * math.sin(a), col, 4, f'stroke-linecap="round" opacity="{op}"'))
    return "".join(s)


# 1. EU H1: Art Deco skyline where each tower is a power source in June; solar is the tallest, crowned by a sun
def eu():
    d = lg("bg", [(0, "#0d1b3d"), (1, "#1c2f5e")]) + lg("gold", [(0, "#f6d77a"), (1, "#c99a2e")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    # deco sunburst behind
    for k in range(24):
        a = math.pi + math.pi * k / 23
        b.append(line(800, 560, 800 + 900 * math.cos(a), 560 + 900 * math.sin(a), "#f6d77a", 1.2, 'opacity=".12"'))
    towers = [("Solar", 25, "url(#gold)"), ("Nuclear", 22, "#7d8fb8"), ("Wind", 15, "#5e7bb0"), ("Gas", 12, "#4c5f8a"),
              ("Hydro", 11, "#3f5a8a"), ("Coal", 7, "#33456b")]
    x0, base, wd, gap = 560, 560, 82, 14
    for i, (n, v, c) in enumerate(towers):
        x = x0 + i * (wd + gap)
        h = v * 15
        y = base - h
        b.append('<g filter="url(#sh)">')
        b.append(rect(x, y, wd, h, c))
        # stepped deco crown
        b.append(rect(x + 10, y - 16, wd - 20, 16, c))
        b.append(rect(x + 24, y - 30, wd - 48, 14, c))
        b.append('</g>')
        for wy in range(int(y + 16), base - 10, 22):  # windows
            for wx in (x + 14, x + 34, x + 54):
                b.append(rect(wx, wy, 12, 10, "#0d1b3d", 'opacity=".35"'))
        b.append(t(x + wd / 2, base + 26, n, 15, "#e9eefc", 700, "middle"))
        if i == 0:
            b.append(t(x + wd / 2, y - 40, "25%", 24, "#f6d77a", 800, "middle"))
    b.append(sun(x0 + wd / 2, base - 25 * 15 - 112, 26, "#f6d77a", 14, 14))
    b.append(line(540, base, 1160, base, "#f6d77a", 2))
    b.append(t(60, 110, "EU · JUNE 2026", 18, "#f6d77a", 800, ls=4))
    b.append(t(60, 170, "Solar takes", 56, "#fff", 800))
    b.append(t(60, 232, "the top floor", 56, "#fff", 800))
    b.append(t(60, 278, "Largest single source of EU power in June", 18, "#c5d0ea", 500))
    # counter box
    b.append(rect(60, 340, 400, 200, "none", 'stroke="#f6d77a" stroke-width="2"'))
    b.append(rect(72, 352, 376, 176, "none", 'stroke="#f6d77a" stroke-width="1" opacity=".5"'))
    b.append(t(260, 400, "INSTALLED IN H1", 15, "#f6d77a", 800, "middle", ls=3))
    b.append(t(260, 470, "33.8 GW", 64, "#fff", 800, "middle"))
    b.append(t(260, 508, "+1.9% · forecast 2026: 68.1 GW", 16, "#c5d0ea", 500, "middle"))
    b.append(t(560, 610, "Solar share of EU generation in June: 25% (SolarPower Europe); other towers schematic", 11, "#c5d0ea", 500, op=.7))
    b.append(credit(x=1150, y=24))
    return svg("".join(b), d, "Art Deco skyline of EU power sources in June 2026 with the solar tower tallest at 25 percent")


# 2. US Q2: WPA-style national-park poster, desert mesa with columns made of solar rows (Q2 2025 vs Q2 2026)
def usq2():
    d = lg("sky", [(0, "#f7b267"), (.6, "#f79d65"), (1, "#f4845f")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#sky)")]
    b.append('<circle cx="1010" cy="140" r="70" fill="#fff3c4"/>')
    # distant mesas
    b.append(poly([(0, 400), (120, 330), (300, 330), (360, 390), (520, 390), (580, 340), (760, 340), (820, 400), (1200, 400), (1200, 630), (0, 630)], "#c8553d"))
    b.append(poly([(0, 470), (200, 430), (420, 450), (700, 420), (1000, 450), (1200, 430), (1200, 630), (0, 630)], "#8c2f39"))
    b.append(poly([(0, 540), (1200, 520), (1200, 630), (0, 630)], "#5b1f2b"))
    # saguaro
    def cactus(x, y, s):
        c = "#2d4a3e"
        return (rect(x, y - 90 * s, 16 * s, 90 * s, c, f'rx="{8*s}"') + rect(x - 18 * s, y - 60 * s, 12 * s, 34 * s, c, f'rx="{6*s}"')
                + rect(x - 18 * s, y - 34 * s, 26 * s, 10 * s, c) + rect(x + 22 * s, y - 70 * s, 12 * s, 30 * s, c, f'rx="{6*s}"')
                + rect(x + 10 * s, y - 44 * s, 24 * s, 10 * s, c))
    b.append(cactus(90, 560, 1.2) + cactus(1120, 545, .9))
    # two bar columns built from stacked panel rows
    def column(x, n, label, val, col):
        out = []
        for i in range(n):
            y = 520 - (i + 1) * 26
            out.append(panel(x, y, 150, 22, 1, 8, col, "#bcd3ff", .5, "#e9eef6"))
        out.append(t(x + 75, 520 - n * 26 - 18, val, 30, "#fff", 800, "middle"))
        out.append(t(x + 75, 548, label, 16, "#fff", 700, "middle"))
        return "".join(out)
    b.append('<g filter="url(#sh)">' + column(560, 6, "Q2 2025", "≈7.9 GW", "#2b4c8c") + column(760, 13, "Q2 2026", "11.4 GW", "#1d3f8f") + '</g>')
    b.append(t(760 + 75, 520 - 13 * 26 - 60, "+45%", 46, "#fff3c4", 800, "middle"))
    # rooftop houses shrinking (residential)
    for i, s in enumerate([1, .8, .62]):
        x = 930 + i * 52
        y = 520
        b.append(rect(x, y - 30 * s, 40 * s, 30 * s, "#fff3c4"))
        b.append(poly([(x - 4 * s, y - 30 * s), (x + 20 * s, y - 52 * s), (x + 44 * s, y - 30 * s)], "#2b4c8c"))
    b.append(t(985, 440, "Homes ▼", 15, "#fff3c4", 800, "middle"))
    # poster title band
    b.append(rect(0, 0, W, 8, "#5b1f2b"))
    b.append(t(60, 92, "SEE THE GREAT AMERICAN", 20, "#5b1f2b", 800, ls=4))
    b.append(t(60, 160, "Solar Boom", 72, "#fff", 800))
    b.append(t(60, 204, "11.4 GWdc in Q2 2026 · utility-scale 9.6 GW, +61%", 19, "#5b1f2b", 700))
    b.append(t(60, 236, "SEIA / Wood Mackenzie, Q3 2026 report", 15, "#5b1f2b", 500, op=.8))
    b.append(credit("#fff"))
    return svg("".join(b), d, "Desert poster with bar columns built from solar panels showing 11.4 GW in Q2 2026, up 45 percent")


# 3. Solar for All: courtroom sketch, hatched ink on paper; gavel cancels the 'TERMINATED' stamp, rooftops light up
def sfa():
    d = lg("paper", [(0, "#f5efe1"), (1, "#e9e0c9")], 1, 1) + SHADOW
    b = [rect(0, 0, W, H, "url(#paper)")]
    rnd = random.Random(9)
    ink = "#2b2a33"
    # hatched backdrop (court wall panels)
    for x in range(560, 1200, 9):
        b.append(line(x, 60, x - 40, 300, ink, .7, 'opacity=".18"'))
    # bench
    b.append(rect(600, 230, 520, 120, "#6b4f3a"))
    for x in range(600, 1120, 7):
        b.append(line(x, 230, x + 30, 350, "#2b1d12", .8, 'opacity=".35"'))
    b.append(rect(590, 220, 540, 16, "#4a3526"))
    # seal circle
    b.append('<circle cx="860" cy="150" r="54" fill="none" stroke="#2b2a33" stroke-width="3"/>')
    b.append('<circle cx="860" cy="150" r="44" fill="none" stroke="#2b2a33" stroke-width="1.5"/>')
    b.append(t(860, 158, "DISTRICT COURT", 8, ink, 800, "middle", ls=1))
    # houses row with solar panels (lit)
    for i in range(7):
        x = 600 + i * 76
        y = 560
        b.append(rect(x, y - 70, 62, 70, "#f5efe1", f'stroke="{ink}" stroke-width="2"'))
        b.append(poly([(x - 6, y - 70), (x + 31, y - 108), (x + 68, y - 70)], "#f5efe1", f'stroke="{ink}" stroke-width="2"'))
        b.append(poly([(x + 8, y - 78), (x + 31, y - 100), (x + 54, y - 78)], "#f2b134", f'stroke="{ink}" stroke-width="1.5"'))
        b.append(rect(x + 22, y - 34, 18, 34, "none", f'stroke="{ink}" stroke-width="1.5"'))
        b.append(rect(x + 6, y - 58, 14, 14, "#ffe08a", f'stroke="{ink}" stroke-width="1.2"'))
    b.append(line(570, 560, 1160, 560, ink, 2.5))
    # stamp 'TERMINATED' crossed out
    b.append('<g transform="rotate(-12 420 410)">')
    b.append(rect(240, 370, 360, 84, "none", 'stroke="#b3262e" stroke-width="6"'))
    b.append(t(420, 430, "TERMINATED", 46, "#b3262e", 800, "middle", ls=4))
    b.append('</g>')
    b.append(line(250, 470, 600, 350, ink, 9, 'stroke-linecap="round"'))
    b.append(t(420, 520, "VACATED", 34, ink, 800, "middle", ls=8))
    # gavel
    b.append('<g transform="rotate(-30 640 300)" filter="url(#sh)">')
    b.append(rect(560, 270, 150, 56, "#7a5232", 'rx="10"'))
    b.append(rect(548, 264, 18, 68, "#5a3a22", 'rx="5"'))
    b.append(rect(704, 264, 18, 68, "#5a3a22", 'rx="5"'))
    b.append(rect(626, 326, 18, 200, "#8b5e3c", 'rx="6"'))
    b.append('</g>')
    b.append(t(60, 96, "COURT SKETCH · 18 SEPT 2026", 16, "#b3262e", 800, ls=3))
    b.append(t(60, 160, "Solar for All", 60, ink, 800))
    b.append(t(60, 218, "is back on the docket", 40, ink, 700))
    b.append(t(60, 262, "$7 billion · 60 grantees · 900,000+ homes", 20, ink, 600, op=.8))
    b.append(t(60, 590, "Termination ruled unlawful under the APA", 16, ink, 500, op=.75))
    b.append(credit(ink, .55))
    return svg("".join(b), d, "Courtroom sketch: a gavel strikes out a red terminated stamp while rooftop solar homes light up, 7 billion dollars")


# 4. JA Solar in orbit: mission-patch style roundel on a starfield, satellite with blue HJT wings over Earth's curve
def jaspace():
    d = rg("earth", [(0, "#4fa3e0"), (.7, "#1f5fa8"), (1, "#0d2f66")], .5, .3, .7) + lg("bg", [(0, "#050816"), (1, "#0d1433")]) \
        + rg("glow", [(0, "#6fc3ff", .55), (1, "#6fc3ff", 0)]) + SHADOW + '<clipPath id="patch"><circle cx="830" cy="315" r="250"/></clipPath>'
    b = [rect(0, 0, W, H, "url(#bg)")]
    rnd = random.Random(4)
    for _ in range(170):
        b.append(f'<circle cx="{rnd.uniform(0, W):.0f}" cy="{rnd.uniform(0, H):.0f}" r="{rnd.uniform(.4, 1.6):.1f}" fill="#fff" opacity="{rnd.uniform(.3, .9):.2f}"/>')
    # patch
    b.append('<circle cx="830" cy="315" r="268" fill="#0b1230" stroke="#f2c14e" stroke-width="10"/>')
    b.append('<g clip-path="url(#patch)">')
    b.append(rect(560, 40, 540, 560, "#0b1638"))
    b.append('<circle cx="830" cy="1050" r="640" fill="url(#glow)"/>')
    b.append('<circle cx="830" cy="1060" r="600" fill="url(#earth)"/>')
    # cloud bands
    for i, (x, y, w) in enumerate([(640, 505, 120), (760, 480, 160), (930, 500, 110), (700, 540, 200)]):
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="{w/2}" ry="7" fill="#fff" opacity=".35"/>')
    # orbit path
    b.append('<ellipse cx="830" cy="560" rx="420" ry="250" fill="none" stroke="#f2c14e" stroke-width="2" stroke-dasharray="8 8" opacity=".7"/>')
    # rocket trail from bottom-left
    b.append('<path d="M600 600 C 640 470, 690 390, 760 330" fill="none" stroke="#ffd27a" stroke-width="5" stroke-linecap="round" opacity=".55"/>')
    b.append('</g>')
    # satellite (outside clip so wings can overlap the ring)
    g = ['<g transform="translate(860 230) rotate(-14)" filter="url(#sh)">']
    for side in (-1, 1):
        x = 40 if side == 1 else -40 - 190
        g.append(panel(x, -38, 190, 76, 3, 8, "#1b47a8", "#cfe3ff", .55, "#e6ecf5"))
        g.append(rect(30 if side == 1 else -40, -4, 10, 8, "#c9d2de"))
    g.append(rect(-30, -34, 60, 68, "#d9b45a", 'rx="6"'))
    g.append(rect(-22, -26, 44, 52, "#c9a24a", 'rx="4"'))
    g.append('<circle cx="0" cy="-48" r="12" fill="none" stroke="#e6ecf5" stroke-width="3"/>' + line(0, -36, 0, -34, "#e6ecf5", 3))
    g.append('</g>')
    b.append("".join(g))
    b.append(t(830, 118, "P-HJT · IN-ORBIT TEST", 16, "#f2c14e", 800, "middle", ls=3))
    # text left
    b.append(t(60, 120, "JA SOLAR · 17 SEPT 2026", 16, "#f2c14e", 800, ls=3))
    b.append(t(60, 190, "Silicon", 64, "#fff", 800))
    b.append(t(60, 258, "goes to orbit", 52, "#fff", 800))
    b.append(t(60, 306, "Heterojunction modules tested in", 19, "#c9d6f2", 500))
    b.append(t(60, 332, "low Earth orbit as a cheaper option", 19, "#c9d6f2", 500))
    b.append(t(60, 358, "to gallium arsenide cells", 19, "#c9d6f2", 500))
    for i, (k, v) in enumerate([("Rocket", "Kuaizhou-11 Y3"), ("Launch site", "Jiuquan"), ("Cell", "p-type HJT, ~70 µm")]):
        y = 420 + i * 54
        b.append(t(60, y, k.upper(), 12, "#f2c14e", 800, ls=2))
        b.append(t(60, y + 22, v, 18, "#fff", 700))
    b.append(credit())
    return svg("".join(b), d, "Mission patch with a satellite carrying blue heterojunction solar wings above the Earth's curve")


# 5. Premier Energies: isometric factory line with a mechanical odometer counting 88,000 cells per hour
def premier():
    d = lg("bg", [(0, "#fff1de"), (1, "#ffd9a8")]) + lg("cellg", [(0, "#24489a"), (1, "#0f2a66")], 1, 1) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    # palms silhouettes
    def palm(x, y, s, c="#2f6b3f"):
        o = [f'<path d="M{x} {y} q {6*s} {-60*s} {-4*s} {-130*s}" stroke="#6b4b2a" stroke-width="{7*s}" fill="none"/>']
        tx, ty = x - 4 * s, y - 130 * s
        for a in (-160, -120, -60, -20, 20, -90):
            r = math.radians(a)
            ex, ey = tx + 70 * s * math.cos(r), ty + 70 * s * math.sin(r) + 30 * s
            o.append(f'<path d="M{tx} {ty} Q {tx + 40*s*math.cos(r):.0f} {ty + 40*s*math.sin(r) - 12*s:.0f} {ex:.0f} {ey:.0f}" stroke="{c}" stroke-width="{9*s}" fill="none" stroke-linecap="round"/>')
        return "".join(o)
    b.append(palm(1120, 380, 1) + palm(1060, 400, .7) + palm(560, 330, .6, "#3d7f4f"))
    # factory hall (isometric-ish)
    b.append(poly([(520, 330), (1180, 330), (1180, 520), (520, 520)], "#f7f3ec"))
    b.append(poly([(520, 330), (600, 270), (680, 330)], "#e3dccf") + poly([(680, 330), (760, 270), (840, 330)], "#e3dccf")
             + poly([(840, 330), (920, 270), (1000, 330)], "#e3dccf") + poly([(1000, 330), (1080, 270), (1160, 330)], "#e3dccf"))
    for x in (600, 760, 920, 1080):
        b.append(poly([(x, 270), (x + 80, 330), (x + 60, 330), (x - 10, 278)], "#9fc3e6", 'opacity=".7"'))
    # conveyor
    b.append(rect(0, 470, W, 26, "#3a3f4a"))
    b.append(rect(0, 496, W, 10, "#22262e"))
    for x in range(10, W, 40):
        b.append(f'<circle cx="{x}" cy="500" r="7" fill="#7b8291" stroke="#22262e" stroke-width="2"/>')
    # cells on belt (square cells with chamfer: G12R rectangular)
    for i in range(16):
        x = 20 + i * 76
        b.append(rect(x, 434, 60, 38, "url(#cellg)", 'stroke="#c8d3e6" stroke-width="1.5"'))
        for k in range(1, 4):
            b.append(line(x + 15 * k, 436, x + 15 * k, 470, "#d6e0f5", .8, 'opacity=".6"'))
    # odometer
    b.append('<g filter="url(#sh)">')
    b.append(rect(60, 244, 430, 176, "#1d2230", 'rx="18"'))
    digits = "88000"
    for i, ch in enumerate(digits):
        x = 84 + i * 78
        b.append(rect(x, 264, 66, 112, "#f8f5ee", 'rx="6"'))
        b.append(line(x, 320, x + 66, 320, "#1d2230", 1, 'opacity=".25"'))
        b.append(t(x + 33, 344, ch, 66, "#1d2230", 800, "middle"))
    b.append('</g>')
    b.append(t(275, 406, "CELLS PER HOUR", 15, "#f8f5ee", 800, "middle", ls=4))
    b.append(t(60, 96, "NAIDUPETA · ANDHRA PRADESH", 16, "#7a3e00", 800, ls=3))
    b.append(t(60, 160, "India's largest", 54, "#1d2230", 800))
    b.append(t(60, 216, "cell line: 7 GW", 54, "#1d2230", 800))
    # gauge
    b.append(rect(0, 540, W, 90, "#1f5c37"))
    b.append(t(60, 590, "n-type TOPCon G12R · ₹3,293 crore · Premier Energies now 10.6 GW of cells", 19, "#fff", 600))
    b.append(credit())
    return svg("".join(b), d, "Factory conveyor carrying blue TOPCon cells beneath an odometer reading 88,000 cells per hour, 7 GW")


# 6. Abu Dhabi: arabesque star border framing three solar towers rising 18 → 14(2030) → 35 GW, dunes and batteries
def abudhabi():
    d = lg("sky", [(0, "#0f3b5a"), (.55, "#2f7a8c"), (1, "#f0c98a")]) + lg("dune", [(0, "#e8b46a"), (1, "#c98a3e")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#sky)")]
    # geometric eight-point star tile band at top and bottom
    def star8(cx, cy, r, col, op=1):
        p1 = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in (0, 90, 180, 270)]
        p2 = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in (45, 135, 225, 315)]
        return poly(p1, col, f'opacity="{op}"') + poly(p2, col, f'opacity="{op}"')
    for x in range(30, W, 60):
        b.append(star8(x, 30, 22, "#f2d08a", .9))
        b.append(f'<circle cx="{x}" cy="30" r="7" fill="#0f3b5a"/>')
    b.append(line(0, 60, W, 60, "#f2d08a", 2))
    b.append(sun(1100, 150, 40, "#ffe3a3", 16, 16, .95))
    # dunes
    b.append('<path d="M0 470 Q 200 410 420 460 T 820 450 T 1200 440 L1200 630 L0 630 Z" fill="url(#dune)"/>')
    b.append('<path d="M0 540 Q 300 490 600 530 T 1200 520 L1200 630 L0 630 Z" fill="#b97a34"/>')
    # towers of panels
    data = [("set in 2024", "18 GW", 18), ("set in May 2026", "30 GW", 30), ("set in Sept 2026", "35 GW", 35)]
    for i, (lab, val, v) in enumerate(data):
        x = 560 + i * 150
        h = v * 9
        y = 470 - h
        rows = max(2, int(h / 22))
        b.append('<g filter="url(#sh)">' + panel(x, y, 100, h, rows, 4, "#1d3f8f", "#cfe0ff", .45, "#f2d08a") + '</g>')
        b.append(poly([(x - 6, y), (x + 50, y - 30), (x + 106, y)], "#f2d08a"))
        b.append(t(x + 50, y - 40, val, 26, "#fff", 800, "middle"))
        b.append(t(x + 50, 496, lab, 13, "#3a1f08", 800, "middle"))
    b.append(t(710, 520, "2035 solar target for Abu Dhabi", 14, "#3a1f08", 700, "middle", op=.8))
    # battery containers
    for i in range(6):
        x = 600 + i * 92
        b.append(rect(x, 540, 82, 34, "#e9eef4", 'stroke="#56657a" stroke-width="2"'))
        for k in range(1, 6):
            b.append(line(x + k * 13.6, 543, x + k * 13.6, 571, "#56657a", 1, 'opacity=".6"'))
    b.append(t(600, 600, "+ up to 15 GW of battery storage by 2035", 18, "#fff", 800))
    b.append(t(60, 100, "ABU DHABI · EWEC", 16, "#f2d08a", 800, ls=3))
    b.append(t(60, 186, "35 GW", 82, "#fff", 800))
    b.append(t(60, 240, "of solar by 2035", 38, "#fff", 700))
    b.append(t(60, 286, "Target nearly doubled since 2024", 19, "#e6f1f4", 500))
    b.append(t(60, 316, "Interim goal: 14 GW by 2030", 19, "#e6f1f4", 500))
    b.append(t(60, 346, "Emissions from power &amp; water −45%", 19, "#e6f1f4", 500))
    b.append(credit())
    return svg("".join(b), d, "Three desert towers of solar panels rising to 35 GW by 2035 under an Arabic star border, with battery containers")


# 7. US import prices: a shop price tag swings on containers — $0.27 crossed out, $0.38/W written in, +40%
def usprice():
    d = lg("bg", [(0, "#e8eef3"), (1, "#cfd9e2")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    # stacked shipping containers
    cols = ["#c0392b", "#2c6e9b", "#d68910", "#1e8449", "#7d3c98", "#2c6e9b"]
    rnd = random.Random(3)
    for row in range(3):
        for c in range(4):
            x = 560 + c * 158 + (row % 2) * 30
            y = 520 - (row + 1) * 82
            if x + 150 > 1200:
                continue
            col = cols[(row * 4 + c) % len(cols)]
            b.append(rect(x, y, 150, 78, col, 'stroke="#1f2a33" stroke-width="2"'))
            for k in range(1, 12):
                b.append(line(x + k * 12.5, y + 4, x + k * 12.5, y + 74, "#000", 1, 'opacity=".18"'))
    b.append(rect(0, 520, W, 110, "#5d6d7e"))
    # price tag
    b.append('<g transform="rotate(-8 330 330)" filter="url(#sh)">')
    b.append('<path d="M120 200 L470 200 L560 330 L470 460 L120 460 Z" fill="#fffdf4" stroke="#1f2a33" stroke-width="3"/>')
    b.append('<circle cx="500" cy="330" r="14" fill="#cfd9e2" stroke="#1f2a33" stroke-width="3"/>')
    b.append(t(150, 248, "IMPORTED MODULES · MEDIAN", 14, "#5d6d7e", 800, ls=2))
    b.append(t(150, 318, "$0.27/W", 54, "#7f8c8d", 800))
    b.append(line(145, 300, 380, 300, "#c0392b", 7, 'stroke-linecap="round"'))
    b.append(t(150, 418, "$0.38/W", 84, "#c0392b", 800))
    b.append('</g>')
    # string to container
    # +40% badge
    b.append('<g filter="url(#sh)"><circle cx="1050" cy="120" r="82" fill="#c0392b"/>'
             '<circle cx="1050" cy="120" r="70" fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="4 5"/></g>')
    b.append(t(1050, 132, "+40%", 40, "#fff", 800, "middle"))
    # calendar chip
    b.append(rect(820, 60, 120, 110, "#fff", 'stroke="#1f2a33" stroke-width="2" rx="8"'))
    b.append(rect(820, 60, 120, 32, "#1f2a33", 'rx="8"'))
    b.append(t(880, 84, "DEC", 18, "#fff", 800, "middle", ls=2))
    b.append(t(880, 150, "4", 54, "#1f2a33", 800, "middle"))
    b.append(t(60, 96, "USA · SECTION 232", 16, "#c0392b", 800, ls=3))
    b.append(t(60, 560, "Prices jump before the tariff deadline", 30, "#fff", 800))
    b.append(t(60, 596, "Median quotes for post-4 December deliveries, Anza data", 16, "#fff", 500, op=.85))
    b.append(credit("#fff"))
    return svg("".join(b), d, "Price tag with $0.27 per watt crossed out and $0.38 per watt written in, hanging from shipping containers, plus 40 percent")


# 8. LONGi HIBC: dark lab chart — glowing record steps climbing toward the dashed theoretical ceiling; back-contact fingers
def longi():
    d = lg("bg", [(0, "#14161c"), (1, "#20242e")]) + lg("step", [(0, "#ff6a3d"), (1, "#c8361b")]) \
        + rg("glow", [(0, "#ff6a3d", .5), (1, "#ff6a3d", 0)]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    for y in range(80, 600, 40):
        b.append(line(520, y, 1160, y, "#fff", 1, 'opacity=".05"'))
    def ypos(v):  # 27.6 → 560, 29.5 → 80
        return 560 - (v - 27.6) / (29.5 - 27.6) * 480
    ceil = ypos(29.4)
    b.append(line(520, ceil, 1160, ceil, "#e8e8e8", 2, 'stroke-dasharray="10 8" opacity=".75"'))
    b.append(t(1160, ceil - 12, "theoretical limit ≈ 29.4%", 15, "#e8e8e8", 600, "end", op=.85))
    steps = [("Apr 2025", 27.81), ("Jan 2026", 28.04), ("Apr 2026", 28.13), ("Sep 2026", 28.29)]
    for i, (lab, v) in enumerate(steps):
        x = 540 + i * 148
        y = ypos(v)
        last = i == 3
        b.append(rect(x, y, 140, 560 - y, "url(#step)" if last else "#3a3f4c", '' if last else 'stroke="#ff6a3d" stroke-opacity=".5"'))
        b.append(t(x + 70, y - 14, f"{v:.2f}%", 30 if last else 22, "#ff8a62" if last else "#c9ccd6", 800, "middle"))
        b.append(t(x + 70, 590, lab, 14, "#c9ccd6", 600, "middle"))
    # cell on top step showing back-contact interdigitated fingers
    x, y = 540 + 3 * 148 + 20, ypos(28.29) - 120
    b.append(f'<ellipse cx="{x+50}" cy="{y+50}" rx="110" ry="80" fill="url(#glow)"/>')
    b.append('<g filter="url(#sh)">' + rect(x, y - 20, 100, 70, "#0e1a3a", 'stroke="#c9ccd6" stroke-width="2"'))
    for k in range(9):
        fx = x + 8 + k * 10.5
        col = "#ffb36b" if k % 2 == 0 else "#c9ccd6"
        b.append(rect(fx, y - 14 + (0 if k % 2 == 0 else 8), 4, 50, col))
    b.append(rect(x + 4, y - 16, 92, 4, "#ffb36b") + rect(x + 4, y + 42, 92, 4, "#c9ccd6") + '</g>')
    b.append(t(x + 50, y - 34, "rear side", 12, "#c9ccd6", 600, "middle", op=.8))
    b.append(t(60, 110, "LONGi · HIBC · ISFH-CERTIFIED", 16, "#ff8a62", 800, ls=3))
    b.append(t(60, 196, "28.29%", 96, "#fff", 800))
    b.append(t(60, 250, "New silicon cell world record", 30, "#fff", 700))
    b.append(t(60, 292, "Third record of 2026 · 96.2% of the", 19, "#c9ccd6", 500))
    b.append(t(60, 318, "theoretical limit, says LONGi", 19, "#c9ccd6", 500))
    b.append(t(60, 400, "HYBRID BACK CONTACT", 13, "#ff8a62", 800, ls=2))
    b.append(t(60, 426, "TOPCon-type n-contact + HJT-type p-contact,", 17, "#e8e8e8", 500))
    b.append(t(60, 450, "all metal on the rear, nothing shading the front", 17, "#e8e8e8", 500))
    b.append(credit())
    return svg("".join(b), d, "Record steps climbing from 27.81 to 28.29 percent toward a dashed theoretical limit, with a back-contact cell on top")


# 9. Germany Solar Day: still life — torn desk calendar at 27 September, glass filling with sunlight past the 2025 line
def germany():
    d = lg("wall", [(0, "#f3e3c3"), (1, "#e7cfa1")]) + lg("light", [(0, "#ffe27a"), (1, "#f5a623")]) + lg("desk", [(0, "#8a5a36"), (1, "#5e3b22")]) + SHADOW \
        + '<clipPath id="glass"><path d="M820 150 L1000 150 L985 520 Q910 540 835 520 Z"/></clipPath>'
    b = [rect(0, 0, W, H, "url(#wall)")]
    # window light beams
    b.append(poly([(1200, 0), (1200, 220), (640, 630), (420, 630)], "#fff6d8", 'opacity=".45"'))
    b.append(rect(0, 520, W, 110, "url(#desk)"))
    # calendar
    b.append('<g filter="url(#sh)">')
    b.append(rect(460, 180, 300, 340, "#fff", 'rx="10"'))
    b.append(rect(460, 180, 300, 84, "#c0392b", 'rx="10"'))
    b.append(rect(460, 240, 300, 24, "#c0392b"))
    b.append('</g>')
    for x in (510, 570, 650, 710):
        b.append(f'<circle cx="{x}" cy="180" r="9" fill="#2c2c2c"/>')
    b.append(t(610, 236, "SEPTEMBER", 30, "#fff", 800, "middle", ls=4))
    b.append(t(610, 420, "27", 150, "#2c2c2c", 800, "middle"))
    b.append(t(610, 478, "SOLAR DAY", 20, "#c0392b", 800, "middle", ls=6))
    # torn page curling
    b.append('<path d="M460 520 L760 520 L740 548 Q 610 570 480 548 Z" fill="#f0ebe0"/>')
    # glass with light
    b.append('<g filter="url(#sh)"><path d="M820 150 L1000 150 L985 520 Q910 540 835 520 Z" fill="#ffffff" opacity=".35" stroke="#8d8d8d" stroke-width="3"/></g>')
    top = 520 - (90.2 / 100) * 360
    b.append(f'<g clip-path="url(#glass)">{rect(800, top, 220, 400, "url(#light)")}'
             + "".join(f'<circle cx="{850 + (k*37)%130}" cy="{top + 30 + (k*53)%300}" r="{3 + k%4}" fill="#fff" opacity=".5"/>' for k in range(14)) + '</g>')
    line25 = 520 - (90 / 100) * 360
    b.append(line(800, line25 + 3, 1010, line25 + 3, "#2c2c2c", 2, 'stroke-dasharray="7 5"'))
    b.append(t(1018, line25 - 4, "2025 total", 14, "#2c2c2c", 800))
    b.append(t(1018, line25 + 16, "90 TWh", 14, "#2c2c2c", 800))
    b.append(t(910, 112, "90.2 TWh", 40, "#2c2c2c", 800, "middle"))
    b.append(sun(1110, 70, 26, "#f5a623", 12, 12))
    b.append(t(60, 110, "GERMANY · 27 SEPT 2026", 16, "#c0392b", 800, ls=3))
    b.append(t(60, 180, "A year's", 48, "#2c2c2c", 800))
    b.append(t(60, 244, "sunshine", 48, "#2c2c2c", 800))
    b.append(t(60, 308, "by September", 48, "#2c2c2c", 800))
    b.append(t(60, 360, "Solar output already beats", 20, "#4a4a4a", 500))
    b.append(t(60, 388, "all of 2025 (BSW-Solar, Fraunhofer ISE)", 20, "#4a4a4a", 500))
    b.append(credit("#fff"))
    return svg("".join(b), d, "Desk calendar torn open at 27 September beside a glass of sunlight filled past the 2025 line to 90.2 TWh")


# 10. California SB 868: pastel mid-century apartment facade, balcony panels plugged into wall sockets, 1,200 W
def california():
    d = lg("sky", [(0, "#ffd1b3"), (1, "#ffeadb")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#sky)")]
    b.append(sun(1100, 90, 40, "#ff9f68", 14, 14))
    # palm
    b.append('<path d="M560 630 q 10 -200 -10 -380" stroke="#7a5a3a" stroke-width="12" fill="none"/>')
    for a in (-170, -130, -95, -55, -15):
        r = math.radians(a)
        b.append(f'<path d="M550 250 Q {550 + 60*math.cos(r):.0f} {250 + 60*math.sin(r) - 20:.0f} {550 + 110*math.cos(r):.0f} {250 + 110*math.sin(r) + 40:.0f}" stroke="#3f8f6b" stroke-width="14" fill="none" stroke-linecap="round"/>')
    # building
    bx, by, bw = 640, 120, 500
    b.append('<g filter="url(#sh)">' + rect(bx, by, bw, 510, "#9fd8cb") + '</g>')
    b.append(rect(bx, by, bw, 22, "#f6f0e6"))
    floors = [170, 300, 430]
    for fy in floors:
        for c in range(2):
            x = bx + 30 + c * 240
            # door/window
            b.append(rect(x + 20, fy, 70, 100, "#f6f0e6") + rect(x + 26, fy + 6, 58, 88, "#6fb4c9"))
            b.append(rect(x + 110, fy + 10, 80, 60, "#6fb4c9", 'stroke="#f6f0e6" stroke-width="6"'))
            # balcony slab + railing
            b.append(rect(x, fy + 100, 220, 10, "#f6f0e6"))
            for k in range(12):
                b.append(line(x + 6 + k * 18.5, fy + 100, x + 6 + k * 18.5, fy + 60, "#f6f0e6", 3))
            b.append(rect(x, fy + 56, 220, 6, "#f6f0e6"))
            # solar panel hanging on railing (tilted)
            b.append(f'<g transform="translate({x + 30} {fy + 62}) skewX(-8)">' + panel(0, 0, 120, 44, 2, 6, "#1d3f8f", "#cfe0ff", .5, "#ffffff") + '</g>')
            # cable to socket
            sx, sy = x + 205, fy + 40
            b.append(f'<path d="M{x + 150} {fy + 84} C {x + 180} {fy + 96}, {x + 196} {fy + 70}, {sx} {sy + 10}" stroke="#2b2b2b" stroke-width="3" fill="none"/>')
            b.append(rect(sx - 9, sy - 10, 18, 22, "#ffffff", 'stroke="#2b2b2b" stroke-width="2" rx="3"'))
            b.append(rect(sx - 4, sy - 4, 2, 6, "#2b2b2b") + rect(sx + 2, sy - 4, 2, 6, "#2b2b2b"))
    # big plug icon card
    b.append('<g filter="url(#sh)">' + rect(60, 370, 300, 170, "#ffffff", 'rx="18"') + '</g>')
    b.append(rect(92, 410, 56, 70, "#ff7f50", 'rx="10"'))
    b.append(rect(104, 392, 8, 22, "#2b2b2b") + rect(128, 392, 8, 22, "#2b2b2b"))
    b.append(rect(114, 480, 12, 34, "#2b2b2b"))
    b.append(t(170, 446, "1,200 W", 40, "#2b2b2b", 800))
    b.append(t(170, 478, "per household,", 16, "#555", 600))
    b.append(t(170, 500, "standard 120 V outlet", 16, "#555", 600))
    b.append(t(60, 100, "CALIFORNIA · SB 868", 16, "#d35400", 800, ls=3))
    b.append(t(60, 168, "Plug in", 66, "#2b2b2b", 800))
    b.append(t(60, 236, "the sun", 66, "#2b2b2b", 800))
    b.append(t(60, 282, "Balcony solar legal from 1 Jan 2027,", 19, "#4a4a4a", 500))
    b.append(t(60, 308, "no utility interconnection agreement", 19, "#4a4a4a", 500))
    b.append(credit("#2b2b2b", .55))
    return svg("".join(b), d, "Pastel California apartment facade with balcony solar panels plugged into wall sockets, 1,200 watts")


ART = {
    "eu-solar-33-8-gw-h1-2026-largest-source-june": eu,
    "us-solar-q2-2026-11-4-gw-seia-wood-mackenzie": usq2,
    "court-rules-epa-unlawfully-ended-solar-for-all": sfa,
    "ja-solar-p-hjt-modules-reach-orbit-space-test": jaspace,
    "premier-energies-7-gw-topcon-cell-plant-india-largest": premier,
    "abu-dhabi-35-gw-solar-15-gw-storage-2035": abudhabi,
    "us-imported-module-prices-up-40-percent-section-232": usprice,
    "longi-hibc-cell-28-29-percent-world-record": longi,
    "germany-solar-day-90-twh-beats-2025-total": germany,
    "california-legalises-plug-in-balcony-solar-sb-868": california,
}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/sep"
    os.makedirs(out, exist_ok=True)
    for k, f in ART.items():
        open(os.path.join(out, k + ".svg"), "w").write(f())
    print("wrote", len(ART))
