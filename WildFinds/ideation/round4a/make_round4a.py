#!/usr/bin/env python3
"""Round 4a of the Wild Finds branding: five safari-themed whole-card concepts (A1-A5), for comparison only.

Jon disliked every earlier card and asked for a safari feel: exciting, action-packed, "or like a polaroid". Each
card here is a different take on a SIGHTING (a camera, a field guide, a map), never a hunt: the rider wears the
boonie, nothing is "bagged", and the barrier itself is shown straight.

Built on round 2's drawing code (`photo()`, `headline()`, `page()`, `shoot()`, `FINDS`) and round 3's Patch E
(`patch_e(number)`), both imported, not copied. `photo()` places the crop around the label's recorded click point,
so the marker is always on that point; a card only chooses the band's box.

Fonts: Raleway 800 and Mulish (the brand's), plus two OFL Google fonts vendored in `fonts/`: Caveat (handwriting,
A1 and A4) and Barlow Condensed (camera readouts in A2, the poster type in A5).

Usage:
    python3 series/review/wild-finds-round4a/make_round4a.py          # writes every .html and .png beside this file
    python3 series/review/wild-finds-round4a/make_round4a.py cardA3   # only the outputs whose name starts with this
"""
import importlib.util
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("make_round3", HERE.parent / "wild-finds-round3/make_round3.py")
r3 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(r3)
r2 = r3.r2

NAVY, WHITE, SOFT, SAND, SAND_DARK = r2.NAVY, r2.WHITE, r2.SOFT, r2.SAND, r2.SAND_DARK
CREAM, MUTED, RAL, ORANGE, GREEN = r2.CREAM, r2.MUTED, r2.RAL, r2.ORANGE, r2.GREEN
PAPER = "#FDFBF4"   # instant-film white: a hair warmer than #FFF so the print reads as paper on navy
LOGO_WHITE = f"{r2.ROOT}/cards/assets/logo-horizontal-white.svg"
LOGO_NAVY = "../wild-finds-round2/assets/logo-horizontal-navy.svg"

FONTS = """<style>
@font-face { font-family: Caveat; src: url("fonts/Caveat.ttf") format("truetype"); font-weight: 400 700; }
@font-face { font-family: BarlowC; src: url("fonts/BarlowCondensed-SemiBold.ttf") format("truetype"); font-weight: 600; }
@font-face { font-family: BarlowC; src: url("fonts/BarlowCondensed-ExtraBoldItalic.ttf") format("truetype");
             font-weight: 800; font-style: italic; }
</style>"""
HAND = "font-family: 'Caveat', cursive; font-weight: 700"
READOUT = "font-family: 'BarlowC', sans-serif; font-weight: 600"
POSTER = "font-family: 'BarlowC', sans-serif; font-weight: 800; font-style: italic"
SHADOW = "filter: drop-shadow(0 4px 8px rgba(0,0,0,0.45));"


# ---------------------------------------------------------------------------------------------------------------
# Shared pieces
# ---------------------------------------------------------------------------------------------------------------

def patch(d, px, left, top, rotate=0, shadow=SHADOW):
    """Patch E for this find's number, `px` wide with its top left at (left, top). Round 3's `scaled()` calls the
    patch with no arguments, so it cannot carry the number; this one can."""
    return (f'<div style="position: absolute; left: {left}px; top: {top}px; width: {px}px; height: {px}px; '
            f'transform: rotate({rotate}deg); {shadow}"><div style="width: 800px; height: 800px; '
            f'transform: scale({px / 800:.4f}); transform-origin: 0 0">{r3.patch_e(d["number"])}</div></div>')


def one_line(d):
    """The find's headline on one line."""
    return d["headline"].replace("<br>", " ")


def when(d):
    """The photo's month and year without the word Photo ("Jul 2024"), for layouts that label the field."""
    return d["date"].replace("Photo ", "")


def sev_dot(size=20, border=NAVY):
    """A filled dot in the logo's orange, the cards' own severity mark outside the callout chip."""
    return (f'<span style="display: inline-block; width: {size}px; height: {size}px; border-radius: 50%; '
            f'background: {ORANGE}; border: 2.5px solid {border}; box-sizing: border-box; margin-right: 9px; '
            'vertical-align: -2px"></span>')


def link_credit(d, top, side, color, soft, **pos):
    """The label link over the image credit, aligned to `side`; `pos` overrides the 48 px edge offset."""
    edge = pos.get("edge", 48)
    return (f'<div style="position: absolute; {side}: {edge}px; top: {top}px; text-align: {side}; display: flex; '
            f'flex-direction: column; gap: 6px; color: {color}"><div style="font-size: 22px; font-weight: 700; '
            f'white-space: nowrap">{d["link"]}</div><div style="font-size: 18px; color: {soft}; white-space: nowrap">'
            f'{d["credit"]}</div></div>')


# ---------------------------------------------------------------------------------------------------------------
# A1 · Polaroid on the field board
# ---------------------------------------------------------------------------------------------------------------

def card_a1(d):
    """A1 · The photo as a taped-up instant print on a navy field board, with a handwritten caption on the film's
    white strip, a pinned field note for the facts, and the patch sewn on beside it."""
    tape = ("position: absolute; width: 170px; height: 46px; background: rgba(250,214,138,0.92); "
            "box-shadow: 0 2px 3px rgba(0,0,0,0.25)")
    polaroid = (
        f'<div style="position: absolute; left: 42px; top: 58px; width: 716px; height: 800px; background: {PAPER}; '
        'transform: rotate(-4deg); box-shadow: 0 10px 22px rgba(0,0,0,0.5)">'
        + r2.photo(d, 30, 30, 656, 580, 358, 330)
        + f'<div style="position: absolute; left: 0; right: 0; top: 618px; text-align: center; {HAND}; '
        f'font-size: 80px; line-height: 1; color: {NAVY}; white-space: nowrap">{one_line(d)}</div>'
        f'<div style="position: absolute; left: 0; right: 0; top: 712px; text-align: center; {HAND}; font-weight: 500; '
        f'font-size: 44px; line-height: 1; color: {MUTED}; white-space: nowrap">{d["place"]} &middot; '
        f'{when(d)}</div>'
        f'<div style="{tape}; left: -58px; top: 4px; transform: rotate(-40deg)"></div>'
        f'<div style="{tape}; right: -58px; top: 4px; transform: rotate(40deg)"></div></div>')
    note = (
        f'<div style="position: absolute; left: 762px; top: 356px; width: 290px; box-sizing: border-box; '
        f'padding: 34px 18px 20px; background: {CREAM}; color: {NAVY}; transform: rotate(3deg); white-space: nowrap; '
        'box-shadow: 0 6px 12px rgba(0,0,0,0.45); display: flex; flex-direction: column; gap: 9px">'
        f'<div style="position: absolute; left: 133px; top: -9px; width: 24px; height: 24px; border-radius: 50%; '
        f'background: {ORANGE}; border: 3px solid {NAVY}; box-sizing: border-box; '
        'box-shadow: 0 3px 3px rgba(0,0,0,0.35)"></div>'
        f'<div style="font-size: 15px; font-weight: 800; letter-spacing: 3px; color: {MUTED}">FIELD NOTE</div>'
        f'<div style="{RAL}; font-size: 25px">{d["place"]}</div>'
        f'<div style="font-size: 24px; font-weight: 800">{sev_dot()}Severity 3 of 3</div>'
        '<div style="font-size: 20px; font-weight: 600">Confirmed by a reviewer</div>'
        f'<div style="font-size: 20px; font-weight: 600">{d["date"]}</div></div>')
    scribble = (
        f'<div style="position: absolute; left: 842px; top: 640px; {HAND}; font-size: 46px; line-height: 0.95; '
        f'color: {SAND}; transform: rotate(-5deg)">spotted by<br>a volunteer<br>mapper</div>'
        # a hand-drawn arrow from the scribble back to the print
        f'<svg style="position: absolute; left: 790px; top: 778px" width="150" height="110" viewBox="0 0 150 110" '
        f'fill="none" stroke="{SAND}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M132,14 C120,70 78,92 22,82"/><path d="M46,62 L20,82 L48,100"/></svg>')
    return (f'<div style="position: absolute; inset: 16px; border: 3px dashed rgba(250,214,138,0.5); '
            'border-radius: 14px"></div>'
            + polaroid + patch(d, 252, 800, 44, rotate=8) + note + scribble
            + f'<img src="{LOGO_WHITE}" alt="Project Sidewalk" style="position: absolute; left: 44px; top: 950px; '
            'height: 86px">' + link_credit(d, 968, "right", WHITE, SOFT))


# ---------------------------------------------------------------------------------------------------------------
# A2 · Camera viewfinder
# ---------------------------------------------------------------------------------------------------------------

def _corner(x, y, dx, dy, arm, thick, color):
    """An L-shaped bracket with its corner at (x, y), its arms running `arm` px toward (dx, dy) = (+-1, +-1)."""
    hx = x if dx > 0 else x - arm
    vy = y if dy > 0 else y - arm
    return (f'<div style="position: absolute; left: {hx}px; top: {y if dy > 0 else y - thick}px; width: {arm}px; '
            f'height: {thick}px; background: {color}"></div>'
            f'<div style="position: absolute; left: {x if dx > 0 else x - thick}px; top: {vy}px; width: {thick}px; '
            f'height: {arm}px; background: {color}"></div>')


def _brackets(l, t, r, b, arm, thick, color):
    return (_corner(l, t, 1, 1, arm, thick, color) + _corner(r, t, -1, 1, arm, thick, color)
            + _corner(l, b, 1, -1, arm, thick, color) + _corner(r, b, -1, -1, arm, thick, color))


def card_a2(d):
    """A2 · The card is the camera's viewfinder: frame brackets, a focus box locked on the marker, a REC light,
    and the facts as the readout bar under the frame."""
    top, h = 96, 660
    mx, my = 540, top + 330
    hud = f"background: rgba(45,42,63,0.88); color: {WHITE}; {READOUT}; letter-spacing: 3px; white-space: nowrap"
    ticks = "".join(f'<div style="position: absolute; left: 30px; top: {top + 150 + i * 30}px; '
                    f'width: {26 if i % 3 == 0 else 14}px; height: 3px; background: {WHITE}; opacity: 0.85"></div>'
                    for i in range(13))
    finder = (
        _brackets(30, top + 30, 1050, top + h - 30, 76, 6, WHITE)
        + _brackets(mx - 84, my - 84, mx + 84, my + 84, 30, 5, SAND)
        + ticks
        + f'<div style="position: absolute; left: 62px; top: {top + 56}px; height: 46px; padding: 0 16px 0 14px; '
        f'display: flex; align-items: center; gap: 10px; font-size: 28px; {hud}"><span style="width: 18px; '
        f'height: 18px; border-radius: 50%; background: {ORANGE}"></span>REC</div>'
        f'<div style="position: absolute; right: 62px; top: {top + 56}px; height: 46px; padding: 0 16px; '
        f'display: flex; align-items: center; font-size: 28px; {hud}">FIND No. {d["number"]}</div>'
        f'<div style="position: absolute; right: 62px; top: {top + h - 94}px; height: 38px; padding: 0 14px; '
        f"display: flex; align-items: center; background: rgba(45,42,63,0.88); color: {WHITE}; font-size: 18px; "
        f'white-space: nowrap">{d["credit"]}</div>')

    def cell(label, value):
        return (f'<div style="display: flex; flex-direction: column; gap: 3px"><div style="{READOUT}; font-size: 19px; '
                f'letter-spacing: 3.5px; color: {SAND}">{label}</div><div style="font-size: 23px; font-weight: 800">'
                f'{value}</div></div>')
    bars = "".join(f'<span style="display: inline-block; width: 9px; height: {hh}px; background: {ORANGE}; '
                   'margin-right: 4px"></span>' for hh in (10, 16, 22))
    rule = '<div style="width: 2px; align-self: stretch; background: rgba(255,255,255,0.25)"></div>'
    readout = (f'<div style="position: absolute; left: 0; right: 0; top: {top + h}px; height: 88px; padding: 0 48px; '
               f'box-sizing: border-box; display: flex; align-items: center; justify-content: space-between; '
               f'white-space: nowrap; border-bottom: 2px solid rgba(255,255,255,0.25)">'
               + rule.join([cell("LOCATION", d["place"]),
                            cell("SEVERITY", f'{bars}<span style="margin-left: 4px">3 of 3</span>'),
                            cell("STATUS", "Confirmed by a reviewer"), cell("PHOTO", when(d))]) + '</div>')
    return (f'<img src="{LOGO_WHITE}" alt="Project Sidewalk" style="position: absolute; left: 44px; top: 16px; '
            'height: 64px">'
            f'<div style="position: absolute; right: 48px; top: 26px; {READOUT}; font-size: 36px; letter-spacing: 5px; '
            f'color: {SAND}; white-space: nowrap; line-height: 44px">WILD FINDS</div>'
            + r2.photo(d, 0, top, 1080, h, mx, my) + finder + readout
            + r2.headline(d, 868, 68, left=48)
            + f'<div style="position: absolute; left: 48px; top: 1018px; font-size: 22px; font-weight: 700; '
            f'white-space: nowrap">{d["link"]}</div>'
            + patch(d, 200, 836, 864))


# ---------------------------------------------------------------------------------------------------------------
# A3 · Field-guide entry
# ---------------------------------------------------------------------------------------------------------------

def card_a3(d):
    """A3 · A page from a field guide: the patch as the guide's emblem on the title band, the photo as a numbered
    plate, the headline as the entry's common name, and the facts as the entry's record."""
    band = (f'<div style="position: absolute; left: 0; top: 0; width: 1080px; height: 172px; background: {NAVY}"></div>'
            + patch(d, 198, 40, 10, shadow="filter: drop-shadow(0 3px 5px rgba(0,0,0,0.4));")
            + f'<div style="position: absolute; left: 262px; top: 30px; color: {WHITE}; white-space: nowrap">'
            f'<div style="font-size: 20px; font-weight: 800; letter-spacing: 4px; color: {SAND}">THE WILD FINDS</div>'
            f'<div style="{RAL}; font-size: 68px; line-height: 1.05">Field Guide</div></div>'
            f'<img src="{LOGO_WHITE}" alt="Project Sidewalk" style="position: absolute; right: 44px; top: 30px; '
            'height: 70px">'
            f'<div style="position: absolute; right: 48px; top: 116px; font-size: 20px; font-weight: 700; '
            f'color: {SOFT}; white-space: nowrap">Entry No. {d["number"]} &middot; Obstacles</div>')
    plate = (f'<div style="position: absolute; left: 48px; top: 222px; width: 984px; height: 506px; '
             f'box-sizing: border-box; background: #FFFFFF; border: 2px solid {NAVY}"></div>'
             + r2.photo(d, 56, 230, 968, 490, 540, 230 + 262)
             + f'<div style="position: absolute; left: 56px; right: 56px; top: 738px; display: flex; '
             f'justify-content: space-between; font-size: 18px; color: {MUTED}; white-space: nowrap">'
             f'<div><b style="letter-spacing: 2px; color: {NAVY}">PLATE {d["number"]}</b>&ensp;Obstacle in path, '
             f'as labeled by a volunteer</div><div>{d["credit"]}</div></div>')
    tab = (f'<div style="position: absolute; left: 1044px; top: 300px; width: 36px; height: 230px; background: {SAND}; '
           f'border-radius: 10px 0 0 10px; display: flex; align-items: center; justify-content: center"><div style="'
           f'transform: rotate(90deg); font-size: 18px; font-weight: 800; letter-spacing: 4px; color: {NAVY}; '
           'white-space: nowrap">OBSTACLES</div></div>')

    def col(label, value, grow=1):
        return (f'<div style="flex: {grow}; padding: 12px 0 12px 18px; border-left: 2px solid rgba(45,42,63,0.22)">'
                f'<div style="font-size: 15px; font-weight: 800; letter-spacing: 2.5px; color: {MUTED}">{label}</div>'
                f'<div style="font-size: 23px; font-weight: 800; margin-top: 4px">{value}</div></div>')
    record = (f'<div style="position: absolute; left: 56px; right: 56px; top: 880px; display: flex; color: {NAVY}; '
              f'white-space: nowrap; border-top: 3px solid {NAVY}; border-bottom: 2px solid rgba(45,42,63,0.22)">'
              + col("SPOTTED IN", d["place"], 1.25) + col("SEVERITY", sev_dot(18) + "3 of 3", 0.8)
              + col("STATUS", "Confirmed by a reviewer", 1.45) + col("PHOTO", when(d), 0.7) + '</div>')
    return (f'<div style="position: absolute; inset: 0; background: {CREAM}"></div>' + band + plate + tab
            + f'<div style="position: absolute; left: 56px; top: 778px; {RAL}; font-size: 74px; line-height: 1.1; '
            f'color: {NAVY}; white-space: nowrap">{one_line(d)}</div>' + record
            + f'<div style="position: absolute; left: 56px; top: 1002px; font-size: 22px; font-weight: 700; '
            f'color: {NAVY}; white-space: nowrap">{d["link"]}</div>'
            f'<div style="position: absolute; right: 56px; top: 1004px; font-size: 19px; font-weight: 700; '
            f'color: {MUTED}; white-space: nowrap">A Project Sidewalk series</div>')


# ---------------------------------------------------------------------------------------------------------------
# A4 · Expedition map and sighting log
# ---------------------------------------------------------------------------------------------------------------

def _contours(cx, cy, radii, phase):
    """Wobbly closed contour rings around (cx, cy), like the hills on a topo map. Drawn, not surveyed: this is a
    doodle of terrain, not a map of the find's city."""
    out = ""
    for i, r in enumerate(radii):
        pts = []
        for k in range(72):
            a = k * math.tau / 72
            rr = r * (1 + 0.13 * math.sin(3 * a + phase + i * 0.35) + 0.07 * math.sin(5 * a + 2 * phase))
            pts.append(f"{cx + rr * math.cos(a):.1f},{cy + 0.8 * rr * math.sin(a):.1f}")
        out += f'<polygon points="{" ".join(pts)}"/>'
    return out


def card_a4(d):
    """A4 · An expedition map: the photo clipped to a topo sheet, a dotted route to an X where the find was
    spotted, a compass rose, and the facts as a sighting log."""
    sheet = (f'<div style="position: absolute; inset: 0; background: {CREAM}"></div>'
             '<svg style="position: absolute; left: 0; top: 0" width="1080" height="1080" viewBox="0 0 1080 1080">'
             f'<g fill="none" stroke="{SAND_DARK}" stroke-width="2.5" opacity="0.6">'
             + _contours(950, 430, range(50, 420, 46), 0.6) + _contours(120, 1010, range(60, 400, 46), 2.1) + '</g>'
             f'<g stroke="{NAVY}" stroke-width="2" opacity="0.1"><line x1="540" y1="0" x2="540" y2="1080"/>'
             '<line x1="0" y1="600" x2="1080" y2="600"/></g>'
             # the route in from the sheet's edge, and the X at its end
             f'<path d="M1090,640 C1010,610 985,560 1010,505 S 985,420 938,392" fill="none" stroke="{NAVY}" '
             'stroke-width="7" stroke-dasharray="1 17" stroke-linecap="round"/>'
             f'<g stroke="{ORANGE}" stroke-width="10" stroke-linecap="round"><line x1="906" y1="352" x2="944" y2="390"/>'
             '<line x1="944" y1="352" x2="906" y2="390"/></g></svg>'
             f'<div style="position: absolute; left: 836px; top: 262px; {HAND}; font-size: 44px; line-height: 1; '
             f'color: {NAVY}; transform: rotate(-6deg); white-space: nowrap">spotted here</div>')
    compass = ('<svg style="position: absolute; left: 838px; top: 34px" width="200" height="220" viewBox="-100 -120 200 220">'
               f'<circle r="84" fill="{CREAM}" stroke="{NAVY}" stroke-width="5"/>'
               f'<circle r="66" fill="none" stroke="{NAVY}" stroke-width="2.5" stroke-dasharray="3 8"/>'
               f'<path d="M0,-78 L15,-15 L78,0 L15,15 L0,78 L-15,15 L-78,0 L-15,-15 Z" fill="{NAVY}"/>'
               f'<path d="M0,-78 L15,-15 L0,0 Z" fill="{ORANGE}"/><circle r="6" fill="{CREAM}"/>'
               f'<text x="0" y="-94" text-anchor="middle" font-size="26" fill="{NAVY}">N</text></svg>')
    print_ = (f'<div style="position: absolute; left: 40px; top: 40px; width: 764px; height: 544px; background: #FFFFFF; '
              'transform: rotate(-2deg); box-shadow: 0 6px 14px rgba(45,42,63,0.4)">'
              + r2.photo(d, 12, 12, 740, 520, 382, 292)
              + '<div style="position: absolute; left: 300px; top: -24px; width: 164px; height: 44px; '
              'background: rgba(250,214,138,0.92); transform: rotate(2deg); box-shadow: 0 2px 3px rgba(0,0,0,0.2)">'
              '</div></div>')

    def row(label, value):
        return (f'<div style="display: flex; align-items: baseline; padding: 9px 0; border-top: 1.5px solid '
                f'rgba(255,255,255,0.22)"><div style="width: 104px; {READOUT}; font-size: 19px; letter-spacing: 3px; '
                f'color: {SAND}">{label}</div><div style="font-size: 22px; font-weight: 700">{value}</div></div>')
    log = (f'<div style="position: absolute; left: 596px; top: 636px; width: 440px; box-sizing: border-box; '
           f'padding: 18px 26px 12px; background: {NAVY}; color: {WHITE}; white-space: nowrap; '
           'box-shadow: 0 4px 10px rgba(45,42,63,0.35)">'
           f'<div style="display: flex; justify-content: space-between; {READOUT}; font-size: 26px; letter-spacing: 4px; '
           f'color: {SAND}; padding-bottom: 10px"><div>SIGHTING LOG</div><div>No. {d["number"]}</div></div>'
           + row("WHERE", d["place"]) + row("SEVERITY", sev_dot(18, WHITE) + "3 of 3")
           + row("STATUS", "Confirmed by a reviewer") + row("PHOTO", when(d)) + '</div>')
    return (sheet + compass + print_ + r2.headline(d, 634, 76, left=56, color=NAVY) + log
            + patch(d, 196, 44, 808, shadow="filter: drop-shadow(0 3px 6px rgba(45,42,63,0.4));")
            + f'<img src="{LOGO_NAVY}" alt="Project Sidewalk" style="position: absolute; left: 256px; top: 852px; '
            'height: 80px">'
            + link_credit(d, 964, "right", NAVY, MUTED, edge=44))


# ---------------------------------------------------------------------------------------------------------------
# A5 · Action poster
# ---------------------------------------------------------------------------------------------------------------

RISE = 95                                        # how far the poster's diagonals climb across the card's 1080 px
TILT = -math.degrees(math.atan(RISE / 1080))     # the same slope as a CSS rotation


def _streak(x, y, w, thick, color):
    """One motion line, parallel to the poster's diagonal, with its left end at (x, y)."""
    return (f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {thick}px; '
            f'background: {color}; border-radius: {thick}px; transform-origin: 0 50%; '
            f'transform: rotate({TILT:.2f}deg)"></div>')


def _burst(cx, cy, r_out, r_in, n, color):
    """An n-pointed starburst centred on (cx, cy): the patch bursts in over it."""
    pts = []
    for k in range(2 * n):
        a = k * math.pi / n
        r = r_out if k % 2 == 0 else r_in
        pts.append(f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}")
    return (f'<svg style="position: absolute; left: 0; top: 0" width="1080" height="1080" viewBox="0 0 1080 1080">'
            f'<polygon points="{" ".join(pts)}" fill="{color}"/></svg>')


def card_a5(d):
    """A5 · An action poster: the photo cut on a diagonal, "SPOTTED!" in condensed italics across the top, a
    sand ribbon along the cut, motion lines, and the patch bursting in from the right."""
    top, h, my = 150, 590, 340
    cut = f"polygon(0 {RISE}px, 1080px 0, 1080px {h - RISE}px, 0 {h}px)"
    photo = (f'<div style="position: absolute; left: 0; top: {top}px; width: 1080px; height: {h}px; '
             f'clip-path: {cut}">' + r2.photo(d, 0, 0, 1080, h, 540, my) + '</div>')
    slashes = f'<span style="color: {ORANGE}; margin: 0 22px">///</span>'
    ribbon = (f'<div style="position: absolute; left: -60px; top: {top + h - RISE / 2 - 27:.0f}px; width: 1200px; '
              f'height: 54px; background: {SAND}; color: {NAVY}; transform: rotate({TILT:.2f}deg); display: flex; '
              f'align-items: center; padding-left: 104px; box-sizing: border-box; {POSTER}; font-size: 30px; '
              f'letter-spacing: 2.5px; white-space: nowrap">A PROJECT SIDEWALK SERIES{slashes}WILD FINDS '
              f'No. {d["number"]}</div>')
    edge = (f'<div style="position: absolute; left: -60px; top: {top + RISE / 2 - 5:.0f}px; width: 1200px; height: 10px; '
            f'background: {ORANGE}; transform: rotate({TILT:.2f}deg)"></div>')
    spotted = (f'<div style="position: absolute; left: 40px; top: 28px; {POSTER}; font-size: 186px; line-height: 1; '
               f'letter-spacing: 2px; color: {SAND}; text-shadow: 7px 7px 0 {ORANGE}; transform-origin: 0 100%; '
               f'transform: rotate({TILT:.2f}deg); white-space: nowrap">SPOTTED!</div>')
    streaks = (_streak(590, 826, 130, 10, WHITE) + _streak(530, 862, 180, 6, SAND) + _streak(610, 896, 100, 10, ORANGE))
    title = (f'<div style="position: absolute; left: 48px; top: 780px; {POSTER}; font-size: 78px; line-height: 0.92; '
             f'text-transform: uppercase; color: {WHITE}; transform-origin: 0 100%; '
             f'transform: rotate({TILT:.2f}deg); white-space: nowrap">{d["headline"]}</div>')
    facts = (f'<div style="position: absolute; left: 48px; top: 926px; white-space: nowrap; display: flex; '
             'flex-direction: column; gap: 5px">'
             f'<div style="{READOUT}; font-size: 34px; letter-spacing: 2px; color: {SAND}; text-transform: uppercase; '
             f'line-height: 1.05">{d["place"]} <span style="color: {ORANGE}">///</span> Severity 3 of 3</div>'
             f'<div style="font-size: 21px; font-weight: 700">Confirmed by a reviewer &middot; {d["date"]}</div>'
             f'<div style="font-size: 21px; font-weight: 700">{d["link"]}</div>'
             f'<div style="font-size: 18px; color: {SOFT}">{d["credit"]}</div></div>')
    return (streaks + photo + edge + ribbon + spotted
            + f'<img src="{LOGO_WHITE}" alt="Project Sidewalk" style="position: absolute; right: 40px; top: 30px; '
            'height: 66px">'
            + title + facts + _burst(896, 836, 190, 154, 18, ORANGE) + patch(d, 284, 754, 694, rotate=9))


CARDS = {"A1": card_a1, "A2": card_a2, "A3": card_a3, "A4": card_a4, "A5": card_a5}


def card_page(key, d):
    return r2.page(f"Wild Finds card {key}", FONTS + '<div style="width: 1080px; height: 1080px; position: relative; '
                   f"overflow: hidden; font-family: 'Mulish', sans-serif; font-variant-numeric: lining-nums; "
                   f'background: {NAVY}; color: {WHITE}">{CARDS[key](d)}</div>')


if __name__ == "__main__":
    only = sys.argv[1] if len(sys.argv) > 1 else ""
    for suffix, d in r2.FINDS.items():
        for key in CARDS:
            name = f"card{key}{suffix}"
            if not name.startswith(only):
                continue
            # round 2's pages use ../../.. relative URLs, which hold from this sibling folder too
            (HERE / f"{name}.html").write_text(card_page(key, d))
            r2.shoot(HERE / f"{name}.html", HERE / f"{name}.png", 1080, 1080)
            print(HERE / f"{name}.png")
