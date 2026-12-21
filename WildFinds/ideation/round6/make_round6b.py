#!/usr/bin/env python3
"""Round 6b: Jon's picks C1 and C4, with the rider moved left (C1b, C4b), on six more finds from the shortlist so
the patch can be judged against different photos, label types and headlines (Jon, 2026-12-19).

The finds come from finds.json (`fetch_finds.py`); each photo is scaled just enough to cover the band with the
marker on the label's recorded click point, as round 2's `photo` requires.

Usage:
    python3 series/review/wild-finds-round6/make_round6b.py               # C1b and C4b on every find
    python3 series/review/wild-finds-round6/make_round6b.py C1c C1d C1e   # other patches (round 6c)
"""
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("make_round6", HERE / "make_round6.py")
r6 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(r6)
r2, r5 = r6.r2, r6.r5

# Short headlines for the shortlist's own "why striking" notes. Numbers follow Jon's 2026-12-20 order: Burnaby is the
# inaugural find and CDMX the second; West Chester is 3, and Chicago and St. Louis are not yet scheduled.
HEADLINES = {
    "chicago-il:24566": ("A truck on<br>the sidewalk", 9),
    "cliffside-park-nj:24995": ("Rubble fills<br>the path", 4),
    "cdmx:43205": ("Sidewalk<br>in pieces", 2),
    "st-louis-mo:7964": ("Roots ate<br>the sidewalk", 10),
    "burnaby:1804": ("Steps across<br>the sidewalk", 1),
    "santiago-chile:25492": ("No room<br>to pass", 5),
}
TOP, H, MX, MY = 92, 580, 540, 92 + 310   # card H0's photo band and marker point, as make_round6.card


def cover_scale(size, marker):
    """The smallest scale (with 4% slack) at which the crop covers the band around the marker."""
    w, h = size
    fx, fy = marker[0] / w, marker[1] / h
    need = max(MX / (fx * w), (1080 - MX) / ((1 - fx) * w), (MY - TOP) / (fy * h), (TOP + H - MY) / ((1 - fy) * h))
    return need * 1.04


def photo(d):
    """Round 2's photo band, with the chip and marker icon switched to this find's label type."""
    html = r2.photo(d, 0, TOP, 1080, H, MX, MY)
    name = d["type_name"][0] + d["type_name"][1:].lower()
    return (html.replace("Obstacle_small.svg", f'{d["label_type"]}_small.svg')
            .replace("Obstacle in path marker", f"{name} marker").replace("Obstacle in path", name))


def card(key, d):
    return (photo(d) + r5.finder(TOP, H, MX, MY) + r5.topbar() + r5.band(d, TOP + H)
            + r2.headline(d, 780, size=90, left=48) + r5.footer(d) + r6.placed_patch(key, d["number"], 208, 830, 770))


if __name__ == "__main__":
    keys = sys.argv[1:] or ["C1b", "C4b"]
    for uid, f in json.loads((HERE / "finds.json").read_text()).items():
        w, h = f["size"]
        f["scale"] = cover_scale(f["size"], (f["marker"][0] * w, f["marker"][1] * h))   # marker is a fraction
        f["headline"], f["number"] = HEADLINES[uid]
        for key in keys:
            r6.write(f"card{key}-{uid.split(':')[0]}", r5.card_page_html(f"Wild Finds card {key}", card(key, f)),
                     1080, 1080)
