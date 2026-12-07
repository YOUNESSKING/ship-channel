# USS Cole: delivery (2026-12-07)

**Download (one folder): https://gofile.io/d/JW4Zerpx**

| file | md5 (checked against Gofile) |
|---|---|
| uss_cole_full_v4.mp4 (master, 1080p30, 665 MB) | da438ea04095d8d1c395f99a145d6abc ✔ |
| T1_26_years.jpg | 5c30f7091d42c33192527c34c2679bb8 ✔ |
| T2_no_verdict.jpg | bf813c378fb03ad825457d213a3057b9 ✔ |
| T3_saved_4_days.jpg | 41230ea2d59a46bb9fa928025c8f3eee ✔ |

## Facts about the master
- **Length:** 14:38 (878.3 s), including a 12 s end screen. The title question is spoken at 0:45, the answer ("So why did it take twenty-six years? Because...") at 13:30.
- **Loudness:** -14.0 LUFS, true peak -1.5 dBTP, LRA 2.1 LU. Sound lock OK (static + render): 28 cues, all within 3 frames; no recording used more than 3 times; no drone or waves bed; no explosion sound over the blast, the damage or the dead (the blast gets a music silence); no sound on cuts.
- **Screen mix:** animation 34 %, film 21 %, text 21 %, photo 17 %, map 6 %. At least 1 in 4 shots animated in every chapter. 9 animation looks (cutaway, side profile, paper charts, evidence board, telestrator timeline, case file, memorial count, light table, dawn silhouette); 13 pre-rendered 3D maps (no live WebGL).
- **QA:** `check_video.py --listen` 0 fail, 0 warn (re-run after every fix round, before each re-render); blank-film gate 0/147; frame check 77/77 scenes clean.
- **Critics:**
  - pre-render words-vs-picture critic: 31 MUST, all fixed before the first render; 92 film windows re-checked frame by frame (38 fixed)
  - round 1 on v1: 5 critics, first 2 min 7 / 7.5, chapters 6.5-7.5; ~60 MUST fixed (`CRITICS_r1.md`)
  - verification critic on v2: first 2 min 7.5, whole 7; 47/61 fixed, the open and new items then fixed in v3/v4 and spot-checked on the final master
- **Legal wording:** Abd al-Rahim al-Nashiri is always "accused" / "prosecutors say"; "He has pleaded not guilty"; "He is presumed innocent. There is no verdict." The CIA material is attributed to the Senate Intelligence Committee; the captain's findings always come with both halves; the plea deal is labelled as a New York Times press report. No news footage, no courtroom sketches, no picture of him, no faces of the attackers.

## Packaging (`PACKAGING.md`)
- **Titles (vidIQ):**
  - 96: "The USS Cole Was Saved in 4 Days. The Trial Took 26 Years." (recommended)
  - 92: "Why the USS Cole Bombing Took 26 Years to Reach a Jury"
  - 89: "The USS Cole Bombing Trial Finally Started, 26 Years Late"
- **Thumbnails:** T1-T3 for Test & Compare (sidebar-size checks in `thumbnails/*_168.png`).
- **Description:** credits in `full/CREDITS.md` (CC BY-SA photo authors, Neptune Flux CC BY 4.0, InspectorJ CC BY). Tick "altered or synthetic content": Yes.

## Spend
- vidIQ: 20 credits (4 title scores). No other paid spend.

## Open issues
- **Re-check the trial status before upload.** The last confirmed press report is 18 Nov 2026 (8 of 20 officers chosen; group questioning due 2 Dec). The hook says "Right now... officers are being questioned for a jury" and c09 says "By mid-November, eight had been chosen". If a full jury is seated or a verdict lands, re-voice those lines.
- The only real video of the damage and of the Blue Marlin voyage (2000) exists at 512x288; it is used for the real event only, labelled "LOW-RES".
- Guantánamo courtroom b-roll exists only in SD (2011-2014); it now fills the frame (no off-centre pillarbox).
- "Twenty-seven times before" is kept (fact-check A: CRS counts refuelling stops, not ships), although one critic preferred "27 ships".
- The Blue Marlin route around the Cape of Good Hope is the plan reported by defense officials (CNN / AP, Nov 2000); the map is labelled "ROUTE AS REPORTED".
- No public-domain photo of the explosion, of the commissioning or of the Ingalls repair exists; the blast is a schematic animation.
