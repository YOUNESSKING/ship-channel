# USS Enterprise (CVN-65): packaging

## Titles (vidIQ score_title, long form, 2026-12-04; 20 credits, balance 3,062 -> 3,042)
| score | title | note |
|---|---|---|
| **94** | The Navy Spent 14 Years Figuring Out How to Scrap This Carrier | recommended; 14 years = inactivation Dec 2012 to the tow Nov 2026 (the video's own line) |
| 90 | 8 Reactors, 14 Years, $1.3 Billion: The End of the USS Enterprise | all three numbers are in the video and on the fact sheet |
| 89 | Why It Cost $1.3 Billion to Throw Away the USS Enterprise | working title; $1.3B = the Navy's inactivation + dismantling figures (USNI, Jul 2026) |
| 89 | Why Nobody Knew How to Scrap the USS Enterprise | spare |

None of these copies a Forgotten Fleet title or question.

## Description notes
- Music: Chris Zabriskie, "Neptune Flux", CC BY 4.0. Sound: shutter.wav by InspectorJ (CC BY 4.0), grinder.wav by brunoboselli (CC BY 4.0), Freesound.
- Footage: U.S. Navy / DVIDS, NARA, DoD/DIMOC (archive.org), USACE, DOE/EIS-0524 figures (all public domain). Maps: NASA Blue Marble (PD), AWS Terrain Tiles.
- YouTube "altered or synthetic content": Yes (AI narration).

## Thumbnails (`thumbnails/`, real public-domain photos + 1-3 true words, Anton via tools/make_thumb.py, brand red #D9572B; 168 px phone previews beside each)
- **T1 "$1.3B TO SCRAP"** (main): DVIDS 2012 bow-on aerial (dvids_img_725305). "$1.3B" = Navy inactivation + dismantling figures.
- T2 "14 YEARS WAITING": USACE photo of the tow into Mobile, 13 Nov 2026 (dvids_img_10094094).
- T3 "8 REACTORS": NARA 330-CFD aerial, 1982 (nara_6372098).
Not scored in vidIQ (score_thumbnail needs a public image URL). Upload T1-T3 to Test & Compare.

## Thumbnails v2: vidIQ AI (owner 2026-12-16: "make them with vidIQ and use the agents")
Process: 2 concept agents (click-through, story) -> 3 generated (66 credits) -> 2 critic agents (accuracy vs real CVN-65 photos, CTR at 168 px) + check against `research/thumbnails/THUMBNAIL_STUDY.md` -> 2 fixes (44 credits). Total 110 credits.
| file | words | pair with title | status |
|---|---|---|---|
| **vidiq/V3b_1p3b_then_now_fixed.png** (main) | $1.3B | "The Navy Spent 14 Years Figuring Out How to Scrap This Carrier" (94) | then/now split (study's best layout), blue on both halves, ghost text removed, mast removed on the Mobile hulk; matches the real Mobile scene (blue APM cranes) |
| **vidiq/V1b_14_years_tow_bright.png** | 14 YEARS | "8 Reactors, 14 Years, $1.3 Billion: The End of the USS Enterprise" (90) | bright blue sea, tow from the bow, box island; nit: a mast is still drawn on the island (the real tow photo shows it bare) |
| vidiq/V1, V2, V3 | | | first drafts, rejected (dark sky; arrow + circle and a false hull breach; ghost text) |
Pairing is swapped on purpose: each thumbnail adds a fact its title does not say. AI images: not shown as real photos in the video; "$1.3B" is the USNI headline (line items ~$1.43B), the video says so.

**Owner decision 2026-12-16:** V3b is the main thumbnail; V1b goes into YouTube Test & Compare.

**Critic round 2 (owner: "run the critics and fix the things"):** CTR critic: both PASS (8, 8.5). Accuracy critic: both FIX. Fixes (3 refines, 66 credits; 176 credits in total):
- **vidiq/V3c_1p3b_then_now_final.png (MAIN)**: hulk's island moved forward off the stern edge, hull whole and weathered (no holes). Nit: the island now sits a little forward of where CVN-65's is; invisible at 168 px.
- **vidiq/V1d_14_years_tow_final.png (Test & Compare)**: mast, yardarms and radomes removed, island ends at its roof like the real Nov 2026 tow photo; no number on the island.
- vidiq/V1c_rejected_box_island.png: first try turned the island into a blank cube; rejected.
- **vidiq/V3d_1p3b_then_now_clean.png (MAIN, replaces V3c)**: owner saw artefacts on the AI-drawn "$1.3B" (halo behind the 1, orange smear around . and 3). The AI text was erased (OpenCV inpaint of the sky), the divider redrawn, and "$1.3B" set in Anton (white, #D9572B stroke, soft navy shadow). No credits.
