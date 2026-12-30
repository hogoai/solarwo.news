#!/usr/bin/env python3
"""Covers for late-December 2026 news (1200x630 SVG, rendered to JPG).
Original drawings only: no logos or third-party artwork.
Usage: python3 scripts/news-art-2026-12r.py OUTDIR"""
import importlib.util, math, os, random, sys

_here = os.path.dirname(os.path.abspath(__file__))
_s6 = importlib.util.spec_from_file_location("na", os.path.join(_here, "news-art-2026-06.py"))
na = importlib.util.module_from_spec(_s6); _s6.loader.exec_module(na)
t, poly, svg, lg, rg, W, H, SHADOW = na.t, na.poly, na.svg, na.lg, na.rg, na.W, na.H, na.SHADOW
_s9 = importlib.util.spec_from_file_location("n9", os.path.join(_here, "news-art-2026-09.py"))
n9 = importlib.util.module_from_spec(_s9); _s9.loader.exec_module(n9)
rect, line, panel, credit, sun = n9.rect, n9.line, n9.panel, n9.credit, n9.sun


def kick(x, y, s, col):
    return t(x, y, s, 17, col, 800, ls=4)


def rows(b, x, y, w, h, col="#1f3f86", gap=10, rh=8):
    for yy in range(int(y), int(y + h - rh), gap):
        b.append(rect(x, yy, w, rh, col, 'rx="1.5"'))


def turbine(x, y, s, col="#fff"):
    o = line(x, y, x, y + 90 * s, col, 4 * s)
    for a in (-90, 30, 150):
        r = math.radians(a)
        o += line(x, y, x + 46 * s * math.cos(r), y + 46 * s * math.sin(r), col, 3.5 * s, 'stroke-linecap="round"')
    return o + f'<circle cx="{x}" cy="{y}" r="{5 * s}" fill="{col}"/>'


def italy():
    d = lg("bg", [(0, "#0d2a2a"), (1, "#14423f")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    # boot built of panel tiles
    boot = [(820, 60), (880, 70), (900, 120), (930, 200), (1000, 270), (1060, 330), (1110, 360), (1100, 400), (1060, 390), (1050, 440),
            (1010, 470), (990, 430), (950, 380), (880, 320), (830, 250), (790, 170), (770, 100)]
    b.append(f'<clipPath id="it"><path d="M{" L".join(f"{x} {y}" for x, y in boot)}Z"/></clipPath>')
    b.append(poly(boot, "#1d5a55", 'filter="url(#sh)"'))
    g = []
    for yy in range(60, 480, 18):
        for xx in range(760, 1120, 26):
            g.append(rect(xx, yy, 22, 14, "#2552a8", 'stroke="#a9c8ff" stroke-width=".6"'))
    b.append('<g clip-path="url(#it)">' + "".join(g) + '</g>')
    b.append(poly([(960, 500), (1010, 492), (1020, 530), (970, 540)], "#2552a8"))  # Sicily
    b.append(poly([(740, 300), (765, 295), (770, 370), (745, 375)], "#2552a8"))   # Sardinia
    b.append(turbine(880, 150, .6) + turbine(915, 175, .5) + turbine(1050, 360, .5))
    # stacked capacity bars
    bars = [("Standard solar", 3400, "#ffcc33"), ("NZIA solar", 254, "#7fd3ff"), ("Wind", 1420, "#e8f4f2")]
    y = 470
    for name, v, col in bars:
        w = v / 3400 * 360
        b.append(rect(360, y, w, 30, col, 'rx="5"') + t(352, y + 21, name, 15, "#cfe7e3", 700, "end") + t(368 + w, y + 21, f"{v:,} MW", 15, "#fff", 800))
        y += 42
    b.append(kick(60, 110, "ITALY · FER X · DECEMBER 2026", "#ffcc33"))
    b.append(t(60, 182, "5.1 GW", 76, "#fff", 800))
    b.append(t(60, 232, "awarded to 386 projects", 26, "#fff", 700))
    b.append('<g transform="rotate(-6 200 330)" filter="url(#sh)">' + poly([(70, 290), (300, 290), (340, 330), (300, 370), (70, 370)], "#fff") +
             f'<circle cx="310" cy="330" r="8" fill="#14423f"/>' + t(90, 342, "€61.39", 36, "#14423f", 800) + '</g>')
    b.append(t(70, 400, "per MWh, standard solar (avg.)", 14, "#cfe7e3", 600))
    b.append(t(60, 610, "Next round: March 2027", 15, "#ffcc33", 700))
    b.append(credit())
    return svg("".join(b), d, "Italy FER X auction")


def india():
    d = lg("day", [(0, "#ffd58a"), (1, "#ffefcf")]) + lg("night", [(0, "#0f1838"), (1, "#26306a")]) + SHADOW
    b = [rect(0, 0, 600, H, "url(#day)") + rect(600, 0, 600, H, "url(#night)")]
    b.append(sun(500, 215, 40, "#ff9f1c"))
    b.append(f'<circle cx="1080" cy="110" r="40" fill="#f3f0dc"/><circle cx="1098" cy="98" r="36" fill="#1a2350"/>')
    rnd = random.Random(7)
    for _ in range(40):
        b.append(f'<circle cx="{rnd.uniform(620, 1190):.0f}" cy="{rnd.uniform(20, 300):.0f}" r="{rnd.uniform(1, 2.4):.1f}" fill="#fff" opacity=".7"/>')

    def house(x, lit):
        s = rect(x, 360, 300, 190, "#f2e1c6" if not lit else "#3a3f6a") + poly([(x - 20, 365), (x + 150, 250), (x + 320, 365)], "#b5523b" if not lit else "#5a2c34")
        for i in range(5):
            s += poly([(x + 40 + i * 50, 340 - i * 0), (x + 82 + i * 50, 340), (x + 82 + i * 50 - 6, 318), (x + 40 + i * 50 - 6, 318)], "#1f3f86", 'stroke="#cfe0ff" stroke-width="1"') if False else ""
        for i in range(3):
            s += poly([(x + 60 + i * 60, 335 - i * 26 + 0), (x + 110 + i * 60, 335 - i * 26 - 22), (x + 118 + i * 60, 330 - i * 26 - 10), (x + 68 + i * 60, 330 - i * 26 + 12)], "#1f3f86", 'stroke="#cfe0ff" stroke-width="1"')
        for i in range(2):
            s += rect(x + 40 + i * 160, 400, 70, 60, "#ffd96a" if lit else "#9ec5e8", 'rx="4"')
        s += rect(x + 125, 460, 50, 90, "#7a4a2a")
        return s
    b.append(house(150, False) + house(750, True))
    # battery on night house wall
    b.append(rect(1010, 410, 50, 90, "#2bb673", 'rx="8" filter="url(#sh)"') + rect(1025, 402, 20, 10, "#c8d0d8", 'rx="2"') + t(1035, 465, "+", 30, "#0d3b25", 800, "middle"))
    # arrow from sun to night
    b.append(f'<path d="M540 170 Q620 110 700 190" stroke="#ff9f1c" stroke-width="5" fill="none" stroke-dasharray="12 8"/>' + poly([(700, 190), (680, 170), (690, 200)], "#ff9f1c"))
    b.append(rect(0, 550, W, 80, "#2c2a24"))
    # progress bar
    b.append(rect(300, 572, 600, 26, "#555", 'rx="13"') + rect(300, 572, 450, 26, "#ffb703", 'rx="13"'))
    b.append(t(290, 592, "Households:", 16, "#fff", 700, "end") + t(525, 591, "≈75 lakh", 16, "#2c2a24", 800, "middle") + t(910, 592, "target 1 crore", 16, "#fff", 700))
    b.append(kick(40, 60, "INDIA · MNRE · DECEMBER 2026", "#7a3c00"))
    b.append(t(40, 120, "Surya Ghar 2.0?", 46, "#3a1d00", 800))
    b.append(t(40, 160, "Storage under consideration", 22, "#3a1d00", 700))
    b.append(t(640, 60, "Solar by day, battery after sunset", 18, "#dfe4ff", 700))
    b.append(credit("#fff", .6, 1180, 540))
    return svg("".join(b), d, "PM Surya Ghar phase 2 storage")


def mammoth():
    d = lg("bg", [(0, "#cfe3c0"), (1, "#a9c98f")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    # patchwork fields
    rnd = random.Random(4)
    cols = ["#b9d39a", "#d9c98a", "#9fc07c", "#c6dba8", "#e0d49c"]
    for i in range(10):
        for j in range(6):
            b.append(rect(i * 120, j * 105, 120, 105, rnd.choice(cols), 'stroke="#8faa72" stroke-width="2"'))
    # roads
    b.append(line(0, 315, 1200, 300, "#e8e2d0", 10) + line(560, 0, 580, 630, "#e8e2d0", 10))
    # four solar blocks
    blocks = [("NORTH", "400 MW", 620, 40, 300, 230, "Starke Co."), ("SOUTH", "300 MW", 620, 340, 250, 250, "Pulaski Co."),
              ("CENTRAL I", "300 MW", 900, 340, 260, 120, ""), ("CENTRAL II", "300 MW", 900, 470, 260, 120, "")]
    for name, mw, x, y, w, h, county in blocks:
        b.append(rect(x, y, w, h, "#6b8a5a", 'rx="6" filter="url(#sh)"'))
        rows(b, x + 10, y + 10, w - 20, h - 20, "#22408a", 11, 7)
        b.append(rect(x + w / 2 - 70, y + h / 2 - 26, 140, 52, "#fff", 'rx="8" opacity=".92"'))
        b.append(t(x + w / 2, y + h / 2 - 4, name, 14, "#1d2b1a", 800, "middle", ls=2) + t(x + w / 2, y + h / 2 + 18, mw, 18, "#1d2b1a", 800, "middle"))
    b.append(t(950, 290, "Starke County", 14, "#2b3b24", 700) + t(625, 612, "Pulaski County", 14, "#2b3b24", 700))
    # sheep
    for (x, y) in [(960, 110), (990, 140), (1030, 95), (1060, 150), (1110, 120)]:
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="11" fill="#fff" stroke="#bbb"/><circle cx="{x + 15}" cy="{y - 4}" r="6" fill="#333"/>')
    b.append(rect(40, 60, 500, 470, "#ffffff", 'rx="18" opacity=".93" filter="url(#sh)"'))
    b.append(kick(70, 120, "INDIANA · DECEMBER 2026", "#2f6b2a"))
    b.append(t(70, 200, "1.3 GW", 80, "#1d2b1a", 800))
    b.append(t(70, 248, "Mammoth Solar fully online", 26, "#1d2b1a", 700))
    for i, (k, v) in enumerate([("Area", "≈13,000 acres"), ("Panels added by Bechtel", "≈2 million"), ("Landowner families", "65+"), ("Homes equivalent", "≈250,000")]):
        y = 300 + i * 52
        b.append(line(70, y + 34, 510, y + 34, "#d6dccd", 1) + t(70, y + 22, k, 17, "#5a6b52", 600) + t(510, y + 22, v, 19, "#1d2b1a", 800, "end"))
    b.append(credit("#1d2b1a", .6))
    return svg("".join(b), d, "Mammoth Solar Indiana")


ART = {
    "italy-fer-x-auction-5-gw-solar-wind-december-2026": italy,
    "india-pm-surya-ghar-2-0-rooftop-solar-storage": india,
    "mammoth-solar-indiana-1-3-gw-fully-online": mammoth,
}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/r-art"
    os.makedirs(out, exist_ok=True)
    for k, f in ART.items():
        open(os.path.join(out, k + ".svg"), "w").write(f())
    print("wrote", len(ART))
