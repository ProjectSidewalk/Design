# Wild Finds cards, round 4b (2026-12-18)

Five safari-themed whole-card directions, B1 to B5, after Jon's brief that the earlier cards were too tame: make it
feel like a safari, exciting and action packed, with the Wild Finds branding and the words "Project Sidewalk"
prominent. Round 4a (`../wild-finds-round4a/`) holds A1 to A5. `make_round4b.py` draws everything on top of round
2's `photo()` and round 3's patch E (`python3 series/review/wild-finds-round4b/make_round4b.py`). Nothing is wired
into `cards/make_card.py`.

`cardBN.png` shows `west-chester-pa:24958`; `cardBN-seattle.png` is the same design on `seattle-wa:984`.

Held constant: the marker is on the label's recorded click point and the callout chip with its severity scale is
round 2's, unchanged. Every fact is on every card (place, severity 3 of 3, "Confirmed by a reviewer", photo date,
link, image credit). The patch is patch E with the find's number. Navy carries each design; the other colors are
the logo's sand, yellow, green and orange, cream, black and white, and the app's severity 3 color in the rating.
The rider wears the boonie; a find is a sighting (camera, stamp, sign, film, field card), never a trophy. The find
numbers are placeholders, as in rounds 2 and 3.

**B1, trail-cam capture.** The photo is a motion-triggered trail camera frame: a dark status strip ("CAM 01 · WILD
FINDS", "PROJECT SIDEWALK TRAIL CAM"), viewfinder corners, an orange "SPOTTED!" flag, and the cam's yellow data bar
carrying place, severity (three dots where a trail cam prints the moon phase) and photo date. Strengths: the
largest photo of the five (full width), the closest to the shipped navy card so the cheapest to build, and "caught
on camera" is the most natural safari reading of street-level imagery. Risks: "SPOTTED!" with an exclamation mark
is the line most likely to read as glee over a barrier (drop the mark or the flag if so); "CAM 01" is invented
data; trail cams usually print in a monospace face, which the brand fonts only approximate.

**B2, postage stamp / postcard.** A cream postcard with an airmail edge in navy and orange. Project Sidewalk is the
navy band across the top, "Greetings from the wild sidewalks of <place>" is the postcard line, the photo is a
large perforated stamp set a little crooked, and a cancel over its corner carries the place and the photo date.
Strengths: the most distinct in a feed, the place gets the biggest type of any card, and it frames each find as
somewhere you could visit, which suits a series that moves between cities. Risks: "Greetings from" is cheerful
about a place where someone is blocked, so the caption has to carry the seriousness; it is a light card, so navy
is the type and not the ground; the whole stamp (photo, marker and chip together) is rotated 1.2 degrees; the
date appears only inside the cancel, where it is the smallest of the five.

**B3, ranger station sign.** A park sign stands in front of the photo on two posts: a sand top board names the
park (PROJECT SIDEWALK · WILD FINDS AREA), a navy enamel board carries the headline in chunky capitals with the
patch bolted on as the park emblem, and a lower sand board lists the facts like a trailhead notice. Strengths: the
boldest headline, the patch has its most natural home here, and a ranger sign says "someone is looking after this
place", which is the right tone for a real barrier. Risks: the photo is the shortest of the five (about 560 px
visible) and the sign covers its bottom edge, so a find whose problem sits low in the frame would be hidden; the
capitals are a change from the shipped sentence-case headline; "Wild Finds area" is a new phrase.

**B4, film strip / contact sheet.** A strip of 35 mm film runs across the card at a tilt, with sprocket holes and
yellow edge print (PROJECT SIDEWALK 400, WILD FINDS, frame numbers that are the find number). The find is the
middle frame, dimmed neighbor frames show either side, and an orange grease-pencil ring marks the frame the editor
picked. Strengths: the most motion of the five, the ring does the "this one" pointing by hand, and the frame
number gives the series number a reason to exist. Risks: the ring is orange, close to the severity 3 color and to
the Surface Problem label color; the neighbor frames are the same crop shifted and greyed, not real adjacent
photos, which a careful reader could take for other street views; the photo and marker are tilted 2.4 degrees;
"400" and "Safety film" are decoration with no meaning.

**B5, collector's sighting card.** A trading card: a thick yellow frame, the find's name and number in the title
bar, the photo in the art window, a sand type line for the place, a stats block (severity as a three-step bar,
review, photo date) and the patch as the set emblem, with PROJECT SIDEWALK along the foot. Strengths: the facts
are the easiest to scan of the five, the headline fits on one line, and "collect them all" gives people a reason
to follow the series. Risks: collectibility is the framing most at odds with a barrier nobody wants more of, so
the bar is labeled "Severity", not "Rarity"; the yellow frame is the largest area of non-navy color in the set;
the stats labels ("REVIEW", "PHOTO") are new words the alt text would have to carry.

Not checked here: the pipeline's fit measurements were not run (layouts were checked by eye on both finds), longer
place names or three-line headlines were not tried, and no alt text is written.
