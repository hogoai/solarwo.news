#!/usr/bin/env python3
"""Own cover illustrations for the June/July 2026 storage reviews.
Styles: chemistry-lab glassware (energy in vs out), night-time blackout street with one lit house.

Usage: python3 scripts/review-art-2026-06b.py public/images/news
"""
import importlib.util, math, os, random, sys

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("june_art", os.path.join(_here, "news-art-2026-06.py"))
_m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_m)
W, H, t, P, poly, svg, lg, rg, SHADOW, BLUR = _m.W, _m.H, _m.t, _m.P, _m.poly, _m.svg, _m.lg, _m.rg, _m.SHADOW, _m.BLUR


def stamp(x, y, col, rot=-8):
    return (f'<g transform="rotate({rot} {x} {y})"><rect x="{x - 78}" y="{y - 30}" width="156" height="60" rx="6" fill="none" stroke="{col}" stroke-width="3.5"/>'
            f'<rect x="{x - 72}" y="{y - 24}" width="144" height="48" rx="4" fill="none" stroke="{col}" stroke-width="1.5"/>'
            + t(x, y + 7, "DESK REVIEW", 17, col, 800, "middle", 2.5) + '</g>')


# ---------------------------------------------------------------------------------------------
def glassware():
    ink, bench = "#16324a", "#d9cdb8"
    d = (lg("wall", [(0, "#eaf3f6"), (1, "#cfe2e8")]) + lg("liq", [(0, "#ffd24a"), (1, "#f29a1d")])
         + lg("glass", [(0, "#ffffff", .55), (1, "#dff1f7", .25)], x2=1, y2=0) + SHADOW)
    b = [f'<rect width="{W}" height="{H}" fill="url(#wall)"/>']
    # tiled lab wall
    for y in range(0, 470, 40):
        b.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#bcd3db" stroke-width="1.5"/>')
    for x in range(0, W, 40):
        b.append(f'<line x1="{x}" y1="0" x2="{x}" y2="470" stroke="#bcd3db" stroke-width="1.5"/>')
    b.append(f'<rect x="0" y="470" width="{W}" height="160" fill="{bench}"/><rect x="0" y="466" width="{W}" height="10" fill="#b9ab92"/>')
    # header
    b.append(t(60, 70, "ENERGY IN, ENERGY OUT", 22, ink, 800, ls=3))
    b.append(t(60, 98, "Home storage, 10 kW class · System Performance Index", 15, ink, 600, op=.75))
    # flask "IN" tilted pouring
    fx, fy = 300, 250
    b.append(f'<g transform="rotate(60 {fx} {fy})" filter="url(#sh)">'
             f'<path d="M{fx - 22} {fy - 120} L{fx - 22} {fy - 40} L{fx - 95} {fy + 90} Q{fx - 105} {fy + 115} {fx - 78} {fy + 115} L{fx + 78} {fy + 115} Q{fx + 105} {fy + 115} {fx + 95} {fy + 90} L{fx + 22} {fy - 40} L{fx + 22} {fy - 120} Z" fill="url(#glass)" stroke="{ink}" stroke-width="3"/>'
             f'<path d="M{fx - 60} {fy + 50} L{fx - 95} {fy + 90} Q{fx - 105} {fy + 115} {fx - 78} {fy + 115} L{fx + 78} {fy + 115} Q{fx + 105} {fy + 115} {fx + 95} {fy + 90} L{fx + 60} {fy + 50} Z" fill="url(#liq)" opacity=".9"/>'
             + t(fx, fy + 95, "IN · 100", 20, ink, 800, "middle") + '</g>')
    # stream
    b.append(f'<path d="M404 190 C 450 185, 520 200, 540 262 L548 380" fill="none" stroke="#f6b52e" stroke-width="12" stroke-linecap="round" opacity=".9"/>')
    # beaker "OUT"
    bx, by, bw, bh = 470, 250, 170, 210
    b.append(f'<g filter="url(#sh)"><path d="M{bx} {by} L{bx} {by + bh} Q{bx} {by + bh + 10} {bx + 10} {by + bh + 10} L{bx + bw - 10} {by + bh + 10} Q{bx + bw} {by + bh + 10} {bx + bw} {by + bh} L{bx + bw} {by} L{bx + bw + 12} {by - 10}" fill="url(#glass)" stroke="{ink}" stroke-width="3"/></g>')
    lvl = by + bh - bh * .97 + 8
    b.append(f'<rect x="{bx + 3}" y="{lvl:.0f}" width="{bw - 6}" height="{by + bh + 7 - lvl:.0f}" rx="6" fill="url(#liq)" opacity=".9"/>')
    for k in range(1, 10):
        yy = by + bh - k * bh / 10
        b.append(f'<line x1="{bx + bw - 30}" y1="{yy:.0f}" x2="{bx + bw - 4}" y2="{yy:.0f}" stroke="{ink}" stroke-width="2"/>')
    b.append(t(bx + bw / 2, by + bh - 70, "97.0", 46, ink, 800, "middle"))
    b.append(t(bx + bw / 2, by + bh - 40, "OUT · SPI %", 14, ink, 800, "middle", 2))
    # drips (losses) into petri dish
    drops = [("2.7", "conversion", 760, 9), ("0.2", "standby", 860, 5), ("0.1", "sizing", 940, 4), ("0.1", "control", 1020, 4)]
    b.append(f'<path d="M640 300 C 700 300, 720 300, 1040 300" fill="none" stroke="{ink}" stroke-width="2" stroke-dasharray="4 6" opacity=".5"/>')
    for val, name, x, r in drops:
        b.append(f'<path d="M{x} {330 - r * 2} Q{x + r} {330} {x} {330 + r} Q{x - r} {330} {x} {330 - r * 2} Z" fill="#c8553d"/>')
        b.append(f'<line x1="{x}" y1="300" x2="{x}" y2="{325 - r * 2}" stroke="#c8553d" stroke-width="1.5" stroke-dasharray="2 4"/>')
        b.append(t(x, 380, f"&#8722;{val}%", 20, "#c8553d", 800, "middle"))
        b.append(t(x, 400, name.upper(), 11, ink, 800, "middle", 1.5))
    b.append(f'<ellipse cx="890" cy="440" rx="200" ry="22" fill="url(#glass)" stroke="{ink}" stroke-width="3"/>')
    b.append(f'<ellipse cx="890" cy="440" rx="120" ry="10" fill="#c8553d" opacity=".55"/>')
    b.append(t(890, 500, "3.0% TOTAL LOSSES · RECORD FOR THE 10 kW CLASS", 15, ink, 800, "middle", 2))
    b.append(stamp(1060, 150, "#c8553d"))
    b.append(t(60, 600, "Data: HTW Berlin / aquu, Stromspeicher-Inspektion 2026 (system E1) · Drawing: solarwo.news", 13, "#5b4c36", 600))
    return svg("".join(b), d, "Illustration: laboratory glassware on a bench, with 100 units of energy poured from a flask labelled in into a beaker labelled out that holds 97, while small drops labelled conversion, standby, sizing and control fall into a dish, next to a stamp reading desk review")


# ---------------------------------------------------------------------------------------------
def blackout():
    d = (lg("nsky", [(0, "#070b1a"), (1, "#1a2140")]) + rg("warm", [(0, "#ffcf6b", .55), (1, "#ffcf6b", 0)])
         + lg("win", [(0, "#ffe9a8"), (1, "#ffb43b")]) + lg("tower", [(0, "#f3f4f6"), (1, "#c9ced6")]) + SHADOW + BLUR)
    b = [f'<rect width="{W}" height="{H}" fill="url(#nsky)"/>']
    for i in range(80):
        r = random.Random(700 + i)
        b.append(f'<circle cx="{r.randint(0, 1200)}" cy="{r.randint(0, 280)}" r="{r.choice([.8, 1.2])}" fill="#fff" opacity="{r.uniform(.2, .7):.2f}"/>')
    # storm clouds and lightning
    for cx, cy, rx in [(220, 90, 140), (380, 70, 110), (980, 80, 160)]:
        b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="40" fill="#252c4a" opacity=".9"/>')
    b.append(poly([(395, 100), (372, 160), (392, 160), (366, 230), (420, 145), (398, 145), (418, 100)], "#cfd8ff", 'opacity=".85"'))
    # dark pylon with cut line
    b.append(f'<path d="M1110 470 L1135 250 L1160 470 M1118 330 L1152 330 M1100 280 L1170 280" fill="none" stroke="#323a5c" stroke-width="5"/>')
    b.append(f'<path d="M1100 280 C 1000 300, 960 300, 900 290" fill="none" stroke="#323a5c" stroke-width="2.5"/>')
    b.append(f'<path d="M900 290 l-14 6 m14 -6 l-4 14" stroke="#ff6b5b" stroke-width="3"/>')
    b.append(t(1080, 230, "GRID DOWN", 14, "#ff6b5b", 800, "middle", 3))
    # street of houses
    base = 500
    b.append(f'<rect x="0" y="{base}" width="{W}" height="{H - base}" fill="#0b0f20"/>')
    houses = [(40, 150, 150, False), (210, 140, 170, False), (370, 200, 210, True), (600, 150, 160, False), (770, 140, 180, False), (930, 150, 150, False)]
    for x, w, h, lit in houses:
        top = base - h
        if lit:
            b.append(f'<circle cx="{x + w / 2}" cy="{top + h / 2}" r="230" fill="url(#warm)"/>')
        wall = "#3b3326" if lit else "#1c2238"
        roof = "#6b3a2a" if lit else "#151a2e"
        b.append(f'<rect x="{x}" y="{top}" width="{w}" height="{h}" fill="{wall}" stroke="#0b0e1c" stroke-width="2"/>')
        b.append(poly([(x - 12, top), (x + w / 2, top - w * .45), (x + w + 12, top)], roof, 'stroke="#0b0e1c" stroke-width="2"'))
        for k, wx in enumerate((x + w * .15, x + w * .58)):
            for wy in (top + 30, top + h * .55):
                fill = "url(#win)" if lit else "#0f1428"
                b.append(f'<rect x="{wx:.0f}" y="{wy:.0f}" width="{w * .27:.0f}" height="34" fill="{fill}" stroke="#0b0e1c" stroke-width="2"/>')
        b.append(f'<rect x="{x + w * .42:.0f}" y="{base - 50}" width="{w * .16:.0f}" height="50" fill="{"#ffcf6b" if lit else "#0f1428"}"/>')
    # battery tower + inverter on the lit house's side
    tx = 590 - 26
    for k in range(4):
        b.append(f'<rect x="{tx - 10}" y="{base - 36 - k * 30}" width="48" height="28" rx="4" fill="url(#tower)" stroke="#6b7280" filter="url(#sh)"/>')
    b.append(f'<rect x="{tx - 8}" y="{base - 196}" width="44" height="34" rx="4" fill="#e5e7eb" stroke="#6b7280"/>')
    b.append(f'<circle cx="{tx + 26}" cy="{base - 179}" r="3.5" fill="#4ade80"/>')
    # three phase lines into house
    for k, col in enumerate(["#ffd36b", "#ffb43b", "#ff9a3b"]):
        b.append(f'<path d="M{tx - 8} {base - 186 + k * 8} C {tx - 30} {base - 186 + k * 8}, {tx - 30} {base - 150 + k * 10}, {570 - 2} {base - 150 + k * 10}" fill="none" stroke="{col}" stroke-width="3"/>')
    b.append(t(tx + 14, base + 30, "L1 · L2 · L3 BACKED UP", 12, "#ffd36b", 800, "middle", 2))
    # label panel
    b.append(f'<rect x="760" y="520" width="400" height="80" rx="10" fill="#0b0f20" stroke="#ffd36b" stroke-opacity=".6"/>')
    b.append(t(780, 552, "WHOLE-HOME BACKUP · THREE-PHASE", 13, "#ffd36b", 800, ls=2))
    b.append(t(780, 584, "SPI 95.3% · 13.2 kWh measured", 22, "#fff", 800))
    b.append(stamp(140, 560, "#ffd36b", -6))
    return svg("".join(b), d, "Illustration: a street at night during a power cut, all houses dark except one that glows warmly, powered by a battery tower and an inverter at its side with three phase lines leading in, under storm clouds, with a cut power line, a label reading SPI 95.3 percent, 13.2 kWh measured, and a stamp reading desk review")


ART = {"fox-ess-pq-h3-ultra-eq3300-review": glassware, "fronius-gen24-plus-reserva-review": blackout}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    os.makedirs(out, exist_ok=True)
    for name, fn in ART.items():
        with open(os.path.join(out, f"{name}.svg"), "w") as f:
            f.write(fn())
    print("ok", len(ART))
