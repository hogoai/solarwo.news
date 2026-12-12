#!/usr/bin/env python3
"""Own cover illustrations for single news articles (1200x630 SVG), used where the generated
cover in src/lib/cover.ts is not distinctive enough. Render to JPG for og:image, e.g. with Playwright.

Usage: python3 scripts/news-art.py public/images/news
"""
import math, os, sys

W, H = 1200, 630


def us_tax_credit_deadline():
    o = []
    defs = """
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#07142e"/><stop offset=".55" stop-color="#1b3266"/><stop offset=".8" stop-color="#7a3d5c"/><stop offset="1" stop-color="#f08a4b"/>
    </linearGradient>
    <linearGradient id="pv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a5fa8"/><stop offset="1" stop-color="#0d1d44"/></linearGradient>
    <linearGradient id="shade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity=".25"/><stop offset=".5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".2"/></linearGradient>
    <radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd27a" stop-opacity=".9"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient>
    """
    o.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
    o.append('<circle cx="600" cy="470" r="260" fill="url(#glow)" opacity=".55"/>')

    # small background stars
    import random
    rr = random.Random(7)
    for _ in range(70):
        x, y = rr.uniform(0, W), rr.uniform(0, 250)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr.uniform(0.6, 1.6):.1f}" fill="#fff" opacity="{rr.uniform(0.25, 0.7):.2f}"/>')

    # waving US flag (public-domain design): 13 stripes, canton with 50 stars
    fx, fy, fw, fh = 70, 60, 620, 330
    pole_x = fx - 8
    o.append(f'<rect x="{pole_x - 5}" y="{fy - 20}" width="8" height="{H}" rx="4" fill="#d9dce3"/><circle cx="{pole_x - 1}" cy="{fy - 24}" r="9" fill="#e9c46a"/>')

    def wave(x):  # vertical offset of the cloth at horizontal position x
        t = (x - fx) / fw
        return 16 * t * math.sin(t * 2 * math.pi * 1.3 + 0.4)

    sh = fh / 13
    N = 60
    for i in range(13):
        top = [(fx + fw * k / N, fy + i * sh + wave(fx + fw * k / N)) for k in range(N + 1)]
        bot = [(x, y + sh + 0.6) for (x, y) in top]
        pts = top + bot[::-1]
        col = "#c8102e" if i % 2 == 0 else "#f5f5f2"
        o.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" fill="{col}"/>')
    cw, ch = fw * 0.4, sh * 7
    top = [(fx + cw * k / 30, fy + wave(fx + cw * k / 30)) for k in range(31)]
    bot = [(x, y + ch) for (x, y) in top]
    o.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in top + bot[::-1]) + '" fill="#0a3161"/>')

    def star(cx, cy, r, fill="#fff"):
        p = []
        for k in range(10):
            a = -math.pi / 2 + k * math.pi / 5
            rad = r if k % 2 == 0 else r * 0.4
            p.append(f"{cx + rad * math.cos(a):.1f},{cy + rad * math.sin(a):.1f}")
        return f'<polygon points="{" ".join(p)}" fill="{fill}"/>'

    for row in range(9):
        n = 6 if row % 2 == 0 else 5
        for c in range(n):
            x = fx + cw * ((c * 2 + (1 if row % 2 == 0 else 2)) / 12)
            y = fy + ch * ((row + 1) / 10) + wave(x)
            o.append(star(x, y, 7.2))
    # light and shade on the cloth
    top = [(fx + fw * k / N, fy + wave(fx + fw * k / N)) for k in range(N + 1)]
    bot = [(x, y + fh) for (x, y) in top]
    o.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in top + bot[::-1]) + '" fill="url(#shade)"/>')

    # fireworks (Fourth of July)
    def burst(cx, cy, r, col, n=18):
        s = []
        for k in range(n):
            a = k * 2 * math.pi / n
            x1, y1 = cx + r * 0.35 * math.cos(a), cy + r * 0.35 * math.sin(a)
            x2, y2 = cx + r * math.cos(a), cy + r * math.sin(a)
            s.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{col}" stroke-width="3" stroke-linecap="round"/>')
            s.append(f'<circle cx="{x2 + 6 * math.cos(a):.0f}" cy="{y2 + 6 * math.sin(a):.0f}" r="2.5" fill="{col}"/>')
        return "".join(s)

    o.append(burst(800, 120, 62, "#ff5a6e"))
    o.append(burst(1120, 70, 42, "#ffffff", 14))
    o.append(burst(740, 300, 34, "#9fc3ff", 12))

    # calendar page: 4 July 2026
    o.append('<g transform="rotate(5 990 230)">')
    o.append('<rect x="870" y="120" width="250" height="240" rx="18" fill="#000" opacity=".25" transform="translate(8 10)"/>')
    o.append('<rect x="870" y="120" width="250" height="240" rx="18" fill="#fbfaf7"/>')
    o.append('<path d="M870 138 a18 18 0 0 1 18 -18 h214 a18 18 0 0 1 18 18 v46 h-250 z" fill="#c8102e"/>')
    for x in (920, 1070):
        o.append(f'<rect x="{x - 6}" y="104" width="12" height="34" rx="6" fill="#5b6475"/>')
    o.append('<text x="995" y="170" font-family="Inter, Arial, sans-serif" font-size="30" font-weight="800" fill="#fff" text-anchor="middle" letter-spacing="4">JULY</text>')
    o.append('<text x="995" y="300" font-family="Inter, Arial, sans-serif" font-size="128" font-weight="800" fill="#0a3161" text-anchor="middle">4</text>')
    o.append('<text x="995" y="340" font-family="Inter, Arial, sans-serif" font-size="20" font-weight="700" fill="#5b6475" text-anchor="middle" letter-spacing="3">2026</text>')
    o.append('</g>')
    # "deadline" stamp
    o.append('<g transform="rotate(-12 1080 365)"><rect x="985" y="340" width="190" height="48" rx="8" fill="none" stroke="#c8102e" stroke-width="4"/>'
             '<text x="1080" y="372" font-family="Inter, Arial, sans-serif" font-size="19" font-weight="800" fill="#c8102e" text-anchor="middle" letter-spacing="2">DEADLINE</text></g>')

    # foreground: utility-scale solar rows in perspective
    o.append(f'<rect y="430" width="{W}" height="{H - 430}" fill="#1a1426"/>')
    rows = [(440, 18, 0.55), (470, 24, 0.7), (510, 32, 0.85), (562, 44, 1.0)]
    for (y, h, s) in rows:
        pw, gap = 70 * s, 6 * s
        x = -20 - (y % 37)
        while x < W:
            pts = [(x, y + h), (x + pw, y + h), (x + pw + 10 * s, y), (x + 10 * s, y)]
            o.append('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + '" fill="url(#pv)" stroke="#8fb0ff" stroke-opacity=".5" stroke-width="1"/>')
            for k in (1, 2):
                xa = x + pw * k / 3
                o.append(f'<line x1="{xa + 10 * s:.1f}" y1="{y}" x2="{xa:.1f}" y2="{y + h}" stroke="#8fb0ff" stroke-opacity=".35" stroke-width="1"/>')
            o.append(f'<line x1="{x + pw / 2:.1f}" y1="{y + h}" x2="{x + pw / 2:.1f}" y2="{y + h + 10 * s:.1f}" stroke="#6b7280" stroke-width="{2 * s:.1f}"/>')
            x += pw + gap
        o.append(f'<line x1="0" y1="{y + 0.5:.1f}" x2="{W}" y2="{y + 0.5:.1f}" stroke="#ffb36b" stroke-opacity=".35" stroke-width="1"/>')

    # headline figure
    o.append('<rect x="60" y="520" width="560" height="84" rx="16" fill="#07142e" fill-opacity=".82" stroke="#ffffff" stroke-opacity=".2"/>')
    o.append('<text x="84" y="566" font-family="Inter, Arial, sans-serif" font-size="38" font-weight="800" fill="#fff">216–240 GW</text>')
    o.append('<text x="350" y="556" font-family="Inter, Arial, sans-serif" font-size="15" font-weight="700" fill="#ffd27a" letter-spacing="1.5">OF US SOLAR</text>')
    o.append('<text x="350" y="578" font-family="Inter, Arial, sans-serif" font-size="15" font-weight="700" fill="#ffd27a" letter-spacing="1.5">SAFE-HARBOURED IN TIME</text>')
    o.append('<text x="84" y="592" font-family="Inter, Arial, sans-serif" font-size="12" font-weight="500" fill="#c9d3e8" letter-spacing=".5">Wood Mackenzie estimate</text>')

    alt = "Illustration: a waving US flag at dusk with Fourth of July fireworks, a calendar page for 4 July 2026 stamped 'deadline', and rows of solar panels"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{alt}">'
            f'<title>{alt}</title><defs>{defs}</defs>{"".join(o)}</svg>')


ART = {"us-solar-july-4-tax-credit-deadline-passes": us_tax_credit_deadline}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    os.makedirs(out, exist_ok=True)
    for name, fn in ART.items():
        with open(os.path.join(out, f"{name}.svg"), "w") as f:
            f.write(fn())
    print("ok", len(ART))
