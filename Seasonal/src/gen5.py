"""Round 5 of the seasonal concept board: Lunar New Year riffs where the rider's raised FRONT arm carries the lantern.

The pose follows Badges/Ideation/Assets/project_sidewalk_flag.png: the everyday arm still reaches back to the wheel,
and a second, front arm rises on the rider's right-facing side, to the RIGHT of the head, with a fist around a pole.

Writes standalone SVGs to ../round5/ (never touches earlier rounds) and a contact sheet for checking by eye.
Usage: python3 gen5.py [--write [--force]] [--sheet out.html] [--page out.html]

ORIENTATION: the rider faces RIGHT (feet right, big wheel behind on the left). The head is a circle of radius 86
at (949, 135); the front shoulder is near (965, 315). Anything "in front" is toward +x, "behind" is toward -x.

HEADROOM: the navbar gives the 28 px logo about 4.5 px above its box, which is 208 logo units, so nothing here
rises above y = -200. To the right the wordmark starts 9 px (416 units) away.
"""
import json, re, sys, pathlib

SRC = pathlib.Path('/Users/jonfroehlich/Git/SidewalkDesign/Animation/RotatingWheel/v4/ProjectSidewalkLogo_NoText_WheelchairCircleCentered.svg')
OUT = pathlib.Path('/Users/jonfroehlich/Git/SidewalkDesign/Seasonal/round5')
HERE = pathlib.Path(__file__).parent
VB_PAD = '-80 -250 1456 1456'   # standalone files: padded so decorations are not clipped
VB = '0 0 1296 1296'            # on the page: the logo's own box, decorations overflow it
NAVY = '#2d2a3f'
REDGOLD = ['#c8312b', '#f2b632', '#9e1f23']   # same sidewalk palette as round 4
LRED, LRED_D, LGOLD = '#d7352b', '#a81f22', '#f2b632'
SHOULDER = (965, 315)

txt = SRC.read_text().split('id="Old"')[0]
ds = re.findall(r'<path[^>]*?\sd="([^"]+)"', txt)
assert len(ds) == 7, len(ds)
S1, S2, S3, BODY, HEADP, W1, W2 = ds


def sway(px, py, inner, cls='sway'):
    """Wraps `inner` so CSS can rotate it about (px, py) without relying on transform-origin."""
    return f'<g transform="translate({px} {py})"><g class="{cls}"><g transform="translate({-px} {-py})">{inner}</g></g></g>'


def lantern(cx, cy, s=1.0, tassel=True, ribs=True):
    """Round red paper lantern centred on (cx, cy), as in round 4; its top cap is at cy - 64*s."""
    f = lambda v: f'{v * s:.1f}'
    return (f'<g transform="translate({cx} {cy})">'
            f'<ellipse rx="{f(58)}" ry="{f(54)}" fill="{LRED}"/>'
            + (f'<ellipse rx="{f(30)}" ry="{f(54)}" fill="none" stroke="{LRED_D}" stroke-width="{f(5)}"/><path stroke="{LRED_D}" stroke-width="{f(5)}" d="M0,{f(-54)} V{f(54)}"/>' if ribs else '')
            + f'<rect x="{f(-26)}" y="{f(-64)}" width="{f(52)}" height="{f(14)}" rx="{f(4)}" fill="{LGOLD}"/>'
            f'<rect x="{f(-26)}" y="{f(50)}" width="{f(52)}" height="{f(14)}" rx="{f(4)}" fill="{LGOLD}"/>'
            + (f'<path stroke="{LGOLD}" stroke-width="{f(8)}" stroke-linecap="round" d="M0,{f(66)} V{f(104)} M{f(-12)},{f(70)} V{f(96)} M{f(12)},{f(70)} V{f(96)}"/>' if tassel else '')
            + '</g>')


def hang(x, y, cord, s, cw=7, cls='sway', **kw):
    """A lantern on a cord of length `cord` from (x, y), swaying about that point."""
    return sway(x, y, f'<path stroke="{NAVY}" stroke-width="{cw}" d="M{x},{y} V{y + cord}"/>' + lantern(x, round(y + cord + 64 * s), s, **kw), cls)


def arm(elbow, hand, w=80, fist=48):
    """The raised front arm: shoulder, elbow, hand as one round-jointed navy stroke, with a fist at the hand."""
    (sx, sy), (ex, ey), (hx, hy) = SHOULDER, elbow, hand
    return (f'<path fill="none" stroke="{NAVY}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="M{sx},{sy} L{ex},{ey} L{hx},{hy}"/>'
            f'<circle cx="{hx}" cy="{hy}" r="{fist}" fill="{NAVY}"/>')


def pole(d, w):
    return f'<path fill="none" stroke="{NAVY}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}"/>'


# ---------------------------------------------------------------- the riffs
# Each returns the overlay drawn over the everyday logo. `small` is the navbar version: a heavier pole and cord,
# a bigger lantern and no fine detail, for renderings under about 48 px.
def flag_pose(small):
    """The flag badge's stance: the pole leans back over the head and the lantern hangs where the flag flew."""
    pw, s = (26, 1.75) if small else (15, 1.6)
    return (pole('M1146,130 L800,-190', pw) + arm((1128, 232), (1118, 104))
            + hang(800, -190, 12 if small else 20, s, 12 if small else 7, ribs=not small, tassel=not small))


def lead(small):
    """A short stick held out ahead, lantern dangling in front of the rider and lighting the way."""
    pw, s = (26, 1.35) if small else (15, 1.1)
    return (pole('M1132,166 L1284,-130', pw) + arm((1096, 262), (1160, 118))
            + hang(1284, -130, 12 if small else 26, s, 12 if small else 7, ribs=not small, tassel=not small))


def aloft(small):
    """Arm thrust up, the lantern held high on a short handle like a torch, with gold rays of light."""
    s = 1.5 if small else 1.3
    hx, hy, top = 1128, 46, -14
    cy = round(top - 62 * s)
    rays = ''.join(f'<path stroke="{LGOLD}" stroke-width="{22 if small else 13}" stroke-linecap="round" d="M{hx},{cy} m{dx * r0:.0f},{dy * r0:.0f} l{dx * rl:.0f},{dy * rl:.0f}"/>'
                   for dx, dy in ((-1, 0), (-.82, -.57), (.82, -.57), (1, 0), (-.87, .5), (.87, .5))
                   for r0, rl in [((122, 44) if small else (106, 46))])
    return pole(f'M{hx},{hy} V{top}', 30 if small else 20) + arm((1112, 250), (hx, hy)) + rays + lantern(hx, cy, s, tassel=False, ribs=not small)


def standard(small):
    """An upright standard: a red and gold pennant streaming back over the head, the lantern hung out in front."""
    pw = 26 if small else 15
    px, top = 1112, -176
    pennant = (f'<path fill="{REDGOLD[0]}" d="M{px},{top + 8} L{px - 250},{top + 62} L{px},{top + 118} Z"/>'
               + ('' if small else f'<path fill="none" stroke="{LGOLD}" stroke-width="12" stroke-linejoin="round" d="M{px - 8},{top + 26} L{px - 176},{top + 62} L{px - 8},{top + 100}"/>'))
    return (pole(f'M{px},176 V{top} M{px},{top + 14} H{px + 130}', pw) + sway(px, top + 62, pennant, 'sway2') + arm((1126, 236), (px, 108))
            + hang(px + 130, top + 14, 10 if small else 22, 1.3 if small else 1.1, 12 if small else 7, ribs=not small, tassel=not small))


def crossbar(small):
    """A raised pole with a crossbar and a lantern at each end, one over the head and one out in front."""
    pw, s = (24, 1.0) if small else (15, .82)
    px, top = 1112, -170
    return (pole(f'M{px},176 V{top} M{px - 150},{top} H{px + 150}', pw) + arm((1126, 236), (px, 108))
            + hang(px - 150, top, 10 if small else 24, s, 11 if small else 7, ribs=not small, tassel=not small)
            + hang(px + 150, top, 10 if small else 24, s, 11 if small else 7, 'sway2', ribs=not small, tassel=not small))


def in_hand(small):
    """No pole at all: the fist is raised forward and the lantern swings from it on a cord."""
    s = 1.5 if small else 1.25
    return arm((1095, 245), (1220, 70)) + hang(1220, 95, 30 if small else 40, s, 12 if small else 7, ribs=not small, tassel=not small)


RIFFS = {   # id: (file stem, name, builder, alt text)
    'flag': ('flag-pose', 'Flag pose', flag_pose, 'the rider’s front arm raised, holding a pole that leans back over the head with a red lantern hanging from its tip'),
    'lead': ('lead-the-way', 'Lighting the way', lead, 'the rider’s front arm raised, holding a short stick with a red lantern dangling out in front'),
    'aloft': ('held-aloft', 'Held aloft', aloft, 'the rider’s front arm thrust up, holding a glowing red lantern overhead'),
    'standard': ('standard-pennant', 'Standard with pennant', standard, 'the rider’s front arm raised, holding an upright pole with a red and gold pennant and a red lantern'),
    'crossbar': ('crossbar-pair', 'Crossbar pair', crossbar, 'the rider’s front arm raised, holding a pole with a crossbar and two red lanterns'),
    'hand': ('lantern-in-hand', 'Lantern in hand', in_hand, 'the rider’s front arm raised, a red lantern swinging from the fist'),
}
R4_POLE = (f'<g><path stroke="{NAVY}" stroke-width="13" stroke-linecap="round" fill="none" d="M548,276 Q440,60 270,-60"/>'
           + sway(270, -60, f'<path stroke="{NAVY}" stroke-width="7" d="M270,-60 V10"/>' + lantern(270, 118, 1.8)) + '</g>')


def compose(overlay, inline=True):
    """The everyday logo on the red and gold sidewalk with `overlay` on top. `inline` writes full paths; otherwise <use> refs."""
    if inline:
        base = (''.join(f'<path fill="{c}" d="{p}"/>' for p, c in zip((S1, S2, S3), REDGOLD))
                + f'<path fill="{NAVY}" d="{BODY}"/><path fill="{NAVY}" d="{HEADP}"/><g fill="{NAVY}"><path d="{W1}"/><path d="{W2}"/></g>')
    else:
        base = (''.join(f'<use href="#ps-s{i + 1}" fill="{c}"/>' for i, c in enumerate(REDGOLD))
                + f'<g fill="{NAVY}"><use href="#ps-body"/><use href="#ps-head"/><use href="#ps-w1"/><use href="#ps-w2"/></g>')
    return base + f'<g>{overlay}</g>'


def standalone(inner, title):
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<!-- Project Sidewalk seasonal concept, round 5 (ideation, not final art). '
            f'Same coordinate space as ProjectSidewalkLogo_NoText_WheelchairCircleCentered.svg (0 0 1296 1296); the viewBox here is '
            f'padded so decorations are not clipped. In the site, keep the 0 0 1296 1296 box and let the decoration overflow. -->\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VB_PAD}" role="img"><title>{title}</title>{inner}</svg>\n')


A = 'Project Sidewalk logo with red and gold sidewalk segments and '
written = []
if '--write' in sys.argv:
    OUT.mkdir(exist_ok=True)
    def w(name, inner, title):
        p = OUT / f'{name}.svg'
        assert not p.exists() or '--force' in sys.argv, p
        p.write_text(standalone(inner, title)); written.append(str(p))
    for stem, name, fn, alt in RIFFS.values():
        w(f'logo-lunar-{stem}', compose(fn(False)), A + alt)
        w(f'logo-lunar-{stem}-small', compose(fn(True)), A + alt + ' (small-size variant for under 48 px)')
        w(f'overlay-lunar-{stem}', fn(False), f'Overlay only: {name}, the raised front arm and what it carries')

defs = ''.join(f'<path id="{i}" d="{d}"/>' for i, d in
               (('ps-s1', S1), ('ps-s2', S2), ('ps-s3', S3), ('ps-body', BODY), ('ps-head', HEADP), ('ps-w1', W1), ('ps-w2', W2)))
data = {'r4': dict(name='Lantern on a pole (round 4, ships today)', svg=compose(R4_POLE, False), small=None)}
data.update({k: dict(name=name, svg=compose(fn(False), False), small=compose(fn(True), False)) for k, (stem, name, fn, alt) in RIFFS.items()})

if '--sheet' in sys.argv:   # debug contact sheet: each riff large, its small version large, and both at 28 px
    big = lambda s, px: f'<svg viewBox="{VB}" width="{px}" height="{px}" style="overflow:visible">{s}</svg>'
    cells = [f'<div class="c"><b>{k}</b><div class="r">{big(d["svg"], 200)}{big(d["small"] or d["svg"], 200)}</div>'
             f'<div class="r n">{big(d["svg"], 28)}{big(d["small"] or d["svg"], 28)}{big(d["svg"], 56)}{big(d["small"] or d["svg"], 56)}</div></div>' for k, d in data.items()]
    pathlib.Path(sys.argv[sys.argv.index('--sheet') + 1]).write_text(
        '<!doctype html><meta charset="utf-8"><style>body{margin:8px;font:12px sans-serif;display:grid;grid-template-columns:repeat(2,1fr);gap:6px}'
        '.c{border:1px solid #ccc;padding:60px 8px 6px;position:relative}.c b{position:absolute;top:4px;left:6px}.r{display:flex;gap:40px;align-items:flex-end}.n{margin-top:30px;gap:40px}</style>'
        f'<svg width="0" height="0" style="position:absolute"><defs>{defs}</defs></svg>' + ''.join(cells))

if '--page' in sys.argv:    # the review page, built from template5.html
    html = (HERE / 'template5.html').read_text()
    html = html.replace('__DEFS__', defs).replace('__VB__', VB).replace('__DATA__', json.dumps(data, ensure_ascii=False))
    pathlib.Path(sys.argv[sys.argv.index('--page') + 1]).write_text(html)
print(*written, sep='\n')
