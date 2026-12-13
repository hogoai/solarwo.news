#!/usr/bin/env python3
"""Own cover illustrations for Weekly #1 (1-5 June 2026) and the reports added for it.
Five more styles: isometric diorama, exploded technical drawing, tile mosaic, day-to-night panorama, sundial.

Usage: python3 scripts/news-art-weekly-01.py public/images/news
"""
import importlib.util, math, os, random, sys

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("june_art", os.path.join(_here, "news-art-2026-06.py"))
_m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_m)
W, H, t, P, poly, svg, lg, rg, star, SHADOW, BLUR = _m.W, _m.H, _m.t, _m.P, _m.poly, _m.svg, _m.lg, _m.rg, _m.star, _m.SHADOW, _m.BLUR


# ---------------------------------------------------------------------------------------------
# 1 Google / Intersect Meitner: isometric diorama on a floating block of Texas soil
def meitner():
    def iso(x, y, z=0, ox=600, oy=250, s=1.0):
        return (ox + (x - y) * 0.866 * s, oy + (x + y) * 0.5 * s - z * s)

    def box(x, y, z, w, d, h, top, left, right, **k):
        A = [iso(x, y, z + h, **k), iso(x + w, y, z + h, **k), iso(x + w, y + d, z + h, **k), iso(x, y + d, z + h, **k)]
        L = [iso(x, y + d, z, **k), iso(x + w, y + d, z, **k), iso(x + w, y + d, z + h, **k), iso(x, y + d, z + h, **k)]
        R = [iso(x + w, y, z, **k), iso(x + w, y + d, z, **k), iso(x + w, y + d, z + h, **k), iso(x + w, y, z + h, **k)]
        return poly(L, left) + poly(R, right) + poly(A, top)

    d = lg("sky", [(0, "#cfe6ff"), (1, "#fff4e0")]) + SHADOW + lg("dc", [(0, "#ffffff"), (1, "#dfe6ef")])
    b = [f'<rect width="{W}" height="{H}" fill="url(#sky)"/>']
    for k in range(5):
        b.append(f'<ellipse cx="{150 + k * 230}" cy="{70 + (k % 2) * 30}" rx="70" ry="16" fill="#fff" opacity=".7"/>')
    S = 400
    # soil block with strata
    b.append(f'<g filter="url(#sh)">' + box(0, 0, -70, S, S, 70, "#c9b27a", "#8a5a34", "#a26b3d") + '</g>')
    for i, (z, c) in enumerate([(-24, "#7a4a28"), (-48, "#6a3f22")]):
        b.append(f'<polyline points="{P([iso(0, S, z), iso(S, S, z), iso(S, 0, z)])}" fill="none" stroke="{c}" stroke-width="3" opacity=".6"/>')
    # top surface: grass/prairie
    b.append(poly([iso(0, 0), iso(S, 0), iso(S, S), iso(0, S)], "#d9c88a"))
    rr = random.Random(8)
    for _ in range(160):
        x, y = rr.uniform(5, S - 5), rr.uniform(5, S - 5)
        px, py = iso(x, y)
        b.append(f'<line x1="{px:.0f}" y1="{py:.0f}" x2="{px + 1:.0f}" y2="{py - 4:.0f}" stroke="#a59253" stroke-width="1.2"/>')
    # cables (glowing) from generators to data centre
    dc = iso(300, 300, 0)
    for src in [(80, 60), (60, 260), (230, 80), (300, 180)]:
        a = iso(*src)
        b.append(f'<path d="M{a[0]:.0f} {a[1]:.0f} Q {(a[0] + dc[0]) / 2:.0f} {max(a[1], dc[1]) + 20:.0f} {dc[0]:.0f} {dc[1]:.0f}" fill="none" stroke="#ffb000" stroke-width="3" stroke-dasharray="2 7" stroke-linecap="round"/>')
    # solar rows
    for r in range(5):
        for c in range(4):
            x0, y0 = 30 + c * 42, 200 + r * 34
            pts = [iso(x0, y0, 10), iso(x0 + 36, y0, 10), iso(x0 + 36, y0 + 18, 2), iso(x0, y0 + 18, 2)]
            b.append(poly(pts, "#2f56a8", 'stroke="#cfe0ff" stroke-width=".8"'))
    # batteries
    for i in range(4):
        b.append(box(200 + i * 26, 40, 0, 20, 44, 22, "#f4f6f9", "#c9d1dc", "#e3e8ef"))
    # gas unit (small)
    b.append(box(330, 60, 0, 40, 40, 26, "#b8bfc8", "#7f8893", "#9aa2ad"))
    cx, cy = iso(355, 75, 26)
    b.append(f'<rect x="{cx - 5:.0f}" y="{cy - 46:.0f}" width="10" height="46" fill="#7f8893"/><ellipse cx="{cx:.0f}" cy="{cy - 50:.0f}" rx="12" ry="5" fill="#fff" opacity=".7"/>')
    b.append(t(cx + 18, cy - 44, "gas firming", 11, "#5a6270", 700))
    # wind turbines (back)
    for (x, y) in [(40, 30), (110, 20), (40, 110)]:
        base = iso(x, y)
        top = (base[0], base[1] - 120)
        b.append(f'<polygon points="{base[0] - 4:.0f},{base[1]:.0f} {base[0] + 4:.0f},{base[1]:.0f} {top[0] + 2:.0f},{top[1]:.0f} {top[0] - 2:.0f},{top[1]:.0f}" fill="#f7f9fb" stroke="#aab4c0"/>')
        for k in range(3):
            a = math.radians(-90 + k * 120 + 15)
            b.append(f'<path d="M{top[0]:.0f} {top[1]:.0f} L{top[0] + 46 * math.cos(a):.0f} {top[1] + 46 * math.sin(a):.0f}" stroke="#f7f9fb" stroke-width="5" stroke-linecap="round"/>')
        b.append(f'<circle cx="{top[0]:.0f}" cy="{top[1]:.0f}" r="4" fill="#aab4c0"/>')
    # data centre with cut-away server racks
    b.append(box(250, 250, 0, 120, 110, 50, "#eef2f7", "#c4ccd7", "url(#dc)"))
    for i in range(5):
        a1 = iso(262 + i * 20, 250, 10)
        b.append(poly([a1, (a1[0] + 12, a1[1] + 7), (a1[0] + 12, a1[1] - 23), (a1[0], a1[1] - 30)], "#1d2633"))
        for k in range(4):
            b.append(f'<circle cx="{a1[0] + 4:.0f}" cy="{a1[1] - 24 + k * 7:.0f}" r="1.6" fill="{["#34d399", "#60a5fa"][k % 2]}"/>')
    lbl = iso(310, 305, 50)
    dl = iso(400, 330, 50)
    b.append(f'<rect x="{dl[0] + 10:.0f}" y="{dl[1] - 40:.0f}" width="112" height="26" rx="13" fill="#1d2633"/>' + t(dl[0] + 66, dl[1] - 22, "DATA CENTRE", 11, "#ffffff", 800, "middle", 1.4))
    # side panel
    b.append('<rect x="36" y="30" width="300" height="300" rx="16" fill="#ffffff" fill-opacity=".88" filter="url(#sh)"/>')
    b.append(t(60, 70, "MEITNER ENERGY CENTER", 13, "#1d2633", 800, ls=1.4))
    b.append(t(60, 90, "Gray &amp; Roberts Counties, Texas", 12, "#5a6270", 600))
    b.append(t(60, 148, "1 GW+", 46, "#1d2633", 800))
    b.append(t(60, 172, "wind · solar · storage on site", 13, "#5a6270", 600))
    for i, (c, lab) in enumerate([("#2f56a8", "Solar"), ("#f4f6f9", "Batteries"), ("#ffffff", "Wind"), ("#9aa2ad", "Gas firming (minority)")]):
        b.append(f'<rect x="60" y="{198 + i * 26}" width="16" height="16" rx="3" fill="{c}" stroke="#aab4c0"/>' + t(86, 211 + i * 26, lab, 13, "#1d2633", 600))
    b.append(t(1160, 40, "POWER FIRST: GENERATION BUILT ALONGSIDE THE SERVERS", 12, "#5a6270", 800, "end", 1.6))
    return svg("".join(b), d, "Illustration: an isometric diorama of a block of Texas prairie with wind turbines, solar rows, batteries and a small gas unit wired to a data centre with visible server racks")


# ---------------------------------------------------------------------------------------------
# 2 LONGi ONE: exploded technical drawing
def longi_one():
    ink, acc = "#1f2a37", "#e5402a"
    d = '<pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#c9d2dc"/></pattern>' + lg("pv", [(0, "#203a74"), (1, "#0e1c3d")], 1, 1)
    b = [f'<rect width="{W}" height="{H}" fill="#f7f8fa"/>', f'<rect width="{W}" height="{H}" fill="url(#dots)"/>']
    cx = 470

    def layer(y, w, h, fill, stroke=ink, skew=60):
        pts = [(cx - w / 2 + skew, y), (cx + w / 2 + skew, y), (cx + w / 2 - skew, y + h), (cx - w / 2 - skew, y + h)]
        return poly(pts, fill, f'stroke="{stroke}" stroke-width="1.6"')
    # axis
    b.append(f'<line x1="{cx}" y1="40" x2="{cx}" y2="600" stroke="{ink}" stroke-dasharray="10 6 2 6" stroke-opacity=".5"/>')
    layers = []
    # 1 cloud / OneOS
    y = 52
    b.append(f'<path d="M{cx - 70} {y + 52} q-34 0 -30 -26 q4 -22 30 -18 q8 -28 44 -24 q26 -20 56 4 q36 -6 40 26 q28 6 18 38 z" fill="#ffffff" stroke="{ink}" stroke-width="1.6"/>')
    b.append(t(cx + 4, y + 38, "OneOS", 15, ink, 800, "middle"))
    layers.append((y + 30, "CLOUD DISPATCH", "OneOS platform"))
    # 2 EMS chip
    y = 142
    b.append(layer(y, 150, 30, "#ffffff"))
    for k in range(9):
        b.append(f'<line x1="{cx - 60 + k * 15}" y1="{y + 30}" x2="{cx - 64 + k * 15}" y2="{y + 38}" stroke="{ink}"/>')
    b.append(t(cx, y + 20, "EMS · BMS", 11, ink, 800, "middle", 1.5))
    layers.append((y + 15, "CONTROL", "own BMS, EMS, thermal mgmt"))
    # 3 PCS
    y = 212
    b.append(layer(y, 220, 42, "#e9edf2"))
    for k in range(6):
        b.append(f'<line x1="{cx - 70 + k * 26}" y1="{y + 8}" x2="{cx - 78 + k * 26}" y2="{y + 34}" stroke="{ink}" stroke-opacity=".5"/>')
    b.append(f'<path d="M{cx + 80} {y + 14} l-10 14 h8 l-6 12 l14 -18 h-8 l6 -8z" fill="{acc}"/>')
    layers.append((y + 21, "POWER CONVERSION", "OneSync PCS"))
    # 4 battery racks
    y = 290
    b.append(layer(y, 330, 74, "#ffffff"))
    for k in range(8):
        x0 = cx - 140 + k * 36
        b.append(poly([(x0 + 40, y + 8), (x0 + 66, y + 8), (x0 + 54, y + 66), (x0 + 28, y + 66)], "#dfe5ec", f'stroke="{ink}" stroke-width="1"'))
        b.append(f'<circle cx="{x0 + 50:.0f}" cy="{y + 20}" r="2.5" fill="#22c55e"/>')
    layers.append((y + 37, "STORAGE", "OneBank 2.0 · 93% round trip*"))
    # 5 BC module
    y = 400
    b.append(layer(y, 440, 110, "url(#pv)", skew=90))
    for r in range(1, 6):
        yy = y + r * 110 / 6
        sk = 90 - 180 * r / 6
        b.append(f'<line x1="{cx - 220 + sk:.0f}" y1="{yy:.0f}" x2="{cx + 220 + sk:.0f}" y2="{yy:.0f}" stroke="#9fb7e6" stroke-opacity=".6"/>')
    for c in range(1, 10):
        x0 = cx - 220 + c * 44
        b.append(f'<line x1="{x0 + 90}" y1="{y}" x2="{x0 - 90}" y2="{y + 110}" stroke="#9fb7e6" stroke-opacity=".6"/>')
    b.append(t(cx, y + 62, "BACK-CONTACT MODULE", 13, "#ffffff", 800, "middle", 2))
    layers.append((y + 55, "GENERATION", "HPBC back-contact modules"))
    # callouts
    for i, (yy, head, sub) in enumerate(layers):
        b.append(f'<circle cx="{cx + 250}" cy="{yy}" r="4" fill="{acc}"/><line x1="{cx + 250}" y1="{yy}" x2="{cx + 330}" y2="{yy}" stroke="{acc}" stroke-width="1.5"/>')
        b.append(f'<circle cx="{cx + 350}" cy="{yy}" r="15" fill="none" stroke="{ink}" stroke-width="1.5"/>' + t(cx + 350, yy + 5, str(5 - i), 13, ink, 800, "middle"))
        b.append(t(cx + 378, yy - 2, head, 12, ink, 800, ls=1.6) + t(cx + 378, yy + 16, sub, 12, ink, 500, op=.75))
    # title block bottom-left like a drawing frame
    b.append(f'<rect x="20" y="20" width="{W - 40}" height="{H - 40}" fill="none" stroke="{ink}" stroke-width="1.5"/>')
    b.append(f'<rect x="40" y="520" width="300" height="80" fill="#ffffff" stroke="{ink}" stroke-width="1.5"/><line x1="40" y1="548" x2="340" y2="548" stroke="{ink}"/>')
    b.append(t(52, 540, "FULL-STACK SOLAR + STORAGE", 11, ink, 800, ls=1.4))
    b.append(t(52, 572, "One supplier, one axis", 15, ink, 800) + t(52, 590, "SNEC 2026 · exploded view · not to scale", 10.5, ink, 500, op=.7))
    b.append(t(52, 80, "BC SHIPMENTS (GW)", 11, ink, 800, ls=1.5))
    for i, (yr, v) in enumerate([("23", 6), ("24", 17), ("25", 23), ("26e", 50)]):
        h = v * 2.6
        b.append(f'<rect x="{56 + i * 44}" y="{230 - h:.0f}" width="30" height="{h:.0f}" fill="{acc if yr == "26e" else ink}" fill-opacity="{.35 if yr == "26e" else 1}" stroke="{ink}"/>' + t(71 + i * 44, 248, "’" + yr, 11, ink, 700, "middle") + t(71 + i * 44, 224 - h, str(v) + ("+" if yr == "26e" else ""), 11, ink, 800, "middle"))
    b.append(t(52, 268, "* company figure", 10, ink, 500, op=.6))
    return svg("".join(b), d, "Illustration: an exploded technical drawing of a solar-plus-storage system with a back-contact module, battery racks, power conversion, control electronics and cloud software stacked on one axis, plus a bar chart of back-contact shipments")


# ---------------------------------------------------------------------------------------------
# 3 Engie Castelnou: tile mosaic
def castelnou():
    d = ""
    b = [f'<rect width="{W}" height="{H}" fill="#e9e1d3"/>']
    T = 15
    rr = random.Random(21)

    def jitter(hexc, amt=14):
        r, g, bb = int(hexc[1:3], 16), int(hexc[3:5], 16), int(hexc[5:7], 16)
        j = rr.randint(-amt, amt)
        return "#%02x%02x%02x" % tuple(max(0, min(255, v + j)) for v in (r, g, bb))

    sun = (900, 140)
    stacks = [(560, 150, 590, 330), (620, 120, 650, 330)]

    def col(x, y):
        # sun
        dsun = math.hypot(x - sun[0], y - sun[1])
        if dsun < 58:
            return "#ffd23f"
        if dsun < 78 and int(math.degrees(math.atan2(y - sun[1], x - sun[0]))) % 30 < 12:
            return "#ffb627"
        # plant buildings
        if 470 <= x <= 760 and 300 <= y <= 420:
            if 300 <= y <= 315:
                return "#4b5866"
            if (x // 30) % 3 == 0 and 330 <= y <= 360:
                return "#3d5a80"
            return "#9aa6b4"
        for (x0, y0, x1, y1) in stacks:
            if x0 <= x <= x1 and y0 <= y <= y1:
                return "#d64045" if (y - y0) % 60 < 15 else "#eef1f4"
        # steam
        for (sx, sy) in ((575, 120), (635, 90)):
            for k in range(3):
                if math.hypot(x - sx - k * 22, y - sy + k * 26) < 22 - k * 3:
                    return "#ffffff"
        # hills
        hill = 400 + 26 * math.sin(x / 140) + 14 * math.sin(x / 47)
        if y < hill:
            return "#7ec4e8" if y < 200 else "#a8d8ef"
        # solar ring (ellipse around plant)
        ex, ey = (x - 615) / 520, (y - 470) / 120
        r = math.hypot(ex, ey)
        if 0.55 < r < 1.0 and y > 410:
            band = int((y - 410) / 15)
            return "#1f3f86" if band % 2 == 0 else "#2d5fb8"
        if y < 470:
            return "#d9a066"
        return "#c98b52"

    for gy in range(0, H, T):
        for gx in range(0, W, T):
            c = col(gx + T / 2, gy + T / 2)
            b.append(f'<rect x="{gx + 1}" y="{gy + 1}" width="{T - 2}" height="{T - 2}" rx="2" fill="{jitter(c)}"/>')
    # label plaque (also mosaic frame)
    b.append('<rect x="40" y="40" width="380" height="120" rx="10" fill="#1c2a3a" fill-opacity=".9"/>')
    b.append(t(62, 82, "CASTELNOU · TERUEL", 14, "#ffd23f", 800, ls=2))
    b.append(t(62, 122, "791 MW gas + 155 MW solar", 24, "#ffffff", 800))
    b.append(t(62, 146, "284,000 panels on 360 ha · ~€100 million", 13, "#cfd8e3", 600))
    return svg("".join(b), d, "Illustration in tile-mosaic style: a gas power plant with two red and white stacks in the dry Aragón landscape, surrounded by a ring of solar panels under a large sun")


# ---------------------------------------------------------------------------------------------
# 4 Lower Wonga: day-to-night panorama
def wonga():
    d = lg("sky", [(0, "#8fd3ff"), (.45, "#ffb36b"), (.6, "#c35a6d"), (1, "#141a3f")], 1, 0) + lg("ground", [(0, "#6b8f3a"), (.5, "#5a6b2e"), (1, "#1b2414")], 1, 0) \
        + lg("pv", [(0, "#2d5fb8"), (1, "#0e1c3d")]) + rg("sunr", [(0, "#fff4c2"), (.4, "#ffd23f", .9), (1, "#ffd23f", 0)]) + SHADOW
    b = [f'<rect width="{W}" height="{H}" fill="url(#sky)"/>']
    rr = random.Random(6)
    for _ in range(60):
        x = rr.uniform(780, W)
        b.append(f'<circle cx="{x:.0f}" cy="{rr.uniform(10, 260):.0f}" r="{rr.uniform(.6, 1.5):.1f}" fill="#fff" opacity="{(x - 780) / 420 * .9:.2f}"/>')
    b.append('<circle cx="170" cy="120" r="120" fill="url(#sunr)"/><circle cx="170" cy="120" r="38" fill="#fff3b0"/>')
    b.append('<circle cx="1090" cy="90" r="22" fill="#f4f1e6"/><circle cx="1100" cy="84" r="20" fill="#141a3f"/>')
    # eucalyptus silhouettes along the horizon
    b.append(f'<rect y="400" width="{W}" height="{H - 400}" fill="url(#ground)"/>')
    for i in range(24):
        x = i * 52 + rr.uniform(-10, 10)
        hgt = rr.uniform(40, 90)
        shade = "#3f5a2a" if x < 600 else "#10160c"
        b.append(f'<rect x="{x:.0f}" y="{400 - hgt:.0f}" width="5" height="{hgt:.0f}" fill="{shade}"/>')
        for k in range(3):
            b.append(f'<ellipse cx="{x + rr.uniform(-16, 18):.0f}" cy="{400 - hgt + rr.uniform(-6, 18):.0f}" rx="{rr.uniform(16, 26):.0f}" ry="{rr.uniform(8, 13):.0f}" fill="{shade}"/>')
    # solar rows (left, daytime)
    for r in range(4):
        y = 430 + r * 32
        for x in range(20 + r * 8, 460, 58):
            b.append(f'<polygon points="{x},{y + 18} {x + 50},{y + 18} {x + 56},{y} {x + 6},{y}" fill="url(#pv)" stroke="#cfe0ff" stroke-opacity=".6"/>')
    # battery (centre)
    for k in range(5):
        x = 520 + k * 34
        b.append(f'<rect x="{x}" y="430" width="28" height="54" rx="3" fill="#eef2f6" filter="url(#sh)"/><rect x="{x + 4}" y="{466 - k * 6}" width="20" height="{12 + k * 6}" rx="2" fill="#22c55e"/>')
    b.append(t(600, 510, "843 MWh", 20, "#ffffff", 800, "middle"))
    # smelter (right, night) with lit windows
    sx = 880
    b.append(f'<rect x="{sx}" y="380" width="240" height="110" fill="#0b0f22"/><rect x="{sx + 30}" y="300" width="22" height="80" fill="#0b0f22"/><rect x="{sx + 80}" y="320" width="18" height="60" fill="#0b0f22"/>')
    for i in range(14):
        for j in range(3):
            if rr.random() < .7:
                b.append(f'<rect x="{sx + 12 + i * 16}" y="{396 + j * 26}" width="8" height="12" fill="#ffd27a"/>')
    b.append(f'<rect x="{sx + 160}" y="420" width="60" height="16" rx="4" fill="#ff7a3c" opacity=".85"/>')
    b.append(t(sx + 120, 520, "INDUSTRIAL OFFTAKER", 11, "#cfd6ff", 800, "middle", 1.5))
    # energy flow arcs
    b.append('<path d="M240 430 C 330 360, 450 360, 520 430" fill="none" stroke="#ffd23f" stroke-width="5" stroke-dasharray="2 10" stroke-linecap="round"/>')
    b.append('<path d="M690 430 C 760 350, 830 350, 900 380" fill="none" stroke="#7dd3fc" stroke-width="5" stroke-dasharray="2 10" stroke-linecap="round"/>')
    # time axis
    b.append(f'<line x1="40" y1="580" x2="{W - 40}" y2="580" stroke="#ffffff" stroke-opacity=".6"/>')
    for i, lab in enumerate(["06:00", "09:00", "12:00", "15:00", "18:00", "21:00", "00:00"]):
        x = 40 + i * (W - 80) / 6
        b.append(f'<line x1="{x:.0f}" y1="574" x2="{x:.0f}" y2="586" stroke="#fff"/>' + t(x, 604, lab, 12, "#ffffff", 700, "middle"))
    b.append(t(60, 60, "LOWER WONGA · QUEENSLAND", 14, "#0b2545", 800, ls=2))
    b.append(t(60, 88, "380 MWdc solar by day → battery → power after dark", 14, "#0b2545", 600))
    return svg("".join(b), d, "Illustration: a panorama from day to night in Queensland, with a solar farm under the sun on the left, a battery in the middle and an industrial plant lit at night on the right, linked by energy flows above a time axis")


# ---------------------------------------------------------------------------------------------
# 5 Weekly #1: a sundial with five stories on the hour lines
def sundial():
    bronze, ink = "#b8863b", "#3b2a14"
    d = rg("stone", [(0, "#f3ead6"), (.8, "#d9c7a2"), (1, "#bfa77a")]) + rg("bg", [(0, "#2b3a4a"), (1, "#141c26")], .5, .4, .8) + SHADOW \
        + '<filter id="grain2"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="5"/><feColorMatrix values="0 0 0 0 .3  0 0 0 0 .22  0 0 0 0 .1  0 0 0 .18 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>']
    cx, cy, R = 600, 600, 520
    b.append(f'<g filter="url(#sh)"><circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#stone)"/></g>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#000" filter="url(#grain2)"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{R - 18}" fill="none" stroke="{bronze}" stroke-width="3"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{R - 120}" fill="none" stroke="{bronze}" stroke-width="1.5" stroke-dasharray="3 5"/>')
    days = ["MON", "TUE", "WED", "THU", "FRI"]
    stories = ["India: cells rule", "Engie: solar + gas", "SNEC opens", "Google: 1 GW on site", "Lower Wonga hybrid"]
    angs = [-160, -125, -90, -55, -20]
    for k in range(36):
        a = math.radians(-180 + k * 5)
        r1, r2 = R - 18, R - (40 if k % 7 == 0 else 28)
        b.append(f'<line x1="{cx + r1 * math.cos(a):.1f}" y1="{cy + r1 * math.sin(a):.1f}" x2="{cx + r2 * math.cos(a):.1f}" y2="{cy + r2 * math.sin(a):.1f}" stroke="{bronze}" stroke-width="1.5"/>')
    icons = ["cell", "plant", "hall", "dc", "bat"]
    for day, st, a_deg, ic in zip(days, stories, angs, icons):
        a = math.radians(a_deg)
        b.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + (R - 40) * math.cos(a):.1f}" y2="{cy + (R - 40) * math.sin(a):.1f}" stroke="{ink}" stroke-opacity=".35" stroke-width="1.5"/>')
        tx, ty = cx + (R - 70) * math.cos(a), cy + (R - 70) * math.sin(a)
        b.append(t(tx, ty + 7, day, 20, ink, 900, "middle", 2, extra=f'transform="rotate({a_deg + 90} {tx:.1f} {ty:.1f})"'))
        mx, my = cx + (R - 190) * math.cos(a), cy + (R - 190) * math.sin(a)
        b.append(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="46" fill="#f8f1e1" stroke="{bronze}" stroke-width="3"/>')
        c = ink
        if ic == "cell":
            b.append(f'<rect x="{mx - 22:.0f}" y="{my - 22:.0f}" width="44" height="44" rx="3" fill="#24407a"/>' + "".join(f'<line x1="{mx - 22:.0f}" y1="{my - 22 + q * 11:.0f}" x2="{mx + 22:.0f}" y2="{my - 22 + q * 11:.0f}" stroke="#cfe0ff"/>' for q in (1, 2, 3)) + f'<line x1="{mx - 6:.0f}" y1="{my - 22:.0f}" x2="{mx - 6:.0f}" y2="{my + 22:.0f}" stroke="#fff" stroke-width="2.5"/><line x1="{mx + 8:.0f}" y1="{my - 22:.0f}" x2="{mx + 8:.0f}" y2="{my + 22:.0f}" stroke="#fff" stroke-width="2.5"/>')
        elif ic == "plant":
            b.append(f'<rect x="{mx - 24:.0f}" y="{my - 2:.0f}" width="34" height="20" fill="{c}"/><rect x="{mx - 18:.0f}" y="{my - 26:.0f}" width="7" height="24" fill="#d64045"/><rect x="{mx - 6:.0f}" y="{my - 22:.0f}" width="7" height="20" fill="#d64045"/>')
            b.append(poly([(mx + 12, my + 18), (mx + 30, my + 18), (mx + 26, my + 6), (mx + 8, my + 6)], "#24407a"))
        elif ic == "hall":
            b.append(f'<rect x="{mx - 28:.0f}" y="{my - 18:.0f}" width="56" height="36" fill="none" stroke="{c}" stroke-width="2"/>' + "".join(f'<rect x="{mx - 24 + q * 13:.0f}" y="{my - 14:.0f}" width="10" height="28" fill="{["#2fb8a0", "#2fb8a0", "#2fb8a0", "#e0a42b"][q]}"/>' for q in range(4)))
        elif ic == "dc":
            b.append(f'<rect x="{mx - 18:.0f}" y="{my - 22:.0f}" width="36" height="44" rx="3" fill="{c}"/>' + "".join(f'<rect x="{mx - 12:.0f}" y="{my - 16 + q * 10:.0f}" width="24" height="5" fill="#60a5fa"/>' for q in range(4)) + f'<path d="M{mx + 22:.0f} {my - 18:.0f} l-6 12 h6 l-4 10 l10 -14 h-6 l4 -8z" fill="#e0a42b"/>')
        else:
            b.append(f'<rect x="{mx - 14:.0f}" y="{my - 22:.0f}" width="28" height="44" rx="4" fill="none" stroke="{c}" stroke-width="3"/><rect x="{mx - 5:.0f}" y="{my - 28:.0f}" width="10" height="6" fill="{c}"/><rect x="{mx - 9:.0f}" y="{my - 2:.0f}" width="18" height="20" fill="#22a05a"/>')
        lx, ly = cx + (R - 268) * math.cos(a), cy + (R - 268) * math.sin(a)
        b.append(t(lx, ly + 4, st, 12, ink, 800, "middle", 0.5, extra=f'transform="rotate({a_deg + 90} {lx:.1f} {ly:.1f})"'))
    # gnomon shadow towards FRI and the gnomon itself
    a = math.radians(-20)
    sx, sy = cx + (R - 300) * math.cos(a), cy + (R - 300) * math.sin(a)
    b.append(poly([(cx - 10, cy), (cx + 10, cy), (sx, sy)], "#3b2a14", 'opacity=".35"'))
    b.append(poly([(cx - 14, cy), (cx + 14, cy), (cx, cy - 230)], bronze, f'stroke="{ink}" stroke-width="1.5"'))
    b.append(f'<circle cx="{cx}" cy="{cy}" r="26" fill="{bronze}" stroke="{ink}" stroke-width="2"/>')
    # title
    b.append(t(40, 60, "SOLARWO GLOBAL SOLAR WEEKLY", 16, "#e9d6ae", 800, ls=2.5))
    b.append(t(40, 110, "Issue #1", 40, "#ffffff", 800))
    b.append(t(40, 140, "1–5 June 2026", 16, "#e9d6ae", 600, ls=1.5))
    b.append(t(1160, 60, "FIVE STORIES,", 14, "#e9d6ae", 800, "end", 2) + t(1160, 82, "ONE SUNDIAL", 14, "#e9d6ae", 800, "end", 2))
    return svg("".join(b), d, "Illustration: a stone sundial seen from above whose hour lines are labelled Monday to Friday, each with a small medallion for one of the week's five stories, and the gnomon's shadow pointing to Friday")


ART = {
    "google-intersect-meitner-energy-center-texas": meitner,
    "longi-one-full-stack-solar-storage-snec-2026": longi_one,
    "engie-castelnou-155-mw-solar-gas-plant-hybrid": castelnou,
    "lightsource-bp-lower-wonga-solar-battery-queensland": wonga,
    "weekly-2026-23-snec-storage-india-cells": sundial,
}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    os.makedirs(out, exist_ok=True)
    for name, fn in ART.items():
        with open(os.path.join(out, f"{name}.svg"), "w") as f:
            f.write(fn())
    print("ok", len(ART))
