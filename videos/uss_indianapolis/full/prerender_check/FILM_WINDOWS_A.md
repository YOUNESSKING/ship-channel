# Film window check, c01-c05 (2026-12-08)

Every film shot: frames every 0.5 s over [ss, ss+dur+0.5] (dur = cut segment incl. tail), contact sheets in
/tmp/claude-0/s/198270657931/scratchpad/fw_c01_c05/<shot>.jpg, each looked at; suspicious edges re-checked at 4 fps and with
`archive_shots.scene_cuts` (works on the DVIDS 1080p files; misses most cuts in the 720x480 NARA transfers, so those were placed by eye).
Checked for: slate, title card, lower third, logo, studio/anchor, timecode, black/white flash, burned-in 1,196 / 317 / "31 alive",
dead bodies, wrong subject, news footage; >= 0.5 s from internal cuts where the source allows (c01 s12: 0.2 s, the clean roses take
is only 4.9 s long; within the cutter's 0.12 s margin, so no shift).

| shot | source | ss | end | result |
|---|---|---|---|---|
| c01_s02 | ia_NPC__5211 | 89.0 | 91.81 | clean |
| c01_s08 | nara_80214 | 124.0 | 126.82 | clean |
| c01_s10 | nara_79321 | 326.0 | 328.12 | clean |
| c01_s11 | nara_79722 | 117.95 | 121.09 | MOVED 118.4→117.95: internal cut at 121.25 |
| c01_s12 | dvids_vid_420942 | 18.05 | 22.61 | MOVED 16.3→18.05: 16.3 opened on a studio anchor (DVIDS news presenter) until 17.85; roses until cut at 22.76 |
| c01_s13 | dvids_vid_420971 | 252.2 | 254.66 | clean |
| c01_s16 | dvids_vid_719008 | 1.1 | 5.81 | MOVED 1.2→1.1 (new window from critic): granite name wall, engraved ship from ≈3.0, painting dissolve ≈6.0 after shot end |
| c01_s17 | ia_NPC_11032 | 264.5 | 267.05 | clean |
| c02_s01 | dvids_vid_895105 | 53.5 | 56.54 | clean |
| c02_s02 | ia_NPC__5211 | 4.5 | 8.79 | clean |
| c02_s03 | ia_NPC_11755 | 201.8 | 206.76 | MOVED 201.0→201.8: cut at ≈201.2 from a pale close flak frame |
| c02_s11 | ia_NPC_8708 | 161.0 | 165.40 | clean |
| c02_s15 | ia_NPC_8708 | 217.6 | 223.11 | MOVED (critic 219.0)→217.6: plane shot ends 217.0; 219 window reached a white wash-out ≈225.6 |
| c02_s17 | ia_NPC_4796a | 6.0 | 9.09 | MOVED 5.0→6.0 + crop 1008:567:136:0: 4.5-4.9 black/white flash, cut ≈5.4; timecode box cropped out |
| c02_s24 | nara_77256 | 360.9 | 364.33 | MOVED 357.0→360.9: 357-360.3 is gun-mount film, not the Tinian coast; coast to cut ≈366.4 |
| c03_s03 | nara_78469 | 25.0 | 27.24 | clean |
| c03_s04 | nara_78371 | 22.0 | 26.02 | clean |
| c03_s05 | nara_79722 | 9.6 | 13.67 | MOVED 9.0→9.6: film burn spots (cue marks) on the frame at 9.0 |
| c03_s07 | nara_78623 | 200.0 | 202.41 | clean |
| c03_s08 | ia_NPC__5211 | 20.0 | 24.08 | clean |
| c03_s09 | ia_NPC_15514 | 2.0 | 4.25 | clean |
| c03_s10 | nara_79867 | 105.8 | 108.37 | MOVED 105.0→105.8: cut at ≈105.2 |
| c03_s19 | nara_78371 | 105.8 | 108.79 | MOVED 105.0→105.8: white frame/cut at ≈105.1 |
| c03_s22 | nara_79345 | 257.3 | 262.14 | MOVED 252.5→257.3: internal cut at 256.6 (cutter would have shifted) |
| c03_s23 | ia_NPC_15514 | 49.0 | 52.90 | clean |
| c03_s24 | nara_79867 | 53.0 | 56.01 | clean |
| c03_s25 | ia_NPC_2649 | 6.0 | 8.96 | crop 1008:567:136:0: timecode box gone (checked) |
| c04_s01 | nara_79867 | 26.9 | 31.07 | MOVED 26.0→26.9: cut at ≈26.3 |
| c04_s06 | nara_78469 | 254.2 | 256.67 | MOVED 252.2→254.2: HAND SLATE "Granger W.L. / U.S.S. Chester / 2-19-45" at 253.25-253.6; gun blast at 258.2 after shot end |
| c04_s07 | nara_79804 | 41.0 | 44.88 | clean |
| c04_s12 | dvids_vid_761118 | 54.0 | 57.16 | clean |
| c04_s14 | ia_NPC__5211 | 97.0 | 101.91 | NEW: Indianapolis turning broadside, cut at ≈102.3 |
| c04_s15 | dvids_vid_761118 | 74.0 | 76.01 | clean |
| c04_s16 | dvids_vid_761118 | 20.0 | 25.01 | clean |
| c05_s01 | nara_79345 | 186.5 | 189.40 | MOVED 187.0→186.5: cut to another raft at ≈189.8 |
| c05_s02 | dvids_vid_719008 | 99.0 | 101.85 | clean |
| c05_s03 | ia_NPC_11032 | 264.3 | 266.39 | clean |
| c05_s04 | nara_79345 | 232.8 | 238.34 | MOVED (critic 230.5)→232.8: cuts at ≈229.9 and ≈232.2; rafts continuous to plane cut ≈239.3 |
| c05_s05 | nara_79321 | 326.0 | 328.59 | clean |
| c05_s06 | nara_79321 | 328.5 | 332.30 | continuation of the same empty-sea take |
| c05_s08 | ia_NPC_11032 | 224.8 | 228.62 | MOVED 118.5→107.4: 118.5 window had cuts at 121.25/123.55 (frame hold); survivors descend the gangway 106.3-114.9 |
| c05_s09 | nara_79722 | 107.4 | 111.76 | clean |
| c05_s11 | nara_79321 | 463.5 | 467.98 | clean |
| c05_s12 | ia_NPC_11032 | 238.0 | 242.42 | clean |
| c05_s14 | nara_79321 | 84.0 | 86.21 | MOVED 6.0→8.3: big white film punch-marks at 7.5 |
| c05_s15 | ia_NPC_11036 | 8.3 | 10.35 | clean |
| c05_s20 | nara_79722 | 9.6 | 14.39 | clean |
| c05_s21 | nara_78623 | 200.0 | 202.55 | clean |
