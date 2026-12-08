# Shot-list brief (USS Indianapolis, Fleet's End) — for the shot-list writers

Repo /home/user/ship-channel. Video dir videos/uss_indianapolis. DO NOT git commit (the parent commits).
Read first: CLAUDE.md (Rules), STYLE_LOCK_V6.md, QUALITY_SYSTEM.md (2, 2a, 5), this brief, full/build/make_chapters.py (helpers F, P, L, M, K, N, LT, DQ, T;
anchors; '@word' timings; list-of-sources beats), full/build/shots_common.py (maps, places, mapshot()), and the model shot lists of the last
video: videos/uss_cole/full/build/shots_c01.py ... shots_c09.py (copy their grammar exactly).
Inputs: narration = script/NARRATION_v2.txt (final; timings in full/build/words.json, chapters in full/chapters.json); footage =
footage/footage.json + footage/FOOTAGE_LIST.md (films: usable windows with what they show and do NOT show; photos: what they show, px);
animations = lemo/SCENES.md + decision/picks.json + decision/moments.json (use the PICKED look's params for each moment m01-m24, with
'@word' timings instead of fixed numbers); facts = research/FACT_SHEET.md (safe wordings, never-say).

Write full/build/shots_cNN.py for your chapters (SHOTS = [(anchor phrase, shot), ...]; anchor = the exact words that start the shot,
the cut lands 0.12 s before them; 'phrase|+1.5' shifts). Then run `cd full/build && PRERENDER=0 python3 make_chapters.py` (other
chapters may be missing: fine) and fix every pacing flag and TIMING line for YOUR chapters. Then run
`python3 /home/user/ship-channel/tools/qa/check_video.py videos/uss_indianapolis/full` and read the per-chapter mix for yours.

Rules (owner, binding):
- Something new every 1.5-4 s; hard cap 6 s per shot; min 1.2 s (text shots >= 2 s). A still photo always moves (P move "in"/"out"/"left"/"right"
  with focus=[x,y] AIMED AT THE SUBJECT, never the centre by default).
- Every shot PROVES ITS WORDS. A place or a date = a map (pre-rendered mapshot) or a route chart. A number lands on its spoken word ('@word').
- Screen mix per your chapters (and overall): animation 22-35 % and at least 1 in 4 shots animated in EVERY chapter; archive film >= 20 %
  (aim 25 %); photos <= 25 %; maps 5-18 %; text cards (K/N/LT/DQ over moving film/photo) <= 25 %. No text card on plain black.
- Film: label every F() with what it is, when, source; stand-in film starts "ILLUSTRATIVE · ". grade: "none" for colour/DVIDS, default "ship"
  (neutral B&W) for archive. Pick windows from the catalogue's usable windows only (no leaders, slates, white/black frames, no shot opening on
  white/empty). A source window may be used at most twice, 3+ minutes apart; write every (source, ss) you use to
  full/build/used_<your chapters>.json as [{"ch":..,"src":..,"ss":..,"t_abs":..}].
- Respect (V10 brief): no photo of the dead; no shark imagery or animation; no Jaws clip/still/poster; no 2017 Petrel wreck footage;
  Harold Bray only from official NHHC/DVIDS material (NOT the "Courtesy of Sara Vladic" segments or family photos in dvids_vid_1010719;
  check the catalogue notes); McVay's death: no picture that dramatises it (a neutral portrait or the ship). The sinking = schematic animation.
- Maps: use mapshot() on 'west_pacific', 'california' or 'chesapeake' (bounds in shots_common.py; keep the camera inside the bounds and not so
  low that the 490 m/px texture looks soft: alt >= 150 km). The banner + pins as in Cole. Positions approximate (tag already says so).
- Words on screen use the fact sheet's safe wording (e.g. "CONGRESS LATER FOUND (2000)", "PARTS OF THE BOMB", "1,195 · 879 · 316").
- Labels <= 93 characters; kickers short; no text in the bottom 10 % or the top-right corner.
- First frame of c01 is a map (west_pacific, the sinking area / Philippine Sea), then the sharpest footage (see FOOTAGE_LIST "best for the hook").
At the end report: shots per chapter, mix per chapter (animation share, film share), the animation moments used, anything you could not prove
with a picture.
