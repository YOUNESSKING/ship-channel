# Fleet's End V7: brief (owner request, 2026-12-06)

Owner: "give me the next ship, open a session called Fleets End V7, give it everything it needs, and make sure it follows the
rules: the percentages of footage, film and animation, and the rules I updated." The V6 session (USS Enterprise) used one
animation look and skipped the style-picking step; the owner then tightened the rules (`QUALITY_SYSTEM.md` 2a points 6-10,
6a, and section 5). The parent session will check your work against them while you build.

## 0. First steps
1. Read, in order: `CLAUDE.md`, `STYLE_LOCK_V6.md` (the locked look and sound), `QUALITY_SYSTEM.md` (ALL of it, especially
   2a: choosing animation styles, 1 in 4 shots animated in every chapter, 4+ looks, the decision sheet, frame checks; 6a: the
   screen-time mix; 5: the critic checklist incl. picture quality), `FLEETS_END_V6_BRIEF.md` (tools, sound sources 6a), and this file.
2. `bash tools/setup_v6.sh` (voice model, Lemo-Opuscar, earshot, skills, HyperFrames, asset checks). Epidemic kit: re-download
   with the Epidemic Sound connector if missing (`assets/sfx/EPIDEMIC_SFX.md`).
3. Commit after every step (author YOUNESSKING, push to main; `git pull --rebase` first, other sessions push too).

## 1. The video
- **Ship:** USS Iowa (BB-61). `research/TOPICS_v2.md` row 3 (score 8.5). Remake of a Forgotten Fleet ship with a NEW angle.
- **Working title:** "The USS Iowa Still Carries a Turret Nobody Fixed". Angle: the 19 April 1989 Turret Two explosion
  (47 dead); the turret was never repaired (check its state at the Battleship Iowa Museum, San Pedro, today); the cause is
  still officially "undetermined"; the Navy's first finding blamed a dead sailor (Clayton Hartwig) and was later withdrawn
  (Navy, GAO, Sandia). Sensitive: state "undetermined" exactly; never repeat the blame as fact. Never his title or question.
- **Length:** 14-16 min. **Voice:** Archive, pronunciation gate.
- **Owner gates (the owner is awake for this one):** the hook (`videos/uss_iowa/script/HOOK.md`) and the animation decision
  sheet (QUALITY_SYSTEM 2a point 9) go to the owner for approval. Ask in this session; while you wait, keep working on facts,
  footage and the shot list. Do not render the full video before both are approved.

## 2. Order of work
1. **Fact sheet** (`videos/uss_iowa/research/FACT_SHEET.md`): official sources (Navy JAGMAN investigation, GAO 1990/1991 reports,
   Sandia report, NHHC, DANFS, Congressional hearings, the museum's own statements on the turret), then 3 fact-checker subagents.
2. **Script** to the gate (`research/SCRIPT_HOOK_STUDY.md` §8). Hook to the owner.
3. **Footage and rights** (PD / CC0 / CC BY / CC BY-SA only): NARA and DVIDS Navy film of Iowa (1980s recommissioning,
   firing, the explosion photo), GAO/Sandia report pages, Wikimedia CC museum photos (check each). Off-limits: museum-produced
   video, news footage. Picture quality rule: nothing below 1080 px on its shown area.
4. **Shot list with the mix built in:** target film >= 20 % (Iowa has far more real 1980s film than the Enterprise had: use it),
   animation 22-35 % AND about 1 shot in 4 animated in EVERY chapter, photos <= 25 %, maps 5-18 %, text cards <= 25 %.
   Animation moments to consider: the turret and its magazines cut open (16-inch gun loading: powder bags, rammer), the
   firing sequence step by step, the timeline of the three investigations, an investigation board (Navy vs GAO vs Sandia with
   named sources), the ship's two recommissionings, a scale sheet (shell weight / range), the map to San Pedro today.
5. **Decision sheet before building any new animation:** every animation moment, 2 candidate looks each, stills side by side,
   2 critic subagents pick, ties as QUALITY_SYSTEM 2a point 9. At least 4 different looks in the video. Owner sees it once.
6. **Build** from the latest pipeline: `videos/uss_enterprise/full/` (long form, Lemo animations in `videos/uss_enterprise/lemo/`,
   pre-rendered maps) and the SBR round-25 test chain (`videos/uss_samuel_b_roberts/test90/build/`). Frame-check every new
   scene at start / middle / end before the full render.
7. **Sound:** STYLE_LOCK_V6 sound rules; new sounds from Openverse + the real-sound skill, every candidate heard by earshot
   first (V6 brief step 6a). Iowa-specific: 16-inch gun fire only on film that shows the guns firing; no explosion sound
   effect over the 1989 turret photo (47 men died: let it be quiet).
8. **QA:** `python3 tools/qa/check_video.py videos/uss_iowa/full --listen` = 0 fails (it checks the screen mix, 1 in 4 per
   chapter, 4+ looks, labels, reuse, fonts, sound). 2 critics on the first 2 min, one pass per chapter.
9. **Deliver:** Gofile upload with checked md5, `videos/uss_iowa/DELIVERY.md` (link, md5, length, loudness, screen mix,
   QA result, critic scores, open issues), commit, push, short plain-English summary.

## 3. Limits
No paid spend (vidIQ: up to 30 credits to score 3 titles). Short, plain-English answers to the owner. No gold or yellow.
