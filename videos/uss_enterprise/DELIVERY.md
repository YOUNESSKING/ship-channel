# USS Enterprise (CVN-65): delivery

**Download v2 (one Gofile folder, re-uploaded 2026-12-16):** https://gofile.io/d/fEaAGjkr  
(first v2 upload, 2026-12-04: https://gofile.io/d/DK75FWVy)  
(v1, before the animation pass: https://gofile.io/d/9zTcwo2E)

| file | md5 (local = Gofile) |
|---|---|
| uss_enterprise_full_v2.mp4 (master) | `429284e746cf776ffd506cbc3deb4e95` MD5 OK |
| T1_1p3_billion.jpg / _168.png | `84c89260e17138438f8b38116e966f4e` / `c2d5b6cd445af4ea28a7e204deba27e6` OK |
| T2_14_years_waiting.jpg / _168.png | `2b42e18a4fd726ee7bd6e8d7410915fc` / `782d651ae85f78fb9ae7983fbd72ec83` OK |
| T3_8_reactors.jpg / _168.png | `2fde0cd90c4b3ebcc3e2221d829a057e` / `904ce24969e90e49fd523c8dbac110f1` OK |
| CREDITS.md, MANIFEST.md, CRITIC_LOG.md | `028daf75…`, `55d9963b…`, `dcf99b9a…` OK |

(_168.png = sidebar-size check of each thumbnail.)

## The master
- 14:06 (846.0 s: 834 s narration + 12 s end screen), 1920×1080, H.264 30 fps, AAC stereo.
- Loudness: **−14.0 LUFS**, true peak −2.3 dBTP, LRA 1.9 LU (full-master floor 1.7). Sound lock (`check_sound_lock.py`): OK, 9 big beats ≥ +1 LU over speech, 41 cues within 3 frames, every cue silent by its shot end, no drone/waves bed.
- QA: `python3 tools/qa/check_video.py videos/uss_enterprise/full --listen` → **0 fail**, 3 warn (three 1.45-1.47 s cuts: two fire-film action cuts and the two-word "A LAWSUIT" card).
- First frame is a map (flight down to Mobile). Labels on every film/photo; ILLUSTRATIVE where the picture is not this ship/event.

## v2: owner feedback + animation pass (2026-12-04)
- Photos: green-shirt photo removed; Saigon is now a sharp 3D map (3 shots, air-cover and helicopter-lift routes); the reactor plan is no longer reused, side-profile views replace it.
- New animations (owner picked ideas 1, 2, 3, 5, 6, 7, 10, A, B, C): side profile (fit / 8 vs 2 / defuelling), the bill, radioactive steel (old style kept, owner), Trench 94, inflation blocks, recap light table, two methods on the world map, bidding-fight case file.
- Styles chosen by two critics per moment (owner: "let the critics choose"): investigation case file, Swiss paper bill and bar charts, dawn silhouettes for 8 vs 2, money blocks, light table, telestrator timelines over real photos; reactor plan, evidence board, world map, cutting and trench kept.
- Photos used inside animations are now credited in CREDITS.md.
- Sound lock OK, 41 cues, 9 big beats ≥ +1 LU; QA 0 fail, same 3 warnings.

## Critics (first 2 minutes)
| round | critic A (retention) | critic B (story/accuracy) |
|---|---|---|
| 1 | 6.5 | 6.5 |
| 2 | 7.5 | 7.0 |

Every round-2 note was fixed before the final render (see CRITIC_LOG.md). No round 3 was run on the final cut.

## Packaging
Titles (vidIQ, 20 of the 30-credit cap used): 94 "The Navy Spent 14 Years Figuring Out How to Scrap This Carrier" · 90 "8 Reactors, 14 Years, $1.3 Billion: The End of the USS Enterprise" · 89 working title. Thumbnails T1-T3 for Test & Compare (PACKAGING.md). YouTube: tick "altered or synthetic content" = Yes. Description credits: see CREDITS.md (Zabriskie CC BY 4.0, InspectorJ and brunoboselli CC BY 4.0).

## Changes made after the critics, during the mix
- Three big sound beats were too quiet under speech. "DISPUTED" and "$1.3 billion total" now use the charges_a recording (its 3rd use); the "more than doubled" sound was dropped, and the number card carries that moment.
- Ending: the music now lifts +12 dB after the last word (SBR used +8), and the bed's own fade is 1.5 s. Earshot had flagged the fade-away ending as too quiet.

## Open issues for the owner
1. **Music presence / voice tone (owner-locked, not changed):** earshot hears music in about 59% of 5 s windows and the voice is bright at 5-7 kHz. Both follow from the locked music ratio and voice chain.
2. **End-screen lift +14 dB** (was +12; earshot still flagged the ending) is stronger than SBR's +8. Listen to the last 12 s.
3. **No public-domain video of the 2026 tow exists.** The tow is shown with a map and the one USACE still.
4. **No Nimitz or JFK footage:** those lines run over Enterprise film labelled ILLUSTRATIVE.
5. **The ship drawings are schematic line art, not a traced plan.** They are labelled SCHEMATIC, and the reactor positions are approximate.
6. **85 Commons files are listed for manual download (FOOTAGE_LIST.md).** None of them is in this cut.
7. **"FUEL OUT BY 2017"** runs over the 2017 Newport News decommissioning ceremony, labelled ILLUSTRATIVE.
