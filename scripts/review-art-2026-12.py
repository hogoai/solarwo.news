#!/usr/bin/env python3
"""Own cover illustration for the first review (December 2026).
Style: engineering notebook on graph paper with a hand-inked loss-flow (Sankey) diagram.
The four loss figures are single published values for one system (HTW Berlin / aquu,
Stromspeicher-Inspektion 2026, system C1); the drawing is our own.

Usage: python3 scripts/review-art-2026-12.py public/images/news
"""
import importlib.util, math, os, sys

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("june_art", os.path.join(_here, "news-art-2026-06.py"))
_m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_m)
W, H, t, P, poly, svg, lg, rg, SHADOW = _m.W, _m.H, _m.t, _m.P, _m.poly, _m.svg, _m.lg, _m.rg, _m.SHADOW
MONO = "'DejaVu Sans Mono', 'Courier New', monospace"


def sankey():
    paper, ink, grid, accent, loss = "#f3efe3", "#1f2a44", "#c9d6e8", "#e0a526", "#c8553d"
    d = (f'<pattern id="g1" width="12" height="12" patternUnits="userSpaceOnUse"><path d="M12 0H0V12" fill="none" stroke="{grid}" stroke-width=".6"/></pattern>'
         f'<pattern id="g2" width="60" height="60" patternUnits="userSpaceOnUse"><path d="M60 0H0V60" fill="none" stroke="{grid}" stroke-width="1.3"/></pattern>'
         + lg("band", [(0, accent), (1, "#d18b17")], x2=1, y2=0)
         + lg("mod", [(0, "#e9edf3"), (1, "#c3cbd8")], x2=1, y2=0)
         + SHADOW)
    b = [f'<rect width="{W}" height="{H}" fill="{paper}"/><rect width="{W}" height="{H}" fill="url(#g1)"/><rect width="{W}" height="{H}" fill="url(#g2)"/>']
    # notebook margin line and punch holes
    b.append(f'<line x1="64" y1="0" x2="64" y2="{H}" stroke="{loss}" stroke-opacity=".55" stroke-width="2"/>')
    for y in (110, 315, 520):
        b.append(f'<circle cx="30" cy="{y}" r="11" fill="#d9d3c3" stroke="#b9b2a0"/>')

    # header
    b.append(t(96, 66, "LOSS FLOW · HOME BATTERY, 5 kW CLASS", 22, ink, 800, ls=2))
    b.append(t(96, 92, "Share of a loss-free system's benefit that is kept (System Performance Index)", 14, ink, 500, op=.75))

    # main band geometry
    s = 3.1                       # px per percentage point
    x0, top = 120, 150
    total = 100 * s
    # source block: sun + PV
    b.append(f'<circle cx="{x0 + 10}" cy="{top - 18}" r="0" fill="none"/>')
    b.append(f'<rect x="{x0}" y="{top}" width="70" height="{total:.0f}" fill="url(#band)" stroke="{ink}" stroke-width="2"/>')
    b.append(t(x0 + 35, top + total / 2 - 6, "100", 26, ink, 800, "middle"))
    b.append(t(x0 + 35, top + total / 2 + 18, "IDEAL", 12, ink, 800, "middle", 2))
    # losses peel off the lower edge at successive x positions
    losses = [("Conversion", 5.0, 330), ("Standby", 1.2, 520), ("Sizing", 0.6, 640), ("Control", 0.5, 740)]
    y_bot = top + total
    xs = x0 + 70
    cur_bot = y_bot
    segs = []
    for name, v, xl in losses:
        w = v * s
        segs.append((xl, cur_bot, w, name, v))
        cur_bot -= w
    # draw main band as a polygon that narrows at each loss point
    pts_top = [(xs, top), (960, top)]
    pts_bot = [(960, cur_bot)]
    for xl, cb, w, *_ in reversed(segs):
        pts_bot += [(xl + 40, cb - w), (xl, cb)]
    pts_bot += [(xs, y_bot)]
    b.append(poly(pts_top + pts_bot, "url(#band)", f'stroke="{ink}" stroke-width="2" stroke-linejoin="round" opacity=".92"'))
    # hatch inside band (ink texture)
    for k in range(0, 860, 18):
        b.append(f'<line x1="{xs + k}" y1="{top + 4}" x2="{xs + k + 40}" y2="{top + 44}" stroke="#fff" stroke-opacity=".18" stroke-width="2"/>')
    # loss streams curling down
    lab_y = [560, 560, 560, 560]
    for i, (xl, cb, w, name, v) in enumerate(segs):
        yb = cb - w / 2
        x_end = xl + 70
        y_end = 520
        path = f'M{xl} {yb:.1f} C {xl + 30} {yb:.1f}, {x_end} {yb + 10:.1f}, {x_end} {y_end}'
        b.append(f'<path d="{path}" fill="none" stroke="{loss}" stroke-width="{max(w, 1.6):.1f}" stroke-linecap="butt"/>')
        b.append(f'<path d="M{x_end - 7} {y_end - 4} L{x_end} {y_end + 8} L{x_end + 7} {y_end - 4}" fill="none" stroke="{loss}" stroke-width="2.5"/>')
        b.append(t(x_end, y_end + 34, f"−{v:.1f}%".replace("−", "&#8722;"), 20, loss, 800, "middle"))
        b.append(t(x_end, y_end + 54, name.upper(), 12, ink, 700, "middle", 1.5))

    # battery stack (two generic modules) sitting on the band
    bx, by = 840, 220
    for k in range(2):
        yy = by + k * 70
        b.append(f'<rect x="{bx}" y="{yy}" width="96" height="64" rx="6" fill="url(#mod)" stroke="{ink}" stroke-width="2.5" filter="url(#sh)"/>')
        b.append(f'<line x1="{bx + 12}" y1="{yy + 32}" x2="{bx + 84}" y2="{yy + 32}" stroke="{ink}" stroke-opacity=".35" stroke-width="2"/>')
        b.append(t(bx + 48, yy + 24, f"3.28 kWh", 12, ink, 700, "middle"))
    b.append(f'<rect x="{bx - 4}" y="{by + 140}" width="104" height="12" rx="3" fill="{ink}"/>')
    b.append(t(bx + 48, by - 12, "2 × MODULE", 12, ink, 800, "middle", 1.5))

    # result block
    rx = 960
    b.append(f'<rect x="{rx}" y="{top}" width="150" height="{cur_bot - top:.0f}" fill="{ink}" stroke="{ink}" stroke-width="2"/>')
    b.append(t(rx + 75, top + (cur_bot - top) / 2 - 8, "92.8%", 38, "#fff", 800, "middle"))
    b.append(t(rx + 75, top + (cur_bot - top) / 2 + 20, "SPI · CLASS A", 13, accent, 800, "middle", 2))
    # stamp
    b.append(f'<g transform="rotate(-8 1030 520)"><rect x="955" y="490" width="150" height="58" rx="6" fill="none" stroke="{loss}" stroke-width="3.5"/>'
             f'<rect x="961" y="496" width="138" height="46" rx="4" fill="none" stroke="{loss}" stroke-width="1.5"/>')
    b.append(t(1030, 526, "DESK REVIEW", 17, loss, 800, "middle", 2.5) + '</g>')
    # footer credit
    b.append(t(96, 612, "Data: HTW Berlin / aquu, Stromspeicher-Inspektion 2026 (system C1) · Drawing: solarwo.news", 13, ink, 600, op=.7))
    return svg("".join(b), d, "Illustration: a hand-drawn loss-flow diagram on graph paper. A band representing 100 percent narrows as four small losses curl away for conversion, standby, sizing and control, ending at 92.8 percent, next to a stack of two generic battery modules and a stamp reading desk review")


ART = {"sma-home-storage-6-5-sunny-boy-smart-energy-review": sankey}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    os.makedirs(out, exist_ok=True)
    for name, fn in ART.items():
        with open(os.path.join(out, f"{name}.svg"), "w") as f:
            f.write(fn())
    print("ok", len(ART))
