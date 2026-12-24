#!/usr/bin/env python3
"""Covers for ten October 2026 news reports (1200x630 SVG, rendered to JPG).
Each cover shows what the story is about (its number, object or place). All shapes are original drawings,
no logos or third-party art.
Usage: python3 scripts/news-art-2026-10.py OUTDIR"""
import importlib.util, math, os, random, sys

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("na", os.path.join(_here, "news-art-2026-06.py"))
na = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(na)
t, poly, svg, lg, rg, W, H, SHADOW, BLUR = na.t, na.poly, na.svg, na.lg, na.rg, na.W, na.H, na.SHADOW, na.BLUR
_spec9 = importlib.util.spec_from_file_location("n9", os.path.join(_here, "news-art-2026-09.py"))
n9 = importlib.util.module_from_spec(_spec9); _spec9.loader.exec_module(n9)
rect, line, panel, credit, sun = n9.rect, n9.line, n9.panel, n9.credit, n9.sun


def kicker(x, y, s, col):
    return t(x, y, s, 17, col, 800, ls=4)


# 1. China 9M: monthly bars 2025 vs 2026, May 2025 spike, September 2026 beats September 2025
def china():
    d = lg("bg", [(0, "#2a0d0d"), (1, "#4a1414")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    # NEA monthly additions, GW (May–September)
    m25 = [92.92, 14.36, 11.04, 7.36, 9.66]
    m26 = [8.68, 12.48, 14.08, 11.04, 13.64]
    months = ["May", "Jun", "Jul", "Aug", "Sep"]
    x0, base, sc = 600, 540, 4.2
    for i in range(5):
        x = x0 + i * 106
        h25, h26 = m25[i] * sc, m26[i] * sc
        b.append(rect(x, base - h25, 24, h25, "#7a3a3a", 'opacity=".75"'))
        col = "#ffcc33" if i == 4 else "#f05a3c"
        b.append(rect(x + 26, base - h26, 24, h26, col, 'filter="url(#sh)"'))
        b.append(t(x + 25, base + 24, months[i], 15, "#f3d9cf", 700, "middle"))
    b.append(t(x0 + 12, base - 92.92 * sc - 12, "92.9 GW", 16, "#e7b0a0", 700, "middle"))
    b.append(t(x0 + 12, base - 92.92 * sc - 32, "May 2025 rush", 13, "#e7b0a0", 600, "middle"))
    b.append(t(x0 + 4 * 106 + 40, base - 13.6 * sc - 14, "13.64", 18, "#ffcc33", 800, "middle"))
    b.append(t(x0 + 4 * 106 + 40, base - 13.6 * sc - 36, "+41% y/y", 14, "#ffcc33", 700, "middle"))
    b.append(line(540, base, 1160, base, "#f3d9cf", 2))
    b.append(rect(600, 580, 14, 14, "#7a3a3a") + t(620, 592, "2025", 13, "#f3d9cf", 600))
    b.append(rect(680, 580, 14, 14, "#f05a3c") + t(700, 592, "2026", 13, "#f3d9cf", 600) + t(1160, 592, "monthly additions, GW (NEA)", 12, "#e7b0a0", 500, "end"))
    b.append(kicker(60, 110, "CHINA · JAN–SEP 2026", "#ffcc33"))
    b.append(t(60, 200, "110.8 GW", 84, "#fff", 800))
    b.append(t(60, 252, "of new solar in nine months", 24, "#f3d9cf", 600))
    b.append(t(60, 330, "−54%", 64, "#f05a3c", 800))
    b.append(t(60, 368, "vs 240.3 GW a year earlier", 18, "#e7b0a0", 500))
    b.append(t(60, 470, "Cumulative ≈1.31 TW", 22, "#fff", 700))
    b.append(t(60, 502, "Solar + wind > 2 TW", 22, "#fff", 700))
    b.append(credit())
    return svg("".join(b), d, "China solar installations nine months 2026")


# 2. France tender: auction gavel on a price board, €79.48 crossed out, €60 big
def france():
    d = lg("bg", [(0, "#0f2350"), (1, "#1b3a78")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    b.append(rect(0, 0, 18, H, "#1f4bb5") + rect(18, 0, 18, H, "#f4f4f4") + rect(36, 0, 18, H, "#e1393f"))
    b.append(rect(560, 90, 560, 300, "#f6f1e7", 'filter="url(#sh)" rx="10"'))
    b.append(t(600, 140, "AO PPE2 · CENTRALES AU SOL", 16, "#1b3a78", 800, ls=2))
    b.append(t(600, 210, "€79.48", 54, "#9aa3b5", 800))
    b.append(line(596, 192, 810, 192, "#e1393f", 6, 'stroke-linecap="round"'))
    b.append(t(600, 330, "€60", 120, "#1b3a78", 800))
    b.append(t(840, 330, "/MWh", 40, "#1b3a78", 700))
    b.append(t(600, 368, "930 MWp · 125 projects · −25%", 18, "#e1393f", 700))
    # gavel
    b.append('<g transform="translate(70 -30) rotate(-30 980 120)" filter="url(#sh)">' + rect(900, 60, 160, 62, "#8a5a2b", 'rx="12"') +
             rect(970, 122, 20, 170, "#a8743e", 'rx="6"') + rect(890, 72, 20, 38, "#6b4320") + rect(1050, 72, 20, 38, "#6b4320") + '</g>')
    # field of panels and small roofs
    for i in range(7):
        b.append(panel(560 + i * 80, 440, 70, 40, 2, 5, fill="#2a55c8", frame="#d6deef"))
    for i in range(3):
        x = 600 + i * 170
        b.append(poly([(x, 560), (x + 50, 520), (x + 100, 560)], "#c46a4a") + rect(x + 10, 560, 80, 40, "#efe6d6"))
        b.append(poly([(x + 52, 524), (x + 88, 552), (x + 70, 552), (x + 50, 536)], "#2a55c8"))
    b.append(t(1110, 512, "rooftop 100–500 kW: €75", 15, "#ffd65c", 700, "end"))
    b.append(kicker(90, 110, "FRANCE · OCTOBER 2026", "#ffd65c"))
    b.append(t(90, 180, "Solar farms", 54, "#fff", 800))
    b.append(t(90, 240, "now bid at", 54, "#fff", 800))
    b.append(t(90, 300, "€60/MWh", 54, "#ffd65c", 800))
    b.append(t(90, 350, "below forward power prices for 2027", 18, "#c9d6f2", 500))
    b.append(credit())
    return svg("".join(b), d, "France solar tender 60 euro")


# 3. USITC: gavel on a world map, routes from India, Indonesia, Laos to the US blocked by AD/CVD barriers
def usitc():
    d = lg("bg", [(0, "#0b1a2a"), (1, "#132c44")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    rr = random.Random(5)
    for _ in range(900):
        x, y = rr.uniform(500, 1180), rr.uniform(120, 560)
        land = ((x - 640) / 120) ** 2 + ((y - 300) / 150) ** 2 < 1 or ((x - 1040) / 120) ** 2 + ((y - 330) / 110) ** 2 < 1 or \
               ((x - 1110) / 60) ** 2 + ((y - 470) / 50) ** 2 < 1
        if land:
            b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2.2" fill="#3e6a8c"/>')
    us = (640, 300)
    b.append('<g transform="translate(-60 30) rotate(-25 700 150)" filter="url(#sh)">' + rect(620, 110, 150, 56, "#8a5a2b", 'rx="12"') +
             rect(684, 166, 20, 120, "#a8743e", 'rx="6"') + '</g>')
    srcs = [("INDIA", 1000, 330), ("LAOS", 1090, 300), ("INDONESIA", 1110, 470)]
    for i, (n, x, y) in enumerate(srcs):
        b.append(f'<path d="M{x} {y} Q{(x + us[0]) / 2} {min(y, us[1]) - 140 + i * 40} {us[0] + 60} {us[1]}" stroke="#ffcc33" stroke-width="3" fill="none" stroke-dasharray="10 8"/>')
        qx, qy = (x + us[0]) / 2, min(y, us[1]) - 140 + i * 40
        tt = [.22, .72, .12][i]
        bx = (1 - tt) ** 2 * x + 2 * (1 - tt) * tt * qx + tt ** 2 * (us[0] + 60)
        by = (1 - tt) ** 2 * y + 2 * (1 - tt) * tt * qy + tt ** 2 * us[1]
        b.append(rect(bx - 44, by - 20, 88, 34, "#d63b3b", 'rx="5" filter="url(#sh)"') + t(bx, by + 3, "AD/CVD", 15, "#fff", 800, "middle"))
        b.append(f'<circle cx="{x}" cy="{y}" r="8" fill="#ffcc33"/>' + t(x, y + 30, n, 14, "#ffcc33", 800, "middle"))
    b.append(f'<circle cx="{us[0]}" cy="{us[1]}" r="12" fill="#fff"/>' + t(us[0], us[1] + 36, "UNITED STATES", 14, "#fff", 800, "middle"))
    b.append(kicker(60, 110, "USITC · 14 OCTOBER 2026", "#ffcc33"))
    b.append(t(60, 180, "5–0 vote", 62, "#fff", 800))
    b.append(t(60, 232, "for solar duties", 40, "#fff", 800))
    b.append(t(60, 300, "on cells and modules from", 20, "#c6d6e6", 500))
    b.append(t(60, 330, "India, Indonesia and Laos", 20, "#c6d6e6", 700))
    for i, (c, v) in enumerate([("India", "234%"), ("Indonesia", "178%"), ("Laos", "103%")]):
        y = 400 + i * 52
        b.append(rect(60, y, 340, 40, "#132c44", 'stroke="#ffcc33" stroke-opacity=".5" rx="6"'))
        b.append(t(78, y + 27, c, 18, "#fff", 600) + t(382, y + 27, f"up to {v}", 18, "#ffcc33", 800, "end"))
    b.append(credit())
    return svg("".join(b), d, "USITC solar duties")


# 4. China export ban: customs stamp sealing a tandem cell blueprint, finished panels still leave on a conveyor
def exportban():
    d = lg("bg", [(0, "#0d2a4a"), (1, "#0a1d33")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    for i in range(0, W, 30):
        b.append(line(i, 0, i, H, "#fff", 1, 'opacity=".04"'))
    for j in range(0, H, 30):
        b.append(line(0, j, W, j, "#fff", 1, 'opacity=".04"'))
    # blueprint of tandem cell stack
    x, y = 560, 100
    layers = [("metal grid", "#d8e3f0", 14), ("perovskite top cell", "#c86bd6", 46), ("recombination layer", "#7fd6e0", 12),
              ("silicon bottom cell", "#3a6bd8", 70), ("rear contact", "#d8e3f0", 14)]
    for n, c, h in layers:
        b.append(poly([(x, y), (x + 360, y), (x + 420, y - 40), (x + 60, y - 40)], c, 'opacity=".55"') if n == "metal grid" else "")
        b.append(rect(x, y, 360, h, c, 'opacity=".9" stroke="#fff" stroke-opacity=".5"'))
        b.append(poly([(x + 360, y), (x + 420, y - 40), (x + 420, y - 40 + h), (x + 360, y + h)], c, 'opacity=".6"'))
        b.append(line(x + 430, y + h / 2, x + 470, y + h / 2, "#fff", 1, 'opacity=".5"') + t(x + 476, y + h / 2 + 5, n, 13, "#dbe7f5", 600))
        y += h
    b.append(t(560, 330, "≥182 mm wafer · ≥30% efficiency", 15, "#dbe7f5", 700))
    # stamp
    b.append('<g transform="rotate(-14 760 200)" opacity=".92">' + f'<rect x="590" y="150" width="340" height="100" fill="none" stroke="#e8423c" stroke-width="8" rx="8"/>' +
             t(760, 196, "EXPORT", 34, "#e8423c", 800, "middle", ls=6) + t(760, 234, "PROHIBITED", 30, "#e8423c", 800, "middle", ls=4) + '</g>')
    # conveyor with panels leaving
    b.append(rect(500, 520, 700, 14, "#5b6b80") + "".join(f'<circle cx="{520 + k * 60}" cy="544" r="10" fill="#3a475a"/>' for k in range(12)))
    for k in range(4):
        b.append(panel(540 + k * 160, 440, 120, 78, 3, 6, fill="#1d3f8f"))
    b.append(t(1150, 590, "finished panels: not affected →", 15, "#9fe0a8", 700, "end"))
    b.append(kicker(60, 110, "CHINA · 16 OCTOBER 2026", "#ffcc33"))
    b.append(t(60, 180, "12 solar", 58, "#fff", 800))
    b.append(t(60, 240, "technologies", 58, "#fff", 800))
    b.append(t(60, 296, "on the export list", 30, "#ffcc33", 700))
    for i, s in enumerate(["Banned: perovskite &amp; tandem cells", "Banned: wafers ≤70 µm", "Licence: TOPCon, xBC, HJT", "Comments until 15 November"]):
        b.append(t(60, 380 + i * 36, "▪ " + s, 19, "#dbe7f5", 600))
    b.append(credit())
    return svg("".join(b), d, "China export ban perovskite")


# 5. First Solar: thin-film module as bar chart, gold 58% margin band, revenue arrow down, 44 GW backlog ring
def firstsolar():
    d = lg("bg", [(0, "#101214"), (1, "#1f242a")]) + lg("gold", [(0, "#f6d77a"), (1, "#c99a2e")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    # big dark thin-film module (CdTe stripes)
    mx, my, mw, mh = 600, 70, 260, 480
    b.append(rect(mx, my, mw, mh, "#20262e", 'stroke="#8a96a6" stroke-width="3" filter="url(#sh)"'))
    for i in range(1, 60):
        b.append(line(mx + 6, my + i * 8, mx + mw - 6, my + i * 8, "#3a4552", 1))
    lvl = mh * .58
    b.append(rect(mx + 3, my + mh - lvl, mw - 6, lvl, "url(#gold)", 'opacity=".85"'))
    b.append(t(mx + mw / 2, my + mh - lvl / 2, "58%", 80, "#1b1b1b", 800, "middle"))
    b.append(t(mx + mw / 2, my + mh - lvl / 2 + 40, "gross margin", 20, "#1b1b1b", 700, "middle"))
    # revenue arrow
    b.append(t(960, 120, "Net sales", 18, "#c6ccd4", 600))
    b.append(t(960, 172, "$1.23 bn", 46, "#fff", 800))
    b.append(poly([(980, 200), (1020, 200), (1020, 250), (1040, 250), (1000, 292), (960, 250), (980, 250)], "#e2564a"))
    b.append(t(1060, 260, "−23%", 32, "#e2564a", 800))
    # backlog ring
    cx, cy, r = 1040, 450, 90
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#2e3640" stroke-width="22"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="url(#gold)" stroke-width="22" stroke-dasharray="{2 * math.pi * r * .82:.0f} 999" transform="rotate(-90 {cx} {cy})"/>')
    b.append(t(cx, cy + 4, "44 GW", 32, "#fff", 800, "middle") + t(cx, cy + 32, "backlog", 16, "#c6ccd4", 600, "middle"))
    b.append(kicker(60, 110, "FIRST SOLAR · Q3 2026", "#f6d77a"))
    b.append(t(60, 180, "Less revenue,", 50, "#fff", 800))
    b.append(t(60, 238, "more profit", 50, "#f6d77a", 800))
    rows = [("Net income", "$571 m (+25%)"), ("2026 shipments", "16–17 GW (cut)"), ("Buyback", "up to $500 m")]
    for i, (a, v) in enumerate(rows):
        y = 320 + i * 64
        b.append(line(60, y + 40, 520, y + 40, "#3a4552", 1) + t(60, y + 26, a, 19, "#c6ccd4", 600) + t(520, y + 26, v, 21, "#fff", 800, "end"))
    b.append(credit())
    return svg("".join(b), d, "First Solar Q3 2026")


# 6. Panasonic: office tower with patterned perovskite glass facade, 1.8 x 1.0 m pane, calendar April 2029
def panasonic():
    d = lg("bg", [(0, "#cfe3f2"), (1, "#f4f8fb")]) + lg("pv", [(0, "#4a3a6b"), (1, "#8b5a7a")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    bx, by, bw = 620, 80, 300
    b.append(rect(bx, by, bw, 550, "#2b2f3a", 'filter="url(#sh)"'))
    rr = random.Random(8)
    for r in range(11):
        for c in range(5):
            x, y = bx + 10 + c * 58, by + 12 + r * 48
            op = .35 + .6 * (r / 10)
            b.append(rect(x, y, 52, 40, "url(#pv)", f'opacity="{op:.2f}"'))
            if (r + c) % 3 == 0:
                b.append(f'<path d="M{x + 10} {y + 34} q 16 -30 32 -24 q -6 18 -32 24z" fill="#cde8c0" opacity=".55"/>')
    # one pane enlarged
    b.append(rect(950, 150, 170, 260, "url(#pv)", 'stroke="#fff" stroke-width="4" filter="url(#sh)"'))
    for k in range(8):
        b.append(rect(956, 156 + k * 31, 158, 15, "#fff", f'opacity="{.05 + k * .05:.2f}"'))
    b.append(line(950, 430, 1120, 430, "#334", 2) + t(1035, 456, "1.0 m", 15, "#334", 700, "middle"))
    b.append(line(1136, 150, 1136, 410, "#334", 2) + t(1146, 285, "1.8 m", 15, "#334", 700))
    b.append(line(920, 260, 950, 260, "#334", 1.5, 'stroke-dasharray="5 4"'))
    # calendar
    b.append(rect(990, 480, 150, 120, "#fff", 'filter="url(#sh)" rx="8"') + rect(990, 480, 150, 34, "#c8102e", 'rx="8"'))
    b.append(t(1065, 504, "APRIL", 16, "#fff", 800, "middle", ls=2) + t(1065, 572, "2029", 42, "#222", 800, "middle"))
    b.append(kicker(60, 110, "JAPAN · OCTOBER 2026", "#8b2a5a"))
    b.append(t(60, 180, "Windows that", 50, "#1c2333", 800))
    b.append(t(60, 238, "make power", 50, "#1c2333", 800))
    b.append(t(60, 290, "Panasonic sells glass perovskite panels", 20, "#3a4256", 600))
    b.append(t(60, 318, "and brings mass production forward a year", 20, "#3a4256", 600))
    for i, s in enumerate(["Pre-production since Sept 2026", "Custom size, tint and pattern", "18.1% on an 804 cm² module (2023)"]):
        b.append(t(60, 400 + i * 40, "▪ " + s, 20, "#1c2333", 600))
    b.append(credit("#334"))
    return svg("".join(b), d, "Panasonic perovskite glass")


# 7. Chile cyberattack: dark Atacama plant + batteries, broken padlock of circuit lines, 0% status board
def chile():
    d = lg("bg", [(0, "#120a1c"), (1, "#2a1530")]) + rg("glow", [(0, "#ff3b5c", .5), (1, "#ff3b5c", 0)]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    b.append(poly([(0, 470), (300, 440), (700, 455), (1200, 430), (1200, 630), (0, 630)], "#3a2230"))
    for r in range(5):
        y = 480 + r * 26
        b.append(rect(480 + r * 10, y, 560, 14, "#1b2240", 'stroke="#3d4870" stroke-width="1"'))
    for k in range(6):
        b.append(rect(1060 + (k % 2) * 60, 440 + (k // 2) * 50, 54, 40, "#4a4f5c", 'stroke="#2a2d36"'))
    # padlock of circuits
    cx, cy = 820, 250
    b.append(f'<circle cx="{cx}" cy="{cy}" r="190" fill="url(#glow)"/>')
    b.append(f'<path d="M{cx - 70} {cy - 20} v-60 a70 70 0 0 1 140 0 v10" fill="none" stroke="#ff3b5c" stroke-width="16" stroke-linecap="round"/>')
    b.append(rect(cx - 110, cy - 20, 220, 170, "#2a1530", 'stroke="#ff3b5c" stroke-width="6" rx="16"'))
    rr = random.Random(2)
    for _ in range(14):
        x0, y0 = cx - 90 + rr.random() * 180, cy + rr.random() * 130
        x1 = x0 + rr.choice([-40, 40]); y1 = y0 + rr.choice([-20, 20])
        b.append(f'<path d="M{x0:.0f} {y0:.0f} H{x1:.0f} V{y1:.0f}" stroke="#ff8fa3" stroke-width="2" fill="none" opacity=".7"/><circle cx="{x1:.0f}" cy="{y1:.0f}" r="3" fill="#ff8fa3"/>')
    b.append(poly([(cx - 10, cy - 20), (cx + 12, cy + 50), (cx - 6, cy + 70), (cx + 16, cy + 150), (cx - 20, cy + 70), (cx - 2, cy + 50)], "#120a1c"))
    # status board
    b.append(rect(60, 380, 400, 190, "#0d0812", 'stroke="#ff3b5c" stroke-opacity=".6" rx="8"'))
    b.append(t(80, 414, "CEN DAILY REPORT · 27 OCT", 14, "#ff8fa3", 800, ls=2))
    for i, (n, v) in enumerate([("Huatacondo PV 103 MW", "0%"), ("BESS 98 MW / 312 MWh", "0%")]):
        y = 452 + i * 48
        b.append(t(80, y, n, 17, "#eee", 600) + t(440, y, v, 24, "#ff3b5c", 800, "end"))
    b.append(t(80, 548, "forced disconnection since 27 Aug", 15, "#c9a8b5", 600))
    b.append(kicker(60, 110, "CHILE · CYBERSECURITY", "#ff8fa3"))
    b.append(t(60, 180, "Two months", 56, "#fff", 800))
    b.append(t(60, 240, "in the dark", 56, "#fff", 800))
    b.append(t(60, 290, "after a cyberattack on a solar", 20, "#d9c3cf", 500))
    b.append(t(60, 318, "and battery plant in the Atacama", 20, "#d9c3cf", 500))
    b.append(credit())
    return svg("".join(b), d, "Chile solar plant cyberattack")


# 8. Algeria: panels across Saharan dunes near domed houses, 760 of 3,200 MW progress bar
def algeria():
    d = lg("bg", [(0, "#f7d9a4"), (.55, "#f5e6c8"), (1, "#e9b86a")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    b.append(sun(1060, 110, 46, "#fff3c4", 18, 22))
    b.append('<path d="M0 400 C200 360 420 420 640 380 S1000 350 1200 390 L1200 630 L0 630Z" fill="#e3a858"/>')
    b.append('<path d="M0 470 C260 430 520 500 820 450 S1100 440 1200 460 L1200 630 L0 630Z" fill="#d6913f"/>')
    # domed houses (El Oued, "city of a thousand domes")
    for i in range(6):
        x = 70 + i * 62
        b.append(rect(x, 360 - (i % 2) * 10, 54, 40, "#f3e2c0"))
        b.append(f'<path d="M{x + 6} {360 - (i % 2) * 10} a21 18 0 0 1 42 0z" fill="#efd8ac"/>')
    # rows of panels in perspective on dunes
    for r in range(7):
        y = 420 + r * 28
        n = 8 + r
        wpan = 56 + r * 6
        for k in range(n):
            x = 470 + k * (wpan + 6) - r * 30
            if x < 1200:
                b.append(poly([(x, y + 18), (x + wpan, y + 18), (x + wpan - 10, y), (x - 6, y)], "#1d3f8f", 'stroke="#b8cdf2" stroke-width="1"'))
    # progress bar
    b.append(rect(60, 330, 460, 26, "#fff8ea", 'stroke="#8a5a2b" rx="13"'))
    b.append(rect(60, 330, 460 * 760 / 3200, 26, "#1d3f8f", 'rx="13"'))
    b.append(t(60, 316, "Phase 1 online: 760 of 3,200 MW", 17, "#5a3a14", 700))
    b.append(kicker(60, 110, "ALGERIA · 26 OCTOBER 2026", "#8a3a14"))
    b.append(t(60, 180, "300 MW", 70, "#3a2410", 800))
    b.append(t(60, 236, "El Foulia, El Oued", 34, "#3a2410", 700))
    b.append(t(60, 276, "Algeria's largest solar plant · ≈600 ha", 18, "#5a3a14", 600))
    b.append(credit("#3a2410"))
    return svg("".join(b), d, "Algeria El Foulia solar")


# 9. Aiko: quarterly bars from red into black, back-contact cell (plain front, contacts on back), PERC -> ABC arrow
def aiko():
    d = lg("bg", [(0, "#071a14"), (1, "#0f2e24")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    zero = 300
    vals = [(-440, "Q1"), (-314, "Q2"), (44.6, "Q3")]
    for i, (v, q) in enumerate(vals):
        x = 600 + i * 110
        h = abs(v) * .22
        col = "#e2564a" if v < 0 else "#3fe08f"
        b.append(rect(x, zero if v < 0 else zero - max(h, 18), 70, max(h, 18), col, 'filter="url(#sh)"'))
        b.append(t(x + 35, zero + (h + 26 if v < 0 else 28), q, 16, "#cfe9dc", 700, "middle") if v < 0 else t(x + 35, zero + 26, q, 16, "#cfe9dc", 700, "middle"))
        b.append(t(x + 35, (zero + h + 50) if v < 0 else zero - 30, f"{v:+.0f}" if v < 0 else "+44.6", 15, col, 800, "middle"))
    b.append(line(580, zero, 940, zero, "#cfe9dc", 2))
    b.append(t(580, 92, "Net profit, RMB m", 14, "#9fc7b4", 600))
    # back-contact cell: front plain, back with interdigitated fingers
    b.append(rect(980, 90, 170, 170, "#0b0f14", 'stroke="#3fe08f" stroke-width="2" filter="url(#sh)"'))
    b.append(t(1065, 280, "front: no grid", 14, "#9fc7b4", 600, "middle"))
    b.append(rect(980, 320, 170, 170, "#202a33", 'stroke="#3fe08f" stroke-width="2"'))
    for k in range(9):
        y = 332 + k * 17
        x0 = 990 if k % 2 == 0 else 1000
        b.append(rect(x0, y, 140, 5, "#c9d2de" if k % 2 == 0 else "#e9b84b"))
    b.append(t(1065, 510, "back: all contacts", 14, "#9fc7b4", 600, "middle"))
    # PERC -> ABC conversion
    b.append(rect(600, 470, 140, 60, "#2a3a34", 'rx="8"') + t(670, 507, "PERC", 22, "#9fc7b4", 800, "middle"))
    b.append(poly([(750, 490), (820, 490), (820, 476), (850, 500), (820, 524), (820, 510), (750, 510)], "#3fe08f"))
    b.append(rect(860, 470, 100, 60, "#3fe08f", 'rx="8"') + t(910, 507, "ABC", 22, "#071a14", 800, "middle"))
    b.append(t(780, 560, "Tianjin: 6 GW · RMB 1.15 bn", 16, "#cfe9dc", 700, "middle"))
    b.append(kicker(60, 110, "AIKO · Q3 2026", "#3fe08f"))
    b.append(t(60, 180, "Back in", 58, "#fff", 800))
    b.append(t(60, 240, "the black", 58, "#3fe08f", 800))
    rows = [("Q3 revenue", "RMB 5.29 bn (+68%)"), ("Gross margin", "13.3% (Q2 8.4%)"), ("ABC order book", "≈15 GW")]
    for i, (a, v) in enumerate(rows):
        y = 320 + i * 62
        b.append(line(60, y + 40, 520, y + 40, "#1f4a3a", 1) + t(60, y + 26, a, 19, "#9fc7b4", 600) + t(520, y + 26, v, 20, "#fff", 800, "end"))
    b.append(credit())
    return svg("".join(b), d, "Aiko Q3 2026")


# 10. Heliup/Holcim: roof cross-section, heavy ballasted system vs 7 kg/m2 bonded layer on a balance
def heliup():
    d = lg("bg", [(0, "#eef3f6"), (1, "#dde7ee")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    # balance beam
    cx, cy = 840, 170
    b.append(rect(cx - 6, cy, 12, 300, "#6b7684") + rect(cx - 60, 470, 120, 16, "#6b7684", 'rx="4"'))
    b.append('<g transform="rotate(-10 840 170)">' + rect(cx - 270, cy - 6, 540, 12, "#4a5562", 'rx="6"'))
    # left pan: heavy (lower), right: light
    for side, heavy in ((-1, True), (1, False)):
        px = cx + side * 250
        b.append(line(px, cy, px - 90, cy + 110, "#4a5562", 2) + line(px, cy, px + 90, cy + 110, "#4a5562", 2))
        b.append(rect(px - 120, cy + 110, 240, 12, "#9aa4b2"))
        roof_y = cy + 98
        b.append(rect(px - 112, roof_y, 224, 12, "#f4f6f8", 'stroke="#c3ccd6"'))
        if heavy:
            for k in range(3):
                x = px - 100 + k * 72
                b.append(rect(x, roof_y - 18, 60, 18, "#8d939b") + poly([(x, roof_y - 18), (x + 60, roof_y - 50), (x + 64, roof_y - 46), (x + 6, roof_y - 16)], "#1d3f8f"))
                b.append(line(x + 4, roof_y - 18, x + 54, roof_y - 46, "#b8c2cf", 3))
        else:
            for k in range(3):
                b.append(rect(px - 104 + k * 72, roof_y - 6, 64, 6, "#1d3f8f", 'stroke="#9cc4ff" stroke-width=".8"'))
    b.append('</g>')
    b.append(t(590, 420, "15–20 kg/m²", 26, "#6b7684", 800, "middle") + t(590, 448, "rails + ballast", 15, "#6b7684", 600, "middle"))
    b.append(t(1090, 290, "7 kg/m²", 34, "#1d3f8f", 800, "middle") + t(1090, 316, "bonded to membrane", 15, "#1d3f8f", 600, "middle"))
    # roof cross-section strip at bottom
    b.append(rect(500, 530, 700, 18, "#ffffff", 'stroke="#c3ccd6"') + rect(500, 548, 700, 34, "#b9c4cf"))
    for k in range(9):
        b.append(rect(510 + k * 76, 520, 70, 10, "#1d3f8f"))
    b.append(t(1180, 604, "no drilling · no rails · no ballast", 15, "#4a5562", 700, "end"))
    b.append(kicker(60, 110, "FRANCE · OCTOBER 2026", "#c8102e"))
    b.append(t(60, 180, "Solar for roofs", 50, "#1c2532", 800))
    b.append(t(60, 238, "too weak", 50, "#1c2532", 800))
    b.append(t(60, 296, "for panels", 50, "#1c2532", 800))
    b.append(t(60, 352, "Heliup + Elevate (Holcim): Solar Light TPO", 19, "#3a4656", 600))
    for i, s in enumerate(["Lightweight modules on a TPO membrane", "ETN assessment · Broof(t3)", "For flat commercial roofs"]):
        b.append(t(60, 420 + i * 38, "▪ " + s, 19, "#1c2532", 600))
    b.append(credit("#334"))
    return svg("".join(b), d, "Heliup Holcim Solar Light TPO")


ART = {
    "china-solar-installations-9m-2026-110-gw": china,
    "france-ground-mounted-solar-tender-60-euro-mwh": france,
    "usitc-final-injury-solar-india-indonesia-laos": usitc,
    "china-proposes-export-ban-perovskite-tandem-technology": exportban,
    "first-solar-q3-2026-58-percent-margin-guidance-cut": firstsolar,
    "panasonic-glass-perovskite-panels-sales-mass-production-2029": panasonic,
    "chile-huatacondo-solar-battery-offline-cyberattack": chile,
    "algeria-el-foulia-300-mw-solar-plant-el-oued": algeria,
    "aiko-q3-2026-profit-tianjin-perc-abc-upgrade": aiko,
    "heliup-holcim-solar-light-tpo-lightweight-roof": heliup,
}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/oct-art"
    os.makedirs(out, exist_ok=True)
    for k, f in ART.items():
        open(os.path.join(out, k + ".svg"), "w").write(f())
    print("wrote", len(ART))
