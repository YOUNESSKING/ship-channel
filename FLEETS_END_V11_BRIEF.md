# Fleet's End V11: brief (owner request, 2026-12-15)

Owner: "create V11 with the next ship, open a session called Fleets End V11, and make sure it respects our style."
Same rules and same pre-approval as V8-V10 (owner busy; do not wait for answers). Aim to deliver within a day.

## 0. First steps
1. Read, in order: `CLAUDE.md`, `STYLE_LOCK_V6.md` (THE style: Oswald, navy/cyan/red palette, line-art drawings, pre-rendered
   maps, sound rules), `QUALITY_SYSTEM.md` (all of it), `FLEETS_END_V6_BRIEF.md` (tools, sound sources 6a),
   `FLEETS_END_V10_BRIEF.md` (order of work), and the last delivery: `videos/uss_indianapolis/DELIVERY.md`, `BUILD_NOTES.md`,
   `CRITICS_r1.md` (copy its process and pipeline). Before starting, open 3-4 frames of an approved master's scenes
   (`videos/uss_cole/` or `videos/uss_indianapolis/` lemo stills) so every new scene matches the look.
2. `bash tools/setup_v6.sh`; Epidemic kit via the connector if missing.
3. Commit after every step (author YOUNESSKING; `git pull --rebase`, retry on GitHub 503, then push to main).

## 1. The video
- **Ship:** USS Yorktown (CV-5). `research/TOPICS_v2.md` row 11. A remake of a Forgotten Fleet subject ("Midway shipwrecks",
  143K): NEW angle and title, never his title or question.
- **Working title:** "Why No One Is Allowed to Touch the USS Yorktown" (score alternatives in vidIQ). Angle: hit at Coral Sea
  (May 1942), patched in about 72 hours at Pearl Harbor (the Navy had estimated weeks), fought at Midway, hit by bombs and two
  torpedoes, abandoned, salvage attempt, then torpedoed by I-168 with USS Hammann alongside (Hammann sank, with heavy loss);
  Yorktown sank on 7 June 1942. Wreck found by Ballard in 1998 about 3 miles (16,650 ft) down; resurveyed 2023; protected
  today (Sunken Military Craft Act; Papahānaumokuākea Marine National Monument): check every legal claim with official sources.
- **No legal wreck video exists for us:** no Ballard 1998 / National Geographic and no Ocean Exploration Trust / Nautilus 2023
  footage (unless a NOAA- or Navy-owned clip is clearly PD). The "now" is carried by animation (depth, sonar-style reveal of
  her line-art plan, protected-zone map) and official documents.
- **Film to use:** John Ford's "The Battle of Midway" (1942, U.S. Navy, PD: check the NARA/LoC copy), NARA 1942 film and
  photos of CV-5 at Coral Sea and Midway (the famous listing-carrier photos, damage-control film), NHHC. Stand-in film of
  sister ships Enterprise / Hornet labelled ILLUSTRATIVE.
- **Length:** 14-16 min. Voice: Archive, pronunciation gate (Papahānaumokuākea, Hammann, I-168, Buckmaster, Fletcher).
- **Respect:** no photos of the dead; no explosion sound over crew photos; the Hammann loss told soberly.
- **Owner approval given in advance:** hook + animation decision sheet pre-approved; write them to the gates, 2 critics pick,
  log in BUILD_NOTES.md, do not wait.

## 2. Order of work (= V10)
1. Fact sheet (NHHC Yorktown pages, DANFS, action reports, NOAA / Navy on the 1998 and 2023 surveys, the Sunken Military
   Craft Act text, the monument rules) + 3 fact-checkers; contested + never-say lists.
2. Script to the gate; HOOK.md.
3. Footage (PD / CC0 / CC BY / CC BY-SA only) with rights per item; MANIFEST with what each clip does NOT show.
4. Shot list with the mix built in (animation 22-35 % and ~1 in 4 per chapter; film >= 20 %; photos <= 25 %; maps 5-18 %;
   text <= 25 %). Animation ideas: the 72-hour repair as a timeline / paper chart; the bomb and torpedo hits on her line-art
   plan; the list growing (the hull rolling to 26 degrees, schematic); the Midway battle map; the I-168 attack with Hammann
   alongside; the depth (3 miles) and the protected zone today; a board of the laws that protect her.
5. Decision sheet (2 looks per moment, 2 critics pick, >= 4 looks; QUALITY_SYSTEM 2a).
6. Pre-render words-vs-picture critic pass, then fix.
7. Re-run `check_video.py` after EVERY fix round (it now also catches the same picture from different scans or crops);
   blank-film gate before rendering; all maps pre-rendered.
8. Build from `videos/uss_indianapolis/full/` (latest pipeline). Frame-check every new scene against the approved look.
9. Sound: STYLE_LOCK_V6 rules; Openverse + real-sound, earshot-checked; guns / bombs only on film showing them; the sinking gets
   a music silence.
10. QA: `check_video.py videos/uss_yorktown/full --listen` = 0 fails (incl. the same-picture check); critics (first 2 min + one
    per chapter), one fix round, re-check, verification critic.
11. Deliver: Gofile + checked md5, `videos/uss_yorktown/DELIVERY.md`, titles (vidIQ <= 30 credits), 3 thumbnails, credits,
    commit, push, short summary.

## 3. Limits
No paid spend except vidIQ title scoring. Short, plain-English answers. No gold or yellow.
