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

Usage:
    python3 Seasonal/src/gen_loader.py            # writes Seasonal/loader/loader.svg
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "Animation/RotatingWheel/v4/loader.json"
OUT = ROOT / "Seasonal/loader"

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


def build():
    """Build the plain loader SVG from the Lottie export and return its text."""
    data = json.loads(SRC.read_text())
    layers = {l["nm"].replace(" Outlines", ""): l for l in data["layers"]}
    css, body = [], []

    def transform(layer):
        ks = layer["ks"]
        ax, ay = static_value(ks["a"])[:2]
        px, py = static_value(ks["p"])[:2]
        return ax, ay, px, py

    # Static body parts.
    for name in ["Legs", "Body Core", "Head"]:
        l = layers[name]
        ax, ay, px, py = transform(l)
        for d, fill in layer_paths(l):
            body.append(f'<path transform="translate({fmt(px - ax)} {fmt(py - ay)})" fill="{fill}" d="{d}"/>')

    # Wheel: rotates about its anchor; 360 degrees per 60 frames, so 180 per cycle (the wheel is half-turn symmetric).
    l = layers["Wheel"]
    ax, ay, px, py = transform(l)
    full = l["ks"]["r"]["k"][-1]["s"][0] - l["ks"]["r"]["k"][0]["s"][0]
    per_cycle = full * CYCLE_FRAMES / l["ks"]["r"]["k"][-1]["t"]
    wheel = "".join(f'<path fill="{f}" d="{d}"/>' for d, f in layer_paths(l, cut_hub=True))
    body.append(f'<g class="wheel"><g transform="translate({fmt(-ax)} {fmt(-ay)})">{wheel}</g></g>')
    at = f"translate({fmt(px)}px,{fmt(py)}px) rotate"
    css.append(f".wheel{{transform:{at}(0deg);animation:wheel {CYCLE_S}s linear infinite}}"
               f"@keyframes wheel{{to{{transform:{at}({fmt(per_cycle)}deg)}}}}")

    # Arm: position and rotation keyframes about its anchor (AE's default linear handles).
    l = layers["Arm"]
    ks = l["ks"]
    ax, ay = static_value(ks["a"])[:2]
    pos, rot = keyframes(ks["p"]), keyframes(ks["r"])
    assert [t for t, _ in pos] == [t for t, _ in rot], "arm keys must share frames"
    steps = "".join(f"{pct(t)}{{transform:translate({fmt(p[0])}px,{fmt(p[1])}px) rotate({fmt(r[0])}deg)}}"
                    for (t, p), (_, r) in zip(pos, rot))
    arm = "".join(f'<path fill="{f}" d="{d}"/>' for d, f in layer_paths(l))
    body.append(f'<g class="arm"><g transform="translate({fmt(-ax)} {fmt(-ay)})">{arm}</g></g>')
    p0, r0 = pos[0][1], rot[0][1][0]
    css.append(f".arm{{transform:translate({fmt(p0[0])}px,{fmt(p0[1])}px) rotate({fmt(r0)}deg);"
               f"animation:arm {CYCLE_S}s linear infinite}}@keyframes arm{{{steps}}}")

    # Sidewalk panels: opacity keyframes within the first cycle; each is hidden from the reset to the loop's end.
    for name, cls in [("Red Sidewalk Panel", "p1"), ("Yellow Sidewalk Panel", "p2"), ("Green Sidewalk Panel", "p3")]:
        l = layers[name]
        ax, ay, px, py = transform(l)
        kf = keyframes(l["ks"]["o"])
        steps = [(0, 0)] if kf[0][0] > 0 else []
        steps += [(t, v[0] / 100) for t, v in kf]
        steps.append((CYCLE_FRAMES, 0))
        rule = "".join(f"{pct(t)}{{opacity:{fmt(v)}}}" for t, v in steps)
        for d, fill in layer_paths(l):
            body.append(f'<path class="{cls}" transform="translate({fmt(px - ax)} {fmt(py - ay)})" '
                        f'fill="{fill}" d="{d}"/>')
        css.append(f".{cls}{{opacity:0;animation:{cls} {CYCLE_S}s linear infinite}}@keyframes {cls}{{{rule}}}")

    # Under reduced motion the loader is the static logo: all panels shown, wheel and arm at rest.
    css.append("@media (prefers-reduced-motion:reduce){.wheel,.arm,.p1,.p2,.p3{animation:none}"
               ".p1,.p2,.p3{opacity:1}}")
    css.append(".wheel{transform-box:view-box;transform-origin:0 0}.arm{transform-box:view-box;transform-origin:0 0}")

    w, h = data["w"], data["h"]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">'
            f'<style>{"".join(css)}</style>{"".join(body)}</svg>\n')


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    svg = build()
    (OUT / "loader.svg").write_text(svg)
    print(f"wrote {OUT / 'loader.svg'} ({len(svg)} bytes)")
