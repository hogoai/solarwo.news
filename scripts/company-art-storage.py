#!/usr/bin/env python3
"""Concept illustrations for the Fox ESS and Fronius company profiles (1200x630 SVG).
No logos or third-party artwork: every shape is drawn here. Helpers come from company-art.py.

Usage: python3 scripts/company-art-storage.py public/images/companies
"""
import importlib.util, math, os, random, sys

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("company_art", os.path.join(_here, "company-art.py"))
_m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_m)
W, H, svg, lin, rad, poly, text, grain, GRAIN = _m.W, _m.H, _m.svg, _m.lin, _m.rad, _m.poly, _m.text, _m.grain, _m.GRAIN


# Fox ESS: a battery stack and hybrid inverter on a house wall, export arcs from Wenzhou to a dotted world
def foxess():
    d = (lin("bg", [(0, "#061a24"), (1, "#0d3341")], 0, 0, 1, 1) + rad("glow", [(0, "#ff8a3d", .45), (1, "#ff8a3d", 0)])
         + lin("mod", [(0, "#f4f6f8"), (1, "#c4ccd6")], 0, 0, 1, 0) + lin("pv", [(0, "#2d5ab0"), (1, "#122a5e")], 0, 0, 1, 1) + grain())
    b = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>']
    # dotted world (abstract continents as dot clusters)
    rnd = random.Random(11)
    blobs = [(300, 170, 150, 70), (360, 300, 70, 90), (560, 160, 110, 60), (600, 300, 80, 100), (790, 190, 190, 90), (940, 380, 70, 40)]
    for cx, cy, rx, ry in blobs:
        for _ in range(int(rx * ry / 55)):
            a, r = rnd.uniform(0, 2 * math.pi), math.sqrt(rnd.random())
            x, y = cx + r * rx * math.cos(a), cy + r * ry * math.sin(a)
            b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2.6" fill="#3f7f8f" opacity=".55"/>')
    # Wenzhou origin and export arcs
    ox, oy = 870, 215
    b.append(f'<circle cx="{ox}" cy="{oy}" r="60" fill="url(#glow)"/><circle cx="{ox}" cy="{oy}" r="8" fill="#ff8a3d"/>')
    b.append(text(ox + 14, oy - 14, "WENZHOU", 12, "#ffb37a", 800, ls=0.15))
    for tx, ty in [(560, 150), (520, 175), (300, 165), (330, 300), (950, 390), (610, 330), (240, 140)]:
        mx, my = (ox + tx) / 2, min(oy, ty) - 90
        b.append(f'<path d="M{ox} {oy} Q{mx:.0f} {my:.0f} {tx} {ty}" fill="none" stroke="#ff8a3d" stroke-width="2" stroke-dasharray="6 6" opacity=".8"/>')
        b.append(f'<circle cx="{tx}" cy="{ty}" r="5" fill="#ffd2a8"/>')
    # house wall with inverter and battery stack (foreground)
    b.append(f'<rect y="470" width="{W}" height="160" fill="#04121a"/>')
    hx = 60
    b.append(f'<rect x="{hx}" y="360" width="330" height="270" fill="#e9e4da"/>')
    b.append(poly([(hx - 20, 360), (hx + 165, 250), (hx + 350, 360)], "#2b3440"))
    for k in range(4):  # PV on roof
        x0 = hx + 40 + k * 65
        b.append(poly([(x0, 345 - k * 0), (x0 + 58, 345), (x0 + 58 + 0, 312 + abs(k - 1.5) * 8), (x0, 312 + abs(k - 1.5) * 8)], "url(#pv)", 'stroke="#c9d6f5" stroke-width="1"'))
    ix = hx + 200
    b.append(f'<rect x="{ix}" y="400" width="80" height="62" rx="6" fill="url(#mod)" stroke="#6b7685"/><circle cx="{ix + 62}" cy="{418}" r="4" fill="#ff8a3d"/>')
    for k in range(5):
        b.append(f'<rect x="{ix}" y="{470 + k * 30}" width="80" height="26" rx="4" fill="url(#mod)" stroke="#6b7685"/>')
        b.append(f'<line x1="{ix + 10}" y1="{483 + k * 30}" x2="{ix + 50}" y2="{483 + k * 30}" stroke="#9aa5b4" stroke-width="2"/>')
    b.append(f'<path d="M{ix + 40} 400 C {ix + 40} 360, {ix - 40} 360, {ix - 60} 345" fill="none" stroke="#ff8a3d" stroke-width="3" opacity=".8"/>')
    b.append(text(470, 520, "HYBRID INVERTERS · HOME BATTERIES · C&amp;I STORAGE", 14, "#e7f2f5", 700, ls=0.12))
    b.append(text(470, 552, "Founded 2019 · sells in 70+ countries", 14, "#8fb7c2", 500, ls=0.04))
    b.append(GRAIN)
    return svg("".join(b), d, "A stack of battery modules and a hybrid inverter on a house wall, with energy flowing from a rooftop to a world map of export markets")


# Fronius: Alpine valley with chalets, rooftop PV, an inverter and battery tower, and a factory by the river
def fronius():
    d = (lin("sky", [(0, "#f6d9a8"), (0.55, "#f2b880"), (1, "#c98b6a")]) + lin("mtn", [(0, "#6d7f99"), (1, "#3d4c63")])
         + lin("mtn2", [(0, "#8a9bb3"), (1, "#5a6b84")]) + lin("pv", [(0, "#24427d"), (1, "#0f2350")], 0, 0, 1, 1)
         + lin("meadow", [(0, "#7a9a58"), (1, "#4f6e3a")]) + lin("tower", [(0, "#f5f6f7"), (1, "#c8cdd4")], 0, 0, 1, 0) + grain())
    b = [f'<rect width="{W}" height="{H}" fill="url(#sky)"/>', '<circle cx="930" cy="150" r="58" fill="#fff3d6" opacity=".9"/>']
    b.append(poly([(0, 330), (150, 170), (260, 260), (420, 110), (560, 250), (700, 150), (860, 270), (1000, 140), (1200, 300), (1200, 630), (0, 630)], "url(#mtn2)"))
    for px, py in [(420, 110), (700, 150), (1000, 140), (150, 170)]:
        b.append(poly([(px - 36, py + 34), (px, py), (px + 34, py + 32), (px + 14, py + 26), (px, py + 36), (px - 14, py + 26)], "#f8f6f2"))
    b.append(poly([(0, 400), (220, 300), (380, 370), (600, 280), (820, 380), (1000, 310), (1200, 380), (1200, 630), (0, 630)], "url(#mtn)"))
    b.append(f'<path d="M0 470 C 300 430, 700 450, 1200 430 L1200 630 L0 630 Z" fill="url(#meadow)"/>')
    # river and factory in the valley
    b.append(f'<path d="M700 630 C 760 560, 880 540, 1200 520 L1200 548 C 900 566, 800 590, 760 630 Z" fill="#9cc3d6"/>')
    fx, fy = 860, 440
    b.append(f'<rect x="{fx}" y="{fy}" width="230" height="70" fill="#eef0f2" stroke="#6b7280"/>')
    for k in range(4):
        b.append(poly([(fx + k * 57.5, fy), (fx + k * 57.5 + 57.5, fy), (fx + k * 57.5 + 57.5, fy - 22)], "#d5d9de", 'stroke="#6b7280"'))
    for k in range(9):
        b.append(f'<rect x="{fx + 12 + k * 24}" y="{fy + 26}" width="16" height="12" fill="#5b88b8"/>')
    b.append(text(fx + 115, fy + 62, "EUROPEAN PRODUCTION", 12, "#1f2a3a", 800, "middle", ls=0.12))
    # chalets with PV, inverter and battery tower
    def chalet(x, base, w, h, battery=False):
        out = [f'<rect x="{x}" y="{base - h}" width="{w}" height="{h}" fill="#f1e6d2" stroke="#6a4b33" stroke-width="2"/>',
               f'<rect x="{x}" y="{base - h}" width="{w}" height="{h * .45:.0f}" fill="#a8693f" opacity=".85"/>']
        for k in range(1, 6):
            out.append(f'<line x1="{x + k * w / 6:.0f}" y1="{base - h}" x2="{x + k * w / 6:.0f}" y2="{base - h + h * .45:.0f}" stroke="#6a4b33" stroke-width="2"/>')
        out.append(f'<rect x="{x - 4}" y="{base - h * .56:.0f}" width="{w + 8}" height="8" fill="#6a4b33"/>')
        rh = w * .32
        out.append(poly([(x - 26, base - h), (x + w / 2, base - h - rh), (x + w + 26, base - h)], "#4a3426"))
        # PV on visible roof face as a band
        for k in range(5):
            u0, u1 = .1 + k * .17, .1 + k * .17 + .15
            L = (x - 26 + (w / 2 + 26) * 0, base - h)
            def p(u, side):
                if side == 0:
                    return (x - 18 + (w / 2 + 18) * u * 0 + (w + 36) * u, base - h - 6)
            out.append(poly([(x - 14 + (w + 28) * u0, base - h - 6), (x - 14 + (w + 28) * u1, base - h - 6),
                             (x - 14 + (w + 28) * u1 + (w / 2 - (x - 14 + (w + 28) * u1 - x)) * .45, base - h - rh * .55),
                             (x - 14 + (w + 28) * u0 + (w / 2 - (x - 14 + (w + 28) * u0 - x)) * .45, base - h - rh * .55)], "url(#pv)", 'stroke="#d6e1f5" stroke-width="1"'))
        for wx in (x + w * .18, x + w * .62):
            out.append(f'<rect x="{wx:.0f}" y="{base - h * .4:.0f}" width="{w * .2:.0f}" height="{h * .2:.0f}" fill="#ffe3a3" stroke="#6a4b33" stroke-width="2"/>')
        if battery:
            bx = x + w + 14
            out.append(f'<rect x="{bx}" y="{base - 150}" width="44" height="34" rx="4" fill="#d9dde2" stroke="#7a828c"/><circle cx="{bx + 34}" cy="{base - 140}" r="3" fill="#4ade80"/>')
            for k in range(4):
                out.append(f'<rect x="{bx}" y="{base - 108 + k * 27}" width="44" height="24" rx="3" fill="url(#tower)" stroke="#7a828c"/>')
        return "".join(out)
    b.append(chalet(90, 560, 220, 150, battery=True))
    b.append(chalet(440, 520, 160, 110))
    b.append(chalet(650, 480, 120, 80))
    b.append(text(40, 60, "PETTENBACH · UPPER AUSTRIA · SINCE 1945", 15, "#5a3b28", 800, ls=0.14))
    b.append(text(40, 86, "Inverters since 1995 · Reserva battery since 2025", 14, "#5a3b28", 500, op=.85, ls=0.03))
    b.append(GRAIN)
    return svg("".join(b), d, "An Alpine village with rooftop solar, an inverter and a battery tower on a house wall, and a factory in the valley")


ART = {"fox-ess": foxess, "fronius": fronius}
if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    os.makedirs(out, exist_ok=True)
    for name, fn in ART.items():
        with open(os.path.join(out, f"{name}.svg"), "w") as f:
            f.write(fn())
    print("ok", len(ART))
