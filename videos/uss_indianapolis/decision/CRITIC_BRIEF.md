# USS Indianapolis: animation decision sheet, critic brief

QUALITY_SYSTEM.md section 2a point 9. Two critics work independently, one file each: `critic1.json`, `critic2.json` in this folder.
After both exist, run `python3 make_sheet.py` (builds `sheet.html` + `picks.json`). Do not edit the stills or the scenes.

## What you look at
- `moments.json`: 24 moments (m01-m24). Each has the chapter, the narration words it must prove, and two looks (A, B) with the scene and the still time.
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
4. **trust**: would a naval-history viewer trust it? Correct side (starboard profile, bow right; top view: heading west, I-58 to the north
   on her starboard side), hits forward, positions marked APPROXIMATE, dates and numbers exactly as the fact sheet allows, attributions kept
   ("CONGRESS LATER FOUND...", "NAVY HISTORIANS' ESTIMATE"), photo captions that match the photo.

And one pass/fail note on **respect** (put it in `defects`): 879 men died. No shark imagery, no drawn people or bodies, no wreck imagery, no
sensational wording, red never used to mark the dead, Jaws shown only as text (no film images), McVay never called guilty in our own voice,
"exonerated" never presented as an overturned verdict.

## Check the wording (fail a look that breaks one)
- "1,195 ABOARD · 879 LOST · 316 CAME HOME"; "close to 900" into the sea; "about 300" went down with her. Never 1,196 / 317.
- "parts of the bomb" / "the canister" / "the crate"; never "the bomb" as cargo. "About half": always the Navy historians' estimate.
- "Just after midnight, 30 July 1945" (no minute, never 29 July). "About twelve minutes". Six fired, two hit, starboard side forward.
- Underhill was sunk by a suicide torpedo from another submarine (never "I-58 sank Underhill"). Escort, intelligence, "not told", "only
  captain court-martialed": attributed to Congress.
- Court-martial Dec 1945: charge 1 acquitted, charge 2 convicted; Hashimoto testified 13 Dec 1945 (his words paraphrased, not quoted).
- 1999 hearing, Oct 2000 law ("should now reflect that he is exonerated"), July 2001 placed in his file; the verdict was never overturned.
- Wreck: found Aug 2017, more than three miles down (about 18,000 ft), war grave, still Navy property; exact position not published.
- 14 survivors in 2018; Harold Bray the last since 2022.

## Known limits of these stills (do not double-count, but say if they decide the row)
- Background photos are the collected PD photos (`../footage/src/photos`); some are stand-ins (e.g. the Saipan 1944 photo used as "sea",
  the ship plans booklet for "the record", the 2019 reunion photo for the schoolboy card). Say if a photo misleads.
- In m01 A / m06 the canister label sits to the right of its leader line (to keep it off the tripod mast).
- m23 B: the single lit mark ("1") is small in a still; in motion the other marks fade around it.
- Plan/cutaway compartments and hit points are schematic (kickers say so).

## Output format (one file per critic)
```json
{"critic": "critic1", "date": "2026-12-..", "variety_notes": "...", "global_defects": "...",
 "picks": [{"id": "m01", "pick": "A", "scores": {"A": {"words": 8, "phone": 7, "style": 8, "trust": 7}, "B": {"words": 6, "phone": 6, "style": 8, "trust": 7}},
            "why": "one or two sentences", "defects": "what must be fixed in the picked look before the render, incl. respect"}]}
```
Ties (`make_sheet.py`): if the critics split, the critic with the higher "words" score for his pick wins; still tied, look A. Aim for 4+
different looks across the 24 picks and avoid the same look three moments in a row; say so in `variety_notes`.
