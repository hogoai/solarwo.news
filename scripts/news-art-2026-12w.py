#!/usr/bin/env python3
"""Covers for Weekly #9-#12 and their nine supporting reports (1200x630 SVG, rendered to JPG).
Original drawings only: no logos or third-party artwork.
Usage: python3 scripts/news-art-2026-12w.py OUTDIR"""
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


def inverter(x, y, w=110, h=150, body="#e9edf3", led="#36e0a0", antenna=False):
    s = rect(x, y, w, h, body, 'rx="12" stroke="#9aa4b2"') + rect(x + 16, y + 20, w - 32, 40, "#13202f", 'rx="5"')
    s += f'<path d="M{x + 22} {y + 40} ' + " ".join(f"L{x + 22 + i * 3:.0f} {y + 40 - 12 * math.sin(i / 3):.1f}" for i in range(int((w - 44) / 3))) + f'" stroke="{led}" stroke-width="2" fill="none"/>'
    s += f'<circle cx="{x + 24}" cy="{y + 80}" r="5" fill="{led}"/><circle cx="{x + 42}" cy="{y + 80}" r="5" fill="{led}"/>'
    for i in range(5):
        s += rect(x + 16 + i * 16, y + h - 30, 10, 20, "#b9c2cf", 'rx="2"')
    if antenna:
        s += line(x + w - 20, y, x + w - 10, y - 40, "#5b6b80", 3) + f'<circle cx="{x + w - 10}" cy="{y - 44}" r="5" fill="#ff5f5f"/>'
        for r in (12, 22, 32):
            s += f'<path d="M{x + w - 10 - r * .7} {y - 44 - r * .7} A{r} {r} 0 0 1 {x + w - 10 + r * .7} {y - 44 - r * .7}" stroke="#ff5f5f" stroke-width="2" fill="none" opacity=".6"/>'
    return s


# ---------- supporting reports ----------
def fcc():
    d = lg("bg", [(0, "#0d1b2e"), (1, "#18324f")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    # customs gate with two lanes
    b.append(rect(560, 420, 640, 210, "#223a59"))
    b.append(line(880, 420, 880, 630, "#ffd65c", 4, 'stroke-dasharray="18 14"'))
    b.append(rect(600, 150, 560, 46, "#e8423c", 'rx="6" filter="url(#sh)"') + t(880, 182, "COVERED LIST · NEW MODELS", 22, "#fff", 800, "middle", ls=3))
    b.append(rect(600, 196, 14, 260, "#9aa4b2") + rect(1146, 196, 14, 260, "#9aa4b2"))
    # barrier red-white on left lane
    for i in range(8):
        b.append(rect(620 + i * 30, 330, 30, 18, "#e8423c" if i % 2 == 0 else "#fff"))
    b.append(inverter(670, 360, 110, 150, antenna=True))
    b.append(t(725, 545, "new model: stopped", 15, "#ff8f8f", 700, "middle"))
    # green lane
    b.append(inverter(930, 330, 100, 136) + inverter(1050, 360, 100, 136))
    b.append(t(1040, 545, "authorised models: pass", 15, "#7ef0b0", 700, "middle"))
    b.append(kick(60, 110, "UNITED STATES · 28 JULY 2026", "#ffd65c"))
    b.append(t(60, 180, "No new", 58, "#fff", 800))
    b.append(t(60, 240, "foreign inverters", 46, "#fff", 800))
    b.append(t(60, 290, "FCC adds connected inverters made abroad", 19, "#c9d6e8", 500))
    b.append(t(60, 316, "to its national security Covered List", 19, "#c9d6e8", 500))
    for i, s in enumerate(["Installed systems keep running", "Approved models still on sale", "Conditional approval route"]):
        b.append(t(60, 390 + i * 38, "▪ " + s, 19, "#fff", 600))
    b.append(credit())
    return svg("".join(b), d, "FCC inverter Covered List")


def masdar():
    d = lg("bg", [(0, "#cfe4f2"), (.5, "#eef5f8"), (1, "#dfe9ee")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    b.append(poly([(440, 630), (560, 260), (660, 360), (780, 180), (900, 330), (1000, 230), (1200, 420), (1200, 630)], "#6b8a76"))
    b.append(poly([(780, 180), (830, 245), (760, 250)], "#f4f7f8"))
    b.append(poly([(440, 630), (620, 430), (760, 500), (900, 420), (1060, 520), (1200, 480), (1200, 630)], "#557560"))
    # upper and lower reservoirs + pipe
    b.append('<ellipse cx="960" cy="300" rx="70" ry="18" fill="#3a86c8"/>')
    b.append('<ellipse cx="700" cy="560" rx="150" ry="34" fill="#3a86c8"/>')
    b.append('<path d="M760 548 C820 470 880 380 930 312" stroke="#2b3b4a" stroke-width="8" fill="none"/>')
    b.append('<path d="M760 548 C820 470 880 380 930 312" stroke="#7fd0ff" stroke-width="3" fill="none" stroke-dasharray="8 10"/>')
    b.append(poly([(905, 330), (935, 306), (924, 340)], "#7fd0ff"))
    b.append(t(985, 284, "upper reservoir", 13, "#1c3b52", 700))
    b.append(t(700, 610, "pumped hydro >400 MW", 15, "#fff", 800, "middle"))
    # two solar fields
    for (x, y, n, lab) in [(560, 440, 4, "Štedim 115 MW"), (1020, 470, 2, "Krupac 35 MW")]:
        for r in range(3):
            for k in range(n):
                b.append(poly([(x + k * 42 + r * 10, y + r * 22), (x + k * 42 + 36 + r * 10, y + r * 22), (x + k * 42 + 30 + r * 10, y + r * 22 - 12), (x + k * 42 - 6 + r * 10, y + r * 22 - 12)], "#1d3f8f", 'stroke="#cfe0ff" stroke-width="1"'))
        b.append(rect(x - 6, y - 44, 150 if n > 2 else 130, 24, "#fff", 'rx="4" opacity=".9"') + t(x + 4, y - 27, lab, 14, "#1c3b52", 800))
    b.append(kick(60, 110, "MONTENEGRO · 28 JULY 2026", "#0f6b4a"))
    b.append(t(60, 180, "Sun and water", 52, "#14262f", 800))
    b.append(t(60, 238, "in the Balkans", 52, "#14262f", 800))
    b.append(t(60, 290, "Masdar and EPCG start their 2 GW venture", 19, "#33474f", 600))
    for i, s in enumerate(["150 MW of solar", ">400 MW pumped hydro framework", "~100 MW solar today (IRENA)"]):
        b.append(t(60, 370 + i * 38, "▪ " + s, 19, "#14262f", 600))
    b.append(credit("#14262f"))
    return svg("".join(b), d, "Masdar EPCG Montenegro")


def total():
    d = lg("bg", [(0, "#1a1430"), (1, "#2c2350")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    # map card handed between hands
    b.append('<g transform="rotate(-6 820 300)" filter="url(#sh)">' + rect(640, 170, 360, 250, "#f4efe4", 'rx="10"'))
    eu = [(700, 360), (720, 280), (760, 240), (820, 230), (880, 250), (940, 230), (970, 280), (940, 330), (900, 390), (850, 400), (810, 380), (780, 400), (740, 390)]
    b.append(poly(eu, "#d8cfbd", 'stroke="#a89a80"'))
    for (x, y, k) in [(840, 330, "s"), (858, 352, "w"), (790, 270, "s"), (805, 255, "w"), (830, 300, "s")]:
        if k == "s":
            b.append(rect(x - 8, y - 6, 16, 10, "#1d3f8f"))
        else:
            b.append(line(x, y + 10, x, y - 6, "#555", 2) + "".join(line(x, y - 6, x + 10 * math.cos(a), y - 6 + 10 * math.sin(a), "#555", 2) for a in (-1.57, 0.52, 2.62)))
    b.append(t(840, 400, "IT", 13, "#7a6a50", 800) + t(790, 245, "NL", 13, "#7a6a50", 800))
    b.append('</g>')
    # hands (simple shapes)
    b.append(poly([(520, 330), (650, 300), (660, 330), (530, 370)], "#d9a77c") + poly([(1000, 270), (1130, 250), (1140, 285), (1010, 300)], "#c98f63"))
    # pie 1.2 GW half
    cx, cy, r = 1040, 500, 70
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#4a3f7a"/>')
    b.append(f'<path d="M{cx} {cy} L{cx} {cy - r} A{r} {r} 0 0 1 {cx} {cy + r} Z" fill="#ffb347" transform="translate(14 0)"/>')
    b.append(t(cx, cy + 105, "50% of 1.2 GW → KKR", 15, "#ffd9a0", 700, "middle"))
    b.append(t(cx + 8, cy + 6, "€1.8 bn", 16, "#1a1430", 800))
    b.append(kick(60, 110, "EUROPE · 3 AUGUST 2026", "#ffb347"))
    b.append(t(60, 180, "4 GW changes", 54, "#fff", 800))
    b.append(t(60, 240, "hands", 54, "#fff", 800))
    b.append(t(60, 290, "TotalEnergies buys Shell's European onshore", 19, "#d6cfee", 500))
    b.append(t(60, 316, "renewables business", 19, "#d6cfee", 500))
    for i, s in enumerate(["500 MW built or building", "Mainly Italy and the Netherlands", "Deal to close by end-2026"]):
        b.append(t(60, 390 + i * 38, "▪ " + s, 19, "#fff", 600))
    b.append(credit())
    return svg("".join(b), d, "TotalEnergies Shell KKR")


def seg():
    d = lg("bg", [(0, "#f3d7a8"), (1, "#e8b97a")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    b.append(rect(520, 250, 640, 260, "#e9e4da", 'filter="url(#sh)"'))
    b.append(poly([(520, 250), (840, 190), (1160, 250)], "#c9c1b2"))
    # lone star on roof
    st = [(840 + 26 * math.cos(math.pi / 2 + k * math.pi / 5) * (1 if k % 2 == 0 else .42), 215 - 26 * math.sin(math.pi / 2 + k * math.pi / 5) * (1 if k % 2 == 0 else .42)) for k in range(10)]
    b.append(poly(st, "#b0302a"))
    # conveyor with modules
    b.append(rect(540, 440, 600, 12, "#5b6b80"))
    for k in range(6):
        b.append(panel(560 + k * 96, 380, 84, 56, 3, 6))
    for k in range(4):
        b.append(rect(560 + k * 150, 290, 110, 60, "#cfd7e3", 'stroke="#9aa4b2"'))
    # stacked bars
    bars = [("2025", 2), ("2026", 6), ("2027", 10.6)]
    for i, (lab, v) in enumerate(bars):
        x = 70 + i * 120
        h = v * 22
        b.append(rect(x, 560 - h, 80, h, "#1d3f8f" if i < 2 else "#b0302a", 'filter="url(#sh)"'))
        b.append(t(x + 40, 560 - h - 10, f"{v:g} GW", 18, "#3a2410", 800, "middle") + t(x + 40, 586, lab, 15, "#3a2410", 700, "middle"))
    b.append(kick(60, 90, "TEXAS · 7 AUGUST 2026", "#8a2a1a"))
    b.append(t(60, 160, "4 GW more", 58, "#2a1a0a", 800))
    b.append(t(60, 210, "SEG Solar opens Tomball module plant", 20, "#4a3420", 600))
    b.append(t(60, 236, "≈70,000 modules a day by 2027", 20, "#4a3420", 600))
    b.append(credit("#2a1a0a"))
    return svg("".join(b), d, "SEG Solar Tomball")


def germany():
    d = lg("bg", [(0, "#101820"), (1, "#1e2a36")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    # stylised Germany as grid of states (hexagonal-ish tiles)
    tiles = {"SH": (760, 90), "MV": (860, 110), "HB": (700, 160), "NI": (760, 190), "HH": (810, 150), "BB": (900, 200), "BE": (920, 170),
             "ST": (840, 230), "NW": (680, 260), "HE": (760, 290), "TH": (840, 300), "SN": (920, 290), "RP": (680, 340), "SL": (640, 380),
             "BW": (740, 420), "BY": (860, 410)}
    vals = {"BY": 429, "BW": 266, "RP": 239, "NW": 233, "NI": 225}
    for k, (x, y) in tiles.items():
        v = vals.get(k, 0)
        w, h = (150, 110) if k == "BY" else (70, 50)
        col = "#ffcc33" if k == "BY" else ("#e0a81e" if v else "#34485c")
        b.append(rect(x - w / 2, y - h / 2, w, h, col, f'rx="8" opacity="{0.6 + v / 1000:.2f}"'))
        b.append(t(x, y + 6 if k != "BY" else y - 10, k, 15 if k != "BY" else 22, "#101820" if v else "#b8c7d6", 800, "middle"))
        if v:
            b.append(t(x, y + (24 if k != "BY" else 22), f"{v} MW", 12 if k != "BY" else 20, "#101820", 800, "middle"))
    # price tag
    b.append('<g transform="rotate(8 1060 470)" filter="url(#sh)">' + poly([(980, 430), (1130, 430), (1170, 470), (1130, 510), (980, 510)], "#fff") +
             f'<circle cx="1140" cy="470" r="8" fill="#101820"/>' + t(1000, 482, "4.79 ct", 34, "#101820", 800) + '</g>')
    b.append(t(1060, 560, "average, per kWh (was 4.94)", 14, "#c8d4df", 600, "middle"))
    b.append(kick(60, 110, "GERMANY · 18 AUGUST 2026", "#ffcc33"))
    b.append(t(60, 180, "2.1 GW", 70, "#fff", 800))
    b.append(t(60, 232, "of solar parks awarded", 26, "#fff", 700))
    for i, (a, v) in enumerate([("Bids", "3.17 GW / 401"), ("Winners", "261"), ("Range", "4.38–4.97 ct")]):
        y = 300 + i * 60
        b.append(line(60, y + 40, 480, y + 40, "#34485c", 1) + t(60, y + 26, a, 19, "#b8c7d6", 600) + t(480, y + 26, v, 21, "#fff", 800, "end"))
    b.append(credit())
    return svg("".join(b), d, "Germany solar tender August 2026")


def saatvik():
    d = lg("bg", [(0, "#ffe9c7"), (.6, "#fff6e6"), (1, "#9fd3e0")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    b.append('<path d="M0 520 Q300 500 600 530 T1200 520 L1200 630 L0 630Z" fill="#5fb3c9"/>')
    b.append(t(1150, 600, "Bay of Bengal", 14, "#fff", 700, "end"))
    for i, (lab, w) in enumerate([("PHASE I · 2.4 GW cells + 4 GW modules", 300), ("PHASE II · 3.6 GW cells", 360)]):
        x = 520 + i * 320
        b.append(rect(x, 330, 290, 170, "#f2f2f2" if i == 0 else "#ffffff", 'filter="url(#sh)" stroke="#c9c9c9"'))
        b.append(poly([(x, 330), (x + 145, 290), (x + 290, 330)], "#d9d9d9"))
        b.append(rect(x + 10, 308 - 0, 270, 18, "#1d3f8f" if i == 0 else "#e8701a", 'rx="3"'))
        b.append(t(x + 145, 322, lab, 11, "#fff", 800, "middle"))
        if i == 1:
            b.append(rect(x, 330, 290, 170, "none", 'stroke="#e8701a" stroke-width="3" stroke-dasharray="10 8"'))
            b.append(t(x + 145, 430, "FY2028", 34, "#e8701a", 800, "middle"))
        else:
            for k in range(5):
                for j in range(3):
                    b.append(rect(x + 20 + k * 52, 360 + j * 40, 40, 30, "#2a4fa8", 'stroke="#cfe0ff"'))
    # stream of cells into module
    for k in range(9):
        b.append(rect(360 + k * 18, 520 - k * 2, 14, 14, "#2a4fa8", 'stroke="#cfe0ff" stroke-width=".8"'))
    b.append(kick(60, 110, "INDIA · 17 AUGUST 2026", "#b8460f"))
    b.append(t(60, 180, "Made-in-India", 52, "#2a1a0a", 800))
    b.append(t(60, 238, "cells", 52, "#2a1a0a", 800))
    b.append(t(60, 290, "Saatvik signs MoU for 3.6 GW at Gopalpur, Odisha", 19, "#4a3420", 600))
    for i, s in enumerate(["Phase I ramp-up from late August", "ALMM-II inspection in September", "6 GW cells when complete"]):
        b.append(t(60, 370 + i * 38, "▪ " + s, 19, "#2a1a0a", 600))
    b.append(credit("#2a1a0a"))
    return svg("".join(b), d, "Saatvik Odisha cells")


def dimension():
    d = lg("bg", [(0, "#0c2a24"), (1, "#123d33")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    # eastern US silhouette (simplified)
    us = [(560, 160), (700, 140), (840, 130), (980, 120), (1080, 140), (1120, 200), (1100, 260), (1060, 300), (1080, 360), (1040, 420), (980, 470), (900, 500), (820, 520), (700, 520), (600, 480), (560, 400), (540, 300)]
    b.append(poly(us, "#1e5446", 'stroke="#5fd0a0" stroke-opacity=".4" stroke-width="2"'))
    states = [("IL", 640, 330), ("NY", 1010, 190), ("NJ", 1060, 260), ("PA", 960, 250), ("VA", 970, 360)]
    rr = random.Random(4)
    for n, x, y in states:
        for _ in range(6):
            dx, dy = rr.uniform(-40, 40), rr.uniform(-28, 28)
            b.append(rect(x + dx, y + dy, 16, 8, "#1d3f8f", 'stroke="#9cc4ff" stroke-width=".8"'))
        b.append(t(x, y - 36, n, 15, "#9ff0c8", 800, "middle"))
    # coin stack
    for k in range(9):
        b.append(f'<ellipse cx="1080" cy="{560 - k * 12}" rx="60" ry="14" fill="#d9a520" stroke="#7a5a10"/>')
    b.append(t(1080, 448, "$857 m", 22, "#ffd65c", 800, "middle"))
    b.append(kick(60, 110, "UNITED STATES · 18 AUGUST 2026", "#7ef0b0"))
    b.append(t(60, 180, "Community", 54, "#fff", 800))
    b.append(t(60, 240, "solar money", 54, "#fff", 800))
    for i, (a, v) in enumerate([("New projects", "29 · 149 MW"), ("Credit facility", "$650 m"), ("Target", "1 GW by 2028")]):
        y = 300 + i * 60
        b.append(line(60, y + 40, 480, y + 40, "#2a5c4e", 1) + t(60, y + 26, a, 19, "#a8d8c4", 600) + t(480, y + 26, v, 21, "#fff", 800, "end"))
    b.append(credit())
    return svg("".join(b), d, "Dimension Energy community solar")


def chinacells():
    d = lg("bg", [(0, "#2b0f0f"), (1, "#3e1616")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    # two stacks of cells: Jul 2025 vs Jul 2026
    base = 540
    for i, (lab, gw, col) in enumerate([("July 2025", 72.6, "#7a3a3a"), ("July 2026", 65.79, "#f05a3c")]):
        x = 640 + i * 230
        n = int(gw / 3)
        for k in range(n):
            b.append(poly([(x, base - k * 14), (x + 140, base - k * 14), (x + 170, base - k * 14 - 10), (x + 30, base - k * 14 - 10)], col, 'stroke="#2b0f0f" stroke-width="1"'))
        b.append(t(x + 85, base + 30, lab, 17, "#f3d9cf", 700, "middle"))
        b.append(t(x + 85, base - n * 14 - 24, f"{gw:.1f} GW", 22, "#fff" if i else "#e7b0a0", 800, "middle"))
    b.append(poly([(1090, 230), (1130, 230), (1130, 300), (1150, 300), (1110, 340), (1070, 300), (1090, 300)], "#ffcc33"))
    b.append(t(1110, 370, "−9.4%", 30, "#ffcc33", 800, "middle"))
    b.append(t(640, 610, "July 2025 bar derived from the reported −9.4% change", 12, "#e7b0a0", 500))
    b.append(kick(60, 110, "CHINA · NBS · 18 AUGUST 2026", "#ffcc33"))
    b.append(t(60, 180, "Fewer cells", 58, "#fff", 800))
    b.append(t(60, 232, "from China's factories", 26, "#f3d9cf", 700))
    for i, (a, v) in enumerate([("Jan–Jul output", "446.08 GW (−13.6%)"), ("July solar generation", "+5.6%"), ("Power equipment", "−13.9%")]):
        y = 300 + i * 60
        b.append(line(60, y + 40, 520, y + 40, "#5a2626", 1) + t(60, y + 26, a, 19, "#e7b0a0", 600) + t(520, y + 26, v, 21, "#fff", 800, "end"))
    b.append(credit())
    return svg("".join(b), d, "China July cell output")


def maxeon():
    d = lg("bg", [(0, "#f1ede4"), (1, "#e2dccf")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    # TOPCon cross-section
    x, y = 600, 440
    layers = [("silver grid", "#c9ced6", 10), ("SiNx / AlOx", "#5a7ec8", 14), ("n-type wafer", "#2a3f6b", 80), ("tunnel oxide", "#e9c46a", 6), ("poly-Si (n+)", "#8a6a9e", 16), ("rear metal", "#c9ced6", 10)]
    for n, c, h in layers:
        b.append(rect(x, y, 480, h, c, 'stroke="#fff" stroke-opacity=".4"'))
        b.append(t(x + 490, y + h / 2 + 5, n, 12, "#4a4a4a", 600))
        y += h
    b.append(t(600, 430, "TOPCon cell (schematic)", 14, "#4a4a4a", 700))
    # court document with stamp
    b.append('<g transform="rotate(-8 760 220)" filter="url(#sh)">' + rect(620, 80, 300, 300, "#fff", 'stroke="#cfc8b8"'))
    for k in range(9):
        b.append(rect(650, 120 + k * 22, 240 - (k % 3) * 40, 8, "#d8d2c4"))
    b.append('</g>')
    b.append('<g transform="rotate(-18 790 260)" opacity=".92">' + rect(660, 220, 280, 90, "none", 'stroke="#c8102e" stroke-width="7" rx="8"') +
             t(800, 258, "DISMISSED", 32, "#c8102e", 800, "middle", ls=4) + t(800, 292, "WITH PREJUDICE", 20, "#c8102e", 800, "middle", ls=3) + '</g>')
    # three crossed seals
    for k in range(3):
        cx = 1010 + k * 60
        b.append(f'<circle cx="{cx}" cy="140" r="24" fill="none" stroke="#9a7b2e" stroke-width="3"/>' + t(cx, 146, "P", 18, "#9a7b2e", 800, "middle"))
        b.append(line(cx - 22, 118, cx + 22, 162, "#c8102e", 4))
    b.append(t(1070, 190, "3 TOPCon patents", 13, "#4a4a4a", 700, "middle"))
    b.append(kick(60, 110, "UNITED STATES · 18 AUGUST 2026", "#c8102e"))
    b.append(t(60, 180, "Case closed", 54, "#1c1c1c", 800))
    b.append(t(60, 232, "Maxeon v. Canadian Solar", 26, "#3a3a3a", 700))
    for i, s in enumerate(["Filed March 2024, E.D. Texas", "PTAB invalidated claims in January", "Cannot be refiled on these patents"]):
        b.append(t(60, 320 + i * 38, "▪ " + s, 19, "#1c1c1c", 600))
    b.append(credit("#333"))
    return svg("".join(b), d, "Maxeon Canadian Solar patent")


# ---------- weeklies ----------
def week_header(b, issue, dates, col, dark=True):
    fg = "#fff" if dark else "#1c1c1c"
    b.append(t(60, 70, "SOLARWO GLOBAL SOLAR WEEKLY", 15, col, 800, ls=4))
    b.append(t(60, 118, f"Issue #{issue}", 40, fg, 800) + t(320, 118, dates, 22, fg, 600, op=.8))


def w9():
    # vintage travel poster, five panels
    d = lg("bg", [(0, "#f2e3c4"), (1, "#e9d3a6")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    week_header(b, 9, "27–31 July 2026", "#b3401a", dark=False)
    cols = ["#2f5d8c", "#b3401a", "#2a8c7a", "#3b2a5c", "#5f7f3a"]
    labs = ["USA · INVERTERS", "CHINA · PRICES", "INDIA · FLOATING", "CHILE · BATTERIES", "MONTENEGRO"]
    for i in range(5):
        x = 60 + i * 220
        b.append(rect(x, 160, 200, 400, cols[i], 'rx="6" filter="url(#sh)"'))
        b.append(rect(x + 10, 170, 180, 330, "#f7ecd6", 'rx="4"'))
        b.append(t(x + 100, 538, labs[i], 14, "#f7ecd6", 800, "middle", ls=1.5))
        cx = x + 100
        if i == 0:
            b.append(inverter(cx - 45, 300, 90, 120, antenna=True))
            for k in range(4):
                b.append(rect(cx - 80 + k * 40, 440, 40, 14, "#c8102e" if k % 2 == 0 else "#fff"))
        elif i == 1:
            b.append(poly([(cx - 60, 260), (cx + 40, 260), (cx + 70, 300), (cx + 40, 340), (cx - 60, 340)], "#fff", 'stroke="#b3401a" stroke-width="3"'))
            b.append(t(cx - 40, 310, "¥ cost", 22, "#b3401a", 800))
            b.append(f'<circle cx="{cx + 20}" cy="400" r="40" fill="none" stroke="#3a3a3a" stroke-width="8"/>' + line(cx + 48, 428, cx + 80, 470, "#3a3a3a", 10))
        elif i == 2:
            b.append(f'<ellipse cx="{cx}" cy="400" rx="80" ry="40" fill="#5fb3c9"/>')
            for r in range(3):
                for k in range(3):
                    b.append(rect(cx - 55 + k * 38 + r * 6, 370 + r * 18, 32, 12, "#1d3f8f", 'stroke="#cfe0ff" stroke-width=".8"'))
            b.append(sun(cx + 50, 240, 22, "#e8a01a", 12, 10))
        elif i == 3:
            b.append(rect(cx - 80, 300, 160, 180, "#20183a"))
            b.append(f'<circle cx="{cx + 50}" cy="330" r="16" fill="#f7ecd6"/>')
            for k in range(3):
                b.append(rect(cx - 70 + k * 50, 400, 40, 60, "#d9dee8") + rect(cx - 62 + k * 50, 410, 24, 6, "#7ef0b0"))
        else:
            b.append(poly([(cx - 85, 470), (cx - 30, 300), (cx + 10, 360), (cx + 50, 280), (cx + 85, 470)], "#5f7f3a"))
            b.append(f'<ellipse cx="{cx}" cy="460" rx="50" ry="12" fill="#5fb3c9"/>')
            for k in range(3):
                b.append(rect(cx - 70 + k * 28, 420, 22, 10, "#1d3f8f"))
    b.append(credit("#4a3a20"))
    return svg("".join(b), d, "Weekly 9")


def w10():
    # card catalogue with five drawers
    d = lg("bg", [(0, "#2a1d12"), (1, "#3d2a1a")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    week_header(b, 10, "3–7 August 2026", "#e8c27a")
    b.append(rect(60, 160, 1080, 420, "#7a5232", 'rx="10" filter="url(#sh)"'))
    labs = [("US", "$0.38/W floor"), ("CHINA", "polysilicon pact"), ("EUROPE", "4 GW to Total"), ("SPAIN", "€433 m + storage"), ("TEXAS", "4 GW factory")]
    for i, (a, v) in enumerate(labs):
        x = 80 + i * 212
        b.append(rect(x, 180, 196, 380, "#9a6a42", 'rx="6" stroke="#5a3a20" stroke-width="3"'))
        b.append(rect(x + 38, 196, 120, 46, "#f4ead2", 'stroke="#5a3a20"') + t(x + 98, 216, a, 13, "#3a2410", 800, "middle", ls=2) + t(x + 98, 234, v, 11, "#3a2410", 600, "middle"))
        b.append(f'<circle cx="{x + 98}" cy="268" r="10" fill="#d9b06a" stroke="#5a3a20" stroke-width="2"/>')
        cx = x + 98
        b.append(rect(x + 18, 300, 160, 240, "#f4ead2", 'rx="4"'))
        if i == 0:
            b.append(poly([(cx - 60, 360), (cx + 30, 360), (cx + 60, 400), (cx + 30, 440), (cx - 60, 440)], "#fff", 'stroke="#2f5d8c" stroke-width="3"') + t(cx - 45, 408, "$0.38/W", 20, "#2f5d8c", 800))
            b.append(t(cx, 490, "from 4 Dec", 14, "#3a2410", 700, "middle"))
        elif i == 1:
            b.append(poly([(cx - 30, 420), (cx - 10, 380), (cx + 25, 375), (cx + 40, 410), (cx + 15, 440), (cx - 20, 445)], "#9aa4b2", 'stroke="#5b6b80" stroke-width="2"'))
            b.append(poly([(cx - 70, 470), (cx - 10, 455), (cx + 10, 470), (cx + 70, 455)], "none", 'stroke="#b3401a" stroke-width="6" stroke-linecap="round"'))
            b.append(t(cx, 350, "8 makers", 16, "#b3401a", 800, "middle"))
        elif i == 2:
            b.append(poly([(cx - 50, 440), (cx - 40, 380), (cx + 10, 360), (cx + 50, 390), (cx + 40, 440)], "#d8cfbd", 'stroke="#a89a80"'))
            b.append(f'<circle cx="{cx - 5}" cy="410" r="6" fill="#1d3f8f"/><circle cx="{cx - 20}" cy="380" r="6" fill="#1d3f8f"/>')
            b.append(t(cx, 490, "IT · NL", 16, "#3a2410", 800, "middle"))
        elif i == 3:
            b.append(sun(cx - 30, 360, 18, "#e8a01a", 10, 8))
            b.append(rect(cx, 380, 40, 70, "#2a3a4a", 'rx="5"') + rect(cx + 8, 400, 24, 40, "#7ef0b0"))
            b.append(t(cx, 490, "524 projects", 14, "#3a2410", 700, "middle"))
        else:
            b.append(rect(cx - 60, 390, 120, 60, "#e3ddd0", 'stroke="#9aa4b2"') + poly([(cx - 60, 390), (cx, 365), (cx + 60, 390)], "#c9c1b2"))
            b.append(t(cx, 490, "Tomball", 16, "#3a2410", 800, "middle"))
    b.append(credit("#e8c27a"))
    return svg("".join(b), d, "Weekly 10")


def w11():
    # filmstrip
    d = lg("bg", [(0, "#0b0b10"), (1, "#1a1a24")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    week_header(b, 11, "10–14 August 2026", "#ffcc33")
    b.append(rect(0, 170, W, 380, "#202028"))
    for k in range(0, W, 40):
        b.append(rect(k + 10, 182, 20, 16, "#0b0b10", 'rx="3"') + rect(k + 10, 522, 20, 16, "#0b0b10", 'rx="3"'))
    frames = ["TEXAS · $10.1 bn", "INDIA · 50 GW", "ITALY · €80/MWh", "ECLIPSE · 12 AUG", "SMA · BACK IN PROFIT"]
    for i, lab in enumerate(frames):
        x = 30 + i * 230
        b.append(rect(x, 210, 210, 300, "#f2efe6"))
        b.append(t(x + 105, 496, lab, 13, "#1a1a24", 800, "middle", ls=1))
        cx = x + 105
        if i == 0:
            b.append(rect(cx - 80, 330, 160, 110, "#c9c1b2") + poly([(cx - 80, 330), (cx, 300), (cx + 80, 330)], "#a89a80"))
            b.append(poly([(cx, 240), (cx + 22, 272), (cx, 304), (cx - 22, 272)], "#5fb3e9", 'stroke="#fff"'))
        elif i == 1:
            for k, (lab, v) in enumerate([("2025", 49), ("H1 26", 34), ("2026F", 50)]):
                b.append(rect(cx - 70 + k * 50, 450 - v * 3.6, 38, v * 3.6, "#e8701a" if k == 2 else "#1d6f5a"))
                b.append(t(cx - 51 + k * 50, 450 - v * 3.6 - 6, (">" if k == 2 else "") + str(v), 13, "#1a1a24", 800, "middle"))
                b.append(t(cx - 51 + k * 50, 466, lab, 10, "#1a1a24", 700, "middle"))
        elif i == 2:
            b.append(rect(cx - 60, 250, 120, 170, "#fff", 'stroke="#9a9a9a"'))
            for k in range(6):
                b.append(rect(cx - 45, 275 + k * 18, 90 - (k % 2) * 30, 6, "#cfcfcf"))
            b.append(t(cx, 455, "€80", 30, "#2a8c4a", 800, "middle"))
        elif i == 3:
            b.append(f'<circle cx="{cx}" cy="300" r="46" fill="#ffcc33"/><circle cx="{cx + 22}" cy="292" r="44" fill="#1a1a24"/>')
            b.append(f'<path d="M{cx - 90} 450 Q{cx - 30} 360 {cx} 420 T{cx + 90} 450" stroke="#e8701a" stroke-width="4" fill="none"/>')
        else:
            b.append(inverter(cx - 45, 270, 90, 130))
            b.append(poly([(cx - 20, 440), (cx + 10, 410), (cx + 40, 425), (cx + 80, 380)], "none", 'stroke="#2a8c4a" stroke-width="5"'))
    b.append(credit())
    return svg("".join(b), d, "Weekly 11")


def w12():
    # newspaper front page
    d = lg("bg", [(0, "#f4f1ea"), (1, "#e8e3d8")]) + SHADOW
    b = [rect(0, 0, W, H, "url(#bg)")]
    b.append(t(600, 70, "THE SOLAR WEEKLY", 44, "#1c1c1c", 800, "middle", ls=4))
    b.append(line(60, 88, 1140, 88, "#1c1c1c", 3) + line(60, 94, 1140, 94, "#1c1c1c", 1))
    b.append(t(60, 116, "Issue #12 · 17–21 August 2026", 16, "#3a3a3a", 700) + t(1140, 116, "SOLARWO GLOBAL SOLAR WEEKLY", 14, "#3a3a3a", 700, "end", ls=2))
    # lead story left large
    b.append(rect(60, 140, 520, 440, "#fff", 'stroke="#cfc8b8"'))
    b.append(t(80, 180, "GERMANY: 2.1 GW AT 4.79 ct", 24, "#1c1c1c", 800))
    for k, (x, y, w, h) in enumerate([(120, 220, 80, 60), (210, 210, 70, 70), (290, 240, 80, 60), (150, 300, 90, 70), (260, 310, 160, 120)]):
        b.append(rect(x, y, w, h, "#e0a81e" if k == 4 else "#d8d2c4", 'rx="6"'))
    b.append(t(340, 380, "BY 429 MW", 18, "#1c1c1c", 800, "middle"))
    for k in range(5):
        b.append(rect(80, 470 + k * 18, 480 - (k % 2) * 60, 7, "#d8d2c4"))
    stories = [("CHINA: CELLS −9.4%", "c"), ("INDIA: 3.6 GW CELL PLANT", "i"), ("US: PATENT CASE CLOSED", "p"), ("US: $857 M COMMUNITY SOLAR", "d")]
    for k, (h, kind) in enumerate(stories):
        x = 600 + (k % 2) * 275
        y = 140 + (k // 2) * 225
        b.append(rect(x, y, 260, 210, "#fff", 'stroke="#cfc8b8"'))
        b.append(t(x + 14, y + 30, h, 14, "#1c1c1c", 800))
        cx, cy = x + 130, y + 120
        if kind == "c":
            for j in range(6):
                b.append(rect(cx - 50, cy + 40 - j * 12, 100, 9, "#c84a3a"))
            b.append(poly([(cx + 70, cy - 30), (cx + 90, cy - 30), (cx + 90, cy), (cx + 100, cy), (cx + 80, cy + 20), (cx + 60, cy), (cx + 70, cy)], "#c84a3a"))
        elif kind == "i":
            b.append(rect(cx - 70, cy - 10, 140, 60, "#e8e3d8", 'stroke="#9a9a9a"') + poly([(cx - 70, cy - 10), (cx, cy - 36), (cx + 70, cy - 10)], "#c9c1b2"))
            b.append(t(cx, cy + 28, "3.6 GW", 18, "#e8701a", 800, "middle"))
        elif kind == "p":
            b.append(rect(cx - 60, cy - 40, 120, 90, "#f7f4ec", 'stroke="#cfc8b8"'))
            b.append('<g transform="rotate(-14 %d %d)">' % (cx, cy) + rect(cx - 70, cy - 14, 140, 34, "none", 'stroke="#c8102e" stroke-width="4" rx="4"') + t(cx, cy + 9, "DISMISSED", 18, "#c8102e", 800, "middle") + '</g>')
        else:
            for j in range(6):
                b.append(f'<ellipse cx="{cx}" cy="{cy + 50 - j * 10}" rx="40" ry="10" fill="#d9a520" stroke="#7a5a10"/>')
            for j in range(3):
                b.append(rect(cx + 60, cy - 10 + j * 18, 30, 10, "#1d3f8f"))
    b.append(credit("#333"))
    return svg("".join(b), d, "Weekly 12")


ART = {
    "fcc-foreign-inverter-ban-covered-list": fcc,
    "masdar-epcg-montenegro-150-mw-solar-pumped-hydro": masdar,
    "totalenergies-buys-shell-european-onshore-renewables-kkr": total,
    "seg-solar-tomball-texas-4-gw-module-factory": seg,
    "germany-solar-tender-august-2026-2-1-gw-4-79-cents": germany,
    "saatvik-solar-odisha-3-6-gw-cell-plant": saatvik,
    "dimension-energy-857-million-distributed-solar": dimension,
    "china-july-2026-solar-cell-output-falls-9-4-percent": chinacells,
    "maxeon-canadian-solar-topcon-patent-case-dismissed": maxeon,
    "weekly-2026-31-fcc-inverters-samr-floating-solar": w9,
    "weekly-2026-32-section-232-polysilicon-pact-totalenergies": w10,
    "weekly-2026-33-tesla-crystal-sun-india-50-gw-eclipse": w11,
    "weekly-2026-34-germany-4-79-cents-china-cells-saatvik": w12,
}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/wk-art"
    os.makedirs(out, exist_ok=True)
    for k, f in ART.items():
        open(os.path.join(out, k + ".svg"), "w").write(f())
    print("wrote", len(ART))
