# USS Yorktown (CV-5): build notes

## Owner gates (V11 brief, 2026-12-15)
- **Approval:** the V11 brief pre-approves the hook and the animation decision sheet. A later message relayed by the parent session (2026-12-15, quoted as the owner's: "Give it all my approval. I want a ready video") extends that to the shot list and the critics' picks. That relay reached this session second-hand: it is logged here as received, not as a direct owner message. Every rule (STYLE_LOCK_V6, screen mix, check_video 0 fails, rights, no spend beyond vidIQ titles) still applies.
- **Hook** (`script/HOOK.md`): written to the gate as A/B; 2 critic subagents both picked **A** (critic 1, retention editor: A 40 vs B 37 / 50; critic 2, naval-history viewer: A 38 vs B 36 / 50). Their edits are applied in `script/NARRATION_v2.txt` (see HOOK.md "Critic pick").
- **Animation decision sheet** (`decision/sheet.html`): pre-approved; 2 critics pick per row (below).

## Facts
- `research/FACT_SHEET.md`: 90 claims, sources, contested, never-say, key dates. history.navy.mil was unreachable from this container (503/404) all day; DANFS, the action reports (Coral Sea, Midway, Hammann) and BuShips War Damage Report 25 were read on the ibiblio HyperWar mirrors.
- Three independent fact-checker subagents on the script (`research/FACTCHECK_A_script.md` paras 1-8: 8 FIX; `FACTCHECK_B_script.md` paras 9-16: 8 FIX + 1 unverifiable, softened; `FACTCHECK_C_script.md` paras 15-23: 7 FIX). All applied to `script/NARRATION_v2.txt` (final, ~2,260 words).
- Main corrections vs the brief and common sources: Hiryu's bombs hit just after noon (not morning); Coral Sea dead "about forty" (66 = killed + badly hurt); repair estimate "at least three months in a shipyard" (DANFS; never "90 days"); "about three days / seventy-two hours, by the shipyard's count"; list "more than twenty degrees ... by her captain's own account, twenty-six" (WDR 23°); Rear (not Vice) Admiral Fletcher; Hughes found the two men; Vireo = tug (old minesweeper); I-168 hit in the early afternoon local (reports use zone +10 time); explosion under Hammann "most likely her own depth charges" (her report: charges set on safe); Hammann 81 of 241; no Yorktown death total stated (no official consolidated figure found); 2023 = Ocean Exploration Trust's Nautilus with NOAA backing; April 2025 NOAA Okeanos Explorer looked INTO the hangar (not inside); SMCA wording kept to the statute; monument/sanctuary rules are moving (June 2026 fishing proclamation), so the script rests protection on the SMCA, not on "no-take" waters.

## Present-day picture rule
No Ballard 1998 / National Geographic / Ocean Exploration Trust / Nautilus imagery. NOAA's own 2025 Okeanos Explorer imagery would be public domain, but the owner's rule for this video is that the present day is told with animation and official documents, so the wreck is never shown: depth, hangar finds, the law and the monument are animations and document cards.

## Animation decision sheet (2026-12-15)
28 moments, 2 looks each (decision/stills, moments.json); critic1 + critic2 scored independently (decision/critic1.json, critic2.json);
picks in decision/picks.json, page decision/sheet.html. 12 different looks. Owner approval relayed in advance (all gates).
Picks: m01 A yk-depth, m02 A yk-board, m03 A yk-plan, m04 A yk-bars, m05 B yk-board, m06 A yk-light, m07 A yk-route, m08 A yk-count, m09 B yk-board, m10 A yk-count, m11 A yk-case, m12 A yk-route, m13 A yk-cut, m14 A yk-cut, m15 A yk-plan, m16 A yk-list, m17 B yk-tele, m18 A yk-board, m19 A yk-count, m20 A yk-top, m21 A yk-top, m22 A yk-count, m23 B yk-list, m24 B yk-board, m25 A yk-case, m26 A yk-route, m27 A yk-tele, m28 A yk-light
Scene fixes from the critics (applied before the shot list): red only for the one point (board kicker bars, light ticks, bars rule,
case tag/bar/dot, tele bracket now steel/ice); top view: island drawn and labelled on the starboard edge, status 'UNDER TOW · LISTING';
count marks fill in reading order (no random scatter); the Coral Sea bomb path shows numbered decks 1-4 and bursts four decks down;
light-table cards no longer overlap (captions fit); plans photo never captioned as the law (the law card uses the real page of PL 108-375).
Per-moment defects are handled in the shot list (shots_cNN.py comments).

## Build, critics, delivery (2026-12-15)
- v1 (845.9 s): `check_video --listen` 0 fail. Critic round 1 (3 critics, 22 MUST) → v2. Verification critic on v2 (FIX FIRST: 6 small items + a label off the frame edge) → v3.
- v3 is the delivered master: 0 fail / 0 warn, sound lock OK (-14.0 LUFS, TP -1.7, LRA 2.1), glitch scans clean. Gofile https://gofile.io/d/PJp7PFZv, md5 checked. Details: `DELIVERY.md`.
