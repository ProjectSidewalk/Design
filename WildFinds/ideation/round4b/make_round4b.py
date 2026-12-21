#!/usr/bin/env python3
"""Round 4b of the Wild Finds cards: five safari-themed whole-card directions (B1-B5), for comparison only.

Jon's brief (2026-12-18): the earlier cards were too tame; make the series feel like a safari, exciting and action
packed, with the Wild Finds branding and the words "Project Sidewalk" prominent. Round 4a (a sibling folder) holds
A1-A5; these are the other five:

    B1  trail-cam capture        B2  postage stamp / postcard     B3  ranger station sign
    B4  film strip / contact sheet                                 B5  collector's sighting card

Built on round 2's drawing code (`photo()`, which keeps the marker on the label's recorded click point, and
`headline()`, `page()`, `shoot()`) and round 3's patch E, the chosen series mark. Both are imported, not copied.

Kept from the earlier rounds: the rider wears the boonie (never a pith helmet); a find is a sighting (camera, stamp,
sign, film, field card), never a trophy; navy carries each design and the only other colors are the logo's sand,
yellow, green and orange, cream, black and white, plus the app's severity 3 color in the rating.

Usage:
    python3 series/review/wild-finds-round4b/make_round4b.py           # writes every .html and .png beside this file
    python3 series/review/wild-finds-round4b/make_round4b.py cardB3    # only the outputs whose name starts with this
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
CREAM, MUTED, RAL, SEV3 = r2.CREAM, r2.MUTED, r2.RAL, r2.SEV3
GREEN, YELLOW, ORANGE = r2.GREEN, r2.YELLOW, r2.ORANGE
BLACK = "#000000"
INK = "#1C1A29"           # navy, shaded toward black: film base and the trail cam's housing
CAPS = f"{RAL}; text-transform: uppercase; white-space: nowrap"
PATCH_SHADOW = "filter: drop-shadow(0 4px 7px rgba(0,0,0,0.4));"


def patch(d, px, left, top, rotate=0, shadow=True):
    """Patch E with this find's number, `px` wide with its top left at (left, top). round 3's `scaled()` calls the
    patch with no arguments, so the number would always read 1; this passes `d['number']`."""
    return (f'<div style="position: absolute; left: {left}px; top: {top}px; width: {px}px; height: {px}px; '
            f'transform: rotate({rotate}deg); {PATCH_SHADOW if shadow else ""}"><div style="width: 800px; '
            f'height: 800px; transform: scale({px / 800:.4f}); transform-origin: 0 0">{r3.patch_e(d["number"])}'
            '</div></div>')


def box(left, top, style, inner="", width=None, height=None):
    """An absolutely placed div."""
    size = (f"width: {width}px; " if width is not None else "") + (f"height: {height}px; " if height is not None else "")
    return f'<div style="position: absolute; left: {left}px; top: {top}px; {size}{style}">{inner}</div>'


def sev_dot(size=22, edge=NAVY):
    """The severity 3 color as a dot, to sit before "Severity 3 of 3"."""
    return (f'<span style="display: inline-block; width: {size}px; height: {size}px; border-radius: 50%; '
            f'background: {SEV3}; border: 2.5px solid {edge}; box-sizing: border-box; margin-right: 10px; '
            'vertical-align: -3px"></span>')


def link_credit(d, top, color=WHITE, soft=SOFT, side="right", inset=56):
    """The label link over the image credit, against the card's `side` edge."""
    return (f'<div style="position: absolute; {side}: {inset}px; top: {top}px; text-align: {side}; display: flex; '
            f'flex-direction: column; gap: 5px; white-space: nowrap; color: {color}">'
            f'<div style="font-size: 22px; font-weight: 700">{d["link"]}</div>'
            f'<div style="font-size: 18px; color: {soft}">{d["credit"]}</div></div>')


def one_line(d):
    return d["headline"].replace("<br>", " ")


# ---------------------------------------------------------------------------------------------------------------
# B1 · Trail-cam capture
# ---------------------------------------------------------------------------------------------------------------

def card_b1(d):
    """B1 · Trail-cam capture: the photo as a motion-triggered trail camera frame. A status strip on top ("CAM 01 ·
    WILD FINDS", "PROJECT SIDEWALK TRAIL CAM"), viewfinder corners and a "SPOTTED" flag on the frame, and the cam's
    yellow data bar under it carrying the facts where a trail cam prints date, temperature and moon phase."""
    corner = "position: absolute; width: 64px; height: 64px; box-sizing: border-box; border: 0 solid #FFFFFF;"
    corners = "".join(
        f'<div style="{corner} {h}: 26px; {v}: {y}px; border-{h}-width: 7px; border-{v}-width: 7px"></div>'
        for h in ("left", "right") for v, y in (("top", 98), ("bottom", 1080 - 664 + 26)))
    moon = "".join(
        f'<span style="display: inline-block; width: 24px; height: 24px; border-radius: 50%; box-sizing: border-box; '
        f'border: 3px solid {NAVY}; background: {SEV3 if i == 2 else "transparent"}; margin-left: 7px; '
        'vertical-align: -4px"></span>' for i in range(3))
    cell = f"{CAPS}; font-size: 24px; letter-spacing: 2px"
    bar = box(0, 664, f"background: {YELLOW}; color: {NAVY}; display: flex; align-items: center; "
              "justify-content: space-between; padding: 0 40px; box-sizing: border-box", width=1080, height=68,
              inner=f'<div style="{cell}">{d["place"]}</div><div style="{cell}">Severity 3 of 3{moon}</div>'
                    f'<div style="{cell}">{d["date"]}</div>')
    top = box(0, 0, f"background: {INK}; display: flex; align-items: center; justify-content: space-between; "
              "padding: 0 40px; box-sizing: border-box", width=1080, height=72,
              inner=f'<div style="{CAPS}; font-size: 27px; letter-spacing: 3px; color: {WHITE}; display: flex; '
                    f'align-items: center; gap: 14px"><span style="width: 20px; height: 20px; border-radius: 50%; '
                    f'background: {ORANGE}; display: inline-block"></span>CAM 01 · WILD FINDS</div>'
                    f'<div style="{CAPS}; font-size: 27px; letter-spacing: 3px; color: {YELLOW}">'
                    'Project Sidewalk trail cam</div>')
    flag = box(58, 130, f"background: {ORANGE}; color: {NAVY}; {CAPS}; font-size: 26px; letter-spacing: 3px; "
               "padding: 9px 16px 8px; transform: rotate(-4deg)", inner="Spotted!")
    check = box(56, 962, f"color: {SOFT}; font-size: 22px; font-weight: 700; white-space: nowrap",
                inner=f'<span style="color: {GREEN}; {RAL}">✓</span>&nbsp; Confirmed by a reviewer')
    return (r2.photo(d, 0, 72, 1080, 592, 540, 384) + corners + top + flag + bar
            + r2.headline(d, 766, size=88) + check + patch(d, 232, 800, 752, rotate=6)
            + f'<div style="position: absolute; left: 0; top: 1004px; width: 1080px; height: 76px; background: {INK}">'
            '</div>'
            + box(56, 1018, f"color: {SOFT}; font-size: 22px; font-weight: 700; white-space: nowrap; line-height: 48px",
                  inner=d["link"])
            + box(0, 1018, f"color: {SOFT}; font-size: 18px; white-space: nowrap; line-height: 48px; right: 56px; "
                  "left: auto", inner=d["credit"]))


# ---------------------------------------------------------------------------------------------------------------
# B2 · Postage stamp / travel postcard
# ---------------------------------------------------------------------------------------------------------------

def perforated(w, h, pitch=24, r=7.5, paper=WHITE, behind=CREAM):
    """A `w` x `h` stamp: `paper` with a row of holes (in the color `behind` it) punched along every edge."""
    def run(n, length):
        gap = length / n
        return [gap * (i + 0.5) for i in range(n)]
    xs, ys = run(round(w / pitch), w), run(round(h / pitch), h)
    holes = "".join(f'<circle cx="{x:.1f}" cy="{y}" r="{r}"/>' for x in xs for y in (0, h))
    holes += "".join(f'<circle cx="{x}" cy="{y:.1f}" r="{r}"/>' for y in ys for x in (0, w))
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="position: absolute; left: 0; top: 0; '
            f'overflow: visible; filter: drop-shadow(0 3px 5px rgba(45,42,63,0.3))"><rect width="{w}" height="{h}" '
            f'fill="{paper}"/><g fill="{behind}">{holes}</g></svg>')


def postmark(d, cx, cy, r=112):
    """A cancel: a double ring with the place and the series round it and the photo date across the middle, and
    wavy killer bars running off to its left. Navy ink, a little transparent, like a struck postmark."""
    tr = r - 27
    ring = f"{d['place']} · Wild Finds · ".upper()
    month = d["date"].replace("Photo ", "").upper()
    waves = "".join(
        f'<path d="M{-r - 236},{y} ' + " ".join(f"q14,-13 28,0 t28,0" for _ in range(4)) + '" fill="none" '
        f'stroke="{NAVY}" stroke-width="5" stroke-linecap="round"/>' for y in (-45, -15, 15, 45))
    return (f'<svg width="10" height="10" style="position: absolute; left: {cx}px; top: {cy}px; overflow: visible; '
            f'opacity: 0.9; transform: rotate(-9deg)"><circle r="{r}" fill="{CREAM}" fill-opacity="0.82" '
            f'stroke="{NAVY}" stroke-width="6"/><circle r="{r - 50}" fill="none" stroke="{NAVY}" stroke-width="3.5"/>'
            f'<path id="pm{d["number"]}" d="M0,{tr} A{tr},{tr} 0 1 1 0.01,{tr}" fill="none"/>'
            f'<text font-size="20" fill="{NAVY}"><textPath href="#pm{d["number"]}" '
            f'textLength="{2 * math.pi * tr - 6:.0f}" lengthAdjust="spacing">{ring}</textPath></text>'
            f'<text y="-9" text-anchor="middle" font-size="18" letter-spacing="2" fill="{NAVY}">PHOTO</text>'
            f'<text y="19" text-anchor="middle" font-size="24" fill="{NAVY}">{month}</text>{waves}</svg>')


def card_b2(d):
    """B2 · Postage stamp / postcard: an airmail-edged postcard. Project Sidewalk is the navy airmail band across the
    top, "Greetings from the wild sidewalks of <place>" is the postcard line, the photo is a big perforated stamp
    set a little crooked, and the cancel across its corner carries the place and the photo date."""
    stripes = (f"repeating-linear-gradient(135deg, {NAVY} 0 30px, {CREAM} 30px 52px, {ORANGE} 52px 82px, "
               f"{CREAM} 82px 104px)")
    band = box(22, 22, f"background: {NAVY}; display: flex; align-items: center; padding: 0 34px; gap: 22px; "
               "box-sizing: border-box", width=1036, height=84,
               inner=f'<div style="{CAPS}; font-size: 40px; letter-spacing: 5px; color: {WHITE}">Project Sidewalk</div>'
                     f'<div style="{CAPS}; font-size: 22px; letter-spacing: 3px; color: {NAVY}; background: {YELLOW}; '
                     'padding: 7px 12px 6px">Wild Finds air mail</div>')
    greet = box(60, 122, f"color: {NAVY}; white-space: nowrap",
                inner='<div style="font-size: 27px; font-weight: 700">Greetings from the wild sidewalks of</div>'
                      f'<div style="{RAL}; font-size: 60px; line-height: 1.08">{d["place"]}</div>')
    stamp = (f'<div style="position: absolute; left: 56px; top: 236px; width: 968px; height: 560px; '
             f'transform: rotate(-1.2deg)">{perforated(968, 560)}'
             + r2.photo(d, 24, 24, 920, 512, 484, 290) + '</div>')
    facts = (f'<div style="position: absolute; right: 60px; top: 960px; text-align: right; color: {NAVY}; '
             'white-space: nowrap; display: flex; flex-direction: column; gap: 6px">'
             f'<div style="font-size: 27px; font-weight: 800">{sev_dot()}Severity 3 of 3</div>'
             '<div style="font-size: 21px; font-weight: 700">Confirmed by a reviewer</div></div>')
    return (f'<div style="position: absolute; inset: 0; background: {stripes}"></div>'
            f'<div style="position: absolute; inset: 22px; background: {CREAM}"></div>'
            + band + greet + patch(d, 196, 822, 40, rotate=9) + stamp
            + r2.headline(d, 820, size=70, left=60, color=NAVY)
            + postmark(d, 900, 824) + facts + link_credit(d, 976, NAVY, MUTED, side="left", inset=60))


# ---------------------------------------------------------------------------------------------------------------
# B3 · Ranger station sign
# ---------------------------------------------------------------------------------------------------------------

def bolts(w, h, inset=17, color=SAND_DARK):
    return "".join(f'<div style="position: absolute; {hs}: {inset}px; {vs}: {inset}px; width: 14px; height: 14px; '
                   f'border-radius: 50%; background: {color}"></div>'
                   for hs in ("left", "right") for vs in ("top", "bottom"))


def card_b3(d):
    """B3 · Ranger station sign: a park sign standing in front of the photo on two posts. A sand top board names
    the park (PROJECT SIDEWALK · WILD FINDS), the big navy enamel board carries the headline in chunky capitals
    with the patch bolted on as the park emblem, and a lower sand board lists the facts like a trailhead notice."""
    posts = "".join(box(x, 546, f"background: {SAND_DARK}; border-left: 8px solid {SAND}; box-sizing: border-box",
                        width=44, height=534) for x in (96, 940))
    top = box(56, 566, f"background: {SAND}; border: 5px solid {NAVY}; box-sizing: border-box; border-radius: 12px; "
              f"display: flex; align-items: center; justify-content: center; gap: 18px; color: {NAVY}",
              width=968, height=76,
              inner=bolts(968, 76, 14, NAVY)
              + f'<div style="{CAPS}; font-size: 38px; letter-spacing: 5px">Project Sidewalk</div>'
              f'<div style="width: 9px; height: 9px; border-radius: 50%; background: {NAVY}"></div>'
              f'<div style="{CAPS}; font-size: 28px; letter-spacing: 4px">Wild Finds area</div>')
    main = box(56, 654, f"background: {NAVY}; border: 7px solid {SAND}; box-sizing: border-box; border-radius: 18px; "
               f"box-shadow: 0 0 0 5px {NAVY}", width=968, height=224,
               inner=bolts(954, 210)
               + f'<div style="position: absolute; left: 262px; top: 0; height: 210px; display: flex; '
               f'align-items: center; {CAPS}; font-size: 74px; line-height: 1.0; letter-spacing: 1px; color: {CREAM}">'
               f'<div>{d["headline"]}</div></div>')
    low = box(56, 894, f"background: {SAND}; border: 5px solid {NAVY}; box-sizing: border-box; border-radius: 12px; "
              f"color: {NAVY}; display: flex; align-items: center; justify-content: space-between; padding: 0 44px; "
              "white-space: nowrap", width=968, height=92,
              inner=bolts(968, 92, 14, NAVY)
              + f'<div style="{RAL}; font-size: 36px">{d["place"]}</div>'
              '<div style="text-align: right; display: flex; flex-direction: column; gap: 3px">'
              f'<div style="font-size: 25px; font-weight: 800">{sev_dot(20)}Severity 3 of 3</div>'
              f'<div style="font-size: 19px; font-weight: 700">Confirmed by a reviewer · {d["date"]}</div></div>')
    foot = (f'<div style="position: absolute; left: 150px; top: 1002px; width: 780px; text-align: center; '
            f'white-space: nowrap; color: {WHITE}"><div style="font-size: 22px; font-weight: 700">{d["link"]}</div>'
            f'<div style="font-size: 18px; color: {SOFT}; margin-top: 3px">{d["credit"]}</div></div>')
    return (r2.photo(d, 0, 0, 1080, 600, 540, 296)
            + f'<div style="position: absolute; left: 0; top: 600px; width: 1080px; height: 480px; background: {NAVY}">'
            '</div>' + posts + top + main + low + patch(d, 236, 70, 640, rotate=-7) + foot)


# ---------------------------------------------------------------------------------------------------------------
# B4 · Film strip / contact sheet
# ---------------------------------------------------------------------------------------------------------------

def card_b4(d):
    """B4 · Film strip: a strip of 35 mm film running across the card at a tilt, sprocket holes and yellow edge
    print (PROJECT SIDEWALK, WILD FINDS, frame numbers that are the find number), the find in the middle frame
    with dimmed neighbor frames either side, and an orange grease-pencil ring round the frame the editor picked."""
    n = d["number"]
    sw, sh, band = 1400, 652, 66                       # the strip, and each sprocket band's height
    fx, fw, fh = 310, 780, sh - 2 * band               # the middle frame inside the strip
    holes = "".join(f'<div style="position: absolute; left: {x}px; top: {y}px; width: 34px; height: 24px; '
                    f'border-radius: 6px; background: {NAVY}"></div>'
                    for x in range(12, sw, 62) for y in (9, sh - 33))
    def edge(x, y, text, size=20):
        return box(x, y, f"{CAPS}; font-size: {size}px; letter-spacing: 3px; color: {YELLOW}; line-height: 1",
                   inner=text)
    marks = (edge(fx + 6, 40, "Project Sidewalk 400") + edge(fx + 458, 40, f"Wild Finds &nbsp;▸ {n}")
             + edge(fx + 6, sh - 60, f"{n}") + edge(fx + 360, sh - 60, f"▸ {n}A")
             + edge(fx + 560, sh - 60, "Safety film") + edge(fx - 250, 40, f"▸ {n - 1}A")
             + edge(fx + fw + 26, 40, f"▸ {n + 1}") + edge(fx + fw + 26, sh - 60, f"{n + 1}"))
    iw, ih = d["size"][0] * d["scale"], d["size"][1] * d["scale"]
    def neighbor(x, shift):
        """A neighboring frame: the same street a step along, dimmed, with no marker (it is not the find)."""
        return (f'<div style="position: absolute; left: {x}px; top: {band}px; width: {fw}px; height: {fh}px; '
                f'overflow: hidden; background: {NAVY}"><img src="{r2.ROOT}/{d["crop"]}" alt="" style="position: '
                f'absolute; left: {shift}px; top: {(fh - ih) / 2:.1f}px; width: {iw:.1f}px; height: {ih:.1f}px; '
                f'max-width: none; filter: grayscale(1); opacity: 0.38"></div>')
    ring = (f'<svg width="{fw + 120}" height="{fh + 150}" viewBox="0 0 {fw + 120} {fh + 150}" style="position: '
            f'absolute; left: {fx - 60}px; top: {band - 75}px; overflow: visible"><path d="M96,40 C300,8 640,2 '
            f'{fw + 40},30 C{fw + 108},90 {fw + 112},{fh + 50} {fw + 50},{fh + 120} C{fw - 200},{fh + 152} 260,'
            f'{fh + 148} 62,{fh + 122} C4,{fh + 50} 2,130 60,56 C90,30 150,18 214,12" fill="none" stroke="{ORANGE}" '
            'stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    strip = (f'<div style="position: absolute; left: -160px; top: 150px; width: {sw}px; height: {sh}px; '
             f'background: {INK}; transform: rotate(2.4deg); transform-origin: 700px 326px; '
             f'box-shadow: 0 6px 14px rgba(0,0,0,0.45)">{holes}{marks}'
             + neighbor(fx - fw - 22, -iw * 0.55) + neighbor(fx + fw + 22, -iw * 0.08)
             + r2.photo(d, fx, band, fw, fh, fx + fw // 2, band + 286) + ring + '</div>')
    head = (box(56, 34, f"color: {WHITE}; white-space: nowrap",
                inner=f'<div style="{CAPS}; font-size: 46px; letter-spacing: 5px; line-height: 1">Project Sidewalk</div>'
                      f'<div style="{CAPS}; font-size: 24px; letter-spacing: 4px; color: {YELLOW}; margin-top: 10px">'
                      f'Wild Finds contact sheet · frame {n}</div>'))
    return (head + strip + patch(d, 188, 846, 14, rotate=8)
            + r2.headline(d, 838, size=80) + r2.facts(d, 842)
            + box(56, 1020, f"color: {SOFT}; font-size: 22px; font-weight: 700; white-space: nowrap", inner=d["link"])
            + box(0, 1023, f"color: {SOFT}; font-size: 18px; white-space: nowrap; right: 56px; left: auto",
                  inner=d["credit"]))


# ---------------------------------------------------------------------------------------------------------------
# B5 · Collector's sighting card
# ---------------------------------------------------------------------------------------------------------------

def card_b5(d):
    """B5 · Collector's sighting card: a trading card. A thick yellow frame, the find's name in the title bar with
    its number, the photo in the art window, a sand type line for the place, a stats block (severity as the card's
    three-step bar, review, date) and the patch as the set emblem. PROJECT SIDEWALK runs along the foot."""
    title = box(64, 60, f"color: {WHITE}; display: flex; align-items: center; justify-content: space-between; "
                "white-space: nowrap", width=952, height=92,
                inner=f'<div style="{RAL}; font-size: 60px; letter-spacing: -0.5px">{one_line(d)}</div>'
                      f'<div style="{CAPS}; font-size: 25px; letter-spacing: 2px; color: {NAVY}; background: {YELLOW}; '
                      f'padding: 9px 16px 8px; border-radius: 8px">Find No. {d["number"]}</div>')
    typeline = box(58, 688, f"background: {SAND}; color: {NAVY}; display: flex; align-items: center; "
                   "padding: 0 26px; box-sizing: border-box; white-space: nowrap; border-radius: 8px",
                   width=964, height=60,
                   inner=f'<div style="{CAPS}; font-size: 22px; letter-spacing: 3px; margin-right: 14px">Sighted in'
                         f'</div><div style="{RAL}; font-size: 34px">{d["place"]}</div>')
    seg = "".join(f'<div style="width: 76px; height: 28px; background: {SEV3 if i == 2 else SOFT}; border-radius: 5px; '
                  f'{"box-shadow: 0 0 0 3px " + WHITE + ";" if i == 2 else ""}"></div>' for i in range(3))
    def stat(label, value):
        return (f'<div style="display: flex; align-items: center; height: 50px; border-bottom: 2px solid '
                f'rgba(213,211,228,0.3)"><div style="{CAPS}; font-size: 20px; letter-spacing: 3px; color: {YELLOW}; '
                f'width: 152px">{label}</div>{value}</div>')
    stats = box(72, 754, f"color: {WHITE}; white-space: nowrap", width=640,
                inner=stat("Severity", f'<div style="display: flex; gap: 8px; margin-right: 18px">{seg}</div>'
                           '<div style="font-size: 27px; font-weight: 800">3 of 3</div>')
                + stat("Review", '<div style="font-size: 23px; font-weight: 700">Confirmed by a reviewer</div>')
                + stat("Photo", f'<div style="font-size: 23px; font-weight: 700">{d["date"].replace("Photo ", "")}'
                                '</div>'))
    foot = (box(72, 930, f"display: flex; align-items: center; gap: 18px; white-space: nowrap",
                inner=f'<div style="{CAPS}; font-size: 38px; letter-spacing: 4px; color: {WHITE}; line-height: 1">'
                      f'Project Sidewalk</div><div style="{CAPS}; font-size: 20px; letter-spacing: 3px; '
                      f'color: {YELLOW}; line-height: 1; border: 2.5px solid {YELLOW}; padding: 6px 10px 5px; '
                      'border-radius: 6px">Wild Finds</div>')
            + box(72, 986, f"color: {WHITE}; font-size: 22px; font-weight: 700; white-space: nowrap", inner=d["link"])
            + box(0, 989, f"color: {SOFT}; font-size: 18px; white-space: nowrap; right: 72px; left: auto",
                  inner=d["credit"]))
    return (f'<div style="position: absolute; inset: 0; background: {YELLOW}"></div>'
            f'<div style="position: absolute; inset: 24px; background: {NAVY}; border-radius: 30px"></div>'
            f'<div style="position: absolute; inset: 36px; border: 3px solid {SAND}; border-radius: 20px"></div>'
            + title
            + f'<div style="position: absolute; left: 58px; top: 158px; width: 964px; height: 524px; '
            f'background: {SAND}; border-radius: 8px"></div>'
            + r2.photo(d, 64, 164, 952, 512, 540, 448)
            + typeline + stats + patch(d, 226, 786, 700, rotate=7) + foot)


CARDS = {"B1": card_b1, "B2": card_b2, "B3": card_b3, "B4": card_b4, "B5": card_b5}


def card_page(key, d):
    return r2.page(f"Wild Finds card {key}", '<div style="width: 1080px; height: 1080px; position: relative; '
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
