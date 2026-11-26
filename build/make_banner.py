"""README banner: an animated SVG (SMIL, so it plays inside GitHub's README). Writes assets/banner.svg.

Three scenes, each a real result from testing (held-back Commons photos, scores as the page shows them):
the photo is scanned, a crop box closes on the aircraft, the photo becomes numbers, and the shortlist fills in.
The silhouettes are simple drawings, not traces of any photo.   python3 build/make_banner.py"""
import os, random

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
W, H, CYCLE, SCENE = 1200, 380, 21.0, 7.0
AMBER, INK, MUTED, BG, PANEL, RED, GREEN = "#ffb547", "#e8eef3", "#8a99a6", "#0a0d12", "#111821", "#ff6b5b", "#7ee2a8"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
SANS = "Segoe UI,Helvetica,Arial,sans-serif"

# Real results from build/evaluate.py's scoring for three held-back test photos (relative bar = (score - min) / (max - min)).
SCENES = [
    {"label": "TEST PHOTO 1 · F-22", "shape": "fighter", "right": "F-22",
     "top": [("F-22", 1.0), ("J-20", .885), ("Su-57", .808), ("F-15", .791), ("F-35", .789)],
     "verdict": ("RIGHT TYPE FIRST", GREEN)},
    {"label": "TEST PHOTO 2 · An-12", "shape": "transport", "right": "An-12",
     "top": [("An-12", 1.0), ("An-26", .912), ("C-130", .806), ("Il-76", .757), ("Tu-95", .739)],
     "verdict": ("RIGHT TYPE FIRST", GREEN)},
    {"label": "TEST PHOTO 3 · Mi-24", "shape": "helicopter", "right": "Mi-24",
     "top": [("Mi-28", 1.0), ("Mi-24", .978), ("AH-1", .946), ("Tiger", .935), ("NH90", .934)],
     "verdict": ("CLOSE CALL · RIGHT TYPE 2ND", RED)},
]

def kt(*pairs):
    """Animation over one CYCLE: pairs of (time in s, value) -> values/keyTimes attributes."""
    ts = [t / CYCLE for t, _ in pairs]
    return f'values="{";".join(str(v) for _, v in pairs)}" keyTimes="{";".join(f"{t:.4f}" for t in ts)}"'

def anim(attr, *pairs):
    return f'<animate attributeName="{attr}" {kt(*pairs)} dur="{CYCLE}s" repeatCount="indefinite"/>'

def scene_window(i, fade=.35):
    s, e = i * SCENE, (i + 1) * SCENE
    pts = [(0, 0)] if s > 0 else []
    pts += [(s, 0), (s + fade, 1), (e - fade, 1), (e, 0)]
    if e < CYCLE: pts.append((CYCLE, 0))
    if pts[0][0] != 0: pts.insert(0, (0, 0))
    return anim("opacity", *pts)

# ---- simple top-view silhouettes, centred on (0, 0), about 240 px across
def mirror(half):
    return " ".join(f"{x},{y}" for x, y in half + [(-x, y) for x, y in reversed(half)])

SHAPES = {
    "fighter": (f'<polygon points="{mirror([(0, -118), (9, -86), (14, -40), (98, 18), (98, 34), (30, 40), (62, 84), (62, 98), (20, 94), (13, 110)])}"/>'
                '<path d="M14 52 L30 88 M-14 52 L-30 88" fill="none" stroke-width="2"/>', (-100, -120, 200, 232)),
    "transport": ('<rect x="-17" y="-112" width="34" height="210" rx="17"/>'
                  '<polygon points="-128,-22 128,-22 122,-4 -122,-4"/>'
                  + "".join(f'<rect x="{x - 7}" y="-40" width="14" height="30" rx="5"/>' for x in (-88, -48, 48, 88))
                  + '<polygon points="-52,84 52,84 48,98 -48,98"/>', (-130, -114, 260, 214)),
    "helicopter": ('<ellipse cx="0" cy="-6" rx="17" ry="54"/><rect x="-4" y="40" width="8" height="78"/>'
                   '<polygon points="-46,-10 46,-10 44,4 -44,4"/><rect x="-14" y="108" width="28" height="6" rx="3"/>'
                   '<g class="rotor"><line x1="-112" y1="-6" x2="112" y2="-6" stroke-width="5"/><line x1="0" y1="-118" x2="0" y2="106" stroke-width="5"/>'
                   '<animateTransform attributeName="transform" type="rotate" from="0 0 -6" to="360 0 -6" dur="0.9s" repeatCount="indefinite"/></g>'
                   '<circle cx="0" cy="-6" r="112" fill="none" stroke-dasharray="3 7" stroke-width="1.5" opacity=".5"/>', (-114, -120, 228, 238)),
}

random.seed(7)
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
       f'aria-label="aircraft-shortlist by OSINT JOURNO: a photo of a military aircraft becomes a shortlist of candidate types to compare. '
       f'Three real test results: F-22 ranked first; An-12 ranked first; Mi-24 ranked second behind the Mi-28, flagged as a close call.">',
       "<title>aircraft-shortlist: a shortlist of candidate military aircraft types from a photo, not an identification</title>",
       "<defs>",
       f'<clipPath id="card"><rect width="{W}" height="{H}" rx="18"/></clipPath>',
       '<clipPath id="view"><rect x="40" y="62" width="380" height="250" rx="6"/></clipPath>',
       '<pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#1b2530"/></pattern>',
       f'<linearGradient id="scan" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{AMBER}" stop-opacity="0"/>'
       f'<stop offset="1" stop-color="{AMBER}" stop-opacity=".55"/></linearGradient>',
       f'<linearGradient id="bar" x1="0" x2="1"><stop offset="0" stop-color="{AMBER}" stop-opacity=".55"/><stop offset="1" stop-color="{AMBER}"/></linearGradient>',
       "</defs>",
       f'<g clip-path="url(#card)"><rect width="{W}" height="{H}" fill="{BG}"/><rect width="{W}" height="{H}" fill="url(#dots)"/>']

# header line
out.append(f'<text x="40" y="40" font-family="{MONO}" font-size="14" letter-spacing="2" fill="{AMBER}">OSINT JOURNO · AIRCRAFT-SHORTLIST</text>')
out.append(f'<text x="{W - 40}" y="40" text-anchor="end" font-family="{MONO}" font-size="13" letter-spacing="1" fill="{MUTED}">'
           f'59 TYPES · RUNS IN YOUR BROWSER · PHOTO NEVER UPLOADED</text>')

# viewfinder frame (constant)
out.append(f'<rect x="40" y="62" width="380" height="250" rx="6" fill="{PANEL}"/>')
for (x, y, dx, dy) in [(40, 62, 1, 1), (420, 62, -1, 1), (40, 312, 1, -1), (420, 312, -1, -1)]:
    out.append(f'<path d="M{x} {y + 22 * dy} V{y} H{x + 22 * dx}" fill="none" stroke="{AMBER}" stroke-width="3"/>')
out.append(f'<text x="40" y="334" font-family="{MONO}" font-size="12" fill="{MUTED}">YOUR PHOTO</text>')

# the "numbers" grid (constant, flickers)
gx, gy, cols, rows, cell = 462, 70, 9, 15, 15
for r in range(rows):
    for c in range(cols):
        lo, hi = random.uniform(.05, .3), random.uniform(.5, 1)
        d = random.uniform(.8, 2.6)
        out.append(f'<rect x="{gx + c * cell}" y="{gy + r * cell}" width="11" height="11" rx="2" fill="{AMBER}" opacity="{lo:.2f}">'
                   f'<animate attributeName="opacity" values="{lo:.2f};{hi:.2f};{lo:.2f}" dur="{d:.2f}s" begin="{random.uniform(0, 2):.2f}s" repeatCount="indefinite"/></rect>')
out.append(f'<text x="{gx}" y="334" font-family="{MONO}" font-size="12" fill="{MUTED}">768 NUMBERS</text>')
for x in (436, 606):   # arrows between the stages
    out.append(f'<path d="M{x} 187 h12 m-5 -5 l5 5 l-5 5" fill="none" stroke="{AMBER}" stroke-width="2" opacity=".8"/>')

# right panel frame
RX, RY, RW = 640, 62, 520
out.append(f'<rect x="{RX}" y="{RY}" width="{RW}" height="250" rx="6" fill="{PANEL}"/>')
out.append(f'<text x="{RX + 20}" y="{RY + 30}" font-family="{SANS}" font-size="19" font-weight="700" fill="{INK}">Candidates to compare</text>')

for i, sc in enumerate(SCENES):
    s = i * SCENE
    g = [f'<g opacity="0">{scene_window(i)}']
    # photo area: silhouette, scan line, crop box
    inner, (bx, by, bw, bh) = SHAPES[sc["shape"]]
    cx, cy = 230, 187
    g.append(f'<g clip-path="url(#view)"><g transform="translate({cx} {cy}) scale(.78)" fill="#c9d4de" fill-opacity=".9" stroke="#c9d4de">{inner}</g>')
    g.append(f'<rect x="40" y="62" width="380" height="36" fill="url(#scan)" opacity="0">'
             + anim("opacity", (0, 0), (s, 0), (s + .25, 1), (s + 1.7, 1), (s + 1.9, 0), (CYCLE, 0))
             + anim("y", (0, 26), (s, 26), (s + 1.8, 290), (CYCLE, 290)) + "</rect></g>")
    k = .78; tx, ty, tw, th = cx + bx * k - 10, cy + by * k - 10, bw * k + 20, bh * k + 20
    g.append(f'<rect x="48" y="70" width="364" height="234" fill="none" stroke="{AMBER}" stroke-width="2" stroke-dasharray="7 5" opacity="0">'
             + anim("opacity", (0, 0), (s, 0), (s + 1.8, 0), (s + 2.0, 1), (CYCLE, 1))
             + "".join(anim(a, (0, v0), (s + 1.9, v0), (s + 2.7, v1), (CYCLE, v1)) for a, v0, v1 in
                       (("x", 48, tx), ("y", 70, ty), ("width", 364, tw), ("height", 234, th))) + "</rect>")
    g.append(f'<text x="420" y="334" text-anchor="end" font-family="{MONO}" font-size="12" fill="{INK}">{sc["label"]}</text>')
    # shortlist rows with growing bars
    for j, (name, rel) in enumerate(sc["top"]):
        y = RY + 50 + j * 30
        right = name == sc["right"]
        col = INK if right else MUTED
        t0 = s + 2.8 + j * .18
        g.append(f'<text x="{RX + 20}" y="{y + 13}" font-family="{MONO}" font-size="15" fill="{AMBER}">{j + 1}</text>')
        g.append(f'<text x="{RX + 44}" y="{y + 13}" font-family="{SANS}" font-size="16" font-weight="{700 if right else 500}" fill="{col}">{name}</text>')
        g.append(f'<rect x="{RX + 130}" y="{y + 2}" width="330" height="12" rx="6" fill="#1c2631"/>')
        g.append(f'<rect x="{RX + 130}" y="{y + 2}" width="0" height="12" rx="6" fill="url(#bar)">'
                 + anim("width", (0, 0), (t0, 0), (t0 + .9, round(330 * rel, 1)), (CYCLE, round(330 * rel, 1))) + "</rect>")
        if right:
            g.append(f'<text x="{RX + 470}" y="{y + 13}" font-family="{MONO}" font-size="13" fill="{GREEN}" opacity="0">✓ right'
                     + anim("opacity", (0, 0), (t0 + 1.2, 0), (t0 + 1.5, 1), (CYCLE, 1)) + "</text>")
    vt, vc = sc["verdict"]
    g.append(f'<g opacity="0">{anim("opacity", (0, 0), (s + 4.2, 0), (s + 4.5, 1), (CYCLE, 1))}'
             f'<rect x="{RX + 20}" y="{RY + 214 - 18}" width="{len(vt) * 8.6 + 22}" height="26" rx="13" fill="none" stroke="{vc}" stroke-width="1.5"/>'
             f'<text x="{RX + 31}" y="{RY + 214}" font-family="{MONO}" font-size="13" letter-spacing="1" fill="{vc}">{vt}</text></g>')
    g.append("</g>")
    out += g

# footer
out.append(f'<text x="40" y="364" font-family="{SANS}" font-size="15" fill="{INK}">A shortlist to compare, not an identification. '
           f'On 530 held-back photos the right type came first 66% of the time, and in the top five 88%.</text>')
out.append("</g></svg>")
svg = "\n".join(out)
open(os.path.join(ROOT, "assets", "banner.svg"), "w", encoding="utf-8").write(svg)
print(f"assets/banner.svg {len(svg) // 1024} KB")
