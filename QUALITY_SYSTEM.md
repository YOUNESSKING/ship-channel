# Quality system: keeping every long video at the SBR test level

Owner ask (2026-12-03): "it is a long process to reach 8; how do we keep quality in every long video?"
Answer: do the hard work once (24 critic rounds on the USS Samuel B. Roberts 90 s test), lock it, reuse it, and let a
script catch the known mistakes before any person or critic watches. Target: 2-3 fix rounds per video, not 24.

## 1. Locked style (do not re-decide per video)
- Palette, font, sound roles and levels: `CLAUDE.md` (Channel + Still to build). Oswald everywhere; navy #0B1A2C / #12304A,
  cyan line #9FDCF0, ice #CFE8F2, steel #7FA6BA, brand red #D9572B only for the one point of a shot, paper #F4F1EA.
- Sound: effects only on moments that earn one (no sound on every cut); beds only projector (film) and underwater (deep sea);
  no drone, no waves; music low under the voice with 2-3 planned silences on the biggest lines; no recording more than 3 times.
- Look reference: `videos/uss_samuel_b_roberts/test90/` round 24 (link in its `CRITIC_LOG.md`).

## 2. Scene library (reuse, change only the content)
| Scene | Use it for | Source to copy |
|---|---|---|
| Line-art depth cutaway | a depth / record / comparison | `videos/uss_samuel_b_roberts/lemo/sbr-depth/` |
| Ship-plan callout | "she had N guns / tubes / ..." on the real class plan | `lemo/sbr-guns/` |
| Scale sheet | "X times her length" | `lemo/sbr-scale/` |
| Sonar reveal | the wreck today, found by a survey | `lemo/sbr-sonar2/` |
| Evidence board (camera moves card to card) | a disputed claim, sources named | `lemo/sbr-chokai-short/` |
| Horizon silhouettes | "masts on the horizon", a fleet appears | `lemo/sbr-horizon/` (redraw profiles per fleet) |
| Documentary map (pre-rendered, no shake) | every place or date | `templates/blocks/three_scene.py` + `lemo/prerender/` |
| Document highlight, then pulled-out quote | quoting a real report | `doc_quote` shot + `kinetic` over the page |
| Kinetic text over dimmed film | a short label line ("RESERVE OFFICER") | `kinetic` block |
Every scene renders frame-exactly with the Lemo renderer (`node core/render/video.mjs`), never live WebGL in the capture.

## 2a. Choosing the animation style for a moment (owner 2026-12-04)
1. **Scene library first.** If a row in section 2 fits the spoken words, use it and only change the content.
2. **No row fits:** pick a Lemo-Opuscar style (`~/lemo-opuscar`, skill `lemo-opuscar`) by what the moment must prove:
   | The words are about... | Style to use (recoloured to the locked palette) |
   |---|---|
   | inside the ship: a reactor, a magazine, a compartment, damage | Line-Art Cutaway / Exploded Teardown (the class plan, cut open) |
   | size, cost, time, counts | Blueprint scale sheet or a number chart on the drafting grid |
   | where it is / where it went today (tow, scrapyard, wreck site) | Satellite Briefing or the pre-rendered documentary map |
   | finding or seeing something underwater | Radar / sonar sweep |
   | a disputed claim, sources, records, a court or report | Visual Investigation board (named sources, camera moves card to card) |
   | many ships or a fleet appearing | silhouettes on a dawn band (sbr-horizon), profiles drawn from real plans |
3. **Always recolour** to STYLE_LOCK_V6: navy paper, cyan line, ice text, red only for the point, Oswald, no gold or yellow,
   no glow-heavy sci-fi looks. A style that cannot be recoloured this way is not used.
4. **Judge before building the whole scene:** render ONE still of 2 candidate styles for the same moment, put them side by
   side, and pick with a critic subagent against this list: proves the words, readable on a phone, matches the SBR look
   (`STYLE_LOCK_V6.md` reference video), would a naval-history viewer trust it. Log the choice in the video's BUILD notes.
5. Animations are labelled ANIMATION (or SCHEMATIC for profiles), drawn from real plans or photos where they exist, and
   rendered frame-exactly with `node core/render/video.mjs` (never live WebGL).
6. **How much animation (owner 2026-12-04, USS Enterprise lesson):** about 1 shot in 4 per chapter is an animation, in
   every chapter. Having a photo or film is NOT a reason to skip one: animate when the words are a number, a cost, a
   comparison, a time span, a process, a route, the inside of the ship, or a dispute. Film/photo wins only when it shows
   the exact ship or event being spoken about. At the shot-list gate, list every animation and every "could be animated"
   moment in one table for the owner.
6a. **Screen-time mix (owner 2026-12-06, from the approved USS Enterprise master: film 30 %, animation 30 %, text over
   film/photo 20 %, photo 14 %, map 7 %):** targets per video: animation 22-35 %, film >= 20 %, photos <= 25 %,
   maps 5-18 %, text cards <= 25 %; AND in every chapter at least ~1 shot in 4 is an animation (the Enterprise packed its
   animation into a few chapters; c04 had 0 of 29). `tools/qa/check_video.py` prints the mix and fails outside these.
7. **Variety:** no single look for every animation. One video uses at least 4 different looks from the table in point 2
   (e.g. cutaway, paper chart, investigation board, map, dawn silhouettes, telestrator over a real photo). No two
   neighbouring animations share a look unless they are steps of one scene.
8. **Reuse limit for animations:** the same drawing (same scene, same view) at most 2 times, 3+ min apart, like film.
   A third use must show another side of it (another view, zoom, mode or style).
9. **One decision sheet, not many rounds:** before building, make ONE preview page: every animation moment, 2 candidate
   looks each (existing animations included), stills side by side. Two critic subagents pick per row against point 4.
   Ties: the critic who scored "proves the words" higher wins; if still tied, keep the existing look. The owner sees the
   sheet with the critics' picks once and only answers where they disagree. Log picks in BUILD_NOTES.md.
10. **Frame check every new or restyled scene** at 3 times (start, middle, last frame) before the full render: no
   overlapping text, nothing cut off by the frame or a camera drift, text clear of the banner and the bottom 10 %.

## 3. Automatic checks (run before any critic or owner review)
`python3 tools/qa/check_video.py <video_dir>` (e.g. `videos/uss_samuel_b_roberts/test90`). It fails on:
- a shot over 6 s, or under 1.2 s; warns on 4+ s holds of a still picture;
- a film or photo segment without a burned-in label (stand-in film must say ILLUSTRATIVE);
- the same clip twice within 180 s;
- the same PICTURE (compared by what it shows, so different scans / crops of one photo count) more than twice or twice within 3 min (added 2026-12-15 after the Indianapolis v3 used one 1945 photo 4 times from 3 scans);
- a live three_scene (WebGL) shot left in the chapter (must be pre-rendered);
- a Lemo scene page that loads any font except Oswald (+ the document serif) or uses gold / yellow;
- a sound recording used more than 3 times, a drone or waves bed, effects on more than 60 % of cuts (short-form pattern);
- the static sound lock (`tools/sound/check_sound_lock.py`);
- with `--listen`: `earshot critique` on the final mp4 (loudness, sync, realness; music-presence and silent-cut
  warnings are ignored for long form).

## 4. Where the effort goes
1. Script and hook gate (`research/SCRIPT_HOOK_STUDY.md` §8) + fact sheet: the owner approves the hook before anything is built.
2. The first 2 minutes: polished with the 2 critics to 8+ (that is where viewers decide to stay).
3. The rest: built from the scene library, checked by the script, then ONE critic pass per chapter using the checklist below.

## 5. Critic checklist (every point the SBR critics raised; check each chapter against it)
- Picture proves the words (no twin mount for "two single guns"; no photo for "records"; no 3 hits drawn when the hit is disputed).
- Every claim on screen has a named source; a paraphrase never sits in quotation marks.
- Text readable at phone size: labels >= 28 px at 1080p, quotes pulled out as big type, a camera move into small cards.
- One font, one palette, one film grade (neutral B&W, no sepia), one map style per scene.
- No shot ends before its animation finishes (counters, scans, labels).
- No still held over 4 s without motion; no 6 s text card over dim film.
- Labels: ILLUSTRATIVE on stand-in film, ANIMATION on animation; no text in the bottom 10 % or top-right corner.
- Sound matches the picture (no gun over a drawing or a still photo); each big reveal has its own sound.
- Stand-in film: avoid readable hull numbers of a different class when a cleaner clip exists.
- Picture quality: no photo or map below 1080 px on its shown area (no upscaled crops of a world map; build a 3D map bake
  of the region instead). Every photo fits the moment's era, place and tone (no unrelated people in modern dress over a
  historical line); when in doubt, a critic judges it at phone size.

## 6. Learn from real viewers
After each upload: day 7-14 retention graph (Studio). Every drop over 5 % gets one new line in section 5.
