#!/usr/bin/env python3
"""Original concept illustrations for the O&M, reuse and recycling companies (1200x630 SVG).
No logos or third-party artwork: every shape is drawn here. Writes to public/images/companies/."""
import importlib.util, math, os, random, sys

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("ca", os.path.join(_here, "company-art.py"))
ca = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(ca)
svg, lin, rad, poly, text, grain, GRAIN, stars, W, H = ca.svg, ca.lin, ca.rad, ca.poly, ca.text, ca.grain, ca.GRAIN, ca.stars, ca.W, ca.H
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(_here, "..", "public", "images", "companies")


def bg(id_="bg"):
    return f'<rect width="{W}" height="{H}" fill="url(#{id_})"/>'


def panel(x, y, w, h, fill="#1c3f78", frame="#c9d3df", rows=3, cols=6, op=1, extra=""):
    s = [f'<g opacity="{op}" {extra}><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{fill}" stroke="{frame}" stroke-width="2"/>']
    for i in range(1, cols):
        s.append(f'<line x1="{x + w * i / cols:.1f}" y1="{y}" x2="{x + w * i / cols:.1f}" y2="{y + h}" stroke="#fff" stroke-opacity=".18"/>')
    for j in range(1, rows):
        s.append(f'<line x1="{x}" y1="{y + h * j / rows:.1f}" x2="{x + w}" y2="{y + h * j / rows:.1f}" stroke="#fff" stroke-opacity=".18"/>')
    s.append('</g>')
    return "".join(s)


def label(x, y, kicker, name, sub, col="#fff", acc="#ffd65c"):
    return (text(x, y, kicker, 13, acc, 700, ls=0.22) + text(x, y + 46, name, 42, col, 800, ls=0.01)
            + text(x, y + 76, sub, 16, col, 500, op=0.8, ls=0.02))


# 1. NovaSource: drone + thermal inspection over trackers at dusk
def novasource():
    d = lin("bg", [(0, "#1d1036"), (0.55, "#7a2f55"), (1, "#f08a4b")]) + rad("sun", [(0, "#ffe7a8"), (1, "#ff9a4d", 0)]) \
        + lin("gr", [(0, "#21173a"), (1, "#0b0a18")]) + grain()
    b = [bg(), stars(40, 3, 200, 0.5), '<circle cx="930" cy="360" r="220" fill="url(#sun)" opacity=".8"/>',
         '<circle cx="930" cy="372" r="46" fill="#ffd88a"/>', f'<rect y="380" width="{W}" height="250" fill="url(#gr)"/>']
    # tracker rows in perspective
    for k in range(6):
        y = 400 + k * 38 + k * k * 3
        sc = 0.6 + k * 0.12
        for i in range(-2, 12):
            x = 600 + (i - 5) * 120 * sc
            w, h = 100 * sc, 22 * sc
            hot = (k, i) in [(2, 3), (4, 7), (3, 9), (5, 2)]
            b.append(poly([(x, y), (x + w, y), (x + w - 8 * sc, y + h), (x - 8 * sc, y + h)], "#2d3f7a" if not hot else "#3b2f6a",
                          'stroke="#8fa0d8" stroke-opacity=".35"'))
            if hot:
                cx, cy = x + w * 0.45, y + h / 2
                b.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{9 * sc:.0f}" fill="#ff3b3b" opacity=".9"/>'
                         f'<rect x="{cx - 20 * sc:.0f}" y="{cy - 16 * sc:.0f}" width="{40 * sc:.0f}" height="{32 * sc:.0f}" fill="none" stroke="#ff5a5a" stroke-width="2"/>')
    # thermal camera cone
    b.append('<polygon points="560,190 420,470 760,470" fill="#ffd65c" opacity=".08"/><polygon points="560,190 420,470 760,470" fill="none" stroke="#ffd65c" stroke-opacity=".5" stroke-dasharray="6 6"/>')
    # drone
    b.append('<g transform="translate(560 170)"><rect x="-46" y="-10" width="92" height="20" rx="8" fill="#e8ecf4"/>'
             '<rect x="-14" y="8" width="28" height="18" rx="5" fill="#222"/><circle cx="0" cy="18" r="6" fill="#ff5a5a"/>'
             + "".join(f'<line x1="{sx * 46}" y1="0" x2="{sx * 92}" y2="-14" stroke="#e8ecf4" stroke-width="5"/>'
                       f'<ellipse cx="{sx * 92}" cy="-18" rx="40" ry="5" fill="#fff" opacity=".35"/>' for sx in (-1, 1)) + '</g>')
    # thermal readout
    b.append('<g transform="translate(880 70)"><rect width="250" height="150" rx="10" fill="#0d0b1c" opacity=".75" stroke="#ff9a4d" stroke-opacity=".6"/>'
             + text(18, 30, "IR SCAN · STRING 14", 12, "#ff9a4d", 700, ls=0.18)
             + "".join(f'<rect x="{18 + i * 37}" y="48" width="32" height="70" fill="{c}"/>' for i, c in enumerate(["#2b1d8f", "#5b2bb5", "#c2338a", "#ff5a3b", "#ffd65c", "#5b2bb5"]))
             + text(18, 138, "Δ +18 °C hot spot", 13, "#fff", 600, ls=0.04) + '</g>')
    b.append(label(60, 80, "OPERATIONS &amp; MAINTENANCE", "NovaSource", "Independent solar O&amp;M at fleet scale"))
    b.append(GRAIN)
    return svg("".join(b), d, "NovaSource Power Services concept illustration")


# 2. RES: service van at dawn, solar + batteries + wind
def res():
    d = lin("bg", [(0, "#fbd9a6"), (0.5, "#f6b9a0"), (1, "#a9cfd8")]) + lin("h1", [(0, "#6f9f5a"), (1, "#3f6d3a")]) \
        + lin("h2", [(0, "#4f8247"), (1, "#24502c")]) + rad("sun", [(0, "#fff6d8"), (1, "#ffd08a", 0)]) + grain()
    b = [bg(), '<circle cx="250" cy="250" r="200" fill="url(#sun)"/><circle cx="250" cy="250" r="44" fill="#fff1c4"/>',
         '<path d="M0 330 C200 260 420 300 600 280 S1000 240 1200 290 V630 H0Z" fill="url(#h1)"/>']
    # wind turbines on ridge
    for x, y, s, a in [(820, 260, 1, 10), (950, 240, 0.85, 50), (1080, 262, 0.7, 85)]:
        b.append(f'<g transform="translate({x} {y}) scale({s})"><polygon points="-3,0 3,0 5,170 -5,170" fill="#f4f4f0"/>'
                 + "".join(f'<path d="M0 0 L{-6} {-4} L0 -90 L6 -4Z" fill="#f4f4f0" transform="rotate({a + k * 120})"/>' for k in range(3))
                 + '<circle r="6" fill="#ddd"/></g>')
    b.append('<path d="M0 410 C260 360 520 400 760 370 S1060 350 1200 380 V630 H0Z" fill="url(#h2)"/>')
    # solar rows
    for r in range(3):
        for i in range(8):
            b.append(panel(40 + i * 72 + r * 18, 400 + r * 34, 62, 24, "#22407a", "#dfe6ee", 2, 4))
    # batteries
    for i in range(4):
        b.append(f'<g transform="translate({690 + i * 66} 402)"><rect width="58" height="40" fill="#f2f2ee" stroke="#b8bfc6"/>'
                 f'<rect x="6" y="8" width="20" height="24" fill="#cfd6dc"/><rect x="32" y="8" width="20" height="24" fill="#cfd6dc"/>'
                 f'<circle cx="50" cy="5" r="2.5" fill="#46c46a"/></g>')
    # road
    b.append('<path d="M-20 630 C300 540 700 520 1220 500 L1220 545 C760 565 420 590 160 630Z" fill="#4a4a4f"/>'
             '<path d="M80 615 C400 545 760 535 1220 522" fill="none" stroke="#f2e6a0" stroke-width="3" stroke-dasharray="26 22"/>')
    # van
    b.append('<g transform="translate(560 470)"><path d="M0 40 V8 Q0 0 8 0 H118 Q132 0 140 14 L156 30 Q162 34 162 42 V58 H0Z" fill="#fbfbf8" stroke="#2c3e50" stroke-width="2"/>'
             '<path d="M118 6 H128 L148 30 H118Z" fill="#9cc6dc"/><rect x="10" y="22" width="96" height="10" fill="#e5a24a"/>'
             '<circle cx="34" cy="60" r="13" fill="#222"/><circle cx="34" cy="60" r="5" fill="#bbb"/><circle cx="130" cy="60" r="13" fill="#222"/><circle cx="130" cy="60" r="5" fill="#bbb"/>'
             '<polygon points="162,40 240,30 240,54" fill="#fff6c8" opacity=".5"/></g>')
    b.append(label(60, 70, "ASSET MANAGEMENT &amp; O&amp;M", "RES", "Solar, storage and wind plants kept running", "#1f2d33", "#b8461f"))
    b.append(GRAIN)
    return svg("".join(b), d, "RES concept illustration")


# 3. SecondSol: warehouse shelves + price tags + Europe route network
def secondsol():
    d = lin("bg", [(0, "#eef1ea"), (1, "#d8dfd2")]) + lin("sh", [(0, "#d17a2b"), (1, "#a85a1a")]) + grain()
    b = [bg()]
    # route network on the right
    pts = [(860, 150), (930, 230), (1010, 180), (1080, 260), (960, 320), (880, 290), (1040, 370), (920, 420), (1110, 150)]
    for a, c in [(0, 1), (1, 2), (2, 8), (1, 4), (4, 5), (4, 6), (3, 6), (2, 3), (5, 7), (6, 7), (0, 5)]:
        (x1, y1), (x2, y2) = pts[a], pts[c]
        b.append(f'<path d="M{x1} {y1} Q{(x1 + x2) / 2} {min(y1, y2) - 30} {x2} {y2}" fill="none" stroke="#2f7a64" stroke-width="2" stroke-dasharray="5 5"/>')
    for i, (x, y) in enumerate(pts):
        b.append(f'<circle cx="{x}" cy="{y}" r="{9 if i == 1 else 6}" fill="{"#d17a2b" if i == 1 else "#2f7a64"}" stroke="#fff" stroke-width="2"/>')
    b.append(text(948, 222, "MEININGEN", 11, "#a85a1a", 800, ls=0.16))
    # shelving unit
    x0, y0 = 70, 210
    for lvl in range(4):
        y = y0 + lvl * 100
        b.append(f'<rect x="{x0}" y="{y + 80}" width="660" height="10" fill="url(#sh)"/>')
        r = random.Random(lvl)
        x = x0 + 12
        while x < x0 + 620:
            kind = r.choice(["mod", "mod", "mod", "inv"])
            if kind == "mod":
                n = r.randint(3, 6)
                for k in range(n):
                    b.append(f'<rect x="{x + k * 5}" y="{y + 18 - k * 2}" width="14" height="{62 + k * 2}" fill="{r.choice(["#203a6e", "#1e2b4a", "#2c4f8a"])}" stroke="#b7c0cc"/>')
                w = n * 5 + 18
                if r.random() < 0.5:
                    b.append(f'<g transform="translate({x + w / 2} {y + 12}) rotate(-8)"><rect x="-22" y="-10" width="44" height="20" rx="3" fill="#ffd65c" stroke="#a85a1a"/>'
                             f'<circle cx="-16" cy="0" r="2.5" fill="#a85a1a"/>' + text(4, 5, f"€{r.randint(19, 89)}", 11, "#3b2a10", 800, "middle", ls=0) + '</g>')
            else:
                w = 46
                b.append(f'<rect x="{x}" y="{y + 30}" width="40" height="50" rx="4" fill="#e9ecef" stroke="#9aa3ad"/><rect x="{x + 8}" y="{y + 40}" width="24" height="10" fill="#2f7a64"/>')
            x += w + 14
    for xx in (x0, x0 + 652):
        b.append(f'<rect x="{xx}" y="{y0 - 10}" width="8" height="410" fill="#8a4a16"/>')
    b.append(label(70, 70, "REUSE &amp; SECOND LIFE", "SecondSol", "A marketplace for used modules, inverters and spare parts", "#1f2d2a", "#a85a1a"))
    b.append(GRAIN)
    return svg("".join(b), d, "SecondSol concept illustration")


# 4. PV CYCLE: ring of trucks around stylised Europe
def pv_cycle():
    d = rad("bg", [(0, "#16514a"), (1, "#082624")], 0.5, 0.55, 0.75) + grain() + \
        '<marker id="ah" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#9be7c4"/></marker>'
    cx, cy, R = 760, 330, 230
    b = [bg()]
    # stylised dot-map of Europe
    r = random.Random(7)
    for i in range(520):
        a, rr = r.uniform(0, 2 * math.pi), R * 0.78 * math.sqrt(r.random())
        x, y = cx + rr * math.cos(a) * 1.05, cy + rr * math.sin(a) * 0.9
        if (x - cx) ** 2 / 1.0 + (y - cy - 40) ** 2 / 0.5 < 160 ** 2 or (x > cx - 40 and y < cy):
            b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2.4" fill="#8fd3b5" opacity="{r.uniform(.25, .6):.2f}"/>')
    # circular arrows
    for k in range(3):
        a1, a2 = k * 120 + 10, k * 120 + 100
        p1 = (cx + R * math.cos(math.radians(a1)), cy + R * math.sin(math.radians(a1)))
        p2 = (cx + R * math.cos(math.radians(a2)), cy + R * math.sin(math.radians(a2)))
        b.append(f'<path d="M{p1[0]:.0f} {p1[1]:.0f} A{R} {R} 0 0 1 {p2[0]:.0f} {p2[1]:.0f}" fill="none" stroke="#9be7c4" stroke-width="6" marker-end="url(#ah)" opacity=".85"/>')
    # trucks and collection points
    for k in range(6):
        a = math.radians(k * 60 + 60)
        x, y = cx + (R + 40) * math.cos(a), cy + (R + 40) * math.sin(a)
        if k % 2:
            b.append(f'<g transform="translate({x:.0f} {y:.0f})"><rect x="-30" y="-14" width="40" height="24" fill="#f3f5f2"/><path d="M10 -6 H22 L30 4 V10 H10Z" fill="#9be7c4"/>'
                     '<circle cx="-18" cy="12" r="5" fill="#222"/><circle cx="20" cy="12" r="5" fill="#222"/>'
                     '<rect x="-26" y="-10" width="30" height="6" fill="#1c3f78"/><rect x="-26" y="-2" width="30" height="6" fill="#1c3f78"/></g>')
        else:
            b.append(f'<g transform="translate({x:.0f} {y:.0f})"><circle r="22" fill="#0e3b36" stroke="#9be7c4" stroke-width="2"/>'
                     '<rect x="-10" y="-12" width="20" height="24" fill="#1c3f78" stroke="#cfe" stroke-width="1.5"/><path d="M-12 -14 L12 14" stroke="#ffd65c" stroke-width="2"/></g>')
    # recycling plant at centre
    b.append(f'<g transform="translate({cx} {cy + 20})"><rect x="-50" y="-30" width="100" height="50" fill="#e8efe9"/><polygon points="-50,-30 -20,-55 10,-30 40,-55 50,-30" fill="#c9d6cc"/>'
             '<rect x="30" y="-80" width="12" height="50" fill="#c9d6cc"/><circle cx="36" cy="-92" r="9" fill="#fff" opacity=".4"/></g>')
    b.append(label(60, 90, "TAKE-BACK &amp; COMPLIANCE", "PV CYCLE", "Collecting end-of-life panels across Europe", "#fff", "#9be7c4"))
    b.append(text(60, 230, "COLLECT", 15, "#9be7c4", 800, ls=0.3) + text(60, 260, "TRANSPORT", 15, "#9be7c4", 800, op=.75, ls=0.3)
             + text(60, 290, "TREAT", 15, "#9be7c4", 800, op=.55, ls=0.3) + text(60, 320, "REPORT", 15, "#9be7c4", 800, op=.4, ls=0.3))
    b.append(GRAIN)
    return svg("".join(b), d, "PV CYCLE concept illustration")


# 5. Reiling: crusher funnel → glittering glass cullet, aluminium & copper bins
def reiling():
    d = lin("bg", [(0, "#1a2630"), (1, "#0b1218")]) + lin("fn", [(0, "#ffb21e"), (1, "#c97a00")]) + lin("gl", [(0, "#d8f3ef"), (1, "#7cc2bd")]) + grain()
    b = [bg()]
    # panels entering
    for i in range(4):
        b.append(panel(380 + i * 34, 40 + i * 18, 110, 60, "#203a6e", "#c9d3df", 2, 4, 1, f'transform="rotate({20 + i * 8} {430 + i * 34} {70 + i * 18})"'))
    # funnel
    b.append('<polygon points="360,180 720,180 600,330 480,330" fill="url(#fn)"/><rect x="480" y="330" width="120" height="60" fill="#8a5600"/>'
             '<rect x="350" y="170" width="380" height="16" fill="#ffcc4a"/>'
             + "".join(f'<polygon points="{378 + i * 50},172 {392 + i * 50},172 {385 + i * 50},184" fill="#222"/>' for i in range(7)))
    # cullet pile
    r = random.Random(5)
    b.append('<path d="M330 600 Q540 380 750 600Z" fill="url(#gl)" opacity=".9"/>')
    for _ in range(220):
        x = r.uniform(360, 720); top = 600 - (1 - ((x - 540) / 210) ** 2) * 210
        y = r.uniform(top + 5, 598); s = r.uniform(3, 9)
        b.append(poly([(x, y - s), (x + s, y), (x, y + s * 0.6), (x - s * 0.8, y)], r.choice(["#effffb", "#bfe9e3", "#9fd8d1", "#ffffff"]), f'opacity="{r.uniform(.5, 1):.2f}"'))
    for _ in range(26):
        x, y = r.uniform(380, 700), r.uniform(430, 590)
        b.append(f'<path d="M{x:.0f} {y - 7:.0f}V{y + 7:.0f}M{x - 7:.0f} {y:.0f}H{x + 7:.0f}" stroke="#fff" stroke-width="1.5" opacity=".9"/>')
    b.append('<g opacity=".7">' + "".join(f'<rect x="{r.uniform(500, 580):.0f}" y="{r.uniform(395, 470):.0f}" width="4" height="4" fill="#dff"/>' for _ in range(30)) + '</g>')
    # bins
    for x, col, name, frag in [(820, "#b9c2cc", "ALUMINIUM", "#dfe5ea"), (990, "#b8642f", "COPPER", "#e88a4a")]:
        b.append(f'<g transform="translate({x} 430)"><polygon points="0,0 140,0 128,150 12,150" fill="#2b3a46" stroke="{col}" stroke-width="3"/>'
                 + "".join(f'<rect x="{r.uniform(15, 115):.0f}" y="{r.uniform(-14, 6):.0f}" width="{r.uniform(10, 26):.0f}" height="5" fill="{frag}" transform="rotate({r.uniform(-40, 40):.0f})"/>' for _ in range(14))
                 + text(70, 90, name, 13, col, 800, "middle", ls=0.18) + '</g>')
    b.append(text(780, 120, "50,000 t", 64, "#ffb21e", 800, ls=0) + text(782, 150, "PER YEAR · MÜNSTER", 14, "#fff", 700, op=.7, ls=0.2))
    b.append(label(60, 400, "RECYCLING", "Reiling", "Mechanical glass &amp; module recycling", "#fff", "#ffb21e"))
    b.append(GRAIN)
    return svg("".join(b), d, "Reiling concept illustration")


# 6. Solar Materials: conveyor through heat tunnel, layers peeling apart
def solar_materials():
    d = lin("bg", [(0, "#101b2e"), (1, "#1f1030")]) + lin("tun", [(0, "#ff7a1a"), (0.5, "#ffd14a"), (1, "#ff7a1a")], 0, 0, 1, 0) \
        + rad("glow", [(0, "#ffb347", 0.7), (1, "#ffb347", 0)]) + grain()
    b = [bg(), '<ellipse cx="600" cy="330" rx="330" ry="190" fill="url(#glow)"/>']
    # conveyor
    b.append('<rect x="0" y="388" width="1200" height="18" fill="#3a3f4a"/>' + "".join(f'<circle cx="{x}" cy="397" r="7" fill="#7b8190"/>' for x in range(20, 1200, 40)))
    # incoming modules
    for x in (40, 200):
        b.append(f'<rect x="{x}" y="356" width="130" height="10" fill="#c9eef0" opacity=".8"/><rect x="{x}" y="366" width="130" height="10" fill="#203a6e"/>'
                 f'<rect x="{x}" y="376" width="130" height="10" fill="#eee"/><rect x="{x - 4}" y="352" width="138" height="38" fill="none" stroke="#c9d3df" stroke-width="3"/>')
    # tunnel
    b.append('<path d="M430 400 V260 Q600 170 770 260 V400Z" fill="#26283a" stroke="url(#tun)" stroke-width="10"/>'
             '<path d="M455 400 V272 Q600 195 745 272 V400Z" fill="url(#tun)" opacity=".55"/>'
             + "".join(f'<path d="M{470 + i * 46} 392 q8 -18 0 -36 q-8 -18 0 -36" fill="none" stroke="#fff3c2" stroke-width="2" opacity=".6"/>' for i in range(6)))
    b.append(text(600, 450, "THERMO-MECHANICAL · NO CHEMICALS", 12, "#ffd14a", 800, "middle", ls=0.2))
    # outgoing separated layers peeling up
    layers = [("#c9eef0", "GLASS", -60), ("#3556a0", "SILICON", -18), ("#d9dde3", "SILVER", 22), ("#9aa3ad", "ALUMINIUM", 62)]
    for i, (c, n, dy) in enumerate(layers):
        x0 = 800
        b.append(f'<path d="M{x0} 380 C{x0 + 80} 380 {x0 + 120} {380 + dy} {x0 + 200} {380 + dy} H1150" fill="none" stroke="{c}" stroke-width="12" stroke-linecap="round" opacity=".95"/>')
        b.append(text(1160, 385 + dy, n, 12, c, 800, "end", ls=0.18) if False else text(1000, 372 + dy, n, 12, c, 800, ls=0.18))
    r = random.Random(4)
    b.append("".join(f'<circle cx="{r.uniform(900, 1150):.0f}" cy="{r.uniform(395, 410):.0f}" r="{r.uniform(1, 2.6):.1f}" fill="#fff"/>' for _ in range(28)))
    b.append(label(60, 80, "RECYCLING · MAGDEBURG", "Solar Materials", "Splitting panels into high-purity glass, silicon and silver", "#fff", "#ffd14a"))
    b.append(GRAIN)
    return svg("".join(b), d, "Solar Materials concept illustration")


# 7. Flaxres: container in solar park emitting white flash
def flaxres():
    d = lin("bg", [(0, "#0c1f3a"), (1, "#2a5d7a")]) + rad("fl", [(0, "#ffffff"), (0.3, "#eaf6ff", 0.85), (1, "#bfe3ff", 0)]) + lin("gr", [(0, "#3b5f4b"), (1, "#1d3527")]) + grain()
    b = [bg(), stars(50, 9, 250, 0.6), f'<rect y="430" width="{W}" height="200" fill="url(#gr)"/>']
    for r_ in range(2):
        for i in range(11):
            b.append(panel(20 + i * 110 + r_ * 30, 440 + r_ * 60, 96, 36, "#1c3466", "#8fa5c0", 2, 5, .8))
    # flash
    b.append('<circle cx="560" cy="360" r="300" fill="url(#fl)"/>')
    for k in range(16):
        a = math.radians(k * 22.5)
        b.append(f'<line x1="{560 + 70 * math.cos(a):.0f}" y1="{360 + 70 * math.sin(a):.0f}" x2="{560 + (230 if k % 2 else 160) * math.cos(a):.0f}" y2="{360 + (230 if k % 2 else 160) * math.sin(a):.0f}" stroke="#fff" stroke-width="{3 if k % 2 else 1.5}" opacity=".75"/>')
    # container
    b.append('<g transform="translate(400 330)"><rect width="320" height="120" fill="#e86a2c"/>'
             + "".join(f'<rect x="{6 + i * 14}" y="6" width="8" height="108" fill="#c4521c"/>' for i in range(22))
             + '<rect x="250" y="0" width="70" height="120" fill="#fff" opacity=".95"/><polygon points="250,0 200,-30 200,150 250,120" fill="#c4521c"/></g>')
    # module splitting
    b.append('<g transform="translate(820 200)"><rect x="0" y="0" width="200" height="16" fill="#d8f3ff" opacity=".85" transform="rotate(-10)"/>'
             '<rect x="0" y="40" width="200" height="16" fill="#2d4f9a" transform="rotate(-4)"/>'
             + "".join(f'<rect x="{20 + i * 30}" y="{80 + (i % 2) * 8}" width="22" height="22" fill="#3a63b8" transform="rotate({i * 7})"/>' for i in range(6))
             + text(210, 4, "GLASS", 12, "#d8f3ff", 800, ls=0.18) + text(210, 54, "CELL LAYER", 12, "#9fb8ef", 800, ls=0.18) + '</g>')
    b.append(label(60, 70, "RECYCLING · DRESDEN", "Flaxres", "Light pulses that separate a module in seconds", "#fff", "#bfe3ff"))
    b.append(GRAIN)
    return svg("".join(b), d, "Flaxres concept illustration")


# 8. ROSI: lab glassware, silver droplet, silicon chunks, Alpine peaks
def rosi():
    d = lin("bg", [(0, "#dfe9f2"), (1, "#f6f2ea")]) + lin("mt", [(0, "#8fa6bf"), (1, "#c7d4e0")]) + lin("ag", [(0, "#ffffff"), (0.5, "#c9ced6"), (1, "#7d8593")], 0, 0, 1, 1) \
        + lin("liq", [(0, "#b7d7ee", 0.6), (1, "#7fb3d9", 0.8)]) + grain()
    b = [bg()]
    b.append(poly([(0, 400), (180, 250), (290, 320), (430, 180), (560, 280), (690, 150), (860, 300), (1000, 190), (1200, 340), (1200, 630), (0, 630)], "url(#mt)"))
    b.append(poly([(430, 180), (466, 222), (446, 230), (420, 216), (398, 218)], "#fff") + poly([(690, 150), (720, 190), (690, 185), (665, 180)], "#fff") + poly([(180, 250), (208, 282), (172, 276), (152, 280)], "#fff"))
    b.append('<rect y="430" width="1200" height="200" fill="#ece6da"/><rect y="430" width="1200" height="6" fill="#d6cdbd"/>')
    # flask
    b.append('<g transform="translate(560 200)"><path d="M-30 0 H30 V90 L110 220 Q118 236 100 236 H-100 Q-118 236 -110 220 L-30 90Z" fill="#fff" opacity=".55" stroke="#5f7894" stroke-width="3"/>'
             '<path d="M-74 160 H74 L104 222 Q108 230 98 230 H-98 Q-108 230 -104 222Z" fill="url(#liq)"/>'
             '<ellipse cx="0" cy="196" rx="34" ry="26" fill="url(#ag)" stroke="#6c7582"/><ellipse cx="-10" cy="186" rx="10" ry="6" fill="#fff" opacity=".9"/>'
             '<rect x="-36" y="-10" width="72" height="12" rx="3" fill="#5f7894"/></g>')
    # test tube rack
    for i, c in enumerate(["#c9ced6", "#3a4a66", "#a7d3c9"]):
        b.append(f'<g transform="translate({820 + i * 46} 300)"><rect x="-12" y="0" width="24" height="130" rx="12" fill="#fff" opacity=".6" stroke="#5f7894" stroke-width="2"/><rect x="-10" y="70" width="20" height="58" rx="10" fill="{c}"/></g>')
    b.append('<rect x="790" y="390" width="150" height="14" fill="#8a6a45"/>')
    # silicon chunks
    r = random.Random(2)
    for _ in range(9):
        x, y, s = r.uniform(250, 420), r.uniform(405, 450), r.uniform(14, 30)
        b.append(poly([(x, y), (x + s, y - s * 0.6), (x + s * 1.8, y), (x + s * 1.2, y + s * 0.5), (x + s * 0.2, y + s * 0.5)], r.choice(["#5d6675", "#4a5260", "#727c8c"]), 'stroke="#9aa6b8" stroke-width="1"'))
    b.append(text(330, 500, "SILICON", 12, "#4a5260", 800, "middle", ls=0.2) + text(560, 470, "SILVER", 12, "#6c7582", 800, "middle", ls=0.2))
    b.append(label(60, 80, "RECYCLING · GRENOBLE", "ROSI", "Recovering pure silicon and silver for new cells", "#1e2a3a", "#4b7aa8"))
    b.append(GRAIN)
    return svg("".join(b), d, "ROSI concept illustration")


# 9. SolarCycle: glass furnace in Georgia pines → new solar glass
def solarcycle():
    d = lin("bg", [(0, "#f4c27a"), (0.6, "#e88a5a"), (1, "#7a3e4a")]) + lin("mol", [(0, "#fff3b0"), (0.5, "#ffb02e"), (1, "#ff5a1a")], 0, 0, 1, 0) \
        + lin("sheet", [(0, "#d6f4f6", 0.95), (1, "#8fd0d8", 0.8)], 0, 0, 1, 1) + rad("glow", [(0, "#ffd27a", 0.8), (1, "#ffd27a", 0)]) + grain()
    b = [bg()]
    # pines
    r = random.Random(11)
    for layer, (col, base, hmin) in enumerate([("#5b3a4a", 380, 90), ("#3b2a3a", 420, 120)]):
        for _ in range(26):
            x = r.uniform(-20, 1220); h = r.uniform(hmin, hmin + 80)
            b.append(poly([(x, base - h), (x + h * 0.18, base), (x - h * 0.18, base)], col))
        b.append(f'<rect y="{base}" width="1200" height="{630 - base}" fill="{col}"/>')
    # furnace
    b.append('<ellipse cx="430" cy="380" rx="260" ry="150" fill="url(#glow)"/>'
             '<g transform="translate(300 250)"><rect x="0" y="40" width="260" height="170" fill="#4a3240"/><path d="M0 40 Q130 -40 260 40Z" fill="#5d3e4e"/>'
             '<rect x="190" y="-90" width="30" height="110" fill="#5d3e4e"/><circle cx="205" cy="-110" r="18" fill="#fff" opacity=".25"/><circle cx="225" cy="-140" r="24" fill="#fff" opacity=".15"/>'
             '<path d="M70 210 V130 Q130 90 190 130 V210Z" fill="url(#mol)"/></g>')
    # cullet stream entering from left
    for _ in range(60):
        x = r.uniform(60, 330); y = 330 + (x - 60) * 0.05 + r.uniform(-14, 14)
        b.append(poly([(x, y - 4), (x + 5, y), (x, y + 3), (x - 4, y)], r.choice(["#e9fbff", "#bfe9ef", "#9fd8e1"])))
    b.append('<path d="M40 350 L330 360" stroke="#2c1e28" stroke-width="10"/>')
    # molten ribbon becomes sheet
    b.append('<path d="M490 440 C600 440 640 470 720 470 H1180" fill="none" stroke="url(#mol)" stroke-width="12"/>')
    b.append('<polygon points="760,450 1180,450 1150,500 730,500" fill="url(#sheet)" stroke="#fff" stroke-width="1.5"/>'
             '<polygon points="840,454 900,454 880,496 820,496" fill="#fff" opacity=".35"/>')
    b.append(text(760, 535, "NEW SOLAR GLASS", 13, "#ffe6b0", 800, ls=0.22))
    b.append(label(60, 80, "RECYCLING · USA", "SOLARCYCLE", "Turning old panels into new solar glass in Georgia", "#2a1420", "#7a2f10"))
    b.append(GRAIN)
    return svg("".join(b), d, "SOLARCYCLE concept illustration")


# 10. Comstock Metals: Nevada desert plant, conveyors day & night
def comstock_metals():
    d = lin("day", [(0, "#8ec8e8"), (1, "#f6dcae")]) + lin("night", [(0, "#0b1430"), (1, "#3a3c6a")]) + lin("sand", [(0, "#d9a86a"), (1, "#a8733c")]) \
        + '<clipPath id="L"><rect width="600" height="630"/></clipPath><clipPath id="R"><rect x="600" width="600" height="630"/></clipPath>' + grain()
    b = ['<rect width="600" height="630" fill="url(#day)"/>', '<rect x="600" width="600" height="630" fill="url(#night)"/>',
         f'<g clip-path="url(#R)">{stars(70, 21, 300, 0.8)}</g>',
         '<circle cx="200" cy="120" r="46" fill="#fff1b8"/><circle cx="200" cy="120" r="70" fill="#fff1b8" opacity=".25"/>',
         '<circle cx="1000" cy="110" r="36" fill="#f2f0e6"/><circle cx="1016" cy="100" r="32" fill="#0b1430"/>']
    b.append(poly([(0, 330), (150, 250), (260, 300), (420, 220), (600, 300), (780, 230), (930, 290), (1080, 240), (1200, 290), (1200, 630), (0, 630)], "#8a6a8a", 'opacity=".55"'))
    b.append('<rect y="350" width="1200" height="280" fill="url(#sand)"/><rect x="600" y="350" width="600" height="280" fill="#1b1d3a" opacity=".55"/>')
    # plant building spanning both
    b.append('<g transform="translate(380 250)"><rect width="440" height="130" fill="#e7e2d8"/><rect x="220" width="220" height="130" fill="#6c6a8a"/>'
             '<polygon points="0,0 60,-40 120,0 180,-40 240,0 300,-40 360,0 420,-40 440,0" fill="#cfc8ba"/>'
             + "".join(f'<rect x="{30 + i * 50}" y="40" width="30" height="20" fill="{"#a6c8dc" if i < 4 else "#ffd65c"}"/>' for i in range(8)) + '</g>')
    # conveyors in and out
    for side, x0, x1 in ((0, 40, 380), (1, 820, 1160)):
        b.append(f'<line x1="{x0}" y1="{400}" x2="{x1}" y2="{360}" stroke="#3a3a46" stroke-width="10"/>')
        for k in range(6):
            t_ = (k + 0.5) / 6; x = x0 + (x1 - x0) * t_; y = 400 + (360 - 400) * t_
            b.append(f'<rect x="{x - 16:.0f}" y="{y - 20:.0f}" width="32" height="14" fill="{"#203a6e" if side == 0 else "#cfe6ee"}" stroke="#c9d3df" transform="rotate(-10 {x:.0f} {y:.0f})"/>')
    # sagebrush
    r = random.Random(14)
    for _ in range(22):
        x, y = r.uniform(0, 1200), r.uniform(470, 620); s = r.uniform(10, 24)
        if x < 560 and y < 590: x += 560
        col = "#7f8f6a" if x < 600 else "#4a5268"
        b.append("".join(f'<circle cx="{x + r.uniform(-s, s):.0f}" cy="{y + r.uniform(-s / 2, 0):.0f}" r="{s * 0.45:.0f}" fill="{col}"/>' for _ in range(4)))
    b.append(text(1180, 610, "24/7 · SILVER SPRINGS, NV", 13, "#ffd65c", 800, "end", ls=0.2))
    b.append(label(60, 450, "RECYCLING · NEVADA", "Comstock Metals", "Industrial-scale panel recycling, day and night", "#2a1c10", "#7a2f10"))
    b.append(GRAIN)
    return svg("".join(b), d, "Comstock Metals concept illustration")


ART = {"novasource": novasource, "res": res, "secondsol": secondsol, "pv-cycle": pv_cycle, "reiling": reiling,
       "solar-materials": solar_materials, "flaxres": flaxres, "rosi": rosi, "solarcycle": solarcycle, "comstock-metals": comstock_metals}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, f in ART.items():
        open(os.path.join(OUT, f"{k}.svg"), "w").write(f())
        print("wrote", k)
