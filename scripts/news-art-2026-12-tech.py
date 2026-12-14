#!/usr/bin/env python3
"""Covers for the December 2026 technology explainers (1200x630 SVG, rendered to JPG).
Usage: python3 scripts/news-art-2026-12-tech.py OUTDIR"""
import importlib.util, math, os, sys

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("na", os.path.join(_here, "news-art-2026-06.py"))
na = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(na)
t, poly, svg, lg, rg, W, H, SHADOW = na.t, na.poly, na.svg, na.lg, na.rg, na.W, na.H, na.SHADOW
MONO = "'JetBrains Mono', 'SFMono-Regular', Menlo, monospace"


def tm(x, y, s, size=12, fill="#fff", weight=600, anchor="start", op=1):
    return (f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" opacity="{op}">{s}</text>')


# ------------------------------------------------------------------------------------------
# A. "Periodic table" of solar cell technologies
def cells():
    d = lg("bg", [(0, "#0f1424"), (1, "#18213a")], 1, 1) + SHADOW
    b = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>']
    # faint grid
    b.append("".join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="#fff" stroke-opacity=".03"/>' for x in range(0, W, 30)))
    b.append("".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#fff" stroke-opacity=".03"/>' for y in range(0, H, 30)))
    b.append(t(60, 70, "THE CELL TABLE · 2026", 14, "#ffd65c", 800, ls=3))
    b.append(t(60, 112, "What is inside a solar panel today", 34, "#fff", 800))
    # tiles: (symbol, name, efficiency, status, colour, cross-section kind)
    tiles = [("Pe", "PERC", "21.7", "fading", "#6b7488", "perc"),
             ("Tc", "TOPCon", "23.5", "mainstream", "#ffb627", "topcon"),
             ("Hj", "Heterojunction", "23.5", "niche", "#5ec8c0", "hjt"),
             ("Tb", "TOPCon back contact", "24.1", "rising", "#ff6b5a", "bc"),
             ("Hb", "HJT back contact", "—", "rising", "#e0609c", "bc"),
             ("Ta", "Perovskite tandem", "&gt;27", "after 2027", "#9c7bff", "tandem")]
    x0, y0, tw, th, gap = 60, 160, 168, 220, 18
    for i, (sym, name, eff, status, col, kind) in enumerate(tiles):
        x = x0 + i * (tw + gap)
        y = y0 + (0 if i != 1 else -12)
        big = i == 1
        b.append(f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{tw}" height="{th + (24 if big else 0)}" rx="10" fill="{col}" fill-opacity="{.95 if big else .14}" stroke="{col}" stroke-width="2"/></g>')
        fg = "#1a1306" if big else "#fff"
        b.append(tm(x + 14, y + 26, f"{i + 1:02d}", 13, fg if big else col, 700))
        b.append(tm(x + tw - 14, y + 26, eff + ("%" if eff[0].isdigit() or eff.startswith("&gt;") else ""), 13, fg, 700, "end"))
        b.append(t(x + 14, y + 92, sym, 58, fg, 800, ls=-.02))
        b.append(t(x + 14, y + 122, name, 13, fg, 700))
        b.append(t(x + 14, y + 142, status.upper(), 10, fg if big else col, 800, ls=2, op=.85))
        # cross-section sketch
        cy = y + 162
        cx = x + 14
        w = tw - 28
        wafer = "#2a3d6e" if kind != "perc" else "#3b3f52"
        s = []
        if kind == "tandem":
            s.append(f'<rect x="{cx}" y="{cy}" width="{w}" height="10" fill="#c58bff"/>')
            s.append(f'<rect x="{cx}" y="{cy + 12}" width="{w}" height="20" fill="{wafer}"/>')
        else:
            s.append(f'<rect x="{cx}" y="{cy}" width="{w}" height="28" fill="{wafer}"/>')
        if kind == "hjt":
            s.append(f'<rect x="{cx}" y="{cy - 4}" width="{w}" height="4" fill="#5ec8c0"/><rect x="{cx}" y="{cy + 28}" width="{w}" height="4" fill="#5ec8c0"/>')
        if kind == "topcon":
            s.append(f'<rect x="{cx}" y="{cy + 22}" width="{w}" height="2" fill="#fff"/><rect x="{cx}" y="{cy + 24}" width="{w}" height="5" fill="#8a5a00"/>')
        if kind in ("bc",):
            for k in range(7):
                s.append(f'<rect x="{cx + 4 + k * w / 7:.0f}" y="{cy + 30}" width="{w / 7 - 8:.0f}" height="6" fill="{"#d9dde3" if k % 2 else "#e8b04a"}"/>')
        else:
            for k in range(6):
                s.append(f'<rect x="{cx + 8 + k * w / 6:.0f}" y="{cy - 7}" width="4" height="7" fill="#e8ecf2"/>')
            s.append(f'<rect x="{cx}" y="{cy + (34 if kind != "tandem" else 34)}" width="{w}" height="3" fill="#c9ced6"/>')
        b.append("".join(s))
    chips = ["n-type wafers ~82% of 2025 market", "PERC down to ~14%", "~706 GW shipped in 2025"]
    x = 60
    for c in chips:
        w = 16 + len(c) * 7.4
        b.append(f'<rect x="{x}" y="425" width="{w:.0f}" height="32" rx="16" fill="none" stroke="#9aa6c0" stroke-opacity=".5"/>' + t(x + w / 2, 446, c, 13, "#dfe5f2", 600, "middle"))
        x += w + 14
    # market bar
    by = 520
    b.append(t(60, by - 12, "CELL TECHNOLOGY MARKET SHARE · ITRPV OUTLOOK FOR 2036", 11, "#9aa6c0", 800, ls=2.4))
    segs = [(50, "#ffb627", "TOPCon ~50%"), (28, "#ff6b5a", "Back contact ≤28%"), (17, "#9c7bff", "Tandem &gt;17%"), (5, "#5ec8c0", "Other")]
    x = 60
    for p, c, lab in segs:
        w = 1080 * p / 100
        b.append(f'<rect x="{x:.0f}" y="{by}" width="{w - 3:.0f}" height="26" fill="{c}"/>')
        if lab:
            b.append(t(x + 10, by + 18, lab, 12, "#140f05", 800))
        x += w
    b.append(t(60, 590, "Module efficiencies: ITRPV 17th edition (2026). Illustration: solarwo.news", 11, "#9aa6c0", 500, op=.7))
    alt = "Periodic-table style grid of solar cell technologies with efficiencies"
    return svg("".join(b), d, alt)


# ------------------------------------------------------------------------------------------
# B. Long-exposure "sundial" of a bifacial tracker row through the day
def trackers():
    d = (lg("sky", [(0, "#1b2a4a"), (0.45, "#e98a5a"), (0.62, "#f9c98a"), (1, "#f9c98a")]) +
         lg("gr", [(0, "#efe6d2"), (1, "#c9b99a")]) + lg("mod", [(0, "#2b4a8a"), (1, "#16285a")], 1, 1) +
         rg("sun", [(0, "#fffbe6"), (0.35, "#ffe08a", .9), (1, "#ffd06a", 0)]) + SHADOW)
    b = [f'<rect width="{W}" height="{H}" fill="url(#sky)"/>']
    # sun arc
    cx, cy, R = 600, 470, 400
    b.append(f'<path d="M{cx - R} {cy} A{R} {R * 0.82:.0f} 0 0 1 {cx + R} {cy}" fill="none" stroke="#fff" stroke-opacity=".35" stroke-dasharray="3 9" stroke-width="2"/>')
    hours = [6, 8, 10, 12, 14, 16, 18]
    for k, hr in enumerate(hours):
        a = math.pi * (1 - k / (len(hours) - 1))
        sx, sy = cx + R * math.cos(a), cy - R * 0.82 * math.sin(a)
        r_ = 16 if hr == 12 else 11
        b.append(f'<circle cx="{sx:.0f}" cy="{sy:.0f}" r="{r_ * 3}" fill="url(#sun)" opacity=".7"/><circle cx="{sx:.0f}" cy="{sy:.0f}" r="{r_}" fill="#fffbe6"/>')
        b.append(t(sx, sy - r_ - 10, f"{hr:02d}:00", 12, "#fff", 700, "middle", op=.85))
    # ground (pale, high albedo)
    b.append(f'<rect y="{cy}" width="{W}" height="{H - cy}" fill="url(#gr)"/>')
    b.append("".join(f'<circle cx="{(i * 97) % 1200}" cy="{cy + 20 + (i * 37) % 130}" r="{1.5 + (i % 3)}" fill="#fff" opacity=".6"/>' for i in range(70)))
    # tracker: multiple exposures rotating -55..+55
    px, py = cx, cy - 120
    b.append(f'<rect x="{px - 6}" y="{py}" width="12" height="120" fill="#59606c"/><rect x="{px - 30}" y="{cy - 4}" width="60" height="8" fill="#59606c"/>')
    angles = [-55, -38, -20, 0, 20, 38, 55]
    for k, ang in enumerate(angles):
        op = .22 if ang != 0 else 1
        hw = 135
        b.append(f'<g transform="rotate({ang} {px} {py})" opacity="{op}">'
                 f'<rect x="{px - hw}" y="{py - 9}" width="{hw * 2}" height="12" rx="2" fill="url(#mod)" stroke="#dfe6ef" stroke-width="1.5"/>'
                 + "".join(f'<line x1="{px - hw + j * hw / 6:.0f}" y1="{py - 9}" x2="{px - hw + j * hw / 6:.0f}" y2="{py + 3}" stroke="#fff" stroke-opacity=".35"/>' for j in range(1, 12))
                 + f'<rect x="{px - hw}" y="{py + 3}" width="{hw * 2}" height="3" fill="#9fd0ff" opacity=".8"/></g>')
    b.append(f'<circle cx="{px}" cy="{py}" r="9" fill="#2c313a" stroke="#dfe6ef" stroke-width="2"/>')
    # albedo rays: from sun (noon) down to ground, then back up to the rear of the panel
    for k, gx in enumerate([380, 470, 730, 820]):
        b.append(f'<line x1="{cx}" y1="{cy - R * 0.82 + 18:.0f}" x2="{gx}" y2="{cy + 40}" stroke="#ffe08a" stroke-width="2" opacity=".45"/>')
        tx = px - 120 + k * 80
        b.append(f'<line x1="{gx}" y1="{cy + 40}" x2="{tx}" y2="{py + 8}" stroke="#7fc8ff" stroke-width="2.5" stroke-dasharray="7 6" opacity=".9"/>'
                 f'<circle cx="{gx}" cy="{cy + 40}" r="4" fill="#7fc8ff"/>')
    b.append(t(cx, cy + 96, "REAR SIDE CATCHES LIGHT REFLECTED FROM THE GROUND", 12, "#365a85", 800, "middle", ls=2))
    # background rows (perspective) for context
    for i in range(1, 6):
        y = cy + 8 + i * 0
    # stats
    b.append(f'<g filter="url(#sh)"><rect x="40" y="520" width="230" height="78" rx="10" fill="#122046" opacity=".92"/></g>'
             + t(58, 556, "+15–25%", 28, "#ffd65c", 800) + t(58, 582, "TRACKING VS FIXED TILT", 10, "#fff", 800, ls=1.6, op=.8))
    b.append(f'<g filter="url(#sh)"><rect x="930" y="520" width="230" height="78" rx="10" fill="#122046" opacity=".92"/></g>'
             + t(948, 556, "+4–15%", 28, "#7fc8ff", 800) + t(948, 582, "BIFACIAL GAIN ON TOP", 10, "#fff", 800, ls=1.6, op=.8))
    b.append(t(60, 62, "ONE ROW, ONE DAY", 14, "#ffd65c", 800, ls=3) + t(60, 100, "Bifacial on a single-axis tracker", 30, "#fff", 800))
    b.append(t(1140, 62, "Gains: NREL. Illustration: solarwo.news", 11, "#fff", 500, "end", op=.7))
    return svg("".join(b), d, "Multiple exposure of a bifacial solar tracker row rotating through the day")


ART = {"topcon-heterojunction-back-contact-solar-cells-explained-2026": cells,
       "bifacial-modules-single-axis-trackers-utility-solar-explained-2026": trackers}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/techsvg"
    os.makedirs(out, exist_ok=True)
    for k, f in ART.items():
        open(os.path.join(out, k + ".svg"), "w").write(f())
        print("wrote", k)
