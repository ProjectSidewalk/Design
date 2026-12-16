"""Round 3 of the seasonal concept board: riffs on the round-1 picks.

Builds index3.html from template3.html and, with --write, standalone SVGs in ../round3/.
Usage: python3 gen3.py [--write [--force]] [--sheet out.html]

ORIENTATION: the rider faces RIGHT (feet right, big wheel behind on the left), so in the head's
local frame "back" is -x. Every hat tip, tassel and trailing part goes toward -x.

Hats are drawn in the head's local frame: origin at the head centre (949.36, 135.23), scale 1.3,
so the head is a circle of radius ~66 and its top is at y = -66. Each hat comes in two sizes:
regular, and "small" (the same art scaled up about the forehead with fine detail dropped), meant
for renderings under ~48 px such as the 28 px navbar logo.
"""
import json, math, re, sys, pathlib

SRC = pathlib.Path('/Users/jonfroehlich/Git/SidewalkDesign/Animation/RotatingWheel/v4/ProjectSidewalkLogo_NoText_WheelchairCircleCentered.svg')
OUT = pathlib.Path('/Users/jonfroehlich/Git/SidewalkDesign/Seasonal/round3')
HERE = pathlib.Path(__file__).parent
VB_PAD = '-80 -250 1456 1456'   # standalone files: padded so hats are not clipped
VB = '0 0 1296 1296'            # on the page: the logo's own box, decorations overflow it
NAVY, MINT, SAND, CORAL = '#2d2a3f', '#78c8aa', '#fad68a', '#ea734d'
PINK, BLUE, ORANGE, GOLD, TEAL, GREEN, LILAC = '#E679B6', '#78B0EA', '#F68D3E', '#FABF1C', '#63C0AB', '#90C31F', '#BE87D8'
CX = CY = 648
HX, HY = 949.36, 135.23
FUR = 'fill="#fff" stroke="#c5cedd" stroke-width="6"'
RED, RED_D = '#d62f2f', '#b32222'
PUR, PUR_L, PUR_D = '#5b3a8c', '#6c479f', '#432a6b'
SMALL_SCALE = 1.6   # how much bigger the small-size hat is drawn
SMALL_ANCHOR = -40  # local y the small hat scales about (the forehead)

txt = SRC.read_text().split('id="Old"')[0]
ds = re.findall(r'<path[^>]*?\sd="([^"]+)"', txt)
assert len(ds) == 7, len(ds)
S1, S2, S3, BODY, HEADP, W1, W2 = ds


def sway(px, py, inner, cls='sway'):
    """Wraps `inner` so CSS can rotate it about (px, py) without relying on transform-origin."""
    return f'<g transform="translate({px} {py})"><g class="{cls}"><g transform="translate({-px} {-py})">{inner}</g></g></g>'


def trim(y=-46, w=78, sw=40, bow=48):
    """Fur band across the forehead: a white arc with a thin grey edge so it survives a white navbar."""
    d = f'M{-w},{y} Q0,{y - bow} {w},{y}'
    return (f'<path fill="none" stroke="#c5cedd" stroke-width="{sw + 12}" stroke-linecap="round" d="{d}"/>'
            f'<path fill="none" stroke="#fff" stroke-width="{sw}" stroke-linecap="round" d="{d}"/>')


def pom(x, y, r=30):
    return f'<circle cx="{x}" cy="{y}" r="{r}" {FUR}/>'


def star5(x, y, r, c, rot=-90):
    pts = []
    for i in range(10):
        a = math.radians(rot + i * 36); rr = r if i % 2 == 0 else r * .45
        pts.append(f'{x + rr * math.cos(a):.1f},{y + rr * math.sin(a):.1f}')
    return f'<polygon fill="{c}" points="{" ".join(pts)}"/>'


# ---------------------------------------------------------------- Santa hats
def santa_classic(small):
    tail = (f'<path fill="{RED}" d="M-12,-190 C-72,-198 -132,-170 -160,-112 L-130,-98 C-114,-128 -94,-142 -60,-140 Z"/>'
            + sway(-146, -104, pom(-148, -100, 31), 'sway2'))
    return -14, (f'<path fill="{RED}" d="M78,-46 C76,-128 40,-190 -16,-190 C-58,-190 -86,-152 -82,-46 Z"/>'
                 + ('' if small else f'<path fill="{RED_D}" opacity=".5" d="M-66,-142 C-80,-110 -84,-76 -82,-46 L-56,-50 C-60,-86 -56,-116 -44,-146 Z"/>')
                 + sway(-40, -162, f'<circle cx="-40" cy="-162" r="25" fill="{RED}"/>' + tail) + trim())


def santa_tall(small):
    tail = (f'<path fill="{RED}" d="M22,-236 C-40,-300 -150,-262 -160,-150 L-164,-52 L-134,-52 L-130,-150 C-124,-205 -84,-222 -44,-196 Z"/>'
            + sway(-149, -60, pom(-149, -38, 31), 'sway2'))
    return -14, (f'<path fill="{RED}" d="M78,-46 C78,-140 64,-205 22,-240 C-30,-262 -78,-215 -82,-46 Z"/>'
                 + sway(-20, -222, f'<circle cx="-18" cy="-222" r="30" fill="{RED}"/>' + tail) + trim())


def santa_cap(small):
    ribs = '' if small else f'<path fill="none" stroke="{RED_D}" stroke-width="8" stroke-linecap="round" opacity=".55" d="M-40,-142 Q-50,-110 -50,-84 M2,-152 Q0,-120 0,-92 M44,-140 Q52,-110 52,-84"/>'
    return -14, (f'<path fill="{RED}" d="M80,-46 C80,-118 48,-158 -4,-158 C-56,-158 -84,-118 -84,-46 Z"/>' + ribs
                 + sway(-20, -150, pom(-34, -170, 30)) + trim(sw=50, y=-44))


def santa_jaunty(small):
    tip = (f'<path fill="{RED}" d="M-104,-168 C-84,-216 -52,-250 -8,-272 L8,-246 C-22,-230 -40,-206 -52,-166 Z"/>'
           + sway(-2, -262, pom(6, -268, 29), 'sway2'))
    return -14, (f'<path fill="{RED}" d="M78,-46 C74,-118 30,-160 -52,-190 L-104,-168 C-88,-130 -84,-90 -82,-46 Z"/>'
                 + ('' if small else f'<path fill="{RED_D}" opacity=".5" d="M-104,-168 L-52,-190 L-40,-172 L-90,-146 Z"/>')
                 + sway(-78, -176, f'<circle cx="-78" cy="-176" r="27" fill="{RED}"/>' + tip) + trim())


def santa_fluffy(small):
    y, w, bow = -46, 80, 48
    puffs = []
    for i in range(7):
        t = i / 6
        x = (1 - t) ** 2 * -w + (1 - t) ** 2 * 0 + t * t * w + 0  # quadratic x (control x = 0)
        yy = (1 - t) ** 2 * y + 2 * (1 - t) * t * (y - bow) + t * t * y
        puffs.append((x, yy))
    fur = ''.join(f'<circle cx="{x:.0f}" cy="{yy:.0f}" r="31" fill="#c5cedd"/>' for x, yy in puffs) \
        + ''.join(f'<circle cx="{x:.0f}" cy="{yy:.0f}" r="25.5" fill="#fff"/>' for x, yy in puffs)
    tail = (f'<path fill="{RED}" d="M-10,-200 C-70,-214 -128,-196 -150,-150 C-158,-132 -150,-112 -136,-110 C-128,-140 -98,-150 -60,-146 Z"/>'
            + sway(-146, -122, pom(-150, -104, 40), 'sway2'))
    return -14, (f'<path fill="{RED}" d="M82,-46 C84,-136 44,-200 -14,-200 C-62,-200 -92,-156 -86,-46 Z"/>'
                 + sway(-40, -170, f'<circle cx="-40" cy="-170" r="27" fill="{RED}"/>' + tail) + fur)


# ---------------------------------------------------------------- witch hats
BRIM_Y = -62


def brim(rx=156, ry=27, c=PUR, c2=PUR_L):
    return (f'<ellipse cx="0" cy="{BRIM_Y}" rx="{rx}" ry="{ry}" fill="{c}"/>'
            f'<ellipse cx="0" cy="{BRIM_Y - 6}" rx="{rx - 6}" ry="{ry - 9}" fill="{c2}"/>')


def band(c=ORANGE, lift=0):
    b = BRIM_Y
    return f'<path fill="{c}" d="M-74,{b - 10 - lift} Q0,{b + 10 - lift} 79,{b - 10 - lift} L75,{b - 46 - lift} Q0,{b - 26 - lift} -62,{b - 44 - lift} Z"/>'


def cone_foot(c=PUR):
    """Front lip of the cone over the brim, so the cone reads as sitting in the brim."""
    b = BRIM_Y
    return f'<path fill="{c}" d="M-78,{b - 6} Q0,{b + 12} 79,{b - 6} L76,{b - 20} Q0,{b} -74,{b - 20} Z"/>'


def buckle(x=-14, y=None, s=34):
    y = BRIM_Y - 44 if y is None else y
    return f'<rect x="{x}" y="{y}" width="{s}" height="{s + 2}" rx="4" fill="none" stroke="{GOLD}" stroke-width="9" transform="rotate(3)"/>'


def witch_crooked(small):
    b = BRIM_Y
    tip = f'<path fill="{PUR}" d="M34,-206 C26,-276 -36,-318 -98,-298 L-152,-238 C-112,-262 -74,-258 -52,-230 L-30,-196 Z"/>'
    return -14, (brim() + f'<path fill="{PUR}" d="M-78,{b} Q-52,-140 -30,-196 L34,-206 Q64,-130 80,{b} Z"/>'
                 + sway(2, -204, f'<circle cx="2" cy="-204" r="31" fill="{PUR}"/>' + tip)
                 + band() + ('' if small else buckle()) + cone_foot())


def witch_floppy(small):
    b = BRIM_Y
    wide = (f'<path fill="{PUR}" d="M-206,{b + 34} C-170,{b - 22} -80,{b - 40} 0,{b - 38} C90,{b - 36} 160,{b - 20} 188,{b + 4} '
            f'C150,{b + 34} 70,{b + 36} 0,{b + 30} C-70,{b + 24} -150,{b + 52} -206,{b + 34} Z"/>'
            f'<path fill="{PUR_L}" d="M-170,{b + 14} C-130,{b - 14} -70,{b - 24} 0,{b - 24} C80,{b - 24} 140,{b - 14} 162,{b} '
            f'C120,{b + 14} 60,{b + 14} 0,{b + 10} C-60,{b + 6} -120,{b + 24} -170,{b + 14} Z"/>')
    tip = f'<path fill="{PUR}" d="M-66,-168 C-70,-196 -92,-216 -128,-222 C-86,-246 -30,-232 0,-186 Z"/>'
    stars = '' if small else star5(20, -128, 17, GOLD) + star5(-30, -150, 11, GOLD) + star5(48, -98, 9, '#fff')
    return -14, (wide + f'<path fill="{PUR}" d="M-76,{b} C-78,-110 -76,-140 -66,-168 L0,-186 C44,-150 70,-110 80,{b} Z"/>'
                 + sway(-34, -178, f'<circle cx="-34" cy="-176" r="30" fill="{PUR}"/>' + tip)
                 + band(TEAL) + stars + cone_foot())


def witch_buckle(small):
    b = BRIM_Y
    tip = f'<path fill="{PUR}" d="M-44,-190 Q-36,-250 -26,-300 Q4,-250 30,-196 Z"/>'
    return -14, (brim() + f'<path fill="{PUR}" d="M-78,{b} Q-56,-130 -44,-190 L30,-196 Q64,-130 80,{b} Z"/>'
                 + sway(-7, -190, f'<circle cx="-7" cy="-186" r="33" fill="{PUR}"/>' + tip)
                 + (band(ORANGE) if small else
                    f'<path fill="{ORANGE}" d="M-74,{b - 10} Q0,{b + 10} 79,{b - 10} L72,{b - 60} Q0,{b - 40} -66,{b - 58} Z"/>'
                    + buckle(-22, b - 58, 46))
                 + cone_foot())


def witch_patched(small):
    b = BRIM_Y
    pts = []
    for i in range(72):                       # ragged brim: nibble the rim at the back and the front edge
        a = math.radians(i * 5)
        nib = 1 - (.13 if i % 4 == 0 and (math.cos(a) < -.35 or (.2 < math.cos(a) < .8 and math.sin(a) > 0)) else 0)
        pts.append(f'{166 * nib * math.cos(a):.1f},{b + 29 * nib * math.sin(a):.1f}')
    ragged = f'<polygon fill="{PUR_D}" points="{" ".join(pts)}"/><ellipse cx="0" cy="{b - 6}" rx="146" ry="17" fill="{PUR}"/>'
    tip = f'<path fill="{PUR_D}" d="M-40,-178 C-30,-230 -52,-262 -112,-268 L-96,-292 C-30,-300 26,-262 36,-190 Z"/>'
    patches = '' if small else (
        f'<g transform="rotate(-12 28 -118)"><rect x="6" y="-140" width="44" height="42" fill="{ORANGE}"/>'
        f'<path stroke="#fff" stroke-width="5" stroke-linecap="round" d="M6,-126 h-10 M6,-110 h-10 M50,-126 h10 M50,-110 h10 M20,-140 v-10 M36,-140 v-10"/></g>'
        f'<g transform="rotate(14 -42 -146)"><rect x="-58" y="-160" width="30" height="28" fill="{GREEN}"/>'
        f'<path stroke="#fff" stroke-width="5" stroke-linecap="round" d="M-58,-146 h-9 M-28,-146 h9 M-43,-132 v9"/></g>')
    return -14, (ragged + f'<path fill="{PUR_D}" d="M-78,{b} Q-56,-126 -40,-178 L36,-190 Q64,-126 80,{b} Z"/>'
                 + sway(-2, -186, f'<circle cx="-2" cy="-186" r="33" fill="{PUR_D}"/>' + tip)
                 + band('#8a8f9c') + patches + cone_foot(PUR_D))


# ---------------------------------------------------------------- party hats
def cone(w, h, base, fill, stripes=(), dots=()):
    """A short, wide party cone with a rounded tip. Stripes run diagonally; both are clipped to the cone by construction."""
    ay = base - h
    left = lambda t: (-w * t, ay + h * t)
    right = lambda t: (w * t, ay + h * t)
    o = [f'<path fill="{fill}" stroke="{fill}" stroke-width="16" stroke-linejoin="round" d="M{-w + 8},{base - 8} L0,{ay + 12} L{w - 8},{base - 8} Q0,{base + 12} {-w + 8},{base - 8} Z"/>']
    for t0, t1, c in stripes:
        d = .14
        (x1, y1), (x2, y2), (x3, y3), (x4, y4) = left(t0), right(min(t0 + d, 1)), right(min(t1 + d, 1)), left(t1)
        o.append(f'<path fill="{c}" d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f} L{x3:.1f},{y3:.1f} L{x4:.1f},{y4:.1f} Z"/>')
    for t, u, r, c in dots:                   # t = fraction down the cone, u = -1..1 across it
        o.append(f'<circle cx="{w * t * u * .72:.1f}" cy="{ay + h * t:.1f}" r="{r}" fill="{c}"/>')
    return ''.join(o)


def rim(w, base, c, sw=18):
    return f'<path fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" d="M{-w},{base - 4} Q0,{base + 22} {w},{base - 4}"/>'


def party_stripes(small):
    w, h, base = 80, 150, -50
    st = [(.42, .7, GOLD)] if small else [(.24, .40, GOLD), (.56, .72, '#fff'), (.86, 1.0, BLUE)]
    return -27, cone(w, h, base, PINK, st) + rim(w, base, GOLD) + sway(0, base - h + 10, f'<circle cx="0" cy="{base - h - 6}" r="27" fill="{GOLD}"/>')


def party_dots(small):
    w, h, base = 80, 142, -50
    dots = [] if small else [(.42, 0, 10, GOLD), (.66, -.7, 11, '#fff'), (.68, .75, 11, PINK), (.88, 0, 12, GOLD), (.9, -1.0, 9, PINK), (.9, 1.0, 9, '#fff')]
    strap = '' if small else '<path fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".9" d="M60,-40 Q74,30 30,62"/>'
    tass = ''.join(f'<path fill="none" stroke="{c}" stroke-width="12" stroke-linecap="round" d="{d}"/>' for c, d in (
        (GOLD, f'M0,{base - h + 4} C-30,{base - h - 44} -70,{base - h - 36} -92,{base - h - 6}'),
        (PINK, f'M0,{base - h + 4} C-20,{base - h - 60} -52,{base - h - 70} -84,{base - h - 54}'),
        ('#fff', f'M0,{base - h + 4} C-6,{base - h - 50} -24,{base - h - 80} -52,{base - h - 92}')))
    return -24, strap + cone(w, h, base, BLUE, (), dots) + rim(w, base, PINK) + sway(0, base - h + 4, tass) + f'<circle cx="0" cy="{base - h + 4}" r="15" fill="{GOLD}"/>'


def party_fringe(small):
    w, h, base = 76, 136, -50
    zig = '' if small else (f'<path fill="none" stroke="#fff" stroke-width="9" stroke-linejoin="round" stroke-linecap="round" '
                            f'd="M-34,{base - 54} l11,-14 l11,14 l12,-14 l12,14 l11,-14 l11,14"/>')
    cols = (GOLD, PINK, BLUE, '#fff', GOLD, PINK, BLUE)
    ruff = ''.join(f'<circle cx="{-w + i * (2 * w / 6):.0f}" cy="{base - 4 + 20 * (1 - ((i - 3) / 3) ** 2):.0f}" r="{17 if small else 15}" fill="{c}"/>' for i, c in enumerate(cols))
    burst = ''.join(f'<path stroke="{c}" stroke-width="11" stroke-linecap="round" d="M0,{base - h} L{38 * math.cos(math.radians(a)):.0f},{base - h + 38 * math.sin(math.radians(a)):.0f}"/>'
                    for a, c in ((-90, GOLD), (-140, PINK), (-40, PINK), (-190, '#fff'), (10, '#fff'), (-115, BLUE), (-65, BLUE), (-165, GOLD), (-15, GOLD)))
    return -30, cone(w, h, base, TEAL, [(.5, .66, '#4aa893')] if small else []) + zig + ruff + sway(0, base - h + 8, burst)


def party_crown(small):
    b = -46
    xs = [-80, -40, 0, 40, 80]
    d = f'M-78,{b} L-88,{b - 92} ' + ' '.join(f'L{x - 20},{b - 46 - 10 * (1 - abs(x - 20) / 80):.0f} L{x},{b - 96 - 12 * (1 - abs(x) / 80):.0f}' for x in xs[1:-1]) \
        + f' L60,{b - 48} L88,{b - 92} L78,{b} Q0,{b - 44} -78,{b} Z'
    gems = ''.join(f'<circle cx="{x * 1.08:.0f}" cy="{b - 96 - 12 * (1 - abs(x) / 80):.0f}" r="{15 if small else 12}" fill="{c}"/>' for x, c in zip(xs, (PINK, BLUE, PINK, BLUE, PINK)))
    bandp = f'<path fill="none" stroke="#e39a0b" stroke-width="16" stroke-linecap="round" d="M-74,{b - 6} Q0,{b - 50} 74,{b - 6}"/>'
    return -22, f'<path fill="{GOLD}" stroke="{GOLD}" stroke-width="10" stroke-linejoin="round" d="{d}"/>' + bandp + gems


HATS = {
    'santa-classic': santa_classic, 'santa-tall': santa_tall, 'santa-cap': santa_cap, 'santa-jaunty': santa_jaunty, 'santa-fluffy': santa_fluffy,
    'witch-crooked': witch_crooked, 'witch-floppy': witch_floppy, 'witch-buckle': witch_buckle, 'witch-patched': witch_patched,
    'party-stripes': party_stripes, 'party-dots': party_dots, 'party-fringe': party_fringe, 'party-crown': party_crown,
}


def hat(name, small=False):
    rot, inner = HATS[name](small)
    if small:
        inner = f'<g transform="translate(0 {SMALL_ANCHOR}) scale({SMALL_SCALE}) translate(0 {-SMALL_ANCHOR})">{inner}</g>'
    return f'<g transform="translate({HX} {HY}) rotate({rot}) scale(1.3)">{inner}</g>'


# ---------------------------------------------------------------- sidewalk fans
def sector(a0, a1, r0=262, r1=508):
    """Annulus sector between screen angles a0 > a1 (degrees, y down), around the wheel centre."""
    p = lambda r, a: f'{CX + r * math.cos(math.radians(a)):.1f},{CY + r * math.sin(math.radians(a)):.1f}'
    big = 1 if abs(a0 - a1) > 180 else 0
    return f'M{p(r0, a0)} L{p(r1, a0)} A{r1},{r1} 0 {big} 0 {p(r1, a1)} L{p(r0, a1)} A{r0},{r0} 0 {big} 1 {p(r0, a0)} Z'


# Disability Pride Flag, Ann Magill's 2021 version, as in the Wikimedia Commons SVG
# (File:Visually_Safe_Disability_Pride_Flag.svg): field, then red, gold, white, blue, green.
PRIDE_FIELD = '#595959'
PRIDE = ['#cf7280', '#eede77', '#e8e8e8', '#7bc2e0', '#3bb07d']


def pride_fan():
    out = [f'<path fill="{PRIDE_FIELD}" d="{sector(180, 43.2, 250, 524)}"/>']
    step, gap = 135 / 5, 2.6
    for i, c in enumerate(PRIDE):
        a0 = 178.4 - i * 26.4 - gap / 2; a1 = 178.4 - (i + 1) * 26.4 + gap / 2   # 5 x 26.4 = 132 degrees, inset in the field
        out.append(f'<path class="seg" style="--i:{i}" fill="{c}" d="{sector(a0, a1, 262, 510)}"/>')
    return ''.join(out)


# ---------------------------------------------------------------- props
def lantern(cx, cy, s=1.0, tassel=True):
    """Round red paper lantern centred on (cx, cy); its top cap is at cy - 62*s."""
    f = lambda v: f'{v * s:.1f}'
    return (f'<g transform="translate({cx} {cy})">'
            f'<ellipse rx="{f(58)}" ry="{f(54)}" fill="#d7352b"/>'
            f'<ellipse rx="{f(30)}" ry="{f(54)}" fill="none" stroke="#a81f22" stroke-width="{f(5)}"/><path stroke="#a81f22" stroke-width="{f(5)}" d="M0,{f(-54)} V{f(54)}"/>'
            f'<rect x="{f(-26)}" y="{f(-64)}" width="{f(52)}" height="{f(14)}" rx="{f(4)}" fill="#f2b632"/>'
            f'<rect x="{f(-26)}" y="{f(50)}" width="{f(52)}" height="{f(14)}" rx="{f(4)}" fill="#f2b632"/>'
            + (f'<path stroke="#f2b632" stroke-width="{f(8)}" stroke-linecap="round" d="M0,{f(66)} V{f(104)} M{f(-12)},{f(70)} V{f(96)} M{f(12)},{f(70)} V{f(96)}"/>' if tassel else '')
            + '</g>')


POLE = f'stroke="{NAVY}" stroke-width="13" stroke-linecap="round" fill="none"'
EXTRAS = {
    # Earth Day
    'sprout': '''<g><path fill="none" stroke="#3f9b5f" stroke-width="15" stroke-linecap="round" d="M250,668 C250,630 254,600 262,556"/>
<path fill="#90C31F" d="M260,590 C216,586 186,550 190,506 C232,512 262,544 260,590 Z"/>
<path fill="#63C0AB" d="M262,562 C302,552 338,516 332,468 C290,478 260,516 262,562 Z"/></g>''',
    'sprout-crack': '''<g><path fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" d="M250,650 L238,700 L262,738 L246,790 L266,830"/>
<path fill="none" stroke="#3f9b5f" stroke-width="16" stroke-linecap="round" d="M250,664 C248,620 252,590 262,540"/>
<path fill="#90C31F" d="M259,584 C208,582 172,540 176,490 C226,496 262,532 259,584 Z"/>
<path fill="#5fae3a" d="M262,552 C308,540 348,498 340,444 C294,456 258,500 262,552 Z"/></g>''',
    'sprout-bloom': '<g><path fill="none" stroke="#3f9b5f" stroke-width="15" stroke-linecap="round" d="M250,668 C246,600 256,520 286,440"/>'
                    '<path fill="#90C31F" d="M252,610 C206,606 174,568 178,522 C222,528 254,562 252,610 Z"/>'
                    '<path fill="#63C0AB" d="M258,560 C300,556 334,524 334,480 C292,484 260,516 258,560 Z"/>'
                    + sway(286, 440, ''.join(f'<ellipse cx="286" cy="398" rx="17" ry="30" fill="{GOLD}" transform="rotate({a} 286 430)"/>' for a in range(0, 360, 45))
                           + '<circle cx="286" cy="430" r="20" fill="#F68D3E"/>') + '</g>',
    # Lunar New Year
    'lantern-pole': f'<g><path {POLE} d="M548,276 Q440,60 270,-60"/>'
                    + sway(270, -60, f'<path stroke="{NAVY}" stroke-width="7" d="M270,-60 V10"/>' + lantern(270, 118, 1.8)) + '</g>',
    'lantern-pair': f'<g><path {POLE} d="M548,276 L474,-74 M150,-74 H486"/>'
                    + sway(206, -74, f'<path stroke="{NAVY}" stroke-width="7" d="M206,-74 V30"/>' + lantern(206, 112, 1.3))
                    + sway(396, -74, f'<path stroke="{NAVY}" stroke-width="7" d="M396,-74 V-30"/>' + lantern(396, 34, 1.0), 'sway2') + '</g>',
    'lantern-hub': '<g>' + lantern(648, 648, 1.36, tassel=False) + '</g>',
}

REDGOLD = ['#c8312b', '#f2b632', '#9e1f23']
PURPLES = ['#6f3fa0', '#9b5fc0', '#BE87D8']
GREENS = ['#3f9b5f', '#90C31F', '#63C0AB']

# id: dict(label, group, pal, fan, hat, extras, particles, alt, file, rec)
def v(label, group, alt, file=None, pal=None, fan=None, hat=None, extras=(), particles=None, rec=False):
    return dict(label=label, group=group, alt=alt, file=file, pal=pal, fan=fan, hat=hat, extras=list(extras), particles=particles, rec=rec)

A = 'Project Sidewalk logo with '
V = {
    'none': v('No decoration', 'Default', 'Project Sidewalk logo, undecorated'),
    'santa-classic': v('Classic floppy', 'Christmas', A + 'a floppy red Santa hat, pompom trailing behind the rider', 'christmas-santa-classic', hat='santa-classic', particles='snow', rec=True),
    'santa-tall': v('Tall and droopy', 'Christmas', A + 'a tall Santa hat whose tip hangs down behind the rider’s head', 'christmas-santa-tall', hat='santa-tall', particles='snow'),
    'santa-cap': v('Short cap', 'Christmas', A + 'a short, rounded Santa cap with a pompom on top', 'christmas-santa-cap', hat='santa-cap', particles='snow'),
    'santa-jaunty': v('Jaunty bend', 'Christmas', A + 'a Santa hat that leans back and kinks upward to a pompom', 'christmas-santa-jaunty', hat='santa-jaunty', particles='snow'),
    'santa-fluffy': v('Fluffy trim', 'Christmas', A + 'a Santa hat with a thick fluffy trim and a large pompom', 'christmas-santa-fluffy', hat='santa-fluffy', particles='snow'),
    'witch-crooked': v('Crooked tip', 'Halloween', A + 'a purple witch hat whose tip crooks backward', 'halloween-witch-crooked', hat='witch-crooked', particles='bats', rec=True),
    'witch-floppy': v('Wide floppy brim', 'Halloween', A + 'a slouchy purple witch hat with a wide wavy brim and gold stars', 'halloween-witch-floppy', hat='witch-floppy', particles='bats'),
    'witch-buckle': v('Tall with a buckle', 'Halloween', A + 'a tall straight witch hat with an orange band and a big gold buckle', 'halloween-witch-buckle', hat='witch-buckle', particles='bats'),
    'witch-patched': v('Patched and tattered', 'Halloween', A + 'a dark patched witch hat with a ragged brim', 'halloween-witch-patched', hat='witch-patched', particles='bats'),
    'party-stripes': v('Striped, with pompom', 'New Year', A + 'a short striped pink party hat tilted back, gold pompom on top', 'newyear-party-stripes', hat='party-stripes', particles='confetti', rec=True),
    'party-dots': v('Dots, tassel and strap', 'New Year', A + 'a blue dotted party hat with streamers at the tip and an elastic strap', 'newyear-party-dots', hat='party-dots', particles='confetti'),
    'party-fringe': v('Fringe and burst', 'New Year', A + 'a teal party hat with a colorful fringe and a starburst at the tip', 'newyear-party-fringe', hat='party-fringe', particles='confetti'),
    'party-crown': v('Paper crown', 'New Year', A + 'a gold paper crown', 'newyear-paper-crown', hat='party-crown', particles='confetti'),
    'idpd': v('Purple sidewalk', 'IDPD', A + 'purple sidewalk segments', 'idpd-purple', pal=PURPLES),
    'idpd-santa': v('Purple sidewalk + Santa hat', 'IDPD', A + 'purple sidewalk segments and a Santa hat', 'idpd-purple-santa', pal=PURPLES, hat='santa-classic', particles='snow', rec=True),
    'pride': v('Disability Pride fan', 'Disability Pride', A + 'five sidewalk segments in the Disability Pride flag colors on a charcoal field', 'disability-pride', fan='pride', rec=True),
    'earth-crack': v('Sprout through a crack', 'Earth Day', A + 'a sprout growing through a crack in the sidewalk', 'earthday-sprout-crack', extras=['sprout-crack'], rec=True),
    'earth-bloom': v('Sprout in bloom', 'Earth Day', A + 'green sidewalk segments and a flowering sprout', 'earthday-sprout-bloom', pal=GREENS, extras=['sprout-bloom']),
    'earth': v('Round-1 sprout', 'Earth Day', A + 'green sidewalk segments and a sprout growing from the sidewalk', None, pal=GREENS, extras=['sprout']),
    'lunar-pole': v('Lantern on a pole', 'Lunar New Year', A + 'red and gold sidewalk segments and a red lantern carried on a pole behind the rider', 'lunar-lantern-pole', pal=REDGOLD, extras=['lantern-pole'], rec=True),
    'lunar-pair': v('Paired lanterns', 'Lunar New Year', A + 'red and gold sidewalk segments and two red lanterns hanging from a crossbar', 'lunar-lantern-pair', pal=REDGOLD, extras=['lantern-pair']),
    'lunar-hub': v('Lantern in the hub', 'Lunar New Year', A + 'red and gold sidewalk segments and a red lantern in the wheel hub', 'lunar-lantern-hub', pal=REDGOLD, extras=['lantern-hub']),
    'lunar-walk': v('Red and gold sidewalk', 'Lunar New Year', A + 'red and gold sidewalk segments', 'lunar-red-gold-sidewalk', pal=REDGOLD),
}


def compose(vid, inline, small=False):
    """Returns the inner SVG of a variant. `inline` writes full paths (standalone files); otherwise <use> refs for the page."""
    d = V[vid]; o = []
    if d['fan'] == 'pride':
        o.append(pride_fan())
    else:
        cols = d['pal'] or [MINT, SAND, CORAL]
        for i, (p, c) in enumerate(zip((S1, S2, S3), cols)):
            o.append(f'<path fill="{c}" d="{p}"/>' if inline else f'<use href="#ps-s{i + 1}" fill="{c}" class="seg" style="--i:{2 - i}"/>')
    if inline:
        o.append(f'<path fill="{NAVY}" d="{BODY}"/><path fill="{NAVY}" d="{HEADP}"/><g fill="{NAVY}"><path d="{W1}"/><path d="{W2}"/></g>')
    else:
        o.append(f'<g fill="{NAVY}"><use href="#ps-body"/><use href="#ps-head"/><g class="wheel"><use href="#ps-w1"/><use href="#ps-w2"/></g></g>')
    for e in d['extras']: o.append(EXTRAS[e])
    if d['hat']: o.append(f'<g class="hat">{hat(d["hat"], small)}</g>')
    return ''.join(o).replace('\n', '')


def standalone(inner, title):
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<!-- Project Sidewalk seasonal concept, round 3 (ideation, not final art). '
            f'Same coordinate space as ProjectSidewalkLogo_NoText_WheelchairCircleCentered.svg (0 0 1296 1296); the viewBox here is '
            f'padded so decorations are not clipped. In the site, keep the 0 0 1296 1296 box and let the decoration overflow. -->\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VB_PAD}" role="img"><title>{title}</title>{inner}</svg>\n')


written = []
if '--write' in sys.argv:
    OUT.mkdir(exist_ok=True)
    def w(name, inner, title):
        p = OUT / f'{name}.svg'
        assert not p.exists() or '--force' in sys.argv, p
        p.write_text(standalone(inner, title)); written.append(str(p))
    for vid, d in V.items():
        if not d['file']: continue
        w('logo-' + d['file'], compose(vid, True), d['alt'])
        if d['hat'] and vid != 'idpd-santa':
            w('logo-' + d['file'] + '-small', compose(vid, True, True), d['alt'] + ' (small-size variant for under 48 px)')
    for k in HATS:
        w(f'overlay-hat-{k}', hat(k), f'Overlay only: {k} hat, positioned on the rider’s head')
        w(f'overlay-hat-{k}-small', hat(k, True), f'Overlay only: {k} hat, small-size variant')
    for k in EXTRAS:
        if k != 'sprout': w(f'overlay-{k}', EXTRAS[k].replace('\n', ''), f'Overlay only: {k}')

defs = ''.join(f'<path id="{i}" d="{d}"/>' for i, d in
               (('ps-s1', S1), ('ps-s2', S2), ('ps-s3', S3), ('ps-body', BODY), ('ps-head', HEADP), ('ps-w1', W1), ('ps-w2', W2)))
data = {vid: dict(label=d['label'], group=d['group'], particles=d['particles'], alt=d['alt'], rec=d['rec'], hat=bool(d['hat']),
                  svg=compose(vid, False), small=compose(vid, False, True) if d['hat'] else None) for vid, d in V.items()}

if '--sheet' in sys.argv:   # debug contact sheet: every variant large, small-size large, and both at 28 px
    cells = []
    for vid, d in data.items():
        big = lambda s, px, vb=VB: f'<svg viewBox="{vb}" width="{px}" height="{px}" style="overflow:visible">{s}</svg>'
        cells.append(f'<div class="c"><b>{vid}</b><div class="r">{big(d["svg"], 230)}{big(d["small"] or d["svg"], 230)}</div>'
                     f'<div class="r n">{big(d["svg"], 28)}{big(d["small"] or d["svg"], 28)}{big(d["svg"], 28, VB_PAD)}</div></div>')
    base = sys.argv[sys.argv.index('--sheet') + 1]
    for n in range(0, len(cells), 6):   # six variants per page so a headless screenshot stays readable
        pathlib.Path(f'{base}{n // 6}.html').write_text(
            '<!doctype html><meta charset="utf-8"><style>body{margin:8px;font:12px sans-serif;display:grid;grid-template-columns:repeat(3,1fr);gap:6px}'
            '.c{border:1px solid #ccc;padding:60px 8px 6px;position:relative}.c b{position:absolute;top:4px;left:6px}.r{display:flex;gap:26px;align-items:flex-end}.n{margin-top:26px;gap:40px}</style>'
            f'<svg width="0" height="0" style="position:absolute"><defs>{defs}</defs></svg>' + ''.join(cells[n:n + 6]))

tpl = HERE / 'template3.html'
if tpl.exists():
    html = tpl.read_text()
    html = html.replace('__DEFS__', defs).replace('__VB__', VB).replace('__VBPAD__', VB_PAD).replace('__DATA__', json.dumps(data, ensure_ascii=False))
    (HERE / 'index3.html').write_text(html)
    print(len(html))
print(*written, sep='\n')
