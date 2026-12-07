# USS Cole (DDG-67): build notes

## Owner gates (V9 brief, 2026-12-07)
- Hook (`script/HOOK.md`): **pre-approved by the owner for this video** (V9 brief). Written to the gate anyway as two variants; 2 critic subagents (retention editor, naval-history viewer) both picked **A** (43/50 vs 38/50; accuracy 7 vs 5). Their edits applied (see HOOK.md).
- Animation decision sheet (`decision/sheet.html`): **pre-approved**; 2 critics pick per row (below).

## Facts
- `research/FACT_SHEET.md` (80 claims, contested + never-say + safe wordings) + 3 independent checks: `FACTCHECK_A_ship_attack.md`, `FACTCHECK_B_home_probes.md`, `FACTCHECK_C_case.md`. All FIX items applied to `script/NARRATION_v1.txt` (2,279 words).
- Main changes from the checks:
  - A: "Among the dead were"; Lt (jg) Triplett; "twenty-seven times before ... without being attacked"; the two co-chairs (not the report) said "in danger of sinking"; "near the waterline"; the Navy's withdrawn first account (attackers hid among mooring boats) said as withdrawn; "Steel twisted. Sailors were trapped".
  - B: 2024: Gulf of Aden and Red Sea, guarding her group, "saw combat" (her interceptor launch was off the Levant, not Aden); "the Navy's top admiral" (CNO Clark); hole "laid bare above the water"; Sudan: survivors and families, more than $300M, settled with families and wounded; route around the Cape of Good Hope (CNN / AP, Nov 2000: plan reported by defense officials; map labelled "ROUTE AS REPORTED, NOV 2000").
  - C: more than TWO years of rulings thrown out (Nov 2015 to 2018); plea deal "agreed the year before" and rejected (NYT, press); contempt conviction later thrown out; torture details came out over the years, fullest account 2014; "a big part of the reason"; death penalty sought "again" in 2011; "some of the evidence against him"; captured in Dubai, handed to the CIA weeks later.
- Al-Nashiri: always "accused" / "prosecutors say"; "He has pleaded not guilty"; "He is presumed innocent. There is no verdict."
- Trial status: last confirmed press report 18 Nov 2026 (8 of 20 chosen; group questioning due 2 Dec). **Re-check before upload** that "right now ... being questioned" and "by mid-November, eight" still hold.

## Script structure
9 chapters (`full/build/voice.py` CHAPTERS): c01 Hook, c02 A Refuelling Stop, c03 Ninety-Six Hours, c04 Carried Home, c05 Who Did This, c06 The Secret Prison, c07 Starting Over, c08 The Evidence, c09 The Jury.
Pronunciation (`full/build/phon_fix.json`): al-Nashiri `ˌælnɐʃˈɪɹi`, Abd al-Rahim `ˈɑːbd ˌælɹɐhˈiːm`, Pascagoula `pˌæskəɡˈuːlə` (Kokoro stressed PAS-ka-goula); Aden `ˈeɪdən`, Guantánamo, al-Qaeda, Lippold fine as written.

## Animation (new scenes for this ship, `lemo/`)
- `common/acr1.js`: USS Cole (Arleigh Burke Flight I) schematic line art (side profile, compartments amidships APPROXIMATE, blast hole), same API as the Maine module.
- `cole-plan` (profile + callouts + hole), `cole-cut` (cutaway, flooding), `cole-top` (paper chart, mooring + boat track), `cole-lift` (Blue Marlin ballast-down / float-on / rise), `cole-route` (paper chart world map, Natural Earth 1:50m land, public domain). Reused from the Maine: board, case, count, tele, bars, eras, light, scale.
- Map: `assets/maps3d/gulf_of_aden` baked (NASA Blue Marble + AWS terrain).

## Animation looks (QUALITY_SYSTEM 2a point 9): 20 moments x 2 looks, 2 critic subagents
Critic 1 = retention editor, critic 2 = naval-history viewer (`decision/critic1.json`, `critic2.json`, sheet `decision/sheet.html`). Pre-approved by the owner (V9 brief): the picks stand. Ties (m02, m16, m18): the critic with the higher 'proves the words' score wins.

| moment | words | pick | look | scene | critic 1 | critic 2 | how |
|---|---|---|---|---|---|---|---|
| m01 | a small boat, two men, came alongside her port side | B | line | cole-top | B | B | both critics |
| m02 | the blast tore a hole about forty feet wide, near the waterline, amids | B | line | cole-cut | A | B | critics split: tie rule (higher 'proves the words' score) |
| m03 | seventeen sailors were killed | A | count | cole-count | A | A | both critics |
| m04 | captured in 2002; twenty-four years, never faced a verdict | A | tele | cole-tele | A | A | both critics |
| m05 | a refuelling stop, a secret prison, and a courtroom that kept starting | B | light | cole-light | B | B | both critics |
| m06 | left Norfolk on a deployment to the Mediterranean and the Middle East | A | paper | cole-route | A | A | both critics |
| m07 | a guided-missile destroyer, about five hundred feet long | A | line | cole-plan | A | A | both critics |
| m08 | she moored at a refuelling dolphin; by about ten-thirty the fuel was f | A | paper | cole-top | A | A | both critics |
| m09 | the Navy first said the attackers hid among the mooring boats. That wa | A | board | cole-board | A | A | both critics |
| m10 | water poured into the spaces behind the hole; the Cole was flooding | A | line | cole-cut | A | A | both critics |
| m11 | Blue Marlin flooded her tanks, the Cole was pulled in over the deck, t | B | paper | cole-lift | B | B | both critics |
| m12 | she took the long way, around the Cape of Good Hope | A | paper | cole-route | A | A | both critics |
| m13 | about half of 62 measures not in place; the admirals ruled she acted r | A | board | cole-board | A | A | both critics |
| m14 | nine months before, the same plotters tried against USS The Sullivans; | B | tele | cole-tele | B | B | both critics |
| m15 | the Senate committee: waterboarded at least three times; a gun and a p | A | board | cole-board | A | A | both critics |
| m16 | charges 2008, withdrawn 2009, filed again 2011, arraigned November 201 | B | tele | cole-tele | A | B | critics split: tie rule (higher 'proves the words' score) |
| m17 | five presidential administrations have handled this case | A | tele | cole-tele | A | A | both critics |
| m18 | families won $300M+; the Supreme Court threw it out; Sudan settled wit | B | board | cole-board | B | A | critics split: tie rule (higher 'proves the words' score) |
| m19 | twenty are needed; by mid-November, eight had been chosen | B | paper | cole-bars | B | B | both critics |
| m20 | Because... because... because... and underneath even that (the answer  | A | light | cole-light | A | A | both critics |

Looks used in the shot list: line-art cutaway (cole-cut), side profile (cole-plan), paper chart (cole-top, cole-route, cole-lift paper, cole-bars), evidence board (cole-board), telestrator timeline over a real photo (cole-tele), case file (cole-case), memorial count (cole-count), archive light table (cole-light), dawn silhouette (cole-eras): 9 looks.

### Critic fixes applied before building
- All ship drawings mirrored: seen from PORT, bow to the left (the hole was on the port side). Dawn silhouette redrawn as an Arleigh Burke (it was still the 1890s Maine).
- Camp Justice (built 2007+) no longer stands in for the CIA prisons: SSCI cards and the light-table card use the cover of the Senate report (S. Rept. 113-288, public domain).
- Case file look: a dimmed, blurred moving photo behind it (owner: no plain dark cards). Telestrator photos in neutral B&W.
- "WITHDRAWN" -> "CORRECTED" (the Navy's first account); "≈10:30"; The Sullivans timeline carries "9/11 COMMISSION REPORT, 2004".
- Blue Marlin lift: Cole sits on keel blocks; bigger boat marker in the mooring chart; overlapping labels fixed (frame check).

## Shot list, pre-render checks
- 237 shots in 9 chapters; screen mix after every fix round: animation 34 %, film 21 %, text 21 %, photo 17 %, map 6 %; every chapter >= 1 in 4 animated (`check_video.py` re-run after EVERY fix round, before each re-render).
- Pre-render words-vs-picture critic (`full/prerender_check/CRITIC.md`): 31 MUST, all fixed (no Guantánamo picture for the CIA prisons; labels vs frames; reuse; card timings).
- Film windows re-checked frame by frame (`full/prerender_check/FILM_WINDOWS.md`): 38 of 92 fixed; the cutting engine's internal-cut skip moved two windows, both relabelled / replaced.
- Blank-film gate in every render chain (0 fail of 147-148 each time); one dark close-up (microphone) caught and replaced before v1.

## Render, critics, fixes
- v1 (14:46): QA --listen 0 fail. Critic round 1 (5 critics): first 2 min 7 / 7.5; chapters 6.5-7.5. ~60 MUST, fixed (`CRITICS_r1.md`). Hook tightened: title question 48.0 -> 45.4 s; the namesake line cut.
- v2 (14:38): QA --listen 0 fail. Verification critic (`full/critics/verify/VERIFY.md`): first 2 min 7.5, whole 7; 47 of 61 fixed, 10 partly, 4 not; 8 new. Round 2 fixed: courtroom film full-frame (the off-centre pillarbox), Norfolk on the east-coast map (no tile edge), portraits as 16:9 composites, the SSCI page under a board (no text over the bright page), Marib map, "FOUNDERED" big, prosecutors' line over the chief prosecutor's photo, repeats (tents, gallery, ensign, SSCI page, tow), wrong label (flag), Lippold card on time, Cohen and Kammen faces, light-table zoom and header band.
- v3/v4: QA --listen 0 fail; frame check 77/77; blank gate 0/147.
