#!/usr/bin/env python3
"""Round 5 of the Wild Finds cards: H0, the approved hybrid of A2 (viewfinder) and B1 (trail cam), and eight riffs
on it (H1-H8), for comparison only. Nothing here is wired into `cards/make_card.py`.

    H0  the hybrid                      H1  tighter crop, slim bands        H2  patch over the photo/band seam
    H3  navy band, yellow accents       H4  zoom inset (loupe)              H5  cream lower half
    H6  headline above the photo        H7  exposure/frame strip            H8  one-piece masthead

Built on round 2's `photo()` (the marker stays on the label's recorded click point; the callout chip is drawn as
shipped), round 3's Patch E and round 4a's brackets and patch placer, all imported, not copied.

Severity outside the chip is a three-bar meter in which only the chosen level is filled: levels 1 and 2 are
outlines, so level 3 stands out from them.

Fonts: Raleway 800 and Mulish (the brand's), plus Barlow Condensed for camera readouts only, read from round 4a's
`fonts/` folder.

Usage:
    python3 series/review/wild-finds-round5/make_round5.py          # writes every .html and .png beside this file
    python3 series/review/wild-finds-round5/make_round5.py cardH3   # only the outputs whose name starts with this
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("make_round4a", HERE.parent / "wild-finds-round4a/make_round4a.py")
r4a = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(r4a)
r2 = r4a.r2

NAVY, WHITE, SOFT, CREAM, MUTED, RAL = r2.NAVY, r2.WHITE, r2.SOFT, r2.CREAM, r2.MUTED, r2.RAL
GREEN, YELLOW, ORANGE = r2.GREEN, r2.YELLOW, r2.ORANGE
INK = "#1C1A29"     # navy shaded toward black, for the footer strip (round 4b's value)
LOGO_WHITE = r4a.LOGO_WHITE
FONTS = """<style>
@font-face { font-family: BarlowC; src: url("../wild-finds-round4a/fonts/BarlowCondensed-SemiBold.ttf")
             format("truetype"); font-weight: 600; }
</style>"""
READOUT = "font-family: 'BarlowC', sans-serif; font-weight: 600; white-space: nowrap"
HUD = f"background: rgba(45,42,63,0.88); color: {WHITE}; {READOUT}; letter-spacing: 3px"
PATCH_SHADOW = "filter: drop-shadow(0 4px 7px rgba(0,0,0,0.4));"
when, one_line = r4a.when, r4a.one_line


# ---------------------------------------------------------------------------------------------------------------
# Shared pieces
# ---------------------------------------------------------------------------------------------------------------

def box(left, top, width, height, style, inner=""):
    """An absolutely placed div."""
    return (f'<div style="position: absolute; left: {left}px; top: {top}px; width: {width}px; height: {height}px; '
            f'box-sizing: border-box; {style}">{inner}</div>')


def meter(edge=NAVY, level=3, scale=1.0):
    """The three-bar severity meter. Only the chosen `level` is filled (the logo's orange); the other two are
    outlines in `edge`, so the chosen level stands out and the three never read as equal."""
    bars = ""
    for i, hh in enumerate((14, 22, 30), start=1):
        on = i == level
        bars += (f'<span style="display: inline-block; width: {13 * scale:.0f}px; height: {hh * scale:.0f}px; '
                 f'box-sizing: border-box; border: 2.5px solid {edge}; background: {ORANGE if on else "transparent"}; '
                 f'opacity: {1 if on else 0.7}; margin-right: 4px"></span>')
    return f'<span role="img" aria-label="Severity {level} of 3" style="margin-right: 6px">{bars}</span>'


def af_lock(left, top, height=46, size=27, style=HUD):
    """The still camera's focus-confirmed readout (a green square and AF-LOCK): this is a photo, not a recording."""
    return (f'<div style="position: absolute; left: {left}px; top: {top}px; height: {height}px; padding: 0 16px 0 14px; '
            f'display: flex; align-items: center; gap: 11px; font-size: {size}px; {style}"><span style="width: 16px; '
            f'height: 16px; background: {GREEN}"></span>AF-LOCK</div>')


def finder(top, h, mx, my, ticks=True, hud=True, inset=30, skip=()):
    """The viewfinder furniture over the photo band (top, h): white frame brackets, yellow focus brackets locked
    on the marker at (mx, my), the scale ticks down the left edge and the AF-LOCK readout. `skip` names frame
    corners to leave out ("bl", "br") where a card puts something else there."""
    l, t, r, b = inset, top + inset, 1080 - inset, top + h - inset
    corners = {"tl": (l, t, 1, 1), "tr": (r, t, -1, 1), "bl": (l, b, 1, -1), "br": (r, b, -1, -1)}
    out = ("".join(r4a._corner(*c, 76, 6, WHITE) for k, c in corners.items() if k not in skip)
           + r4a._brackets(mx - 84, my - 84, mx + 84, my + 84, 30, 5, YELLOW))
    if ticks:
        out += "".join(f'<div style="position: absolute; left: {inset}px; top: {my - 180 + i * 30}px; '
                       f'width: {26 if i % 3 == 0 else 14}px; height: 3px; background: {WHITE}; opacity: 0.85"></div>'
                       for i in range(13) if my - 180 + i * 30 < b - 76 - 16)
    if hud:
        out += af_lock(inset + 32, top + inset + 26)
    return out


def topbar(h=92, logo_h=80, size=42):
    """The navy top bar: the real white logo on the left, WILD FINDS on the right."""
    return (box(0, 0, 1080, h, f"background: {NAVY}")
            + f'<img src="{LOGO_WHITE}" alt="Project Sidewalk" style="position: absolute; left: 40px; '
            f'top: {(h - logo_h) / 2:.0f}px; height: {logo_h}px">'
            f'<div style="position: absolute; right: 48px; top: 0; height: {h}px; display: flex; align-items: center; '
            f'{READOUT}; font-size: {size}px; letter-spacing: 6px; color: {YELLOW}">WILD FINDS</div>')


def cells(d, status=True):
    """The data band's facts as (label, value) pairs."""
    out = [("LOCATION", d["place"]), ("SEVERITY", None), ("PHOTO", when(d))]
    if status:
        out.insert(2, ("STATUS", "Confirmed by a reviewer"))
    return out


def band(d, top, h=84, bg=YELLOW, ink=NAVY, label=NAVY, rule="rgba(45,42,63,0.3)", edge=NAVY, status=True,
         right=48, extra=""):
    """The full-width data band under the photo: labeled cells for place, severity (the meter), review status and
    photo date. `right` is the right padding, for a card whose patch overlaps the band."""
    def cell(name, value):
        if value is None:
            value = f'{meter(edge)}3 of 3'
        return (f'<div style="display: flex; flex-direction: column; gap: 2px"><div style="{READOUT}; font-size: 19px; '
                f'letter-spacing: 3.5px; color: {label}">{name}</div><div style="font-size: 24px; font-weight: 800">'
                f'{value}</div></div>')
    line = f'<div style="width: 2px; align-self: stretch; margin: 14px 0; background: {rule}"></div>'
    return box(0, top, 1080, h, f"background: {bg}; color: {ink}; padding: 0 {right}px 0 48px; display: flex; "
               f"align-items: center; justify-content: space-between; white-space: nowrap; {extra}",
               line.join(cell(n, v) for n, v in cells(d, status)))


def footer(d, top=1004, h=76, bg=INK, color=SOFT):
    """The darker footer strip: the label link on the left, the image credit on the right. Nothing sits on the photo."""
    return box(0, top, 1080, h, f"background: {bg}; color: {color}; padding: 0 48px; display: flex; "
               "align-items: center; justify-content: space-between; white-space: nowrap",
               f'<div style="font-size: 23px; font-weight: 700">{d["link"]}</div>'
               f'<div style="font-size: 19px">{d["credit"]}</div>')


def patch(d, px, left, top, rotate=6):
    return r4a.patch(d, px, left, top, rotate=rotate, shadow=PATCH_SHADOW)


# The rider's box in the plain patch: (x, y, width) in the 800 design. Patch E's was (200, 252, 387); with the
# ribbon gone the rider grows about 30% and drops into the space the ribbon held.
RIDER = (156, 250, 505)


def plain_patch(px, left, top, rotate=6):
    """The patch with no number ribbon, just WILD FINDS and the rider, drawn larger in the circle (Jon,
    2026-12-19: the rider was small against the patch)."""
    x, y, w = RIDER
    svg = r4a.r3._shell("WILD FINDS", r4a.r3.placed(x, y, w, "spyglass_small"), uid="pf")
    return (f'<div style="position: absolute; left: {left}px; top: {top}px; width: {px}px; height: {px}px; '
            f'transform: rotate({rotate}deg); {PATCH_SHADOW}"><div style="width: 800px; height: 800px; '
            f'transform: scale({px / 800:.4f}); transform-origin: 0 0">{svg}</div></div>')


# ---------------------------------------------------------------------------------------------------------------
# Cards
# ---------------------------------------------------------------------------------------------------------------

def card_h0(d):
    """H0 · The approved hybrid: A2's top bar, brackets and bar meter; B1's yellow data band, big headline, big
    patch and footer strip."""
    top, h = 92, 580
    mx, my = 540, top + 310
    return (r2.photo(d, 0, top, 1080, h, mx, my) + finder(top, h, mx, my) + topbar() + band(d, top + h)
            + r2.headline(d, 780, size=90, left=48) + patch(d, 226, 814, 768) + footer(d))


def card_h1(d):
    """H1 · Tighter crop: the photo grows to 700 px tall; the bar, band and footer slim down, the band becomes one
    readout line and the headline one line."""
    top, h = 72, 700
    mx, my = 540, top + 350
    sep = f'<span style="opacity: 0.4; margin: 0 11px">/</span>'
    row = sep.join([d["place"], f'Severity&ensp;{meter(NAVY, scale=0.9)}3 of 3', "Confirmed by a reviewer", d["date"]])
    slim = box(0, top + h, 1080, 58, f"background: {YELLOW}; color: {NAVY}; display: flex; align-items: center; "
               f"justify-content: center; {READOUT}; font-size: 25px; letter-spacing: 1.5px; "
               "text-transform: uppercase", row)
    return (r2.photo(d, 0, top, 1080, h, mx, my) + finder(top, h, mx, my) + topbar(72, 62, 36) + slim
            + f'<div style="position: absolute; left: 48px; top: 866px; {RAL}; font-size: 70px; line-height: 1; '
            f'white-space: nowrap">{one_line(d)}</div>'
            + f'<div style="position: absolute; left: 50px; top: 948px; {READOUT}; font-size: 24px; '
            f'letter-spacing: 4px; color: {YELLOW}">A PROJECT SIDEWALK WILD FIND</div>'
            + patch(d, 168, 876, 838) + footer(d, 1016, 64))


def card_h2(d):
    """H2 · The patch sits over the photo/band seam, so the mark ties the photo to the facts. The band keeps place,
    severity and date; "Confirmed by a reviewer" moves under the headline with B1's green check."""
    top, h = 92, 580
    mx, my = 540, top + 310
    check = (f'<div style="position: absolute; left: 50px; top: 960px; font-size: 23px; font-weight: 700; '
             f'color: {SOFT}; white-space: nowrap"><span style="color: {GREEN}; {RAL}">&#10003;</span>&nbsp; '
             'Confirmed by a reviewer</div>')
    return (r2.photo(d, 0, top, 1080, h, mx, my) + finder(top, h, mx, my, skip=("br",)) + topbar()
            + band(d, top + h, status=False, right=340) + r2.headline(d, 780, size=86, left=48) + check
            + patch(d, 272, 776, 546) + footer(d))


def card_h3(d):
    """H3 · Navy band: the data band is navy between two yellow rules; yellow is only an accent (rules, labels,
    focus brackets, WILD FINDS)."""
    top, h = 92, 580
    mx, my = 540, top + 310
    return (r2.photo(d, 0, top, 1080, h, mx, my) + finder(top, h, mx, my) + topbar()
            + band(d, top + h, h=92, bg=NAVY, ink=WHITE, label=YELLOW, rule="rgba(255,255,255,0.25)", edge=WHITE,
                   extra=f"border-top: 6px solid {YELLOW}; border-bottom: 2px solid {YELLOW};")
            + r2.headline(d, 790, size=88, left=48) + patch(d, 220, 818, 776) + footer(d))


def card_h4(d):
    """H4 · Zoom inset: a round loupe in the photo's lower left shows the same photo, magnified, centered on the
    marker's point and without the marker, so the reader sees what the marker covers. Nothing is redrawn: the
    inset is the same image file at a larger scale."""
    top, h = 92, 580
    mx, my = 540, top + 310
    zoom, dia, cx, cy = 1.8, 260, 190, top + h - 168
    iw, ih = d["size"][0] * d["scale"] * zoom, d["size"][1] * d["scale"] * zoom
    loupe = (f'<div style="position: absolute; left: {cx - dia / 2:.0f}px; top: {cy - dia / 2:.0f}px; width: {dia}px; '
             f'height: {dia}px; border-radius: 50%; overflow: hidden; box-sizing: border-box; '
             f'box-shadow: 0 0 0 6px {YELLOW}, 0 0 0 10px {NAVY}">'
             f'<img src="{r2.ROOT}/{d["crop"]}" alt="The marked spot, magnified" style="position: absolute; '
             f'left: {dia / 2 - d["marker"][0] * iw:.1f}px; top: {dia / 2 - d["marker"][1] * ih:.1f}px; '
             f'width: {iw:.1f}px; height: {ih:.1f}px; max-width: none"></div>'
             f'<div style="position: absolute; left: {cx + 74}px; top: {cy + 84}px; height: 38px; padding: 0 12px; '
             f'display: flex; align-items: center; font-size: 22px; background: {YELLOW}; color: {NAVY}; {READOUT}; '
             f'letter-spacing: 2.5px">ZOOM {zoom:g}&times;</div>')
    lead = (f'<svg style="position: absolute; left: 0; top: 0" width="1080" height="1080"><line x1="{mx - 84}" '
            f'y1="{my + 84}" x2="{cx + 96}" y2="{cy - 60}" stroke="{YELLOW}" stroke-width="4" stroke-dasharray="4 10" '
            'stroke-linecap="round"/></svg>')
    return (r2.photo(d, 0, top, 1080, h, mx, my) + finder(top, h, mx, my, ticks=False, skip=("bl",)) + lead + loupe + topbar()
            + band(d, top + h) + r2.headline(d, 780, size=90, left=48) + patch(d, 226, 814, 768) + footer(d))


def card_h5(d):
    """H5 · Cream lower half: the headline and patch sit on cream paper, navy type; the top bar, band and footer
    are unchanged."""
    top, h = 92, 580
    mx, my = 540, top + 310
    return (box(0, top + h, 1080, 1080 - top - h, f"background: {CREAM}")
            + r2.photo(d, 0, top, 1080, h, mx, my) + finder(top, h, mx, my) + topbar() + band(d, top + h)
            + r2.headline(d, 780, size=90, left=48, color=NAVY)
            + r4a.patch(d, 226, 814, 768, rotate=6, shadow="filter: drop-shadow(0 3px 6px rgba(45,42,63,0.35));")
            + footer(d, bg=NAVY, color=WHITE))


def card_h6(d):
    """H6 · Headline first: the headline and patch sit above the photo with the logo line; the photo runs down to
    the band and the footer, so the card ends on the facts."""
    top, h = 250, 672
    mx, my = 540, top + 336
    head = (f'<img src="{LOGO_WHITE}" alt="Project Sidewalk" style="position: absolute; left: 40px; top: 12px; '
            'height: 66px">'
            f'<div style="position: absolute; left: 320px; top: 12px; height: 66px; display: flex; align-items: center; '
            f'{READOUT}; font-size: 36px; letter-spacing: 6px; color: {YELLOW}"><span style="width: 2px; height: 44px; '
            f'background: rgba(255,255,255,0.3); margin-right: 24px"></span>WILD FINDS</div>')
    return (r2.photo(d, 0, top, 1080, h, mx, my) + finder(top, h, mx, my) + box(0, 0, 1080, top, f"background: {NAVY}")
            + head + r2.headline(d, 90, size=76, left=48) + patch(d, 222, 824, 14)
            + band(d, top + h, h=82) + footer(d))


def card_h7(d):
    """H7 · Viewfinder edge: the photo is clean (brackets only) and a camera status strip runs under it with
    AF-LOCK, an exposure scale and the frame count, above the yellow band."""
    top, h = 92, 548
    mx, my = 540, top + 296
    marks = "".join(
        f'<div style="display: flex; flex-direction: column; align-items: center; width: 22px">'
        f'<div style="height: 14px; width: 3px; background: {YELLOW if i == 6 else WHITE}; '
        f'opacity: {1 if i % 3 == 0 else 0.55}"></div>'
        f'<div style="font-size: 19px; line-height: 19px; height: 19px; letter-spacing: 0; '
        f'color: {YELLOW if i == 6 else SOFT}">{("-2", "-1", "0", "+1", "+2")[i // 3] if i % 3 == 0 else ""}</div></div>'
        for i in range(13))
    strip = box(0, top + h, 1080, 52, f"background: {INK}; color: {WHITE}; padding: 0 48px; display: flex; "
                f"align-items: center; justify-content: space-between; {READOUT}; font-size: 25px; letter-spacing: 3px",
                f'<div style="display: flex; align-items: center; gap: 11px"><span style="width: 16px; height: 16px; '
                f'background: {GREEN}"></span>AF-LOCK</div>'
                f'<div style="display: flex; align-items: flex-start; gap: 6px; padding-top: 4px">{marks}</div>'
                f'<div>FRAME {d["number"]:03d}</div>')
    return (r2.photo(d, 0, top, 1080, h, mx, my) + finder(top, h, mx, my, ticks=False, hud=False) + topbar() + strip
            + band(d, top + h + 52) + r2.headline(d, 796, size=86, left=48) + patch(d, 214, 824, 780) + footer(d))


def card_h8(d):
    """H8 · One-piece masthead: the logo and WILD FINDS are a single lockup in a taller top bar (logo, rule, the
    series name in Raleway), with a yellow rule under it."""
    top, h = 140, 552
    mx, my = 540, top + 300
    mast = (box(0, 0, 1080, top, f"background: {NAVY}; border-bottom: 6px solid {YELLOW}; display: flex; "
                "align-items: center; justify-content: center; gap: 34px; white-space: nowrap",
                f'<img src="{LOGO_WHITE}" alt="Project Sidewalk" style="height: 104px">'
                f'<div style="width: 3px; height: 84px; background: rgba(255,255,255,0.35)"></div>'
                f'<div style="{RAL}; font-size: 66px; letter-spacing: 5px; color: {YELLOW}; line-height: 1">'
                'WILD FINDS</div>'))
    return (r2.photo(d, 0, top, 1080, h, mx, my) + finder(top, h, mx, my) + mast + band(d, top + h)
            + r2.headline(d, 796, size=86, left=48) + patch(d, 214, 824, 782) + footer(d))


def card_h0b(d):
    """H0b · H0 with the plain patch: no number ribbon, a larger rider."""
    top, h = 92, 580
    mx, my = 540, top + 310
    return (r2.photo(d, 0, top, 1080, h, mx, my) + finder(top, h, mx, my) + topbar() + band(d, top + h)
            + r2.headline(d, 780, size=90, left=48) + plain_patch(226, 814, 768) + footer(d))


def card_h2b(d):
    """H2b · H2 with the plain patch: no number ribbon, a larger rider."""
    top, h = 92, 580
    mx, my = 540, top + 310
    check = (f'<div style="position: absolute; left: 50px; top: 960px; font-size: 23px; font-weight: 700; '
             f'color: {SOFT}; white-space: nowrap"><span style="color: {GREEN}; {RAL}">&#10003;</span>&nbsp; '
             'Confirmed by a reviewer</div>')
    return (r2.photo(d, 0, top, 1080, h, mx, my) + finder(top, h, mx, my, skip=("br",)) + topbar()
            + band(d, top + h, status=False, right=340) + r2.headline(d, 780, size=86, left=48) + check
            + plain_patch(272, 776, 546) + footer(d))


CARDS = {"H0": card_h0, "H0b": card_h0b, "H2b": card_h2b, "H1": card_h1, "H2": card_h2, "H3": card_h3, "H4": card_h4, "H5": card_h5, "H6": card_h6,
         "H7": card_h7, "H8": card_h8}


def card_page(key, d):
    return card_page_html(f"Wild Finds card {key}", CARDS[key](d))


def card_page_html(title, inner):
    """A 1080 card page around `inner`, for this round's cards and later rounds built on them."""
    return r2.page(title, FONTS + '<div style="width: 1080px; height: 1080px; position: relative; '
                   f"overflow: hidden; font-family: 'Mulish', sans-serif; font-variant-numeric: lining-nums; "
                   f'background: {NAVY}; color: {WHITE}">{inner}</div>')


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
