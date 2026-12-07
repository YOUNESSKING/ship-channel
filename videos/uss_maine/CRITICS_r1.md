# Critic round 1 (2026-12-07, master v1)
Nine critics (owner rules in each brief; packs from `full/build/critic_pack.py`):
- first 2 min: retention editor 3/10, story and fact editor 4/10 (about 7 once the film plays)
- chapters: c02 4, c03 4, c04 4, c05 5, c06 6, c07 4, c08 4

Main cause: 43 of 136 film segments rendered as plain white or black. The shared ship grade (`tools/grade/ship_grade.py`, `colorlevels`) clips 10-bit ProRes sources (`yuv422p10le`, the LoC `.mov` films) to white or black. QA did not catch it.
- Fix: `tools/maps/archive_shots.py::_grade` now converts to 8 bit first (`format=yuv420p,` before the grade). All `.mov` segments were re-cut. Measured: a frame that came out at luma 255 / std 0 now reads mean 149 / std 66.
- A luma check over every segment now runs before render: a shot fails if more than 30% of its frames are below 25, above 235, or flat.

Sound: every critic said the owner rules hold (no sound on cuts, no beds broken, nothing over the dead). One fix: the salute effect at the burial at sea (c06) is removed.
Sensitivity: every cause claim is attributed. Exceptions, all fixed: the hook's "the answer is in a coal bunker", c07 "NOT A MINE.", c08 "found a different answer".

## MUST list (merged) and the fix taken
| where | problem | fix |
|---|---|---|
| all | white/black film (10-bit grade bug) | 8-bit before the grade; segments re-cut; luma gate |
| 0:58 | "The answer is in a coal bunker" reads as the cause | VO "The answer runs through a coal bunker..."; card "A COAL BUNKER?", title "ONE THEORY", kicker "RICKOVER'S THEORY, 1976" |
| 0:20 | "America went to war over her" overstates #23/#25 | VO "Ten weeks later, America was at war with Spain." |
| 0:40 | depth card "HAVANA HARBOUR, 1898: ~37 FT" (37.5 ft is the 1912 graded depth); "two-thirds of a mile" | "HAVANA HARBOUR: ~37 FT"; "MORE THAN 1 KM DOWN (AP, 2000)" |
| 0:43, 8:40, 12:xx maps | wreck pin on the coast, label clash with HAVANA | HAVANA pin dropped; the banners carry "A FEW MILES OFF HAVANA". The base map (NASA Blue Marble, about 500 m/px) cannot show 4 miles |
| 1:38-2:00 | ship résumé in the first 2 min (1886, 7 years, 320 ft, funnels, masts) | cut. Kept only the diagonal turrets and the coal, which pay off later; the turrets are now one continuous shot (no redraw) |
| 1:09 / 1:30 | Cuban volunteers and Morro film not this event | ILLUSTRATIVE added |
| 1:14 | "90 NAUTICAL MILES" banner 1.8 s early | Key West pin "KEY WEST · 90 NAUTICAL MILES" lands on "ninety" |
| 1:34 | buoy, no picture, "middle of the bay" unsourced | VO "mooring buoy number four" (#9); "BUOY No. 4" card on the word |
| 2:05 | Brooklyn film for "tons of coal" | Indiana film, coal alongside |
| 2:08-2:18 | cutaway redraws at the cut; wall label late | continuation shots start already drawn (`draw` 0.01); wall on "single" |
| c03 | 9:40 cutaway static, title repeated | fire on "blast"; title "THE FORWARD MAGAZINES" |
| c03 | sunrise photo under "burning" | swapped with the 1898 wreck photo; sunrise under "The next morning" |
| c03 | 1.46 s burial clip (3rd burial use) | cut |
| c03 / c07 / c04 boards | 2nd card pushes the 1st off screen ("WN UP", "HRS", "ULD"); text overflows cards ("A NEW STU", "PROP-ERTY", "PUERTO RI-CO") | maine-board camera frames both cards from the 2nd card on; number and quote text auto-fit the card width |
| c04 | "21 March" date not shown | "21 MARCH 1898" over the divers photo, kicker "THE COURT SIGNS ITS FINDING · KEY WEST" (#20) |
| c04 | same court photo twice in 21 s | "WHO DID IT?" board on the 1900 wreck photo |
| c04 | "A MINE." / "AMERICA: A MINE." unattributed | kicker "SAMPSON COURT, 1898"; "U.S. NAVY COURT: A MINE."; "SPAIN: INSIDE THE SHIP." |
| c04 | Treaty cards 0.46 s apart, smear | one card: Puerto Rico, Guam, the Philippines ($20 million) |
| c05 | opening film is a 4th use of the wreck film | 1906-12 harbour photo of the wreck |
| c05 | 15 ft / 5 ft labels run backwards in time | 6 June first, then 21 June; level numbers dropped |
| c05 | board background reused 3x (LEVEL15) | a 1911 cofferdam photo (loc_2002715715) |
| c05 | "torn in half" over an intact schematic | 16 June 1911 cofferdam photo with "STERN: ALMOST WHOLE / BOW: A TANGLE OF STEEL" |
| c05 | "65" as bare fact | "REMAINS FOUND, 1911-12 · ARLINGTON'S COUNT" (FACTCHECK_B confirms 65: ANC + Bixby) |
| c05 | 1.5 s Key West clip under "Arlington" | Arlington 1899 photos (two crops of the record: ARL1899, LoC stereograph 28 Dec 1899) |
| c06 | "at sundown" unsupported (C7) | VO "late that afternoon" |
| c06 | boom on the salute during the burial at sea | cue removed |
| c06 | eagle circle rings empty sky | title "AN EAGLE ON TOP · TORN DOWN, 1961" (#50) |
| c06 | tow map undated | banner "16 MARCH 1912" |
| c07 | "NOT A MINE." overstates Rickover | VO "No sign of a mine."; card "NO SIGN OF A MINE." |
| c07 | "20+ fires" not on screen | "20+ BUNKER FIRES" over the Oregon film, source App. A |
| c07 | same cruiser film 7 s apart; bunker plan reused 21 s later | Fleet film for "not the last word"; another Navy plan behind the timeline |
| c08 | "every investigation ... found a different answer" contradicts "two said mine" | VO "the investigations that followed never agreed"; polaroid "NO AGREEMENT" |
| c08 | Trump card date 12 Nov, "radio", CNBC | "TRUMP, INTERVIEW, 13 NOV 2026 (AL JAZEERA)" (#61) |
| c08 | Morro film twice in 55 s | Havana 1899 evacuation film under the oil-blockade card |
| c08 | last line over unrelated warships | map "A FEW MILES OFF HAVANA / MORE THAN 3,000 FT DOWN", then the Maine herself (New York, about 1895-97) on "the ship they were built for" |
| c08 | 1.36 s shot | cut 0.6 s earlier |
| c08 | pink tinted photo for "broken up" | 1898 stereograph with "NOTHING TAKEN" (the team said it took nothing, #58) |
| film windows | same film window used 3x (wreck film 38-56 s) | windows re-picked (16, 26, 32 s); each window used at most twice, 3+ min apart |

## Kept (critic was wrong or the rule allows it)
- "now with me to express sympathy": the original telegram reads "me" (FACTCHECK_A #16 corrected the fact sheet).
- "riots had broken out in the city": [R] lists the 12 Jan 1898 Havana riot (RESEARCH.md).
- Owner-approved hook: the title question is now at 0:48.0 (was 0:46.7), because the war line is longer.

## Length
The cuts took the voice to 13:46. Four sourced lines were added:
- c04: the Spanish inquiry began "while the wreck was still burning" (#18)
- c05: piling "thirty-eight feet" into the harbour floor (#30); "Spain declined to send a representative." (#29)
- c06: the conning tower lashed upside down as a counterweight (#41); the harbour floor graded to 37.5 ft (#45)

New length: 829.7 s of voice + 12 s end screen = 14:02.
