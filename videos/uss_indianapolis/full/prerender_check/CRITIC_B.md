# USS Indianapolis: pre-render critic B (words vs picture), c06-c09 (6:47-14:40)

Date: 2026-12-08. Inputs: `SHOTS.md`, contact sheets `c06_1` to `c09_3` (every tile viewed), `build/shots_c06.py`-`shots_c09.py`,
`build/words.json`, `build/segs.json` + `segments/*.job`, `footage/FOOTAGE_LIST.md`, `research/FACT_SHEET.md` (never-say),
QUALITY_SYSTEM section 5, CLAUDE.md Rules. Every questionable film window was frame-checked again (3 frames per window: start, middle, end).
Times are absolute video seconds. "+x" = seconds from the shot start.

**Result: 25 MUST and 9 SHOULD (34 rows, including 2 cross-chapter MUST rows for c01).**

Four problems come up again and again:
- **The timecode crop is too loose.** The archive.org NPC copies have the burned `RTC` timecode at y = 584-628 of 720. `CROP_TC` keeps rows
  0-630 (c07) or 0-640 (c06), so the timecode stays on screen. You can see it in the rendered c07 s10 and s11.
- **The DVIDS 2015/2019 survivor videos are cut at the wrong second.** Their FOOTAGE_LIST timings are 1-2 s off: windows open on an anchor,
  a logo card, a misspelled lower third or a painting, and three labels say "roses" over a talking head.
- **Two windows put never-say numbers on screen:** "1,196-man crew, only 31 alive" (c08 s08) and "ONLY 317 SURVIVED! / 880 Men Died" (c08 s10).
- **Two cards land too late to read before the cut** (c09 s16 "8", c08 s05 "THE RECORD").

What passed:
- Every `@word` cue resolves inside its own shot.
- Every number card (90+, 50+, 1,195/879/316, 2, ONLY 1, 1968, 1975, 56, SEC. 545, 72, 14, 13, 81, 18, 1) lands on its word.
- Reuse: no window repeats within 3 min, and no picture is used more than 3 times, except the roses clip (c09 s19, below).
- Sensitive wording is always attributed: "Congress later found (2000)" on every escort, Nimitz/Spruance, "only captain" and stigma claim; "the verdict was never formally overturned" in c08 s22; the Feb 1946 quote is verbatim (fact 72). Shark numbers never appear.
- McVay's death is shown only as his ship (c07 s30).
- Harold Bray appears only in official DVIDS stills and the NHHC 2018 quote.
- Jaws is named only and never shown. There is no Petrel footage and no picture of the dead (except c08 s08, below).
- Ending: the closing question (s31) comes before the last line (s33), and the last line repeats the hook line.

## c06 Found by Accident

| ch:shot | problem | MUST/SHOULD | concrete fix |
|---|---|---|---|
| c06 s07, s12, s16, s17 | The burned `00:12:07:14 RTC` timecode is visible: `CROP_TC = "1138:640:71:0"` keeps rows 0-640, and the timecode sits at y 584-628 (ia_NPC_2649, ia_NPC_1940). | MUST | `shots_c06.py`: `CROP_TC = "1008:567:136:0"` (16:9, ends 17 px above the timecode). |
| c06 s16 | "onto the wings" plays over the inside of the waist blister and a lagoon shoreline (ia_NPC_1940 ss72). No wing is shown, and the timecode is visible. | MUST | `F("nara_78371", 46.0, ILL + "U.S. NAVY FILM, 1945 · A FLYING BOAT'S WING OVER THE OPEN SEA")` (wing float over the deep-blue sea, no crop). |
| c06 s06 | "He had found them by accident" plays over a ship's long wake from the air (nara_78371 42-44.5): it reads as finding a ship. It is also the same shot as the new s16 (46 s), 24 s later. | MUST (with s16) | `K(F("nara_79321", 345.0, ILL + "U.S. NAVY FILM, 1945 · THE OPEN SEA FROM A FLYING BOAT"), …same lines…)`. Empty open sea; c05 s06 used 326-331.7, so this window is new. |
| c06 s02, s13, s38 | The labels are over 93 characters (94 / 97 / 94). | MUST | s02 `ILL + "A PV-1 VENTURA, THE PATROL BOMBER TYPE GWINN FLEW, c.1943 (U.S. NAVY / NHHC)"` (91). s13 `ILL + "U.S. NAVY FILM · A PBM FLYING BOAT (NOT A PBY) LANDS ON THE OPEN SEA, 1945"` (89). s38 `ILL + "U.S. NAVY FILM · JAPAN SIGNS A SURRENDER ON USS PORTLAND, 2 SEP 1945"` (83). |
| c06 s03 | The label says "THE OPEN SEA", but the frame shows ships' wakes far below. | SHOULD | Label: `ILL + "U.S. NAVY FILM, 1945 · A SHIP'S WAKE FAR BELOW A FLYING BOAT"`. |
| c06 s10 | "reached them that afternoon": ia_NPC_16244 ss305 is a blurred grey smear for its first 2 s. | SHOULD | `ss=310.0` (the PBY taxis and lifts off, readable). |
| c06 s19 | "Her captain, Graham Claytor" (lower third) sits over near-black silhouettes of unidentified men, which reads as if one of them is Claytor. | SHOULD | `LT(F("nara_79345", 254.0, ILL + "U.S. NAVY FILM · A DESTROYER ESCORT AT SEA, AUG 1945"), "HER CAPTAIN", "LT CDR W. GRAHAM CLAYTOR JR.", at=0.2)`. That makes 3 uses of the DE shot: c03 s22 at 240, c06 at 456, c09 s29 at 847, all gaps over 3 min. |

## c07 The Court-Martial

| ch:shot | problem | MUST/SHOULD | concrete fix |
|---|---|---|---|
| c07 s10, s11 | The `00:10:34:13 RTC` timecode is visible under the label in the rendered segments (ia_NPC_4796a; `CROP_TC = "1120:630:80:0"` keeps rows to 630). | MUST | `shots_c07.py`: `CROP_TC = "1008:567:136:0"`. This also covers s12 and s26. |
| c07 s01 | **Stale segment.** `segments/c07_s01.mp4` still holds the old job: the McVay Guam photo (`nara_148728704`, its 3rd use) with the old label "…TALKS TO CORRESPONDENTS…". The shot list says ia_NPC_8708 ss173 (Nimitz). | MUST | Run `build/clean_stale.py` (it removes c07_s01.mp4 and its .job) before `render_all.sh`. Window 173-175.6 frame-checked: officers at the rail, then the ladder. It is the only stale segment in c06-c09. |
| c07 s12 | ia_NPC_15446 ss137 runs into the 2:20 white flash (FOOTAGE_LIST "avoid"): the last ~1.2 s are blank white, as the tile shows. | MUST | `ss=181.0` (low submarine hulls on still water, 180-196; sharp). Keep the label. |
| c07 s15, s17 | The third card's small line "HIS TESTIMONY, PARAPHRASED · CONGRESS (2000)" is clipped at the card's right edge ("CONGRESS (20"). | MUST | `C3 small="PARAPHRASED · CONGRESS (2000)"`. |
| c07 s06, s14 | The labels are over 93 characters (102 / 100). | MUST | s06 `ILL + "U.S. NAVY FILM · SAILORS AND MARINES IN RANKS ON USS PORTLAND, SEP 1945"` (86). s14 (with the SHOULD below) `ILL + "U.S. NAVY FILM · CONNING TOWER OF I-402 AT KURE, 1945 (NOT HIS I-58)"`, or keep nara_79867 with `ILL + "U.S. NAVY FILM · CONNING TOWER OF I-400 (NOT HIS I-58), AUG 1945"` (79). |
| c07 s14 | "Mochitsura Hashimoto, brought from Japan": nara_79867 ss53 is a soft blue blur. | SHOULD | `F("ia_NPC_15446", 97.0, ILL + "U.S. NAVY FILM · CONNING TOWER OF I-402 AT KURE, 1945 (NOT HIS I-58)", crop=CROP_TC)` (the "1402" tower, 96-100, the strongest shot in that list). |
| c07 s24 | "McVay went back to duty": ia_NPC_8708 ss317 is blown-out white. | SHOULD | Delete the s24 tuple. The s23 case board (its card already reads "McVAY RESTORED TO DUTY") then runs 601.6-606.7 (5.1 s, under the 6 s cap). |

## c08 Fifty-Five Years

| ch:shot | problem | MUST/SHOULD | concrete fix |
|---|---|---|---|
| c08 s03 | "For millions of people, that speech was the first…" plays over a 2020 chief talking to camera, with a DVIDS lower-third swoosh and the burned name "Raymond Barrett, Chief Mineman" (dvids_vid_760743 ss68.5). | MUST | `F("dvids_vid_420971", 37.0, "A SURVIVOR'S NAMEPLATE: USS INDIANAPOLIS (CA-35) · U.S. NAVY VIDEO, 2015 (DVIDS)")`. The plaque "CLEATUS A. LEBOW … USS INDIANAPOLIS (CA-35)" fills 37.0-39.7 and shows the name being spoken. |
| c08 s05 | "QUINT: JUNE" is cued `@dates` (+0.20), 1.14 s before "June" (+1.43). "THE RECORD: 30 JULY 1945" (`@June`) is on screen only 0.67 s before the cut. | MUST | Lines: `"QUINT: JUNE" at "@June"`, `"THE RECORD: 30 JULY 1945" at 1.6`. Then s06 key `"He puts eleven hundred men|+0.3"`: the cut moves to 650.33, s05 becomes 2.43 s, and `@eleven` stays inside s06 at +0.14. |
| c08 s08 | dvids_vid_420971 ss304.5 opens on a b/w flag-draped burial-at-sea photo (the tail of 5:00-5:03), then burns in "Of the Indianapolis' original 1,196-man crew, only 31 are still alive today" (never-say 1,196, and a wrong survivor count), then fades to black. | MUST | `P("dvids_img_6673183", "A SAILOR AT THE USS INDIANAPOLIS MEMORIAL, INDIANAPOLIS, MAY 2021 · U.S. NAVY (DVIDS)", "in", [0.5, 0.45])` (unused; c09 s17 uses another photo from that visit, 138 s later). |
| c08 s10 | dvids_vid_719008 ss60.2 shows the posters "ONLY 317 SURVIVED! / 880 Men Died" (never-say 317) for 1 s, then a blue underwater glow that reads as the sinking. Both sit under "HUNTER SCOTT". | MUST | `K(P("cm_USS_Cecil_J_Doyle_DE_368_war_diary_1_5_August_19", "A PAGE OF THE WAR DIARY OF USS CECIL J. DOYLE, AUGUST 1945 (U.S. NAVY / NARA)", "in", [0.5, 0.35]), …same lines and kicker…)`. A record page suits a school history project. Its only other use is the c06 s24 board background, 196 s earlier. |
| c08 s11 | Lebow (dvids_vid_420971 ss41) has the burned DVIDS lower third with the typo "Fire Contolman" through +2.4, on top of our own label. The clean interview ends at 44 (a portrait follows). | MUST | `F("dvids_vid_719008", 22.0, "A USS INDIANAPOLIS SURVIVOR, INTERVIEWED 2015 · U.S. NAVY (DVIDS)")` (22.0-24.5 is a clean interview, with no graphic). |
| c08 s12 | dvids_vid_719008 ss21.0 opens on the All Hands "ah" logo card. | MUST | `F("dvids_vid_719008", 92.0, "SURVIVOR CLEATUS LEBOW, INTERVIEWED 2015 · U.S. NAVY (DVIDS)")` (Lebow without a lower third. 91.0 is checked clean; frame-check that 94.4 is still the interview). |
| c08 s14 | The label is the 2015 roses, but the first 1.4 s show the All Hands studio anchor (dvids_vid_420942 ss16.5; FOOTAGE_LIST "avoid 0:00-0:15" is about 2 s off). | MUST | `ss=18.0` (roses fill 18.0-21.0). |
| c08 s25 | "voted them the Congressional Gold Medal": the label says "SAILORS GIVE ROSES…", but dvids_vid_420971 ss217 is survivor Lyle Umenhoffer talking to camera (the roses are not in 216-228). | MUST | `F("dvids_vid_618346", 214.0, "MARINE SURVIVOR EDGAR HARRELL IS HONOURED, KENTUCKY, 2018 · U.S. MARINE CORPS (DVIDS)")` (an officer pins an emblem on his lapel; unused source; keep the K lines and the "VOTED 2018 · PRESENTED 2020" kicker). |
| c08 s01, s02 | "Seven years later came the film… Jaws" (1975) plays over a 2018 two-carrier strike group, the same formation shown three times in 110 s (s01, s02, c09 s02). | SHOULD | s01 `ss=36.0` (sun glitter, ships only as silhouettes, 36-40). Keep s02. |

## c09 The Last Man

| ch:shot | problem | MUST/SHOULD | concrete fix |
|---|---|---|---|
| c09 s02 | dvids_vid_640884 ss4.2 opens on black (the fade-in ends at ~5.0; the tile is black). | MUST | `ss=5.0`. |
| c09 s15 | dvids_vid_1010719 ss0.0 opens dark and out of focus (fade-in). The NHHC caption "Voice of: Rear Adm. Sam Cox" and a subtitle appear at ~2.9 s, at the end of the 2.7 s shot. | MUST | `F("dvids_vid_719008", 0.6, "THE USS INDIANAPOLIS MEMORIAL WALL OF NAMES · U.S. NAVY VIDEO, 2019 (DVIDS)")` (0.6-3.3 is a clean wall; a dissolve starts at ~3.4). |
| c09 s16 | The "8 · THE LAST MEN BURIED AT SEA" card lands `@eight` at 799.03, and the cut comes at 799.40, so it is on screen for 0.38 s. | MUST | s17 key `"buried at sea, whose families may never|+1.1"`. The cut moves to 800.53, in the pause after "sea,", so s16 becomes 5.93 s and the card holds 1.5 s over "buried at sea". `@families` (801.31) stays in s17. |
| c09 s19 | "The reunions grew smaller": the label says roses, but dvids_vid_719008 ss73 opens on Lebow (1 s). The roses here are the same footage as c08 s14 (125 s earlier, under 3 min) and c01 s12. | MUST | `P("dvids_img_5863327", "SURVIVOR DICK THELEN AT LCS 17'S COMMISSIONING, BURNS HARBOR, OCT 2019 · U.S. NAVY (DVIDS)", "in", [0.5, 0.4])` (unused; one of the last survivors, 2019). |
| c09 s21 | The label says "A SHIP'S BOAT IN HEAVY SWELL", but nara_79345 224.5-229.8 shows grey sky and a twin-boom fighter silhouette, and nothing proves "helping to save eighteen of his shipmates in the water". | MUST | `N(F("ia_NPC_11032", 246.0, ILL + "U.S. NAVY FILM · MEN IN LIFE JACKETS SWIM TO A RAFT, RESCUE DRILL, FEB 1945"), …same number card…)`. It shows a line of men swimming to a yellow raft. c05 used 227-230.5, 238-242 and 264.3-266, over 450 s earlier. |
| c09 s10, s14, s17, s36 | The labels are over 93 characters (98 / 95 / 97 / 98). | MUST | s10 `"SURVIVOR HAROLD BRAY (LEFT) AT THE USS INDIANAPOLIS REUNION, 20 JULY 2018 (U.S. NAVY / DVIDS)"` (93). s14 `"SAILORS PREPARE A WREATH FOR USS INDIANAPOLIS, MAYPORT, 29 JULY 2022 (U.S. NAVY / DVIDS)"` (88). s17 `"SAILORS LAY A WREATH AT THE USS INDIANAPOLIS MEMORIAL, MAY 2021 (U.S. NAVY / DVIDS)"` (83). s36 `"USS INDIANAPOLIS OFF MARE ISLAND, 10 JULY 1945, SIX DAYS BEFORE SHE SAILED (U.S. NAVY / NARA)"` (93). |
| c09 s25 | "So how did nearly twelve hundred men come down to one?" The "1" lands `@one` at +3.15 and the cut comes 0.45 s later. The film (ia_NPC_8708 ss342) is washed out. | SHOULD | s26 key `"Because the ship sailed alone|+0.5"`. The cut moves to 832.88, so "1" holds 0.93 s, and `@sailed` stays in s26 at +0.26. |
| c09 s34 | The end screen shows two near-identical photos (s34 `nara_505631723` and s36 `nara_148727930`, both off Mare Island on 10 Jul 1945, same angle), 4 s apart. | SHOULD | s34 `P("cm_NH_53230", "USS INDIANAPOLIS AT PEARL HARBOR, c.1937 (U.S. NAVY / NHHC NH 53230)", "out", [0.5, 0.5])` (3840 px; its only other use is a small c07 case card, 300 s earlier). The end screen stays three slow "out" moves, calm. |
| c09 s27 | The same claim has two sources: the s27 kicker says "BECAUSE · NAVY COURT OF INQUIRY", while board card W2 says "BECAUSE · NHHC" (s28, s30). | SHOULD | `W2 tag="BECAUSE · NAVY COURT OF INQUIRY (NHHC)"`. |

## Cross-chapter (same windows in c01; for critic A or the c01 owner)

| ch:shot | problem | MUST/SHOULD | concrete fix |
|---|---|---|---|
| c01 s16 (44.1) | It uses the same dvids_vid_420971 window as c08 s08 (304.4): the burial-at-sea photo frame, then the "1,196-man crew, only 31 alive" text, then black. | MUST | Frame-check it and move it off 304-312 (for example `P("dvids_img_6673182", …)`, another photo from the 2021 memorial visit). |
| c01 s12 (31.0) | It uses the same dvids_vid_420942 window as c08 s14 (ss16.3): it opens on the All Hands anchor. | MUST | `ss=18.0`. It then shares 18-21 with c08 s14, 650 s apart (2 uses, allowed). |
