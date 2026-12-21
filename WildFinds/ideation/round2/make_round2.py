#!/usr/bin/env python3
"""Round 2 of the Wild Finds branding: five series logos and five whole-card treatments, for comparison only.

Nothing here is wired into `cards/make_card.py`. The rider is the logo's own art, read through
`cards/assets/make_series_art.py` (which reads a SidewalkDesign checkout); only the props, badges and layouts are new.

THE RIDER FACES RIGHT (footrest right, wheel behind on the left). Binoculars, magnifier, notebook and flag pole are
on the +x side; what trails (hat cord, flag cloth) goes to -x. Look at every output after a change.

Usage:
    python3 series/review/wild-finds-round2/make_round2.py            # writes every .html and .png beside this file
    python3 series/review/wild-finds-round2/make_round2.py logo-3     # only the outputs whose name starts with this
"""
import importlib.util
import math
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
ROOT = "../../.."   # this folder to the repo root, for the pages' relative URLs

_spec = importlib.util.spec_from_file_location("make_series_art", REPO / "cards/assets/make_series_art.py")
art = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(art)

NAVY, WHITE, SOFT = "#2D2A3F", "#FFFFFF", "#D5D3E4"
SAND, SAND_DARK = art.SAND, art.SAND_DARK   # the logo's own sand and its shade, as in the shipped badge
# The logo's three sidewalk colors (brand guide: green, yellow, orange). Brand colors, not label-type colors.
GREEN, YELLOW, ORANGE = "#78C9AB", "#FBD98C", "#EB724E"
CREAM = "#FBF5E6"       # paper, for the tag, the notebook and the light card; a neutral, not a brand or label color
SEV3 = "#F29173"        # the app's color for severity 3 (RATING_COLORS in cards/sources.py)
MUTED = "#615E78"
HX, HY, HR = art.HEAD
FIST = (1105, 95)       # centre of the raised front arm's fist, in the logo's 1296 box
GAP = art.GAP
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

FONTS = f"""
@font-face {{ font-family: Mulish; src: url("{ROOT}/video/src/assets/fonts/Mulish-latin.woff2") format("woff2"); font-weight: 200 1000; }}
@font-face {{ font-family: Raleway; src: url("{ROOT}/video/src/assets/fonts/Raleway-Bold.woff2") format("woff2"); font-weight: 700; }}
@font-face {{ font-family: Raleway; src: url("{ROOT}/video/src/assets/fonts/Raleway-ExtraBold.woff2") format("woff2"); font-weight: 800; }}
body {{ margin: 0 }}
svg text {{ font-family: 'Raleway', sans-serif; font-weight: 800 }}
"""
RAL = "font-family: 'Raleway', sans-serif; font-weight: 800"


# ---------------------------------------------------------------------------------------------------------------
# The rider and its props, in the logo's 1296 box
# ---------------------------------------------------------------------------------------------------------------

def _paths():
    """The shipped generator's rider as a list of <path> elements: three sidewalk segments, then the rider."""
    return re.findall(r"<path[^>]*/>", art.rider(True))


def body(fg, sidewalk=False, sketch=None):
    """The rider in `fg`. `sidewalk` adds the logo's three segments in their own colors. `sketch` (a paper color)
    draws the rider as an outline instead: strokes first, then the fills over them, so no line crosses the figure."""
    p = _paths()
    out = ""
    if sidewalk:
        out += "".join(f'<g fill="{c}">{d}</g>' for c, d in zip((GREEN, SAND, ORANGE), p[:3]))
    who = "".join(p[3:])
    if sketch:
        return (out + f'<g fill="{fg}" stroke="{fg}" stroke-width="36" stroke-linejoin="round">{who}</g>'
                f'<g fill="{sketch}">{who}</g>')
    return out + f'<g fill="{fg}">{who}</g>'


def _barrel(fill, edge):
    """One binocular barrel pointing to +x (the shipped badge's outline)."""
    return (f'<path fill="{fill}" stroke="{edge}" stroke-width="{GAP}" stroke-linejoin="round" paint-order="stroke" '
            'd="M0,-26 H44 V-44 Q44,-56 56,-56 H128 Q140,-56 140,-44 V-42 L226,-48 V-54 H262 Q274,-54 274,-42 '
            'V42 Q274,54 262,54 H226 V48 L140,42 V44 Q140,56 128,56 H56 Q44,56 44,44 V26 H0 Z"/>')


def binoculars(fg, edge, far, scale=1.2):
    """Binoculars at the eye, pointing right and a little up; the far barrel in `far`."""
    return (f'<g transform="translate({HX + HR - 14:.1f} {HY - 2:.1f}) rotate(-7) scale({scale})">'
            f'<g transform="translate(16 -40)">{_barrel(far, edge)}</g>{_barrel(fg, edge)}'
            f'<rect x="240" y="-42" width="14" height="84" rx="6" fill="{far}"/></g>')


def boonie(edge, fill=SAND, band=SAND_DARK, cord=SAND_DARK):
    """The shipped soft sun hat (never a pith helmet), with the outline, fill and band colors open so it also works
    on paper and on yellow. The cord trails to -x."""
    o = f'stroke="{edge}" stroke-width="{GAP}" stroke-linejoin="round" paint-order="stroke"'
    return (f'<g transform="translate({HX:.1f} {HY:.1f}) rotate(-6) scale({art.HAT_SCALE})">'
            f'<path d="M-70,-40 C-112,10 -112,62 -84,96" fill="none" stroke="{cord}" stroke-width="12" '
            f'stroke-linecap="round"/><circle cx="-82" cy="100" r="15" fill="{cord}"/>'
            f'<path fill="{fill}" {o} d="M-98,-52 C-102,-122 -70,-158 0,-158 C70,-158 102,-122 98,-52 Z"/>'
            f'<path fill="{band}" d="M-99,-84 C-60,-72 60,-72 99,-84 L98,-52 H-98 Z"/>'
            f'<path fill="{fill}" {o} d="M-196,-22 C-150,-62 -80,-66 0,-66 C80,-66 150,-62 196,-22 '
            'C150,-30 80,-34 0,-34 C-80,-34 -150,-30 -196,-22 Z"/></g>')


def magnifier(fg, edge, lens):
    """A magnifying glass held up in the front fist, lens ahead of the rider (+x) and above the eye line."""
    fx, fy = FIST
    cx, cy, r = fx + 170, fy - 215, 150
    k = (r - 10) / math.hypot(cx - fx, cy - fy)
    ex, ey = cx - (cx - fx) * k, cy - (cy - fy) * k   # where the handle meets the ring
    return (f'<line x1="{fx}" y1="{fy + 30}" x2="{ex:.0f}" y2="{ey:.0f}" stroke="{edge}" stroke-width="{52 + 2 * GAP}" '
            f'stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="{edge}" stroke="{edge}" '
            f'stroke-width="{2 * GAP}"/>'
            f'<line x1="{fx}" y1="{fy + 30}" x2="{ex:.0f}" y2="{ey:.0f}" stroke="{fg}" stroke-width="52" '
            f'stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="{r - 22}" fill="{lens}" stroke="{fg}" '
            f'stroke-width="44"/>'
            f'<path d="M{cx - 70},{cy - 20} A74,74 0 0 1 {cx - 10},{cy - 72}" fill="none" stroke="{WHITE}" '
            f'stroke-width="18" stroke-linecap="round" opacity="0.9"/>'
            f'<circle cx="{fx}" cy="{fy}" r="50" fill="{fg}"/>')


def notebook(fg, edge, paper):
    """A small field notebook held up in the front fist, ahead of the rider, with a pencil across it."""
    fx, fy = FIST
    lines = "".join(f'<line x1="-66" y1="{y}" x2="66" y2="{y}" stroke="{fg}" stroke-width="12" stroke-linecap="round" '
                    'opacity="0.55"/>' for y in (-60, -18, 24))
    return (f'<g transform="translate({fx + 96} {fy - 120}) rotate(14)">'
            f'<rect x="-110" y="-140" width="220" height="280" rx="22" fill="{paper}" stroke="{fg}" stroke-width="30"/>'
            f'<rect x="-110" y="-140" width="220" height="62" rx="22" fill="{fg}"/>{lines}</g>'
            f'<circle cx="{fx}" cy="{fy}" r="50" fill="{fg}" stroke="{edge}" stroke-width="{GAP}"/>')


def flag(fg, edge, cloth):
    """A pennant on a pole in the front fist, as in the brand's flag mark: the pole is ahead of the rider and the
    cloth trails behind (-x), above the hat."""
    fx, fy = FIST
    tx, ty = fx + 52, fy - 470
    return (f'<path d="M{tx},{ty} C{tx - 120},{ty - 40} {tx - 200},{ty + 70} {tx - 330},{ty + 40} '
            f'C{tx - 250},{ty + 110} {tx - 180},{ty + 150} {tx - 22},{ty + 170} Z" fill="{cloth}" stroke="{edge}" '
            f'stroke-width="{GAP}" stroke-linejoin="round" paint-order="stroke"/>'
            f'<line x1="{fx - 4}" y1="{fy + 34}" x2="{tx}" y2="{ty - 18}" stroke="{fg}" stroke-width="30" '
            f'stroke-linecap="round"/><circle cx="{tx}" cy="{ty - 26}" r="24" fill="{fg}"/>'
            f'<circle cx="{fx}" cy="{fy}" r="50" fill="{fg}"/>')


# viewBoxes that hold the rider with each prop (x, y, w, h)
VB = {"binoculars": (380, -110, 1010, 1040), "magnifier": (380, -300, 1020, 1230), "notebook": (380, -200, 960, 1130),
      "flag": (380, -430, 860, 1360), "none": (380, -110, 880, 1040)}


def figure(x, y, w, h, prop, fg=WHITE, edge=NAVY, far=SOFT, hat=None, sidewalk=False, sketch=None, vb=None):
    """A nested <svg> at (x, y, w, h) of the rider with one prop. `edge` is the color that outlines props (the
    background on navy; navy on paper). `hat` is the boonie's (edge, fill, band, cord) or None for the default."""
    props = {"binoculars": lambda: binoculars(sketch or fg, fg if sketch else edge, far),
             "magnifier": lambda: magnifier(fg, edge, far), "notebook": lambda: notebook(fg, edge, far),
             "flag": lambda: flag(fg, edge, far), "none": lambda: ""}[prop]()
    box = vb or (VB[prop] if not sidewalk else (110, VB[prop][1], VB[prop][0] + VB[prop][2] - 110, 1290))
    return (f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{" ".join(map(str, box))}" overflow="visible">'
            f'{body(fg, sidewalk, sketch)}{props}{boonie(*(hat or (edge,)))}</svg>')


# ---------------------------------------------------------------------------------------------------------------
# Five logos, each an 800 x 800 design that `scaled()` places at any size
# ---------------------------------------------------------------------------------------------------------------

def _ring_sector(cx, cy, r0, r1, a0, a1):
    """An annular sector between radii r0 < r1 and angles a0 < a1 (degrees, clockwise from +x)."""
    def pt(r, a):
        return f"{cx + r * math.cos(math.radians(a)):.1f},{cy + r * math.sin(math.radians(a)):.1f}"
    return (f"M{pt(r1, a0)} A{r1},{r1} 0 0 1 {pt(r1, a1)} L{pt(r0, a1)} A{r0},{r0} 0 0 0 {pt(r0, a0)} Z")


def logo_1(number=None):
    """Field patch: a round embroidered patch. Sand merrowed edge and stitching, "WILD FINDS" on the top arc, the
    rider in the sun hat with binoculars, and the logo's three sidewalk colors as the ground arc."""
    tiles = "".join(f'<path d="{_ring_sector(400, 400, 262, 322, a0, a1)}" fill="{c}"/>'
                    for c, a0, a1 in ((ORANGE, 38, 68), (SAND, 72, 108), (GREEN, 112, 142)))
    return (f'<svg viewBox="0 0 800 800" width="800" height="800"><circle cx="400" cy="400" r="392" fill="{SAND}"/>'
            f'<circle cx="400" cy="400" r="368" fill="{NAVY}"/>'
            f'<circle cx="400" cy="400" r="346" fill="none" stroke="{SAND}" stroke-width="5" stroke-dasharray="15 10" '
            'stroke-linecap="round"/>'
            '<path id="l1arc" d="M156,400 A244,244 0 0 1 644,400" fill="none"/>'
            f'<text font-size="80" letter-spacing="8" fill="{WHITE}"><textPath href="#l1arc" startOffset="50%" '
            'text-anchor="middle">WILD FINDS</textPath></text>'
            f'{tiles}{figure(196, 262, 372, 384, "binoculars")}</svg>')


def logo_2(number=1):
    """Sighting tag: a paper hang tag on twine with a navy top, the rider with a magnifying glass, and a find number."""
    shape = "M250,120 H550 L620,190 V720 Q620,750 590,750 H210 Q180,750 180,720 V190 Z"
    return (f'<svg viewBox="0 0 800 800" width="800" height="800"><defs><clipPath id="l2clip"><path d="{shape}"/>'
            '</clipPath></defs><g transform="rotate(-7 400 400)">'
            f'<path d="M392,186 C330,110 420,40 380,-60 M408,186 C460,120 400,40 470,-60" fill="none" '
            f'stroke="{SAND_DARK}" stroke-width="9" stroke-linecap="round"/>'
            f'<path d="{shape}" fill="{CREAM}"/><g clip-path="url(#l2clip)"><rect x="170" y="110" width="460" '
            f'height="138" fill="{NAVY}"/><rect x="170" y="248" width="460" height="10" fill="{SAND}"/></g>'
            f'<circle cx="400" cy="186" r="38" fill="{SAND}"/><circle cx="400" cy="186" r="19" fill="#E9E7EF"/>'
            f'<path d="M392,186 C380,170 372,160 366,148 M408,186 C420,170 426,160 432,148" fill="none" '
            f'stroke="{SAND_DARK}" stroke-width="9" stroke-linecap="round"/>'
            f'{figure(226, 262, 356, 356, "magnifier", fg=NAVY, edge=CREAM, far="#DCEBF7", hat=(NAVY,))}'
            f'<text x="400" y="668" text-anchor="middle" font-size="71" letter-spacing="3" fill="{NAVY}">WILD FINDS'
            f'</text><line x1="214" y1="716" x2="330" y2="716" stroke="{NAVY}" stroke-width="4"/>'
            f'<line x1="470" y1="716" x2="586" y2="716" stroke="{NAVY}" stroke-width="4"/>'
            f'<text x="400" y="729" text-anchor="middle" font-size="36" letter-spacing="2" fill="{NAVY}">No. {number}'
            '</text></g></svg>')


def wordmark(size, color=WHITE, edge=NAVY, one_line=False):
    """The lowercase wordmark with the rider standing in for the i of "finds": the head is the dot, and the
    binoculars look out over the n. HTML, since the letters set themselves around the figure."""
    h = size * 1.14
    w = h * 700 / 1010
    rider = (f'<svg viewBox="374 -92 700 1010" width="{w:.0f}" height="{h:.0f}" overflow="visible" role="img" '
             'aria-label="i" style="overflow: visible; flex: none; margin: 0 '
             f'{size * 0.13:.0f}px 0 {size * 0.13:.0f}px">{body(color)}{binoculars(color, edge, SOFT)}{boonie(edge)}</svg>')
    finds = f'<div style="display: flex; align-items: baseline">f{rider}nds</div>'
    lines = (f'<div style="display: flex; align-items: baseline; gap: {size * 0.26:.0f}px"><div>wild</div>{finds}</div>'
             if one_line else f'<div>wild</div><div style="margin-top: {size * 0.02:.0f}px">{finds}</div>')
    return (f'<div style="{RAL}; font-size: {size}px; line-height: 1; color: {color}; white-space: nowrap; '
            f'display: flex; flex-direction: column; letter-spacing: {-size * 0.01:.1f}px">{lines}</div>')


def logo_3(number=None):
    """Wordmark: "wild finds" in lowercase Raleway on a navy plate, the rider as the i of "finds"."""
    return (f'<div style="width: 800px; height: 800px; display: flex; align-items: center; justify-content: center">'
            f'<div style="background: {NAVY}; border-radius: 64px; padding: 34px 58px 64px 58px">{wordmark(196)}</div>'
            '</div>')


def logo_4(number=1):
    """Field notebook: a ruled, spiral-bound reporter's notebook page. The rider is drawn as a pen outline, holding
    a notebook; "WILD FINDS" is lettered at the top and the find number is circled by hand."""
    rules = "".join(f'<line x1="150" y1="{y}" x2="650" y2="{y}" stroke="{SOFT}" stroke-width="3"/>'
                    for y in range(250, 720, 46))
    rings = "".join(f'<circle cx="{x}" cy="172" r="11" fill="{NAVY}"/><rect x="{x - 7}" y="96" width="14" height="80" '
                    f'rx="7" fill="{NAVY}"/>' for x in range(190, 630, 42))
    return (f'<svg viewBox="0 0 800 800" width="800" height="800"><g transform="rotate(4 400 400)">'
            f'<rect x="150" y="126" width="500" height="610" rx="26" fill="{CREAM}"/>{rules}'
            f'<line x1="214" y1="200" x2="214" y2="736" stroke="{ORANGE}" stroke-width="3" opacity="0.7"/>{rings}'
            f'<text x="236" y="240" font-size="21" letter-spacing="5" fill="{MUTED}">FIELD NOTES</text>'
            f'<text x="234" y="326" font-size="86" letter-spacing="2" fill="{NAVY}">WILD</text>'
            f'<text x="234" y="414" font-size="86" letter-spacing="2" fill="{NAVY}">FINDS</text>'
            f'{figure(300, 398, 330, 330, "notebook", fg=NAVY, edge=CREAM, far=WHITE, hat=(NAVY,), sketch=CREAM)}'
            f'<g transform="rotate(-8 262 600)"><ellipse cx="266" cy="596" rx="62" ry="40" fill="none" stroke="{ORANGE}" '
            f'stroke-width="5"/><text x="266" y="611" text-anchor="middle" font-size="40" fill="{NAVY}" '
            f'style="font-family: \'Bradley Hand\', \'Marker Felt\', cursive; font-weight: 700">no. {number}</text></g>'
            '</g></svg>')


def logo_5(number=None):
    """Sticker: a die-cut scalloped seal in the logo's yellow with a white edge, tilted. The rider raises a pennant
    (as in the brand's flag mark) over a navy "WILD FINDS" ribbon."""
    lobes = "".join(f'<circle cx="{400 + 296 * math.cos(2 * math.pi * i / 18):.1f}" '
                    f'cy="{390 + 296 * math.sin(2 * math.pi * i / 18):.1f}" r="62"/>' for i in range(18))
    seal = f'<circle cx="400" cy="390" r="310"/>{lobes}'
    ribbon = "M96,520 H704 L672,585 L704,650 H96 L128,585 Z"
    return (f'<svg viewBox="0 0 800 800" width="800" height="800"><g transform="rotate(-8 400 400)">'
            f'<g fill="{WHITE}" stroke="{WHITE}" stroke-width="34" stroke-linejoin="round">{seal}<path d="{ribbon}"/></g>'
            f'<g fill="{YELLOW}">{seal}</g>'
            f'<circle cx="400" cy="390" r="286" fill="none" stroke="{NAVY}" stroke-width="5" stroke-dasharray="3 13" '
            'stroke-linecap="round"/>'
            f'{figure(232, 74, 330, 520, "flag", fg=NAVY, edge=YELLOW, far=ORANGE, hat=(NAVY, WHITE, NAVY, NAVY))}'
            f'<path d="{ribbon}" fill="{NAVY}"/>'
            f'<text x="400" y="617" text-anchor="middle" font-size="92" letter-spacing="5" fill="{WHITE}">WILD FINDS'
            '</text></g></svg>')


LOGOS = {1: logo_1, 2: logo_2, 3: logo_3, 4: logo_4, 5: logo_5}


def scaled(n, px, number=1, style=""):
    """Logo `n` in a px-square box (the 800 design, scaled)."""
    return (f'<div style="width: {px}px; height: {px}px; flex: none; {style}"><div style="width: 800px; height: 800px; '
            f'transform: scale({px / 800:.4f}); transform-origin: 0 0">{LOGOS[n](number)}</div></div>')


def logo_page(n):
    """The 800 x 800 presentation page for logo `n`, on a neutral gray."""
    return page(f"Wild Finds logo {n}", f'<div style="width: 800px; height: 800px; background: #DEDCE6">'
                f'<div style="filter: drop-shadow(0 6px 10px rgba(45,42,63,0.28))">{scaled(n, 800)}</div></div>')


# ---------------------------------------------------------------------------------------------------------------
# Cards
# ---------------------------------------------------------------------------------------------------------------

FINDS = {
    "": dict(crop="cards/cache/west-chester-pa/24958.png", size=(1400, 933), marker=(0.5, 0.5005359056806002),
             scale=1102.0 / 1400, headline="Parked on<br>the sidewalk", place="West Chester, PA",
             date="Photo Jul 2024", link="sidewalk-west-chester.cs.washington.edu/label/24958",
             credit="Image © Google Street View", number=1),
    "-seattle": dict(crop="cards/cache/seattle-wa/984.png", size=(1078, 719), marker=(0.5, 0.4993045897079277),
                     scale=1325.4 / 1078, headline="A trailer<br>in the way", place="Seattle, Washington",
                     date="Photo Sep 2018", link="sea.projectsidewalk.org/label/984",
                     credit="Image © Google Street View", number=2),
}


def photo(d, x, y, w, h, mx, my):
    """The photo band at (x, y, w, h) with the marker at card point (mx, my), the callout chip above it and the
    leader between them, exactly as `whose-route` draws them. The marker sits on the label's recorded click point
    (`d['marker']`, a fraction of the crop): the photo is placed around it, never the other way."""
    iw, ih = d["size"][0] * d["scale"], d["size"][1] * d["scale"]
    il, it = (mx - x) - d["marker"][0] * iw, (my - y) - d["marker"][1] * ih
    assert il <= 0 and it <= 0 and il + iw >= w and it + ih >= h, "the photo does not cover its band"
    bx, by = mx - x, my - y
    dot = ("width: 38px; height: 38px; background: transparent; color: #615E78; border: 2px solid #615E78; "
           "font-size: 17px; opacity: 0.85; box-sizing: border-box; border-radius: 50%; display: flex; "
           f"align-items: center; justify-content: center; {RAL}; line-height: 1; flex: none")
    return (f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; overflow: hidden">'
            f'<img src="{ROOT}/{d["crop"]}" alt="Label photo" style="position: absolute; left: {il:.1f}px; '
            f'top: {it:.1f}px; width: {iw:.1f}px; height: {ih:.1f}px; max-width: none">'
            f'<div style="position: absolute; left: {bx - 42}px; top: {by - 42}px; width: 84px; height: 84px; '
            'box-sizing: border-box; border: 5px solid #FFFFFF; border-radius: 50%"></div>'
            f'<img src="{ROOT}/video/src/assets/icons/Obstacle_small.svg" alt="Obstacle in path marker" '
            f'style="position: absolute; left: {bx - 32}px; top: {by - 32}px; width: 64px; height: 64px">'
            f'<div style="position: absolute; left: {bx - 2.5}px; top: {by - 164}px; width: 5px; height: 122px; '
            'background: #FFFFFF"></div>'
            f'<div style="position: absolute; left: {bx - 250}px; top: {by - 236}px; min-width: 500px; height: 84px; '
            'padding: 0 32px; box-sizing: border-box; background: #FFFFFF; color: #2D2A3F; border-radius: 42px; '
            'display: flex; align-items: center; justify-content: center; gap: 18px; font-size: 30px; '
            'font-weight: 700; white-space: nowrap"><div>Obstacle in path</div><div role="img" '
            'aria-label="Severity 3 of 3" style="display: flex; align-items: center; gap: 8px; flex: none">'
            f'<div style="{dot}">1</div><div style="{dot}">2</div>'
            f'<div style="width: 62px; height: 62px; background: {SEV3}; color: #2D2A3F; border: 4px solid #2D2A3F; '
            f'font-size: 32px; box-sizing: border-box; border-radius: 50%; display: flex; align-items: center; '
            f'justify-content: center; {RAL}; line-height: 1; flex: none">3</div></div></div></div>')


def headline(d, top, size=96, left=56, color=WHITE):
    return (f'<div style="position: absolute; left: {left}px; top: {top}px; {RAL}; font-size: {size}px; '
            f'line-height: 0.98; white-space: nowrap; color: {color}">{d["headline"]}</div>')


def facts(d, top, color=WHITE, soft=SOFT, right=56):
    """The whose-route facts column: place, severity, reviewer, photo date."""
    return (f'<div style="position: absolute; right: {right}px; top: {top}px; text-align: right; display: flex; '
            f'flex-direction: column; gap: 10px; white-space: nowrap; color: {color}">'
            f'<div style="{RAL}; font-size: 34px">{d["place"]}</div>'
            '<div style="font-size: 28px; font-weight: 700">Severity 3 of 3</div>'
            f'<div style="font-size: 22px; color: {soft}">Confirmed by a reviewer</div>'
            f'<div style="font-size: 22px; color: {soft}">{d["date"]}</div></div>')


def footer(d, logo="white", top=940, color=WHITE, soft=SOFT):
    """The logo (96 px tall) with the link and the photo credit. `logo` is white, navy or color."""
    src = {"white": f"{ROOT}/cards/assets/logo-horizontal-white.svg", "navy": "assets/logo-horizontal-navy.svg",
           "color": "assets/logo-horizontal-color.svg"}[logo]
    return (f'<img src="{src}" alt="Project Sidewalk" style="position: absolute; left: 44px; top: {top}px; height: 96px">'
            f'<div style="position: absolute; right: 56px; top: {top + 33}px; text-align: right; display: flex; '
            f'flex-direction: column; gap: 6px; color: {color}"><div style="font-size: 22px; font-weight: 700; '
            f'white-space: nowrap">{d["link"]}</div><div style="font-size: 18px; color: {soft}; white-space: nowrap">'
            f'{d["credit"]}</div></div>')


def pill(d, left, top, bg, color, border):
    """"FIND No. N", the series number, as a small pill."""
    return (f'<div style="position: absolute; left: {left}px; top: {top}px; height: 44px; padding: 0 20px; '
            f'box-sizing: border-box; border-radius: 22px; background: {bg}; color: {color}; border: 2.5px solid '
            f'{border}; display: flex; align-items: center; {RAL}; font-size: 21px; letter-spacing: 2.5px; '
            f'white-space: nowrap">FIND No. {d["number"]}</div>')


SHADOW = "filter: drop-shadow(0 4px 8px rgba(0,0,0,0.45));"


def card_1(d):
    """Field patch on the classic navy card: the round patch in the photo's top left corner, a "FIND No." pill on
    the seam. Everything else is the shipped layout."""
    return (photo(d, 0, 0, 1080, 680, 540, 340)
            + f'<div style="position: absolute; left: 20px; top: 20px; {SHADOW}">{scaled(1, 220)}</div>'
            + pill(d, 56, 658, NAVY, SAND, SAND) + headline(d, 726, 92) + facts(d, 736) + footer(d, top=944))


def card_2(d):
    """Specimen plate: a light paper card. The photo is mounted in a white frame with the sighting tag hanging over
    its corner; the facts are a ruled field record; all type is navy."""
    def row(label, value, style):
        return (f'<div style="display: flex; align-items: baseline; justify-content: space-between; padding: 9px 0 8px; '
                f'border-top: 2px solid rgba(45,42,63,0.22)"><div style="font-size: 14px; font-weight: 800; '
                f'letter-spacing: 2.5px; color: {MUTED}">{label}</div><div style="{style}">{value}</div></div>')
    sev = (f'<span style="display: inline-block; width: 20px; height: 20px; border-radius: 50%; background: {SEV3}; '
           f'border: 2.5px solid {NAVY}; box-sizing: border-box; margin-right: 9px; vertical-align: -2px"></span>'
           'Severity 3 of 3')
    record = (f'<div style="position: absolute; right: 56px; top: 690px; width: 392px; color: {NAVY}; white-space: nowrap">'
              + row("PLACE", d["place"], f"{RAL}; font-size: 27px")
              + row("RATING", sev, "font-size: 25px; font-weight: 800")
              + row("REVIEW", "Confirmed by a reviewer", "font-size: 21px; font-weight: 600")
              + row("DATE", d["date"], "font-size: 21px; font-weight: 600")
              + '<div style="border-top: 2px solid rgba(45,42,63,0.22)"></div></div>')
    return (f'<div style="position: absolute; inset: 0; background: {CREAM}"></div>'
            '<div style="position: absolute; left: 34px; top: 34px; width: 1012px; height: 612px; background: #FFFFFF; '
            'box-shadow: 0 3px 10px rgba(45,42,63,0.28)"></div>'
            + photo(d, 44, 44, 992, 592, 540, 340)
            + f'<div style="position: absolute; left: -38px; top: -40px; filter: drop-shadow(0 4px 7px rgba(45,42,63,0.4))">'
            f'{scaled(2, 330, d["number"])}</div>'
            + headline(d, 688, 88, color=NAVY) + record
            + footer(d, "color", top=946, color=NAVY, soft=MUTED))


def card_3(d):
    """Masthead: a navy title strip across the top carries the one-line wordmark and the find number, like a
    column's standing head. The photo sits under it, untouched by any badge."""
    return (f'<div style="position: absolute; left: 0; top: 0; width: 1080px; height: 128px; background: {NAVY}"></div>'
            f'<div style="position: absolute; left: 52px; top: 14px">{wordmark(92, one_line=True)}</div>'
            f'<div style="position: absolute; right: 56px; top: 42px; height: 48px; padding: 0 22px; border-radius: 24px; '
            f'border: 2.5px solid {SAND}; color: {SAND}; display: flex; align-items: center; {RAL}; font-size: 23px; '
            f'letter-spacing: 2.5px; box-sizing: border-box">FIND No. {d["number"]}</div>'
            + photo(d, 0, 128, 1080, 584, 540, 432)
            + headline(d, 738, 88) + facts(d, 744) + footer(d, top=950))


def card_4(d):
    """Notebook spine: a paper strip down the photo's left edge, punched and ring-bound like the field notebook,
    with the rider at the top looking into the photo, "WILD FINDS" lettered up the spine and the find number at
    the foot. The badge never sits on the photo."""
    rings = "".join(f'<circle cx="30" cy="{y}" r="9" fill="{NAVY}"/><rect x="-12" y="{y - 6}" width="44" height="12" '
                    f'rx="6" fill="{NAVY}"/>' for y in range(34, 680, 51))
    spine = (f'<svg viewBox="0 0 150 680" width="150" height="680" style="position: absolute; left: 0; top: 0">'
             f'<rect width="150" height="680" fill="{CREAM}"/>{rings}'
             f'<line x1="52" y1="0" x2="52" y2="680" stroke="{ORANGE}" stroke-width="2" opacity="0.6"/>'
             f'{figure(33, 14, 112, 116, "binoculars", fg=NAVY, edge=CREAM, far=MUTED, hat=(NAVY,), vb=(380, -110, 1010, 1040))}'
             f'<text transform="translate(122 560) rotate(-90)" font-size="60" letter-spacing="3" fill="{NAVY}">'
             'WILD FINDS</text>'
             f'<g transform="rotate(-8 100 620)"><ellipse cx="100" cy="618" rx="40" ry="29" fill="none" stroke="{ORANGE}" '
             f'stroke-width="3.5"/><text x="100" y="628" text-anchor="middle" font-size="29" fill="{NAVY}" '
             f'style="font-family: \'Bradley Hand\', \'Marker Felt\', cursive; font-weight: 700">no. {d["number"]}</text></g>'
             '</svg>')
    return (photo(d, 150, 0, 930, 680, 615, 340) + spine
            + headline(d, 712) + facts(d, 726) + footer(d))


def card_5(d):
    """Sticker on yellow: the panel under the photo is the logo's yellow with navy type, and the die-cut sticker is
    slapped on the photo's top left corner. The loudest of the five."""
    return (f'<div style="position: absolute; inset: 0; background: {YELLOW}"></div>'
            + photo(d, 0, 0, 1080, 680, 540, 340)
            + f'<div style="position: absolute; left: 2px; top: 0px; {SHADOW}">{scaled(5, 256)}</div>'
            + pill(d, 56, 658, NAVY, WHITE, NAVY)
            + headline(d, 726, 92, color=NAVY) + facts(d, 736, color=NAVY, soft="#4A475C")
            + footer(d, "navy", top=944, color=NAVY, soft="#4A475C"))


CARDS = {1: card_1, 2: card_2, 3: card_3, 4: card_4, 5: card_5}
SEATTLE_TOO = (1, 2, 3, 4, 5)   # every design is also rendered on the Seattle find, to show it generalizes


def card_page(n, d):
    return page(f"Wild Finds card {n}", '<div style="width: 1080px; height: 1080px; position: relative; overflow: hidden; '
                f"font-family: 'Mulish', sans-serif; font-variant-numeric: lining-nums; background: {NAVY}; "
                f'color: {WHITE}">{CARDS[n](d)}</div>')


def page(title, inner):
    return (f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>{title}</title>\n<style>{FONTS}'
            f'</style>\n</head>\n<body>\n{inner}\n</body>\n</html>\n')


def shoot(html, png, w, h):
    """Renders `html` to `png` at w x h with the card pipeline's Chrome flags."""
    with tempfile.TemporaryDirectory() as profile:
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                        f"--window-size={w},{h}", "--virtual-time-budget=8000", f"--user-data-dir={profile}",
                        f"--screenshot={png}", html.resolve().as_uri()], capture_output=True, timeout=90, check=True)


def assets():
    """Copies of the horizontal logo for light backgrounds: the color one from SidewalkDesign, and a navy one made
    from the cards' white logo (on yellow, the color logo's yellow segment would vanish)."""
    out = HERE / "assets"
    out.mkdir(exist_ok=True)
    (out / "logo-horizontal-color.svg").write_text(
        (art.DESIGN / "Logos/Logo_Horizontal/v2/PS_Logo_Horizontal.svg").read_text())
    (out / "logo-horizontal-navy.svg").write_text(
        (REPO / "cards/assets/logo-horizontal-white.svg").read_text().replace("#FFFFFF", NAVY))


if __name__ == "__main__":
    only = sys.argv[1] if len(sys.argv) > 1 else ""
    assets()
    jobs = [(f"logo-{n}", logo_page(n), 800) for n in LOGOS]
    jobs += [(f"card-{n}{suffix}", card_page(n, d), 1080) for suffix, d in FINDS.items() for n in CARDS
             if not suffix or n in SEATTLE_TOO]
    for name, html, size in jobs:
        if not name.startswith(only):
            continue
        (HERE / f"{name}.html").write_text(html)
        shoot(HERE / f"{name}.html", HERE / f"{name}.png", size, size)
        if name.startswith("logo"):   # the same mark at feed size, 120 px wide
            subprocess.run(["sips", "-z", "120", "120", str(HERE / f"{name}.png"), "--out",
                            str(HERE / f"{name}@feed.png")], capture_output=True, check=True)
        print(HERE / f"{name}.png")
