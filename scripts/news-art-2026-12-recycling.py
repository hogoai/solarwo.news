#!/usr/bin/env python3
"""Own cover illustrations for the December 2026 series on solar panel recycling.
Styles: natural-history specimen plate, patchwork quilt, blueprint exploded view, transit map.

Usage: python3 scripts/news-art-2026-12-recycling.py public/images/news
"""
import importlib.util, math, os, random, sys

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("june_art", os.path.join(_here, "news-art-2026-06.py"))
_m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_m)
W, H, t, P, poly, svg, lg, rg, SHADOW, BLUR = _m.W, _m.H, _m.t, _m.P, _m.poly, _m.svg, _m.lg, _m.rg, _m.SHADOW, _m.BLUR


SERIF = "Georgia, 'DejaVu Serif', serif"


def tg(*a, italic=False, **k):
    """Text in a serif face (for the engraved specimen plate)."""
    out = t(*a, **k)
    return out.replace(f'font-family="{_m.FONT}"', f'font-family="{SERIF}"' + (' font-style="italic"' if italic else ""), 1)


def iso(x, y, z=0, ox=0, oy=0, k=1.0):
    """Simple isometric projection: x to the right-down, y to the left-down, z up."""
    c, s = math.cos(math.radians(30)), math.sin(math.radians(30))
    return (ox + (x - y) * c * k, oy + (x + y) * s * k - z * k)


def slab(ox, oy, w, d, z, h, top, left, right, stroke="#000", sw=1.5, k=1.0, extra=""):
    A, B, C, D = iso(0, 0, z + h, ox, oy, k), iso(w, 0, z + h, ox, oy, k), iso(w, d, z + h, ox, oy, k), iso(0, d, z + h, ox, oy, k)
    Bb, Cb, Db = iso(w, 0, z, ox, oy, k), iso(w, d, z, ox, oy, k), iso(0, d, z, ox, oy, k)
    st = f'stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" {extra}'
    return (poly([D, C, Cb, Db], left, st) + poly([C, B, Bb, Cb], right, st) + poly([A, B, C, D], top, st))


# ---------------------------------------------------------------------------------------------
# 1 Europe: natural-history specimen plate of a module "taken apart"
def specimen():
    paper, ink, sepia = "#f1e8d4", "#3b2f22", "#8a6a43"
    d = (rg("vig", [(0, "#f6efdf"), (1, "#e2d3b4")]) + '<pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="6" stroke="#3b2f22" stroke-width="1" opacity=".55"/></pattern>'
         + '<pattern id="dots" width="5" height="5" patternUnits="userSpaceOnUse"><circle cx="2.5" cy="2.5" r=".9" fill="#3b2f22" opacity=".6"/></pattern>'
         + '<pattern id="cross" width="7" height="7" patternUnits="userSpaceOnUse"><path d="M0 0L7 7M7 0L0 7" stroke="#3b2f22" stroke-width=".8" opacity=".5"/></pattern>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#vig)"/>']
    b.append(f'<rect x="28" y="24" width="{W - 56}" height="{H - 48}" fill="none" stroke="{ink}" stroke-width="2.5"/>')
    b.append(f'<rect x="38" y="34" width="{W - 76}" height="{H - 68}" fill="none" stroke="{ink}" stroke-width="1"/>')
    b.append(tg(600, 78, "PLATE XX · MODULUS PHOTOVOLTAICUS", 22, ink, 800, "middle", 6))
    b.append(tg(600, 104, "Anatomy of a crystalline solar module, with the tonnage installed in Germany (end of 2023)", 15, sepia, 600, "middle", italic=True))
    # exploded stack, layers floating apart
    ox, oy, k = 430, 150, 1.0
    layers = [  # z, h, name, fill(top), tonnage, label no
        (200, 10, "glass", "url(#dots)", "3.85 Mt", "1"),
        (165, 6, "encapsulant", "#efe4cc", "", "2"),
        (130, 8, "cells", "url(#hatch)", "208 kt silicon", "3"),
        (98, 6, "encapsulant", "#efe4cc", "", "4"),
        (66, 7, "backsheet", "url(#cross)", "", "5"),
    ]
    w, dd = 240, 150
    oy = 330 - 120
    # frame as separate bars below
    out = []
    for z, h, name, fill, ton, no in layers:
        out.append(slab(ox, oy + 120, w, dd, z, h, fill, "#e9dcc0", "#ded0b0", stroke=ink, sw=1.6, k=k))
    b.append("".join(out))
    # cell grid lines on cell layer and silver fingers
    zc = 130 + 8
    for i in range(1, 6):
        p0, p1 = iso(i * w / 6, 0, zc, ox, oy + 120), iso(i * w / 6, dd, zc, ox, oy + 120)
        b.append(f'<line x1="{p0[0]:.1f}" y1="{p0[1]:.1f}" x2="{p1[0]:.1f}" y2="{p1[1]:.1f}" stroke="{ink}" stroke-width="1.6"/>')
    for j in range(1, 4):
        p0, p1 = iso(0, j * dd / 4, zc, ox, oy + 120), iso(w, j * dd / 4, zc, ox, oy + 120)
        b.append(f'<line x1="{p0[0]:.1f}" y1="{p0[1]:.1f}" x2="{p1[0]:.1f}" y2="{p1[1]:.1f}" stroke="{ink}" stroke-width="1.6"/>')
    # aluminium frame bars (separated)
    b.append(slab(ox, oy + 120, w, 10, 20, 14, "#cfc4ad", "#bfb398", "#b3a68a", stroke=ink, sw=1.6))
    b.append(slab(ox, oy + 120, 10, dd, 20, 14, "#cfc4ad", "#bfb398", "#b3a68a", stroke=ink, sw=1.6))
    # copper ribbons + silver fingers as small specimens to the left
    rx, ry = 90, 300
    for i in range(3):
        b.append(f'<path d="M{rx} {ry + i * 22} q30 -10 60 0 t60 0 t60 0" fill="none" stroke="{sepia}" stroke-width="4" stroke-linecap="round"/>')
    b.append(tg(rx, ry + 80, "fig. 6 — copper ribbons", 13, ink, 600, italic=True))
    b.append(tg(rx, ry + 98, "53.5 kt", 18, ink, 800))
    for i in range(7):
        b.append(f'<line x1="{rx + i * 9}" y1="{ry + 140}" x2="{rx + i * 9}" y2="{ry + 190}" stroke="{ink}" stroke-width="1.3"/>')
    b.append(f'<line x1="{rx - 6}" y1="{ry + 165}" x2="{rx + 62}" y2="{ry + 165}" stroke="{ink}" stroke-width="3"/>')
    b.append(tg(rx, ry + 215, "fig. 7 — silver fingers", 13, ink, 600, italic=True))
    b.append(tg(rx, ry + 235, "3.9 kt · most of the value", 18, ink, 800))
    # leader lines + labels on the right
    labels = [(200, "1", "Glass", "3.85 million t"), (165, "2", "Encapsulant (EVA)", "burned for energy"), (130, "3", "Silicon cells", "208,000 t"),
              (98, "4", "Encapsulant", ""), (66, "5", "Backsheet", ""), (20, "8", "Aluminium frame", "663,000 t")]
    for i, (z, no, name, val) in enumerate(labels):
        px, py = iso(w, dd * .2, z + 6, ox, oy + 120)
        ly = 170 + i * 66
        lx = 900
        b.append(f'<path d="M{px:.0f} {py:.0f} L{lx - 30} {ly - 6} L{lx - 8} {ly - 6}" fill="none" stroke="{ink}" stroke-width="1" stroke-dasharray="1 0"/>')
        b.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="3" fill="{ink}"/>')
        b.append(tg(lx, ly, f"{no}. {name}", 17, ink, 800))
        if val:
            b.append(tg(lx, ly + 20, val, 14, sepia, 600, italic=True))
    b.append(tg(600, 584, "Total stock 5.35 million t · material value about €4.8 bn · Data: Fraunhofer CSP for DERA (2026) · Engraving: solarwo.news", 12, sepia, 600, "middle"))
    return svg("".join(b), d, "Illustration: a natural-history specimen plate on cream paper showing an engraved solar module taken apart into numbered layers of glass, encapsulant, cells, backsheet and frame, with copper ribbons and silver fingers as separate figures, each labelled with the tonnage installed in Germany")


# ---------------------------------------------------------------------------------------------
# 2 US: patchwork quilt of state rules with an unfinished EPA thread
def quilt():
    d = (lg("bgq", [(0, "#1d2433"), (1, "#2b3447")])
         + '<pattern id="ging" width="16" height="16" patternUnits="userSpaceOnUse"><rect width="16" height="16" fill="#f5e6c8"/><rect width="8" height="16" fill="#c94c4c" opacity=".35"/><rect width="16" height="8" fill="#c94c4c" opacity=".35"/></pattern>'
         + '<pattern id="pdot" width="14" height="14" patternUnits="userSpaceOnUse"><rect width="14" height="14" fill="#2f5d8a"/><circle cx="7" cy="7" r="2.6" fill="#f5e6c8"/></pattern>'
         + '<pattern id="stripe" width="14" height="14" patternUnits="userSpaceOnUse"><rect width="14" height="14" fill="#e9b949"/><rect width="5" height="14" fill="#f6d98a"/></pattern>'
         + '<pattern id="flor" width="28" height="28" patternUnits="userSpaceOnUse"><rect width="28" height="28" fill="#3f7d5a"/><circle cx="14" cy="14" r="5" fill="#f5e6c8"/><circle cx="14" cy="14" r="2" fill="#e9b949"/><circle cx="0" cy="0" r="3" fill="#a8d5b5"/><circle cx="28" cy="28" r="3" fill="#a8d5b5"/></pattern>'
         + '<pattern id="zig" width="20" height="12" patternUnits="userSpaceOnUse"><rect width="20" height="12" fill="#7a4b8c"/><path d="M0 9 L5 3 L10 9 L15 3 L20 9" fill="none" stroke="#f5e6c8" stroke-width="2"/></pattern>'
         + '<pattern id="plain" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#e8e1d3"/><path d="M0 10 L10 0" stroke="#d3cab8" stroke-width="1"/></pattern>'
         + SHADOW)
    b = [f'<rect width="{W}" height="{H}" fill="url(#bgq)"/>']
    cols, rows, s, gap = 8, 4, 104, 6
    qx, qy = 80, 100
    states = {(1, 0): ("WA", "EPR · plans|due 2028", "url(#stripe)"), (0, 2): ("CA", "universal waste|since 2021", "url(#ging)"),
              (7, 1): ("NJ", "mandatory|recycling (2026)", "url(#pdot)"), (6, 2): ("NC", "decommissioning|plans", "url(#flor)"),
              (1, 3): ("HI", "universal|waste", "url(#zig)")}
    b.append(f'<rect x="{qx - 16}" y="{qy - 16}" width="{cols * (s + gap) + 26}" height="{rows * (s + gap) + 26}" rx="10" fill="#8a5a3c" filter="url(#sh)"/>')
    rnd = random.Random(5)
    for r in range(rows):
        for c in range(cols):
            x, y = qx + c * (s + gap), qy + r * (s + gap)
            if (c, r) in states:
                ab, lab, fill = states[(c, r)]
                b.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{fill}" stroke="#f5e6c8" stroke-width="2" stroke-dasharray="5 4"/>')
                b.append(f'<rect x="{x + 6}" y="{y + 18}" width="{s - 12}" height="68" rx="6" fill="#1d2433" fill-opacity=".88"/>')
                b.append(t(x + s / 2, y + 44, ab, 22, "#fff", 800, "middle", 2))
                l1, l2 = lab.split("|")
                b.append(t(x + s / 2, y + 62, l1, 9.5, "#f5e6c8", 700, "middle"))
                b.append(t(x + s / 2, y + 76, l2, 9.5, "#f5e6c8", 700, "middle"))
            else:
                b.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="url(#plain)" stroke="#bdb3a0" stroke-width="1.5" stroke-dasharray="5 4"/>')
    # needle and unfinished thread
    nx, ny = 1050, 120
    b.append(f'<path d="M{qx + 3 * (s + gap) + 20} {qy + 2 * (s + gap) + 50} C 560 520, 760 520, 820 380 S 980 180, {nx - 40} {ny + 40}" fill="none" stroke="#e9b949" stroke-width="3" stroke-dasharray="10 7"/>')
    b.append(f'<g transform="rotate(-40 {nx} {ny})" filter="url(#sh)"><path d="M{nx - 90} {ny} L{nx + 60} {ny - 4} L{nx + 75} {ny} L{nx + 60} {ny + 4} Z" fill="#d7dbe2" stroke="#5b6372" stroke-width="1.5"/>'
             f'<ellipse cx="{nx - 70}" cy="{ny}" rx="10" ry="3" fill="#2b3447"/></g>')
    b.append(t(nx + 10, ny + 60, "EPA", 30, "#e9b949", 800, "middle", 3))
    b.append(t(nx + 10, ny + 84, "universal waste rule", 13, "#f5e6c8", 600, "middle"))
    b.append(t(nx + 10, ny + 102, "final rule targeted 2027", 13, "#f5e6c8", 600, "middle"))
    b.append(t(80, 66, "END-OF-LIFE RULES FOR SOLAR PANELS IN THE US · A PATCHWORK", 18, "#f5e6c8", 800, ls=3))
    b.append(t(80, 600, "Squares are illustrative, not a map · states shown: CA, HI, WA, NJ, NC", 12, "#9aa3b5", 600))
    return svg("".join(b), d, "Illustration: a patchwork quilt of state squares in different fabrics, five stitched and labelled CA, HI, WA, NJ and NC with their rules, the rest plain, and a needle labelled EPA trailing an unfinished thread across the quilt")


# ---------------------------------------------------------------------------------------------
# 3 Technology: blueprint exploded view attacked by four tools
def blueprint():
    d = (lg("bp", [(0, "#0b2346"), (1, "#123566")]) + '<pattern id="bpg" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#4f7fc4" stroke-opacity=".25"/></pattern>'
         + rg("flash", [(0, "#ffffff"), (.3, "#fff6c2", .9), (1, "#fff6c2", 0)]) + BLUR)
    line = "#bfe3ff"
    b = [f'<rect width="{W}" height="{H}" fill="url(#bp)"/>', f'<rect width="{W}" height="{H}" fill="url(#bpg)"/>']
    b.append(t(60, 70, "SEPARATING THE SANDWICH", 22, "#ffffff", 800, ls=4))
    b.append(t(60, 96, "four ways to take a crystalline module apart", 15, line, 500))
    ox, oy = 710, 270
    w, dd = 240, 150
    specs = [(170, 10, "rgba(191,227,255,.18)", "GLASS"), (140, 6, "rgba(191,227,255,.08)", "EVA"), (110, 8, "rgba(80,140,230,.55)", "CELLS"),
             (80, 6, "rgba(191,227,255,.08)", "EVA"), (50, 6, "rgba(255,255,255,.15)", "BACKSHEET")]
    for z, h, fill, name in specs:
        b.append(slab(ox - 150, oy + 60, w, dd, z, h, fill, "rgba(191,227,255,.1)", "rgba(191,227,255,.05)", stroke=line, sw=1.4))
        lx, ly = iso(0, dd, z + h / 2, ox - 150, oy + 60)
        b.append(f'<line x1="{lx:.0f}" y1="{ly:.0f}" x2="{lx - 40:.0f}" y2="{ly:.0f}" stroke="{line}" stroke-width="1"/>' + t(lx - 46, ly + 4, name, 11, line, 700, "end", 2))
    # silver fingers on cell layer
    zc = 118
    for i in range(1, 12):
        p0, p1 = iso(i * w / 12, 0, zc, ox - 150, oy + 60), iso(i * w / 12, dd, zc, ox - 150, oy + 60)
        b.append(f'<line x1="{p0[0]:.1f}" y1="{p0[1]:.1f}" x2="{p1[0]:.1f}" y2="{p1[1]:.1f}" stroke="#e5e9f0" stroke-width=".9" opacity=".8"/>')
    # dimension lines
    a, c = iso(0, 0, 0, ox - 150, oy + 60), iso(w, 0, 0, ox - 150, oy + 60)
    # tools: four corners
    tools = [(150, 200, "MECHANICAL", "shred &amp; sort", "#ffb04a"), (150, 470, "THERMAL", "soften, then split", "#ff6b5b"),
             (1050, 200, "LIGHT PULSE", "flash delamination", "#fff6c2"), (1050, 470, "CHEMICAL", "lift silver &amp; silicon", "#6ee7b7")]
    for x, y, name, sub, col in tools:
        b.append(f'<circle cx="{x}" cy="{y}" r="62" fill="none" stroke="{col}" stroke-width="2"/>')
        if name == "MECHANICAL":
            for k in range(10):
                a0 = k * 36
                b.append(f'<path d="M{x + 38 * math.cos(math.radians(a0)):.0f} {y + 38 * math.sin(math.radians(a0)):.0f} L{x + 52 * math.cos(math.radians(a0 + 10)):.0f} {y + 52 * math.sin(math.radians(a0 + 10)):.0f} L{x + 38 * math.cos(math.radians(a0 + 20)):.0f} {y + 38 * math.sin(math.radians(a0 + 20)):.0f}" fill="none" stroke="{col}" stroke-width="2.5"/>')
            b.append(f'<circle cx="{x}" cy="{y}" r="12" fill="{col}"/>')
        elif name == "THERMAL":
            for k in range(3):
                b.append(f'<path d="M{x - 30 + k * 30} {y + 30} q-12 -15 0 -30 t0 -30" fill="none" stroke="{col}" stroke-width="3" stroke-linecap="round"/>')
        elif name == "LIGHT PULSE":
            b.append(f'<circle cx="{x}" cy="{y}" r="46" fill="url(#flash)"/>')
            for k in range(12):
                a0 = math.radians(k * 30)
                b.append(f'<line x1="{x + 20 * math.cos(a0):.0f}" y1="{y + 20 * math.sin(a0):.0f}" x2="{x + 54 * math.cos(a0):.0f}" y2="{y + 54 * math.sin(a0):.0f}" stroke="{col}" stroke-width="2"/>')
        else:
            b.append(f'<path d="M{x} {y - 40} C {x + 30} {y}, {x + 26} {y + 34}, {x} {y + 34} C {x - 26} {y + 34}, {x - 30} {y}, {x} {y - 40} Z" fill="{col}" fill-opacity=".35" stroke="{col}" stroke-width="2.5"/>')
            b.append(f'<circle cx="{x - 6}" cy="{y + 14}" r="5" fill="{col}"/><circle cx="{x + 8}" cy="{y + 2}" r="3.5" fill="{col}"/>')
        b.append(t(x, y + 90, name, 15, col, 800, "middle", 3))
        b.append(t(x, y + 110, sub, 12, line, 500, "middle"))
        # beam toward module
        tx, ty = (600, 330)
        b.append(f'<line x1="{x + (60 if x < 600 else -60)}" y1="{y}" x2="{(x + tx) / 2 + (60 if x < 600 else -60):.0f}" y2="{(y + ty) / 2:.0f}" stroke="{col}" stroke-width="1.5" stroke-dasharray="6 6"/>')
    # outputs bar
    outs = [("glass", "~75% of weight"), ("aluminium", "frame"), ("copper", "ribbons, cables"), ("silicon", "rarely recovered yet"), ("silver", "tiny mass, high value")]
    for i, (n, sub) in enumerate(outs):
        x = 300 + i * 150
        b.append(f'<rect x="{x - 66}" y="556" width="132" height="54" rx="8" fill="none" stroke="{line}" stroke-width="1.5"/>')
        b.append(t(x, 580, n.upper(), 13, "#ffffff", 800, "middle", 2) + t(x, 599, sub, 10.5, line, 500, "middle"))
    return svg("".join(b), d, "Illustration: an exploded isometric drawing of a solar module's layers on a dark blueprint grid, surrounded by four tools for separating them, shredder teeth, heat waves, a light flash and a chemical droplet, with recovered materials listed below")


# ---------------------------------------------------------------------------------------------
# 4 Companies: transit map of reuse and recycling lines
def transit():
    bg, ink = "#f7f5ef", "#1f2430"
    reuse, rec, us = "#2bb673", "#f28c28", "#3b6fd6"
    d = SHADOW
    b = [f'<rect width="{W}" height="{H}" fill="{bg}"/>']
    b.append(t(60, 66, "THE SECOND-LIFE NETWORK", 24, ink, 800, ls=3))
    b.append(t(60, 92, "Where old solar panels go in Europe and the US (illustrative map, not to scale)", 14, "#5b6170", 500))

    def path(pts, col, w=14):
        dstr = "M" + " L".join(f"{x} {y}" for x, y in pts)
        return f'<path d="{dstr}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
    # hub: decommissioning
    hub = (230, 330)
    # recycling line (Europe) orange
    eu_pts = [hub, (380, 330), (440, 270), (780, 270), (840, 210), (980, 210)]
    us_pts = [hub, (380, 330), (440, 390), (780, 390), (840, 450), (980, 450)]
    reuse_pts = [hub, (230, 180), (290, 130), (660, 130)]
    loop = [(980, 210), (1040, 210), (1100, 270), (1100, 390), (1040, 450), (980, 450)]
    b.append(path(loop, "#9aa1ad", 10))
    b.append(path(reuse_pts, reuse))
    b.append(path(eu_pts, rec))
    b.append(path(us_pts, us))

    def station(x, y, name, sub="", side="above", big=False):
        r = 13 if big else 9
        out = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{ink}" stroke-width="4"/>'
        dy = -24 if side == "above" else 34
        out += t(x, y + dy, name, 14 if not big else 16, ink, 800, "middle")
        if sub:
            out += t(x, y + dy + (16 if side == "below" else -16 + 32 - 16 + 16), sub, 11, "#5b6170", 600, "middle") if False else t(x, y + dy + (16 if side == "below" else 15), sub, 11, "#5b6170", 600, "middle") if side == "below" else ""
        return out
    b.append(f'<circle cx="{hub[0]}" cy="{hub[1]}" r="26" fill="{ink}"/>' + t(hub[0], hub[1] + 5, "EOL", 13, "#fff", 800, "middle", 2))
    b.append(t(hub[0] - 40, hub[1] + 54, "Decommissioning", 14, ink, 800, "middle"))
    b.append(t(hub[0] - 40, hub[1] + 70, "repowering · storm damage", 11, "#5b6170", 600, "middle"))
    # reuse stations
    for (x, y), name, sub in [((360, 130), "Test line", "I-V · EL · insulation"), ((500, 130), "Rotterdam", "second-life trade"), ((640, 130), "New roofs", "")]:
        b.append(station(x, y, name, sub, "below"))
    # EU recycling stations
    for (x, y), name, sub in [((460, 270), "Münster", "Reiling · 50 kt"), ((605, 270), "Magdeburg", "Solar Materials · 28 kt"), ((750, 270), "Dresden", "Flaxres · light pulse"),
                              ((860, 210), "Grenoble", "ROSI · silver"), ((970, 210), "Teruel", "ROSI · 10 kt plan")]:
        b.append(station(x, y, name, sub, "below"))
    # US stations
    for (x, y), name, sub in [((460, 390), "Cedartown", "SolarCycle · 5 GW"), ((605, 390), "Silver Springs", "Comstock · 100 kt"), ((750, 390), "Florida", "OnePlanet · PRISM"),
                              ((900, 450), "Ohio", "First Solar · CdTe")]:
        b.append(station(x, y, name, sub, "below"))
    # terminal: new modules
    b.append(f'<rect x="1040" y="300" width="120" height="60" rx="14" fill="{ink}"/>' + t(1100, 326, "NEW", 14, "#fff", 800, "middle", 3) + t(1100, 346, "MODULES", 14, "#fff", 800, "middle", 3))
    b.append(t(1100, 240, "glass · aluminium", 11, "#5b6170", 700, "middle") + t(1100, 425, "silver · silicon", 11, "#5b6170", 700, "middle"))
    # legend
    lx, ly = 60, 560
    for i, (col, lab) in enumerate([(reuse, "Reuse line"), (rec, "Recycling line · Europe"), (us, "Recycling line · US"), ("#9aa1ad", "Back into production")]):
        b.append(f'<line x1="{lx + i * 260}" y1="{ly}" x2="{lx + i * 260 + 40}" y2="{ly}" stroke="{col}" stroke-width="10" stroke-linecap="round"/>' + t(lx + i * 260 + 52, ly + 5, lab, 13, ink, 700))
    return svg("".join(b), d, "Illustration: a transit-map style diagram with a green reuse line, an orange European recycling line and a blue US recycling line running from a decommissioning hub through stations named after recycling sites such as Münster, Magdeburg, Dresden, Grenoble, Teruel, Cedartown, Silver Springs, Florida and Ohio, looping back to new modules")


ART = {
    "germany-first-solar-wave-end-of-life-eu-recycling-rules": specimen,
    "us-solar-panel-recycling-rules-patchwork-2026": quilt,
    "how-solar-panels-are-recycled-glass-silver-silicon-2026": blueprint,
    "solar-panel-recyclers-europe-us-2026-guide": transit,
}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    os.makedirs(out, exist_ok=True)
    for name, fn in ART.items():
        with open(os.path.join(out, f"{name}.svg"), "w") as f:
            f.write(fn())
    print("ok", len(ART))
