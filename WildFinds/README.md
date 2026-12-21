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
| `ideation/` | Every round's notes, generator and a contact sheet of its riffs (see "Ideation history" below); round 6's patches, notes and the picked design on the first two cards sit at its top level |

The social-media repo's card generator imports `src/make_patch.py` from a checkout of this repo, so a change here
changes every card rendered after it.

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

## Ideation history

Copied from the social-media repo's `series/review/wild-finds-*` folders. Each folder has `contact-sheet.jpg`, a
labelled thumbnail of every riff, and the script that drew the round (the badge round was drawn by hand); each has
its `notes.md` except round 6, whose notes are `round6-notes.md` at the top of `ideation/`. The full-size renders, HTML review
boards and fonts are archived on the lab's file server (path in the private social-media repo's `series/README.md`)
to keep large binaries out of this repo. The scripts are kept for reference: they import each other by their social-media
folder names (`wild-finds-round2`, …) and that repo's `cards/` code by relative path, so they run only from there.

| Folder | What it explored |
|---|---|
| `ideation/badge/` | Round 1: six badge riffs on one card (hat, binoculars, spyglass, tab placement); the boonie sun hat won |
| `ideation/round2/` | Five series logos and five whole-card treatments; the field patch (logo 1) went forward |
| `ideation/round3/` | Field patch riffs A–E with the logo's real ground segments; spyglass patch E, later drawn smaller (E2) |
| `ideation/round4a/` | Safari card concepts A1–A5 (polaroid, viewfinder, field guide…) |
| `ideation/round4b/` | Safari card concepts B1–B5 (trail cam and others) |
| `ideation/round5/` | H0, the viewfinder/trail-cam hybrid, and riffs H1–H8, then H0b and H2b with the plain patch; H0 approved |
| `ideation/round6/` | Round 6 cards (C1–C6 and C1b–C1h on H0) on eight finds, with `finds.json` and its fetch script |
