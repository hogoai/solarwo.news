#!/usr/bin/env python3
"""Cover for the WindEnergy Hamburg 2026 report: a nautical chart of a harbour with the new rotors drawn to scale.
Original drawing; no logos or third-party artwork. Usage: python3 scripts/news-art-2026-12-windfair.py OUTDIR"""
import importlib.util, math, os, random, sys

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("na", os.path.join(_here, "news-art-2026-06.py"))
na = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(na)
t, poly, svg, lg, rg, W, H, SHADOW = na.t, na.poly, na.svg, na.lg, na.rg, na.W, na.H, na.SHADOW

INK = "#1d3557"


def windfair():
    d = lg("paper", [(0, "#f4ead2"), (1, "#e8d9b5")], 1, 1) + lg("water", [(0, "#bcd6dc"), (1, "#9cc3cc")], 1, 0) + SHADOW \
        + '<pattern id="hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><line x1="0" y1="0" x2="0" y2="8" stroke="#1d3557" stroke-opacity=".08" stroke-width="2"/></pattern>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#paper)"/>', f'<rect width="{W}" height="{H}" fill="url(#hatch)"/>']
    # river (Elbe-like channel) with depth contours
    river = "M-20 470 C180 430 300 520 520 470 S860 380 1220 430 L1220 560 C900 520 700 600 480 570 S160 560 -20 600Z"
    b.append(f'<g transform="translate(0 50)"><path d="{river}" fill="url(#water)" stroke="{INK}" stroke-width="2"/>')
    for k in range(1, 4):
        b.append(f'<path d="M-20 {470 + k * 30} C180 {430 + k * 30} 300 {520 + k * 22} 520 {470 + k * 28} S860 {380 + k * 40} 1220 {430 + k * 32}" '
                 f'stroke="{INK}" stroke-opacity=".25" stroke-dasharray="4 6" fill="none"/>')
    b.append('</g>')
    rr = random.Random(4)
    for _ in range(18):
        x, y = rr.uniform(40, 1160), rr.uniform(560, 600)
        b.append(t(x, y, str(rr.randint(8, 17)), 10, INK, 500, "middle", op=.45))
    # grid lines (lat/long)
    for x in range(0, W, 150):
        b.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="{INK}" stroke-opacity=".08"/>')
    for y in range(0, H, 150):
        b.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{INK}" stroke-opacity=".08"/>')
    # compass rose
    cx, cy = 1110, 90
    b.append(f'<circle cx="{cx}" cy="{cy}" r="52" fill="none" stroke="{INK}" stroke-opacity=".5"/><circle cx="{cx}" cy="{cy}" r="44" fill="none" stroke="{INK}" stroke-opacity=".3"/>')
    for k in range(8):
        a = k * math.pi / 4
        ln = 48 if k % 2 == 0 else 28
        tip = (cx + ln * math.sin(a), cy - ln * math.cos(a))
        l = (cx + 7 * math.sin(a - math.pi / 2), cy - 7 * math.cos(a - math.pi / 2))
        r = (cx + 7 * math.sin(a + math.pi / 2), cy - 7 * math.cos(a + math.pi / 2))
        b.append(poly([l, tip, (cx, cy)], INK) + poly([r, tip, (cx, cy)], "#c1121f" if k == 0 else "#f4ead2", f'stroke="{INK}" stroke-width=".8"'))
    b.append(t(cx, cy - 58, "N", 13, INK, 800, "middle"))
    # harbour cranes on the far bank
    for i, x in enumerate([70, 150, 230]):
        b.append(f'<g transform="translate({x} 505)" stroke="{INK}" stroke-width="3" fill="none"><path d="M0 0 V-90 M30 0 V-90 M-4 -90 H70 M0 -70 L30 -90 M30 -70 L0 -90"/>'
                 f'<line x1="60" y1="-90" x2="60" y2="-50" stroke-width="1.5"/><rect x="52" y="-50" width="16" height="10" fill="#e76f51" stroke="none"/></g>')
    # barge with a rotor blade on the river
    b.append(f'<g transform="translate(250 575)" filter="url(#sh)"><path d="M0 0 H230 L215 24 H14Z" fill="#6c584c" stroke="{INK}"/>'
             f'<path d="M8 -4 C70 -30 160 -26 236 -10 C160 -14 80 -12 8 -4Z" fill="#fbfbf8" stroke="{INK}" stroke-width="1.5"/></g>')
    # rotors to scale: 1 m = 0.8 px
    turbines = [("EN-175/8.0", "Envision", 175, 8.0), ("V182-7.2", "Vestas", 182, 7.2), ("N193/7.X", "Nordex", 193, 7.3), ("EN-252/16.7", "Envision · offshore", 252, 16.7)]
    base = 505
    x = 450
    sc = 0.8
    for name, maker, dia, mw in turbines:
        rad = dia / 2 * sc
        hub = base - rad - 30
        x += rad
        b.append(f'<circle cx="{x:.0f}" cy="{hub:.0f}" r="{rad:.0f}" fill="#ffffff" fill-opacity=".35" stroke="{INK}" stroke-width="1.6" stroke-dasharray="5 4"/>')
        b.append(f'<line x1="{x:.0f}" y1="{hub:.0f}" x2="{x:.0f}" y2="{base}" stroke="{INK}" stroke-width="4"/>')
        for j in range(3):
            a = math.radians(j * 120 - 90 + dia)
            bx, by = x + rad * 0.98 * math.cos(a), hub + rad * 0.98 * math.sin(a)
            nx, ny = -math.sin(a) * 5, math.cos(a) * 5
            b.append(poly([(x + nx, hub + ny), (bx, by), (x - nx, hub - ny)], "#fbfbf8", f'stroke="{INK}" stroke-width="1.2"'))
        b.append(f'<circle cx="{x:.0f}" cy="{hub:.0f}" r="6" fill="{INK}"/>')
        b.append(t(x, hub - rad - 26, name, 14, INK, 800, "middle"))
        b.append(t(x, hub - rad - 10, f"{maker} · {dia} m", 11, INK, 600, "middle", op=.75))
        x += rad + 20
    # scale bar
    b.append(f'<g transform="translate(800 600)"><rect width="80" height="8" fill="{INK}"/><rect x="80" width="80" height="8" fill="#f4ead2" stroke="{INK}"/>'
             + t(0, -6, "0", 11, INK, 700) + t(80, -6, "100 m", 11, INK, 700, "middle") + t(160, -6, "200 m", 11, INK, 700, "middle") + '</g>')
    # title cartouche
    b.append(f'<g transform="translate(50 50)"><rect width="400" height="160" fill="#f4ead2" stroke="{INK}" stroke-width="2"/>'
             f'<rect x="6" y="6" width="388" height="148" fill="none" stroke="{INK}" stroke-opacity=".5"/>'
             + t(22, 38, "WINDENERGY HAMBURG · 22–25 SEP 2026", 12, "#c1121f", 800, ls=1.5)
             + t(22, 82, "New rotors,", 32, INK, 800) + t(22, 118, "drawn to scale", 32, INK, 800)
             + t(22, 142, "1,600+ exhibitors · first storage hall", 13, INK, 600, op=.8) + '</g>')
    b.append(t(1150, 620, "Illustration: solarwo.news", 11, INK, 500, "end", op=.6))
    return svg("".join(b), d, "A nautical chart of a harbour with the rotors of four turbines launched at WindEnergy Hamburg 2026 drawn to scale")


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/windfair"
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "windenergy-hamburg-2026-bigger-rotors-chinese-turbine-makers.svg"), "w").write(windfair())
    print("wrote")
