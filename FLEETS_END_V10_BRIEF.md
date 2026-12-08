# Fleet's End V10: brief (owner request, 2026-12-08)

Owner: "do the same for another video: what's the next ship, open another session, give it all it needs."
Same rules and same pre-approval as V8/V9 (owner busy; do not wait for answers). Deadline: tomorrow (2026-12-09).

## 0. First steps
1. Read, in order: `CLAUDE.md`, `STYLE_LOCK_V6.md`, `QUALITY_SYSTEM.md` (all of it), `FLEETS_END_V6_BRIEF.md` (tools, sound
   sources 6a), `FLEETS_END_V8_BRIEF.md` and `FLEETS_END_V9_BRIEF.md` (order of work + lessons), and the last delivery:
   `videos/uss_cole/DELIVERY.md`, `videos/uss_cole/BUILD_NOTES.md`, `videos/uss_cole/CRITICS_r1.md` (V9 = the cleanest run so far:
   copy its process and pipeline).
2. `bash tools/setup_v6.sh`; Epidemic kit via the connector if missing.
3. Commit after every step (author YOUNESSKING; `git pull --rebase`, retry on GitHub 503, then push to main).

## 1. The video
- **Ship:** USS Indianapolis (CA-35). `research/TOPICS_v2.md` row 5 (score 8; biggest search demand in our list, ~102K/month).
  Forgotten Fleet flopped twice on her with "still there" / "nobody came" angles: use a NEW angle and never his titles.
- **Working title:** "Only One Man Is Left From the USS Indianapolis" (score alternatives in vidIQ). Angle: she delivered parts
  of the Hiroshima bomb to Tinian (26 July 1945), was torpedoed by I-58 on 30 July 1945, sank in about 12 minutes; of ~1,195
  men ~890 went into the water and 316 survived after four to five days (exposure, dehydration, sharks); her captain, Charles
  McVay, was court-martialed, and Congress (2000) and the Navy (2001) later cleared his record; the wreck was found in 2017
  (we may not show that footage). Present-day hook: the last living survivor.
- **FIRST CHECK (living person, ethics):** before writing the script, verify from official/primary sources whether Harold
  Bray (or whoever is the last survivor) is alive today. If he has died, change the angle to "the last survivor is gone"
  and re-title. Never use a living person's image or words without a PD/official source; no news interviews; treat him with
  respect; no sensational shark language ("sharks" stated as documented, no shark sound effects, no shark animations of men).
- **Jaws:** may be NAMED (the 1975 film's speech made the story famous) and its errors noted as documented; NO clip, still,
  poster or audio from the film.
- **Off-limits:** 2017 Petrel wreck footage, news footage, Jaws material, any photo of the dead.
- **Length:** 14-16 min. Voice: Archive, pronunciation gate (Tinian, Hashimoto, McVay, I-58, Leyte).
- **Owner approval given in advance:** hook + animation decision sheet pre-approved; write them to the gates, 2 critics pick,
  log in BUILD_NOTES.md, do not wait.

## 2. Order of work (= V9, which delivered cleanly)
1. Fact sheet (NHHC Indianapolis pages, the court-martial record, Navy 2001 / Public Law 106-398 on McVay, DANFS, NARA,
   the official survivor and loss figures) + 3 fact-checkers; contested + never-say lists.
2. Script to the gate; HOOK.md.
3. Footage (PD / CC0 / CC BY / CC BY-SA): NARA / NHHC WWII film and photos of CA-35 and her sister ships (label stand-ins
   ILLUSTRATIVE), Tinian 1945, Navy rescue (PBY, Doyle) photos, DVIDS memorial and reunion coverage (official only).
4. Shot list with the mix built in (animation 22-35 % and ~1 in 4 per chapter; film >= 20 %; photos <= 25 %; maps 5-18 %;
   text <= 25 %). Animation ideas: the route San Francisco -> Tinian -> Guam -> Leyte on the documentary map; the torpedo
   hits on her line-art plan; the 12-minute sinking as a timeline; the drift of the survivor groups (map); the count of men
   in the water by day (memorial count, respectful); the court-martial as an evidence board; the 2000-2001 exoneration.
5. Decision sheet (2 looks per moment, 2 critics pick, >= 4 looks).
6. Pre-render words-vs-picture critic pass, then fix.
7. Re-run `check_video.py` after EVERY fix round before re-rendering; blank-film gate before rendering; maps pre-rendered.
8. Build from `videos/uss_cole/full/` (latest, cleanest pipeline). Frame-check every new scene.
9. Sound: STYLE_LOCK_V6 rules; Openverse + real-sound, earshot-checked; no torpedo or explosion sound over photos of the
   crew; the sinking and the days in the water get music silences, not effects.
10. QA: `check_video.py videos/uss_indianapolis/full --listen` = 0 fails; critics (first 2 min + one per chapter), one fix
    round, re-check, verification critic.
11. Deliver: Gofile + checked md5, `videos/uss_indianapolis/DELIVERY.md` (incl. the survivor-status check and its date),
    titles (vidIQ <= 30 credits), 3 thumbnails, credits, commit, push, short summary.

## 3. Limits
No paid spend except vidIQ title scoring. Short, plain-English answers. No gold or yellow.
