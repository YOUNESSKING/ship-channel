# Fleet's End style lock v6 (owner-approved 2026-12-04)

The look and sound of the USS Samuel B. Roberts 90 s test, round 25 (`videos/uss_samuel_b_roberts/test90/`, https://gofile.io/d/4nLuNa16, delivery
links in its `CRITIC_LOG.md`), are THE channel style. Every new video copies them. Changing any line below needs the owner.

## Picture
- **Font:** Oswald everywhere (headlines 700, labels / kickers / map labels 500, uppercase with tracking). Quotes on cards:
  a document serif (Liberation Serif italic). No other font. (Owner A/B 2026-12-03: Oswald kept over Bebas, Barlow, Roboto Slab.)
- **Palette:** navy #0B1A2C / #12304A, abyss #050D18, cyan line #9FDCF0, ice text #CFE8F2, steel #7FA6BA, brand red
  #D9572B (the ONE point of a shot: the number, DISPUTED, the circled gun), paper #F4F1EA. No gold, no yellow.
- **Drawings:** the ship's real class plan as glowing cyan line art on navy, reused as a motif (broken wreck, sonar, plan
  callouts, scale sheet). Animations labelled ANIMATION; schematic profiles labelled SCHEMATIC.
- **Archive film / photos:** neutral black-and-white grade (no sepia, no colour cast); stand-in film always labelled
  "ILLUSTRATIVE · U.S. NAVY FILM · <what it shows>, <year>"; captions must match the picture (no "gun crew" without a gun).
- **Maps:** NASA Blue Marble + terrain 3D map flights in the documentary-map kit (banner, fleet symbols, rings, dashed tracks,
  insets), ALWAYS pre-rendered frame-exactly (`lemo/prerender/render_all.sh`), never live WebGL (owner: "the maps are shaking").
- **Text cards:** never on plain black; over a dimmed moving film / photo / page. Kickers Oswald 25 px+ bright.
- **Phone readability:** labels >= 28 px at 1080p, quotes pulled out as big type, the camera moves into small cards.
- **Pacing:** something new every 1.5-4 s, hard cap 6 s per shot, no still held > 4 s without motion.

## Sound
- **Voice:** "Archive" Kokoro blend (CLAUDE.md), speed 0.92; pronunciation gate.
- **Music:** Chris Zabriskie, *Music from Neptune Flux* (CC BY 4.0), one bed under the whole film, low and ducked under the voice
  (`mix_clip.py --music-trim -0.5 --music-ratio 3`), with 2-3 planned silences on the biggest lines (out 0.4 s before the
  beat, back after 2.6 s). Owner 2026-12-03: option 2.
- **Effects:** only on moments that earn one, never on every cut (that is short-form style). The approved set (r22-r25):
  real guns only on film that shows a gun firing; sonar ping on depth / sonar scenes; camera shutter, page turn, pen and a
  rubber stamp on evidence boards; typewriter on record / identity cards; compressed-air launch + splash for torpedoes;
  incoming shell whistle into a straddle; a hit or deep thud on the key numbers (each reveal its own sound); pen on plan callouts.
  No recording more than 3 times per video. Locked role levels: CLAUDE.md "Still to build".
- **Beds:** projector rattle under archive film, underwater under deep-sea scenes. NO drone, NO waves (owner dislikes both).
- **Panning:** effects panned with the picture (balance law, up to +/-0.6); loudness -14 LUFS, TP <= -1.5.

## Process
`QUALITY_SYSTEM.md` (scene library, effort plan, critic checklist) and `python3 tools/qa/check_video.py <video_dir> --listen`
(0 fails before any review).
