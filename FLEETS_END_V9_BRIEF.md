# Fleet's End V9: brief (owner request, 2026-12-07)

Owner: "what's the next ship? Open another session, give it all the things it needs. I want a done video by tomorrow."
Same rules and same pre-approval as V8 (owner is busy; do not wait for answers).

## 0. First steps
1. Read, in order: `CLAUDE.md`, `STYLE_LOCK_V6.md`, `QUALITY_SYSTEM.md` (all of it), `FLEETS_END_V6_BRIEF.md` (tools, sound
   sources 6a), `FLEETS_END_V8_BRIEF.md` (the order of work, incl. the pre-render words-vs-picture check), then what went
   wrong last time: `videos/uss_maine/DELIVERY.md`, `videos/uss_maine/BUILD_NOTES.md`, `videos/uss_iowa/CRITICS_r1.md`.
2. `bash tools/setup_v6.sh`; Epidemic kit via the connector if missing.
3. Commit after every step (author YOUNESSKING; `git pull --rebase`, retry on GitHub 503, then push to main).

## 1. The video
- **Ship:** USS Cole (DDG-67). `research/TOPICS_v2.md` row 6 (score 8). New to the channel.
- **Working title:** "The USS Cole Bombing Trial Finally Started, 26 Years Late" (vidIQ-score alternatives). Angle: 12 Oct 2000,
  Aden harbour, a small boat with explosives blew a 40 x 60 ft hole in her side; 17 sailors died, 39 were injured; the crew
  saved the ship; she rode home on the heavy-lift ship MV Blue Marlin, was repaired at Pascagoula and returned to service; the
  man accused of planning it (Abd al-Rahim al-Nashiri) faces a military commission at Guantánamo: jury selection began
  2 Nov 2026 (check the latest status the day you build; a verdict may land mid-production).
- **Legal and ethical wording (strict):** always "accused" / "alleged"; never call him guilty; torture and plea-deal history
  stated only as documented by official sources (Senate report, court rulings); no faces of the dead except official Navy
  memorial portraits used respectfully; no news footage; no courtroom sketches (copyrighted).
- **Length:** 14-16 min. **Voice:** Archive, pronunciation gate (Aden, al-Nashiri, Pascagoula, Guantánamo).
- **Owner approval given in advance:** hook and animation decision sheet are pre-approved: write them to the gates, let 2
  critic subagents pick, log in BUILD_NOTES.md, do not wait. Deadline: tomorrow (2026-12-08).

## 2. Order of work (as V8, with the Maine lessons)
1. Fact sheet (Navy JAGMAN / Cole Commission report 2001, DoD, NHHC, DANFS, Office of Military Commissions docket, Senate
   Intelligence Committee report, GAO) + 3 fact-checkers. Contested + never-say lists.
2. Script to the gate; HOOK.md (pre-approved).
3. Footage (PD / CC0 / CC BY / CC BY-SA): DoD / Navy / DVIDS film and photos (the hole, Blue Marlin, Pascagoula repair,
   memorials, her return to sea, recent deployments), NARA. Expect film >= 25 % here: modern Navy video exists in HD.
4. Shot list with the mix built in (animation 22-35 % and ~1 in 4 per chapter; film >= 20 %; photos <= 25 %; maps 5-18 %;
   text <= 25 %). Animation ideas: the boat's approach and the blast on her line-art plan; damage-control flooding diagram;
   timeline 2000 -> 2026 of the case; investigation / legal board with named documents; Blue Marlin lift-on as a schematic;
   the Aden harbour map.
5. Decision sheet (2 looks per moment, 2 critics pick, >= 4 looks).
6. Pre-render words-vs-picture critic pass (V8 brief step 6), then fix.
7. **NEW (Maine lessons):** (a) after EVERY fix round, re-run `check_video.py` BEFORE re-rendering: the Maine's critic fixes
   pushed film to 17 % and left a chapter at 3/19 animated; (b) run the blank-film gate on all segments before the render (a
   grade bug blanked old film in the Maine v1); (c) if a source site is down (LoC was 503), note it and use another PD source.
8. Build from `videos/uss_maine/full/` (latest pipeline, blank-film gate, timing resolver). Frame-check every new scene.
9. Sound: STYLE_LOCK_V6; Openverse + real-sound, earshot-checked; NO explosion sound over photos of the damage or the dead.
10. QA: `check_video.py videos/uss_cole/full --listen` = 0 fails; critics (first 2 min + one per chapter), one fix round,
    re-check, verification critic.
11. Deliver: Gofile + checked md5, `videos/uss_cole/DELIVERY.md`, titles (vidIQ <= 30 credits), 3 thumbnails, credits,
    commit, push, short summary.

## 3. Limits
No paid spend except vidIQ title scoring. Short, plain-English answers. No gold or yellow.
