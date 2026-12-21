# Wild Finds cards, round 5 (2026-12-18)

H0 is the hybrid of A2 (viewfinder, round 4a) and B1 (trail cam, round 4b) that Jon approved; H1 to H8 are riffs
that each change one or two things. `make_round5.py` draws all of them on round 2's `photo()`, round 3's Patch E
and round 4a's brackets (`python3 series/review/wild-finds-round5/make_round5.py`). `cardHN.png` is
`west-chester-pa:24958`; `cardHN-seattle.png` is the same design on `seattle-wa:984`. Nothing is wired into
`cards/make_card.py`.

Held constant: the marker is on the label's recorded click point, the callout chip is `photo()`'s, unchanged, and
every card carries place, severity, "Confirmed by a reviewer", photo date, link and image credit. The severity
meter fills only level 3 (the logo's orange); levels 1 and 2 are outlines. Barlow Condensed is used for readouts
only. The find numbers are placeholders.

**H0, the hybrid.** A2's navy top bar (white logo at 80 px, 25% up from 64; WILD FINDS), full-bleed photo with
white frame brackets and yellow focus brackets on the marker, and the bar meter; B1's yellow data band, large white
headline, large Patch E and darker footer strip with the link and the image credit. Against A2: "REC" is "AF-LOCK"
with a green focus square, the "FIND No." box is gone, the credit is in the footer, and no label is under 19 px.
Against B1: no "SPOTTED!" tape, no "CAM 01". Risk: "AF-LOCK" is camera jargon some readers will not know; the band
labels (LOCATION, STATUS, PHOTO) are words the alt text has to carry.

**H1, tighter crop.** The photo grows from 580 to 700 px tall; the top bar, band and footer slim down, the band
is one condensed readout line, the headline is one line and the patch drops to 168 px, with "A PROJECT SIDEWALK
WILD FIND" under the headline. Risk: the band is the tightest fit of the set (Seattle's line leaves about 45 px
each side, so a longer place name will not fit), the patch is the smallest, and a longer headline will not stay on
one line.

**H2, patch over the seam.** The patch (272 px) sits across the photo/band seam at the right, tying the photo to
the facts; the band keeps place, severity and date, and "Confirmed by a reviewer" moves under the headline with
B1's green check. Risk: the patch covers the photo's lower right corner (and replaces that frame bracket), so a
find whose problem sits there would be hidden; the right half of the headline area is empty.

**H3, navy band.** The data band is navy between two yellow rules, with yellow labels and white values; yellow is
only an accent. Risk: the calmest of the set and the closest to A2, so it gives up the band of color that made B1
stand out in a feed; the unfilled meter bars are faint on navy.

**H4, zoom inset.** A round loupe in the photo's lower left shows the same image file at 1.8x, centered on the
marker's point and without the marker, joined to the focus box by a dotted line. Nothing is redrawn. Risk: the
inset shows whatever is under the marker, which on West Chester is a plain car door, so it can add little; the
source crop is already enlarged, so the inset is soft; it covers the photo's lower left.

**H5, cream lower half.** The headline and patch sit on cream with navy type; the top bar, yellow band and navy
footer are as H0. Risk: navy no longer carries the lower half, so it breaks from the navy family of the other
series; yellow band on cream has less contrast between blocks than yellow on navy.

**H6, headline first.** The logo line, the headline and the patch sit above the photo; the photo (672 px, the
second largest) runs down to the band and footer, so the card ends on the facts. Risk: the header is dense (logo,
WILD FINDS, headline and patch in 250 px) and the logo is the smallest of the set (66 px); the headline is 76 px
against H0's 90.

**H7, viewfinder edge.** The photo carries only brackets; a dark camera status strip under it holds AF-LOCK, an
exposure scale (-2 to +2, pointer at 0) and "FRAME 00N", above the yellow band. Risk: the exposure scale is
decoration with no meaning and the frame count repeats the patch's number; the strip costs the photo 32 px and
adds a third horizontal band.

**H8, one-piece masthead.** The logo (104 px) and WILD FINDS (Raleway, 66 px, yellow) are one centered lockup in a
140 px top bar with a yellow rule under it. Risk: the loudest branding of the set, at the cost of 28 px of photo;
WILD FINDS appears large twice (masthead and patch); the lockup is a new arrangement of the logo, which the brand
guide's logo rules may not allow.

Not checked: the pipeline's fit measurements were not run (both finds were checked by eye), place names longer
than "Seattle, Washington" and three-line headlines are untested, and no alt text is written.

**H0b, H2b (2026-12-19).** Jon liked H0 and H2 best and asked to go back to the patch without the number, with the
rider larger in the circle. `plain_patch()` drops Patch E's ribbon and draws the rider 505 px wide in the 800 design
(Patch E: 387), at `RIDER = (156, 250, 505)`; `patch-plain.png` is it at full size. The find number is no longer on
the card anywhere. Links: West Chester has no `projectsidewalk.org` name (no DNS record, checked 12-19), so its card
keeps the cs.washington.edu host; Seattle's already uses `sea.projectsidewalk.org`.
