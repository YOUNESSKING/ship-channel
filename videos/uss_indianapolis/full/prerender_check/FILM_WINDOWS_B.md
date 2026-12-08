# USS Indianapolis: film window check, c06-c09 (critic B fixes)

Date 2026-12-08. Every film shot (F, also under K / N / LT) in c06-c09 after the fixes. Method: the exact window the renderer will use
(`tools/maps/archive_shots.cut_free_window`, i.e. after the 'internal cut' shift), frames every 0.5 s from ss-0.5 to ss+dur+0.5 with the
segment's crop, one contact sheet per shot, every sheet looked at. The scene detector misses soft cuts in dark/grey B&W, so cuts were also
read by eye; windows were moved to keep about 0.5 s from any cut, flash, title or graphic where the shot allows it.
Sheets: /tmp/claude-0/s/198270657931/scratchpad/fw_c06_c09/final/ (scratch). Shot ids are the current numbering (c07 lost s24, so c07 s25+ moved up one; c08 s03/s04 are now two beats instead of one list beat, same count).

Checked for: slate, title card, lower third, logo, anchor/studio, timecode, black/white flash, burned-in text (1,196 / 317 / '31 alive'),
dead bodies, wrong subject, news broadcast. Result: no window in c06-c09 shows any of them now.

| shot | source | window (s) | crop | verdict / fix |
|---|---|---|---|---|
| c06 s03 | nara_78371 | 21.00-23.65 (2.65 s) |  | OK: ship wakes far below (label changed to match) |
| c06 s05 | nara_79321 | 360.50-362.42 (1.92 s) |  | OK: man in a raft beside the hull |
| c06 s06 | nara_79321 | 345.00-347.81 (2.81 s) |  | OK: empty open sea (new window) |
| c06 s07 | ia_NPC_2649 | 72.50-74.91 (2.41 s) | 1008:567:136:0 | OK: PBY over the fleet; new crop, no timecode |
| c06 s10 | ia_NPC_16244 | 310.00-312.05 (2.05 s) |  | OK: PBY taxis, readable (was 305: grey smear) |
| c06 s11 | nara_79321 | 373.00-375.63 (2.63 s) |  | OK: man in a raft; a line is thrown at the very end |
| c06 s12 | ia_NPC_1940 | 13.50-16.52 (3.02 s) | 1008:567:136:0 | FIXED 13.0 -> 13.5: 12.5-13.0 is the overexposed tail of the previous shot; wing float + shoreline, no timecode |
| c06 s13 | nara_79321 | 177.00-179.85 (2.85 s) |  | OK: PBM lands on the sea |
| c06 s14 | nara_79321 | 405.00-407.90 (2.90 s) |  | OK: raft hauled to the hull (one camera move inside; no cut detected) |
| c06 s15 | ia_NPC_16244 | 217.00-220.13 (3.13 s) |  | OK: PBY hull and star |
| c06 s16 | nara_78371 | 46.00-48.75 (2.75 s) |  | OK: wing float over the open sea (new window) |
| c06 s17 | ia_NPC_1940 | 225.00-228.12 (3.12 s) | 1008:567:136:0 | OK: flying boat at sunset, no timecode |
| c06 s19 | nara_79345 | 257.10-261.08 (3.98 s) |  | FIXED 254.0 -> 257.1: hard cut at ~256.4; 257.1-261.1 is one DE silhouette shot |
| c06 s20 | nara_79810 | 344.20-347.89 (3.69 s) |  | FIXED 341.0 -> 344.2: cut at ~343.4 from a dark deck shot; now the destroyer approaching, bright |
| c06 s21 | nara_79345 | 292.30-295.99 (3.69 s) |  | OK: survivors on a raft alongside |
| c06 s23 | nara_79442 | 553.70-557.12 (3.42 s) |  | FIXED 551.0 -> 553.7: cuts at ~552.8 and ~557.8; one shot of the hospital ship |
| c06 s25 | nara_79442 | 134.70-140.18 (5.48 s) |  | FIXED 131.0 -> 134.7: cut at ~134.3; stretchers carried to the ambulance (living survivors; the close-up of men lying on stretchers at 141.5+ is avoided) |
| c06 s26 | ia_NPC_16244 | 137.00-140.35 (3.35 s) |  | OK: PBY engine and hull |
| c06 s27 | nara_78469 | 184.20-187.49 (3.29 s) |  | OK: ship gun fires |
| c06 s34 | ia_InsideEnolaGay | 73.00-75.65 (2.65 s) |  | OK: B-29 in flight (cut to the cockpit lies past the margin) |
| c06 s38 | nara_79804 | 76.70-80.78 (4.08 s) |  | OK: surrender signing (engine trims to 76.7) |
| c06 s39 | nara_79810 | 270.00-274.27 (4.27 s) |  | OK: Portland crew in ranks |
| c07 s01 | ia_NPC_8708 | 174.20-177.18 (2.98 s) |  | FIXED 173.0 -> 174.2: hard cut at ~173.5 (rail -> ladder); now men climbing the ladder aboard |
| c07 s04 | ia_NPC_8708 | 160.50-164.99 (4.49 s) |  | OK: officers at the rail |
| c07 s06 | nara_79804 | 57.00-61.05 (4.05 s) |  | OK: sailors and Marines in ranks |
| c07 s10 | ia_NPC_4796a | 5.80-8.39 (2.59 s) | 1008:567:136:0 | FIXED 5.0 -> 5.8: black/white flash at 4.0-4.7; new crop, no timecode |
| c07 s11 | ia_NPC_4796a | 116.50-120.05 (3.55 s) | 1008:567:136:0 | FIXED 117.0 -> 116.5: a dissolve starts ~0.4 s after the old out-point; bridge wing, no timecode |
| c07 s12 | ia_NPC_15446 | 181.00-185.56 (4.56 s) | 1008:567:136:0 | OK: submarine hulls at Kure (was 137: white flash); no timecode |
| c07 s14 | ia_NPC_15446 | 97.60-101.33 (3.73 s) | 1008:567:136:0 | FIXED 97.0 -> 97.6 (97.0 opens on the previous shot): I-402 tower, no timecode |
| c07 s16 | ia_NPC_15514 | 2.00-5.42 (3.42 s) |  | OK: US fleet sub on the surface |
| c07 s18 | ia_NPC_11755 | 201.60-204.09 (2.49 s) |  | FIXED 201.0 -> 201.6: cut at ~201.0 from a flak close-up |
| c07 s19 | ia_NPC_11755 | 211.00-215.15 (4.15 s) |  | FIXED 181.0 -> 211.0: 181-185 has 5 cuts; 209.6-231 is one shot, battleship and carrier under flak |
| c07 s21 | nara_79810 | 397.00-400.59 (3.59 s) |  | OK: Truk islands |
| c07 s24 | nara_79804 | 130.60-135.73 (5.13 s) |  | FIXED 129.0 -> 130.6: cut at 130.0 from the Japanese officers; officer reads a document |
| c07 s25 | ia_NPC__5211 | 3.00-7.99 (4.99 s) | 1008:567:136:0 | OK: admirals walk the deck; no timecode |
| c07 s28 | ia_NPC_8708 | 372.40-377.87 (5.47 s) |  | OK: admiral at the rail |
| c08 s01 | dvids_vid_640884 | 34.30-40.33 (6.03 s) |  | FIXED 36.0 -> 34.3: the sun-glitter shot is 34.1-40.6 (at 36.0 the engine jumped past 40.6 to the carriers) |
| c08 s02 | dvids_vid_640884 | 49.00-53.64 (4.64 s) |  | OK: strike group from above (letterbox crop) |
| c08 s03 | dvids_vid_420971 | 52.00-55.73 (3.73 s) |  | NEW: ship's bell 52.0-55.7; cut-free 51.52-56.29 (painting after 56.3, never reached) |
| c08 s04 | dvids_vid_420971 | 37.15-39.35 (2.20 s) |  | NEW: Lebow nameplate; cut-free 37.0-39.47 (lower third after); engine trims to 37.15-39.35 |
| c08 s11 | dvids_vid_719008 | 22.00-24.87 (2.87 s) |  | OK: survivor interview, no graphic |
| c08 s12 | dvids_vid_719008 | 67.10-69.90 (2.80 s) |  | FIXED (was 92.0, Lebow): Edgar Harrell interview, shot 66.8-70.3, no graphic; label now names Harrell |
| c08 s13 | dvids_vid_719008 | 90.80-94.26 (3.46 s) |  | FIXED (was 68.2): 68.2 ran across an undetected hard cut at ~70.3 (Harrell -> Lebow). Now Lebow medium shot 90.3-95.4, no lower third; label names Lebow |
| c08 s14 | dvids_vid_420942 | 18.50-21.89 (3.39 s) |  | FIXED 18.0 -> 18.5: anchor until ~17.9; roses |
| c08 s18 | ia_NPC_15446 | 161.00-166.88 (5.88 s) | 1008:567:136:0 | OK: sub at Kure; new crop, no timecode |
| c08 s19 | dvids_vid_761118 | 20.00-24.84 (4.84 s) |  | OK: crew in whites on LCS 17 deck |
| c08 s23 | ia_NPC__5211 | 85.00-90.38 (5.38 s) | 1008:567:136:0 | OK: Indianapolis at anchor; new crop, no timecode |
| c08 s24 | dvids_vid_761118 | 76.00-79.47 (3.47 s) |  | OK: colour guard marches (a pan, no cut) |
| c08 s25 | dvids_vid_618346 | 214.00-217.30 (3.30 s) |  | OK: officer pins an emblem on Harrell |
| c09 s02 | dvids_vid_640884 | 5.50-9.71 (4.21 s) |  | FIXED 5.0 -> 5.5: fade from black ends at ~5.0 |
| c09 s11 | dvids_vid_761118 | 100.00-104.85 (4.85 s) |  | OK: colours presented on LCS 17 |
| c09 s12 | dvids_vid_420942 | 32.50-36.15 (3.65 s) |  | OK: survivor speaks, 2015 |
| c09 s18 | dvids_vid_761118 | 5.80-9.98 (4.18 s) |  | FIXED 5.0 -> 5.8: title overlay still on screen at 4.5 |
| c09 s21 | ia_NPC_11032 | 246.00-251.64 (5.64 s) |  | OK: men in life jackets swim to a yellow raft |
| c09 s25 | ia_NPC_8708 | 342.00-346.44 (4.44 s) |  | OK (washed out, as before): officers posed on her deck |
| c09 s27 | nara_77256 | 277.84-282.03 (4.19 s) |  | FIXED 277.0 -> 277.6: cut at ~276.9; engine trims to 277.84 |
| c09 s29 | nara_79345 | 252.50-254.67 (2.17 s) |  | OK: DE silhouette, 252.5-254.7 inside the 248.5-256.4 shot |
| c09 s31 | ia_NPC__5211 | 20.00-25.84 (5.84 s) | 1008:567:136:0 | OK: admirals at the rail; new crop, no timecode |
| c09 s32 | dvids_vid_717176 | 1.50-4.25 (2.75 s) |  | FIXED 2.0 -> 1.5: a white flash transition starts ~5.1 |

Tight margins (cannot be widened in the source): c08 s01 0.2 s before / 0.27 s after its cut-free stretch; c08 s04 nameplate 0.12 s (2.2 s shot in a 2.47 s shot); the renderer's own cut check (0.12 s) passes for both.
