"""Translate the loading animation's Lottie export into a plain animated SVG (#6195).

The source is Animation/RotatingWheel/v4/loader.json, exported with the LottieFiles After Effects plugin from
RotatingWheelAnimation_ArmMovement.aep. The SVG keeps the comp's 1296x1296 box, so the seasonal overlays drawn for
the WebP loader line up with it unchanged, and replaces the Lottie runtime with CSS keyframes.

The comp is 60 frames at 29.97 fps, but its motion is a 30-frame (1 s) loop: the wheel turns 360 degrees in 60
frames and is symmetric under a half turn, the arm pushes once in frames 0-30, and the panels fade in and reset at
frame 28. The second half of the comp repeats the panels with the arm held still, which the shipped WebP does not
show, so one 1 s cycle is the loop.

The wheel's third group is white, under the two dark halves: a hub disc joined to a bar that shows as the spokes
through the gap between the halves. The hub is cut out (Jon, 2026-12-16: hub transparent, spokes white), so the
loader reads on any background while the spokes keep their white.

Seasonal loaders take their art from the same files as the season's navbar logo: the three panel colours (and the
Pride fan) from the round-4/round-6 logo, extras that sit on the sidewalk (the sleigh's runner and bells, the sprout)
from the same file, and the hat or Lunar New Year's arm and lantern from the shipped loader overlay. Every loader
uses the overlays' padded viewBox (-80 -250 1456 1456), so the page places all of them with one CSS rule.

Usage:
    python3 Seasonal/src/gen_loader.py <path to SidewalkWebpage checkout>
        # writes Seasonal/loader/loader.svg, loader-<season>[-<year>].svg and preview.html
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "Animation/RotatingWheel/v4/loader.json"
OUT = ROOT / "Seasonal/loader"

SEASONAL = ROOT / "Seasonal"
VIEWBOX = "-80 -250 1456 1456"  # the shipped loader overlays' box; it leaves room above the head for hats

# season id -> (navbar logo art, loader overlay in the webpage's public/images/seasonal/, or None)
SEASONS = {
    "christmas": ("round4/logo-christmas-santa-classic-small.svg", "loader-hat-santa.svg"),
    "christmas-eve": ("round4/logo-christmas-sleigh-fan-small.svg", "loader-hat-santa.svg"),
    "idpd": ("round4/logo-idpd-purple-santa-small.svg", "loader-hat-santa.svg"),
    "new-year": ("round4/logo-newyear-party-gold-27-small.svg", "loader-hat-party-{year}.svg"),
    "lunar-new-year": ("round6/logo-lunar-flagarm-bent.svg", "loader-hat-lantern.svg"),
    "earth-day": ("round4/logo-earthday-sprout-bloom.svg", None),
    "disability-pride": ("round4/logo-disability-pride.svg", None),
    "halloween": ("round4/logo-halloween-witch-patched-buckle-orange-small.svg", "loader-hat-witch.svg"),
}
NEW_YEARS = range(2027, 2032)  # the party hat carries the year, as the navbar's does
ALWAYS_SHOWN_EXTRAS = {"christmas-eve"}  # seasons whose sidewalk extras don't fade with the panels

CYCLE_FRAMES = 30
CYCLE_S = 1.0


def fmt(x):
    """Format a coordinate compactly (two decimals, no trailing zeros)."""
    s = f"{x:.2f}".rstrip("0").rstrip(".")
    return "0" if s == "-0" else s


def path_d(shape):
    """Convert a Lottie bezier shape (vertices with relative in/out tangents) to an SVG path string."""
    v, i, o, closed = shape["v"], shape["i"], shape["o"], shape["c"]
    n = len(v)
    parts = [f"M{fmt(v[0][0])} {fmt(v[0][1])}"]
    last = n if closed else n - 1
    for k in range(last):
        a, b = k, (k + 1) % n
        c1 = (v[a][0] + o[a][0], v[a][1] + o[a][1])
        c2 = (v[b][0] + i[b][0], v[b][1] + i[b][1])
        parts.append(f"C{fmt(c1[0])} {fmt(c1[1])} {fmt(c2[0])} {fmt(c2[1])} {fmt(v[b][0])} {fmt(v[b][1])}")
    if closed:
        parts.append("Z")
    return "".join(parts)


def hex_color(rgb):
    """Lottie 0-1 RGB to a #rrggbb string."""
    return "#" + "".join(f"{round(c * 255):02x}" for c in rgb[:3])


HUB_RADIUS = 99  # the white group's disc, which is also the dark halves' hub hole


def layer_paths(layer, cut_hub=False):
    """Return (d, fill) for each group of a shape layer, bottom-most first (Lottie lists the top group first)."""
    out = []
    for g in reversed(layer["shapes"]):
        sh = next(x for x in g["it"] if x["ty"] == "sh")["ks"]["k"]
        fill = hex_color(next(x for x in g["it"] if x["ty"] == "fl")["c"]["k"])
        tr = next(x for x in g["it"] if x["ty"] == "tr")
        px, py = tr["p"]["k"][:2]
        # Bake the group offset into the path so each layer is one transform deep.
        shifted = {
            "v": [[x + px, y + py] for x, y in sh["v"]],
            "i": sh["i"], "o": sh["o"], "c": sh["c"],
        }
        d = path_d(shifted)
        if cut_hub and fill == "#ffffff":
            # An even-odd circle subpath removes the disc; what is left is the spoke bar outside the hub.
            r = HUB_RADIUS
            d += (f"M{fmt(px + r)} {fmt(py)}A{r} {r} 0 1 0 {fmt(px - r)} {fmt(py)}"
                  f"A{r} {r} 0 1 0 {fmt(px + r)} {fmt(py)}Z")
            out.append((d, fill + '" fill-rule="evenodd'))
            continue
        out.append((d, fill))
    return out


def static_value(prop):
    """A layer transform property's value, whether animated (first keyframe) or not."""
    return prop["k"][0]["s"] if prop.get("a") == 1 else prop["k"]


def keyframes(prop):
    """Keyframes of an animated property as (frame, value list) pairs within the first cycle."""
    return [(k["t"], k["s"]) for k in prop["k"] if k["t"] <= CYCLE_FRAMES]


def pct(frame):
    """A frame number as a percentage of the loop."""
    return fmt(100 * frame / CYCLE_FRAMES) + "%"


def season_art(logo_file):
    """Pull what a loader needs from a season's navbar logo.

    Returns the three panel fills in loader order (right, middle, left: the order they fade in), the Pride fan's
    base and segments if the logo has one, and the extras drawn after the wheel and before any hat.
    """
    s = (SEASONAL / logo_file).read_text()
    fan = re.findall(r'<path class="seg"[^>]*/>', s)
    base = re.search(r'<path fill="#595959"[^>]*/>', s) if fan else None
    fills = re.findall(r'<path fill="(#[0-9a-fA-F]{6})"', s)[:3]
    wheel_end = s.find("</g>", s.find('<g fill="#2d2a3f">')) + 4
    hat = s.find('<g class="hat"')
    extras = s[wheel_end:hat if hat > 0 else s.rfind("</svg>")]
    if "round6" in logo_file:
        extras = ""  # the raised arm, pole and lantern come from the loader overlay
    return fills[::-1], (base.group(0) if base else None), fan, extras


def overlay_inner(webpage, name):
    """The body of a shipped loader overlay (its sway <style> included), unwrapped from its <svg>."""
    s = (Path(webpage) / "public/images/seasonal" / name).read_text()
    assert f'viewBox="{VIEWBOX}"' in s, f"{name} is not in the loader box"
    return s[s.index(">", s.index("<svg")) + 1:s.rindex("</svg>")]


LOGO_HEAD = (949.36, 135.23)  # the head circle's centre in the logo art (Logos/.../WheelchairCircleCentered.svg)


def comp_offset(head):
    """The shift that moves the AE comp onto the logo art, measured from the head circle (about -44, -42)."""
    ks = head["ks"]
    ax, ay = static_value(ks["a"])[:2]
    px, py = static_value(ks["p"])[:2]
    g = head["shapes"][0]
    gx, gy = next(x for x in g["it"] if x["ty"] == "tr")["p"]["k"][:2]
    v = next(x for x in g["it"] if x["ty"] == "sh")["ks"]["k"]["v"]
    cx = px - ax + gx + (min(x for x, _ in v) + max(x for x, _ in v)) / 2
    cy = py - ay + gy + (min(y for _, y in v) + max(y for _, y in v)) / 2
    return LOGO_HEAD[0] - cx, LOGO_HEAD[1] - cy


def fade_rule(cls, start, end):
    """Opacity keyframes that fade cls in over frames start-end and reset with the panels at frame 28."""
    return (f".{cls}{{opacity:0;animation:{cls} {CYCLE_S}s linear infinite}}@keyframes {cls}{{0%,{pct(start)}"
            f"{{opacity:0}}{pct(end)},{pct(27)}{{opacity:1}}{pct(28)},100%{{opacity:0}}}}")


def build(season=None, webpage=None, year=None):
    """Build a loader SVG from the Lottie export and return its text: plain, or dressed for a season.

    Layers stack as in the comp (Lottie lists them top first): the sidewalk under the rider, then legs, body, arm,
    wheel and head. The comp sits OFFSET away from the logo art, so every layer is shifted back onto it; that puts the
    rider exactly where the navbar logo's hats, Pride fan, sleigh and sprout expect him.
    """
    data = json.loads(SRC.read_text())
    art = season_art(SEASONS[season][0]) if season else None
    layers = {l["nm"].replace(" Outlines", ""): l for l in data["layers"]}
    dx, dy = comp_offset(layers["Head"])
    css, under, rider = [], [], []

    def transform(layer):
        ks = layer["ks"]
        ax, ay = static_value(ks["a"])[:2]
        px, py = static_value(ks["p"])[:2]
        return ax, ay, px + dx, py + dy

    # The sidewalk: opacity keyframes within the first cycle; each panel is hidden from the reset to the loop's end.
    fills, base, fan, extras = art if art else (None, None, [], "")
    if fan:
        # The Pride fan's five bands fade in one after another across the panels' window (frames 0-22), starting at
        # the right as the panels do; the charcoal base fades in with the first band.
        lo, hi = 0, 22
        step = (hi - lo) / len(fan)
        under.append(base.replace("<path ", '<path class="f0" ', 1))
        css.append(fade_rule("f0", lo, lo + step))
        for k, seg in enumerate(reversed(fan)):
            cls = f"f{k + 1}"
            under.append(re.sub(r'class="seg" style="--i:\d+"', f'class="{cls}"', seg))
            css.append(fade_rule(cls, lo + k * step, lo + (k + 1) * step))
    else:
        for idx, (name, cls) in enumerate([("Red Sidewalk Panel", "p1"), ("Yellow Sidewalk Panel", "p2"),
                                           ("Green Sidewalk Panel", "p3")]):
            l = layers[name]
            ax, ay, px, py = transform(l)
            kf = keyframes(l["ks"]["o"])
            steps = [(0, 0)] if kf[0][0] > 0 else []
            steps += [(t, v[0] / 100) for t, v in kf]
            steps.append((CYCLE_FRAMES, 0))
            rule = "".join(f"{pct(t)}{{opacity:{fmt(v)}}}" for t, v in steps)
            for d, fill in layer_paths(l):
                fill = fills[idx] if fills else fill
                under.append(f'<path class="{cls}" transform="translate({fmt(px - ax)} {fmt(py - ay)})" '
                             f'fill="{fill}" d="{d}"/>')
            css.append(f".{cls}{{opacity:0;animation:{cls} {CYCLE_S}s linear infinite}}@keyframes {cls}{{{rule}}}")

    def static(name):
        l = layers[name]
        ax, ay, px, py = transform(l)
        for d, fill in layer_paths(l):
            rider.append(f'<path transform="translate({fmt(px - ax)} {fmt(py - ay)})" fill="{fill}" d="{d}"/>')

    static("Legs")
    static("Body Core")

    # Arm: position and rotation keyframes about its anchor (AE's default linear handles).
    l = layers["Arm"]
    ks = l["ks"]
    ax, ay = static_value(ks["a"])[:2]
    pos, rot = keyframes(ks["p"]), keyframes(ks["r"])
    assert [t for t, _ in pos] == [t for t, _ in rot], "arm keys must share frames"

    def arm_at(p, r):
        return f"translate({fmt(p[0] + dx)}px,{fmt(p[1] + dy)}px) rotate({fmt(r[0])}deg)"

    steps = "".join(f"{pct(t)}{{transform:{arm_at(p, r)}}}" for (t, p), (_, r) in zip(pos, rot))
    arm = "".join(f'<path fill="{f}" d="{d}"/>' for d, f in layer_paths(l))
    rider.append(f'<g class="arm"><g transform="translate({fmt(-ax)} {fmt(-ay)})">{arm}</g></g>')
    css.append(f".arm{{transform:{arm_at(pos[0][1], rot[0][1])};animation:arm {CYCLE_S}s linear infinite}}"
               f"@keyframes arm{{{steps}}}")

    # Wheel: rotates about its anchor; 360 degrees per 60 frames, so 180 per cycle (the wheel is half-turn symmetric).
    l = layers["Wheel"]
    ax, ay, px, py = transform(l)
    full = l["ks"]["r"]["k"][-1]["s"][0] - l["ks"]["r"]["k"][0]["s"][0]
    per_cycle = full * CYCLE_FRAMES / l["ks"]["r"]["k"][-1]["t"]
    wheel = "".join(f'<path fill="{f}" d="{d}"/>' for d, f in layer_paths(l, cut_hub=True))
    rider.append(f'<g class="wheel"><g transform="translate({fmt(-ax)} {fmt(-ay)})">{wheel}</g></g>')
    at = f"translate({fmt(px)}px,{fmt(py)}px) rotate"
    css.append(f".wheel{{transform:{at}(0deg);animation:wheel {CYCLE_S}s linear infinite}}"
               f"@keyframes wheel{{to{{transform:{at}({fmt(per_cycle)}deg)}}}}")

    static("Head")

    # Extras sit over the rider as in the navbar logo. The sleigh's runner and bells stay put (Jon, 2026-12-16: the
    # sleigh is always visible, so the rider rides it while its panels fill); the sprout arrives with the last panel.
    if extras.strip() and season in ALWAYS_SHOWN_EXTRAS:
        rider.append(f"<g>{extras}</g>")
    elif extras.strip():
        rider.append(f'<g class="x">{extras}</g>')
        css.append(fade_rule("x", 14, 22))

    overlay = ""
    if season and SEASONS[season][1]:
        overlay = overlay_inner(webpage, SEASONS[season][1].format(year=year))

    # Under reduced motion the loader is the static logo: everything shown, wheel and arm at rest.
    faders = ",".join([".p1", ".p2", ".p3", ".x"] + [f".f{k}" for k in range(len(fan) + 1)])
    css.append(f"@media (prefers-reduced-motion:reduce){{.wheel,.arm,{faders}{{animation:none}}{faders}{{opacity:1}}}}")
    css.append(".wheel,.arm{transform-box:view-box;transform-origin:0 0}")

    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VIEWBOX}">'
            f'<style>{"".join(css)}</style>{"".join(under)}{"".join(rider)}{overlay}</svg>\n')


def outputs(webpage):
    """Every loader file name with its SVG text: the plain one, then one per season (per year for New Year)."""
    yield "loader.svg", build()
    for season in SEASONS:
        if season == "new-year":
            for year in NEW_YEARS:
                yield f"loader-{season}-{year}.svg", build(season, webpage, year)
        else:
            yield f"loader-{season}.svg", build(season, webpage)


# Preview cards: (file, title, when it shows). New Year differs only in the year, so one stands for all five.
PREVIEW = [
    ("loader.svg", "Plain", "Every other day"),
    ("loader-christmas.svg", "Christmas", "Dec 1-25"),
    ("loader-christmas-eve.svg", "Christmas Eve", "Dec 24-25"),
    ("loader-idpd.svg", "Intl. Day of Persons with Disabilities", "Dec 3"),
    ("loader-new-year-2027.svg", "New Year", "Dec 26-Jan 2 (one file per year, 2027-2031)"),
    ("loader-lunar-new-year.svg", "Lunar New Year", "Varies by year"),
    ("loader-earth-day.svg", "Earth Day", "Apr 22"),
    ("loader-disability-pride.svg", "Disability Pride Month", "July"),
    ("loader-halloween.svg", "Halloween", "Oct 15-31"),
]


def preview(names):
    """A page of cards, one per loader, plus the shipped WebP drawn in the same frame for comparison."""
    webp = "../../Animation/RotatingWheel/v4/ProjectSidewalk_LoadingAnimation_WithArmMovement_Medium.webp"

    def card(img, title, when):
        return (f'<figure class="card"><div class="stage">{img}</div>'
                f'<figcaption><strong>{title}</strong><span>{when}</span></figcaption></figure>')

    plain = (card(f'<img class="webp" src="{webp}" alt="">', "Shipped WebP", "For comparison")
             + "".join(card(f'<img src="{f}" alt="">', t, w) for f, t, w in PREVIEW[:1]))
    seasons = "".join(card(f'<img src="{f}" alt="">', t, w) for f, t, w in PREVIEW[1:])
    # The SVGs use the hat overlays' padded box (1456 units); the WebP's 200px frame shows 1259.5 of them, from
    # (-9.8, -39), so at 231px the WebP sits 11px in and 33.5px down to line up with them.
    return f"""<!doctype html><html lang="en"><meta charset="utf-8"><title>Seasonal loaders (#6195)</title>
<style>
body{{font:14px/1.4 system-ui,sans-serif;color:#2d2a3f;background:#f4f3ef;margin:0;padding:32px}}
h1{{font-size:22px;margin:0 0 4px}}h2{{font-size:16px;margin:32px 0 12px}}p{{margin:0;color:#5c5a6a}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:16px}}
.card{{margin:0;background:#fff;border-radius:12px;padding:12px;box-shadow:0 1px 3px rgb(0 0 0 / 8%)}}
.stage{{width:231px;height:234px;margin:0 auto}}.stage img{{width:231px;height:231px;display:block}}
.stage img.webp{{width:200px;height:200px;margin:33.5px 0 0 11px}}
figcaption{{display:flex;flex-direction:column;margin-top:8px}}figcaption span{{color:#5c5a6a;font-size:13px}}
</style>
<h1>Loading animation, by season</h1>
<p>Issue #6195. Each loader is one SVG built from the After Effects export and its season's navbar art.</p>
<h2>Plain</h2><div class="grid">{plain}</div>
<h2>Seasons</h2><div class="grid">{seasons}</div>
</html>
"""


if __name__ == "__main__":
    webpage = sys.argv[1]
    OUT.mkdir(parents=True, exist_ok=True)
    names = []
    for name, svg in outputs(webpage):
        (OUT / name).write_text(svg)
        names.append(name)
        print(f"wrote {name} ({len(svg)} bytes)")
    (OUT / "preview.html").write_text(preview(names))
