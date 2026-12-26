#!/usr/bin/env python3
"""Covers for the December 2026 top stories (1200x630 SVG, rendered to JPG).
Original drawings only: no logos or third-party artwork.
Usage: python3 scripts/news-art-2026-12t.py OUTDIR"""
import importlib.util, math, os, sys

_here = os.path.dirname(os.path.abspath(__file__))
_s6 = importlib.util.spec_from_file_location("na", os.path.join(_here, "news-art-2026-06.py"))
na = importlib.util.module_from_spec(_s6); _s6.loader.exec_module(na)
t, poly, svg, lg, rg, W, H, SHADOW = na.t, na.poly, na.svg, na.lg, na.rg, na.W, na.H, na.SHADOW
_s9 = importlib.util.spec_from_file_location("n9", os.path.join(_here, "news-art-2026-09.py"))
n9 = importlib.util.module_from_spec(_s9); _s9.loader.exec_module(n9)
rect, line, panel, credit, sun = n9.rect, n9.line, n9.panel, n9.credit, n9.sun


def kick(x, y, s, col):
    return t(x, y, s, 17, col, 800, ls=4)


def miit():
    """A control dial labelled 2027 throttling two production lines: solar cells and battery cells."""
    d = lg("bg", [(0, "#1a0f12"), (1, "#3a1418")]) + rg("dial", [(0, "#f3e7c9"), (1, "#c9b78e")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    # two pipelines entering from the right, passing under the dial
    for row, (y, kind) in enumerate([(395, "cell"), (520, "battery")]):
        b.append(rect(560, y - 34, 640, 68, "#2a1c20", 'rx="10"') + line(560, y + 34, 1200, y + 34, "#5a3a3f", 2))
        # products before the valve: crowded; after: spaced
        xs = [1150, 1105, 1060, 1015, 970, 925] + [790, 690, 600]
        for i, x in enumerate(xs):
            op = 1 if i < 6 else .9
            if kind == "cell":
                b.append(rect(x - 18, y - 24, 36, 48, "#2b4fa8", f'rx="3" stroke="#9fc0ff" stroke-width="1.5" opacity="{op}"'))
                b.append(line(x - 18, y - 8, x + 18, y - 8, "#9fc0ff", 1, 'opacity=".6"') + line(x - 18, y + 8, x + 18, y + 8, "#9fc0ff", 1, 'opacity=".6"'))
            else:
                b.append(rect(x - 16, y - 22, 32, 46, "#2bb673", f'rx="5" opacity="{op}"') + rect(x - 7, y - 28, 14, 7, "#c8d0d8", 'rx="2"'))
                b.append(t(x, y + 9, "+", 22, "#0d3b25", 800, "middle"))
        # valve gate
        b.append(rect(860, y - 46, 26, 92, "#d23a3a", 'rx="5" filter="url(#sh)"'))
        b.append(t(1195, y - 44, "SOLAR CELLS" if kind == "cell" else "LITHIUM BATTERIES", 13, "#f0c9c9", 800, "end", ls=2))
    # dial
    cx, cy, r = 873, 210, 120
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r + 14}" fill="#4a1d22" filter="url(#sh)"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#dial)"/>')
    for i in range(11):
        a = math.radians(150 + i * 24)
        x1, y1 = cx + (r - 8) * math.cos(a), cy + (r - 8) * math.sin(a)
        x2, y2 = cx + (r - 26) * math.cos(a), cy + (r - 26) * math.sin(a)
        b.append(line(x1, y1, x2, y2, "#7a1f24" if i > 7 else "#3a2a20", 4 if i % 5 == 0 else 2))
    b.append(f'<path d="M{cx + (r - 30) * math.cos(math.radians(330)):.0f} {cy + (r - 30) * math.sin(math.radians(330)):.0f} A{r - 30} {r - 30} 0 0 1 {cx + (r - 30) * math.cos(math.radians(390)):.0f} {cy + (r - 30) * math.sin(math.radians(390)):.0f}" stroke="#d23a3a" stroke-width="10" fill="none"/>')
    a = math.radians(205)
    b.append(line(cx, cy, cx + 88 * math.cos(a), cy + 88 * math.sin(a), "#1a0f12", 8, 'stroke-linecap="round"'))
    b.append(f'<circle cx="{cx}" cy="{cy}" r="16" fill="#1a0f12"/>')
    b.append(t(cx, cy + 60, "2027", 30, "#3a1418", 800, "middle"))
    b.append(t(cx, cy - 46, "CAPACITY", 13, "#3a1418", 800, "middle", ls=3))
    # links from dial to valves
    b.append(line(873, 344, 873, 349, "#d23a3a", 4))
    # left text
    b.append(kick(60, 110, "CHINA · MIIT · 26 DECEMBER 2026", "#ffb4a8"))
    b.append(t(60, 182, "Capacity", 66, "#fff", 800))
    b.append(t(60, 246, "under control", 52, "#fff", 800))
    b.append(t(60, 298, "Beijing targets 'disorderly, irrational", 19, "#f0d4d4", 500))
    b.append(t(60, 324, "competition' in solar and batteries", 19, "#f0d4d4", 500))
    for i, (k, v) in enumerate([("Jan–Nov installs", "≈142 GW"), ("Polysilicon, Nov", "−19.5% m/m"), ("New PV standards", "1 Jan 2027")]):
        y = 380 + i * 58
        b.append(line(60, y + 38, 480, y + 38, "#5a2a30", 1) + t(60, y + 24, k, 18, "#e7bcbc", 600) + t(480, y + 24, v, 22, "#fff", 800, "end"))
    b.append(credit())
    return svg("".join(b), d, "China MIIT capacity controls 2027")


def germany():
    """A descending staircase of 2026 auction averages ending in a snowy solar park; Bavaria highlighted."""
    d = lg("bg", [(0, "#0c1c2c"), (1, "#25425e")]) + lg("snow", [(0, "#ffffff"), (1, "#dfe9f3")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    # falling snow
    import random
    rnd = random.Random(23)
    for _ in range(90):
        x, y = rnd.uniform(0, W), rnd.uniform(0, 470)
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(1.2, 3):.1f}" fill="#fff" opacity="{rnd.uniform(.3, .8):.2f}"/>')
    # snowy ground with solar rows
    b.append(f'<path d="M0 520 Q300 480 600 505 T1200 490 L1200 630 L0 630Z" fill="url(#snow)"/>')
    for r in range(4):
        y = 530 + r * 24
        for c in range(9):
            x = 60 + c * 125 + r * 18
            b.append(poly([(x, y), (x + 100, y), (x + 92, y - 16), (x - 8, y - 16)], "#1c3d78", 'stroke="#9cc3ff" stroke-width="1"'))
            b.append(poly([(x - 8, y - 16), (x + 92, y - 16), (x + 90, y - 19), (x - 6, y - 19)], "#fff"))
    # staircase of prices
    steps = [("Feb", 5.00), ("May", 4.94), ("Jul", 4.79), ("Dec", 4.48)]
    x0, base = 600, 470
    for i, (m, v) in enumerate(steps):
        h = (v - 4.0) * 300
        x = x0 + i * 140
        col = "#ffcc33" if i == 3 else "#6f8fb0"
        b.append(rect(x, base - h, 120, h, col, 'rx="6" filter="url(#sh)"' if i == 3 else 'rx="6" opacity=".85"'))
        b.append(t(x + 60, base - h - 14, f"{v:.2f}", 26 if i == 3 else 22, "#fff", 800, "middle"))
        b.append(t(x + 60, base - 14, m, 16, "#0c1c2c" if i == 3 else "#e6eef6", 800, "middle"))
    b.append(t(1160, 180, "ct/kWh, volume-weighted average", 14, "#c8d6e4", 600, "end"))
    b.append(line(600, 215, 1150, 400, "#ff6b6b", 3, 'stroke-dasharray="10 8"'))
    # Bavaria badge
    b.append('<g filter="url(#sh)">' + rect(380, 400, 170, 74, "#ffcc33", 'rx="12"') + t(465, 430, "BAVARIA", 15, "#0c1c2c", 800, "middle", ls=2) + t(465, 460, "704 MW", 24, "#0c1c2c", 800, "middle") + '</g>')
    b.append(kick(60, 110, "GERMANY · DECEMBER 2026", "#ffcc33"))
    b.append(t(60, 180, "4.48 ct", 74, "#fff", 800))
    b.append(t(60, 228, "lowest average in almost 8 years", 23, "#fff", 700))
    for i, (k, v) in enumerate([("Awarded", "2,231 MW"), ("Bids", "4.24 GW / 462"), ("Range", "3.00–4.77 ct")]):
        y = 262 + i * 44
        b.append(line(60, y + 32, 360, y + 32, "#3a5878", 1) + t(60, y + 22, k, 17, "#b8cadb", 600) + t(360, y + 22, v, 19, "#fff", 800, "end"))
    b.append(credit("#0c1c2c", .55))
    return svg("".join(b), d, "Germany solar tender December 2026")


def silfab():
    """A factory with a 'for sale' sign, a lifebuoy for DIP financing, and a court gavel; dotted line Ontario → two US plants."""
    d = lg("bg", [(0, "#f2efe8"), (1, "#e2ddd1")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    # mini map strip top right: Ontario HQ to Washington & South Carolina
    b.append(rect(640, 40, 520, 150, "#fff", 'rx="14" filter="url(#sh)"'))
    pts = {"Burlington, WA": (700, 110), "Mississauga, ON": (980, 80), "Fort Mill, SC": (1060, 160)}
    b.append(f'<path d="M980 80 Q840 60 700 110" stroke="#c0392b" stroke-width="2.5" fill="none" stroke-dasharray="6 6"/>')
    b.append(f'<path d="M980 80 Q1060 110 1060 160" stroke="#c0392b" stroke-width="2.5" fill="none" stroke-dasharray="6 6"/>')
    for name, (x, y) in pts.items():
        hq = "ON" in name
        b.append(f'<circle cx="{x}" cy="{y}" r="{9 if hq else 7}" fill="{"#c0392b" if hq else "#2c3e50"}"/>')
        b.append(t(x + (14 if x < 1000 else -14), y + 5, name, 14, "#2c3e50", 700, "start" if x < 1000 else "end"))
    b.append(t(900, 180, "HQ (CCAA, Ontario)  →  US plants (Chapter 15, Delaware)", 12, "#7f8c8d", 600, "middle"))
    # factory
    fx, fy = 620, 300
    b.append(rect(fx, fy + 40, 420, 200, "#bfc6cc"))
    for i in range(4):
        x = fx + i * 105
        b.append(poly([(x, fy + 40), (x + 105, fy + 40), (x + 105, fy - 10)], "#9aa3ab"))
    # solar panels on the roof slopes
    for i in range(4):
        x = fx + i * 105
        b.append(poly([(x + 10, fy + 34), (x + 98, fy + 34), (x + 98, fy - 2)], "#1f3f86", 'stroke="#cfe0ff" stroke-width="1"'))
    b.append(rect(fx + 300, fy - 70, 34, 110, "#8e979f") + rect(fx + 300, fy - 78, 34, 10, "#6c757d"))
    for i in range(6):
        b.append(rect(fx + 24 + i * 64, fy + 80, 40, 40, "#ffd96a", 'rx="3" opacity=".9"'))
    b.append(rect(fx + 170, fy + 160, 80, 80, "#56616b"))
    # for sale sign
    b.append(line(fx - 70, fy + 240, fx - 70, fy + 110, "#6b4f2e", 6))
    b.append('<g transform="rotate(-4 510 400)" filter="url(#sh)">' + rect(fx - 160, fy + 90, 180, 84, "#c0392b", 'rx="8"') +
             t(fx - 70, fy + 126, "FOR SALE", 26, "#fff", 800, "middle", ls=2) + t(fx - 70, fy + 156, "going concern", 15, "#ffe2dd", 600, "middle") + '</g>')
    # lifebuoy
    lx, ly = 1110, 420
    b.append(f'<g filter="url(#sh)"><circle cx="{lx}" cy="{ly}" r="62" fill="#fff" stroke="#e74c3c" stroke-width="0"/>')
    for k in range(4):
        a0, a1 = math.radians(k * 90 - 20), math.radians(k * 90 + 20)
        b.append(f'<path d="M{lx + 62 * math.cos(a0):.1f} {ly + 62 * math.sin(a0):.1f} A62 62 0 0 1 {lx + 62 * math.cos(a1):.1f} {ly + 62 * math.sin(a1):.1f} L{lx + 32 * math.cos(a1):.1f} {ly + 32 * math.sin(a1):.1f} A32 32 0 0 0 {lx + 32 * math.cos(a0):.1f} {ly + 32 * math.sin(a0):.1f}Z" fill="#e74c3c"/>')
    b.append(f'<circle cx="{lx}" cy="{ly}" r="32" fill="#e2ddd1"/></g>')
    b.append(t(lx, ly + 8, "$50M", 20, "#2c3e50", 800, "middle"))
    b.append(t(lx, ly + 88, "DIP financing", 15, "#2c3e50", 700, "middle"))
    # gavel
    b.append('<g transform="rotate(-30 1110 270)">' + rect(1060, 250, 100, 40, "#7b4a26", 'rx="8"') + rect(1104, 290, 12, 90, "#9b6a3c", 'rx="4"') + '</g>')
    b.append(rect(1050, 330, 110, 14, "#5d3a1d", 'rx="4"'))
    b.append(kick(60, 110, "NORTH AMERICA · 21 DECEMBER 2026", "#c0392b"))
    b.append(t(60, 180, "Silfab", 72, "#1d2731", 800))
    b.append(t(60, 236, "seeks a buyer", 44, "#1d2731", 800))
    b.append(t(60, 284, "Creditor protection in Canada and the US,", 19, "#4a5560", 500))
    b.append(t(60, 310, "factories keep running during the sale", 19, "#4a5560", 500))
    for i, (k, v) in enumerate([("Monitor", "FTI Consulting"), ("Next hearing", "30 Dec 2026"), ("Employees", "≈840")]):
        y = 360 + i * 56
        b.append(line(60, y + 36, 420, y + 36, "#c8c1b2", 1) + t(60, y + 24, k, 18, "#6b7680", 600) + t(420, y + 24, v, 21, "#1d2731", 800, "end"))
    b.append(credit("#1d2731", .55))
    return svg("".join(b), d, "Silfab creditor protection")


ART = {
    "china-miit-2027-solar-battery-capacity-controls": miit,
    "germany-december-2026-solar-tender-2-23-gw-4-48-cents": germany,
    "silfab-solar-creditor-protection-ccaa-sale": silfab,
}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/top-art"
    os.makedirs(out, exist_ok=True)
    for k, f in ART.items():
        open(os.path.join(out, k + ".svg"), "w").write(f())
    print("wrote", len(ART))
