"""Round 6 (#6185): Lunar New Year with the raised front arm taken verbatim from the flag mark.

The arm and pole come from Logos/Logo_Flag/Final_Mark_Full_RGB_FLAG_MONOCHROME_BLUEISH.svg (the flag cloth is
dropped). Both are mapped into the 1296-box logo by aligning the flag mark's head circle onto ours, so the arm keeps
the flag mark's proportions relative to the head. The lantern is the shipped one (gen4 `lantern-pole`), unchanged.

Usage: python3 gen6.py --write   (writes round6/, refuses to overwrite)
       python3 gen6.py --sheet   (writes round6/sheet.html for a visual check)
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / 'round6'
FLAG = HERE.parent.parent / 'Logos/Logo_Flag/Final_Mark_Full_RGB_FLAG_MONOCHROME_BLUEISH.svg'

# Reuse gen4's paths and helpers without running its writers.
_src = (HERE / 'gen4.py').read_text().split('\nwritten = []')[0]
g4 = {'__file__': str(HERE / 'gen4.py'), '__name__': 'gen4'}
exec(_src, g4)
NAVY, S1, S2, S3, BODY, HEADP, W1, W2 = (g4[k] for k in ('NAVY', 'S1', 'S2', 'S3', 'BODY', 'HEADP', 'W1', 'W2'))
REDGOLD, lantern, sway, VB, VB_PAD = g4['REDGOLD'], g4['lantern'], g4['sway'], g4['VB'], g4['VB_PAD']

flag_paths = re.findall(r'd="([^"]+)"', FLAG.read_text())
ARM_FLAG = next(d for d in flag_paths if d.startswith('M95.759,168.114'))   # filled arm, rounded fist end, no hand circle
# The flag mark hides the arm's slanted cut end inside a torso that sits further forward than ours, so carry both
# edges of the upper arm 12 flag units further back along their own direction to bury the cut in our torso.
ARM = ARM_FLAG + ' L76.70,144.41 L83.84,169.46 Z'

# Head circles: flag mark bbox (61.76, 91.39, 43.02 square) vs. ours (centre 949.36, 135.23; r 86.05).
FHX, FHY, FHR = 61.76 + 21.51, 91.39 + 21.51, 21.51
HX, HY, HR = 949.36, 135.23, 86.05
K = HR / FHR


def to_logo(x, y):
    """Maps a flag-mark point into logo coordinates."""
    return HX + ARM_SHIFT[0] + (x - FHX) * K, HY + ARM_SHIFT[1] + (y - FHY) * K


ARM_SHIFT = (-60, -10)   # logo units; moves the arm, pole and lantern so the arm's cut end sits inside our torso
FLAG_XF = f'translate({HX + ARM_SHIFT[0]} {HY + ARM_SHIFT[1]}) scale({K:.4f}) translate({-FHX} {-FHY})'
# The flag mark's pole: finial (r 4) at about (82.6, 3.8), foot at (151.9, 147.1), about 2.6 wide.
POLE_TOP_F, POLE_FOOT_F, POLE_W_F, FINIAL_R_F = (82.6, 3.8), (151.9, 147.1), 2.6, 4.0


def pole(top_f=POLE_TOP_F):
    """The flag mark's pole and finial, in flag units inside FLAG_XF."""
    (x0, y0), (x1, y1) = top_f, POLE_FOOT_F
    return (f'<path stroke="{NAVY}" stroke-width="{POLE_W_F}" stroke-linecap="round" d="M{x0},{y0} L{x1},{y1}"/>'
            f'<circle cx="{x0}" cy="{y0}" r="{FINIAL_R_F}" fill="{NAVY}"/>')


def shipped_lantern(px, py):
    """gen4's `lantern-pole` lantern and cord, byte for byte, moved so the cord hangs from (px, py)."""
    inner = sway(270, -60, f'<path stroke="{NAVY}" stroke-width="7" d="M270,-60 V10"/>' + lantern(270, 118, 1.8))
    return f'<g transform="translate({px - 270:.1f} {py + 60:.1f})">{inner}</g>'


def along(t):
    """A point t of the way from the pole's top (0) to its foot (1), in flag units."""
    (x0, y0), (x1, y1) = POLE_TOP_F, POLE_FOOT_F
    return x0 + (x1 - x0) * t, y0 + (y1 - y0) * t


def rider(extra_over=''):
    segs = ''.join(f'<path fill="{c}" d="{p}"/>' for p, c in zip((S1, S2, S3), REDGOLD))
    return (segs + f'<path fill="{NAVY}" d="{BODY}"/><path fill="{NAVY}" d="{HEADP}"/>'
            f'<g fill="{NAVY}"><path d="{W1}"/><path d="{W2}"/></g>' + extra_over)


def variant(top_t):
    """Raised flag arm holding the pole; the shipped lantern hangs from the pole's tip. top_t shortens the pole."""
    top_f = along(top_t)
    tip = to_logo(*top_f)
    # Pole, then lantern, then arm: the lantern hangs in front of the pole it is tied to, the fist grips over the pole.
    pole_g = f'<g transform="{FLAG_XF}" fill="{NAVY}">{pole(top_f)}</g>'
    arm = f'<g transform="{FLAG_XF}" fill="{NAVY}"><path d="{ARM}"/></g>'
    return rider(pole_g + shipped_lantern(*tip) + arm), tip


# The fist's centre in flag units (centre of the arm's rounded end), where a re-angled pole pivots.
GRIP_F = (137.9, 113.6)
FOOT_LEN = 36 * K      # how far the pole's butt shows below the fist, as in the flag mark
POLE_W = POLE_W_F * K


def bent_variant(angle=45, reach=300, tip=(360, -60)):
    """The flag arm with a re-angled, bent pole: it leaves the fist `angle` degrees above horizontal, leaning back
    over the rider, then curves (a quadratic, like the shipped pole) to `tip`, where the shipped lantern hangs.

    `reach` is how far along the starting direction the curve's control point sits; a longer reach makes the bend
    sharper and higher.
    """
    import math
    gx, gy = to_logo(*GRIP_F)
    ux, uy = -math.cos(math.radians(angle)), -math.sin(math.radians(angle))   # up and back
    cx, cy = gx + ux * reach, gy + uy * reach
    fx, fy = gx - ux * FOOT_LEN, gy - uy * FOOT_LEN
    tx, ty = tip
    pole_g = (f'<path stroke="{NAVY}" stroke-width="{POLE_W:.1f}" stroke-linecap="round" fill="none" '
              f'd="M{fx:.1f},{fy:.1f} L{gx:.1f},{gy:.1f} Q{cx:.1f},{cy:.1f} {tx},{ty}"/>'
              f'<circle cx="{tx}" cy="{ty}" r="{FINIAL_R_F * K:.1f}" fill="{NAVY}"/>')
    arm = f'<g transform="{FLAG_XF}" fill="{NAVY}"><path d="{ARM}"/></g>'
    return rider(pole_g + shipped_lantern(tx, ty) + arm), (tx, ty)


def bent_overlay(angle=45, reach=300, tip=(360, -60)):
    """Just the raised arm, bent pole and lantern of bent_variant, for laying over the animated loading icon, whose
    torso and head hold still while the back arm pushes the wheel."""
    full, _ = bent_variant(angle, reach, tip)
    return full[len(rider()):]


VARIANTS = {
    'lunar-flagarm-full': ('Flag arm, full-length pole', 0.0),
}

# Jon (2026-12-16): lean the pole back to about 45 degrees over the rider and bring back the shipped pole's bend.
BENT = {
    'lunar-flagarm-bent': ('Flag arm, 45° bent pole', (45, 300, (360, -60))),
    'lunar-flagarm-bent-high': ('Flag arm, 45° pole, higher arch', (45, 360, (330, -100))),
}


def standalone(inner, title):
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<!-- Project Sidewalk seasonal concept, round 6. Same coordinate '
            f'space as ProjectSidewalkLogo_NoText_WheelchairCircleCentered.svg (0 0 1296 1296); viewBox padded. -->\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-80 -420 1456 1620" role="img"><title>{title}</title>{inner}</svg>\n')


if __name__ == '__main__':
    built = {vid: (label, *variant(t)) for vid, (label, t) in VARIANTS.items()}
    built |= {vid: (label, *bent_variant(*args)) for vid, (label, args) in BENT.items()}
    for vid, (label, inner, tip) in built.items():
        print(f'{vid}: cord hangs from ({tip[0]:.0f}, {tip[1]:.0f})')
    if '--write' in sys.argv:
        OUT.mkdir(exist_ok=True)
        p = OUT / 'overlay-lunar-flagarm-bent.svg'
        if not p.exists() or '--force' in sys.argv:
            p.write_text(standalone(bent_overlay(*BENT['lunar-flagarm-bent'][1]),
                                    'Overlay only: raised arm, bent pole and lantern').replace('-80 -420 1456 1620', VB_PAD))
        for vid, (label, inner, _) in built.items():
            p = OUT / f'logo-{vid}.svg'
            assert not p.exists() or '--force' in sys.argv, p
            p.write_text(standalone(inner, f'Project Sidewalk logo, Lunar New Year: {label}'))
    if '--sheet' in sys.argv:
        OUT.mkdir(exist_ok=True)
        ref = (HERE.parent / 'round4/logo-lunar-lantern-pole.svg').read_text().split('?>', 1)[-1]
        cells = [f'<div class="c"><b>Shipped (round 4)</b><div style="width:300px">{ref}</div></div>']
        for vid, (label, inner, _) in built.items():
            cells.append(f'<div class="c"><b>{label}</b><svg viewBox="-80 -420 1456 1620" width="300">{inner}</svg>'
                         f'<div class="n"><svg viewBox="{VB}" width="28" height="28" style="overflow:visible">{inner}</svg></div></div>')
        (OUT / 'sheet.html').write_text('<html><body style="margin:0;background:#fff;font:14px sans-serif">'
                                        '<style>.c{display:inline-block;vertical-align:top;margin:8px;width:300px}'
                                        '.n{background:#eee;padding:12px 8px 4px;margin-top:4px}</style>' + ''.join(cells) + '</body></html>')
