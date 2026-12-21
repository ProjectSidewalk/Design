# Wild Finds patch

The badge for **Wild Finds**, Project Sidewalk's recurring social-media series of striking sidewalk problems that
our community has labeled and confirmed. Each post is numbered like a collectible card ("No. 001"), and the number
is on the patch.

<img src="wild-finds-patch-001.png" width="240" alt="Wild Finds No. 001 patch: the Project Sidewalk wheelchair rider in a sun hat, looking through a spyglass, on a round navy patch with a sand rim, a WILD FINDS banner and a No. 001 tab">

- The rider is the logo's own art (`Animation/RotatingWheel/v4/…WheelchairCircleCentered.svg`) with the flag mark's
  raised arm, a soft sun hat and a spyglass. **The rider faces right.** The hat is a boonie, deliberately not a pith
  helmet, because the series shows cities worldwide.
- Colors are the logo's: navy `#2D2A3F`, sand `#FAD68A` (hat band `#D9AE55`), and the green, sand and orange sidewalk
  segments.
- Type is Raleway ExtraBold, embedded in each SVG so it renders the same anywhere.
- The number is zero-padded to three digits. It must also go in the post text and the alt text, because at feed size
  the patch is decoration.

## Files

| Path | What |
|---|---|
| `wild-finds-patch-NNN.svg` / `.png` | The patch for find NNN (800 × 980; the tab hangs below the circle) |
| `src/make_patch.py` | The generator: `python3 WildFinds/src/make_patch.py 3` writes No. 003 |
| `src/fonts/Raleway-ExtraBold.woff2` | Raleway, SIL Open Font License 1.1 |
| `ideation/` | Round 6 riffs (`round6-patch*.png`, `round6-notes.md`) and the picked design on the first two cards |

This is the patch's source of truth. The social-media repo's card generator does not import it at render time:
its `cards/assets/make_wild_finds_patch.py` copies `patch_svg()`'s output (with the number left as a placeholder)
into that repo and records the commit here it came from, so its cards render from that repo alone. A change here
reaches cards only after that script is run again and the copy is committed there; commit the change here first,
since the script refuses a checkout with uncommitted changes to the patch's inputs. Earlier rounds (1–5: logos, card layouts, the safari theme) live in the
social-media repo's `series/review/`, which is not tracked.

## How the design was picked (December 2026)

- Rounds 1–3: a field patch with the rider and WILD FINDS on the arc; the spyglass won over binoculars and a tripod
  scope, and was then drawn 15% smaller (patch E).
- Round 4–5: a safari theme for the cards, without hunting or trophy imagery; card H0 (viewfinder brackets over the
  photo, facts band, headline, patch lower right) was approved.
- Round 6: the arc text came off so the rider could fill the circle; WILD FINDS moved to a banner and the number was
  played up as a collector's number. C1 (banner and hanging tab) won; C1b moved the rider left so the spyglass clears
  the rim.
- Round 6d: **C1f**, picked 2026-12-20, tucks the tab under the banner, which closes the gap and lets the number grow
  from 64 to 100 px.
