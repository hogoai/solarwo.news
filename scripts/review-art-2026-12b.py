#!/usr/bin/env python3
"""Covers for three December 2026 desk reviews (1200x630 SVG, rendered to JPG).
Original drawings only: no product photos, logos or test seals.
Usage: python3 scripts/review-art-2026-12b.py OUTDIR"""
import importlib.util, math, os, sys

_here = os.path.dirname(os.path.abspath(__file__))


def _load(name, file):
    spec = importlib.util.spec_from_file_location(name, os.path.join(_here, file))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


na = _load("na", "news-art-2026-06.py")
s9 = _load("s9", "news-art-2026-09.py")
t, poly, svg, lg, rg, W, H, SHADOW = na.t, na.poly, na.svg, na.lg, na.rg, na.W, na.H, na.SHADOW
rect, line, panel = s9.rect, s9.line, s9.panel


def stamp(x, y, col, rot=-8):
    return (f'<g transform="rotate({rot} {x} {y})"><rect x="{x - 75}" y="{y - 30}" width="150" height="58" rx="6" fill="none" stroke="{col}" stroke-width="3.5"/>'
            f'<rect x="{x - 69}" y="{y - 24}" width="138" height="46" rx="4" fill="none" stroke="{col}" stroke-width="1.5"/>'
            + t(x, y + 6, "DESK REVIEW", 17, col, 800, "middle", 2.5) + '</g>')


# 1. KOSTAL + BYD: blueprint drawing — house, three phase lines, inverter with coin slot, five-module tower
def kostal():
    bg, ink, acc = "#123a6b", "#e6f0ff", "#ffd166"
    b = [rect(0, 0, W, H, bg)]
    for x in range(0, W, 30):
        b.append(line(x, 0, x, H, "#fff", 1, 'opacity=".06"'))
    for y in range(0, H, 30):
        b.append(line(0, y, W, y, "#fff", 1, 'opacity=".06"'))
    st = f'fill="none" stroke="{ink}" stroke-width="3"'
    # house outline
    b.append(f'<path d="M600 520 L600 300 L790 170 L980 300 L980 520 Z" {st}/>')
    b.append(f'<rect x="760" y="420" width="60" height="100" {st}/>')
    for wx in (640, 880):
        b.append(f'<rect x="{wx}" y="340" width="60" height="50" {st}/>')
    # rooftop modules
    b.append(f'<path d="M640 290 L790 190 L900 263" stroke="{acc}" stroke-width="10" fill="none" opacity=".8"/>')
    # inverter on wall with coin slot
    b.append(f'<rect x="1020" y="300" width="110" height="140" rx="8" {st}/>')
    b.append(f'<rect x="1060" y="320" width="30" height="6" fill="{acc}"/>')
    b.append(t(1075, 346, "UNLOCK", 10, acc, 800, "middle", 1.5))
    b.append(f'<circle cx="1075" cy="390" r="22" {st}/>')
    b.append(t(1075, 396, "10 kW", 13, ink, 800, "middle"))
    # battery tower: 5 modules
    for i in range(5):
        b.append(f'<rect x="1040" y="{452 + i * 14}" width="70" height="12" fill="none" stroke="{acc}" stroke-width="2.5"/>')
    b.append(t(1075, 545, "5 × 2.56 kWh", 12, acc, 700, "middle"))
    # three phase lines into house
    for k, lab in enumerate(["L1", "L2", "L3"]):
        y = 360 + k * 22
        b.append(line(985, y, 1020, y, acc, 3))
        b.append(t(1000, y - 5, lab, 10, acc, 800, "middle"))
    b.append(t(790, 560, "Backup up to 12.5 kW, three-phase (BackUp Switch)", 15, ink, 700, "middle"))
    # dimension line for SPI
    b.append(line(80, 450, 480, 450, ink, 2))
    b.append(line(80, 440, 80, 460, ink, 2) + line(480, 440, 480, 460, ink, 2))
    b.append(line(80, 450, 80 + 400 * .951, 450, acc, 6))
    b.append(t(80 + 400 * .951, 430, "95.1%", 28, acc, 800, "end"))
    b.append(t(80, 480, "System Performance Index · class A (system B4)", 14, ink, 600))
    b.append(t(80, 100, "REVIEW · HOME STORAGE", 15, acc, 800, ls=3))
    b.append(t(80, 160, "KOSTAL PLENTICORE G3", 40, "#fff", 800))
    b.append(t(80, 206, "+ BYD Battery-Box HVS 12.8", 32, "#fff", 700))
    b.append(t(80, 252, "Efficient, strong backup, pay-to-unlock features", 18, ink, 500))
    b.append(stamp(250, 340, acc))
    b.append(t(80, 612, "Data: HTW Berlin / aquu, Stromspeicher-Inspektion 2026 · Drawing: solarwo.news", 12, ink, 600, op=.7))
    return svg("".join(b), "", "Blueprint drawing of a three-phase home with a hybrid inverter with unlock slot and a five-module battery, SPI 95.1 percent")


# 2. RCT Power: precision watch dial, needle at 96.4%, outer ring of warranty compensation by year
def rct():
    d = rg("face", [(0, "#fbf7ef"), (1, "#e9e1cf")], .5, .45, .6) + SHADOW
    b = [rect(0, 0, W, H, "#1c1c22")]
    cx, cy, R = 860, 315, 250
    b.append(f'<g filter="url(#sh)"><circle cx="{cx}" cy="{cy}" r="{R + 22}" fill="#b9a36b"/><circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#face)"/></g>')
    # outer ring: 10 year segments with compensation %
    vals = [100, 100, 75, 65, 55, 45, 35, 25, 15, 5]
    for i, v in enumerate(vals):
        a0 = math.radians(-90 + i * 36 + 2)
        a1 = math.radians(-90 + (i + 1) * 36 - 2)
        r0, r1 = R - 52, R - 52 + 40 * v / 100
        pts = [(cx + r0 * math.cos(a0), cy + r0 * math.sin(a0)), (cx + r1 * math.cos(a0), cy + r1 * math.sin(a0)),
               (cx + r1 * math.cos(a1), cy + r1 * math.sin(a1)), (cx + r0 * math.cos(a1), cy + r0 * math.sin(a1))]
        b.append(poly(pts, "#2a7f62" if i < 2 else "#c0392b", f'opacity="{0.35 + 0.65 * v / 100:.2f}"'))
        am = math.radians(-90 + i * 36 + 18)
        b.append(t(cx + (R - 66) * math.cos(am), cy + (R - 66) * math.sin(am) + 4, f"Y{i + 1}", 11, "#555", 800, "middle"))
        b.append(t(cx + (R - 30) * math.cos(am), cy + (R - 30) * math.sin(am) + 4, f"{v}%", 11, "#222", 800, "middle"))
    # inner SPI scale 90..100 across 270 degrees
    for k in range(0, 101):
        v = 90 + k * 0.1
        a = math.radians(135 + k * 2.7)
        r0 = R - 95 if k % 10 == 0 else R - 85
        b.append(line(cx + r0 * math.cos(a), cy + r0 * math.sin(a), cx + (R - 78) * math.cos(a), cy + (R - 78) * math.sin(a), "#222", 2 if k % 10 == 0 else 1))
        if k % 20 == 0:
            b.append(t(cx + (R - 115) * math.cos(a), cy + (R - 115) * math.sin(a) + 5, f"{v:.0f}", 14, "#222", 700, "middle"))
    a = math.radians(135 + (96.4 - 90) * 27)
    b.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + (R - 90) * math.cos(a):.1f}" y2="{cy + (R - 90) * math.sin(a):.1f}" stroke="#c0392b" stroke-width="6" stroke-linecap="round"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="14" fill="#222"/>')
    b.append(t(cx, cy + 70, "96.4% SPI", 28, "#222", 800, "middle"))
    b.append(t(cx, cy + 96, "2nd of 8 · 10 kW class", 13, "#555", 700, "middle"))
    b.append(t(60, 100, "REVIEW · HOME STORAGE", 15, "#d9c58f", 800, ls=3))
    b.append(t(60, 160, "RCT Power", 48, "#fff", 800))
    b.append(t(60, 206, "Storage DC 10.0 + Battery 11.5", 28, "#fff", 700))
    b.append(t(60, 256, "Record discharge efficiency 97.8%", 18, "#d8d8e0", 500))
    b.append(t(60, 282, "Outer ring: battery warranty pays full", 16, "#d8d8e0", 500))
    b.append(t(60, 306, "value in years 1–2, then time value", 16, "#d8d8e0", 500))
    b.append(stamp(200, 420, "#d9c58f"))
    b.append(t(60, 612, "Data: HTW Berlin / aquu 2026; RCT warranty terms · Drawing: solarwo.news", 12, "#d8d8e0", 600, op=.7))
    return svg("".join(b), d, "Watch dial with needle at 96.4 percent SPI and an outer ring showing warranty compensation falling from 100 to 5 percent over ten years")


# 3. AIKO: two-colour risograph, module in hailstorm, rear inset with interdigitated contacts, seven ticks
def aiko():
    pink, teal, paper = "#ff5c8a", "#1b8a8f", "#f6f1e7"
    b = [rect(0, 0, W, H, paper)]
    # riso grain dots
    for gy in range(0, H, 9):
        for gx in range((gy // 9) % 2 * 4, W, 9):
            if (gx * 7 + gy * 13) % 11 == 0:
                b.append(f'<circle cx="{gx}" cy="{gy}" r="1.1" fill="{teal}" opacity=".25"/>')
    # hail
    import random
    rnd = random.Random(35)
    for _ in range(46):
        x, y = rnd.uniform(560, 1180), rnd.uniform(30, 560)
        r = rnd.uniform(6, 11)
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="none" stroke="{teal}" stroke-width="2.5"/>')
        b.append(line(x + r * .6, y - r * .6, x + r * 2.2, y - r * 2.2, teal, 1.5, 'opacity=".6"'))
    # module (front: no lines) tilted
    b.append(f'<g transform="translate(640 140) skewY(-6)"><rect x="0" y="0" width="230" height="400" fill="#1d2440" stroke="{pink}" stroke-width="6"/>'
             + "".join(line(0, k * 400 / 22, 230, k * 400 / 22, "#2c3660", 1) for k in range(1, 22))
             + line(115, 0, 115, 400, "#2c3660", 1) + '</g>')
    b.append(t(755, 580, "front: no metal lines", 14, "#1d2440", 700, "middle"))
    # rear inset with interdigitated fingers
    ix, iy = 930, 250
    b.append(f'<rect x="{ix}" y="{iy}" width="220" height="170" fill="{paper}" stroke="{pink}" stroke-width="4"/>')
    for k in range(10):
        fx = ix + 18 + k * 19
        col = pink if k % 2 == 0 else teal
        y0 = iy + 22 if k % 2 == 0 else iy + 40
        b.append(rect(fx, y0, 8, 108, col))
    b.append(rect(ix + 14, iy + 14, 192, 8, pink) + rect(ix + 14, iy + 148, 192, 8, teal))
    b.append(t(ix + 110, iy + 196, "rear: all contacts (ABC)", 13, "#1d2440", 700, "middle"))
    # seven ticks
    tests = ["TC", "DH", "MSS", "PID", "UVID", "LeTID", "HAIL"]
    for i, n in enumerate(tests):
        x = 70 + i * 66
        b.append(f'<circle cx="{x}" cy="420" r="24" fill="none" stroke="{pink}" stroke-width="3"/>')
        b.append(f'<path d="M{x - 10} 420 l7 8 l14 -16" stroke="{pink}" stroke-width="4" fill="none" stroke-linecap="round"/>')
        b.append(t(x, 466, n, 12, "#1d2440", 800, "middle"))
    b.append(t(60, 510, "Top Performer in all seven listed tests · Kiwa PVEL 2026 (per AIKO)", 14, "#1d2440", 600))
    b.append(t(60, 100, "REVIEW · PV MODULE", 15, pink, 800, ls=3))
    b.append(t(60, 162, "AIKO Stellar ABC", 46, "#1d2440", 800))
    b.append(t(60, 206, "AIKO-A-GRH66Dw · 645–680 W", 26, "#1d2440", 700))
    b.append(t(60, 250, "−0.24% after 35 mm hail · up to 25.2%", 18, teal, 700))
    b.append(stamp(200, 330, pink, -6))
    b.append(t(60, 612, "Data: Kiwa PVEL 2026 Scorecard and hail report; AIKO datasheet · Drawing: solarwo.news", 12, "#1d2440", 600, op=.7))
    return svg("".join(b), "", "Risograph print of a back-contact solar module in a hailstorm with an inset of its rear contacts and seven ticks for seven reliability tests")


ART = {
    "kostal-plenticore-g3-byd-battery-box-hvs-12-8-review": kostal,
    "rct-power-storage-dc-10-power-battery-11-5-review": rct,
    "aiko-stellar-abc-grh66dw-module-review": aiko,
}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/rev"
    os.makedirs(out, exist_ok=True)
    for k, f in ART.items():
        open(os.path.join(out, k + ".svg"), "w").write(f())
    print("wrote", len(ART))
