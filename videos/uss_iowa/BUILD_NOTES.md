# USS Iowa (BB-61): build notes

## Owner gates (2026-12-06, in this session)
- Hook (`script/HOOK.md`): **approved** ("Hook OK").
- Animation decision sheet (https://claude.ai/artifact/29HpyMxd7ebzQZMLHgWELF): **picks kept** as the critics/tie rule set them.

## Animation looks (QUALITY_SYSTEM 2a point 9): one decision sheet, 18 moments x 2 looks, 2 critic subagents

| moment | pick | look | scene | critic 1 | critic 2 | how |
|---|---|---|---|---|---|---|
| m01 | A | tele | iowa-tele | A | A | both critics |
| m02 | A | board | iowa-board | A | A | both critics |
| m03 | A | paper | iowa-tally | A | A | both critics |
| m04 | B | board | iowa-board | B | B | both critics |
| m05 | B | tele | iowa-tele | B | B | both critics |
| m06 | A | dawn | iowa-eras | A | A | both critics |
| m07 | B | line | iowa-scale | B | B | both critics |
| m08 | B | paper | iowa-section | B | B | both critics |
| m09 | A | line | iowa-plan | A | A | both critics |
| m10 | A | line | iowa-breech | A | B | critics split: tie rule (higher 'proves the words' score) |
| m11 | B | count | iowa-count | B | B | both critics |
| m12 | A | paper | iowa-bars | A | A | both critics |
| m13 | A | line | iowa-breech | A | A | both critics |
| m14 | A | board | iowa-board | B | A | critics split: tie rule (higher 'proves the words' score, then look A) |
| m15 | A | paper | iowa-scale | A | A | both critics |
| m16 | B | tele | iowa-tele | B | A | critics split: tie rule (higher 'proves the words' score) |
| m17 | A | paper | iowa-bars | A | A | both critics |
| m18 | A | light | iowa-light | A | B | critics split: tie rule (higher 'proves the words' score, then look A) |

Looks used in the video: line-art cutaway (iowa-plan, iowa-section, iowa-breech, iowa-rig), paper chart (iowa-scale, iowa-tally, iowa-bars),
evidence board (iowa-board), telestrator over a real photo (iowa-tele), dawn silhouettes (iowa-eras), memorial count (iowa-count),
archive light table (iowa-light). Neighbouring animations share a look only as steps of one scene.

## Checks before the render
- Frame check of every animation shot (`full/build/framecheck.mjs`, 3 times each): 71 jobs, 0 problems (`framecheck/REPORT.txt`); every map and film/photo segment checked by eye on contact sheets.
- Screen mix: animation 34 %, film 24 %, photo 23 %, text 13 %, map 7 %; every chapter >= 25 % animated (shot count).
- `tools/qa/check_video.py videos/uss_iowa/full`: 0 fail (shot list level).

## Notes
- Line art is an original SCHEMATIC after published dimensions and the Navy's 1987 16-inch turret diagram (DTIC); levels approximate.
- NARA access-copy timecode cropped out of the 1943-44 Iowa reels (crop 600:338:60:6).
- 16-inch gun sounds only where the blast is inside the shot (3 cues, blast frames measured); no sound over the 1989 photos.
- Openverse was throttled (~2 h); no new recording added. earshot ranked the kit's gun_big (z +5.3) over the best Epidemic candidate (+5.1).
