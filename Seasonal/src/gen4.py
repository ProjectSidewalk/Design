"""Round 4 of the seasonal concept board: the locked shortlist plus new Halloween, New Year and sleigh takes.

Builds index4.html from template4.html and, with --write, standalone SVGs in ../round4/.
Usage: python3 gen4.py [--write [--force]] [--sheet out.html]

ORIENTATION: the rider faces RIGHT (feet right, big wheel behind on the left), so in the head's
local frame "back" is -x. Every hat tip, tassel and trailing part goes toward -x.

Hats are drawn in the head's local frame: origin at the head centre (949.36, 135.23), scale 1.3,
so the head is a circle of radius ~66 and its top is at y = -66. Each hat comes in two sizes:
regular, and "small" (the same art scaled up about the forehead with fine detail dropped), meant
for renderings under ~48 px such as the 28 px navbar logo.
"""
import json, math, re, sys, pathlib

SRC = pathlib.Path('/Users/jonfroehlich/Git/SidewalkDesign/Animation/RotatingWheel/v4/ProjectSidewalkLogo_NoText_WheelchairCircleCentered.svg')
OUT = pathlib.Path('/Users/jonfroehlich/Git/SidewalkDesign/Seasonal/round4')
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


def witch_pb(small, cone_c=PUR_D, band_c=ORANGE, buckle_c=GOLD, buckle_s=46, patches=2, deep=True):
    """Round-3 "patched and tattered" shape (ragged brim, bent tip) wearing the band and buckle of the tall hat."""
    b = BRIM_Y
    pts = []
    for i in range(72):                       # ragged brim: nibble the rim at the back and the front edge
        a = math.radians(i * 5)
        nib = 1 - (.13 if i % 4 == 0 and (math.cos(a) < -.35 or (.2 < math.cos(a) < .8 and math.sin(a) > 0)) else 0)
        pts.append(f'{166 * nib * math.cos(a):.1f},{b + 29 * nib * math.sin(a):.1f}')
    lite = PUR if cone_c == PUR_D else PUR_L
    ragged = f'<polygon fill="{cone_c}" points="{" ".join(pts)}"/><ellipse cx="0" cy="{b - 6}" rx="146" ry="17" fill="{lite}"/>'
    tip = f'<path fill="{cone_c}" d="M-40,-178 C-30,-230 -52,-262 -112,-268 L-96,-292 C-30,-300 26,-262 36,-190 Z"/>'
    top = b - 60 if deep else b - 46
    bandp = f'<path fill="{band_c}" d="M-74,{b - 10} Q0,{b + 10} 79,{b - 10} L{72 if deep else 75},{top} Q0,{top + 20} {-66 if deep else -62},{top + 2} Z"/>'
    s = buckle_s + (12 if small else 0)       # the small-size buckle is drawn bigger and heavier so it survives 28 px
    by = (b - 10 + top) / 2 + 8 - s / 2
    buck = (f'<rect x="{-s / 2 + 4}" y="{by:.0f}" width="{s}" height="{s + 2}" rx="5" fill="{band_c}" stroke="{buckle_c}" stroke-width="{15 if small else 10}" transform="rotate(3)"/>'
            + ('' if small else f'<path stroke="{buckle_c}" stroke-width="7" stroke-linecap="round" d="M{4},{by + s / 2 + 1:.0f} h{s / 2 - 4}"/>'))
    st = '<path stroke="#fff" stroke-width="5" stroke-linecap="round" d="{}"/>'
    P = [f'<g transform="rotate(-12 30 -160)"><rect x="10" y="-180" width="40" height="38" fill="{GREEN if band_c != GREEN else ORANGE}"/>' + st.format('M10,-168 h-10 M10,-154 h-10 M50,-168 h10 M50,-154 h10 M30,-180 v-10') + '</g>',
         f'<g transform="rotate(14 -34 -170)"><rect x="-50" y="-186" width="30" height="28" fill="{TEAL}"/>' + st.format('M-50,-172 h-9 M-20,-172 h9 M-35,-158 v9') + '</g>',
         f'<g transform="rotate(8 96 {b - 6})"><rect x="82" y="{b - 16}" width="30" height="16" fill="{ORANGE if band_c != ORANGE else GREEN}"/>' + st.format(f'M88,{b - 16} v-8 M104,{b - 16} v-8') + '</g>']
    return -14, (ragged + f'<path fill="{cone_c}" d="M-78,{b} Q-56,-126 -40,-178 L36,-190 Q64,-126 80,{b} Z"/>'
                 + sway(-2, -186, f'<circle cx="-2" cy="-186" r="33" fill="{cone_c}"/>' + tip)
                 + bandp + buck + ('' if small else ''.join(P[:patches])) + cone_foot(cone_c))


# ---------------------------------------------------------------- party hats (paper)
PINKB, BLUEB, PURB, TEALB, GOLDB = '#ec3f96', '#2e86e6', '#7a4fd0', '#12b5a5', '#f7b500'


def pcone(w, h, base, fill, stripes=(), dots=(), foil=True):
    """A paper party cone: straight edges, sharp point, flat colour with a foil glint. No rounded tip, no soft rim."""
    ay = base - h
    left = lambda t: (-w * t, ay + h * t)
    right = lambda t: (w * t, ay + h * t)
    o = [f'<path fill="{fill}" d="M{-w},{base} L0,{ay} L{w},{base} Q0,{base + 24} {-w},{base} Z"/>']
    for t0, t1, c in stripes:
        d = .16
        (x1, y1), (x2, y2), (x3, y3), (x4, y4) = left(t0), right(min(t0 + d, 1)), right(min(t1 + d, 1)), left(t1)
        o.append(f'<path fill="{c}" d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f} L{x3:.1f},{y3:.1f} L{x4:.1f},{y4:.1f} Z"/>')
    for t, u, r, c in dots:                   # t = fraction down the cone, u = -1..1 across it
        o.append(f'<circle cx="{w * t * u * .7:.1f}" cy="{ay + h * t:.1f}" r="{r}" fill="{c}"/>')
    if foil:
        o.append(f'<path fill="#fff" opacity=".34" d="M0,{ay} L{-w * .66:.0f},{base + 8} L{-w * .36:.0f},{base + 15} Z"/>'
                 f'<path fill="#000" opacity=".13" d="M0,{ay} L{w},{base} L{w * .5:.0f},{base + 12} Z"/>')
    return ''.join(o)


def strap(w, base):
    """Thin elastic from the middle of the hat's base, angled down across the head to the chin.

    The chin is the bottom-front of the head circle: 60 degrees below horizontal on the rider's right-facing side,
    global (992, 209). In this frame (rotated -18 degrees, scale 1.3) that is (14, 64), on the r = 66 head circle.
    """
    return f'<path fill="none" stroke="#f1eef8" stroke-width="6" stroke-linecap="round" d="M0,{base + 8} Q12,10 14,64"/>'


def burst(x, y, R, r, n, c):
    pts = []
    for i in range(2 * n):
        a = math.radians(-90 + i * 180 / n); rr = R if i % 2 == 0 else r
        pts.append(f'{x + rr * math.cos(a):.1f},{y + rr * math.sin(a):.1f}')
    return f'<polygon fill="{c}" points="{" ".join(pts)}"/>'


PW, PH, PB = 62, 138, -56   # half-width, height, base: narrower than the head, so the hat perches on it


def party_foil(small):
    ay = PB - PH
    st = [(.36, .6, GOLDB)] if small else [(.2, .34, GOLDB), (.48, .56, '#fff'), (.68, .84, GOLDB)]
    return -18, (pcone(PW, PH, PB, PINKB, st) + ('' if small else strap(PW, PB))
                 + sway(0, ay + 6, burst(0, ay - 2, 40 if small else 36, 15, 9, GOLDB) + f'<circle cx="0" cy="{ay - 2}" r="9" fill="#fff"/>'))


def party_dots(small):
    ay = PB - PH
    dots = [(.5, 0, 12, GOLDB), (.82, -.6, 12, '#fff'), (.82, .7, 12, PINKB)] if small else \
        [(.34, 0, 8, GOLDB), (.52, -.55, 9, '#fff'), (.56, .6, 9, PINKB), (.74, 0, 10, GREEN), (.8, -.95, 9, PINKB), (.84, .95, 9, GOLDB), (.95, -.3, 8, '#fff'), (.97, .45, 8, GOLDB)]
    curl = lambda c, d: f'<path fill="none" stroke="{c}" stroke-width="{11 if small else 9}" stroke-linecap="round" d="{d}"/>'
    rib = (curl(PINKB, f'M0,{ay} c-14,-44 -58,-46 -58,-18 c0,20 30,18 26,-4 c-6,-30 -62,-34 -92,-2')
           + curl(GOLDB, f'M0,{ay} c4,-50 -36,-78 -54,-56 c-12,16 12,30 22,12 c12,-24 -30,-56 -70,-40'))
    return -18, pcone(PW, PH, PB, BLUEB, (), dots) + ('' if small else strap(PW, PB)) + sway(0, ay, rib) + f'<circle cx="0" cy="{ay}" r="9" fill="{GOLDB}"/>'


def party_year(small):
    ay = PB - PH
    txt27 = '' if small else (f'<text x="0" y="{PB - 14}" text-anchor="middle" font-family="\'Bricolage Grotesque\',\'Arial Black\',Arial,sans-serif" '
                              f'font-weight="800" font-size="40" fill="{NAVY}">’27</text>')
    return -18, (pcone(PW, PH, PB, GOLDB, [(.3, .42, PINKB)] if small else [(.26, .34, PINKB), (.42, .47, '#fff')])
                 + ('' if small else strap(PW, PB)) + txt27 + sway(0, ay + 4, star5(0, ay - 8, 40 if small else 34, PINKB)))


def party_stars(small):
    ay = PB - PH
    stars = star5(0, PB - 40, 22, GOLDB) if small else star5(-4, PB - 26, 17, GOLDB) + star5(16, PB - 62, 11, '#fff') + star5(-14, PB - 70, 9, GOLDB) + star5(2, PB - 96, 7, '#fff')
    n = 7
    saw = f'M{-PW},{PB - 2} ' + ' '.join(f'L{-PW + (i + .5) * 2 * PW / n:.0f},{PB + 34 - 22 * abs((i + .5) / n - .5):.0f} L{-PW + (i + 1) * 2 * PW / n:.0f},{PB + 6 + 16 * (1 - abs((i + 1) / n - .5) * 2):.0f}' for i in range(n)) + ' Z'
    tins = ''.join(f'<path stroke="{c}" stroke-width="{9 if small else 7}" stroke-linecap="round" d="M0,{ay} L{44 * math.cos(math.radians(a)):.0f},{ay + 44 * math.sin(math.radians(a)):.0f}"/>'
                   for a, c in ((-95, GOLDB), (-125, PINKB), (-155, '#fff'), (-185, GOLDB), (-65, PINKB), (-215, PINKB), (-35, '#fff'), (-5, GOLDB)))
    return -18, (('' if small else strap(PW, PB)) + f'<path fill="{PINKB}" d="{saw}"/>' + pcone(PW, PH, PB, PURB) + stars + sway(0, ay, tins))


def party_horn(small):
    ay = PB - PH
    st = [(.4, .62, '#fff')] if small else [(.22, .36, '#fff'), (.5, .58, PINKB), (.7, .86, '#fff')]
    return -18, (('' if small else strap(PW, PB)) + pcone(PW, PH, PB, TEALB, st)
                 + sway(0, ay + 6, burst(0, ay - 2, 40 if small else 34, 14, 8, PINKB)))


HATS = {
    'santa-classic': santa_classic,
    'witch-pb-orange': lambda s: witch_pb(s),
    'witch-pb-black': lambda s: witch_pb(s, cone_c=PUR, band_c=NAVY, buckle_c=GOLD, buckle_s=56, patches=1),
    'witch-pb-green': lambda s: witch_pb(s, band_c=GREEN, buckle_c='#fff', buckle_s=42, patches=3),
    'party-foil': party_foil, 'party-dots': party_dots, 'party-year': party_year, 'party-stars': party_stars, 'party-horn': party_horn,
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

RUN = '#f2b632'
RUNNER = f'fill="none" stroke="{RUN}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"'
pol = lambda r, a: f'{CX + r * math.cos(math.radians(a)):.0f},{CY + r * math.sin(math.radians(a)):.0f}'
bell = lambda x, y, r=22: f'<circle cx="{x}" cy="{y}" r="{r}" fill="{RUN}"/><path stroke="#a8740a" stroke-width="{r * .3:.0f}" stroke-linecap="round" d="M{x - r * .5:.0f},{y + r * .1:.0f} h{r:.0f}"/><circle cx="{x}" cy="{y + r * .45:.0f}" r="{r * .16:.0f}" fill="#a8740a"/>'
EXTRAS.update({
    # New Year: a party horn blown from the mouth, which is on the RIGHT side of the head
    'horn': '<g><path stroke="#ec3f96" stroke-width="44" stroke-linecap="round" d="M1040,172 L1200,150"/>'
            '<path stroke="#fff" stroke-width="13" d="M1082,144 l7,44 M1126,138 l7,44 M1170,132 l7,44"/>'
            + sway(1200, 150, '<path fill="none" stroke="#f7b500" stroke-width="34" stroke-linecap="round" d="M1200,150 c70,-10 104,-72 66,-108 c-34,-28 -82,2 -62,40 c10,18 34,14 36,-2"/>') + '</g>',
    # Christmas Eve / Day: A, runners bolted under the everyday sidewalk
    'sleigh-runners': f'<g><path stroke="{RUN}" stroke-width="16" stroke-linecap="round" d="M400,1090 V1226 M648,1150 V1226 M900,1088 V1226"/>'
                      f'<path {RUNNER} d="M150,1190 Q160,1226 210,1226 H1010 C1130,1226 1210,1150 1196,1062 C1188,1012 1128,1002 1116,1046"/></g>',
    # B, the sidewalk fan itself becomes the sleigh: a runner follows its outer edge and curls up at the front
    'sleigh-fan': f'<g><path stroke="{RUN}" stroke-width="16" stroke-linecap="round" d="M{pol(500, 158)} L{pol(556, 158)} M{pol(500, 112)} L{pol(556, 112)} M{pol(500, 68)} L{pol(556, 68)}"/>'
                  f'<path {RUNNER} d="M{pol(600, 188)} Q{pol(556, 188)} {pol(556, 178)} A556,556 0 0 0 {pol(556, 46)} C1130,960 1190,880 1150,820 C1120,780 1070,806 1086,846"/>'
                  f'<path fill="none" stroke="#c5cedd" stroke-width="50" stroke-linecap="round" d="M162,648 H352"/><path fill="none" stroke="#fff" stroke-width="38" stroke-linecap="round" d="M162,648 H352"/>'
                  + bell(*map(int, pol(400, 135).split(',')), 34) + bell(*map(int, pol(400, 90).split(',')), 34) + '</g>',
})
UNDER = {
    # C, a full sleigh drawn behind the rider and wheel; it replaces the sidewalk fan for the two days
    'sleigh-body': f'<g><path stroke="{RUN}" stroke-width="16" stroke-linecap="round" d="M430,1010 V1120 M900,1010 V1120"/>'
                   f'<path {RUNNER} d="M190,1086 Q200,1120 250,1120 H1040 C1180,1120 1290,1040 1274,950 C1266,900 1206,892 1196,936"/>'
                   f'<path fill="{RED}" d="M252,430 C180,410 150,470 196,500 C236,522 250,470 232,462 C262,600 250,800 300,930 C320,990 370,1022 440,1022 H960 C1110,1022 1210,920 1236,760 '
                   f'C1244,700 1190,676 1160,716 C1100,800 1010,812 900,800 C700,780 470,720 252,430 Z"/>'
                   f'<path fill="{RED_D}" opacity=".5" d="M300,930 C320,990 370,1022 440,1022 H960 C1060,1022 1140,980 1190,900 C1100,960 1000,972 900,972 H470 C390,972 330,960 300,930 Z"/></g>',
}

REDGOLD = ['#c8312b', '#f2b632', '#9e1f23']
PURPLES = ['#6f3fa0', '#9b5fc0', '#BE87D8']
GREENS = ['#3f9b5f', '#90C31F', '#63C0AB']

REDS = ['#c8312b', '#d62f2f', '#b32222']


def v(label, group, alt, file=None, pal=None, fan=None, hat=None, extras=(), under=(), particles=None, rec=False, locked=False):
    return dict(label=label, group=group, alt=alt, file=file, pal=pal, fan=fan, hat=hat, extras=list(extras), under=list(under),
                particles=particles, rec=rec, locked=locked)

A = 'Project Sidewalk logo with '
SANTA = 'a floppy red Santa hat'
V = {
    'none': v('No decoration', 'Default', 'Project Sidewalk logo, undecorated'),
    'santa-classic': v('Classic floppy Santa hat', 'Christmas', A + SANTA + ', pompom trailing behind the rider', 'christmas-santa-classic', hat='santa-classic', particles='snow', locked=True),
    'sleigh-runners': v('Runners under the sidewalk', 'Christmas Eve + Day', A + SANTA + ' and gold sleigh runners under the sidewalk', 'christmas-sleigh-runners', hat='santa-classic', extras=['sleigh-runners'], particles='snow'),
    'sleigh-fan': v('The sidewalk is the sleigh', 'Christmas Eve + Day', A + SANTA + ' and the sidewalk fan turned into a red sleigh with a gold runner and bells', 'christmas-sleigh-fan', pal=REDS, hat='santa-classic', extras=['sleigh-fan'], particles='snow', locked=True),
    'sleigh-body': v('Riding in a sleigh', 'Christmas Eve + Day', A + SANTA + ', the rider and wheel sitting in a red sleigh on gold runners', 'christmas-sleigh-body', fan='none', hat='santa-classic', under=['sleigh-body'], particles='snow'),
    'witch-pb-orange': v('Orange band, gold buckle', 'Halloween', A + 'a dark, patched witch hat with a ragged brim, an orange band and a gold buckle', 'halloween-witch-patched-buckle-orange', hat='witch-pb-orange', particles='bats', locked=True),
    'witch-pb-black': v('Dark band, oversized buckle', 'Halloween', A + 'a purple patched witch hat with a ragged brim, a dark band and a large gold buckle', 'halloween-witch-patched-buckle-dark', hat='witch-pb-black', particles='bats'),
    'witch-pb-green': v('Green band, three patches', 'Halloween', A + 'a dark witch hat with a ragged brim, three patches, a green band and a white buckle', 'halloween-witch-patched-buckle-green', hat='witch-pb-green', particles='bats'),
    'party-foil': v('Foil stripes + starburst', 'New Year', A + 'a pink paper party hat with gold stripes, a gold starburst at the point and an elastic chin strap', 'newyear-party-foil-stripes', hat='party-foil', particles='confetti'),
    'party-dots': v('Confetti dots + curly ribbon', 'New Year', A + 'a blue paper party hat with confetti dots and curly ribbons flying back from the point', 'newyear-party-dots-ribbon', hat='party-dots', particles='confetti'),
    'party-year': v('Gold foil ’27 + star', 'New Year', A + 'a gold paper party hat marked 27 with a pink star on the point', 'newyear-party-gold-27', hat='party-year', particles='confetti', locked=True),
    'party-stars': v('Stars, fringe + tinsel', 'New Year', A + 'a purple paper party hat with gold stars, a pink paper fringe and tinsel at the point', 'newyear-party-stars-fringe', hat='party-stars', particles='confetti'),
    'party-horn': v('Stripes + party horn', 'New Year', A + 'a teal striped paper party hat and a party horn blowing out in front of the rider', 'newyear-party-horn', hat='party-horn', extras=['horn'], particles='confetti'),
    'idpd-santa': v('Purple sidewalk + Santa hat', 'IDPD', A + 'purple sidewalk segments and a Santa hat', 'idpd-purple-santa', pal=PURPLES, hat='santa-classic', particles='snow', locked=True),
    'pride': v('Disability Pride fan', 'Disability Pride', A + 'five sidewalk segments in the Disability Pride flag colors on a charcoal field', 'disability-pride', fan='pride'),
    'earth-bloom': v('Sprout in bloom', 'Earth Day', A + 'green sidewalk segments and a flowering sprout', 'earthday-sprout-bloom', pal=GREENS, extras=['sprout-bloom'], locked=True),
    'lunar-pole': v('Lantern on a pole', 'Lunar New Year', A + 'red and gold sidewalk segments and a red lantern carried on a pole behind the rider', 'lunar-lantern-pole', pal=REDGOLD, extras=['lantern-pole'], locked=True),
    'lunar-pair': v('Paired lanterns', 'Lunar New Year', A + 'red and gold sidewalk segments and two red lanterns hanging from a crossbar', 'lunar-lantern-pair', pal=REDGOLD, extras=['lantern-pair']),
    'lunar-hub': v('Lantern in the hub', 'Lunar New Year', A + 'red and gold sidewalk segments and a red lantern in the wheel hub', 'lunar-lantern-hub', pal=REDGOLD, extras=['lantern-hub']),
    'lunar-walk': v('Red and gold sidewalk', 'Lunar New Year', A + 'red and gold sidewalk segments', 'lunar-red-gold-sidewalk', pal=REDGOLD),
}


def compose(vid, inline, small=False):
    """Returns the inner SVG of a variant. `inline` writes full paths (standalone files); otherwise <use> refs for the page."""
    d = V[vid]; o = []
    if d['fan'] == 'pride':
        o.append(pride_fan())
    elif d['fan'] != 'none':
        cols = d['pal'] or [MINT, SAND, CORAL]
        for i, (p, c) in enumerate(zip((S1, S2, S3), cols)):
            o.append(f'<path fill="{c}" d="{p}"/>' if inline else f'<use href="#ps-s{i + 1}" fill="{c}" class="seg" style="--i:{2 - i}"/>')
    for e in d['under']: o.append(UNDER[e])
    if inline:
        o.append(f'<path fill="{NAVY}" d="{BODY}"/><path fill="{NAVY}" d="{HEADP}"/><g fill="{NAVY}"><path d="{W1}"/><path d="{W2}"/></g>')
    else:
        o.append(f'<g fill="{NAVY}"><use href="#ps-body"/><use href="#ps-head"/><g class="wheel"><use href="#ps-w1"/><use href="#ps-w2"/></g></g>')
    for e in d['extras']: o.append(EXTRAS[e])
    if d['hat']: o.append(f'<g class="hat">{hat(d["hat"], small)}</g>')
    return ''.join(o).replace('\n', '')


def standalone(inner, title):
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<!-- Project Sidewalk seasonal concept, round 4 (ideation, not final art). '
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
        if d['hat']:
            w('logo-' + d['file'] + '-small', compose(vid, True, True), d['alt'] + ' (small-size variant for under 48 px)')
    for k in HATS:
        w(f'overlay-hat-{k}', hat(k), f'Overlay only: {k} hat, positioned on the rider’s head')
        w(f'overlay-hat-{k}-small', hat(k, True), f'Overlay only: {k} hat, small-size variant')
    for k in EXTRAS:
        if k in ('horn', 'sleigh-runners', 'sleigh-fan', 'sprout-bloom', 'lantern-pole'): w(f'overlay-{k}', EXTRAS[k].replace('\n', ''), f'Overlay only: {k}')
    w('underlay-sleigh-body', UNDER['sleigh-body'], 'Underlay only: sleigh body and runners, drawn behind the rider and wheel')

defs = ''.join(f'<path id="{i}" d="{d}"/>' for i, d in
               (('ps-s1', S1), ('ps-s2', S2), ('ps-s3', S3), ('ps-body', BODY), ('ps-head', HEADP), ('ps-w1', W1), ('ps-w2', W2)))
data = {vid: dict(label=d['label'], group=d['group'], particles=d['particles'], alt=d['alt'], rec=d['rec'], locked=d['locked'], hat=bool(d['hat']),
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

tpl = HERE / 'template4.html'
if tpl.exists():
    html = tpl.read_text()
    html = html.replace('__DEFS__', defs).replace('__VB__', VB).replace('__VBPAD__', VB_PAD).replace('__DATA__', json.dumps(data, ensure_ascii=False))
    (HERE / 'index4.html').write_text(html)
    print(len(html))
print(*written, sep='\n')
