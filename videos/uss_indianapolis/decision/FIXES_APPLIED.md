# Decision sheet: critic defects applied (2026-12-08)

Sources: `critic1.json`, `critic2.json` (global + per-pick defects), `picks.json`, `research/FACT_SHEET.md`.
Changed: `lemo/common/acr1.js`, `lemo/indy-{plan,tele,route,top,sink,bars,board,case,count}/scene.js`, `lemo/SCENES.md`,
`decision/moments.py`, `lemo/framecheck/jobs.json` (+24 `pick_mXX` jobs). Pages rebuilt (`build_pages.py`), every picked still
re-rendered and looked at. Frame check: 43 jobs, 0 problems (`lemo/framecheck/REPORT.txt`). Nothing committed.

## Global

| Defect | Fix |
|---|---|
| Red X / crosses for the dead or the sinking (m16, m21, m23, m22 B, m15 B) | `indy-route` `xs` is now a navy ring with a cyan core, label in ink (red never allowed). `indy-tele` dates are dots (cyan; red only for the one point), line is ice, not red pen. `through()` (kamikaze) deck mark is a ring, not an X. Survivor marks: Bray's dot/label stay red as the one point, 316 lit marks in m17 unchanged. |
| ANIMATION kicker missing (m01, m02, m03, m06, m07, m15, m21; m13/m16 added too) | Added to every one (tele: in the `ph` line). |
| Attribution: escort, intelligence, Underhill, Congress findings | m10 head is now "WHAT CONGRESS LATER FOUND (2000)", both finding cards tagged "CONGRESS LATER FOUND (2000)"; "THE ROUTE WAS NOT SAFE" removed. m09: "OFFICERS AT GUAM JUDGED ONE NOT NECESSARY" (contested, fact 25) replaced by "THE ROUTE WAS JUDGED LOW-RISK · SOURCE: NAVY COURT OF INQUIRY" (fact 24, confirmed). m24 tag "CONGRESS LATER FOUND (2000)". |
| Exoneration read as an overturned verdict (m21) | Label now "A LAW SAYS HIS RECORD" + serif quote "should now reflect that he is exonerated" + "PUBLIC LAW 106-398, 2000"; 2001: "THE NAVY PUT THOSE WORDS IN HIS FILE"; big red line "THE VERDICT WAS NEVER FORMALLY OVERTURNED" (50 px) as the one red point. Red EXONERATED stamp removed from m21 B too. |
| Ship drawing: kamikaze side; 2nd torpedo position | m05 sub "A SUICIDE PLANE · PORT QUARTER, AFT (THE HIDDEN SIDE) · 9 KILLED"; kickers say "VIEW FROM STARBOARD" (no "STARBOARD SIDE" that could read as the hit side). `HITS.t2` moved x 440 (turret 2) -> x 398 (under the forward part of the bridge); ROOMS re-cut so FUEL TANKS (378-414) and FORWARD MAGAZINES (414-515) sit next to it; top view fan 440 -> 398. |
| "29 JULY" on screen | m12 title "NIGHT OF 29–30 JULY 1945"; hit cards say "30 JULY 1945, JUST AFTER MIDNIGHT" (m02, m13, m14, m16). |
| Assembled Little Boy behind "half the uranium" (m07) | Background is now the ship at Mare Island, July 1945 (NARA 148727932). |
| Photo reuse / misuse | Saipan 1944 combat photo no longer used as "sea" (m15, m20 -> plain sea cropped from NARA 505631723, made by moments.py). McVay-at-Guam photo removed from m18 (Washington court-martial -> 1933 general plans) and m10 B; only m21 uses it, captioned. CA-35 10 July 1945 photo only on m04 + m24 (bookend, 2 uses); m10 -> Mare Island 148727934, m16 B -> 148727932, m19 -> NH 53230 (c.1937, captioned). |
| Bug found: DVIDS photos never loaded | moments.py stems were `dvids_ima_*`, files are `dvids_img_*`: Bray (m23), memorial (m17), reunion fell back silently to a film stand-in. Fixed; `PH()` now warns on a missing photo. |

## Per pick

| Pick | Defect | Fix |
|---|---|---|
| m01 A | Canister label could read as pointing at the funnel/mast | Leader routes along the hull (elbow) then up to the label at the right; no line through the tripod. |
| m02 B | Hits must animate in | They do (at 0.9 / 1.5 s); kicker with ANIMATION + date. |
| m03 B | "Close to 900" hard edge; card runs into bottom 10 % | Bar fades out from 800 (`soft`); sheet 760 px tall (ends y 830). |
| m04 B | Kicker | "THREE THREADS" under the head (new board `kicker`). |
| m05 A | Date twice | Date only in the title; sub carries the port quarter / hidden side. |
| m06 A | Leaders cut sub-labels; canister sub touched the bridge | Leaders stop below the label block; canister label moved up/right with an elbow leader. |
| m07 A | Empty lower half; Little Boy photo | Sheet 640 px; Mare Island photo. |
| m08 A | Title over coastlines; SF label on the coast | Solid paper plate under the title band; SF label moved into open sea above the track; track navy, red only Pearl Harbor. |
| m09 A | Unattributed escort claim; Leyte dot on the island | Wording above; dot moved to Leyte Gulf (125.55E 10.75N), label "LEYTE GULF". |
| m10 A | Underhill not on screen; our own verdict | Card "24 JULY 1945 · USS UNDERHILL: SUNK BY A KAITEN SUICIDE TORPEDO FROM SUBMARINE I-53 · FOUR DAYS BEFORE SHE LEFT GUAM" (never I-58); new `wide_at` pulls the camera back so all three cards are seen; still at 4.7 s. |
| m11 A | Zigzag label far from the line, thin, low contrast | Label on the line (y 800) in ice; dashes 5 px, full opacity. |
| m12 A | 29 July | Title as above. |
| m13 A | No bow beat; red on tracks/title; no POSITIONS APPROXIMATE | Hit tracks ice, red only on the two hit points; "1: TORE AWAY HER BOW" (with a pulse) and "2: FURTHER AFT · NEAR A FUEL TANK AND A MAGAZINE" under the hull; "SIX FIRED · TWO HIT" in ice; kicker adds POSITIONS APPROXIMATE. |
| m14 A | Timeline panel over the hull; unlabeled dots | Clock bar lowered (y 900) on a see-through plate; under-water ghost stops above it; dots labelled HITS / LISTING / BOW DOWN / GONE; "GONE · ABOUT 12 MINUTES AFTER THE FIRST HIT" no longer repeats the title. |
| m15 A | Kapok bar false precision; Saipan photo | Bar fades from day 2 to day 3; plain sea background; ANIMATION. |
| m16 A | Red X SUNK | Navy/cyan ring "SUNK 30 JULY, JUST AFTER MIDNIGHT · POSITION APPROXIMATE", label clear of the ghost leg; red only "DUE AT LEYTE 31 JULY". (m16 B: "THE MESSAGE ABOUT HER: GARBLED, NEVER DECODED".) |
| m17 A | Summary line too small | 38 px Oswald 700; real memorial photo now loads. |
| m18 A | Context; McVay photo for another event | Kicker "COURT-MARTIAL, WASHINGTON NAVY YARD, 3–19 DEC 1945 · THE COURT'S VERDICTS, NOT OURS"; plans background. |
| m19 B | Single-dot timeline | Dropped (`strip: false`); photo NH 53230 captioned "THE SHIP HE SANK ... c.1937". |
| m20 A | Saipan background | Plain sea crop. |
| m21 A | See global | Plus photo dimmed to 0.5 and a dark band behind all timeline text. |
| m22 B | Note over an islet; red three times; no war grave | Notes moved to open sea; track navy, ring for the 1945 position, red only "FOUND DOZENS OF MILES AWAY"; sub "... · A WAR GRAVE". |
| m23 A | X marks on Bray's timeline; text over faces | Dots; photo dimmed to 0.6 with a dark band behind the timeline; real Bray 2023 photo now loads; caption stays in the top band. |
| m24 B | Attribution size/year | Tag "BECAUSE · CONGRESS LATER FOUND (2000)"; "AS THE SURVIVORS SAID" tag 30 px. |

## Open (owner)
- Paper Natural Earth maps vs the locked Blue Marble map kit (critic 2, global 7): owner decision.
- Re-check Harold Bray is alive before upload.
- `sheet.html` was not rebuilt (run `make_sheet.py` if the sheet should show the new stills).
