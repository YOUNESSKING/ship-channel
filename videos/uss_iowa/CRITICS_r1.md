# Critic round 1 (2026-12-06, master v1)
Scores: first 2 min 6.5 (retention editor) / 6.5 (story); c02 7, c03 7.5, c04 7, c05 6, c06 4, c07 7, c08 6.5.
Sound: all five say it follows the owner rules (no sound on cuts, no beds broken, silent 1989 photos, guns only on firing film).
Sensitivity: Hartwig blame attributed and marked withdrawn everywhere, except the hook cause card (0:42) where "THE OFFICIAL CAUSE:" sits over the Navy quote.

## MUST list (merged, with the fix taken)
| t (s) | problem | fix |
|---|---|---|
| 0:05 | "stand under her nine guns" over a grating, no guns | 2014 Army film of the three 16-inch guns (172 s) |
| 0:35 | "a laboratory in New Mexico" over Missouri film | New Mexico map, Sandia pin |
| 0:39 | tally titled DAHLGREN while voice says New Mexico | title "THE POWDER-BAG TEST, 1990", Dahlgren in the kicker |
| 0:42 | "THE OFFICIAL CAUSE:" over the Navy quote (reads as blame) | head "WHAT CAUSED IT?", Navy card struck through + red "WITHDRAWN, OCT 1991" before Kelso lands; Kelso's full words; cards trimmed to their text |
| 0:48 | "READY, NOT REPAIRED" overstates | "BACK ON THE LIST, NOT REPAIRED" |
| 0:54 / 11:09 | helicopter photo = white sky | hook: tight crop on Turret Two's askew guns (same photo); c08: hose-team photo of Turret Two |
| 1:05 | bags arrive 1 s late | land on "answer" |
| 1:10 | "a law passed in 1999" not shown | "1999 · THE LAW THAT KEPT HER" number over the photo |
| 1:13-1:26 | washed-out 1943 film | sharpest frames from the same reels (77708 385 s, 77499 124 s, 77705 181 s) |
| 1:30 | Porter label over Iowa film; whoosh over no launch | kicker "FIRED BY MISTAKE FROM USS WILLIAM D. PORTER", darker Iowa 1944 film; whoosh removed |
| 1:55 | Harpoon photo for "cruise missiles" | Tomahawk armored box launchers photo (1986) |
| 2:04 | guns drawn late | callouts on "Nine" |
| 2:36 | small car late, "20+ miles" unshown | car on "small"; "20+ MILES" number over the firing film |
| 3:10 | ≈60 on a named-looking 1990 portrait | ≈60 over ILLUSTRATIVE 1950 turret-crew film |
| 3:34 | bridge photo reused after 42 s | museum photo of the turrets (CC BY-SA, Lovemedead) |
| 4:03 | barges text late, film of shells | "SUMMER 1988 / ON COVERED BARGES" on their words over the 1986 powder bags photo |
| 4:34 | moment-after photo 1.8 s | cut earlier ("with the breech...") so it holds ~3.8 s, still silent |
| 4:56 | Dover photo before the homecoming line | memorial photo (Bush among the families); Dover after the map |
| 5:10 | no C-5 on "opened its nose"; Dover pin late | Dover pin from frame 1; C-5 nose-open photo (NARA 6440594) |
| 6:13 / 6:57 / 7:35 | board cards land 1.2-1.6 s late | cards at 0.3 s |
| 6:37 | empty board, rank GM2 | claim board keeps the Navy quote, adds the claim card + red "LATER WITHDRAWN (1991)"; GMG2 everywhere |
| 7:09 | count restarts, "ONE OF THEM WAS BLAMED" | full count from frame 1; "THE NAVY BLAMED ONE OF THEM" |
| 7:26 | Congress pin late | pin at 0.4 s |
| 7:32 | turret-diagram briefing photo reused after 88 s | Senate hearing record page |
| 7:43 / 7:48 | Sandia captions on Navy film | two New Mexico maps ("NOT A NAVY LAB"; "ENGINEERS PARTS OF U.S. NUCLEAR WEAPONS") |
| 8:10 | "wooden pellets" over real-bag film | animation: the Navy test bag, red powder caps at the ends on "ends" |
| 8:46-9:00 | drop rig never moves (bug: '@' times inside a list were never resolved) | resolver fixed; weight lifts and falls on each drop, counter, drop 18 throws the weight, rails bend, "RIG WRECKED" |
| 9:00 | "bags ignite" on a 1986 photo of the same gun | "THE TEST RIG WRECKED" over Sandia's gun-and-bags diagram |
| 9:02 / 9:48 | "NAVY: ON PURPOSE" paraphrase | "NAVY: “INTENTIONAL ACT”" |
| 9:21 | Sandia quote late, wrong wording | card at 0.3 s with the spoken wording (FACTCHECK_B) |
| 10:06 | "no certain answer" source | kept (FACTCHECK_B, TIME), credit "AS REPORTED BY TIME" |
| 10:15 | "withdrew the accusation" over the Bushes | red "ACCUSATION WITHDRAWN · ADM. KELSO, 17 OCT 1991" over that photo |
| 11:39 / 12:21 | crane and 1014(d) cards ~1.3 s | cards at 0.3 s |
| 12:44-12:58 | answer board ticks missing (same list bug) | fixed with the resolver |
| 13:24 | museum-logo graphics at the start of the Norfolk marker clip | clip starts at 5.2 s, after the graphics |
| 13:50 | last word "undetermined" cut away | CAUSE: UNDETERMINED held 1.5 s past the word, red word on the word |
| 12:00 | Suisun tow untracked | dashed tow line through the Golden Gate, pins from 0.3 s |

Not done (NICE, kept for round 2 if the owner wants): Roosevelt picture at 1:26; 66 FT measure line; breech marker at 3:40; "visitors asked to stop" picture at 13:17; a calmer end-screen tail.

## Verification pass (after round 1 re-render)
33 of 37 rows FIXED, 4 PARTLY, 0 not fixed. Scores: first 2 min 7.5, whole video 7.
Final small pass (round 3): 0:52 caption cut off -> "KEPT, NOT REPAIRED"; drop-18 shot: counter "18" from frame 1, weight winched up while the line runs, "RIG WRECKED" 0.12 s after the blast; answer-board captions fit the card; 6:57 FBI quote marks end at "analysis", "prepared by the FBI" outside; 6:13 WaPo card is a paraphrase without quotation marks (exact headline not verified).
Kept as is: the card camera move that crops the neighbouring card (house board design); the white shutter flash on each card (designed, 0.12 s); the 1943 reels at 1:16-1:25 are the sharpest Iowa film of that year on file (still soft).
