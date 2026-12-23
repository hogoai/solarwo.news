#!/usr/bin/env python3
"""Original concept illustrations for 20 European distributors, installers and EPC contractors
(1200x630 SVG). No logos, product photos or third-party artwork: every shape is drawn here.
Writes to public/images/companies/."""
import importlib.util, math, os, random, sys

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("cb", os.path.join(_here, "company-art-2026-12b.py"))
cb = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(cb)
svg, lin, rad, poly, text, grain, GRAIN, W, H = cb.svg, cb.lin, cb.rad, cb.poly, cb.text, cb.grain, cb.GRAIN, cb.W, cb.H
bg, label, card, cells = cb.bg, cb.label, cb.card, cb.cells
OUT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else os.path.join(_here, "..", "public", "images", "companies")


def stat(x, y, w, kicker, big, sub, acc, fill="#0d1424"):
    return (f'<g transform="translate({x} {y})">' + card(0, 0, w, 132, fill, 0.9, acc, 0.4)
            + text(20, 30, kicker, 12, acc, 700, ls=0.16) + text(20, 82, big, 44, "#fff", 800, ls=0)
            + text(20, 112, sub, 14, "#fff", 500, op=0.82, ls=0.02) + '</g>')


def module(x, y, w, h, fill="#1c3b72", rows=3, cols=6, line="#9cc4ff", skew=0):
    s = f'<g transform="translate({x} {y}) skewX({skew})"><rect width="{w}" height="{h}" rx="3" fill="{fill}" stroke="#dbe8ff" stroke-opacity=".5"/>'
    for i in range(1, cols):
        s += f'<line x1="{w * i / cols:.1f}" y1="0" x2="{w * i / cols:.1f}" y2="{h}" stroke="{line}" stroke-opacity=".35"/>'
    for j in range(1, rows):
        s += f'<line x1="0" y1="{h * j / rows:.1f}" x2="{w}" y2="{h * j / rows:.1f}" stroke="{line}" stroke-opacity=".35"/>'
    return s + '</g>'


def battery(x, y, w=46, h=80, col="#7ef0b0", lvl=0.7):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="#101a2c" stroke="{col}" stroke-width="2.5"/>'
            f'<rect x="{x + w * 0.3}" y="{y - 7}" width="{w * 0.4}" height="7" rx="2" fill="{col}"/>'
            f'<rect x="{x + 6}" y="{y + 6 + (h - 12) * (1 - lvl):.0f}" width="{w - 12}" height="{(h - 12) * lvl:.0f}" rx="3" fill="{col}" opacity=".85"/>')


def house(x, y, w, h, wall, roof, panels=True, pfill="#1d3c78", door="#3a2a20"):
    rh = h * 0.55
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{wall}"/>'
    s += poly([(x - 8, y), (x + w / 2, y - rh), (x + w + 8, y)], roof)
    if panels:
        s += poly([(x + w * 0.56, y - rh * 0.22), (x + w * 0.86, y - rh * 0.22 * 0.1 - 2), (x + w * 0.72, y - rh * 0.62), (x + w * 0.56, y - rh * 0.9 + 6)], pfill, 'stroke="#cfe0ff" stroke-opacity=".5"')
    s += f'<rect x="{x + w * 0.18}" y="{y + h * 0.45}" width="{w * 0.18}" height="{h * 0.55}" fill="{door}"/>'
    s += f'<rect x="{x + w * 0.55}" y="{y + h * 0.3}" width="{w * 0.25}" height="{h * 0.25}" fill="#ffe7a8" opacity=".85"/>'
    return s


def pallet(x, y, kind, col):
    s = f'<rect x="{x}" y="{y + 44}" width="70" height="8" fill="#8a6a44"/><rect x="{x + 4}" y="{y + 52}" width="10" height="6" fill="#6b5034"/><rect x="{x + 56}" y="{y + 52}" width="10" height="6" fill="#6b5034"/>'
    if kind == "mod":
        for i in range(5):
            s += f'<rect x="{x + 2}" y="{y + 36 - i * 8}" width="66" height="7" fill="#1d3c78" stroke="#9cc4ff" stroke-opacity=".5"/>'
    elif kind == "bat":
        s += f'<rect x="{x + 6}" y="{y - 4}" width="26" height="48" rx="4" fill="{col}"/><rect x="{x + 38}" y="{y - 4}" width="26" height="48" rx="4" fill="{col}" opacity=".8"/>'
    else:
        s += f'<rect x="{x + 8}" y="{y + 4}" width="54" height="40" rx="5" fill="#d9dee8"/><circle cx="{x + 35}" cy="{y + 22}" r="6" fill="{col}"/>'
    return s


# 1 Segen: warehouse aisle in perspective + Britain drawn from parcels
def segen():
    d = lin("bg", [(0, "#0b1530"), (1, "#14244a")]) + grain()
    b = [bg()]
    vx, vy = 360, 300
    for side in (-1, 1):
        for k in range(6):
            t = k / 6
            x0 = vx + side * (60 + 300 * t ** 1.4)
            hgt = 40 + 260 * t ** 1.4
            b.append(f'<rect x="{min(x0, x0 + side * (30 + 60 * t)):.0f}" y="{vy - hgt / 2:.0f}" width="{30 + 60 * t:.0f}" height="{hgt:.0f}" fill="#22355f" stroke="#f2b84b" stroke-opacity=".35"/>')
            for j in range(3):
                yy = vy - hgt / 2 + hgt * (j + 0.5) / 3
                col = ["#1d3c78", "#2fbf8f", "#f2b84b"][(j + k) % 3]
                b.append(f'<rect x="{min(x0, x0 + side * (30 + 60 * t)) + 4:.0f}" y="{yy - hgt / 10:.0f}" width="{22 + 60 * t:.0f}" height="{hgt / 6:.0f}" fill="{col}" opacity=".85"/>')
    b.append(poly([(vx - 40, vy + 20), (vx + 40, vy + 20), (vx + 360, 630), (vx - 360, 630)], "#0f1a33"))
    b.append(f'<line x1="{vx}" y1="{vy + 20}" x2="{vx}" y2="630" stroke="#f2b84b" stroke-width="4" stroke-dasharray="16 14" opacity=".7"/>')
    rr = random.Random(4)
    gb = [(930, 120), (960, 160), (950, 200), (985, 240), (1010, 300), (1040, 350), (1060, 410), (1090, 470), (1040, 500), (980, 520), (930, 515), (960, 470), (940, 420), (905, 380), (920, 330), (890, 280), (910, 230), (880, 180)]
    b.append(poly(gb, "#1a2b52", 'stroke="#f2b84b" stroke-opacity=".4" stroke-width="2"'))
    for _ in range(70):
        x, y = rr.uniform(890, 1070), rr.uniform(140, 505)
        b.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="7" height="7" fill="#f2b84b" opacity="{rr.uniform(.25, .8):.2f}"/>')
    b.append('<circle cx="1000" cy="470" r="10" fill="#fff"/><circle cx="1000" cy="470" r="22" fill="none" stroke="#fff" stroke-opacity=".5"/>')
    b.append(text(1018, 500, "Kent", 13, "#fff", 600, op=.8))
    b.append(stat(640, 440, 300, "IN STOCK", "11m+", "products, panels to heat pumps", "#f2b84b"))
    b.append(label(60, 70, "DISTRIBUTOR · UNITED KINGDOM", "Segen", "One trade account from Kent to every roof", acc="#f2b84b"))
    b.append(GRAIN)
    return svg("".join(b), d, "Segen concept illustration")


# 2 Libra Energy: balance scale weighing a module against battery + charger over polder stripes
def libra():
    d = lin("bg", [(0, "#0e2a2a"), (1, "#0a1a22")]) + grain()
    b = [bg()]
    for i in range(14):
        y = 430 + i * 16
        b.append(f'<rect x="0" y="{y}" width="1200" height="9" fill="{["#1e4a3a", "#27604a"][i % 2]}" opacity=".7"/>')
    b.append('<line x1="0" y1="430" x2="1200" y2="430" stroke="#7fd6c2" stroke-opacity=".4"/>')
    cx, cy, tilt = 760, 170, -6
    b.append(f'<rect x="{cx - 8}" y="{cy}" width="16" height="250" fill="#c9d6dc"/><rect x="{cx - 70}" y="410" width="140" height="20" rx="4" fill="#c9d6dc"/>')
    b.append(f'<g transform="rotate({tilt} {cx} {cy})"><rect x="{cx - 280}" y="{cy - 6}" width="560" height="12" rx="6" fill="#e8f1f3"/>')
    for sx, items in ((-260, "mod"), (260, "bat")):
        px = cx + sx
        b.append(f'<line x1="{px}" y1="{cy}" x2="{px - 70}" y2="{cy + 120}" stroke="#e8f1f3" stroke-opacity=".6"/><line x1="{px}" y1="{cy}" x2="{px + 70}" y2="{cy + 120}" stroke="#e8f1f3" stroke-opacity=".6"/>')
        b.append(f'<path d="M{px - 90} {cy + 120} Q{px} {cy + 160} {px + 90} {cy + 120} Z" fill="#7fd6c2"/>')
        if items == "mod":
            b.append(module(px - 60, cy + 46, 120, 74, rows=4, cols=6))
        else:
            b.append(battery(px - 60, cy + 50, 50, 70, "#ffd65c", .8))
            b.append(f'<rect x="{px + 6}" y="{cy + 58}" width="46" height="62" rx="8" fill="#e8f1f3"/><circle cx="{px + 29}" cy="{cy + 80}" r="9" fill="#2fbf8f"/><path d="M{px + 29} {cy + 120} q 20 20 40 6" stroke="#e8f1f3" stroke-width="4" fill="none"/>')
    b.append('</g>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="14" fill="#ffd65c"/>')
    b.append(stat(60, 300, 330, "INSTALLERS SUPPLIED", "1,800+", "solar · storage · e-mobility", "#7fd6c2"))
    b.append(label(60, 70, "DISTRIBUTOR · NETHERLANDS", "Libra Energy", "Weighing storage evenly against solar", acc="#7fd6c2"))
    b.append(GRAIN)
    return svg("".join(b), d, "Libra Energy concept illustration")


# 3 EWS: high-bay warehouse astride the German-Danish border, routes north and south
def ews():
    d = lin("bg", [(0, "#101a2e"), (1, "#1b2a44")]) + grain()
    b = [bg()]
    b.append('<path d="M0 300 C200 280 400 330 600 300 S1000 270 1200 310" stroke="#ff6f61" stroke-width="3" stroke-dasharray="12 10" fill="none"/>')
    b.append(text(1140, 285, "DK", 22, "#ff6f61", 800, "end", op=.9) + text(1140, 345, "DE", 22, "#ffd65c", 800, "end", op=.9))
    wx, wy = 470, 230
    b.append(f'<rect x="{wx}" y="{wy}" width="300" height="190" fill="#2a3a5c" stroke="#9fb3d9" stroke-opacity=".5"/>')
    for i in range(6):
        for j in range(5):
            col = ["#1d3c78", "#ffd65c", "#5bd1a0"][(i + j) % 3]
            b.append(f'<rect x="{wx + 14 + i * 47}" y="{wy + 14 + j * 34}" width="38" height="24" fill="{col}" opacity=".75"/>')
    b.append(f'<rect x="{wx + 300}" y="{wy + 60}" width="150" height="130" fill="#22314e" stroke="#9fb3d9" stroke-opacity=".4" stroke-dasharray="6 6"/>')
    b.append(text(wx + 375, wy + 135, "+100% (2023)", 14, "#ffd65c", 700, "middle"))
    for (x2, y2) in [(560, 70), (700, 50), (980, 80), (1100, 150), (420, 590), (640, 600), (900, 580), (1080, 500)]:
        b.append(f'<path d="M{wx + 150} {wy + 95} Q{(wx + 150 + x2) / 2} {min(wy, y2) - 40 if y2 < 300 else max(wy + 190, y2) + 40} {x2} {y2}" stroke="#ffd65c" stroke-opacity=".5" stroke-width="2" fill="none"/>')
        b.append(f'<circle cx="{x2}" cy="{y2}" r="7" fill="#ffd65c"/>')
    b.append(stat(60, 440, 300, "SINCE", "1985", "Handewitt, by the border", "#ffd65c"))
    b.append(label(60, 70, "DISTRIBUTOR · GERMANY", "EWS", "A wholesaler that ships both ways across the border", acc="#ffd65c"))
    b.append(GRAIN)
    return svg("".join(b), d, "EWS concept illustration")


# 4 Energy3000 solar: Burgenland vineyard slope whose rows turn into panel rows
def energy3000():
    d = lin("bg", [(0, "#ffb36b"), (0.45, "#e8705a"), (1, "#3b2346")]) + grain()
    b = [bg(), '<circle cx="620" cy="250" r="90" fill="#ffe2a0" opacity=".9"/>']
    b.append('<path d="M0 360 Q400 250 1200 330 L1200 630 L0 630Z" fill="#4b2c4e"/>')
    for i in range(16):
        t = i / 15
        y = 380 + t * 260
        x0, x1 = -50, 1250
        vine = i < 7
        col = "#5f8a3a" if vine else "#1d3c78"
        b.append(f'<path d="M{x0} {y - 40 * (1 - t)} Q600 {y - 80 * (1 - t) - 20} {x1} {y - 30 * (1 - t)}" stroke="{col}" stroke-width="{4 + 10 * t:.0f}" fill="none" stroke-linecap="round" opacity=".95"/>')
        if not vine:
            b.append(f'<path d="M{x0} {y - 40 * (1 - t) - 4} Q600 {y - 80 * (1 - t) - 24} {x1} {y - 30 * (1 - t) - 4}" stroke="#9cc4ff" stroke-width="1.5" fill="none" opacity=".5"/>')
    rr = random.Random(7)
    for _ in range(40):
        x, y = rr.uniform(0, 1200), rr.uniform(380, 470)
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr.uniform(3, 6):.1f}" fill="#7a3d6b" opacity=".8"/>')
    b.append(stat(820, 70 + 0, 320, "FAMILY-OWNED SINCE", "2007", "wholesale + plant building", "#ffe2a0", "#3b2346"))
    b.append(label(60, 70, "DISTRIBUTOR · AUSTRIA", "Energy3000 solar", "From vine rows to panel rows in Burgenland", acc="#fff4d6"))
    b.append(GRAIN)
    return svg("".join(b), d, "Energy3000 solar concept illustration")


# 5 VP Solar: Dolomite silhouettes, warehouse at their foot, routes down the length of Italy
def vpsolar():
    d = lin("bg", [(0, "#0f2238"), (1, "#24496b")]) + grain()
    b = [bg()]
    b.append(poly([(0, 330), (90, 230), (150, 270), (230, 190), (300, 260), (360, 215), (450, 300), (520, 240), (600, 330)], "#c7d5e6", 'opacity=".9"'))
    b.append(poly([(0, 330), (90, 230), (120, 255), (60, 330)], "#ffffff", 'opacity=".5"'))
    b.append('<rect x="200" y="300" width="200" height="70" fill="#304a6b" stroke="#ffd65c" stroke-opacity=".6"/>')
    for i in range(5):
        b.append(f'<rect x="{214 + i * 37}" y="315" width="28" height="40" fill="#ffd65c" opacity="{.4 + .1 * i:.2f}"/>')
    boot = [(760, 90), (820, 120), (860, 190), (900, 250), (960, 310), (1020, 360), (1080, 380), (1090, 420), (1040, 430), (1060, 480), (1020, 540), (990, 500), (960, 440), (900, 400), (860, 360), (820, 300), (790, 230), (760, 170)]
    b.append(poly(boot, "#1a3554", 'stroke="#ffd65c" stroke-opacity=".5" stroke-width="2"'))
    rr = random.Random(9)
    pts = [(rr.uniform(790, 1040), rr.uniform(140, 500)) for _ in range(22)]
    pts = [p for p in pts if 0 < (p[0] - 760) * 0.9 - (p[1] - 90) * 0.55 + 80]
    for x, y in pts:
        b.append(f'<path d="M300 300 Q{(300 + x) / 2:.0f} {min(y, 300) - 80:.0f} {x:.0f} {y:.0f}" stroke="#ffd65c" stroke-opacity=".28" fill="none"/>')
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="#ffd65c"/>')
    b.append(stat(60, 430, 340, "SMART PARTNER NETWORK", "~1,000", "PV plants as system integrator", "#ffd65c"))
    b.append(label(60, 70, "DISTRIBUTOR · ITALY", "VP Solar", "From the foot of the Dolomites to the toe of the boot", acc="#ffd65c"))
    b.append(GRAIN)
    return svg("".join(b), d, "VP Solar concept illustration")


# 6 Corab: a steel coil rolled into a C-profile mounting rail, sparks, modules waiting
def corab():
    d = lin("bg", [(0, "#16161c"), (1, "#2a2630")]) + grain()
    b = [bg()]
    b.append('<circle cx="250" cy="360" r="130" fill="#7d8696"/><circle cx="250" cy="360" r="130" fill="none" stroke="#c3cad6" stroke-width="2"/>')
    for r in range(20, 130, 9):
        b.append(f'<circle cx="250" cy="360" r="{r}" fill="none" stroke="#aeb6c4" stroke-opacity=".5"/>')
    b.append('<circle cx="250" cy="360" r="20" fill="#16161c"/>')
    b.append(poly([(250, 230), (560, 300), (560, 330), (250, 260)], "#aeb6c4"))
    for i, x in enumerate([560, 600]):
        b.append(f'<circle cx="{x + 20}" cy="{278 + i * 74}" r="34" fill="#4a5262" stroke="#c3cad6"/>')
    b.append('<path d="M640 300 L1180 300 L1180 330 L1160 330 L1160 312 L660 312 L660 330 L640 330Z" fill="#d6dce6"/>')
    b.append('<rect x="640" y="330" width="540" height="6" fill="#8d96a6"/>')
    rr = random.Random(3)
    for _ in range(40):
        a = rr.uniform(-2.6, -0.4); L = rr.uniform(20, 90)
        b.append(f'<line x1="640" y1="305" x2="{640 + L * math.cos(a):.0f}" y2="{305 + L * math.sin(a):.0f}" stroke="#ffb347" stroke-width="2" opacity="{rr.uniform(.4, 1):.2f}"/>')
    for i in range(4):
        b.append(module(720 + i * 115, 380, 100, 150, rows=6, cols=3, skew=-8))
    b.append(stat(840, 80, 300, "MOUNTING SHIPPED TO", "18", "European countries", "#ffb347", "#1f1d26"))
    b.append(label(60, 70, "DISTRIBUTOR · POLAND", "Corab", "Rails rolled in Bartoszyce, modules from Olsztyn", acc="#ffb347"))
    b.append(GRAIN)
    return svg("".join(b), d, "Corab concept illustration")


# 7 PVO International: procurement board matching container lots to solar parks
def pvo():
    d = lin("bg", [(0, "#0a1f2f"), (1, "#0f3346")]) + grain()
    b = [bg()]
    for i in range(0, 1200, 40):
        b.append(f'<line x1="{i}" y1="0" x2="{i}" y2="630" stroke="#5fd0e0" stroke-opacity=".06"/>')
    for i in range(0, 630, 40):
        b.append(f'<line x1="0" y1="{i}" x2="1200" y2="{i}" stroke="#5fd0e0" stroke-opacity=".06"/>')
    cols = ["#e9a03b", "#d0533b", "#3b8fd0", "#5fd0a0", "#e9d03b"]
    for i in range(5):
        y = 190 + i * 82
        b.append(f'<g transform="translate(470 {y})"><rect width="150" height="56" fill="{cols[i]}"/>')
        for k in range(1, 9):
            b.append(f'<line x1="{k * 16.6:.0f}" y1="4" x2="{k * 16.6:.0f}" y2="52" stroke="#000" stroke-opacity=".25"/>')
        b.append('</g>')
        ty = 160 + ((i * 2) % 5) * 92
        b.append(f'<path d="M620 {y + 28} C720 {y + 28} 760 {ty + 32} 850 {ty + 32}" stroke="{cols[i]}" stroke-width="3" fill="none" opacity=".8"/>')
        b.append(f'<g transform="translate(850 {ty})">' + card(0, 0, 290, 64, "#0d2433", 0.95, cols[i], .6, 8))
        for r in range(3):
            b.append(f'<rect x="{14 + r * 8}" y="{14 + r * 14}" width="150" height="9" fill="#1d3c78" stroke="#9cc4ff" stroke-opacity=".5" transform="skewX(-25)"/>')
        b.append(text(200, 40, ["NL", "DE", "ES", "PL", "IT"][i], 18, "#fff", 800) + '</g>')
    b.append(stat(60, 420, 340, "PROJECT PROCUREMENT", "Since 2015", "part of DCC since 2022", "#5fd0e0", "#0d2433"))
    b.append(label(60, 70, "DISTRIBUTOR · NETHERLANDS", "PVO International", "Matching shiploads to solar parks across Europe", acc="#5fd0e0"))
    b.append(GRAIN)
    return svg("".join(b), d, "PVO International concept illustration")


# 8 Menlo Electric: hub-and-spoke network of ten logistics hubs centred on Warsaw
def menlo():
    d = rad("bg", [(0, "#1c2550"), (1, "#0a0e22")], 0.6, 0.45, 0.8) + grain() + '<filter id="gl"><feGaussianBlur stdDeviation="6"/></filter>'
    b = [bg()]
    hub = (760, 290)
    hubs = [(560, 260), (640, 400), (900, 200), (960, 360), (820, 470), (700, 160), (1060, 260), (520, 420), (880, 560), (1100, 450)]
    rr = random.Random(11)
    for _ in range(140):
        x, y = rr.uniform(450, 1180), rr.uniform(80, 610)
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1.5" fill="#8fa4ff" opacity=".4"/>')
    for x, y in hubs:
        b.append(f'<line x1="{hub[0]}" y1="{hub[1]}" x2="{x}" y2="{y}" stroke="#ff5f8f" stroke-width="2" stroke-opacity=".6"/>')
        for _ in range(4):
            a = rr.uniform(0, 6.28); L = rr.uniform(30, 70)
            b.append(f'<line x1="{x}" y1="{y}" x2="{x + L * math.cos(a):.0f}" y2="{y + L * math.sin(a):.0f}" stroke="#ff5f8f" stroke-opacity=".25"/>')
        b.append(f'<rect x="{x - 12}" y="{y - 9}" width="24" height="18" fill="#ff5f8f"/><polygon points="{x - 14},{y - 9} {x},{y - 19} {x + 14},{y - 9}" fill="#ff9fb9"/>')
    b.append(f'<circle cx="{hub[0]}" cy="{hub[1]}" r="34" fill="#ff5f8f" filter="url(#gl)"/><circle cx="{hub[0]}" cy="{hub[1]}" r="18" fill="#fff"/>')
    b.append(text(hub[0], hub[1] + 58, "Warsaw", 15, "#fff", 700, "middle"))
    b.append(stat(60, 420, 330, "COUNTRIES SERVED", "30+", "through ~10 logistics hubs", "#ff5f8f", "#141a3a"))
    b.append(label(60, 70, "DISTRIBUTOR · POLAND", "Menlo Electric", "A young distributor with a wide web", acc="#ff5f8f"))
    b.append(GRAIN)
    return svg("".join(b), d, "Menlo Electric concept illustration")


# 9 Wattkraft: inverter front as a lit switchboard, DC ripples becoming a clean sine
def wattkraft():
    d = lin("bg", [(0, "#0c0f14"), (1, "#1a2130")]) + grain() + '<filter id="gl"><feGaussianBlur stdDeviation="5"/></filter>'
    b = [bg()]
    b.append('<rect x="560" y="110" width="300" height="400" rx="22" fill="#e9edf3"/><rect x="560" y="110" width="300" height="400" rx="22" fill="none" stroke="#fff"/>')
    b.append('<rect x="600" y="160" width="220" height="110" rx="10" fill="#0e1a2a"/>')
    b.append('<path d="M615 215 ' + " ".join(f"L{615 + i * 4} {215 - 30 * math.sin(i / 5)}" for i in range(48)) + '" stroke="#36e0a0" stroke-width="3" fill="none"/>')
    for i, c in enumerate(["#36e0a0", "#36e0a0", "#ffd65c", "#9aa4b2"]):
        b.append(f'<circle cx="{620 + i * 40}" cy="310" r="9" fill="{c}"/>' + (f'<circle cx="{620 + i * 40}" cy="310" r="14" fill="{c}" filter="url(#gl)" opacity=".6"/>' if i < 3 else ""))
    for i in range(8):
        b.append(f'<rect x="{600 + i * 28}" y="420" width="16" height="50" rx="3" fill="#c3cad6"/>')
    b.append('<path d="M60 300 ' + " ".join(f"L{60 + i * 10} {300 + (12 if i % 2 else -12)}" for i in range(50)) + '" stroke="#ffd65c" stroke-width="3" fill="none" opacity=".8"/>')
    b.append('<path d="M860 300 ' + " ".join(f"L{860 + i * 4} {300 - 50 * math.sin(i / 8)}" for i in range(85)) + '" stroke="#36e0a0" stroke-width="4" fill="none"/>')
    b.append(text(70, 270, "DC", 18, "#ffd65c", 800) + text(1130, 230, "AC", 18, "#36e0a0", 800, "end"))
    brands = ["HUAWEI", "AIKO", "PHONO", "CANADIAN"]
    for i, n in enumerate(brands):
        b.append(f'<g transform="translate({60 + i * 120} 430)">' + card(0, 0, 108, 44, "#16202e", .95, "#36e0a0", .4, 8) + text(54, 28, n, 13, "#fff", 700, "middle", ls=.1) + '</g>')
    b.append(text(60, 500, "distributor for these brands (text only, no logos)", 12, "#fff", 500, op=.55))
    b.append(label(60, 70, "DISTRIBUTOR · GERMANY", "Wattkraft", "Hanover specialist in inverters and modules", acc="#36e0a0"))
    b.append(GRAIN)
    return svg("".join(b), d, "Wattkraft concept illustration")


# 10 Midsummer Energy: a design-tool blueprint of a roof turning into a parts list, narrowboat below
def midsummer():
    d = lin("bg", [(0, "#123a6b"), (1, "#0b2547")]) + grain()
    b = [bg()]
    for i in range(0, 1200, 30):
        b.append(f'<line x1="{i}" y1="0" x2="{i}" y2="630" stroke="#fff" stroke-opacity="{.12 if i % 150 == 0 else .05}"/>')
    for i in range(0, 630, 30):
        b.append(f'<line x1="0" y1="{i}" x2="1200" y2="{i}" stroke="#fff" stroke-opacity="{.12 if i % 150 == 0 else .05}"/>')
    b.append('<rect x="480" y="150" width="360" height="220" fill="none" stroke="#fff" stroke-width="2"/><line x1="480" y1="260" x2="840" y2="260" stroke="#fff" stroke-dasharray="8 6"/>')
    for r in range(2):
        for c in range(6):
            b.append(f'<rect x="{500 + c * 55}" y="{168 + r * 44}" width="50" height="38" fill="#ffd65c" fill-opacity=".25" stroke="#ffd65c"/>')
    b.append(text(660, 400, "6.6 kWp · 12 modules · 2 strings", 14, "#fff", 600, "middle", op=.85))
    items = ["12 × module", "1 × hybrid inverter", "1 × battery 9.5 kWh", "rails · clamps · cable"]
    b.append('<g transform="translate(900 150)">' + card(0, 0, 250, 220, "#0b2547", .9, "#ffd65c", .5))
    for i, s in enumerate(items):
        b.append(f'<rect x="20" y="{34 + i * 44}" width="14" height="14" fill="#ffd65c"/>' + text(46, 46 + i * 44, s, 14, "#fff", 600, ls=.02))
    b.append('</g><path d="M845 260 L895 260" stroke="#ffd65c" stroke-width="3" marker-end=""/>')
    b.append('<path d="M0 560 Q300 545 600 560 T1200 560 L1200 630 L0 630Z" fill="#0a1d38"/>')
    b.append('<path d="M640 535 L1000 535 L980 560 L660 560Z" fill="#2e6b4f"/><rect x="720" y="510" width="200" height="25" fill="#c94f3d"/>')
    b.append(module(760, 496, 80, 14, rows=1, cols=6))
    b.append('<circle cx="1080" cy="110" r="44" fill="#ffd65c" opacity=".9"/>')
    b.append(label(60, 70, "DISTRIBUTOR · UK &amp; IRELAND", "Midsummer Energy", "Design the roof, get the parts list", acc="#ffd65c"))
    b.append(stat(60, 300, 330, "STARTED WITH", "Off-grid", "boats, caravans, cabins", "#ffd65c", "#0b2547"))
    b.append(GRAIN)
    return svg("".join(b), d, "Midsummer Energy concept illustration")


# 11 Otovo: a mosaic of rooftops across Europe, marketplace pins linking homes to local installers
def otovo():
    d = lin("bg", [(0, "#f4efe6"), (1, "#e6dccb")])
    b = [bg()]
    rr = random.Random(13)
    roofs = ["#c0563f", "#6d7b8c", "#3e4a59", "#a8743e", "#8c3f36"]
    for i in range(12):
        for j in range(6):
            x, y = 470 + i * 58, 150 + j * 72
            c = rr.choice(roofs)
            b.append(poly([(x, y + 40), (x + 26, y + 8), (x + 52, y + 40)], c))
            b.append(f'<rect x="{x + 6}" y="{y + 40}" width="40" height="24" fill="#fbf8f2" stroke="#d8cdb9"/>')
            if rr.random() < .45:
                b.append(poly([(x + 28, y + 12), (x + 46, y + 36), (x + 34, y + 36), (x + 24, y + 22)], "#1d3c78"))
    for _ in range(8):
        x, y = 470 + rr.randint(0, 11) * 58 + 26, 150 + rr.randint(0, 5) * 72 + 6
        b.append(f'<path d="M{x} {y} c-14 -18 -14 -34 0 -34 c14 0 14 16 0 34z" fill="#ff6a3d"/><circle cx="{x}" cy="{y - 22}" r="5" fill="#fff"/>')
    b.append(stat(60, 400, 330, "MARKETS", "13", "homes matched to local installers", "#ff6a3d", "#2a2f3a"))
    b.append(text(60, 70, "INSTALLER PLATFORM · NORWAY", 13, "#ff6a3d", 700, ls=.22) + text(60, 116, "Otovo", 42, "#1f2430", 800, ls=.01)
             + text(60, 146, "A marketplace of rooftops, from Oslo outwards", 16, "#1f2430", 500, op=.8, ls=.02))
    return svg("".join(b), d, "Otovo concept illustration")


# 12 Svea Solar: Swedish red houses with batteries pooled into a virtual power plant
def svea():
    d = lin("bg", [(0, "#0b1d3a"), (1, "#24446e")]) + grain() + '<filter id="gl"><feGaussianBlur stdDeviation="5"/></filter>'
    b = [bg()]
    b.append('<path d="M0 470 Q600 430 1200 480 L1200 630 L0 630Z" fill="#e9f0f6"/>')
    xs = [460, 600, 740, 880, 1020]
    for i, x in enumerate(xs):
        b.append(house(x, 400, 100, 80, "#b5302a", "#2a2a2a"))
        b.append(f'<rect x="{x}" y="400" width="100" height="6" fill="#fff"/>')
        b.append(battery(x + 104, 430, 22, 40, "#7ef0b0", .4 + .12 * i))
        b.append(f'<path d="M{x + 115} 425 Q{(x + 115 + 790) / 2} 250 790 170" stroke="#7ef0b0" stroke-opacity=".5" stroke-width="2" fill="none" stroke-dasharray="5 5"/>')
    b.append('<circle cx="790" cy="160" r="44" fill="#7ef0b0" filter="url(#gl)" opacity=".7"/><circle cx="790" cy="160" r="30" fill="#0b1d3a" stroke="#7ef0b0" stroke-width="3"/>')
    b.append(text(790, 166, "VPP", 16, "#7ef0b0", 800, "middle"))
    b.append(stat(60, 300, 320, "CUSTOMERS", "50,000+", "Sweden · Germany · Italy · Belgium", "#7ef0b0", "#0e2546"))
    b.append(label(60, 70, "INSTALLER · SWEDEN", "Svea Solar", "Red houses, pooled batteries, one power plant", acc="#7ef0b0"))
    b.append(GRAIN)
    return svg("".join(b), d, "Svea Solar concept illustration")


# 13 Zonneplan: Dutch terraced gables under a quarter-hour price staircase, battery charging in the dips
def zonneplan():
    d = lin("bg", [(0, "#123b2f"), (1, "#0a241d")]) + grain()
    b = [bg()]
    rr = random.Random(17)
    pts, x = [], 60
    prices = [rr.uniform(.2, 1) for _ in range(44)]
    for k in range(12, 22):
        prices[k] *= .25
    for p in prices:
        y = 390 - p * 130
        pts += [(x, y), (x + 25, y)]
        x += 25
    b.append('<path d="M' + " L".join(f"{a:.0f} {c:.0f}" for a, c in pts) + '" stroke="#ffd65c" stroke-width="3" fill="none"/>')
    b.append(f'<rect x="{60 + 12 * 25}" y="245" width="{10 * 25}" height="150" fill="#7ef0b0" opacity=".12"/>')
    b.append(text(60 + 17 * 25, 238, "cheap quarter hours → charge", 13, "#7ef0b0", 700, "middle"))
    for i in range(8):
        x = 120 + i * 130
        b.append(f'<rect x="{x}" y="440" width="120" height="190" fill="{["#7a3b2e", "#8b4a32", "#6e3428"][i % 3]}"/>')
        b.append(f'<path d="M{x} 440 L{x} 420 L{x + 20} 420 L{x + 20} 400 L{x + 40} 400 L{x + 40} 380 L{x + 80} 380 L{x + 80} 400 L{x + 100} 400 L{x + 100} 420 L{x + 120} 420 L{x + 120} 440Z" fill="{["#7a3b2e", "#8b4a32", "#6e3428"][i % 3]}"/>')
        for r in range(2):
            b.append(f'<rect x="{x + 18 + r * 50}" y="470" width="34" height="44" fill="#ffe7a8" opacity=".8"/>')
        b.append(module(x + 22, 392, 76, 22, rows=1, cols=4))
    b.append(battery(1110, 250, 44, 80, "#7ef0b0", .85))
    b.append(stat(800, 70, 340, "PANEL BUYERS ADDING A BATTERY", "42%", "first ten months of 2026", "#ffd65c", "#0e2f25"))
    b.append(label(60, 70, "INSTALLER &amp; SUPPLIER · NETHERLANDS", "Zonneplan", "Panels, battery and a price that moves every 15 minutes", acc="#ffd65c"))
    b.append(GRAIN)
    return svg("".join(b), d, "Zonneplan concept illustration")


# 14 GOLDBECK SOLAR: aerial perspective of a vast park running to the horizon
def goldbeck():
    d = lin("bg", [(0, "#cfe6f5"), (0.35, "#eaf3f8"), (0.36, "#6f9a4a"), (1, "#3f6a2c")]) + grain()
    b = [bg()]
    vx, vy = 820, 226
    for i in range(26):
        t = (i + 1) / 26
        y = vy + (630 - vy) * t ** 1.6
        hw = 40 + 900 * t ** 1.6
        h = 3 + 26 * t ** 1.6
        b.append(f'<rect x="{vx - hw:.0f}" y="{y:.0f}" width="{2 * hw:.0f}" height="{h:.1f}" fill="#1d3c78"/>')
        b.append(f'<rect x="{vx - hw:.0f}" y="{y:.0f}" width="{2 * hw:.0f}" height="{max(1, h * .2):.1f}" fill="#9cc4ff" opacity=".6"/>')
    for k in range(-8, 9):
        b.append(f'<line x1="{vx}" y1="{vy}" x2="{vx + k * 160}" y2="630" stroke="#3f6a2c" stroke-width="2" opacity=".6"/>')
    b.append(f'<rect x="{vx + 130}" y="{vy + 8}" width="70" height="20" fill="#e8ecef"/><rect x="{vx + 210}" y="{vy + 8}" width="70" height="20" fill="#e8ecef"/>')
    b.append(stat(60, 200, 330, "BUILT, JUNE 2026", "5 GW", "in 20 countries · 1,048 MWp in 2025", "#ffb347", "#1b2a22"))
    b.append(text(60, 70, "EPC · GERMANY", 13, "#b0461f", 700, ls=.22) + text(60, 116, "GOLDBECK SOLAR", 42, "#14202a", 800, ls=.01)
             + text(60, 146, "Rows to the horizon, from Hirschberg to Poland", 16, "#14202a", 500, op=.8, ls=.02))
    b.append(GRAIN)
    return svg("".join(b), d, "GOLDBECK SOLAR concept illustration")


# 15 BELECTRIC: a Franconian field map with park plots, a bee hotel and a 1 GWp milestone flag
def belectric():
    d = lin("bg", [(0, "#efe8d4"), (1, "#e2d6b8")])
    b = [bg()]
    rr = random.Random(19)
    plots = [(520, 180, 270, 170), (810, 180, 340, 120), (810, 320, 160, 200), (990, 320, 160, 200), (520, 370, 270, 200)]
    for i, (x, y, w, h) in enumerate(plots):
        b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{["#cfd9a8", "#d8cf98", "#c4d3a0"][i % 3]}" stroke="#8a7a50" stroke-dasharray="6 4"/>')
        for r in range(int(h / 22)):
            b.append(f'<rect x="{x + 12}" y="{y + 10 + r * 22}" width="{w - 24}" height="11" fill="#1d3c78"/>')
    b.append('<path d="M440 590 C600 520 700 600 900 540 S1150 560 1200 520" stroke="#6fa8c9" stroke-width="10" fill="none" opacity=".8"/>')
    hx, hy = 1040, 560
    for k in range(7):
        a = k * math.pi / 3
        cx, cy = (hx, hy) if k == 6 else (hx + 22 * math.cos(a), hy + 22 * math.sin(a))
        b.append(poly([(cx + 12 * math.cos(m * math.pi / 3 + math.pi / 6), cy + 12 * math.sin(m * math.pi / 3 + math.pi / 6)) for m in range(6)], "#e9b64b", 'stroke="#7a5a20"'))
    b.append('<line x1="795" y1="360" x2="795" y2="270" stroke="#333" stroke-width="3"/><path d="M795 270 L865 288 L795 306Z" fill="#c8102e"/>')
    b.append(text(805, 330, "1 GWp · 2012", 13, "#333", 700))
    b.append(stat(60, 400, 320, "BUILT WORLDWIDE", "~6 GW", "25 years · part of Elevion Group", "#ff7b6b", "#2b2a24"))
    b.append(text(60, 70, "EPC · GERMANY", 13, "#c8102e", 700, ls=.22) + text(60, 116, "BELECTRIC", 42, "#24231e", 800, ls=.01)
             + text(60, 146, "Solar parks drawn like field plots, with room for bees", 16, "#24231e", 500, op=.8, ls=.02))
    return svg("".join(b), d, "BELECTRIC concept illustration")


# 16 Greencells: a construction Gantt chart laid over a solar farm, battery containers at the end
def greencells():
    d = lin("bg", [(0, "#0d1f17"), (1, "#163a2a")]) + grain()
    b = [bg()]
    for i in range(10):
        y = 470 + i * 16
        b.append(f'<rect x="0" y="{y}" width="1200" height="9" fill="#1d3c78" opacity="{.5 + i * .05:.2f}"/>')
    tasks = [("Civil works", 0, 3), ("Piling", 2, 4), ("Mounting", 3, 6), ("Modules", 5, 8), ("Electrical", 6, 9), ("BESS", 8, 10), ("Commissioning", 10, 11)]
    for i, (n, a, z) in enumerate(tasks):
        y = 190 + i * 38
        b.append(text(470, y + 18, n, 13, "#cfe9d9", 600, op=.85))
        b.append(f'<rect x="{620 + a * 48}" y="{y + 2}" width="{(z - a) * 48}" height="22" rx="4" fill="{"#5fd08a" if n != "BESS" else "#ffd65c"}"/>')
    for m in range(12):
        b.append(f'<line x1="{620 + m * 48}" y1="180" x2="{620 + m * 48}" y2="460" stroke="#cfe9d9" stroke-opacity=".12"/>')
    for k in range(3):
        b.append(f'<rect x="{1000 + k * 64}" y="420" width="56" height="40" fill="#e8ecef"/><rect x="{1006 + k * 64}" y="428" width="44" height="6" fill="#ffd65c"/>')
    b.append(stat(60, 300, 330, "DELIVERED", "4.1 GWp+", "in over 20 countries", "#5fd08a", "#0f2a1e"))
    b.append(label(60, 70, "EPC · GERMANY", "Greencells", "Saarbrücken builders of solar farms and storage", acc="#5fd08a"))
    b.append(GRAIN)
    return svg("".join(b), d, "Greencells concept illustration")


# 17 Sunsave: an English semi with a sun made of 240 monthly ticks
def sunsave():
    d = lin("bg", [(0, "#1b1640"), (1, "#3a2a66")]) + grain()
    b = [bg()]
    cx, cy = 820, 300
    for k in range(240):
        a = k / 240 * 2 * math.pi - math.pi / 2
        r1, r2 = 150, 150 + (26 if k % 12 == 0 else 12)
        b.append(f'<line x1="{cx + r1 * math.cos(a):.1f}" y1="{cy + r1 * math.sin(a):.1f}" x2="{cx + r2 * math.cos(a):.1f}" y2="{cy + r2 * math.sin(a):.1f}" stroke="#ffc94d" stroke-width="{2.5 if k % 12 == 0 else 1.2}" opacity="{.95 if k % 12 == 0 else .6}"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="138" fill="#ffc94d" opacity=".12"/>')
    b.append(house(cx - 100, cy + 10, 96, 90, "#d9c3a5", "#4a3a5a"))
    b.append(house(cx + 4, cy + 10, 96, 90, "#cdb595", "#4a3a5a", panels=False))
    b.append(battery(cx + 112, cy + 40, 26, 50, "#7ef0b0", .7))
    b.append(text(cx, cy - 190, "240 months · 20 years", 14, "#ffc94d", 700, "middle"))
    b.append(stat(60, 320, 330, "UPFRONT COST", "£0", "fixed monthly fee, FCA-authorised", "#ffc94d", "#221b4d"))
    b.append(label(60, 70, "INSTALLER · UNITED KINGDOM", "Sunsave", "Solar on subscription, like a phone contract", acc="#ffc94d"))
    b.append(GRAIN)
    return svg("".join(b), d, "Sunsave concept illustration")


# 18 Solfy: Spanish terracotta roofs as interlocking puzzle pieces
def solfy():
    d = lin("bg", [(0, "#fff3e2"), (1, "#f6dcbc")])
    b = [bg()]
    cols = ["#c7623b", "#b4532f", "#d9774a", "#a8482a"]
    for i in range(6):
        for j in range(4):
            x, y = 480 + i * 110, 120 + j * 115
            c = cols[(i + j) % 4]
            path = (f"M{x} {y} h40 a14 14 0 0 1 28 0 h42 v40 a14 14 0 0 0 0 28 v47 h-42 a14 14 0 0 1 -28 0 h-40 v-47 "
                    f"a14 14 0 0 0 0 -28 z")
            b.append(f'<path d="{path}" fill="{c}" stroke="#fff3e2" stroke-width="3"/>')
            for r in range(4):
                b.append(f'<path d="M{x + 8} {y + 18 + r * 22} q 12 -8 24 0 t 24 0 t 24 0 t 24 0" stroke="#7a3016" stroke-opacity=".35" fill="none"/>')
            if (i * 3 + j) % 3 != 1:
                b.append(module(x + 22, y + 28, 66, 50, rows=3, cols=4, skew=-6))
    b.append(stat(60, 400, 330, "ACTIVE INSTALLATIONS", "9,000+", "Ecolium + Samara homes joined in", "#c7623b", "#3a2216"))
    b.append(text(60, 70, "INSTALLER · SPAIN", 13, "#b4532f", 700, ls=.22) + text(60, 116, "Solfy", 42, "#2a1a10", 800, ls=.01)
             + text(60, 146, "Piecing Spain's home-solar market together", 16, "#2a1a10", 500, op=.8, ls=.02))
    return svg("".join(b), d, "Solfy concept illustration")


# 19 SotySolar: a map of Spain dotted with roofs, each tagged with a fixed price and a local installer
def sotysolar():
    d = lin("bg", [(0, "#0f2c4a"), (1, "#163e63")]) + grain()
    b = [bg()]
    spain = [(470, 170), (560, 150), (700, 160), (820, 150), (930, 190), (990, 230), (960, 300), (930, 360), (880, 420), (820, 480), (700, 500), (590, 490), (520, 440), (500, 370), (470, 300), (450, 230)]
    b.append(poly(spain, "#1f4b73", 'stroke="#ffcc33" stroke-opacity=".5" stroke-width="2"'))
    rr = random.Random(23)
    for _ in range(120):
        x, y = rr.uniform(480, 960), rr.uniform(170, 490)
        if (x - 720) ** 2 / 260 ** 2 + (y - 320) ** 2 / 170 ** 2 < 1:
            b.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="6" height="4" fill="#9cc4ff" opacity=".6"/>')
    for x, y in [(560, 230), (700, 300), (860, 260), (640, 430), (800, 420)]:
        b.append(f'<g transform="translate({x} {y})"><path d="M0 0 L60 0 L74 14 L60 28 L0 28Z" fill="#ffcc33"/><circle cx="62" cy="14" r="4" fill="#0f2c4a"/>'
                 + text(8, 19, "€ fixed", 11, "#0f2c4a", 800, ls=0) + '</g>')
        b.append(f'<circle cx="{x - 14}" cy="{y + 14}" r="7" fill="#fff"/><circle cx="{x - 14}" cy="{y + 14}" r="14" fill="none" stroke="#fff" stroke-opacity=".4"/>')
    b.append(stat(60, 420, 340, "INSTALLATIONS IN SPAIN", "10,000+", "financing from about €39 a month", "#ffcc33", "#10304f"))
    b.append(label(60, 70, "INSTALLER PLATFORM · SPAIN", "SotySolar", "One fixed price, one local installer", acc="#ffcc33"))
    b.append(GRAIN)
    return svg("".join(b), d, "SotySolar concept illustration")


# 20 Hello Watt: a French mansard house with panels beside a bar chart of energy offers
def hellowatt():
    d = lin("bg", [(0, "#eef2f8"), (1, "#dfe6f1")])
    b = [bg()]
    x, y = 520, 300
    b.append(f'<rect x="{x}" y="{y}" width="260" height="200" fill="#f6efe2" stroke="#b9ab92"/>')
    b.append(poly([(x - 14, y), (x + 20, y - 110), (x + 240, y - 110), (x + 274, y)], "#4b5563"))
    b.append(poly([(x + 30, y - 100), (x + 230, y - 100), (x + 250, y - 12), (x + 10, y - 12)], "#1d3c78", 'stroke="#cfe0ff" stroke-opacity=".6"'))
    for c in range(1, 6):
        b.append(f'<line x1="{x + 30 + c * 33}" y1="{y - 100}" x2="{x + 10 + c * 40}" y2="{y - 12}" stroke="#9cc4ff" stroke-opacity=".5"/>')
    for k in range(3):
        b.append(f'<rect x="{x + 30 + k * 80}" y="{y + 40}" width="40" height="70" fill="#9fb6cf"/><rect x="{x + 24 + k * 80}" y="{y + 110}" width="52" height="6" fill="#333"/>')
    b.append(f'<rect x="{x + 110}" y="{y + 130}" width="40" height="70" fill="#2d5e8e"/>')
    for i, v in enumerate([.9, .7, .55, .8, .4]):
        bx = 860 + i * 56
        b.append(f'<rect x="{bx}" y="{500 - v * 260:.0f}" width="40" height="{v * 260:.0f}" fill="{"#ff7a59" if i == 4 else "#9fb6cf"}"/>')
    b.append(text(860, 530, "comparing energy offers", 13, "#334", 600, op=.8))
    b.append('<line x1="0" y1="500" x2="1200" y2="500" stroke="#b9ab92"/>')
    b.append(stat(60, 340, 330, "PUBLISHED STARTING PRICE", "€5,990", "for a 3 kWp home system", "#ff7a59", "#22304a"))
    b.append(text(60, 70, "INSTALLER · FRANCE", 13, "#ff7a59", 700, ls=.22) + text(60, 116, "Hello Watt", 42, "#1c2536", 800, ls=.01)
             + text(60, 146, "From quote to grid connection on French roofs", 16, "#1c2536", 500, op=.8, ls=.02))
    return svg("".join(b), d, "Hello Watt concept illustration")


ART = {"segen": segen, "libra-energy": libra, "ews": ews, "energy3000-solar": energy3000, "vp-solar": vpsolar, "corab": corab,
       "pvo-international": pvo, "menlo-electric": menlo, "wattkraft": wattkraft, "midsummer-energy": midsummer,
       "otovo": otovo, "svea-solar": svea, "zonneplan": zonneplan, "goldbeck-solar": goldbeck, "belectric": belectric,
       "greencells": greencells, "sunsave": sunsave, "solfy": solfy, "sotysolar": sotysolar, "hello-watt": hellowatt}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    only = sys.argv[2:]
    for k, f in ART.items():
        if only and k not in only:
            continue
        open(os.path.join(OUT, f"{k}.svg"), "w").write(f())
    print("wrote", len(only) or len(ART))
