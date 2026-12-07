# USS Maine (1895-1898): build notes

## Owner gates (V8 brief, 2026-12-07)
- Hook (`script/HOOK.md`): **pre-approved by the owner for this video** (V8 brief). Written to the gate anyway; title question lands at 0:46.7 (hook trimmed from 0:54).
- Animation decision sheet (`decision/sheet.html`, stills in `decision/stills/`): **pre-approved**; the 2 critics' picks stand (they agreed on all 18 rows, so no tie rule was needed).

## Facts
- `research/FACT_SHEET.md` (63 claims) + 3 independent checks: `FACTCHECK_A_ship_1898.md`, `FACTCHECK_B_raising_scuttling.md`, `FACTCHECK_C_cause_today.md`.
- Script changes from the checks: crew "of about 350" (354 = muster), "fewer than ninety came through alive", Jenkins and Merritt (the two officers), the bunker-inspection conflict (1898 court: inspected that day; Rickover: ~12 h) told as a conflict, 65 remains, 34 coffins, "many thousands" watching, "at sundown", National Geographic 1998 "could not be proved either way" leaning mine, the oil blockade "since early this year", Trump "in an interview" (12 Nov 2026), depth "more than a kilometre" / "more than three thousand feet".
- Never stated as fact: the cause. Each finding carries its board / author and year.

## Animation looks (QUALITY_SYSTEM 2a point 9): 18 moments x 2 looks, 2 critic subagents
Critic 1 = retention editor, critic 2 = naval-history viewer (`decision/critic1.json`, `critic2.json`).

| moment | words | pick | look | scene | critic 1 | critic 2 | how |
|---|---|---|---|---|---|---|---|
| m01 | two tall stone columns hold up nothing; an eagle stood on top until 19 | A | tele | maine-tele | A | A | both critics |
| m02 | two hundred and sixty-six men died; of about 350, only two officers | A | count | maine-count | A | A | both critics |
| m03 | a wall of steel around the wreck: twenty cylinders, fifty feet across | A | paper | maine-coffer | A | A | both critics |
| m04 | two Navy boards blamed a mine, in two different places | A | line | maine-cut | A | A | both critics |
| m05 | today she lies more than three thousand feet down | A | line | maine-depth | A | A | both critics |
| m06 | coal bunkers right against the magazines; a single steel wall | A | line | maine-cut | A | A | both critics |
| m07 | four ten-inch guns in two turrets, set diagonally | A | line | maine-plan | A | A | both critics |
| m08 | the forward magazines went up | A | line | maine-cut | A | A | both critics |
| m09 | the court: a mine under the bottom at about frame 18 | A | line | maine-cut | A | A | both critics |
| m10 | unable to obtain evidence fixing the responsibility | A | board | maine-board | A | A | both critics |
| m11 | Congress declared war; in under four months, an empire | A | tele | maine-tele | A | A | both critics |
| m12 | the pumps: about a foot every four hours | A | paper | maine-coffer | A | A | both critics |
| m13 | Vreeland: not in the vicinity of frame 18 ... between frames 28 and 31 | B | board | maine-board | B | B | both critics |
| m14 | about four miles out, in about six hundred fathoms | A | line | maine-depth | A | A | both critics |
| m15 | bunker A-16 against the reserve magazine; a quarter-inch plate | A | line | maine-cut | A | A | both critics |
| m16 | more than twenty coal bunker fires on US warships, 1894-1908 | A | tele | maine-tele | A | A | both critics |
| m17 | Four investigations. Two said mine. One said fire. One said either. | A | case | maine-case | A | A | both critics |
| m18 | Because... because... and underneath even that (answer recap) | A | light | maine-light | A | A | both critics |

Looks used: line-art cutaway (maine-cut, maine-plan incl. a top view, maine-depth), paper chart (maine-coffer), evidence board (maine-board), telestrator / timeline over a real photo (maine-tele), memorial count (maine-count), case file (maine-case), archive light table (maine-light); also dawn silhouette (maine-eras) and paper bars (maine-bars) for single shots. 7+ looks.

### Critic fixes applied before building
- m07: "set diagonally" shown from ABOVE (new top view in maine-plan), forward turret starboard, after turret port.
- m04 / m09 / m13: the boards' mines drawn as claims (dashed target ring + cross), not as explosions; labels separated.
- m06 / m15: the shared steel wall is the red point (Rickover: plate probably 1/4 inch), compartments only tinted; "FIRE?" on bunker A-16.
- m03: cofferdam ring = 20 cylinders, 50 ft, touching, evenly spaced, clear of the hull.
- m05 / m14: one depth per source: today ≈3,500 ft ("two-thirds of a mile", AP 2000), seabed at the wreck's depth; the 1912 "about 600 fathoms" goes on a map, not a second depth chart.
- m02: "DEAD · USS MAINE, 1898" (some of the 266 died later of injuries).
- m08: label white, not red on red.
- Magazine / bunker positions moved to the 1911 board's frames 28-31 (frames numbered from the bow, ~4 ft apart).

## Footage handling
- Stereo cards and mounted NARA prints: `footage/crop.py` + `crops.json` write clean single frames `<stem>_c.jpg` (one stereo half, no mount, caption or colour bar); the shot lists use the `_c` stems.

## Shot list and pre-render check (brief step 6)
- 222 shots in 8 chapters (`full/build/shots_c01.py`-`shots_c08.py`); voice length about 14.5 min.
- First screen mix: animation 44%, film 12%, photos 28%. Rebalanced: text boards became kinetic text over film, some photos and animations became 1898 film marked ILLUSTRATIVE, and 6 Library of Congress paper-print films were added. Now: animation 35%, film 20%, photos 23%, text 16%, maps 7%.
- Critic pass over the shot list (`full/prerender_check/CRITIC.md`): 38 MUST fixes, all applied. Main items:
  - the resolver accepted anchor words after a shot ended, so 5 cards would never have shown. Fixed in `make_chapters.word_t` (it now checks the shot end and reports misses as BAD) and re-checked: 0 bad;
  - sensitive wording attributed: "NOT SABOTAGE" removed, the telegram quote uses ellipses, NatGeo 1998 "more likely than Rickover thought", Trump's interview outlet named, "de facto oil blockade · Al Jazeera";
  - no photo reused within 3 min; sharper film picked for several shots.
- Packaging: `PACKAGING.md` (titles 93/87/86, 20 vidIQ credits).

## Render, critics, fixes (2026-12-07)
- v1 master: QA 0 fail. Critic round 1 (9 critics) scored 3-6/10, mostly because 43 film segments rendered blank: the shared ship grade clips 10-bit ProRes to white or black. Fixed in `tools/maps/archive_shots.py` (8 bit before the grade). New gate: `tools/qa/blank_segments.py`. Full list in `CRITICS_r1.md`.
- Narration fixes (attribution and facts):
  - "The answer runs through a coal bunker"
  - "Ten weeks later, America was at war with Spain"
  - "late that afternoon"
  - "No sign of a mine"
  - "never agreed"
  - "buoy number four"
- Narration cuts and additions:
  - the résumé block cut from the first 2 min
  - four sourced lines added (#18, #29, #30, #41, #45) to keep 14:02
  - title question now at 0:48.0
- Parent rule check after the fixes: film 17% and c02 3/19 animated → 7 photo/text shots turned into film (clean windows), 2 c02 animations. Result: animation 34, film 21, photo 20, text 19, map 7%.
- Verification critic on v2: 7.5/10, 35/39 MUST fixed. Its 6 open items fixed:
  - c05 opening film
  - c08 parade reel reuse → open-sea film, pillarboxed
  - 65 label
  - board camera sliver
  - Guantánamo map edge
  - depth wording
- Effects at the funeral: the salute cue was removed (burial at sea), and the last-word sub thud too (below the big-beat level).
