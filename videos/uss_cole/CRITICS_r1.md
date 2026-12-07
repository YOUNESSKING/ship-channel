# Critic round 1 (2026-12-07, master v1, 14:46)
Scores: first 2 min 7 (retention editor) / 7.5 (story); c01 7.5, c02 7, c03 7.5, c04 7, c05 7, c06 6.5, c07 7, c08 7, c09 7.5.
Legal / sensitivity: all five pass (al-Nashiri always accused, presumed innocent shown, findings attributed, no Guantánamo picture for the CIA prisons, no sound over the dead). Reports: `full/critics/*/CRITIC*.md`.

## MUST fixes taken (summary; about 60 rows)
- Hook: title question 48.0 -> 45.4 s (hook pauses 0.12 s); "NOT GUILTY" -> "PLEADED NOT GUILTY · HIS PLEA, 2 NOV 2026 · NO VERDICT"; hole close-up on "40 ft wide", wide photo later; courtroom shot cropped (no white wall); timeline photo labelled; roadmap cards 1.3x bigger, centred, ticked on their phrases.
- Ship résumé: the namesake line cut from the first 2 min; Lippold as kinetic type (no clash with the source label).
- Labels: every burned-in label <= 93 characters (three ran off the frame); "LOW-RES" shortened; Blue Marlin dates "END OF OCT 2000"; "APR 2002".
- Pictures: harbour-light camera date cropped; portraits neutral B&W, eyes in frame; smoke drill after "no fire broke out" replaced by real Cole film; "fuel" now the Cole refuelling at sea (2015, ILLUSTRATIVE); Blue Marlin photo/film order matches the words; Cohen push on his face; talking head under "WHO DID THIS?" replaced by the Hall of Heroes plaques.
- Reuse: no July 2025 Guantánamo film before the 13:20 reveal; judge's chair, counsel tables, Camp Justice sign, walkway and the 2020 aerials no longer repeat within 3 min (new windows / other sources); ELC 2011 film cropped (no one-sided black bar).
- Cards: "40 × 60 FEET" as a big number; "NO FIRE" off the burst; al-Badawi card from frame 1; "AL-NASHIRI" big; SSCI tag shortened, "A GUN AND A POWER DRILL" big; Camp Justice / SSCI backgrounds dimmed 0.78-0.8; "THE GENERAL'S CONVICTION THROWN OUT, 2018 · BY A FEDERAL JUDGE".
- Survivors: the group photo under "supported the deal" removed (implied all backed it); the named survivor (Abney) then the ship at the pier.
- c09: map banner "NOVEMBER 2026 · LAST REPORTED"; 28 / 17 / 11 as big numbers on the memorial; light table pushes into each card; eras text moved out of the top-right corner; the end screen no longer repeats the 2020 aerial.
- Maps: Norfolk / Aden cameras inside their tiles (no tile edge), Aden pin out of the bottom 10 %, the two ship-group pins merged.
- Lift: a visible sea level in the paper theme.
- Kept on purpose: "Twenty-seven times before" (fact-check A chose "times": CRS counts stops, not ships).

After the fixes: `check_video.py` re-run BEFORE the re-render: animation 34, text 21, film 21, photo 17, map 6 %, every chapter >= 1 in 4 animated; frame check 77/77 clean; blank-film gate in the render chain.
