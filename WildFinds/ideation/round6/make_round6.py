#!/usr/bin/env python3
"""Round 6 of the Wild Finds branding: collectible patch riffs (Jon, 2026-12-19). The curved WILD FINDS text comes
off the circle so the rider can fill it; WILD FINDS moves onto an overlaid banner like Patch E's number ribbon; the
find number is played up as a collector's number ("No. 007"), the way trading cards number a set.

    C1  banner + hanging tab        C2  banner + number coin       C3  medallion in the banner
    C4  stacked banners             C5  number as the hero         C6  set count ("007 / SERIES 1")

Each patch is drawn in an 800-wide design whose canvas runs from y = -80 to 900, so tabs can hang past the rim.
`patchC*.png` is each at full size; `cardC*.png` puts it on card H0 (round 5) in place of Patch E.

Usage:
    python3 series/review/wild-finds-round6/make_round6.py          # every .html and .png beside this file
    python3 series/review/wild-finds-round6/make_round6.py patchC3  # only the outputs whose name starts with this
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("make_round5", HERE.parent / "wild-finds-round5/make_round5.py")
r5 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(r5)
r4a, r2 = r5.r4a, r5.r2
r3 = r4a.r3

NAVY, WHITE, SAND, SAND_DARK, ORANGE = r2.NAVY, r2.WHITE, r2.SAND, r2.SAND_DARK, r2.ORANGE
TOP, CANVAS_H = -80, 980          # the design's viewBox: x 0..800, y -80..900
STROKE = f'stroke="{SAND}" stroke-width="8" stroke-linejoin="round"'


def num(n):
    """The collector's number, zero-padded to three digits so the series reads as a numbered set."""
    return f"{n:03d}"


def disc(rider_box=(118, 70, 562)):
    """The patch without any text: sand merrowed rim, navy field, dashed stitching and the rider, drawn as large
    as the circle allows now that no arc text sits over it. `rider_box` is (x, y, width) in the 800 design."""
    x, y, w = rider_box
    return (f'<circle cx="400" cy="400" r="392" fill="{SAND}"/><circle cx="400" cy="400" r="368" fill="{NAVY}"/>'
            f'<circle cx="400" cy="400" r="346" fill="none" stroke="{SAND}" stroke-width="5" stroke-dasharray="15 10" '
            f'stroke-linecap="round"/>{r3.placed(x, y, w, "spyglass_small")}')


def banner(cy, hw, h, text, size, fill=SAND, ink=NAVY, notch=30, spacing=8):
    """A swallowtail banner centered on (400, cy), `hw` half-width and `h` tall, carrying `text`."""
    l, r, t, b = 400 - hw, 400 + hw, cy - h / 2, cy + h / 2
    d = f"M{l},{t} H{r} L{r - notch},{cy} L{r},{b} H{l} L{l + notch},{cy} Z"
    return (f'<path d="{d}" fill="{fill}" stroke="{NAVY if fill == SAND else SAND}" stroke-width="8" '
            f'stroke-linejoin="round"/><text x="400" y="{cy + size * 0.36:.0f}" text-anchor="middle" '
            f'font-size="{size}" letter-spacing="{spacing}" fill="{ink}">{text}</text>')


def tab(cx, cy, w, h, inner, fill=NAVY, edge=SAND, r=14):
    """A rounded tab centered on (cx, cy)."""
    return (f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{edge}" '
            f'stroke-width="8"/>{inner}')


def label(x, y, text, size, fill=SAND, spacing=4, anchor="middle"):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" letter-spacing="{spacing}" '
            f'fill="{fill}">{text}</text>')


def svg(inner):
    return (f'<svg viewBox="0 {TOP} 800 {CANVAS_H}" width="800" height="{CANVAS_H}" overflow="visible">{inner}</svg>')


# ---------------------------------------------------------------------------------------------------------------
# Riffs
# ---------------------------------------------------------------------------------------------------------------

def patch_c1(n, dx=0):
    """C1 · Banner + hanging tab: WILD FINDS on a sand banner across the foot, and a navy tab hanging below the
    rim with the number, like a tag sewn under the patch. `dx` shifts the rider sideways."""
    return svg(disc((118 + dx, 70, 562)) + tab(400, 818, 310, 108, label(400, 843, f"No. {num(n)}", 64))
               + banner(680, 360, 116, "WILD FINDS", 70))


def patch_c2(n):
    """C2 · Banner + number coin: the banner as C1, and the number on a sand coin pinned over the rim at upper
    right, like a set number stamped on a card's corner."""
    coin = (f'<circle cx="684" cy="104" r="104" fill="{SAND}" stroke="{NAVY}" stroke-width="8"/>'
            f'<circle cx="684" cy="104" r="86" fill="none" stroke="{NAVY}" stroke-width="3" stroke-dasharray="8 7"/>'
            + label(684, 80, "NO.", 34, NAVY, 4) + label(684, 144, num(n), 72, NAVY, 2))
    return svg(disc((126, 122, 528)) + banner(690, 360, 116, "WILD FINDS", 70) + coin)


def patch_c3(n):
    """C3 · Medallion in the banner: the number sits in a round medallion at the banner's center, splitting
    WILD and FINDS, so name and number read as one badge."""
    l, r, cy, h = 30, 770, 690, 104
    d = f"M{l},{cy - h / 2} H{r} L{r - 30},{cy} L{r},{cy + h / 2} H{l} L{l + 30},{cy} Z"
    med = (f'<circle cx="400" cy="{cy}" r="88" fill="{NAVY}" stroke="{SAND}" stroke-width="8"/>'
           + label(400, cy - 20, "NO.", 28, SAND, 4) + label(400, cy + 42, num(n), 58, SAND, 2))
    return svg(disc((118, 52, 562)) + f'<path d="{d}" fill="{SAND}" stroke="{NAVY}" stroke-width="8" '
               'stroke-linejoin="round"/>' + label(186, cy + 21, "WILD", 58, NAVY, 6)
               + label(606, cy + 21, "FINDS", 58, NAVY, 6) + med)


def patch_c4(n, dx=0):
    """C4 · Stacked banners: WILD FINDS on a wide sand banner, the number on a narrower navy one under it, both
    crossing the rim, like a ribbon with a second tier. `dx` shifts the rider sideways."""
    return svg(disc((118 + dx, 46, 562)) + banner(778, 200, 84, f"No. {num(n)}", 52, fill=NAVY, ink=SAND, notch=24)
               + banner(668, 360, 112, "WILD FINDS", 70))


def patch_c5(n):
    """C5 · Number as the hero: the banner carries "No. 007" large, and WILD FINDS moves to a smaller tab over the
    top of the rim, so the collector's number is the first thing read."""
    top = tab(400, 2, 440, 100, label(400, 23, "WILD FINDS", 58, SAND, 6))
    return svg(disc((126, 104, 540)) + top + banner(690, 300, 132, f"No. {num(n)}", 92, spacing=6))


def patch_c6(n):
    """C6 · Set count: WILD FINDS on the banner, and a hanging tab reading "007 / SERIES 1", the numbering of a
    collectible set. "Series 1" could close each year or each run of finds."""
    inner = (label(262, 842, num(n), 64, SAND, 3)
             + f'<line x1="338" y1="792" x2="338" y2="848" stroke="{SAND}" stroke-width="3" opacity="0.55"/>'
             + label(366, 836, "SERIES 1", 36, SAND, 5, "start"))
    return svg(disc() + tab(400, 818, 420, 108, inner) + banner(680, 360, 116, "WILD FINDS", 70))


# Jon (2026-12-19) liked C1 and C4 and asked for the rider moved left so the spyglass stops crossing the stitching
# and rim at upper right: C1b and C4b.
RIDER_LEFT = -50

PATCHES = {"C1": patch_c1, "C2": patch_c2, "C3": patch_c3, "C4": patch_c4, "C5": patch_c5, "C6": patch_c6,
           "C1b": lambda n: patch_c1(n, RIDER_LEFT), "C4b": lambda n: patch_c4(n, RIDER_LEFT)}


# ---------------------------------------------------------------------------------------------------------------
# Round 6c: Jon (2026-12-19) picked C1 (rider moved left, as C1b) and asked for a more decorative flag for the number.
# ---------------------------------------------------------------------------------------------------------------

def folded_ribbon(cy, hw, h, text, size, fold=34, tail=46):
    """A navy ribbon with its ends folded back behind it and swallowtail tails, the classic heraldic scroll."""
    l, r, t, b = 400 - hw, 400 + hw, cy - h / 2, cy + h / 2
    drop = 22                                   # the tails sit this much lower than the face
    tl = (f'M{l - tail},{t + drop} H{l + fold} V{b + drop} H{l - tail} L{l - tail + 26},{cy + drop} Z')
    tr = (f'M{r + tail},{t + drop} H{r - fold} V{b + drop} H{r + tail} L{r + tail - 26},{cy + drop} Z')
    folds = (f'<path d="M{l},{b} L{l + fold},{b + drop} V{b} Z" fill="{SAND_DARK}"/>'
             f'<path d="M{r},{b} L{r - fold},{b + drop} V{b} Z" fill="{SAND_DARK}"/>')
    face = f'<rect x="{l}" y="{t}" width="{2 * hw}" height="{h}" fill="{NAVY}" stroke="{SAND}" stroke-width="8"/>'
    return (f'<path d="{tl}" fill="{NAVY}" {STROKE}/><path d="{tr}" fill="{NAVY}" {STROKE}/>{folds}{face}'
            + label(400, cy + size * 0.36, text, size, SAND, 4))


def pennant(cx, top, w, h, notch, text, size):
    """A hanging guidon: a navy flag whose foot is cut into a swallowtail, with a stitched inner edge."""
    l, r, b = cx - w / 2, cx + w / 2, top + h
    d = f"M{l},{top} H{r} V{b} L{cx},{b - notch} L{l},{b} Z"
    inset = 14
    di = (f"M{l + inset},{top + inset} H{r - inset} V{b - inset * 1.6:.0f} L{cx},{b - notch - inset} "
          f"L{l + inset},{b - inset * 1.6:.0f} Z")
    return (f'<path d="{d}" fill="{NAVY}" {STROKE}/><path d="{di}" fill="none" stroke="{SAND}" stroke-width="3" '
            f'stroke-dasharray="9 7" opacity="0.8"/>' + label(cx, top + (h - notch) / 2 + 40, text, size, SAND, 4))


def patch_c1c(n):
    """C1c · Swallowtail flag: C1's hanging number, on a navy swallowtail banner instead of a plain tab."""
    return svg(disc((118 + RIDER_LEFT, 70, 562)) + banner(816, 190, 96, f"No. {num(n)}", 58, fill=NAVY, ink=SAND,
                                                           notch=28) + banner(680, 360, 116, "WILD FINDS", 70))


def patch_c1d(n):
    """C1d · Folded scroll: the number on a ribbon whose ends fold back behind it into swallowtail tails."""
    return svg(disc((118 + RIDER_LEFT, 70, 562)) + folded_ribbon(808, 168, 92, f"No. {num(n)}", 58)
               + banner(680, 360, 116, "WILD FINDS", 70))


def patch_c1e(n):
    """C1e · Hanging pennant: the number on a guidon hanging from the banner, its foot cut to a swallowtail."""
    return svg(disc((118 + RIDER_LEFT, 70, 562)) + pennant(400, 712, 290, 184, 40, f"No. {num(n)}", 58)
               + banner(680, 360, 116, "WILD FINDS", 70))


PATCHES.update({"C1c": patch_c1c, "C1d": patch_c1d, "C1e": patch_c1e})


def placed_patch(key, n, px, left, top, rotate=6):
    """The patch `px` wide on a card; its tabs hang past the square the circle fills."""
    scale = px / 800
    return (f'<div style="position: absolute; left: {left}px; top: {top + TOP * scale:.0f}px; width: {px}px; '
            f'height: {CANVAS_H * scale:.0f}px; transform: rotate({rotate}deg); {r5.PATCH_SHADOW}">'
            f'<div style="width: 800px; height: {CANVAS_H}px; transform: scale({scale:.4f}); transform-origin: 0 0">'
            f'{PATCHES[key](n)}</div></div>')


def card(key, d):
    """Card H0 with this riff in place of Patch E, 208 px wide (H0: 226) so a hanging tab clears the footer."""
    top, h = 92, 580
    mx, my = 540, top + 310
    return (r2.photo(d, 0, top, 1080, h, mx, my) + r5.finder(top, h, mx, my) + r5.topbar() + r5.band(d, top + h)
            + r2.headline(d, 780, size=90, left=48) + r5.footer(d) + placed_patch(key, d["number"], 208, 830, 770))


def write(name, html, w, h):
    (HERE / f"{name}.html").write_text(html)
    r2.shoot(HERE / f"{name}.html", HERE / f"{name}.png", w, h)
    print(HERE / f"{name}.png")


# ---------------------------------------------------------------------------------------------------------------
# Round 6d: Jon (2026-12-20) picked C1b and asked for less space between the WILD FINDS banner and the number, so
# the number can be bigger. The tab now starts behind the banner, and its foot stays inside the canvas (y 900),
# which on the card is the top of the footer.
# ---------------------------------------------------------------------------------------------------------------

def patch_c1f(n):
    """C1f · C1b with the tab tucked under the banner and "No. 001" at 100 px (C1b: 64)."""
    t, b = 712, 892
    vis = (738 + b) / 2                         # the middle of the part the banner leaves showing
    return svg(disc((118 + RIDER_LEFT, 70, 562)) + tab(400, (t + b) / 2, 460, b - t,
                                                       label(400, vis + 36, f"No. {num(n)}", 100, SAND, 4))
               + banner(680, 360, 116, "WILD FINDS", 70))


def patch_c1g(n):
    """C1g · As C1f, with a small "No." beside the digits so the digits can reach 124 px."""
    t, b = 712, 892
    vis = (738 + b) / 2
    inner = (label(226, vis + 44, "No.", 52, SAND, 2, "start") + label(336, vis + 44, num(n), 124, SAND, 6, "start"))
    return svg(disc((118 + RIDER_LEFT, 70, 562)) + tab(400, (t + b) / 2, 380, b - t, inner)
               + banner(680, 360, 116, "WILD FINDS", 70))


PATCHES.update({"C1f": patch_c1f, "C1g": patch_c1g})


# Round 6e: Jon (2026-12-20) still prefers C1b's separate tab; close the gap under the banner by 10 px (26 -> 16) and
# grow the tab (108 -> 124 tall, 310 -> 344 wide) and the number (64 -> 74 px) to fill it.

def patch_c1h(n):
    """C1h · C1b with a smaller gap under the banner and a bigger tab and number."""
    t, h = 754, 124
    return svg(disc((118 + RIDER_LEFT, 70, 562)) + tab(400, t + h / 2, 344, h,
                                                       label(400, t + h / 2 + 27, f"No. {num(n)}", 74))
               + banner(680, 360, 116, "WILD FINDS", 70))


PATCHES.update({"C1h": patch_c1h})


# Jon picked C1f (2026-12-20). Its source of truth is now the Design repo (WildFinds/src/make_patch.py); "C1f-design"
# draws it from there, so cards made here match the shipped patch.
_dspec = importlib.util.spec_from_file_location(
    "wf_patch", Path("~/Git/SidewalkDesign/WildFinds/src/make_patch.py").expanduser())
wf_patch = importlib.util.module_from_spec(_dspec)
_dspec.loader.exec_module(wf_patch)
PATCHES["C1f-design"] = lambda n: wf_patch.patch_svg(n, embed_font=True, standalone=False)


if __name__ == "__main__":
    only = sys.argv[1] if len(sys.argv) > 1 else ""
    for key, fn in PATCHES.items():
        if f"patch{key}".startswith(only):
            write(f"patch{key}", r2.page(f"Patch {key}", f'<div style="background: {NAVY}; width: 800px; '
                  f'height: {CANVAS_H}px">{fn(7)}</div>'), 800, CANVAS_H)
        for suffix, d in r2.FINDS.items():
            name = f"card{key}{suffix}"
            if name.startswith(only):
                write(name, r5.card_page_html(f"Wild Finds card {key}", card(key, d)), 1080, 1080)
