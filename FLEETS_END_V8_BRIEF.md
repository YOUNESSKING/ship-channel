# Fleet's End V8: brief (owner request, 2026-12-07)

Owner: "create another session with the next ship, Fleets End V8; give it everything it needs, the quality check and quality
control, and give it my approval. I want another video done by tomorrow."

## 0. First steps
1. Read, in order: `CLAUDE.md`, `STYLE_LOCK_V6.md` (locked look and sound), `QUALITY_SYSTEM.md` (ALL of it: 2a choosing
   animation styles + points 6-10, 6a screen-time mix, 5 critic checklist incl. picture quality), `FLEETS_END_V6_BRIEF.md`
   (tools, sound sources step 6a), `FLEETS_END_V7_BRIEF.md` (the order of work that delivered the USS Iowa), and this file.
   Then read what the Iowa critics found: `videos/uss_iowa/CRITICS_r1.md` and `videos/uss_iowa/DELIVERY.md`.
2. `bash tools/setup_v6.sh`. Epidemic kit: re-download with the Epidemic Sound connector if missing.
3. Commit after every step (author YOUNESSKING; `git pull --rebase`, then push to main).

## 1. The video
- **Ship:** USS Maine (1889, ACR-1 / BB-2c). `research/TOPICS_v2.md` row 4 (score 8). A ship Forgotten Fleet never covered.
- **Working title:** "Why the USS Maine Is Still at the Bottom Off Cuba". Angle: she blew up in Havana harbour on
  15 Feb 1898 (260+ dead; "Remember the Maine" started a war); raised in 1911-12 inside a cofferdam, then towed out and
  scuttled at sea off Havana in March 1912; the wreck was found around 2000 at about 1,150 m; the US cannot survey it in Cuban
  waters; the cause is still not settled (1898 Sampson board: mine; 1911 Vreeland board: mine, different place; 1976 Rickover:
  coal-bunker fire). All of it through the fact sheet ("check" items in TOPICS_v2 row 4). Present-day hook: Cuba in the news.
  Never state a cause as fact; attribute each finding.
- **Length:** 14-16 min. **Voice:** Archive, pronunciation gate (Spanish names: Havana places, Sigsbee, Rickover).
- **Owner approval given in advance (for this video only):** the owner pre-approves the hook and the animation decision
  sheet. Do NOT wait for answers: write `videos/uss_maine/script/HOOK.md` and the decision sheet to the gates anyway, let the
  2 critic subagents pick, log the picks in BUILD_NOTES.md, and build. The deadline is tomorrow (2026-12-08).

## 2. Order of work
1. **Fact sheet** (`videos/uss_maine/research/FACT_SHEET.md`): NHHC (Maine pages, Rickover's "How the Battleship Maine Was
   Destroyed", 1976), the 1898 and 1911 court reports (Congressional docs), Army Corps of Engineers raising report, LoC,
   Arlington National Cemetery (mast memorial). 3 fact-checker subagents. Contested list + never-say list.
2. **Script** to the gate (`research/SCRIPT_HOOK_STUDY.md` §8). Save HOOK.md (pre-approved).
3. **Footage and rights** (PD / CC0 / CC BY / CC BY-SA only): Library of Congress 1898 Edison / Biograph films of the wreck
   and funeral; 1911-12 cofferdam, raising and scuttling photos (LoC, Army Corps, NARA); NHHC photos; Arlington mast photos.
   Off-limits: the 2000 Exploramar wreck video, news footage, the 1898 newspaper artwork only if PD (check each).
   Picture quality: nothing below 1080 px on its shown area; old film pillarboxed or upscaled, no sepia (neutral B&W).
4. **Shot list with the mix built in:** animation 22-35 % AND about 1 shot in 4 animated in EVERY chapter, film >= 20 %
   (the 1898 films + 1912 raising film), photos <= 25 %, maps 5-18 %, text <= 25 %. Animation moments to consider: the ship
   cut open (coal bunkers next to the magazines), the three investigations on an evidence board with named sources, the
   cofferdam build and the water level dropping, the tow to the scuttling point (map), the depth of the wreck today, a
   timeline 1898 -> 1912 -> 1976 -> 2000, telestrator over the 1898 wreck photos.
5. **Decision sheet** (QUALITY_SYSTEM 2a point 9): every animation moment, 2 looks each, 2 critic subagents pick, at least
   4 different looks in the video. Pre-approved by the owner: no wait.
6. **NEW pre-render check (the Iowa lesson):** the Iowa's first critics found 37 problems only AFTER the full render, most of
   them "the picture does not prove the words" or "the card lands 1-2 s after its word", plus a timing bug ('@word' times
   inside lists were never resolved; fixed in the Iowa pipeline, so copy that pipeline). Before the full render, run ONE
   critic subagent over the shot list + narration with times + frame-check stills, chapter by chapter, against: every shot
   proves its words; every card / number / label lands within 0.3 s of its word; no photo reused within 3 min; no washed-out
   or soft film where a sharper one exists; sensitive wording attributed. Fix, then render.
7. **Build** from the latest pipeline: `videos/uss_iowa/full/` (long form, with the timing-resolver fix), Lemo animations
   from `videos/uss_iowa/lemo/` and `videos/uss_enterprise/lemo/` as starting points, maps pre-rendered. Frame-check every
   new scene at start / middle / end.
8. **Sound:** STYLE_LOCK_V6 rules; new sounds from Openverse + the real-sound skill, each heard by earshot first. 1898
   explosion: no explosion sound effect over the photos of the dead or the funeral; let it be quiet.
9. **QA:** `python3 tools/qa/check_video.py videos/uss_maine/full --listen` = 0 fails. Critics: 2 on the first 2 min + one
   pass per chapter after the render; one fix round; a verification critic.
10. **Deliver:** Gofile upload with checked md5, `videos/uss_maine/DELIVERY.md` (link, md5, length, loudness, screen mix,
   QA result, critic scores, open issues, spend), titles scored in vidIQ (<= 30 credits), 3 thumbnails, credits, commit, push,
   short plain-English summary.

## 3. Limits
No paid spend except vidIQ title scoring (<= 30 credits). Short, plain-English answers. No gold or yellow.
