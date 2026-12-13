#!/usr/bin/env python3
"""Own cover illustrations for five more July 2026 reports that had generated default covers.
Styles: stained-glass rose window, glowing lab cross-section, WPA-style poster,
gabled-roof street with weather sign, Nordic aurora forest.

Usage: python3 scripts/news-art-2026-07c.py public/images/news
"""
import importlib.util, math, os, random, sys

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("june_art", os.path.join(_here, "news-art-2026-06.py"))
_m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_m)
W, H, t, P, poly, svg, lg, rg, star, SHADOW, BLUR = _m.W, _m.H, _m.t, _m.P, _m.poly, _m.svg, _m.lg, _m.rg, _m.star, _m.SHADOW, _m.BLUR


def arc_seg(cx, cy, r0, r1, a0, a1):
    a0, a1 = math.radians(a0), math.radians(a1)
    p = lambda r, a: (cx + r * math.cos(a), cy + r * math.sin(a))
    x0, y0 = p(r1, a0); x1, y1 = p(r1, a1); x2, y2 = p(r0, a1); x3, y3 = p(r0, a0)
    return f'M{x0:.1f} {y0:.1f} A{r1} {r1} 0 0 1 {x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f} A{r0} {r0} 0 0 0 {x3:.1f} {y3:.1f} Z'


# ---------------------------------------------------------------------------------------------
# 1 EU June: stained-glass rose window, a quarter of it glowing sun-gold
def rose():
    d = (lg("stone", [(0, "#3a3430"), (1, "#1d1a18")]) + rg("halo", [(0, "#ffd56b", .5), (1, "#ffd56b", 0)])
         + rg("gold", [(0, "#fff1b0"), (.6, "#ffc93c"), (1, "#e08a12")]) + rg("blueG", [(0, "#5e7fc2"), (1, "#1e2f63")])
         + rg("redG", [(0, "#b8475a"), (1, "#5c1626")]) + rg("greenG", [(0, "#5aa37c"), (1, "#1f4d36")]) + SHADOW + BLUR)
    b = [f'<rect width="{W}" height="{H}" fill="url(#stone)"/>']
    # masonry blocks
    for row in range(0, 14):
        y = row * 48
        off = 0 if row % 2 else 60
        for col in range(-1, 11):
            b.append(f'<rect x="{col * 120 + off}" y="{y}" width="118" height="46" fill="none" stroke="#4a433d" stroke-width="2"/>')
    cx, cy, R = 430, 315, 270
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{R + 60}" fill="url(#halo)"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{R + 18}" fill="#2a2522" stroke="#6b6158" stroke-width="6" filter="url(#sh)"/>')
    n = 12
    others = ["url(#blueG)", "url(#redG)", "url(#greenG)", "url(#blueG)", "url(#redG)", "url(#blueG)", "url(#greenG)", "url(#redG)", "url(#blueG)"]
    for i in range(n):
        a0, a1 = -90 + i * 30, -90 + (i + 1) * 30
        sunny = i < 3
        for r0, r1 in [(70, 165), (170, R)]:
            fill = "url(#gold)" if sunny else others[(i + (r0 > 100)) % len(others)]
            b.append(f'<path d="{arc_seg(cx, cy, r0, r1, a0 + 1.2, a1 - 1.2)}" fill="{fill}" stroke="#141110" stroke-width="7" opacity="{1 if sunny else .78}"/>')
        # trefoil circles in outer ring
        am = math.radians((a0 + a1) / 2)
        b.append(f'<circle cx="{cx + 218 * math.cos(am):.1f}" cy="{cy + 218 * math.sin(am):.1f}" r="22" fill="none" stroke="#141110" stroke-width="5"/>')
    # centre sun medallion
    b.append(f'<circle cx="{cx}" cy="{cy}" r="64" fill="url(#gold)" stroke="#141110" stroke-width="7"/>')
    for k in range(12):
        a = math.radians(k * 30)
        b.append(f'<line x1="{cx + 30 * math.cos(a):.1f}" y1="{cy + 30 * math.sin(a):.1f}" x2="{cx + 52 * math.cos(a):.1f}" y2="{cy + 52 * math.sin(a):.1f}" stroke="#8a4b07" stroke-width="4" stroke-linecap="round"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="24" fill="#ffe27a" stroke="#8a4b07" stroke-width="3"/>')
    # light beams falling right
    b.append(poly([(cx + 160, cy - 230), (1200, 120), (1200, 520), (cx + 240, cy - 60)], "#ffd56b", 'opacity=".08"'))
    # right panel
    x = 800
    b.append(t(x, 170, "EU · JUNE 2026", 18, "#ffd56b", 800, ls=3))
    b.append(t(x, 250, "25%", 88, "#fff3c4", 800))
    b.append(t(x, 285, "of electricity from solar", 20, "#e9e1d6", 600))
    b.append(f'<line x1="{x}" y1="315" x2="{x + 320}" y2="315" stroke="#6b6158" stroke-width="2"/>')
    b.append(t(x, 360, "52 TWh", 40, "#fff", 800))
    b.append(t(x, 388, "record month · largest source", 16, "#c9bfb2", 600))
    b.append(t(x, 450, "&#8364;20 bn", 40, "#fff", 800))
    b.append(t(x, 478, "gas imports avoided since March", 16, "#c9bfb2", 600))
    b.append(t(x, 590, "DATA: EMBER · SOLARPOWER EUROPE", 12, "#8f857a", 700, ls=2))
    return svg("".join(b), d, "Illustration: a stained-glass rose window set in stone, divided into twelve segments, with the top three segments, a quarter of the window, glowing sun-gold, beside figures of 25 percent and 52 TWh of EU solar power in June 2026 and 20 billion euros of gas imports avoided")


# ---------------------------------------------------------------------------------------------
# 2 LONGi tandem: glowing cross-section, light split between the two sub-cells, record scale
def tandem():
    d = (lg("bg", [(0, "#07080f"), (1, "#121530")]) + lg("pero", [(0, "#c98bff"), (1, "#6a2bd1")], x2=1, y2=0)
         + lg("si", [(0, "#2a5cc9"), (1, "#0f2a6b")], x2=1, y2=0) + lg("glass", [(0, "#dff3ff", .55), (1, "#9fd4ff", .25)])
         + lg("beam", [(0, "#ffffff", .9), (1, "#ffffff", 0)]) + SHADOW + BLUR)
    b = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>']
    for i in range(40):
        r = random.Random(100 + i)
        b.append(f'<circle cx="{r.randint(0, 1200)}" cy="{r.randint(0, 630)}" r="1" fill="#8aa0ff" opacity="{r.uniform(.1, .4):.2f}"/>')
    # stack (cross-section)
    sx, sw = 110, 520
    layers = [(232, 24, "url(#glass)", "front contact / glass", "#0c1024"),
              (256, 70, "url(#pero)", "PEROVSKITE TOP CELL · blue-green light", "#fff"),
              (326, 14, "#d6d9e8", "recombination layer", "#0c1024"),
              (340, 120, "url(#si)", "SILICON BOTTOM CELL · red / infrared light", "#fff"),
              (460, 18, "#8a8fa3", "rear contact", "#0c1024")]
    for y, h, f, lab, tc in layers:
        b.append(f'<rect x="{sx}" y="{y}" width="{sw}" height="{h}" fill="{f}" stroke="#05060b" stroke-width="1.5"/>')
    # incoming white beam and spectrum fan
    b.append(poly([(40, 40), (90, 30), (330, 215), (300, 230)], "url(#beam)", 'opacity=".9"'))
    cols = ["#7b3cff", "#3d6bff", "#27c3ff", "#36d67a", "#ffd23a", "#ff8a2a", "#ff3b3b"]
    for i, c in enumerate(cols):
        x0 = 320
        x1 = 150 + i * 68
        depth = 292 if i < 3 else 400  # short wavelengths stop in top cell, long ones go to silicon
        b.append(f'<line x1="{x0}" y1="222" x2="{x1}" y2="{depth}" stroke="{c}" stroke-width="7" stroke-linecap="round" opacity=".75"/>')
        b.append(f'<circle cx="{x1}" cy="{depth}" r="9" fill="{c}" filter="url(#blur)" opacity=".9"/>')
    # texture pyramids on silicon top
    for k in range(0, sw - 29, 30):
        b.append(poly([(sx + k, 340), (sx + k + 15, 330), (sx + k + 30, 340)], "#1d48a8", 'opacity=".8"'))
    for y, h, f, lab, tc in layers:
        if h > 20:
            tw = len(lab) * 8.6
            b.append(f'<rect x="{sx + sw - 22 - tw:.0f}" y="{y + h / 2 - 13:.0f}" width="{tw + 14:.0f}" height="24" rx="5" fill="#05060b" fill-opacity=".55"/>')
            b.append(t(sx + sw - 14, y + h / 2 + 5, lab, 13, "#fff", 800, "end", 1.5))
    b.append(t(sx, 515, "2-TERMINAL TANDEM · CERTIFIED BY ESTI", 14, "#9fb0e8", 800, ls=3))
    # record scale
    gx, top, bot = 960, 90, 560
    vmin, vmax = 25, 45
    ys = lambda v: bot - (v - vmin) / (vmax - vmin) * (bot - top)
    b.append(f'<rect x="{gx - 10}" y="{top}" width="20" height="{bot - top}" rx="10" fill="#1b1f3d" stroke="#3a4070"/>')
    b.append(f'<rect x="{gx - 10}" y="{ys(35.5):.1f}" width="20" height="{bot - ys(35.5):.1f}" rx="10" fill="url(#pero)"/>')
    for v in range(25, 46, 5):
        b.append(f'<line x1="{gx - 22}" y1="{ys(v):.1f}" x2="{gx - 12}" y2="{ys(v):.1f}" stroke="#5b6296" stroke-width="2"/>' + t(gx - 30, ys(v) + 5, f"{v}%", 13, "#7c84b8", 700, "end"))
    marks = [(43, "≈43% theoretical limit", "#7c84b8"), (35.2, "35.2% previous record", "#a7b0e0")]
    for v, lab, c in marks:
        b.append(f'<line x1="{gx + 12}" y1="{ys(v):.1f}" x2="{gx + 40}" y2="{ys(v):.1f}" stroke="{c}" stroke-width="2" stroke-dasharray="4 3"/>' + t(gx + 46, ys(v) + 5, lab, 13, c, 600))
    b.append(f'<circle cx="{gx}" cy="{ys(35.5):.1f}" r="15" fill="#c98bff" fill-opacity=".35"/><circle cx="{gx}" cy="{ys(35.5):.1f}" r="9" fill="#fff"/>')
    b.append(t(gx - 50, ys(35.5) - 40, "35.5%", 56, "#ffffff", 800, "end"))
    b.append(t(gx - 50, ys(35.5) - 12, "LONGi · 14 July 2026", 14, "#c9b6ff", 700, "end"))
    return svg("".join(b), d, "Illustration: a glowing cross-section of a perovskite-silicon tandem solar cell, with white light split into a spectrum so that blue-green rays stop in the purple perovskite top cell and red rays reach the blue silicon bottom cell, beside a vertical efficiency scale marking 35.5 percent above the previous 35.2 percent record")


# ---------------------------------------------------------------------------------------------
# 3 Steel River: WPA-style screen-print poster
def wpa():
    cream, ink, rust, teal, mus = "#f1e4c8", "#22303a", "#b5532c", "#2f6f6a", "#e3a33b"
    d = lg("skyP", [(0, mus), (1, "#f0c46a")]) + SHADOW
    d += '<clipPath id="inner"><rect x="36" y="36" width="1128" height="558"/></clipPath>'
    b = [f'<rect width="{W}" height="{H}" fill="{cream}"/>', '<g clip-path="url(#inner)">']
    # poster border
    # sky with sunrays
    b.append(f'<rect x="36" y="36" width="1128" height="300" fill="url(#skyP)"/>')
    sx, sy = 600, 336
    for k in range(18):
        a0 = math.radians(180 + k * 10)
        a1 = math.radians(180 + k * 10 + 5)
        b.append(poly([(sx, sy), (sx + 900 * math.cos(a0), sy + 900 * math.sin(a0)), (sx + 900 * math.cos(a1), sy + 900 * math.sin(a1))], "#f6d88f", 'opacity=".55"'))
    b.append(f'<circle cx="{sx}" cy="{sy}" r="90" fill="{rust}"/>')
    # clip everything to poster area
    # flat delta land
    b.append(f'<rect x="36" y="336" width="1128" height="258" fill="{teal}"/>')
    # river (Mississippi) winding
    b.append(f'<path d="M36 420 C 200 380, 330 470, 520 430 S 860 360, 1164 410 L1164 440 C 880 400, 700 470, 520 465 S 200 420, 36 455 Z" fill="#9fc6c0"/>')
    # solar rows in perspective
    for r in range(7):
        y = 470 + r * 18
        shrink = r * 10
        for c in range(14):
            x = 60 + c * 78 + (r % 2) * 20
            b.append(poly([(x + shrink * .1, y), (x + 62, y), (x + 70, y + 12), (x + 8, y + 12)], ink))
            b.append(f'<line x1="{x + 4}" y1="{y + 6}" x2="{x + 66}" y2="{y + 6}" stroke="{cream}" stroke-width=".8" opacity=".5"/>')
    # battery containers
    for i in range(6):
        b.append(f'<rect x="{820 + i * 52}" y="386" width="46" height="26" fill="{cream}" stroke="{ink}" stroke-width="3"/>')
        b.append(f'<line x1="{830 + i * 52}" y1="392" x2="{830 + i * 52}" y2="406" stroke="{ink}" stroke-width="2"/>')
    b.append('</g>')
    b.append(f'<rect x="24" y="24" width="1152" height="582" fill="none" stroke="{ink}" stroke-width="6"/>')
    # steel I-beam across the top as a banner
    bx, by, bw = 120, 70, 960
    b.append(f'<g filter="url(#sh)"><rect x="{bx}" y="{by}" width="{bw}" height="16" fill="{ink}"/><rect x="{bx}" y="{by + 92}" width="{bw}" height="16" fill="{ink}"/>'
             f'<rect x="{bx + 40}" y="{by + 16}" width="{bw - 80}" height="76" fill="{rust}"/></g>')
    for k in range(0, bw, 80):
        b.append(f'<circle cx="{bx + 20 + k}" cy="{by + 8}" r="3.5" fill="{cream}"/><circle cx="{bx + 20 + k}" cy="{by + 100}" r="3.5" fill="{cream}"/>')
    b.append(t(600, by + 70, "STEEL RIVER · ARKANSAS", 46, cream, 800, "middle", 6))
    # numbers plaque
    b.append(f'<rect x="360" y="214" width="480" height="74" fill="{cream}" stroke="{ink}" stroke-width="4"/>')
    b.append(t(600, 252, "2.5 GW SOLAR + 2.9 GWh STORAGE", 22, ink, 800, "middle", 1.5))
    b.append(t(600, 276, "BY 2029 · US-MADE MODULES &amp; STEEL", 13, rust, 800, "middle", 3))
    b.append(t(1150, 582, "MISSISSIPPI COUNTY", 12, cream, 800, "end", 3))
    return svg("".join(b), d, "Illustration in the style of a 1930s screen-printed public works poster: a rising sun with rays over a flat river delta, rows of solar panels and battery containers beside a winding river, under a steel I-beam banner reading Steel River Arkansas and a plaque reading 2.5 GW solar plus 2.9 GWh storage by 2029")


# ---------------------------------------------------------------------------------------------
# 4 Germany H1: a street of gabled roofs covered in PV, a weather sign for 2027
def street():
    d = (lg("skyS", [(0, "#8ec5ea"), (1, "#d9eef8")]) + lg("pvS", [(0, "#2b4c8f"), (1, "#162a57")], x2=1, y2=1)
         + lg("cloud", [(0, "#5c6675"), (1, "#3a4250")]) + SHADOW)
    b = [f'<rect width="{W}" height="{H}" fill="url(#skyS)"/>']
    b.append('<circle cx="170" cy="120" r="54" fill="#ffd34d"/>')
    for k in range(12):
        a = math.radians(k * 30)
        b.append(f'<line x1="{170 + 66 * math.cos(a):.0f}" y1="{120 + 66 * math.sin(a):.0f}" x2="{170 + 84 * math.cos(a):.0f}" y2="{120 + 84 * math.sin(a):.0f}" stroke="#ffd34d" stroke-width="5" stroke-linecap="round"/>')
    # storm cloud on the right horizon, labelled 2027
    b.append(f'<g filter="url(#sh)"><ellipse cx="1010" cy="140" rx="120" ry="48" fill="url(#cloud)"/><ellipse cx="940" cy="118" rx="70" ry="48" fill="url(#cloud)"/><ellipse cx="1070" cy="105" rx="64" ry="50" fill="url(#cloud)"/></g>')
    b.append(t(1005, 152, "EEG 2027", 22, "#e8edf3", 800, "middle", 2))
    for k in range(6):
        b.append(f'<line x1="{930 + k * 30}" y1="190" x2="{920 + k * 30}" y2="215" stroke="#5c6675" stroke-width="3" stroke-linecap="round"/>')
    b.append(poly([(1040, 186), (1022, 222), (1040, 222), (1026, 258), (1064, 212), (1046, 212), (1060, 186)], "#ffd34d"))
    # houses
    pal = ["#e9d8c4", "#d7a77f", "#f1ece2", "#c9b9a6", "#e4c9a8", "#f3e6cf", "#d8c3b0"]
    base = 560
    x = 30
    rnd = random.Random(4)
    i = 0
    while x < 1180:
        w = rnd.choice([130, 150, 170])
        h = rnd.choice([170, 190, 210])
        top = base - h
        col = pal[i % len(pal)]
        b.append(f'<rect x="{x}" y="{top}" width="{w}" height="{h}" fill="{col}" stroke="#5a4636" stroke-width="2"/>')
        # half-timbering on some
        if i % 3 == 0:
            for k in range(1, 4):
                b.append(f'<line x1="{x + k * w / 4}" y1="{top}" x2="{x + k * w / 4}" y2="{base}" stroke="#5a4636" stroke-width="4"/>')
            b.append(f'<line x1="{x}" y1="{top + h / 2}" x2="{x + w}" y2="{top + h / 2}" stroke="#5a4636" stroke-width="4"/>')
            b.append(f'<line x1="{x}" y1="{top}" x2="{x + w / 4}" y2="{top + h / 2}" stroke="#5a4636" stroke-width="3"/>')
        # roof seen from the eave side: a trapezoid facing the viewer, covered with a PV grid
        rh = h * .42
        rx0, rx1, inset = x - 10, x + w + 10, 18
        b.append(poly([(rx0, top), (rx1, top), (rx1 - inset, top - rh), (rx0 + inset, top - rh)], "#9b3d2e", 'stroke="#5a4636" stroke-width="2"'))
        b.append(f'<rect x="{rx0 + inset - 4}" y="{top - rh - 6}" width="{rx1 - rx0 - 2 * inset + 8}" height="7" fill="#7a2f23"/>')
        if i % 4 != 2:  # most roofs carry PV
            rows, cols = 3, 4
            for r in range(rows):
                f0 = .12 + r * .28
                f1 = f0 + .24
                def edge(f):
                    return rx0 + inset * f + 10, rx1 - inset * f - 10, top - rh * f
                l0, r0_, y0 = edge(f0)
                l1, r1_, y1 = edge(f1)
                for c in range(cols):
                    g0, g1 = c / cols + .015, (c + 1) / cols - .015
                    q = [(l0 + (r0_ - l0) * g0, y0), (l0 + (r0_ - l0) * g1, y0), (l1 + (r1_ - l1) * g1, y1), (l1 + (r1_ - l1) * g0, y1)]
                    b.append(poly(q, "url(#pvS)", 'stroke="#e8eef8" stroke-width="1"'))
        else:  # chimney on the odd roof without PV
            b.append(f'<rect x="{x + w * .7:.0f}" y="{top - rh - 22:.0f}" width="18" height="30" fill="#7a2f23"/>')
        # windows
        for wx in (x + w * .2, x + w * .6):
            b.append(f'<rect x="{wx:.0f}" y="{top + 30}" width="{w * .2:.0f}" height="34" fill="#a9cbe3" stroke="#5a4636" stroke-width="2"/>')
        b.append(f'<rect x="{x + w * .42:.0f}" y="{base - 56}" width="{w * .16:.0f}" height="56" fill="#6e4b33"/>')
        x += w + 18
        i += 1
    b.append(f'<rect x="0" y="{base}" width="{W}" height="{H - base}" fill="#7a8a5a"/>')
    # big figures
    b.append(f'<rect x="380" y="40" width="440" height="150" rx="16" fill="#ffffff" fill-opacity=".88" filter="url(#sh)"/>')
    b.append(t(600, 104, "+7.4 GW", 58, "#162a57", 800, "middle"))
    b.append(t(600, 140, "GERMANY · FIRST HALF 2026 · +9%", 17, "#9b3d2e", 800, "middle", 2))
    b.append(t(600, 168, "about 125 GW installed · target 215 GW by 2030", 14, "#4a5568", 600, "middle"))
    b.append(t(600, 605, "DATA: BSW-SOLAR · BUNDESNETZAGENTUR", 12, "#eef2e4", 800, "middle", 3))
    return svg("".join(b), d, "Illustration: a sunny street of German gabled houses, some half-timbered, with solar panels on their red roofs, a sign reading plus 7.4 GW in the first half of 2026, and a dark storm cloud with lightning on the horizon labelled EEG 2027")


# ---------------------------------------------------------------------------------------------
# 5 Trina / OX2 Sweden: aurora over a snowy pine forest with battery containers in a clearing
def aurora():
    d = (lg("night", [(0, "#03101f"), (1, "#0c2a3f")]) + lg("au1", [(0, "#38f5a4", 0), (.5, "#38f5a4", .55), (1, "#38f5a4", 0)], x2=1, y2=0)
         + lg("au2", [(0, "#8b5cf6", 0), (.5, "#8b5cf6", .45), (1, "#8b5cf6", 0)], x2=1, y2=0) + lg("snow", [(0, "#e8f1fb"), (1, "#b9cbe0")])
         + lg("box", [(0, "#f4f6f8"), (1, "#c7cfd8")]) + SHADOW + '<filter id="ablur" x="-10%" y="-200%" width="120%" height="500%"><feGaussianBlur stdDeviation="18"/></filter>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#night)"/>']
    for i in range(90):
        r = random.Random(300 + i)
        b.append(f'<circle cx="{r.randint(0, 1200)}" cy="{r.randint(0, 300)}" r="{r.choice([.8, 1, 1.4])}" fill="#fff" opacity="{r.uniform(.3, .9):.2f}"/>')
    # aurora curtains
    for k, (yy, amp, grad) in enumerate([(130, 70, "au1"), (190, 55, "au2"), (95, 45, "au1")]):
        path = f"M-50 {yy} " + " ".join(f"Q {x + 75} {yy + (amp if (x // 150) % 2 else -amp)}, {x + 150} {yy}" for x in range(-50, 1250, 150))
        b.append(f'<path d="{path}" fill="none" stroke="url(#{grad})" stroke-width="{70 - k * 15}" filter="url(#ablur)" opacity=".9"/>')
    # mountains (Sälen fells)
    b.append(poly([(0, 380), (180, 290), (330, 350), (520, 260), (720, 340), (900, 280), (1200, 360), (1200, 630), (0, 630)], "#1c3b52"))
    b.append(poly([(470, 290), (520, 260), (570, 288), (545, 284), (520, 296), (495, 286)], "#dce8f4"))
    b.append(poly([(860, 300), (900, 280), (940, 302), (915, 298), (900, 306)], "#dce8f4"))
    # snow ground
    b.append(f'<path d="M0 470 C 300 440, 600 455, 1200 440 L1200 630 L0 630 Z" fill="url(#snow)"/>')

    def pine(x, y, s, c="#0f2b25"):
        out = [f'<rect x="{x - 2 * s}" y="{y}" width="{4 * s}" height="{14 * s}" fill="#3a2a1e"/>']
        for k in range(4):
            w = (26 - k * 5) * s
            yy = y - k * 16 * s
            out.append(poly([(x - w, yy + 4 * s), (x, yy - 26 * s), (x + w, yy + 4 * s)], c))
            out.append(poly([(x - w * .6, yy - 2 * s), (x, yy - 26 * s), (x + w * .5, yy - 4 * s)], "#e8f1fb", 'opacity=".55"'))
        return "".join(out)
    rnd = random.Random(9)
    for i in range(26):
        x = rnd.randint(0, 1200)
        if 380 < x < 860:
            continue
        b.append(pine(x, rnd.randint(440, 470), rnd.uniform(1.2, 1.9)))
    # battery containers in clearing (isometric-ish rows)
    for r in range(3):
        for c in range(5):
            x = 430 + c * 82 + r * 26
            y = 470 + r * 34
            b.append(f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="72" height="26" fill="url(#box)" stroke="#5f6b78" stroke-width="1.5"/>'
                     f'<rect x="{x}" y="{y - 6}" width="72" height="7" fill="#ffffff"/></g>')
            for v in range(3):
                b.append(f'<line x1="{x + 14 + v * 20}" y1="{y + 5}" x2="{x + 14 + v * 20}" y2="{y + 21}" stroke="#8b97a5" stroke-width="2"/>')
            b.append(f'<circle cx="{x + 64}" cy="{y + 8}" r="2.5" fill="#38f5a4"/>')
    for i in range(14):
        r = random.Random(500 + i)
        b.append(pine(r.choice([r.randint(20, 360), r.randint(880, 1180)]), r.randint(560, 610), r.uniform(1.6, 2.4), "#0b2420"))
    # label
    b.append(f'<rect x="40" y="36" width="380" height="112" rx="12" fill="#03101f" fill-opacity=".55" stroke="#38f5a4" stroke-opacity=".5"/>')
    b.append(t(60, 74, "FAGERÅSEN · SWEDEN", 16, "#38f5a4", 800, ls=3))
    b.append(t(60, 118, "50 MW / 209 MWh", 36, "#ffffff", 800))
    b.append(t(60, 138, "Trina Storage for OX2 · online mid-2027", 13, "#b9cbe0", 600))
    return svg("".join(b), d, "Illustration: green and violet northern lights over snowy fells and a pine forest in Sweden, with rows of white battery containers in a snow-covered clearing and a label reading Fageråsen, 50 MW / 209 MWh")


ART = {
    "eu-solar-quarter-of-power-june-2026-gas-savings": rose,
    "longi-35-5-percent-perovskite-silicon-tandem-cell-record": tandem,
    "google-cypress-creek-steel-river-largest-us-solar-project": wpa,
    "germany-solar-h1-2026-7-4-gw-bsw-warns-eeg-reform": street,
    "trina-storage-ox2-fagerasen-sweden-battery-project": aurora,
}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    os.makedirs(out, exist_ok=True)
    for name, fn in ART.items():
        with open(os.path.join(out, f"{name}.svg"), "w") as f:
            f.write(fn())
    print("ok", len(ART))
