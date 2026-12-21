# Wild Finds branding, round 2 (2026-12-18)

Five series logos and five whole-card treatments, to compare side by side. Nothing here is wired into
`cards/make_card.py`; `make_round2.py` in this folder draws everything and re-renders it
(`python3 series/review/wild-finds-round2/make_round2.py`). The baseline to compare against is the shipped card,
`posts/2026-12-21-west-chester-pa-24958/card.png`, and the round 1 riffs in `../wild-finds-badge/`.

Held constant in all of it:

- The rider is the logo's own art and faces right. Binoculars, magnifier, notebook and flag pole are ahead of the
  rider; the hat cord and the flag cloth trail behind.
- The hat is the shipped soft sun hat (a boonie), never a pith helmet. No safari or jungle imagery.
- Navy carries every design. The only other colors are the logo's own sand, yellow, green and orange (brand guide),
  a paper cream, and the app's severity 3 color in the rating. No label type's color is used outside the marker.
- On the cards the marker is on the label's recorded click point, the callout chip and its severity scale are the
  shipped ones, the logo is 96 px tall, and every fact of the shipped card is kept.

"FIND No. 1" (No. 2 on the Seattle renders) is a placeholder to show where a series number would go. The real
numbering would have to count the Wild Finds already posted.

## Logos

`logo-N.png` is 800 px; `logo-N@feed.png` is the same mark 120 px wide.

**Logo 1, field patch.** A round embroidered patch: a sand merrowed edge and stitching, "WILD FINDS" on the top
arc, the rider in the sun hat with binoculars, and the logo's three sidewalk colors as the ground. Strengths: it
is the Project Sidewalk logo dressed up, so it is the most familiar of the five; the rider is large; a circle sits
well on any photo and as a profile-style mark elsewhere. Risks: the arc text is the smallest lettering of the five
at feed size (still readable at 120 px), and the three ground colors sit near the Signal, Crosswalk and Surface
Problem label colors, though they are the logo's own.

**Logo 2, sighting tag.** A paper hang tag on twine with a navy top, the rider holding up a magnifying glass, and
a find number printed on it. Strengths: the tag carries the series number by itself, and a magnifier says "look
closely" without binoculars. Risks: a tall tilted shape covers more photo height than a round or a tab; the paper
cream is a new color for the cards; the rider is navy on cream, so it is the reverse of the footer logo on a navy
card.

**Logo 3, wordmark.** "wild finds" in lowercase Raleway 800 with the rider as the i of "finds": the head is the
dot, and the binoculars look out over the n. Strengths: the name and the character are one mark, it works on one
line (the masthead of card 3) or two, and it needs no frame. Risks: "f, rider, nds" asks the reader to fill in
the i, so it leans on "wild" being read first; lowercase is a change from the shipped capitals; the rider is the
smallest of the five.

**Logo 4, field notebook.** A ruled, spiral-bound reporter's notebook page. The rider is a pen outline holding a
notebook, "WILD FINDS" is lettered at the top, and the find number is circled by hand. Strengths: the warmest and
most hand-made of the five, and "field notes" frames the series as observation, which suits real harms. Risks:
the outlined rider is the least like the logo and the faintest at feed size; the handwritten number uses Bradley
Hand, a macOS system font that is not a brand font (it would need a licensed or drawn replacement); the busiest
mark.

**Logo 5, sticker.** A die-cut scalloped seal in the logo's yellow with a white edge, tilted, the rider raising a
pennant (after the brand's own flag mark) over a navy "WILD FINDS" ribbon. Strengths: the loudest, and the only
one that reads as a reward ("found one"); the white edge separates it from any photo. Risks: a celebratory seal
over a barrier that blocks someone is the design most likely to read as making light of it; the hat has to turn
white because sand disappears on yellow; the pennant's orange sits near the Surface Problem color.

## Cards

All five show `west-chester-pa:24958`. `card-N-seattle.png` is the same design on `seattle-wa:984`.

**Card 1, patch on navy (logo 1).** The shipped layout with the round patch in the photo's top left corner and a
"FIND No." pill on the seam; the headline drops from 96 to 92 px to make room. Strengths: the smallest change to
the pipeline (a new badge and a pill), the rider is the largest on any card, and it is plainly the same family as
every other Project Sidewalk card. Risks: the patch covers about 240 px of the corner, a little more than the
shipped tab, and like the tab it sits on the photo.

**Card 2, specimen plate (logo 2).** A light paper card: the photo mounted in a white frame with the tag hanging
over its corner, the facts set as a ruled field record (place, rating, review, date), all type in navy, the color
logo in the footer. Strengths: the most distinct in a feed of navy cards, and the field record makes the facts
easier to scan; the rating gets its severity color. Risks: the photo is about 15% smaller; navy is no longer the
card's ground, only its type; the tag covers the most photo of the five (on Seattle it sits on the trailer's
corner); it adds labels ("PLACE", "RATING") that the alt text would have to carry.

**Card 3, masthead (logo 3).** A navy title strip across the top carries the one-line wordmark and the find
number, like a column's standing head; the photo runs under it with nothing on it but the marker and the callout.
Strengths: no badge can ever cover the problem, so the tool's clearance rule and `--series-corner` go away; the
series name is the first thing read; it holds up at 450 px. Risks: the photo band loses 96 px of height (584 from
680), and the rider is small (about 105 px).

**Card 4, notebook spine (logo 4's language).** A paper strip down the photo's left edge, punched and ring-bound,
with the rider at the top looking into the photo, "WILD FINDS" lettered up the spine and the find number circled
at the foot. Strengths: also never covers the photo, and the spine is a strong, repeatable series signature down
the whole left edge. Risks: the photo is 150 px narrower, so the marker and callout sit right of the card's
centre; rotated text is slower to read; the handwritten number has the same font question as logo 4.

**Card 5, sticker on yellow (logo 5).** The panel under the photo is the logo's yellow with navy type and the navy
logo, and the sticker is slapped on the photo's top left corner. Strengths: the most eye-catching, with very high
contrast. Risks: the same tone risk as logo 5, doubled by a bright panel; yellow as the ground breaks from navy
more than any other design; on yellow the footer needs the one-color navy logo because the color logo's yellow
segment disappears.

## Ranked top 2

1. **Card 1 with logo 1 (the patch).** It does the most for the thing Jon asked for, the avatar being fun and
   familiar: the patch is the logo itself in a hat with binoculars, large enough to read in a feed, and the card
   around it is unchanged, so the series brands itself without becoming a different product. It is also the
   cheapest to ship: swap the tab's art and add the pill.
2. **Card 3 with logo 3 (the masthead).** The strongest series identity and the only top pick where the branding
   never touches the photo, which removes the one recurring risk of a corner badge (covering the problem). The
   cost is a smaller rider and a shorter photo.

A hybrid is worth a look if neither is quite it: card 3's masthead with the patch at its left end, hanging a
little below the strip, in place of the wordmark.

Not checked here: the pipeline's fit measurements were not run on these pages (headline against facts and logo
were checked by eye on both finds), and the alt-text sentences for each badge are not written.
