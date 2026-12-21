#!/usr/bin/env python3
"""Fetch more Wild Finds from the shortlist (series/wild-finds-2026-12.csv) for round 6 previews: each label's
stored crop, marker, type name, date and short link, through cards/sources.py. Writes finds.json beside this file.

Usage:
    python3 series/review/wild-finds-round6/fetch_finds.py chicago-il:24566 cdmx:43205 ...
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / "cards"))
import sources as S  # noqa: E402

out = {}
reader = S.Reader()
for uid in sys.argv[1:]:
    city_id, label_id = uid.split(":")
    city = S.read_city(reader, city_id)
    label = S.read_label(reader, city, int(label_id))
    ltype = S.read_label_type(reader, city, label["label_type"])
    path, w, h = S.fetch_crop(reader, city, label, REPO / "cards/cache" / city_id)
    m = label["crop_marker"]   # already a fraction of the crop, as round 2 wants
    out[uid] = dict(crop=str(path.relative_to(REPO)), size=(w, h), marker=(m["x"], m["y"]),
                    label_type=label["label_type"], type_name=ltype["display_name"], severity=label["severity"],
                    place=city["place"], date=f"Photo {label['photo_month']}", credit=label["credit"],
                    link=S.short_link(reader, city, int(label_id))[0].removeprefix("https://"), human_agree=label["human_agree"])
    print(uid, out[uid])
(HERE / "finds.json").write_text(json.dumps(out, indent=1))
