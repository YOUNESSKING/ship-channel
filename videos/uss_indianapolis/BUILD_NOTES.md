# USS Indianapolis (CA-35): build notes

## Owner gates (V10 brief, 2026-12-08)
- **Survivor status first** (`research/SURVIVOR_CHECK.md`): Harold Bray reported alive (NHHC/DVIDS Jun 2026; Legacy Organization; press 10 Nov 2026); no death notice found on 8 Dec 2026. Angle kept. Re-check before upload.
- **Hook** (`script/HOOK.md`): pre-approved by the owner for this video (V10 brief). Written to the gate anyway as A/B; 2 critic subagents both picked **A** (retention editor 38 vs 33/50; naval-history viewer 39 vs 35/50). Their edits applied (title question by ~0:45; Jaws named with its two documented errors; "the word exonerated in his record").
- **Animation decision sheet** (`decision/sheet.html`): pre-approved; 2 critics pick per row (below). Ties: the critic with the higher 'proves the words' score wins.

## Facts
- `research/FACT_SHEET.md` (100 claims; contested + never-say + safe wordings). The research agent's own A/B/C passes were sequential (no sub-agent tool), so **3 independent fact-checker sub-agents** were then run on the script itself: `research/FACTCHECK_A_script.md` (hook to sinking: 8 FIX, 2 unverifiable), `FACTCHECK_B_script.md` (water and rescue: 5 FIX, 1 unverifiable), `FACTCHECK_C_script.md` (trial to today: 4 FIX, 2 unverifiable). All applied to `script/NARRATION_v2.txt` (final, 2,324 words).
- Main changes: Bray "eighteen" (no "first ship"); "some of the numbers"; escort / code-breaking / Underhill / only-captain / Nimitz-Spruance always "Congress later found"; Underhill "four days before she left Guam"; fired just before midnight, hits just after; "Navy investigators could find no station that had received it"; life jackets "only a few days"; "Four officers were disciplined"; wings "into the night"; "Through the next day"; "uranium the Indianapolis had carried"; Hashimoto "could have sunk"; LST-779 "passed her on her final day"; "A year later, only fourteen"; the 2026 identification credited to the Legacy Organization; "never recovered from the stigma" (Congress) replaces unsourced family letters; Unit Commendation replaced by "Congress asked the Navy to honour the crew" + Gold Medal.
- history.navy.mil was unreachable from this container all day (TLS/503); NHHC facts were read via DVIDS reposts, govinfo/congress.gov law texts and search extracts. Open issue: re-read the NHHC pages in a browser before upload.

## Script structure
9 chapters (`full/build/voice.py` CHAPTERS): c01 Hook, c02 The Secret Cargo, c03 Alone, c04 Twelve Minutes, c05 The Water, c06 Found by Accident, c07 The Court-Martial, c08 Fifty-Five Years, c09 The Last Man.
Pronunciation (`full/build/phon_fix.json`, `text_fix.json`): McVay `məkvˈeɪ` (one word), Mochitsura `mˌoʊtʃiːtsˈʊɹə`, Hashimoto `hˌɑːʃiːmˈoʊtoʊ`, Leyte -> "Laytee" (LAY-tee), "Cecil J. Doyle" -> "Cecil Jay Doyle"; Tinian, Guam, Hiroshima, Marianas, Benicia, Catalina, I-58 fine as written.

## Animation (`lemo/`, 14 scenes, `lemo/SCENES.md`)
`common/acr1.js`: USS Indianapolis (Portland class, 1945) SCHEMATIC line art from STARBOARD (bow right; the torpedoes hit her starboard side); hits, cargo positions and compartments APPROXIMATE. Scenes: indy-plan, indy-cut, indy-sink (12-minute timeline, no people), indy-route (Pacific-centred Natural Earth chart; 1:50m land + 1:10m minor islands, public domain), indy-top (night chart, six-torpedo spread, zigzag ghost), indy-count, indy-bars, indy-board, indy-case, indy-tele, indy-light, indy-eras (the I-58 view at moonrise), indy-depth (line art only, no wreck imagery), indy-scale.
Respect rules in the drawings: no drawn people, no sharks, no red for the dead.

## Animation looks (QUALITY_SYSTEM 2a point 9): 24 moments x 2 looks, 2 critic subagents
Critic 1 = retention editor, critic 2 = naval-history viewer (`decision/critic1.json`, `critic2.json`). Pre-approved by the owner (V10 brief): the picks stand.

| moment | words | pick | look | scene | critic 1 | critic 2 | how |
|---|---|---|---|---|---|---|---|
| m01 | Days earlier, that ship had carried parts of the first atomic bomb use | A | line | indy-plan | A | B | critics split: tie rule (higher 'proves the words' score, then look A) |
| m02 | two Japanese torpedoes hit her, and she sank in about twelve minutes | B | line | indy-plan | B | A | critics split: tie rule (higher 'proves the words' score) |
| m03 | Close to nine hundred men went into the sea. For days, nobody came. Th | B | bars | indy-bars | B | B | both critics |
| m04 | a secret cargo, a warning that never reached her captain, and a school | B | board | indy-board | B | B | both critics |
| m05 | off Okinawa, a Japanese suicide plane hit the Indianapolis. Its bomb w | A | cut | indy-cut | A | A | both critics |
| m06 | a large wooden crate ... lashed down on her hangar deck. A smaller, he | A | line | indy-plan | B | A | critics split: tie rule (higher 'proves the words' score, then look A) |
| m07 | By the estimate of the Navy's own historians, it was about half of all | A | bars | indy-bars | A | A | both critics |
| m08 | She ran to Pearl Harbor in seventy-four and a half hours, a record ... | A | route | indy-route | A | A | both critics |
| m09 | from Guam she was ordered west, to Leyte ... She would go alone. No de | A | route | indy-route | A | A | both critics |
| m10 | the Underhill sunk four days before; Congress later found code-breaker | A | board | indy-board | A | A | both critics |
| m11 | zigzagging, the steering pattern that makes a ship harder to hit ... t | A | top | indy-top | B | A | critics split: tie rule (higher 'proves the words' score, then look A) |
| m12 | the moon came out from behind the clouds, and his lookouts saw a dark  | A | night | indy-eras | B | A | critics split: tie rule (higher 'proves the words' score) |
| m13 | Hashimoto fired six torpedoes ... two of them hit her starboard side,  | A | top | indy-top | A | A | both critics |
| m14 | Her bow went down and her stern rose out of the water. About twelve mi | A | sink | indy-sink | A | B | critics split: tie rule (higher 'proves the words' score, then look A) |
| m15 | Their life jackets, rated to keep a man afloat for only a few days, sl | A | bars | indy-bars | A | A | both critics |
| m16 | the Indianapolis was due at Leyte on the thirty-first of July. She did | A | route | indy-route | A | B | critics split: tie rule (higher 'proves the words' score, then look A) |
| m17 | Of the 1,195 men who sailed, 879 were lost. 316 came home. | A | count | indy-count | A | A | both critics |
| m18 | a court-martial, December 1945: two charges. Cleared of the first ...  | A | board | indy-board | A | A | both critics |
| m19 | On the thirteenth of December, the man who had sunk the Indianapolis t | B | case | indy-case | B | B | both critics |
| m20 | Jaws: he dates the sinking to June, puts eleven hundred men in the wat | A | board | indy-board | A | A | both critics |
| m21 | September 1999 hearing; October 2000 law: 'exonerated'; July 2001 the  | A | tele | indy-tele | A | B | critics split: tie rule (higher 'proves the words' score) |
| m22 | LST-779's logbook moved the search. August 2017: found more than three | B | route | indy-route | A | B | critics split: tie rule (higher 'proves the words' score) |
| m23 | A year later [2018], only fourteen survivors were left ... Since 2022, | A | tele | indy-tele | A | B | critics split: tie rule (higher 'proves the words' score) |
| m24 | Because she sailed alone ... Because nobody reported her missing. Beca | B | board | indy-board | B | B | both critics |

11 looks picked: bars, board, case, count, cut, line, night, route, sink, tele, top.
Critic fixes (both critics): no red X marks on timelines/maps (respect), ANIMATION kickers on every scene, attributions to Congress on escort/intelligence/Underhill, the Underhill shown, exoneration shown as the law's words + "the verdict was never formally overturned", kamikaze on the port quarter, second torpedo further aft, no "29 JULY" as the sinking date, no assembled-bomb photo behind the cargo, overlap fixes, background photo variety (`decision/FIXES_APPLIED.md`).

## Shot list, pre-render checks
- 242 shots in 9 chapters, written from `full/build/SHOTLIST_BRIEF.md` (3 writers in parallel: c01-c03, c04-c06, c07-c09). Screen mix after every fix round (`check_video.py` re-run each time, before any render): animation 33 %, film 27 %, text 20 %, map 10 %, photo 10 %; every chapter >= 1 in 4 animated (c01 35 %, c02 32 %, c03 34 %, c04 34 %, c05 34 %, c06 31 %, c07 32 %, c08 34 %, c09 34 % of screen time).
- Pre-render words-vs-picture critic (`full/prerender_check/CRITIC_A.md` c01-c05: 28 MUST / 13 SHOULD; `CRITIC_B.md` c06-c09: 25 MUST / 9 SHOULD), on SHOTS.md + contact sheets of the cut segments: all MUST fixed (`FIXES_A.md`, `FIXES_B.md`). Main finds: DVIDS memorial videos with burned-in "1,196-man crew" / "317 survived" text and a news-studio presenter (removed: never-say numbers); the 10 July 1945 Mare Island photo used six times (now once); burned timecode (tighter crop); a kapok-jacket label over a survivor interview; cards landing late ("BOW DOWN", "≈3½ HOURS", "316", "8"); daylight film under "in the dark"; the hook's first map now orients (Leyte to Guam, sinking point).
- Film windows re-checked frame by frame at 0.5 s (`FILM_WINDOWS_A.md`, `FILM_WINDOWS_B.md`): ~40 windows moved off slates, cuts, flashes, film burn, lower thirds and wrong subjects.
- Blank-film gate in the render chain (`chain1.sh`: stops on failure). Maps pre-rendered frame-exactly (24 maps; `lemo/prerender/`).

## Render v1, QA and critic round 1 (2026-12-08)
- v1 master: 880.4 s, -14.0 LUFS, TP -1.8 dBFS, LRA 2.0; `check_video.py --listen` 0 fail 0 warn; mix animation 33, film 27, text 20, map 10, photo 10 %.
- Critics: 2 on the first 2 min + 3 chapter groups (scores and fixes in `CRITICS_r1.md`). One fix round by three forks (one per chapter group, each editing only its shots files); check_video re-run before the re-render; v2 chain started (`full/build/chain2.sh`).

## Render v2 + verification critic (2026-12-09)
- v2 (`full/uss_indianapolis_full_v2.mp4`): 880.4 s, -14.0 LUFS, TP -1.5 dBTP, LRA 2.0 LU; `check_video.py --listen` 0 fail / 0 warn;
  screen mix animation 33 %, film 24 %, text 21 %, photo 11 %, map 11 %. One map pre-render timed out (c03 s12), re-run by hand.
- Verification critic (`full/critics/verify/CRITIC_verify.md`): 53 round-1 MUST fixes checked: 45 done, 0 missing, 8 broken; 7/10.
- Fixes for v3 (`build/chain3.sh`):
  - big-number cards (`N`): block raised (y 370 -> 285) so the subline clears the burned-in source label (5 shots); 4 OFFICERS subline
    shortened and landed with the number.
  - Bray "99": text moved left, over the sailors, not the woman beside him.
  - c04 / c05 maps: unspoken GUAM / PELELIU pins dropped, cameras kept inside the baked tiles; pin no longer cut at the frame edge.
  - Marks and McVay photos: new photo move `infocus` (tools/maps/archive_shots.py) keeps the face in frame from the first frame.
  - McVay "stigma" card: smaller lines, no overlap.
  - Ringed NARA yard photos (12 July 1945, 19-LCM-CA35-86917 / 86915) replaced: ONLY 1 card on the 10 July 1945 Mare Island photo
    (U.S. Navy, Commons, PD), McVay timeline on NARA 19-LCM-CA35-886911.
  - One-frame WebGL glitches in pre-rendered maps (c04 s02 frame 42, c09 s02 frame 92): `build/fix_map_glitch.py` scans every
    p_*.mp4 for a frame unlike both neighbours and replaces it; now part of the chain after the map pre-render.
- Re-checked 2026-12-09: no death notice for Harold Bray; angle kept.

## v3 + delivery (2026-12-09)
- Container restart during the v3 mix: chapters were done; mix + paperwork re-run alone.
- v3: 880.4 s, -14.0 LUFS, TP -1.5, LRA 2.0; `check_video.py --listen` 0 fail / 0 warn; isolated-frame scan of the master 0 hits;
  the 8 broken verify items checked frame by frame (all fixed).
- Delivered: https://gofile.io/d/A3JbAaHD (master + 3 thumbnails, md5 OK). See DELIVERY.md.

## v4 (2026-12-09, parent review)
- The 10 July 1945 Mare Island photo (NARA 86911 / Commons copy / NARA 886911 = one picture) was used 4 times in v3. Now 2 uses:
  c02 and the end screen. 9:53 "ONLY 1" -> NARA 19-N-14574 crop; 10:20 McVay timeline bg -> NARA 19-N-14582 crop
  (crops of the NARA mount cards: x .30-.92 / y .085-.71 and x .32-.88 / y .105-.675, saved as `*_c.jpg` in footage/src/photos).
- Only c07 re-rendered (chain4.sh); QA 0 fail / 0 warn; -14.0 LUFS. Delivered https://gofile.io/d/Kw3fBr7W (md5 OK). v3 kept as fallback.

## v5 (2026-12-15, same-picture check)
- New check (parent session): 1939 photo x3 and NH 124466 175 s apart were real; fixed with NARA 19-N-14575 / 14578 crops.
- The first version of the check also grouped 8 flat-sea film shots (a 9x8 dHash false positive). With the owner's approval, swaps:
  c01 "nobody came" -> NARA 79345 @221; c02 "off Okinawa" -> NPC 11755 @142; c06 landing -> NARA 79321 @250; c01 torpedo test @107.5.
  Two more swaps (sunrise NPC 11755 @259, raft NARA 79321 @386) failed the blank gate (too dark) and were reverted.
- The parent's updated check (film by reel + in-point, photos by hash, complete linkage) and the old one both: 0 fail.
- Delivered https://gofile.io/d/osb0QPEx (md5 OK). v4 kept as fallback.
