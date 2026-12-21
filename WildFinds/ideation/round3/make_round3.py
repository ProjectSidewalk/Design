#!/usr/bin/env python3
"""Round 3 of the Wild Finds branding: five riffs on round 2's field patch (logo 1), and card 2 (specimen plate)
with the patch standing in for the Project Sidewalk footer logo, so a card carries one logo, not two.

Built on round 2's drawing code (`../wild-finds-round2/make_round2.py`), which is imported, not copied.

THE RIDER FACES RIGHT. Every scope points to +x; the hat cord trails to -x. Look at every output after a change.

The ground: round 2's patch drew its own three-color arc, concentric with the PATCH, and set the rider on it off
centre, so the wheel sat on the green end. In the Project Sidewalk logo the three segments are concentric with the
WHEEL: they wrap its lower-left, from nine o'clock round to about half past four. Every patch here uses the logo's
own segments (`sidewalk=True`), so the rider sits in them as it does in the logo.

Usage:
    python3 series/review/wild-finds-round3/make_round3.py            # writes every .html and .png beside this file
    python3 series/review/wild-finds-round3/make_round3.py patch-b    # only the outputs whose name starts with this
"""
import importlib.util
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("make_round2", HERE.parent / "wild-finds-round2/make_round2.py")
r2 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(r2)

NAVY, WHITE, SOFT, SAND, SAND_DARK = r2.NAVY, r2.WHITE, r2.SOFT, r2.SAND, r2.SAND_DARK
CREAM, MUTED, RAL = r2.CREAM, r2.MUTED, r2.RAL
HX, HY, HR = r2.HX, r2.HY, r2.HR
GAP = r2.GAP
FIST = r2.FIST


# ---------------------------------------------------------------------------------------------------------------
# Scopes, in the logo's 1296 box
# ---------------------------------------------------------------------------------------------------------------

def spyglass(fg=WHITE, edge=NAVY, rim=SOFT, scale=1.3):
    """A three-draw handheld telescope at the eye, pointing right and a little up, after the older spyglass mark
    (SidewalkDesign Logos/Logo_Spyglass). Each draw is wider than the one behind it; brass-free, in the rider's
    color, with a soft rim at the objective."""
    x, y = HX + HR - 10, HY - 6
    draws = "".join(f'<rect x="{x0}" y="{-h / 2}" width="{w}" height="{h}" rx="12" fill="{fg}" stroke="{edge}" '
                    f'stroke-width="{GAP}" paint-order="stroke"/>'
                    for x0, w, h in ((0, 120, 58), (104, 136, 80), (224, 150, 108)))
    bands = "".join(f'<rect x="{x0}" y="{-h / 2}" width="14" height="{h}" fill="{rim}"/>'
                    for x0, h in ((92, 58), (210, 80)))
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate(-10) scale({scale})">{draws}{bands}'
            f'<rect x="360" y="-56" width="18" height="112" rx="7" fill="{rim}"/></g>')


def spotting_scope(fg=WHITE, edge=NAVY, rim=SOFT):
    """A birder's spotting scope on a tripod in front of the rider: the eyepiece at the eye, the body angled up
    to the right, and three legs to the ground ahead of the footrest."""
    hx, hy = 1265, 300                 # the tripod head
    legs = "".join(f'<line x1="{hx}" y1="{hy}" x2="{x2}" y2="930" stroke="{edge}" stroke-width="{40 + 2 * GAP}" '
                   f'stroke-linecap="round"/><line x1="{hx}" y1="{hy}" x2="{x2}" y2="930" stroke="{c}" '
                   f'stroke-width="40" stroke-linecap="round"/>'
                   for x2, c in ((1395, rim), (1130, fg), (1300, fg)))
    body = (f'<g transform="translate({HX + HR - 6:.1f} {HY + 4:.1f}) rotate(-12)">'
            # eyepiece, then the angled body, then the wide objective
            f'<rect x="0" y="-30" width="110" height="60" rx="14" fill="{fg}" stroke="{edge}" stroke-width="{GAP}" '
            'paint-order="stroke"/>'
            f'<path d="M96,-54 L330,-74 Q350,-76 350,-56 V56 Q350,76 330,74 L96,54 Z" fill="{fg}" stroke="{edge}" '
            f'stroke-width="{GAP}" stroke-linejoin="round" paint-order="stroke"/>'
            f'<rect x="336" y="-88" width="70" height="176" rx="16" fill="{fg}" stroke="{edge}" stroke-width="{GAP}" '
            'paint-order="stroke"/>'
            f'<rect x="392" y="-76" width="16" height="152" rx="6" fill="{rim}"/></g>')
    mount = (f'<rect x="{hx - 34}" y="{hy - 120}" width="68" height="130" rx="14" fill="{fg}" stroke="{edge}" '
             f'stroke-width="{GAP}" paint-order="stroke"/>')
    return legs + mount + body


def binoculars(fg=WHITE, edge=NAVY, far=SOFT):
    return r2.binoculars(fg, edge, far)


def small_spyglass(fg=WHITE, edge=NAVY, rim=SOFT):
    """The spyglass about 15% smaller, for patch E (Jon, 2026-12-18: the full-size one crowded the rider)."""
    return spyglass(fg, edge, rim, scale=1.1)


SCOPES = {"binoculars": binoculars, "spyglass": spyglass, "tripod": spotting_scope, "spyglass_small": small_spyglass}


def rider(scope, fg=WHITE, edge=NAVY, far=SOFT, hat=None, ground=True):
    """The rider (in `fg`, the logo's segments under the wheel if `ground`) with one scope and the boonie, as SVG
    in the logo's 1296 box."""
    return r2.body(fg, sidewalk=ground) + SCOPES[scope](fg, edge, far) + r2.boonie(*(hat or (edge,)))


# The rider with its ground fills about this box (x, y, w, h) of the 1296 logo box; the tripod reaches further right.
BOX = {"binoculars": (110, -110, 1290, 1290), "spyglass": (110, -110, 1420, 1290), "tripod": (110, -110, 1390, 1290),
       "spyglass_small": (110, -110, 1346, 1290)}


def placed(x, y, w, scope, **kw):
    """The rider placed with its box's top left at (x, y), `w` wide."""
    bx, by, bw, bh = BOX[scope]
    return (f'<svg x="{x}" y="{y}" width="{w}" height="{w * bh / bw:.1f}" viewBox="{bx} {by} {bw} {bh}" '
            f'overflow="visible">{rider(scope, **kw)}</svg>')


# ---------------------------------------------------------------------------------------------------------------
# Five patches, each an 800 x 800 design
# ---------------------------------------------------------------------------------------------------------------

def _shell(arc_text, inner, bottom=None, rim=SAND, ground_fill=NAVY, ink=WHITE, top_size=80, uid="p"):
    """The round-2 patch shell: sand merrowed rim, navy field, dashed stitching, `arc_text` on the top arc, and
    optionally `bottom` text on the bottom arc (read left to right, upright)."""
    bot = ""
    if bottom:
        bot = (f'<path id="{uid}b" d="M138,400 A262,262 0 0 0 662,400" fill="none"/>'
               f'<text font-size="44" letter-spacing="6" fill="{ink}"><textPath href="#{uid}b" startOffset="50%" '
               f'text-anchor="middle">{bottom}</textPath></text>')
    return (f'<svg viewBox="0 0 800 800" width="800" height="800"><circle cx="400" cy="400" r="392" fill="{rim}"/>'
            f'<circle cx="400" cy="400" r="368" fill="{ground_fill}"/>'
            f'<circle cx="400" cy="400" r="346" fill="none" stroke="{rim}" stroke-width="5" stroke-dasharray="15 10" '
            'stroke-linecap="round"/>'
            f'<path id="{uid}t" d="M156,400 A244,244 0 0 1 644,400" fill="none"/>'
            f'<text font-size="{top_size}" letter-spacing="8" fill="{ink}"><textPath href="#{uid}t" startOffset="50%" '
            f'text-anchor="middle">{arc_text}</textPath></text>{bot}{inner}</svg>')


def patch_a(number=None):
    """A · True ground: round 2's patch, binoculars, with the logo's own segments under the wheel."""
    return _shell("WILD FINDS", placed(180, 240, 440, "binoculars"), uid="pa")


def patch_b(number=None):
    """B · Spyglass: the same patch with a three-draw handheld telescope."""
    return _shell("WILD FINDS", placed(170, 250, 450, "spyglass"), uid="pb")


def patch_c(number=None):
    """C · Tripod scope: a birder's spotting scope on a tripod ahead of the rider. Calmer than a held prop: the
    rider is set up and watching, not hunting."""
    return _shell("WILD FINDS", placed(166, 250, 456, "tripod"), uid="pc")


def patch_d(number=None):
    """D · Seal: spyglass, "WILD FINDS" on top and "PROJECT SIDEWALK" on the bottom arc, so the patch carries the
    attribution and can be a card's only logo."""
    return _shell("WILD FINDS", placed(214, 232, 372, "spyglass"), bottom="PROJECT SIDEWALK", uid="pd")


def patch_e(number=1):
    """E · Numbered ribbon: the spyglass patch with a navy banner across its foot carrying the find number, so
    the mark itself says which find this is. The banner's tails pass over the rim."""
    ribbon = "M120,642 H680 L652,690 L680,738 H120 L148,690 Z"
    return _shell("WILD FINDS", placed(200, 252, 387, "spyglass_small")
                  + f'<path d="{ribbon}" fill="{NAVY}" stroke="{SAND}" stroke-width="8" stroke-linejoin="round"/>'
                  f'<text x="400" y="712" text-anchor="middle" font-size="60" letter-spacing="6" fill="{SAND}">'
                  f'No. {number}</text>', uid="pe")


PATCHES = {"a": patch_a, "b": patch_b, "c": patch_c, "d": patch_d, "e": patch_e}
LABELS = {"a": "True ground", "b": "Spyglass", "c": "Tripod scope", "d": "Seal", "e": "Numbered ribbon"}


def scaled(key, px, style=""):
    return (f'<div style="width: {px}px; height: {px}px; flex: none; {style}"><div style="width: 800px; height: 800px; '
            f'transform: scale({px / 800:.4f}); transform-origin: 0 0">{PATCHES[key]()}</div></div>')


def patch_page(key):
    return r2.page(f"Wild Finds patch {key}", '<div style="width: 800px; height: 800px; background: #DEDCE6">'
                   f'<div style="filter: drop-shadow(0 6px 10px rgba(45,42,63,0.28))">{scaled(key, 800)}</div></div>')


# ---------------------------------------------------------------------------------------------------------------
# Card 2 with the patch as its only logo
# ---------------------------------------------------------------------------------------------------------------

def _plate(d, record_rows=None):
    """Card 2's paper ground, framed photo, headline and field record, with no logo anywhere."""
    def row(label, value, style):
        return (f'<div style="display: flex; align-items: baseline; justify-content: space-between; padding: 9px 0 8px; '
                f'border-top: 2px solid rgba(45,42,63,0.22)"><div style="font-size: 14px; font-weight: 800; '
                f'letter-spacing: 2.5px; color: {MUTED}">{label}</div><div style="{style}">{value}</div></div>')
    sev = (f'<span style="display: inline-block; width: 20px; height: 20px; border-radius: 50%; background: {r2.SEV3}; '
           f'border: 2.5px solid {NAVY}; box-sizing: border-box; margin-right: 9px; vertical-align: -2px"></span>'
           'Severity 3 of 3')
    rows = [("PLACE", d["place"], f"{RAL}; font-size: 27px"), ("RATING", sev, "font-size: 25px; font-weight: 800"),
            ("REVIEW", "Confirmed by a reviewer", "font-size: 21px; font-weight: 600"),
            ("DATE", d["date"], "font-size: 21px; font-weight: 600")] + (record_rows or [])
    record = (f'<div style="position: absolute; right: 56px; top: 690px; width: 392px; color: {NAVY}; white-space: nowrap">'
              + "".join(row(*r) for r in rows) + '<div style="border-top: 2px solid rgba(45,42,63,0.22)"></div></div>')
    return (f'<div style="position: absolute; inset: 0; background: {CREAM}"></div>'
            '<div style="position: absolute; left: 34px; top: 34px; width: 1012px; height: 612px; background: #FFFFFF; '
            'box-shadow: 0 3px 10px rgba(45,42,63,0.28)"></div>'
            + r2.photo(d, 44, 44, 992, 592, 540, 340)
            + r2.headline(d, 688, 88, color=NAVY) + record)


def _link(d, top, side="right"):
    """The label link and photo credit, set against the card's `side` edge."""
    return (f'<div style="position: absolute; {side}: 56px; top: {top}px; text-align: {side}; display: flex; '
            f'flex-direction: column; gap: 6px; color: {NAVY}"><div style="font-size: 22px; font-weight: 700; '
            f'white-space: nowrap">{d["link"]}</div><div style="font-size: 18px; color: {MUTED}; white-space: nowrap">'
            f'{d["credit"]}</div></div>')


PATCH_SHADOW = "filter: drop-shadow(0 3px 6px rgba(45,42,63,0.35));"


def card_x(d):
    """X · Footer patch + lockup: the spyglass patch where the footer logo was, with "WILD FINDS No. N" and "a
    Project Sidewalk series" set beside it, so the name Project Sidewalk is still on the card as words."""
    return (_plate(d)
            + f'<div style="position: absolute; left: 40px; top: 900px; {PATCH_SHADOW}">{scaled("b", 150)}</div>'
            + f'<div style="position: absolute; left: 206px; top: 934px; color: {NAVY}; white-space: nowrap; '
            f'display: flex; flex-direction: column; gap: 4px"><div style="{RAL}; font-size: 34px; letter-spacing: 1px">'
            f'WILD FINDS <span style="color: {MUTED}; font-size: 26px">No. {d["number"]}</span></div>'
            f'<div style="font-size: 21px; font-weight: 700; color: {MUTED}">a Project Sidewalk series</div></div>'
            + _link(d, 898))


def card_y(d):
    """Y · Footer seal: patch D, which says PROJECT SIDEWALK on its own bottom arc, alone where the footer logo
    was; the find number moves into the field record."""
    return (_plate(d, [("FIND", f"No. {d['number']}", f"{RAL}; font-size: 23px")])
            + f'<div style="position: absolute; left: 40px; top: 872px; {PATCH_SHADOW}">{scaled("d", 180)}</div>'
            + _link(d, 976))


def card_z(d):
    """Z · Stamped plate: the seal stamped over the photo frame's top-left corner, where the tag hung, slightly
    tilted; the footer keeps only the link and credit, and the find number joins the field record."""
    return (_plate(d, [("FIND", f"No. {d['number']}", f"{RAL}; font-size: 23px")])
            + f'<div style="position: absolute; left: 6px; top: 6px; transform: rotate(-8deg); {PATCH_SHADOW}">'
            f'{scaled("d", 210)}</div>'
            + _link(d, 966, side="left"))


CARDS = {"x": card_x, "y": card_y, "z": card_z}


def card_page(key, d):
    return r2.page(f"Wild Finds card {key}", '<div style="width: 1080px; height: 1080px; position: relative; '
                   f"overflow: hidden; font-family: 'Mulish', sans-serif; font-variant-numeric: lining-nums; "
                   f'background: {NAVY}; color: {WHITE}">{CARDS[key](d)}</div>')


if __name__ == "__main__":
    only = sys.argv[1] if len(sys.argv) > 1 else ""
    jobs = [(f"patch-{k}", patch_page(k), 800) for k in PATCHES]
    jobs += [(f"card-{k}{suffix}", card_page(k, d), 1080) for suffix, d in r2.FINDS.items() for k in CARDS]
    for name, html, size in jobs:
        if not name.startswith(only):
            continue
        # round 2's pages use ../../.. relative URLs, which hold from this sibling folder too
        (HERE / f"{name}.html").write_text(html.replace('src="assets/', 'src="../wild-finds-round2/assets/'))
        r2.shoot(HERE / f"{name}.html", HERE / f"{name}.png", size, size)
        if name.startswith("patch"):
            subprocess.run(["sips", "-z", "120", "120", str(HERE / f"{name}.png"), "--out",
                            str(HERE / f"{name}@feed.png")], capture_output=True, check=True)
        print(HERE / f"{name}.png")
