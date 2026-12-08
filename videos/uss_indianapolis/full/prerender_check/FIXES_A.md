# Critic A fixes applied (c01-c05), 2026-12-08

Files edited: `build/shots_c01.py` .. `shots_c05.py`, `build/used_c01_c03.json`, `build/used_c04_c06.json` (c04/c05 rows regenerated, c06 rows kept).
New derived still (git-ignored source folder): `footage/src/photos/cm_USS_Indianapolis_CA_35_19_N_29301_c.jpg` (19-N-29301 with the yard stamps and caption cut off: top 17 %, bottom 9 %).
`make_chapters.py` (PRERENDER=0): pacing OK, 0 TIMING lines. Map specs rebuilt (`build_chapter.py --no-media` for c01, c04) and the two changed maps
pre-rendered (`segments/p_c01_s01.mp4`, `p_c04_s13.mp4`, specs copied to `lemo/prerender/three_specs/`, so prerender.sh skips them).

## MUST (28/28)
| shot | done |
|---|---|
| c01 s01 | Wide camera; critic's keys left Guam off the right edge and showed the texture's south edge, so final keys lon 135.8, lat 11.8→11.95, alt 2050→2000, look [135.8, 13.4]. Pins GUAM, LEYTE GULF · THE PHILIPPINES (@sailed), LOST HERE (@last); cyan Guam→sink, steel sink→Leyte Gulf; ring @last. Checked stills: Leyte ≈7 %, Guam ≈87 %, Philippines in frame, no edge strip. |
| c01 s02 | ss 89.0 |
| c01 s08 | TORP 124.0, "A TARGET HULK BREAKS UP…" |
| c01 s11 | number @Three (film ss 117.95: cut at 121.25) |
| c01 s13 | label: survivor 2015 interview |
| c01 s16 | `dvids_vid_719008` 1.1 (window check: white flash ends 0.75, painting dissolve ≈6.0), memorial label |
| c01 s18 | first line @no |
| c01 s15 | tele bg = at anchor 1944, ph label |
| c01 s19/s20 | board bg `cm_80_G_425615` |
| c02 s20 | `cm_NH_124466` |
| c05 s22 (critic "c05:s23") | underway 1944 stbd |
| c02 s01 | ss 53.5 |
| c02 s04 | through @bomb, label 9 KILLED @nine on `magaft` |
| c02 s09/s10 | crate up 210; s10 canister only, up 200 |
| c02 s11 | "NOT THE TWO COURIERS" label |
| c02 s14 | bars bg `nara_519394` |
| c02 s17 | crop 1008:567:136:0 (ss 6.0, see windows) |
| c02 s19 | NM pin sub dropped; red note ≈3½ HOURS EARLIER @three |
| c03 s25 | crop 1008:567:136:0 |
| c04 s06 | K "IN THE DARK" dim 0.7 (ss 254.2: hand slate at 253.3) |
| c04 s08 | K over inboard-profile photo, dim 0.6 |
| c04 s10 | BOW DOWN min 5.9, POSE row [5.9, 8, 1, 6] |
| c05 s02 | `dvids_vid_719008` 99.0 kapok jacket |
| c05 s14 (now s13) | `nara_79321` 84.0 airman in kapok jacket |
| c05 s04 | merged with old s05 (deleted); FUEL OIL + IT BURNED THEIR EYES AND THROATS; ss 232.8 (cut at ≈232.2) |
| c05 s05 (swim call) | deleted |
| c05 s11 (now s10) | `nara_79321` 463.5 empty raft |
| 13 labels > 93 chars | all shortened as given; no label > 93 now |

## SHOULD applied (11/13)
c01 s15 span @more; c02 s02 ss 4.5; c02 s15 ss 217.6 (not 219: 219 window ran into a white wash-out at ≈225.6; 217.6 opens on the crowded deck); c03 s04 `nara_78371` 22.0;
c03 s09 `ia_NPC_15514` 2.0; c03 s11 head "24 JULY 1945 · NORTH-EAST OF LUZON"; c03 s05 kicker "· NAVY INQUIRY (NHHC)"; c04 s01 ss 26.9 (26.0 opens on a cut);
c04 s05 cropped copy `…19_N_29301_c`, focus [0.45, 0.35]; c04 s13 LEYTE GULF [125.55, 10.75]; c05 s06 @each-0.3.
Not applied: c03 s23 I-58 photo and c03 s24 Hashimoto inset (no inset/photo-card mechanism in the scene library; needs a new template: not cheap).

## Mix rebalancing (per-chapter rule film >= 20 %, text <= 25 %)
The MUST fixes pushed c04 to film 17 % / text 26 % and c05 to text 27 %. Fixes: c04 "In the dark" split on words: K 2.1 s, then ladder film from "and many could not find";
c04 s14 "12 MINUTES" number now over Indianapolis herself in colour (`ia_NPC__5211` 97.0, turning broadside; 0 overlap with c01 89.0 / c08 85.0);
c05 "When the sun came up" = plain empty-sea film 2.2 s, then K from "they could not see their ship" (same take continued, 328.5).

## Final mix (check_video; only fails = live three_scene, cleared by prerender.sh)
| ch | animation | film | text | photo | map | animated shots |
|---|---|---|---|---|---|---|
| c01 | 35.0 % | 25.4 % | 17.1 % | 12.2 % | 10.4 % | 6/20 |
| c02 | 31.6 % | 20.9 % | 23.3 % | 11.9 % | 12.3 % | 7/26 |
| c03 | 33.9 % | 24.6 % | 19.5 % | 7.9 % | 14.1 % | 8/27 |
| c04 | 34.2 % | 25.9 % | 25.0 % | 0 % | 15.0 % | 5/16 |
| c05 | 33.8 % | 31.8 % | 24.6 % | 0 % | 9.8 % | 6/23 |
| all | 33.2 % | 26.9 % | 19.9 % | 10.0 % | 10.0 % | |

## Notes for the c06-c09 fixer
- c09 s15 `dvids_vid_719008` 0.6 opens on a white flash (0.25-0.75 s): start at >= 1.1.
- c06 s19 `nara_79345` 254.0 runs over an internal cut at 256.6 (the cutter will shift it back to ≈252.5); c03 s22 now uses the shot after that cut (257.3).
- `dvids_vid_719008` 1.1 (c01) and 99.0 (c05) are taken; c08 uses 21/60.2/68.2 (no overlap).
