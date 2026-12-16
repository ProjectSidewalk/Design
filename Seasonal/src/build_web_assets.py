"""Builds the seasonal logo assets that SidewalkWebpage serves (issue ProjectSidewalk/SidewalkWebpage#6185).

Reads the locked round-4 art in ../round4/ (round 6 for Lunar New Year) and writes to <webpage>/public/images/seasonal/:
  navbar-<season>.svg     the horizontal logo (icon + wordmark) with the seasonal icon, navbar-size hats; one file
                          for New Year, whose small hat is too small to carry the year (issue #6200)
  loader-<season>.svg     the animated loading icon dressed for the season (gen_loader.py, issue #6195); one file per
                          year for New Year, loader-new-year-<year>.svg, whose hat carries the year
and the plain loading icon to <webpage>/public/images/loader.svg.

Every navbar file shares one viewBox (the horizontal logo's, padded by PAD), so one CSS rule sizes them all and the
wordmark lands exactly where the plain PNG's does. A file this script stops writing is not deleted: remove it from the
webpage by hand (its SeasonalThemeSpec fails until you do).

Usage: python3 build_web_assets.py <path to SidewalkWebpage checkout>
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).parent
ROUND4 = HERE.parent / 'round4'
HORIZONTAL = HERE.parents[1] / 'Logos/Logo_Horizontal/v2/PS_Logo_Horizontal.svg'

# The horizontal logo's icon is the 1296-unit logo scaled and shifted; derived by matching the head circle
# (centre 949.36,135.23 r 86.05 in 1296 space; centre 150.9,16.0 r 16.0 in the horizontal file).
SCALE = 16.0 / 86.05
TX, TY = 150.9 - 949.36 * SCALE, 16.0 - 135.23 * SCALE
ICON_PATHS = range(15, 21)  # paths 15-20 of the horizontal file are the icon; 0-14 are the wordmark
W, H = 797.318, 207.581
# The navbar is 38px tall, border included, around a 28px logo (40px in the landing page's 50px bar, which the page CSS
# nudges down 2px), so a hat has 4.5px above the logo before it leaves the header, which on prod sits at the very top
# of the window. 37 units is 5px at 28px, but HAT_LIMIT keeps the painted hats to about 32 units (4.3px).
# The left and bottom pads are for the Christmas Eve sleigh runner, which reaches about 18 units left of the logo (its
# round cap, 1.9 past the old 16-unit pad) and 9.4 below it (issue #6200); the Disability Pride fan dips 1.3 below.
# Bottom 12 rather than 10 keeps the runner clear of the edge's anti-aliasing at navbar size. The webpage's main.css
# margins mirror these numbers, and its seasonal-logo e2e spec fails if any navbar file paints outside its viewBox.
PAD = dict(top=37, left=20, right=0, bottom=12)
HEAD_CX, HEAD_CY = 949.36, 135.23  # head centre in the 1296-unit icon
HEAD_TOP_H = 0.0  # head top in horizontal-logo units
# Highest point of each navbar-size hat in horizontal-logo units, measured with getBBox on the unscaled art.
HAT_TOP = {'logo-christmas-santa-classic-small.svg': -57.5, 'logo-christmas-sleigh-fan-small.svg': -57.5,
           'logo-idpd-purple-santa-small.svg': -57.5, 'logo-newyear-party-gold-27-small.svg': -74.9,
           'logo-halloween-witch-patched-buckle-orange-small.svg': -103.9}
HAT_LIMIT = -36.0  # getBBox hat top after fitting; the painted top lands near -32, inside the 4.5px the bar has

# season id -> navbar source art (small-size where it exists), loader hat overlay or None.
# The loader overlay is drawn into the season's loader by gen_loader.py.
SEASONS = {
  'christmas': ('logo-christmas-santa-classic-small.svg', 'overlay-hat-santa-classic.svg'),
  'christmas-eve': ('logo-christmas-sleigh-fan-small.svg', 'overlay-hat-santa-classic.svg'),
  'idpd': ('logo-idpd-purple-santa-small.svg', 'overlay-hat-santa-classic.svg'),
  'new-year': ('logo-newyear-party-gold-27-small.svg', 'overlay-hat-party-year.svg'),
  # Jon's pick (2026-12-16): the flag mark's raised arm holding a 45-degree bent pole, the shipped lantern on it.
  'lunar-new-year': ('../round6/logo-lunar-flagarm-bent.svg', '../round6/overlay-lunar-flagarm-bent.svg'),
  'earth-day': ('logo-earthday-sprout-bloom.svg', None),
  'disability-pride': ('logo-disability-pride.svg', None),
  'halloween': ('logo-halloween-witch-patched-buckle-orange-small.svg', 'overlay-hat-witch-pb-orange.svg'),
}
NEW_YEARS = range(2027, 2032)  # the loader's party hat carries the year; one loader per year

# Same motion as the concept board; in its own <style> because the file is shown as an <img>.
SWAY_CSS = ('<style>@keyframes sway{0%,100%{transform:rotate(-2deg)}50%{transform:rotate(8deg)}}'
            '@keyframes sway2{0%,100%{transform:rotate(-4deg)}50%{transform:rotate(7deg)}}'
            '.sway{transform-origin:0 0;animation:sway 2.4s ease-in-out infinite}'
            '.sway2{transform-origin:0 0;animation:sway2 2.4s ease-in-out infinite;animation-delay:.3s}'
            '@media (prefers-reduced-motion:reduce){.sway,.sway2{animation:none}}</style>')


def inner(svg_text):
  """The drawing inside an <svg> root, without its <title>."""
  body = re.search(r'<svg[^>]*>(.*)</svg>', svg_text, re.S).group(1)
  return re.sub(r'<title>.*?</title>', '', body, flags=re.S).strip()


def with_year(svg_text, year):
  """The art with the party hat's '27 replaced by the given year's last two digits; used by gen_loader.py."""
  return svg_text.replace('’27', f'’{year % 100:02d}')


def fit_hat(art, art_file):
  """Scales the hat about the head centre so its top stays inside PAD; the head is a plain disc, so a hat that sits
  a little lower on it still reads as worn."""
  top = HAT_TOP.get(art_file)
  if top is None or top >= HAT_LIMIT:
    return art
  head_cy_h = TY + HEAD_CY * SCALE
  k = (head_cy_h - HAT_LIMIT) / (head_cy_h - top)
  pivot = f'translate({HEAD_CX} {HEAD_CY}) scale({k:.4f}) translate({-HEAD_CX} {-HEAD_CY})'
  return art.replace('<g class="hat">', f'<g class="hat" transform="{pivot}">', 1)


# Navbar files whose art sways (its `sway` groups pivot where the decoration hangs). Jon (2026-12-16): the lantern
# swings from its pole. Off under prefers-reduced-motion, via SWAY_CSS.
ANIMATED_NAVBAR = {'lunar-new-year'}


def navbar(art, wordmark, animated=False):
  vb = f'{-PAD["left"]} {-PAD["top"]} {W + PAD["left"] + PAD["right"]:.3f} {H + PAD["top"] + PAD["bottom"]:.3f}'
  return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{SWAY_CSS if animated else ""}{wordmark}'
          f'<g transform="translate({TX:.3f} {TY:.3f}) scale({SCALE:.6f})">{inner(art)}</g></svg>\n')


def loader_hat(overlay):
  # Keeps the source's padded viewBox, which gen_loader.py gives every loader.
  vb = re.search(r'viewBox="([^"]+)"', overlay).group(1)
  return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{SWAY_CSS}{inner(overlay)}</svg>\n'


def main(webpage):
  out = pathlib.Path(webpage) / 'public/images/seasonal'
  out.mkdir(parents=True, exist_ok=True)
  horiz = HORIZONTAL.read_text()
  paths = re.findall(r'<path[^>]*/>', horiz)
  assert len(paths) == 21, len(paths)
  wordmark = ''.join(p for i, p in enumerate(paths) if i not in ICON_PATHS)
  written = []
  for season, (art_file, _) in SEASONS.items():
    # The navbar-size party hat has no digits, so one New Year file serves every year (issue #6200).
    art = fit_hat((ROUND4 / art_file).read_text(), art_file)
    written.append(f'navbar-{season}.svg')
    (out / written[-1]).write_text(navbar(art, wordmark, season in ANIMATED_NAVBAR))
  import gen_loader  # imports this module, so not at the top
  for name, svg in gen_loader.outputs():
    if name == 'loader.svg':
      (out.parent / name).write_text(svg)
      written.append(f'../{name}')
    else:
      (out / name).write_text(svg)
      written.append(name)
  print('\n'.join(written))


if __name__ == '__main__':
  main(sys.argv[1])
