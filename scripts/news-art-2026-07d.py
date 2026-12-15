#!/usr/bin/env python3
"""Own cover illustrations for nine more July 2026 reports (1200x630 SVG -> JPG).
Styles: 24-hour dial in a star frame, bureaucracy desk, azulejo tiles, isometric diorama,
aerial reservoir, cordel woodcut, Atacama night sky, papyrus frieze, spectrum ribbon.

Usage: python3 scripts/news-art-2026-07d.py OUTDIR   (writes <slug>.svg)
"""
import importlib.util, math, os, random, sys

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("june_art", os.path.join(_here, "news-art-2026-06.py"))
_m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_m)
W, H, t, P, poly, svg, lg, rg, star, SHADOW, BLUR = _m.W, _m.H, _m.t, _m.P, _m.poly, _m.svg, _m.lg, _m.rg, _m.star, _m.SHADOW, _m.BLUR
SERIF = "Georgia, 'Times New Roman', serif"


def ts(x, y, s, size=16, fill="#fff", weight=700, anchor="start", ls=0, op=1, font=SERIF, extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" letter-spacing="{ls}" opacity="{op}" {extra}>{s}</text>')


def panel_grid(x, y, w, h, fill="#1d3b78", stroke="#cfe0ff", cols=6, rows=2, op=1, sw=1.5, extra=""):
    s = [f'<g opacity="{op}" {extra}><rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>']
    for i in range(1, cols):
        xx = x + w * i / cols
        s.append(f'<line x1="{xx:.1f}" y1="{y:.1f}" x2="{xx:.1f}" y2="{y + h:.1f}" stroke="{stroke}" stroke-opacity=".35"/>')
    for j in range(1, rows):
        yy = y + h * j / rows
        s.append(f'<line x1="{x:.1f}" y1="{yy:.1f}" x2="{x + w:.1f}" y2="{yy:.1f}" stroke="{stroke}" stroke-opacity=".35"/>')
    s.append('</g>')
    return "".join(s)


def iso(x, y, z, ox=600, oy=330, s=1.0):
    """isometric projection: x to the right-down, y to the left-down, z up."""
    return (ox + (x - y) * 0.866 * s, oy + (x + y) * 0.5 * s - z * s)


def iso_box(x, y, z, dx, dy, dz, top, left, right, ox=600, oy=330, s=1.0, extra=""):
    p = lambda a, b, c: iso(a, b, c, ox, oy, s)
    T = [p(x, y, z + dz), p(x + dx, y, z + dz), p(x + dx, y + dy, z + dz), p(x, y + dy, z + dz)]
    L = [p(x, y + dy, z), p(x + dx, y + dy, z), p(x + dx, y + dy, z + dz), p(x, y + dy, z + dz)]
    R = [p(x + dx, y, z), p(x + dx, y + dy, z), p(x + dx, y + dy, z + dz), p(x + dx, y, z + dz)]
    return poly(L, left, extra) + poly(R, right, extra) + poly(T, top, extra)


# ---------------------------------------------------------------------------------------------
# 1 Masdar: a 24-hour dial — sun half, battery half, unbroken 1 GW ring, star-pattern frame
def masdar():
    d = (lg("sky", [(0, "#0b1530"), (.55, "#24345e"), (1, "#c97b4a")]) + lg("dune", [(0, "#d99a5b"), (1, "#8a5230")])
         + lg("dune2", [(0, "#b8743f"), (1, "#5e341c")]) + rg("glow", [(0, "#ffd56b", .55), (1, "#ffd56b", 0)])
         + lg("day", [(0, "#ffe08a"), (1, "#f2a541")]) + lg("night", [(0, "#2ec4b6"), (1, "#0f5f6b")]) + SHADOW)
    b = [f'<rect width="{W}" height="{H}" fill="url(#sky)"/>']
    r = random.Random(3)
    b.append("".join(f'<circle cx="{r.uniform(0, W):.0f}" cy="{r.uniform(0, 300):.0f}" r="{r.choice([.8, 1, 1.4])}" fill="#fff" opacity="{r.uniform(.2, .8):.2f}"/>' for _ in range(110)))
    b.append(f'<path d="M0 470 C200 420 380 450 560 430 S900 400 1200 450 V630 H0Z" fill="url(#dune)"/>')
    b.append(f'<path d="M0 540 C260 500 500 540 760 510 S1050 500 1200 530 V630 H0Z" fill="url(#dune2)"/>')
    # rows of solar on the dunes
    for k in range(9):
        b.append(panel_grid(40 + k * 62, 470 - k * 2, 52, 14, "#22406f", "#ffd9a0", 4, 1, .8, 1))
    for k in range(7):
        b.append(f'<rect x="{770 + k * 56}" y="{452}" width="46" height="22" fill="#e9f4f2" stroke="#0f5f6b" stroke-width="1.5"/>'
                 f'<rect x="{776 + k * 56}" y="{458}" width="34" height="4" fill="#2ec4b6"/>')
    cx, cy, R = 600, 280, 190
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{R + 120}" fill="url(#glow)"/>')
    # 8-point star frame (rub el hizb)
    sq = lambda rot, rr: poly([(cx + rr * math.cos(math.radians(rot + 45 + 90 * i)), cy + rr * math.sin(math.radians(rot + 45 + 90 * i))) for i in range(4)], "none", 'stroke="#e9c46a" stroke-width="3"')
    b.append(sq(0, R + 62) + sq(45, R + 62))
    b.append(poly([(cx + (R + 40) * math.cos(math.radians(22.5 + 45 * i)), cy + (R + 40) * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)], "#132048", 'stroke="#e9c46a" stroke-width="2" filter="url(#sh)"'))
    # dial halves: day (06–18, top) and night (18–06, bottom)
    def wedge(a0, a1, rr, fill):
        p0 = (cx + rr * math.cos(math.radians(a0)), cy + rr * math.sin(math.radians(a0)))
        p1 = (cx + rr * math.cos(math.radians(a1)), cy + rr * math.sin(math.radians(a1)))
        return f'<path d="M{cx} {cy} L{p0[0]:.1f} {p0[1]:.1f} A{rr} {rr} 0 0 1 {p1[0]:.1f} {p1[1]:.1f} Z" fill="{fill}"/>'
    b.append(wedge(180, 360, R, "url(#day)") + wedge(0, 180, R, "url(#night)"))
    # panel cells on day half, battery cells on night half
    for ring in range(3):
        rr0 = 60 + ring * 42
        for i in range(10 + ring * 4):
            a = 180 + (i + .5) * 180 / (10 + ring * 4)
            x = cx + (rr0 + 18) * math.cos(math.radians(a)); y = cy + (rr0 + 18) * math.sin(math.radians(a))
            b.append(f'<rect x="{x - 9:.1f}" y="{y - 6:.1f}" width="18" height="12" fill="#1d3b78" stroke="#fff4c8" stroke-width="1" transform="rotate({a + 90:.1f} {x:.1f} {y:.1f})"/>')
            a2 = (i + .5) * 180 / (10 + ring * 4)
            x2 = cx + (rr0 + 18) * math.cos(math.radians(a2)); y2 = cy + (rr0 + 18) * math.sin(math.radians(a2))
            lvl = 0.35 + 0.6 * (1 - a2 / 180)
            b.append(f'<g transform="rotate({a2 + 90:.1f} {x2:.1f} {y2:.1f})"><rect x="{x2 - 7:.1f}" y="{y2 - 10:.1f}" width="14" height="20" rx="2" fill="#083d45" stroke="#bff3ec" stroke-width="1"/>'
                     f'<rect x="{x2 - 5:.1f}" y="{y2 - 8 + 16 * (1 - lvl):.1f}" width="10" height="{16 * lvl:.1f}" fill="#7df0e0"/></g>')
    # hour ticks
    for h in range(24):
        a = math.radians(h * 15 + 90)
        r0 = R - (16 if h % 6 == 0 else 8)
        b.append(f'<line x1="{cx + r0 * math.cos(a):.1f}" y1="{cy + r0 * math.sin(a):.1f}" x2="{cx + R * math.cos(a):.1f}" y2="{cy + R * math.sin(a):.1f}" stroke="#132048" stroke-width="{3 if h % 6 == 0 else 1.5}"/>')
        if h % 6 == 0 and h != 12:
            lx, ly = cx + (R + 98) * math.cos(a), cy + (R + 98) * math.sin(a)
            b.append(t(lx, ly + 5, f"{h:02d}", 14, "#e9c46a", 800, "middle"))
    # unbroken 1 GW ring
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{R + 8}" fill="none" stroke="#fff" stroke-width="6"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{R + 8}" fill="none" stroke="#ff7a59" stroke-width="2" stroke-dasharray="2 10"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="48" fill="#132048" stroke="#e9c46a" stroke-width="3"/>')
    b.append(t(cx, cy - 2, "1 GW", 24, "#fff", 800, "middle") + t(cx, cy + 20, "24 / 7", 13, "#e9c46a", 800, "middle", 2))
    # side labels
    b.append(t(70, 90, "ABU DHABI", 15, "#e9c46a", 800, ls=4) + t(70, 130, "5.2 GW", 46, "#ffe08a", 800) + t(70, 156, "SOLAR", 13, "#fff", 700, ls=3, op=.8))
    b.append(t(1130, 90, "$6.1 BN", 15, "#e9c46a", 800, "end", 4) + t(1130, 130, "19 GWh", 46, "#7df0e0", 800, "end") + t(1130, 156, "BATTERIES", 13, "#fff", 700, "end", 3, .8))
    return svg("".join(b), d, "24-hour dial: solar by day, batteries by night, 1 GW all day")


# ---------------------------------------------------------------------------------------------
# 2 SEIA / DOI: folders piling on a federal desk, red PENDING stamp, gate across desert site
def permits():
    d = (lg("wall", [(0, "#efe6d2"), (1, "#dccfb3")]) + lg("desk", [(0, "#6b4226"), (1, "#3e2414")]) + lg("win", [(0, "#f7b267"), (1, "#f4845f")])
         + lg("sand", [(0, "#e8b878"), (1, "#c98a4b")]) + SHADOW)
    b = [f'<rect width="{W}" height="{H}" fill="url(#wall)"/>']
    # wallpaper stripes
    b.append("".join(f'<rect x="{x}" y="0" width="14" height="420" fill="#d8cbb0" opacity=".45"/>' for x in range(0, W, 40)))
    # window with desert solar site and closed gate
    wx, wy, ww, wh = 690, 50, 440, 300
    b.append(f'<g filter="url(#sh)"><rect x="{wx - 14}" y="{wy - 14}" width="{ww + 28}" height="{wh + 28}" fill="#5a3a22"/></g>')
    b.append(f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="url(#win)"/>')
    b.append(f'<circle cx="{wx + 330}" cy="{wy + 90}" r="36" fill="#fff3c4"/>')
    b.append(poly([(wx, wy + 190), (wx + 90, wy + 140), (wx + 170, wy + 175), (wx + 260, wy + 120), (wx + 360, wy + 170), (wx + ww, wy + 150), (wx + ww, wy + wh), (wx, wy + wh)], "#b5654a", 'opacity=".75"'))
    b.append(f'<rect x="{wx}" y="{wy + 200}" width="{ww}" height="{wh - 200}" fill="url(#sand)"/>')
    # empty survey stakes (unbuilt site)
    for i in range(8):
        for j in range(2):
            x = wx + 40 + i * 48 + j * 14; y = wy + 225 + j * 34
            b.append(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y + 14}" stroke="#5a3a22" stroke-width="2"/><polygon points="{x},{y} {x + 9},{y + 3} {x},{y + 6}" fill="#e63946"/>')
    # fence + closed gate
    gy = wy + 268
    b.append(f'<line x1="{wx}" y1="{gy}" x2="{wx + ww}" y2="{gy}" stroke="#555" stroke-width="2"/>')
    b.append("".join(f'<line x1="{x}" y1="{gy - 22}" x2="{x}" y2="{gy + 20}" stroke="#555" stroke-width="2"/>' for x in range(wx + 10, wx + ww, 30)))
    b.append(f'<rect x="{wx + 170}" y="{gy - 26}" width="100" height="46" fill="none" stroke="#333" stroke-width="3"/><line x1="{wx + 170}" y1="{gy - 26}" x2="{wx + 270}" y2="{gy + 20}" stroke="#333" stroke-width="2"/>'
             f'<rect x="{wx + 196}" y="{gy - 10}" width="48" height="16" fill="#fff"/>' + t(wx + 220, gy + 2, "CLOSED", 10, "#e63946", 800, "middle", 1))
    b.append(f'<line x1="{wx + ww / 2}" y1="{wy}" x2="{wx + ww / 2}" y2="{wy + wh}" stroke="#5a3a22" stroke-width="8"/><line x1="{wx}" y1="{wy + wh / 2}" x2="{wx + ww}" y2="{wy + wh / 2}" stroke="#5a3a22" stroke-width="8"/>')
    # desk
    b.append(f'<rect y="420" width="{W}" height="210" fill="url(#desk)"/><rect y="420" width="{W}" height="8" fill="#8a5a36"/>')
    # stacks of folders
    r = random.Random(8)
    cols = ["#f2d492", "#e9c46a", "#f4a261", "#cdb38b", "#b5c99a"]
    for sx, n in [(70, 15), (230, 21), (390, 11), (530, 18)]:
        y = 420
        for k in range(n):
            off = r.uniform(-6, 6)
            c = r.choice(cols)
            b.append(f'<rect x="{sx + off:.0f}" y="{y - 12}" width="130" height="12" fill="{c}" stroke="#7a5c3a" stroke-width="1"/>'
                     f'<rect x="{sx + off + 96:.0f}" y="{y - 15}" width="26" height="4" fill="{c}" stroke="#7a5c3a" stroke-width="1"/>')
            y -= 13
        b.append(f'<rect x="{sx + 26}" y="{y - 40}" width="84" height="40" fill="#fffaf0" stroke="#7a5c3a" transform="rotate(-4 {sx + 68} {y - 20})"/>'
                 + t(sx + 68, y - 24, "SOLAR", 11, "#7a5c3a", 800, "middle", 2) + t(sx + 68, y - 9, f"#{r.randint(1000, 9999)}", 11, "#7a5c3a", 600, "middle"))
    # big stamp
    b.append('<g transform="translate(470 250) rotate(-12)" opacity=".9"><rect x="-210" y="-56" width="420" height="112" rx="10" fill="none" stroke="#d62828" stroke-width="9"/>'
             '<rect x="-196" y="-42" width="392" height="84" rx="6" fill="none" stroke="#d62828" stroke-width="3"/>'
             + t(0, 4, "PENDING", 54, "#d62828", 800, "middle", 8) + t(0, 32, "SECRETARY-LEVEL REVIEW", 15, "#d62828", 800, "middle", 3) + '</g>')
    # hourglass + calendar
    b.append('<g transform="translate(1010 470)"><rect x="-34" y="-6" width="68" height="8" fill="#5a3a22"/><rect x="-34" y="118" width="68" height="8" fill="#5a3a22"/>'
             '<path d="M-26 2 L26 2 L4 60 L26 118 L-26 118 L-4 60 Z" fill="#dff1ff" opacity=".7" stroke="#5a3a22" stroke-width="2"/>'
             '<path d="M-14 20 L14 20 L2 54 L-2 54Z" fill="#e8b878"/><path d="M-22 116 L22 116 L0 86Z" fill="#e8b878"/></g>')
    b.append('<g transform="translate(830 452)" filter="url(#sh)"><rect width="120" height="140" fill="#fff"/><rect width="120" height="34" fill="#d62828"/>'
             + t(60, 24, "JULY", 16, "#fff", 800, "middle", 3) + t(60, 92, "365", 48, "#222", 800, "middle") + t(60, 120, "DAYS WAITING", 10, "#555", 800, "middle", 1.5) + '</g>')
    b.append(t(60, 70, "450+ PROJECTS", 30, "#3e2414", 800) + t(60, 100, "~97 GW STUCK IN REVIEW", 15, "#7a5c3a", 800, ls=2))
    return svg("".join(b), d, "Permit folders piled on a federal desk under a red pending stamp")


# ---------------------------------------------------------------------------------------------
# 3 Spain: azulejo tile wall, a staircase of panels charting the fall, flat landing with battery
def azulejo():
    d = lg("glaze", [(0, "#fbf8f1"), (1, "#efe7d6")]) + SHADOW
    b = [f'<rect width="{W}" height="{H}" fill="#f7f2e7"/>']
    T = 90
    for gx in range(0, W + T, T):
        for gy in range(0, H + T, T):
            x, y = gx, gy
            b.append(f'<rect x="{x + 1}" y="{y + 1}" width="{T - 2}" height="{T - 2}" fill="url(#glaze)"/>')
            cx, cy = x + T / 2, y + T / 2
            blue = "#1f4e9c"
            b.append(star(cx, cy, 30, blue, .5, 8, -90) + star(cx, cy, 14, "#f7f2e7", .5, 8, -67.5) + f'<circle cx="{cx}" cy="{cy}" r="5" fill="#e9a23b"/>')
            for qx, qy in [(x, y), (x + T, y), (x, y + T), (x + T, y + T)]:
                b.append(f'<path d="M{qx - 16} {qy} Q{qx} {qy} {qx} {qy - 16} Q{qx} {qy} {qx + 16} {qy} Q{qx} {qy} {qx} {qy + 16} Q{qx} {qy} {qx - 16} {qy}Z" fill="{blue}" opacity=".85"/>')
    # cartouche panel in the middle
    px, py, pw, ph = 120, 70, 960, 490
    b.append(f'<g filter="url(#sh)"><rect x="{px - 14}" y="{py - 14}" width="{pw + 28}" height="{ph + 28}" fill="#1f4e9c"/></g>')
    b.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#fbf8f1"/>')
    b.append(f'<rect x="{px + 8}" y="{py + 8}" width="{pw - 16}" height="{ph - 16}" fill="none" stroke="#e9a23b" stroke-width="3"/>')
    # sky band + sun
    b.append(f'<circle cx="{px + 820}" cy="{py + 92}" r="44" fill="#e9a23b"/>')
    for k in range(16):
        a = math.radians(k * 22.5)
        b.append(f'<line x1="{px + 820 + 54 * math.cos(a):.1f}" y1="{py + 92 + 54 * math.sin(a):.1f}" x2="{px + 820 + 70 * math.cos(a):.1f}" y2="{py + 92 + 70 * math.sin(a):.1f}" stroke="#e9a23b" stroke-width="4" stroke-linecap="round"/>')
    # staircase of panels (values €k/MW)
    steps = [("2024", 1100), ("2025", 780), ("Q1 26", 596), ("Q2 26", 596)]
    base = py + ph - 70
    sx = px + 80
    scale = 0.24
    for i, (lab, v) in enumerate(steps):
        hgt = v * scale
        x = sx + i * 175
        b.append(f'<rect x="{x}" y="{base - hgt:.0f}" width="150" height="{hgt:.0f}" fill="#1f4e9c"/>')
        rows = int(hgt // 34)
        for rr in range(rows):
            b.append(panel_grid(x + 10, base - hgt + 10 + rr * 34, 130, 24, "#2f6fd0", "#ffffff", 6, 2, 1, 1))
        b.append(t(x + 75, base - hgt - 14, f"€{v:,}k".replace(",000k", ".0m").replace("€1,100k", "€1.1m"), 20, "#1f4e9c", 800, "middle"))
        b.append(t(x + 75, base + 26, lab, 15, "#7a5a2a", 800, "middle", 2))
    # arrow down then flat
    b.append(f'<path d="M{sx + 150} {base - 1100 * scale - 40:.0f} C{sx + 260} {base - 900 * scale:.0f} {sx + 380} {base - 700 * scale:.0f} {sx + 640} {base - 596 * scale - 40:.0f}" fill="none" stroke="#d1495b" stroke-width="4" stroke-dasharray="10 8"/>')
    # battery on the landing
    bx = sx + 720
    b.append(f'<g transform="translate({bx} {base - 120})"><rect width="76" height="120" rx="10" fill="#fbf8f1" stroke="#1f4e9c" stroke-width="5"/><rect x="24" y="-12" width="28" height="12" fill="#1f4e9c"/>'
             '<rect x="12" y="70" width="52" height="38" fill="#2a9d8f"/><rect x="12" y="44" width="52" height="20" fill="#2a9d8f" opacity=".6"/>'
             '<path d="M40 14 L28 38 H40 L34 58 L52 30 H40 Z" fill="#e9a23b"/></g>')
    b.append(t(px + 40, py + 60, "SPAIN · OPERATING SOLAR PLANTS", 15, "#1f4e9c", 800, ls=3) + t(px + 40, py + 92, "price per MW", 16, "#7a5a2a", 600))
    b.append(t(bx + 38, base + 26, "+ BATTERY", 15, "#2a9d8f", 800, "middle", 2))
    return svg("".join(b), d, "Azulejo tile panel charting falling Spanish solar asset prices")


# ---------------------------------------------------------------------------------------------
# 4 Ark Energy: isometric diorama at dusk, solar + battery + single connection, grid-forming wave
def ark():
    d = (lg("bg", [(0, "#2b1d4e"), (.6, "#8c4a6b"), (1, "#f2a65a")]) + lg("grass", [(0, "#4f8a4b"), (1, "#2f5e34")]) + SHADOW
         + rg("sun", [(0, "#ffe9b0"), (1, "#ffb86b", 0)]))
    b = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>', '<circle cx="1040" cy="120" r="150" fill="url(#sun)"/><circle cx="1040" cy="130" r="38" fill="#ffe0a0"/>']
    ox, oy, s = 600, 300, 0.92
    p = lambda a, c, z=0: iso(a, c, z, ox, oy, s)
    # base slab
    b.append(poly([p(-260, -260), p(260, -260), p(260, 260), p(-260, 260)], "url(#grass)", 'filter="url(#sh)"'))
    b.append(poly([p(-260, 260), p(260, 260), p(260, 260, -36), p(-260, 260, -36)], "#5b3a26") + poly([p(260, -260), p(260, 260), p(260, 260, -36), p(260, -260, -36)], "#3f2818"))
    # river
    pts = [p(-260, 120), p(-150, 80), p(-60, 150), p(40, 110), p(140, 170), p(260, 140)]
    b.append(f'<polyline points="{P(pts)}" fill="none" stroke="#5fb3d9" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" opacity=".9"/>')
    # sugarcane / trees strip
    r = random.Random(4)
    for _ in range(26):
        a, c = r.uniform(-250, 250), r.uniform(190, 250)
        x, y = p(a, c)
        b.append(f'<ellipse cx="{x:.0f}" cy="{y - 10:.0f}" rx="9" ry="13" fill="#2f6b3a"/><rect x="{x - 1:.0f}" y="{y - 2:.0f}" width="2" height="6" fill="#5b3a26"/>')
    # solar array: tilted panel rows
    for row in range(7):
        for col in range(9):
            a0 = -240 + col * 26; c0 = -240 + row * 30
            q = [p(a0, c0, 8), p(a0 + 22, c0, 8), p(a0 + 22, c0 + 16, 2), p(a0, c0 + 16, 2)]
            b.append(poly(q, "#2a4f9a", 'stroke="#bcd3ff" stroke-width=".8"'))
    # battery containers
    for i in range(4):
        for j in range(3):
            b.append(iso_box(30 + i * 46, -230 + j * 40, 0, 36, 24, 22, "#f4f6f8", "#c9d1d8", "#aab4bd", ox, oy, s))
            x, y = p(30 + i * 46 + 18, -230 + j * 40, 22)
    # substation + single connection
    b.append(iso_box(120, -40, 0, 50, 50, 14, "#d9dde1", "#a3abb3", "#8a939c", ox, oy, s))
    for k in range(3):
        b.append(iso_box(128 + k * 16, -32, 14, 6, 6, 30, "#ccc", "#999", "#888", ox, oy, s))
    tx, ty = p(220, -150, 0)
    tower = f'<g transform="translate({tx:.0f} {ty:.0f}) scale({s})"><path d="M-14 0 L0 -110 L14 0 M-10 -40 H10 M-7 -70 H7 M-16 -95 H16" stroke="#e8e8e8" stroke-width="3" fill="none"/></g>'
    b.append(tower)
    sx, sy = p(145, -15, 40)
    tt = ty - 95 * s
    b.append(f'<path d="M{sx:.0f} {sy:.0f} Q{(sx + tx) / 2:.0f} {sy - 60:.0f} {tx:.0f} {tt:.0f}" stroke="#ffd166" stroke-width="3" fill="none"/>')
    # grid-forming sine wave going off to the right
    wave = " ".join(f"{tx + 16 + i * 4:.0f},{tt + 14 * math.sin(i / 4):.1f}" for i in range(min(80, int((1150 - tx) / 4))))
    b.append(f'<polyline points="{wave}" fill="none" stroke="#ffd166" stroke-width="4"/>')
    b.append(t(1170, tt - 30, "ONE CONNECTION", 13, "#fff", 800, "end", 2) + t(1170, tt + 44, "GRID-FORMING", 13, "#ffd166", 800, "end", 2))
    b.append(t(60, 80, "NORTHERN RIVERS, NSW", 15, "#ffd9a8", 800, ls=4) + t(60, 122, "200 MW + 2.2 GWh", 40, "#fff", 800) + t(60, 150, "STAGE ONE · A$1.3 BILLION", 13, "#ffd9a8", 700, ls=3))
    return svg("".join(b), d, "Isometric diorama of a solar farm, battery and substation in NSW hills")


# ---------------------------------------------------------------------------------------------
# 5 India: top-down reservoir with floating solar islands, lotus pads, boat, patterned border
def floating():
    d = rg("water", [(0, "#5fd1c9"), (.7, "#2a9d8f"), (1, "#1b6f74")], .5, .5, .7) + SHADOW
    b = [f'<rect width="{W}" height="{H}" fill="#e9c46a"/>']
    # border motif
    for x in range(0, W, 40):
        for y in (0, H - 40):
            b.append(f'<rect x="{x}" y="{y}" width="40" height="40" fill="{"#e76f51" if (x // 40) % 2 else "#f4a261"}"/>'
                     f'<circle cx="{x + 20}" cy="{y + 20}" r="9" fill="#fff3d6"/><circle cx="{x + 20}" cy="{y + 20}" r="4" fill="#264653"/>')
    for y in range(40, H - 40, 40):
        for x in (0, W - 40):
            b.append(f'<rect x="{x}" y="{y}" width="40" height="40" fill="{"#e76f51" if (y // 40) % 2 else "#f4a261"}"/>'
                     f'<path d="M{x + 20} {y + 6} L{x + 34} {y + 20} L{x + 20} {y + 34} L{x + 6} {y + 20}Z" fill="#fff3d6"/>')
    # land ring + reservoir
    b.append(f'<rect x="40" y="40" width="{W - 80}" height="{H - 80}" fill="#9cbf6a"/>')
    b.append('<path d="M120 120 C300 60 520 90 700 80 S1060 70 1110 180 C1150 300 1120 470 980 520 C760 580 420 560 220 530 C90 500 70 300 120 120Z" fill="url(#water)"/>')
    # ripples
    for k in range(40):
        r = random.Random(k)
        x, y = r.uniform(200, 1050), r.uniform(150, 500)
        b.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(14, 30):.0f}" ry="{r.uniform(4, 8):.0f}" fill="none" stroke="#e6fffb" stroke-opacity=".35"/>')
    # floating islands (rotated grids) with mooring lines
    for (ix, iy, cols, rows, rot) in [(300, 190, 7, 4, -6), (450, 310, 8, 4, 4), (800, 170, 6, 4, -3), (800, 360, 6, 3, 8)]:
        wdt, hgt = cols * 34, rows * 22
        g = [f'<g transform="rotate({rot} {ix + wdt / 2} {iy + hgt / 2})" filter="url(#sh)">', f'<rect x="{ix - 6}" y="{iy - 6}" width="{wdt + 12}" height="{hgt + 12}" fill="#e8eef2" rx="4"/>']
        for c in range(cols):
            for rr in range(rows):
                g.append(f'<rect x="{ix + c * 34 + 2}" y="{iy + rr * 22 + 2}" width="30" height="18" fill="#1d3b78" stroke="#9cc3ff" stroke-width="1"/>'
                         f'<line x1="{ix + c * 34 + 17}" y1="{iy + rr * 22 + 2}" x2="{ix + c * 34 + 17}" y2="{iy + rr * 22 + 20}" stroke="#9cc3ff" stroke-opacity=".5"/>')
        for (mx, my, ex, ey) in [(ix - 6, iy - 6, ix - 40, iy - 30), (ix + wdt + 6, iy - 6, ix + wdt + 40, iy - 30), (ix - 6, iy + hgt + 6, ix - 40, iy + hgt + 30), (ix + wdt + 6, iy + hgt + 6, ix + wdt + 40, iy + hgt + 30)]:
            g.append(f'<line x1="{mx}" y1="{my}" x2="{ex}" y2="{ey}" stroke="#fff" stroke-width="1.5" stroke-dasharray="4 3"/><circle cx="{ex}" cy="{ey}" r="3.5" fill="#e76f51"/>')
        g.append('</g>')
        b.append("".join(g))
    # lotus pads
    r = random.Random(21)
    for _ in range(14):
        x, y = r.choice([(r.uniform(170, 260), r.uniform(330, 480)), (r.uniform(950, 1060), r.uniform(250, 460)), (r.uniform(430, 700), r.uniform(450, 520))])
        rr = r.uniform(12, 20)
        b.append(f'<path d="M{x:.0f} {y:.0f} m{rr:.0f} 0 A{rr:.0f} {rr:.0f} 0 1 1 {x + rr * .7:.0f} {y - rr * .7:.0f} L{x:.0f} {y:.0f}Z" fill="#4c956c"/>')
        if r.random() < .4:
            b.append(star(x + 4, y - 4, 9, "#ff8fab", .45, 6, -90) + f'<circle cx="{x + 4:.0f}" cy="{y - 4:.0f}" r="3" fill="#ffd166"/>')
    # boat
    b.append('<g transform="translate(330 440) rotate(-20)"><path d="M0 0 Q40 18 80 0 L70 10 Q40 22 10 10Z" fill="#8d5524"/><line x1="40" y1="8" x2="40" y2="-28" stroke="#5b3a26" stroke-width="2"/><path d="M40 -28 L62 -4 L40 -4Z" fill="#fff3d6"/></g>')
    # dam wall with battery containers
    b.append('<path d="M1060 150 C1110 220 1120 380 1080 480" fill="none" stroke="#c9c2b0" stroke-width="22"/>')
    for k in range(4):
        y = 230 + k * 50
        b.append(f'<rect x="{1086}" y="{y}" width="30" height="40" fill="#fff" stroke="#264653" stroke-width="2"/><rect x="1092" y="{y + 22}" width="18" height="12" fill="#2a9d8f"/>')
    b.append('<g filter="url(#sh)"><rect x="90" y="70" width="300" height="88" rx="8" fill="#264653" opacity=".92"/></g>'
             + t(110, 104, "5 GW FLOATING SOLAR", 22, "#fff", 800) + t(110, 136, "+ 10 GWh STORAGE · INDIA", 14, "#f4a261", 800, ls=2))
    return svg("".join(b), d, "Aerial reservoir with floating solar islands and lotus pads")


# ---------------------------------------------------------------------------------------------
# 6 Brazil: cordel woodcut, sun with a face, turbines, scissors cutting the line, coins
def cordel():
    d = '<filter id="paper"><feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="3" seed="7"/><feColorMatrix values="0 0 0 0 0.45  0 0 0 0 0.3  0 0 0 0 0.15  0 0 0 0.18 0"/></filter>'
    INK = "#1b130c"
    b = [f'<rect width="{W}" height="{H}" fill="#d9b98a"/>', f'<rect width="{W}" height="{H}" filter="url(#paper)"/>']
    b.append(f'<rect x="26" y="26" width="{W - 52}" height="{H - 52}" fill="none" stroke="{INK}" stroke-width="6"/><rect x="38" y="38" width="{W - 76}" height="{H - 76}" fill="none" stroke="{INK}" stroke-width="2"/>')
    # sun with face (woodcut rays)
    cx, cy = 600, 190
    for k in range(24):
        a = math.radians(k * 15)
        r1, r2 = 92, 150 if k % 2 else 128
        b.append(poly([(cx + r1 * math.cos(a - .09), cy + r1 * math.sin(a - .09)), (cx + r2 * math.cos(a), cy + r2 * math.sin(a)), (cx + r1 * math.cos(a + .09), cy + r1 * math.sin(a + .09))], INK))
    b.append(f'<circle cx="{cx}" cy="{cy}" r="86" fill="{INK}"/><circle cx="{cx}" cy="{cy}" r="74" fill="#e9c27a"/>')
    for k in range(10):
        b.append(f'<path d="M{cx - 66 + k * 2} {cy - 30 + k * 7} q30 -6 60 0" stroke="{INK}" stroke-width="1.4" fill="none" opacity=".25"/>')
    b.append(f'<path d="M{cx - 40} {cy - 14} q12 -14 24 0" stroke="{INK}" stroke-width="5" fill="none"/><path d="M{cx + 16} {cy - 14} q12 -14 24 0" stroke="{INK}" stroke-width="5" fill="none"/>'
             f'<path d="M{cx - 30} {cy + 30} q30 -18 60 0" stroke="{INK}" stroke-width="6" fill="none"/>'
             f'<path d="M{cx - 4} {cy - 4} l-6 20 h12" stroke="{INK}" stroke-width="4" fill="none"/>')
    # sweat drops (overload)
    for (dx, dy) in [(-100, 30), (104, 40)]:
        b.append(f'<path d="M{cx + dx} {cy + dy} q8 14 0 22 q-8 -8 0 -22Z" fill="{INK}"/>')
    # turbines left, panels right (woodcut silhouettes)
    for (x, sc) in [(150, 1), (260, .8)]:
        b.append(f'<g transform="translate({x} 260) scale({sc})"><polygon points="-6,0 6,0 10,230 -10,230" fill="{INK}"/>'
                 + "".join(f'<path d="M0 0 L-10 -6 L0 -110 L10 -6Z" fill="{INK}" transform="rotate({k * 120 + 20})"/>' for k in range(3)) + '</g>')
    for i in range(3):
        b.append(poly([(860 + i * 90, 400), (940 + i * 90, 400), (960 + i * 90, 440), (880 + i * 90, 440)], INK))
        b.append(f'<line x1="{900 + i * 90}" y1="400" x2="{920 + i * 90}" y2="440" stroke="#d9b98a" stroke-width="2"/><line x1="{870 + i * 90}" y1="420" x2="{950 + i * 90}" y2="420" stroke="#d9b98a" stroke-width="2"/>')
        b.append(f'<line x1="{910 + i * 90}" y1="440" x2="{910 + i * 90}" y2="470" stroke="{INK}" stroke-width="5"/>')
    # power line with pylons and the cut
    ly = 360
    for px_ in (90, 1110):
        b.append(f'<path d="M{px_ - 22} 520 L{px_} {ly - 30} L{px_ + 22} 520 M{px_ - 14} 440 H{px_ + 14} M{px_ - 26} {ly - 20} H{px_ + 26}" stroke="{INK}" stroke-width="6" fill="none"/>')
    b.append(f'<path d="M90 {ly - 20} Q330 {ly + 30} 540 {ly + 18}" stroke="{INK}" stroke-width="5" fill="none"/>')
    b.append(f'<path d="M660 {ly + 18} Q870 {ly + 30} 1110 {ly - 20}" stroke="{INK}" stroke-width="5" fill="none"/>')
    b.append(f'<path d="M540 {ly + 18} l14 10 l-8 6 l14 8" stroke="{INK}" stroke-width="3" fill="none"/><path d="M660 {ly + 18} l-14 -8 l8 -6 l-14 -10" stroke="{INK}" stroke-width="3" fill="none"/>')
    # scissors
    b.append(f'<g transform="translate(600 {ly + 18}) rotate(-25)"><path d="M-6 0 L120 -16 L124 -8 Z" fill="{INK}"/><path d="M-6 0 L120 16 L124 8 Z" fill="{INK}"/>'
             f'<circle cx="-34" cy="-20" r="22" fill="none" stroke="{INK}" stroke-width="9"/><circle cx="-34" cy="20" r="22" fill="none" stroke="{INK}" stroke-width="9"/>'
             f'<circle cx="0" cy="0" r="6" fill="#d9b98a" stroke="{INK}" stroke-width="3"/></g>')
    # coins falling
    r = random.Random(5)
    for k in range(7):
        x = 520 + k * 26 + r.uniform(-6, 6); y = 430 + (k % 3) * 30 + r.uniform(0, 16)
        b.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="16" ry="16" fill="{INK}"/><ellipse cx="{x:.0f}" cy="{y:.0f}" rx="10" ry="10" fill="none" stroke="#d9b98a" stroke-width="2"/>'
                 + t(x, y + 5, "R$", 10, "#d9b98a", 800, "middle"))
    # cactus + palms
    b.append(f'<path d="M370 560 V470 q0 -14 12 -14 q12 0 12 14 V560 M370 510 h-20 v-26 q0 -10 8 -10 q8 0 8 10 M394 500 h20 v-30 q0 -10 -8 -10 q-8 0 -8 10" stroke="{INK}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    b.append(f'<path d="M790 570 Q800 500 784 440" stroke="{INK}" stroke-width="8" fill="none"/>' + "".join(f'<path d="M784 440 q{dx} {dy} {dx * 2} {dy + 30}" stroke="{INK}" stroke-width="6" fill="none"/>' for dx, dy in [(-30, -20), (30, -20), (-40, 0), (40, 0)]))
    b.append(f'<rect x="60" y="560" width="{W - 120}" height="40" fill="{INK}"/>' + ts(600, 588, "A PELEJA DO SOL COM O CORTE · COMPENSAÇÃO 2023–2025", 18, "#d9b98a", 700, "middle", 3))
    return svg("".join(b), d, "Cordel woodcut: a sweating sun, scissors cutting a power line, coins falling")


# ---------------------------------------------------------------------------------------------
# 7 Chile: Atacama night, Milky Way, observatory, glowing battery rows, charge/discharge curve
def atacama():
    d = (lg("night", [(0, "#03050f"), (.6, "#0e1630"), (1, "#2a2140")]) + lg("ground", [(0, "#3b2a2a"), (1, "#1a1212")])
         + rg("milky", [(0, "#c9b8ff", .38), (1, "#c9b8ff", 0)]) + BLUR + SHADOW)
    b = [f'<rect width="{W}" height="{H}" fill="url(#night)"/>']
    b.append('<ellipse cx="600" cy="170" rx="720" ry="80" fill="url(#milky)" transform="rotate(-16 600 170)" filter="url(#blur)"/>')
    r = random.Random(12)
    for _ in range(420):
        x, y = r.uniform(0, W), r.uniform(0, 380)
        band = abs((y - 170) - (x - 600) * -0.29) < 70
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.choice([.6, .8, 1, 1.3]) * (1.3 if band else 1):.1f}" fill="#fff" opacity="{r.uniform(.25, 1 if band else .7):.2f}"/>')
    # mountains + observatory
    b.append(poly([(0, 380), (140, 320), (260, 350), (420, 290), (560, 340), (700, 300), (880, 345), (1040, 300), (1200, 340), (1200, 630), (0, 630)], "#160f1e"))
    b.append('<g transform="translate(440 288)"><rect x="-26" y="-10" width="52" height="16" fill="#d9dde6"/><path d="M-26 -10 A26 26 0 0 1 26 -10Z" fill="#eef1f6"/><rect x="-4" y="-34" width="8" height="18" fill="#0e1630"/></g>')
    b.append('<path d="M440 260 L480 60" stroke="#9fd4ff" stroke-width="2" opacity=".35"/>')
    b.append(f'<rect y="390" width="{W}" height="240" fill="url(#ground)"/>')
    # dark solar rows (perspective)
    for k in range(5):
        y = 400 + k * 22
        b.append(poly([(0, y), (W, y - 4), (W, y + 8), (0, y + 12)], "#1a2347", 'opacity=".85"'))
    # battery container rows glowing
    for row in range(2):
        for i in range(11):
            x = 60 + i * 100 + row * 30; y = 500 + row * 60
            lvl = 0.3 + 0.65 * ((i + row * 3) % 5) / 4
            b.append(f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="86" height="36" rx="3" fill="#e9edf3"/></g>'
                     f'<rect x="{x + 6}" y="{y + 8}" width="74" height="10" fill="#0e1630"/><rect x="{x + 6}" y="{y + 8}" width="{74 * lvl:.0f}" height="10" fill="#57f2c8"/>'
                     f'<circle cx="{x + 78}" cy="{y + 28}" r="3" fill="#57f2c8"/>')
    # charge/discharge curve (glowing line) across the sky
    def curve():
        pts = []
        for i in range(0, 241):
            hh = i / 10
            if 8 <= hh <= 16:
                v = -math.sin((hh - 8) / 8 * math.pi)
            elif 17 <= hh <= 24 or hh <= 6:
                hh2 = hh if hh >= 17 else hh + 24
                v = 0.8 * math.sin((hh2 - 17) / 13 * math.pi)
            else:
                v = 0
            pts.append((80 + i * 4.3, 300 - v * 80))
        return pts
    c = curve()
    b.append(f'<polyline points="{P(c)}" fill="none" stroke="#57f2c8" stroke-width="8" opacity=".25"/><polyline points="{P(c)}" fill="none" stroke="#57f2c8" stroke-width="3"/>')
    b.append(f'<line x1="80" y1="300" x2="1112" y2="300" stroke="#fff" stroke-opacity=".25" stroke-dasharray="3 6"/>')
    for hh, lab in [(0, "00"), (6, "06"), (12, "12"), (18, "18"), (24, "24")]:
        b.append(t(80 + hh * 43, 322, lab, 11, "#9fb3d9", 700, "middle"))
    b.append(t(80 + 12 * 43, 395, "CHARGE AT NOON", 12, "#ffd166", 800, "middle", 2) + t(80 + 20.5 * 43, 228, "DISCHARGE AT NIGHT", 12, "#57f2c8", 800, "middle", 2))
    b.append(t(60, 70, "ATACAMA · CHILE", 15, "#9fb3d9", 800, ls=4) + t(60, 112, "4.7 GW / 19.2 GWh", 40, "#fff", 800) + t(60, 140, "BATTERIES UNDER CONSTRUCTION", 13, "#57f2c8", 800, ls=3))
    return svg("".join(b), d, "Atacama night sky over glowing battery rows with a charge curve")


# ---------------------------------------------------------------------------------------------
# 8 Egypt: papyrus frieze — sun disc with hand-tipped rays feeding panels and batteries
def papyrus():
    d = ('<filter id="pap"><feTurbulence type="fractalNoise" baseFrequency="0.02 0.6" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 0.55  0 0 0 0 0.42  0 0 0 0 0.2  0 0 0 0.22 0"/></filter>'
         + lg("pbg", [(0, "#ecd9a8"), (1, "#d9bd7f")]))
    INK, RED, BLU, GRN, GLD = "#2b1d10", "#b23a1e", "#1f5f8b", "#3a7d44", "#d4a017"
    b = [f'<rect width="{W}" height="{H}" fill="url(#pbg)"/>', f'<rect width="{W}" height="{H}" filter="url(#pap)"/>']
    # frieze bands top/bottom
    for y in (20, 590):
        b.append(f'<rect x="0" y="{y}" width="{W}" height="20" fill="{BLU}"/>')
        b.append("".join(f'<rect x="{x}" y="{y + 4}" width="12" height="12" fill="{RED if (x // 24) % 2 else GLD}"/>' for x in range(4, W, 24)))
    b.append(f'<line x1="0" y1="48" x2="{W}" y2="48" stroke="{INK}" stroke-width="3"/><line x1="0" y1="582" x2="{W}" y2="582" stroke="{INK}" stroke-width="3"/>')
    # sun disc (winged) at top centre
    cx, cy = 600, 120
    b.append(f'<path d="M{cx - 60} {cy} C{cx - 160} {cy - 30} {cx - 260} {cy - 10} {cx - 320} {cy + 10} C{cx - 240} {cy + 16} {cx - 150} {cy + 20} {cx - 60} {cy + 14}Z" fill="{BLU}" stroke="{INK}" stroke-width="2"/>'
             f'<path d="M{cx + 60} {cy} C{cx + 160} {cy - 30} {cx + 260} {cy - 10} {cx + 320} {cy + 10} C{cx + 240} {cy + 16} {cx + 150} {cy + 20} {cx + 60} {cy + 14}Z" fill="{BLU}" stroke="{INK}" stroke-width="2"/>')
    for k in range(6):
        b.append(f'<path d="M{cx - 80 - k * 38} {cy + 4} l-30 6" stroke="{GLD}" stroke-width="3"/><path d="M{cx + 80 + k * 38} {cy + 4} l30 6" stroke="{GLD}" stroke-width="3"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="52" fill="{RED}" stroke="{INK}" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="40" fill="none" stroke="{GLD}" stroke-width="3"/>')
    # rays ending in small hands, reaching down to panels and batteries
    targets = [(200, 400), (320, 410), (440, 410), (760, 410), (880, 410), (1000, 400)]
    for (tx, ty) in targets:
        b.append(f'<line x1="{cx}" y1="{cy + 52}" x2="{tx}" y2="{ty - 52}" stroke="{GLD}" stroke-width="3"/>')
        ang = math.degrees(math.atan2(ty - 52 - cy - 52, tx - cx))
        b.append(f'<g transform="translate({tx} {ty - 52}) rotate({ang - 90:.1f}) scale(1.6)"><ellipse cx="0" cy="6" rx="7" ry="10" fill="{GLD}" stroke="{INK}" stroke-width="1.5"/>'
                 + "".join(f'<rect x="{-6 + i * 3.2:.1f}" y="12" width="2.4" height="8" rx="1" fill="{GLD}" stroke="{INK}" stroke-width=".8"/>' for i in range(4)) + '</g>')
    # register line
    b.append(f'<line x1="60" y1="470" x2="{W - 60}" y2="470" stroke="{INK}" stroke-width="3"/>')
    # panels (profile, Egyptian flat style) and battery cabinets
    for i, (tx, ty) in enumerate(targets):
        if i in (2, 3):
            continue
        b.append(f'<g transform="translate({tx} 470)"><line x1="0" y1="0" x2="0" y2="-46" stroke="{INK}" stroke-width="4"/>'
                 f'<polygon points="-46,-40 46,-62 52,-50 -40,-28" fill="{BLU}" stroke="{INK}" stroke-width="2"/>'
                 + "".join(f'<line x1="{-40 + k * 23}" y1="{-30 - k * 5.4:.1f}" x2="{-46 + k * 23 + 6}" y2="{-40 - k * 5.4 - 1:.1f}" stroke="#cfe3f5" stroke-width="1.5"/>' for k in range(1, 4)) + '</g>')
    for tx in (440, 760):
        b.append(f'<g transform="translate({tx} 470)"><rect x="-40" y="-78" width="80" height="78" fill="{GRN}" stroke="{INK}" stroke-width="3"/>'
                 f'<rect x="-30" y="-66" width="60" height="12" fill="{GLD}" stroke="{INK}"/><rect x="-30" y="-46" width="60" height="12" fill="{GLD}" stroke="{INK}"/><rect x="-30" y="-26" width="60" height="12" fill="{GLD}" stroke="{INK}" opacity=".5"/></g>')
    # cartouche in the middle with invented glyphs: sun · panel · battery · wave
    b.append(f'<rect x="510" y="390" width="180" height="70" rx="35" fill="#f3e3b8" stroke="{INK}" stroke-width="3"/>')
    b.append(f'<circle cx="548" cy="425" r="12" fill="{RED}" stroke="{INK}" stroke-width="2"/><polygon points="572,436 606,414 610,422 576,444" fill="{BLU}" stroke="{INK}"/>'
             f'<rect x="618" y="410" width="18" height="30" fill="{GRN}" stroke="{INK}" stroke-width="2"/><path d="M644 425 q6 -10 12 0 t12 0" stroke="{INK}" stroke-width="3" fill="none"/>')
    # Nile + palms + papyrus reeds
    b.append(f'<path d="M60 520 H{W - 60}" stroke="{BLU}" stroke-width="16"/>' + "".join(f'<path d="M{x} 516 l10 -6 l10 6 l10 -6 l10 6" stroke="#cfe3f5" stroke-width="2" fill="none"/>' for x in range(80, W - 80, 80)))
    for x in (100, 1100):
        b.append(f'<path d="M{x} 560 Q{x + 6} 520 {x} 480" stroke="{INK}" stroke-width="6" fill="none"/>' + "".join(f'<path d="M{x} 480 q{dx} {dy} {dx * 2} {dy + 24}" stroke="{GRN}" stroke-width="6" fill="none"/>' for dx, dy in [(-24, -16), (24, -16), (-30, 0), (30, 0)]))
    for x in range(160, 1060, 120):
        b.append(f'<path d="M{x} 570 V540" stroke="{GRN}" stroke-width="3"/><path d="M{x} 540 l-10 -12 h20Z" fill="{GRN}"/>')
    b.append(t(60, 86, "BENBAN · ASWAN", 15, INK, 800, ls=4) + t(W - 60, 86, "1 GW + 600 MWh", 22, RED, 800, "end"))
    return svg("".join(b), d, "Papyrus frieze: sun rays with hands handing light to panels and batteries")


# ---------------------------------------------------------------------------------------------
# 9 CAS tandem: a curling flexible film catching visible (top) and infrared (bottom) light
def ribbon():
    d = (lg("bg", [(0, "#06070d"), (1, "#121527")]) + lg("spec", [(0, "#5b2bff"), (.2, "#2f80ff"), (.4, "#22d3a6"), (.6, "#ffe14d"), (.8, "#ff7a2f"), (1, "#c3122f")], 1, 0)
         + lg("pero", [(0, "#1a2a5a"), (1, "#3b5bbd")]) + lg("org", [(0, "#4a1525"), (1, "#a33b3b")]) + BLUR + SHADOW)
    b = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>']
    # incoming spectrum beams
    cols = ["#5b2bff", "#2f80ff", "#22d3a6", "#ffe14d", "#ff7a2f", "#c3122f", "#7a0f1f"]
    for i, c in enumerate(cols):
        x0 = 470 + i * 30
        tx = 430 + i * 62
        ty = 360 if i < 4 else 400
        b.append(f'<line x1="{x0}" y1="0" x2="{tx}" y2="{ty}" stroke="{c}" stroke-width="10" opacity=".22" filter="url(#blur)"/>'
                 f'<line x1="{x0}" y1="0" x2="{tx}" y2="{ty}" stroke="{c}" stroke-width="2.5" opacity=".9"/>')
    # curling ribbon: two layers (perovskite top, organic bottom)
    def band(off, fill, op=1):
        top = []; bot = []
        for i in range(0, 101):
            u = i / 100
            x = 140 + u * 980
            y = 380 + 100 * math.sin(u * math.pi * 1.6 + .4) - u * 10 + off
            top.append((x, y)); bot.append((x, y + 22))
        pts = top + bot[::-1]
        return f'<polygon points="{P(pts)}" fill="{fill}" opacity="{op}"/>'
    b.append('<g filter="url(#sh)">' + band(24, "url(#org)") + band(0, "url(#pero)") + '</g>')
    # grid lines on the ribbon
    for i in range(0, 101, 4):
        u = i / 100
        x = 140 + u * 980
        y = 380 + 100 * math.sin(u * math.pi * 1.6 + .4) - u * 10
        b.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x:.1f}" y2="{y + 46:.1f}" stroke="#fff" stroke-opacity=".12"/>')
    # curl at the right end
    ey = 380 + 100 * math.sin(math.pi * 1.6 + .4) - 10
    b.append(f'<path d="M1118 {ey + 11:.0f} C1170 {ey + 6:.0f} 1176 {ey + 86:.0f} 1128 {ey + 92:.0f} C1094 {ey + 96:.0f} 1090 {ey + 56:.0f} 1112 {ey + 50:.0f}" fill="none" stroke="#3b5bbd" stroke-width="22" stroke-linecap="round"/>'
             f'<path d="M1118 {ey + 33:.0f} C1148 {ey + 32:.0f} 1152 {ey + 72:.0f} 1128 {ey + 74:.0f}" fill="none" stroke="#a33b3b" stroke-width="16" stroke-linecap="round"/>')
    # labels
    b.append(t(160, 300, "PEROVSKITE · catches visible light", 14, "#9cc0ff", 700))
    b.append(t(160, 540, "ORGANIC · catches near-infrared", 14, "#ff9d9d", 700))
    # magnifier showing I / Br evenly mixed and anchored at grain boundary
    mx, my = 900, 170
    b.append(f'<circle cx="{mx}" cy="{my}" r="96" fill="#0c0f1d" stroke="#e8ecff" stroke-width="5"/><line x1="{mx - 66}" y1="{my + 70}" x2="{mx - 120}" y2="{my + 160}" stroke="#e8ecff" stroke-width="10" stroke-linecap="round"/>')
    r = random.Random(9)
    b.append(f'<path d="M{mx - 80} {my + 10} Q{mx} {my - 30} {mx + 80} {my + 20}" stroke="#ffd166" stroke-width="3" stroke-dasharray="6 4" fill="none"/>')
    for k in range(34):
        a = r.uniform(0, 2 * math.pi); rr = 84 * math.sqrt(r.random())
        x, y = mx + rr * math.cos(a), my + rr * math.sin(a)
        iod = k % 2 == 0
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{7 if iod else 5}" fill="{"#b388ff" if iod else "#ff9f43"}"/>')
    b.append(t(mx, my + 120, "I · Br stay mixed", 13, "#e8ecff", 700, "middle"))
    b.append(t(60, 80, "28.04%", 64, "#fff", 800) + t(60, 112, "CERTIFIED · PEROVSKITE-ORGANIC TANDEM", 14, "#ffe14d", 800, ls=2))
    b.append(t(60, 590, "Institute of Chemistry, CAS · Nature, July 2026", 13, "#8a90b0", 600))
    return svg("".join(b), d, "Flexible tandem film splitting the spectrum into two layers")


ART = {
    "masdar-24-7-solar-storage-financial-close-abu-dhabi": masdar,
    "seia-interior-permitting-delays-450-projects-120-billion": permits,
    "spain-solar-asset-prices-stabilise-after-50-percent-fall": azulejo,
    "ark-energy-richmond-valley-solar-battery-fid": ark,
    "india-pm-surya-sarovar-floating-solar-5-gw": floating,
    "brazil-curtailment-compensation-ons-outlook": cordel,
    "chile-battery-storage-4-7-gw-under-construction": atacama,
    "egypt-abydos-2-solar-battery-benban-energised": papyrus,
    "cas-perovskite-organic-tandem-cell-record-28-percent": ribbon,
}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/julyd"
    os.makedirs(out, exist_ok=True)
    only = sys.argv[2:] or list(ART)
    for k in only:
        open(os.path.join(out, k + ".svg"), "w").write(ART[k]())
        print("wrote", k)
