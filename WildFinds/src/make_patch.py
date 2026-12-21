#!/usr/bin/env python3
"""Draws the Wild Finds patch: the Project Sidewalk rider as a spotter (sun hat, spyglass) on a round merrowed patch,
WILD FINDS on a sand swallowtail banner across its foot, and the find's collector number ("No. 001") on a navy tab
tucked under the banner. This is design C1f, picked by Jon on 2026-12-20 (history in ../README.md).

The rider is the logo's own art, read from this repo (RIDER_SRC and the flag mark's raised arm, FLAG_SRC), placed as
the social-media repo's `cards/assets/make_series_art.py` places it. Only the props, the patch and the type are drawn
here. THE RIDER FACES RIGHT: the spyglass points to +x and the hat's cord trails to -x.

The design is 800 wide on a canvas from y = -80 to 900 (980 tall), so the tab can hang below the circle. The text is
Raleway ExtraBold; `patch_svg(n, embed_font=True)` embeds it, so the SVG renders the same anywhere.

Usage:
    python3 WildFinds/src/make_patch.py 1 2          # writes WildFinds/wild-finds-patch-001.svg/.png and -002
    python3 WildFinds/src/make_patch.py 7 --png 400  # the PNG at 400 px wide

From other code (the social-media repo's cards/assets/make_wild_finds_patch.py loads it this way, once, to copy
the patch into that repo; its cards render from the copy):
    spec = importlib.util.spec_from_file_location("wf_patch", DESIGN / "WildFinds/src/make_patch.py")
    ...
    svg = wf_patch.patch_svg(1, embed_font=True, standalone=False)
"""
import argparse
import base64
import re
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
DESIGN = HERE.parents[1]
OUT = HERE.parent
RIDER_SRC = "Animation/RotatingWheel/v4/ProjectSidewalkLogo_NoText_WheelchairCircleCentered.svg"  # 0 0 1296 1296
FLAG_SRC = "Logos/Logo_Flag/Final_Mark_Full_RGB_FLAG_MONOCHROME_BLUEISH.svg"
FONT = HERE / "fonts/Raleway-ExtraBold.woff2"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

NAVY, WHITE, SOFT = "#2D2A3F", "#FFFFFF", "#D5D3E4"
SAND, SAND_DARK = "#FAD68A", "#D9AE55"         # the logo's sand segment, and that sand shaded for the hat's band
GREEN, ORANGE = "#78C9AB", "#EB724E"            # the logo's other two sidewalk segments

HEAD = (949.36, 135.23, 86.05)                  # the rider's head in the 1296 box: centre x, centre y, radius
FLAG_HEAD = (61.76 + 21.51, 91.39 + 21.51, 21.51)   # the flag mark's head, aligned onto ours to carry its arm over
ARM_SHIFT = (-60, -10)                          # buries the arm's cut end in the torso
GAP = 14                                        # navy outline around a prop, in logo units
HAT_SCALE = 1.25                                # the hat is drawn this much larger than life
SPYGLASS_SCALE = 1.1                            # 15% under the first spyglass, which crowded the rider (2026-12-18)
RIDER_BOX = (110, -110, 1346, 1290)             # the rider, its ground and the spyglass, in the 1296 box
RIDER_AT = (68, 70, 562)                        # where the rider sits in the patch: x, y, width (moved 50 px left
                                                # so the spyglass stays off the rim, 2026-12-19)
TOP, CANVAS_H = -80, 980                        # the patch canvas: x 0..800, y -80..900


def rider_paths():
    """The logo's rider as <path> elements: the three sidewalk segments first, then body, head, wheel and the flag
    mark's raised arm."""
    text = (DESIGN / RIDER_SRC).read_text().split('id="Old"')[0]
    paths = re.findall(r'<path[^>]*?\sd="([^"]+)"', text)
    assert len(paths) == 7, f"{RIDER_SRC}: expected 7 paths, found {len(paths)}"
    flag = re.findall(r'd="([^"]+)"', (DESIGN / FLAG_SRC).read_text())
    arm = next(d for d in flag if d.startswith("M95.759,168.114")) + " L76.70,144.41 L83.84,169.46 Z"
    k = HEAD[2] / FLAG_HEAD[2]
    xf = (f"translate({HEAD[0] + ARM_SHIFT[0]} {HEAD[1] + ARM_SHIFT[1]}) scale({k:.4f}) "
          f"translate({-FLAG_HEAD[0]} {-FLAG_HEAD[1]})")
    return [f'<path d="{d}"/>' for d in paths] + [f'<path transform="{xf}" d="{arm}"/>']


def spyglass():
    """A three-draw handheld telescope at the eye, pointing right and a little up, in the rider's white."""
    hx, hy, hr = HEAD
    x, y = hx + hr - 10, hy - 6
    draws = "".join(f'<rect x="{x0}" y="{-h / 2}" width="{w}" height="{h}" rx="12" fill="{WHITE}" stroke="{NAVY}" '
                    f'stroke-width="{GAP}" paint-order="stroke"/>'
                    for x0, w, h in ((0, 120, 58), (104, 136, 80), (224, 150, 108)))
    bands = "".join(f'<rect x="{x0}" y="{-h / 2}" width="14" height="{h}" fill="{SOFT}"/>'
                    for x0, h in ((92, 58), (210, 80)))
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate(-10) scale({SPYGLASS_SCALE})">{draws}{bands}'
            f'<rect x="360" y="-56" width="18" height="112" rx="7" fill="{SOFT}"/></g>')


def boonie():
    """A soft sun hat (a birder's or ranger's boonie, deliberately not a pith helmet) with a chin cord."""
    hx, hy, _ = HEAD
    o = f'stroke="{NAVY}" stroke-width="{GAP}" stroke-linejoin="round" paint-order="stroke"'
    return (f'<g transform="translate({hx:.1f} {hy:.1f}) rotate(-6) scale({HAT_SCALE})">'
            f'<path d="M-70,-40 C-112,10 -112,62 -84,96" fill="none" stroke="{SAND_DARK}" stroke-width="12" '
            f'stroke-linecap="round"/><circle cx="-82" cy="100" r="15" fill="{SAND_DARK}"/>'
            f'<path fill="{SAND}" {o} d="M-98,-52 C-102,-122 -70,-158 0,-158 C70,-158 102,-122 98,-52 Z"/>'
            f'<path fill="{SAND_DARK}" d="M-99,-84 C-60,-72 60,-72 99,-84 L98,-52 H-98 Z"/>'
            f'<path fill="{SAND}" {o} d="M-196,-22 C-150,-62 -80,-66 0,-66 C80,-66 150,-62 196,-22 '
            'C150,-30 80,-34 0,-34 C-80,-34 -150,-30 -196,-22 Z"/></g>')


def rider():
    """The rider on the logo's three sidewalk segments, with the spyglass and hat, placed in the patch."""
    p = rider_paths()
    ground = "".join(f'<g fill="{c}">{d}</g>' for c, d in zip((GREEN, SAND, ORANGE), p[:3]))
    x, y, w = RIDER_AT
    bx, by, bw, bh = RIDER_BOX
    return (f'<svg x="{x}" y="{y}" width="{w}" height="{w * bh / bw:.1f}" viewBox="{bx} {by} {bw} {bh}" '
            f'overflow="visible">{ground}<g fill="{WHITE}">{"".join(p[3:])}</g>{spyglass()}{boonie()}</svg>')


def label(x, y, text, size, fill, spacing):
    return (f'<text x="{x}" y="{y:.0f}" text-anchor="middle" font-size="{size}" letter-spacing="{spacing}" '
            f'fill="{fill}">{text}</text>')


def banner(cy=680, hw=360, h=116, notch=30):
    """The sand swallowtail banner carrying WILD FINDS, across the patch's foot and past its rim."""
    l, r, t, b = 400 - hw, 400 + hw, cy - h / 2, cy + h / 2
    d = f"M{l},{t} H{r} L{r - notch},{cy} L{r},{b} H{l} L{l + notch},{cy} Z"
    return (f'<path d="{d}" fill="{SAND}" stroke="{NAVY}" stroke-width="8" stroke-linejoin="round"/>'
            + label(400, cy + 70 * 0.36, "WILD FINDS", 70, NAVY, 8))


def number_tab(n, top=712, bottom=892, w=460, banner_bottom=738):
    """The navy tab with the collector number. It starts behind the banner, so no gap opens between them, and its
    foot stays inside the canvas: on a card, that is where the footer begins."""
    mid = (banner_bottom + bottom) / 2          # the middle of the part the banner leaves showing
    return (f'<rect x="{400 - w / 2}" y="{top}" width="{w}" height="{bottom - top}" rx="14" fill="{NAVY}" '
            f'stroke="{SAND}" stroke-width="8"/>' + label(400, mid + 36, f"No. {n:03d}", 100, SAND, 4))


def font_style(embed):
    src = (f"url(data:font/woff2;base64,{base64.b64encode(FONT.read_bytes()).decode()}) format('woff2')" if embed
           else "local('Raleway ExtraBold'), local('Raleway-ExtraBold')")
    return (f"<style>@font-face {{ font-family: 'WF Raleway'; src: {src}; font-weight: 800; }} "
            "text { font-family: 'WF Raleway', 'Raleway', sans-serif; font-weight: 800; }</style>")


def patch_svg(n, embed_font=True, standalone=True):
    """The patch for find number `n` as SVG. `standalone` adds the XML header and xmlns, for a file."""
    head = ('<?xml version="1.0" encoding="UTF-8"?>\n<!-- Written by WildFinds/src/make_patch.py. -->\n'
            if standalone else "")
    disc = (f'<circle cx="400" cy="400" r="392" fill="{SAND}"/><circle cx="400" cy="400" r="368" fill="{NAVY}"/>'
            f'<circle cx="400" cy="400" r="346" fill="none" stroke="{SAND}" stroke-width="5" '
            'stroke-dasharray="15 10" stroke-linecap="round"/>')
    return (f'{head}<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {TOP} 800 {CANVAS_H}" width="800" '
            f'height="{CANVAS_H}" overflow="visible" role="img"><title>Wild Finds No. {n:03d}: the Project Sidewalk '
            f'wheelchair rider in a sun hat, looking through a spyglass</title>{font_style(embed_font)}'
            f'{disc}{rider()}{number_tab(n)}{banner()}</svg>\n')


def write_png(svg_path, png_path, width):
    """Renders the SVG with headless Chrome at `width` px wide, on a transparent background."""
    h = round(width * CANVAS_H / 800)
    html = (f'<!doctype html><html><body style="margin:0;background:transparent">'
            f'<img src="{svg_path.resolve().as_uri()}" style="width:{width}px;height:{h}px;display:block"></body></html>')
    with tempfile.TemporaryDirectory() as tmp:
        page = Path(tmp) / "patch.html"
        page.write_text(html)
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                        "--default-background-color=00000000", f"--window-size={width},{h}",
                        "--virtual-time-budget=4000", f"--user-data-dir={tmp}/profile", f"--screenshot={png_path}",
                        page.as_uri()], capture_output=True, timeout=90, check=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("numbers", type=int, nargs="+", help="find numbers, e.g. 1 2")
    ap.add_argument("--png", type=int, default=800, help="PNG width in px (default 800)")
    a = ap.parse_args()
    for n in a.numbers:
        svg = OUT / f"wild-finds-patch-{n:03d}.svg"
        svg.write_text(patch_svg(n))
        write_png(svg, svg.with_suffix(".png"), a.png)
        print(svg, svg.with_suffix(".png"))
