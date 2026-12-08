# USS Indianapolis: fixes for pre-render critic B (c06-c09)

Date 2026-12-08. Files changed: `build/shots_c06.py` ... `shots_c09.py`, `build/used_c04_c06.json` (c06 rows), `build/used_c07_c09.json`.
Shot numbers are the critic's (before the changes). After the edits: `PRERENDER=0 make_chapters.py` = pacing OK, 0 TIMING lines.

## MUST (25)

| critic row | change |
|---|---|
| c06 s07, s12, s16, s17 timecode | `CROP_TC = "1008:567:136:0"` in c06. Also applied to the same loose crop in c08 s18 (ia_NPC_15446), c08 s23 and c09 s31 (ia_NPC__5211), which used `1120:630:80:0`. Frame sheets: no timecode left. |
| c06 s16 no wing | `F("nara_78371", 46.0, ILL + "U.S. NAVY FILM, 1945 · A FLYING BOAT'S WING OVER THE OPEN SEA")`, no crop. |
| c06 s06 accident over a wake | `K(F("nara_79321", 345.0, ILL + "U.S. NAVY FILM, 1945 · THE OPEN SEA FROM A FLYING BOAT"), …)`, same lines. |
| c06 s02, s13, s38 labels > 93 | Labels as given (91 / 89 / 83). |
| c07 s10, s11 timecode | c07 `CROP_TC = "1008:567:136:0"` (covers s10, s11, s12, s14, s26). |
| c07 s01 stale segment | Stale c06-c09 outputs removed (see below). The window moved to ss 174.2 (frame check: 173.0 has a hard cut at ~173.5, rail to ladder). |
| c07 s12 white flash | ss 181.0 (sub hulls at Kure). |
| c07 s15, s17 clipped small line | `C3 small="PARAPHRASED · CONGRESS (2000)"`. |
| c07 s06, s14 labels | s06 as given (86). s14 see the SHOULD row. |
| c08 s03 chief + lower third | Picture now: the ship's bell (dvids_vid_420971 ss 52.0) on "For millions of people, that speech was the first time they heard", then the Lebow nameplate (ss 37.3) on "the name Indianapolis." (new anchor). Reason: the plaque is only 2.4 s long (37.0-39.47, then the lower-third interview), too short for the even split; on the name it proves the words. |
| c08 s05 QUINT cue | `"QUINT: JUNE" at "@June"`, `"THE RECORD: 30 JULY 1945" at 1.6`; s06 key `"He puts eleven hundred men|+0.3"`. |
| c08 s08 1,196 / 31 alive text | `P("dvids_img_6673183", "A SAILOR AT THE USS INDIANAPOLIS MEMORIAL, INDIANAPOLIS, MAY 2021 · U.S. NAVY (DVIDS)", "in", [0.5, 0.45])`. |
| c08 s10 ONLY 317 poster | `K(P("cm_USS_Cecil_J_Doyle_DE_368_war_diary_1_5_August_19", …, "in", [0.5, 0.35]), …)`, same lines and kicker. |
| c08 s11 Lebow lower third | `F("dvids_vid_719008", 22.0, "A USS INDIANAPOLIS SURVIVOR, INTERVIEWED 2015 · U.S. NAVY (DVIDS)")`. |
| c08 s12 'ah' logo | Lebow 92.0 as given was clean, but the next shot s13 (719008 ss 68.2, not flagged) runs across a hard cut at ~70.3 (Harrell -> Lebow). So: s12 `F("dvids_vid_719008", 67.1, "SURVIVOR EDGAR HARRELL, INTERVIEWED 2015 · U.S. NAVY (DVIDS)")`, s13 K over `F("dvids_vid_719008", 90.8, "SURVIVOR CLEATUS LEBOW, INTERVIEWED 2015 · U.S. NAVY (DVIDS)")` (one Lebow shot 90.3-95.4, no lower third). |
| c08 s14 anchor | ss 18.5 (not 18.0: the anchor cut is at ~17.9, so 18.0 had only 0.1 s margin). The c01 s12 window (18.1) is 651 s away: 2 uses. |
| c08 s25 roses label over Umenhoffer | `F("dvids_vid_618346", 214.0, "MARINE SURVIVOR EDGAR HARRELL IS HONOURED, KENTUCKY, 2018 · U.S. MARINE CORPS (DVIDS)")`, K lines and kicker kept. |
| c09 s02 black open | ss 5.5 (frame at 5.0 is the end of the fade; 0.5 s margin). |
| c09 s15 dark open + NHHC caption | The critic's 719008 ss 0.6 does not work: 0.1-1.0 is a white/grey fade, a dissolve starts at ~3.4, so only ~2.3 s is clean for a 3.07 s shot, and c01 now uses 719008 from 1.1 (note from the c01-c05 fixer). The 1010719 and 420971 walls are no better (caption / burned 1,196 text). Now `P("dvids_img_6673184", "A SAILOR AT THE USS INDIANAPOLIS MEMORIAL, INDIANAPOLIS, MAY 2021 · U.S. NAVY (DVIDS)", "in", [0.22, 0.62])` (unused photo: his hand on the memorial wall; the zoom aims at the hand). |
| c09 s16 "8" card too short | s17 key `"buried at sea, whose families may never|+1.1"`. |
| c09 s19 roses over Lebow / reuse | `P("dvids_img_5863327", "SURVIVOR DICK THELEN AT LCS 17'S COMMISSIONING, BURNS HARBOR, OCT 2019 · U.S. NAVY (DVIDS)", "in", [0.5, 0.4])`. |
| c09 s21 fighter silhouette | `N(F("ia_NPC_11032", 246.0, ILL + "U.S. NAVY FILM · MEN IN LIFE JACKETS SWIM TO A RAFT, RESCUE DRILL, FEB 1945"), …)`. |
| c09 s10, s14, s17, s36 labels | As given (93 / 88 / 83 / 93). No c06-c09 label is over 93 now. |
| c01 s16, c01 s12 (cross-chapter) | Not touched here (c01-c05 owner). c08 s14 moved to 18.5 so it stays clear of the anchor. |

## SHOULD (9): all applied

| critic row | change |
|---|---|
| c06 s03 label | `ILL + "U.S. NAVY FILM, 1945 · A SHIP'S WAKE FAR BELOW A FLYING BOAT"`. |
| c06 s10 grey smear | ss 310.0. |
| c06 s19 Claytor over silhouettes | `LT(F("nara_79345", …, ILL + "U.S. NAVY FILM · A DESTROYER ESCORT AT SEA, AUG 1945"), …)`, at **257.1**, not 254.0: 254.0 runs across a cut at ~256.4 (seen on frames; note from the c01-c05 fixer too). 257.1-261.1 is one shot of the DE. c03 s22 now uses 257.3, 216 s earlier (2 uses, > 3 min). |
| c07 s14 blurred I-400 | `F("ia_NPC_15446", 97.6, ILL + "U.S. NAVY FILM · CONNING TOWER OF I-402 AT KURE, 1945 (NOT HIS I-58)", crop=CROP_TC)` (97.0 opens on the tail of the previous shot). |
| c07 s24 blown-out white | s24 tuple deleted; the s23 case board holds (pacing OK). |
| c08 s01 strike group x3 | The sun-glitter shot is 34.1-40.6 (not 36-40: at 36.0 the cutter jumped to the next shot, the two carriers). ss 34.3 (6.03 s, inside the cut-free stretch). |
| c09 s25 "1" holds 0.45 s | s26 key `"Because the ship sailed alone|+0.5"`. |
| c09 s34 two near-identical photos | s34 `P("cm_NH_53230", "USS INDIANAPOLIS AT PEARL HARBOR, c.1937 (U.S. NAVY / NHHC NH 53230)", "out", [0.5, 0.5])`. |
| c09 s27 two sources | `W2 tag="BECAUSE · NAVY COURT OF INQUIRY (NHHC)"`. |

## Extra fixes from the film window check (see FILM_WINDOWS_B.md)

c06 s12 ss 13.5, s20 344.2, s23 553.7, s25 134.7; c07 s10 5.8, s11 116.5, s18 201.6, s19 211.0 (181 was 5 cuts in 4 s), s24 130.6;
c08 s03 bell 52.0; c09 s18 5.8 (title overlay at 4.5), s27 277.6, s32 1.5 (white flash at ~5.1).

## Stale outputs

**Warning:** a `segs.py 2` render started at 21:19 (pids 4484/4502/4503, before these fixes) is still running from the OLD job list. It re-wrote c07/c08 segments with old jobs after my first clean (removed again on a second pass, 13 files). Every c06-c09 segment it writes from now on is stale: run `build/clean_stale.py` after it ends, before `render_all.sh`.


`build/clean_stale.py` deletes every stale output in all chapters (it found 58, incl. c01-c05 work of the other fixer and in-flight Lemo renders).
I ran a copy filtered to `(l_|p_)?c0[6-9]_*` only: 34 removed (c06 s02 s03 s06 s07 s10 s12 s13 s16 s17 s19 s20 s23 s25 s38, c07 s01 s06 s10
s11 s12 s14 s18 s19 s24 s25 s29, l_c07 s15 s17 s23 s27, l_c08 s06, l_c09 s16 s26 s28 s30). A dry run after that shows 0 stale c06-c09 outputs.
Nothing in c01-c05 was deleted: run `clean_stale.py` itself once the c01-c05 work is final.

## QA (`check_video.py`, after the fixes)

Overall: animation 33 %, film 27 %, text 20 %, map 10 %, photo 10 %. 24 fails, all `three_scene` (maps not yet pre-rendered).
c06 10/39 shots animated (26 %), animation 31 % of screen time · c07 10/29 (34 %), 32 % · c08 7/25 (28 %), 34 % · c09 10/36 (28 %), 34 %.
