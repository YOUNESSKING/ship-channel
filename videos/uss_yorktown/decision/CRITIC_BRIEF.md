# USS Yorktown (CV-5): animation decision sheet, critic brief

QUALITY_SYSTEM.md section 2a point 9. Two critics work independently, one file each: `critic1.json`, `critic2.json` in this folder.
After both exist, run `python3 make_sheet.py` (builds `sheet.html` + `picks.json`). Do not edit the stills or the scenes.

## What you look at
- `moments.json`: 28 moments (m01-m28). Each has the chapter, the narration words it must prove, and two looks (A, B) with the scene and the still time.
- `stills/<id>_A.jpg`, `stills/<id>_B.jpg`: one 1920x1080 frame per look, taken after the main element has appeared. They are single frames:
  the scenes move (draw-on, camera push, pen ticks, bars growing), so judge the frame plus what the scene name says it does (`../lemo/SCENES.md`).
- Sources for every word on a card: `../script/NARRATION_v2.txt` (final, fact-checked) and `../research/FACT_SHEET.md` (safe wordings, "Never say").
- The locked look: `/home/user/ship-channel/STYLE_LOCK_V6.md` (the SBR r25 look). Channel rules: `/home/user/ship-channel/CLAUDE.md`.

## Score each look 1-10 on four points
1. **words**: does the frame prove the spoken words of that moment (the number lands, the place/date is shown, the thing named is on screen)?
   A frame that is pretty but shows something else scores low.
2. **phone**: readable on a phone at 1080p: labels >= 28 px, one clear focal point, no text over busy drawing or land, nothing in the bottom 10 %
   or under the top-right corner, nothing cut off.
3. **style**: matches STYLE_LOCK_V6: Oswald, navy / cyan / ice / steel / paper, brand red #D9572B only for the ONE point of the shot, no
   gold/yellow, no plain black text cards (cards sit on a dimmed photo or a drawn sheet), ANIMATION / SCHEMATIC labels present.
4. **trust**: would a naval-history viewer trust it? Correct side (starboard profile, bow right (port view when marked PORT SIDE); top view: Hammann alongside her starboard side, I-168 to starboard), hits forward, positions marked APPROXIMATE, dates and numbers exactly as the fact sheet allows, attributions kept
   ("CONGRESS LATER FOUND...", "NAVY HISTORIANS' ESTIMATE"), photo captions that match the photo.

And one pass/fail note on **respect** (put it in `defects`): men died at the Coral Sea, at Midway and aboard the Hammann (81 of 241). No drawn
people or bodies, NO WRECK IMAGERY of any kind (owner rule: the present day is animation + official documents), no sensational wording,
red never used to mark the dead (the Hammann's dead and the sinking stay steel/ice).

## Check the wording (fail a look that breaks one)
- Coral Sea, 8 May 1942: ONE bomb (delayed action, about a quarter ton) down through four decks; "about forty killed", 26 badly wounded.
- "Experts had said at least three months in a shipyard" (never "the Navy said 90 days"). Repair: "about three days" / "about 72 hours, the
  yard's count" (never "72 hours in dry dock"). Arrived 27 May, sailed 30 May. "More than fourteen hundred workers".
- Midway: four Japanese carriers vs two undamaged U.S. carriers (Enterprise, Hornet) + damaged Yorktown. Bombs "just after noon" (never
  morning); three bomb hits (flight deck aft of No. 2 elevator; down the funnel/uptakes; forward elevator, fire near the magazines).
- Torpedoes: TWO, PORT side, mid-afternoon, about 30 seconds apart. List: 6, then 17, then more than 20; "26 by her captain's own account".
  Abandon ship 17 minutes after the hits.
- 6 June: salvage party 29 officers + 141 men; tug Vireo; Hammann alongside her STARBOARD side; I-168 (never I-158) fired 4 torpedoes:
  1 hit Hammann, 2 hit Yorktown, 1 missed; Hammann gone in about 4 minutes; 81 of her 241 men died.
- 7 June just after dawn: rolled over to PORT and sank. Wreck: more than three miles down, north of Midway; upright; position not shown.
- 2025 hangar finds (NOAA Okeanos Explorer): a mural, "what looks like a 1941 Ford", at least three SBD Dauntlesses.
- Sunken Military Craft Act 2004: still U.S. property wherever/whenever; no salvage rights (law of finds does not apply); no disturbing
  without a Navy permit. Monument: 2006, expanded 2016 (over the wreck), sanctuary 2025. Java Sea: Allied wrecks illegally salvaged.

## Known limits of these stills (do not double-count, but say if they decide the row)
- Background photos are the collected PD photos (`../footage/src/photos`); the 1937 general-plans booklet and the 1937 trials photo
  stand in for "the law" and "the record". Say if a photo misleads.
- yk-board shows two cards at a time (the camera moves card to card); the third card is off-frame in some stills.
- Plan/cutaway compartments and hit points are schematic (kickers say so). The top view is NOT TO SCALE.
- Some B looks are deliberately weaker alternatives (e.g. silhouettes for "four against two"); score them honestly.

## Output format (one file per critic)
```json
{"critic": "critic1", "date": "2026-12-..", "variety_notes": "...", "global_defects": "...",
 "picks": [{"id": "m01", "pick": "A", "scores": {"A": {"words": 8, "phone": 7, "style": 8, "trust": 7}, "B": {"words": 6, "phone": 6, "style": 8, "trust": 7}},
            "why": "one or two sentences", "defects": "what must be fixed in the picked look before the render, incl. respect"}]}
```
Ties (`make_sheet.py`): if the critics split, the critic with the higher "words" score for their pick wins; still tied, look A. Aim for 4+
different looks across the 28 picks and avoid the same look three moments in a row; say so in `variety_notes`.
