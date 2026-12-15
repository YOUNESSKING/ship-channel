# USS Yorktown (CV-5): delivery (2026-12-15)

**Download (one folder): https://gofile.io/d/PJp7PFZv** (v3, final)

| file | md5 (checked against Gofile) |
|---|---|
| uss_yorktown_full_v3.mp4 (master, 1080p30, 661 MB) | 907f8e0211b81b4ec6595d156dd25d4b ✔ |
| T1_off_limits.jpg | 8da6b230eaef3ab4d04b1d5b402d7bc9 ✔ |
| T2_3_days.jpg | 4e835be1c8b26df17cc4e1fc27168856 ✔ |
| T3_dont_touch.jpg | 33541df80b701fb852292742a21b01ab ✔ |

## What the video is
"Nobody Is Allowed to Touch This Aircraft Carrier. Here's Why" (recommended title, vidIQ 97).
- Yorktown was patched in about three days at Pearl Harbor.
- She was lost at Midway in June 1942.
- Today the law protects her three miles down.

## Facts about the master
- **File:** `full/uss_yorktown_full_v3.mp4`, 1920x1080, 30 fps, 661 MB.
- **Length:** 14:06 (845.9 s), including a 12 s end screen.
  - The title question ("So why is no one allowed to touch the USS Yorktown?") is spoken at 0:39, followed by the roadmap at 0:51.
  - The answer (the Sunken Military Craft Act, 2004) starts at 11:13, about 80 % in.
  - The title question comes back at 13:02. The last line, "And no one is allowed to touch her", is at 13:51, repeating the hook image.
- **Loudness:** -14.0 LUFS, true peak -1.7 dBTP, LRA 2.1 LU.
  - SOUND LOCK OK (static + render): 26 cues, rendered sync within 0.9 frames, every cue silent by its shot end.
  - No drone or waves bed and no sound on cuts. No recording is used more than 3 times.
  - Guns are heard only on film that shows them. No hull-groan or sinking SFX.
  - Music goes silent for the torpedo hits, the loss of Hammann, the capsizing and "men died with her".
- **Screen mix** (`check_video.py`):
  - animation 35 %, film 21 %, text 21 %, photo 17 %, map 7 %.
  - Animated shots per chapter: c01 6/17, c02 6/30, c03 6/25, c04 6/28, c05 5/18, c06 7/21, c07 8/18, c08 10/20, c09 12/45. That is at least 1 in 5 in every chapter and 1 in 4 or more in 7 of 9.
  - 12 animation looks. All 14 maps are pre-rendered 3D maps (no live WebGL); every camera was checked for map edges.
- **QA:**
  - `python3 tools/qa/check_video.py videos/uss_yorktown/full --listen` gives 0 fail, 0 warn. It was re-run after every fix round; the same-picture check covered 137 film/photo shots.
  - Blank-film gate: 0 failures.
  - One-frame glitch scan: clean on the maps and on the master (v3: 25,376 frames, 0 glitches).
  - Own same-camera-take check: no footage window is used more than twice, and no two uses are less than 3 min apart.
- **Critics:**
  - Hook: 2 critics, both picked A.
  - Animation decision sheet: 2 critics, 28 moments.
  - Pre-render words-vs-picture critic: 18 MUST / 31 SHOULD, all MUST fixed before the first render.
  - Round 1 on v1: 3 critics, 6.5 / 6 / 6 out of 10, 22 MUST, all addressed in v2 (`full/critic_r1/`). The fixes:
    - long lower-third labels now shrink and wrap instead of running off the frame;
    - wrong, murky or dark clips were replaced;
    - photo pushes now aim at the subject;
    - the hit on Hammann is drawn in ice, not red;
    - the ending now holds on "And no one is allowed to touch her."
  - Verification critic on v2: 17 of 22 MUST fixed, 4 partly, 2 not, plus 1 new blocking issue (a map pin label off the frame edge). Verdict: FIX FIRST, then SHIP. All of it was fixed in v3 and checked frame by frame on the chapter renders:
    - the pin labels are shortened;
    - the Pensacola torpedo photo is a bottom 16:9 crop so the ship stays in frame, with its source label at the top (a new opt-in `label_top` in `tools/maps/archive_shots.py`);
    - the albatross, Japanese planes and pumps clips start on their subjects;
    - the "2025 sanctuary" and "rules keep changing" cards now sit on Ford's 1942 Midway film instead of maps with printed place names;
    - the ending's last photo is Yorktown's flag and radar, 4 June 1942 (80-G-312018-A), instead of the North Island aerial;
    - "SHOULD BE LEFT IN PEACE" now appears in time.
  - v3 results: `check_video.py --listen` 0 fail, 0 warn; sound lock OK.
- **Respect rules:**
  - no photos of the dead;
  - red never marks the dead;
  - the loss of Hammann is told soberly;
  - "Men died with her" sits over the photo of the capsized ship;
  - no explosion sound over crew photos.

## Packaging (`PACKAGING.md`)
- **Titles (vidIQ):**
  - 97: "Nobody Is Allowed to Touch This Aircraft Carrier. Here's Why" (recommended)
  - 93: "Why No One Is Allowed to Touch the USS Yorktown"
  - 93: "The Carrier Patched in 3 Days That No One Can Touch Today"
  - 89: "Pearl Harbor Fixed Her in 3 Days. Then Midway Happened"
  - None copies a Forgotten Fleet title.
- **Thumbnails for Test & Compare:**
  - T1 "OFF LIMITS" (capsized, 7 June 1942);
  - T2 "3 DAYS" (Dry Dock No. 1, 29 May 1942);
  - T3 "DON'T TOUCH" (burning, 4 June 1942).
  - All are U.S. Navy PD photos, checked at sidebar size.
- **Description:** credits are in `full/CREDITS.md`. CC BY items: music by Chris Zabriskie (CC BY 4.0) and the shutter and sonar sounds (CC BY 4.0). Tick "altered or synthetic content": Yes.

## Spend
- vidIQ: 20 credits (4 title scores). No other paid spend.

## Notes and open issues (safest option taken, build kept going)
- **Approval:** the V11 brief pre-approved the hook and the decision sheet. The owner's "Give it all my approval. I want a ready video" reached this session relayed by the parent session; it is logged in `BUILD_NOTES.md` as relayed. Every rule was still applied.
- **Gofile:** upload.gofile.io dropped connections from this container, so the files went through Gofile's own regional server, upload-eu-par.gofile.io (`deliver.sh` now takes `GOFILE_HOST`). The md5 of every file was checked against Gofile's reply.
- **GitHub push blocked (403, account-wide)** from mid-session on. All work is committed locally on `main`, but the commits are not on GitHub yet. Fix: reconnect GitHub at https://claude.ai/connect-github, then push. This delivery doesn't depend on GitHub.
- **No wreck imagery at all** (owner rule: no Ballard, National Geographic or Nautilus wreck footage). NOAA's 2025 Okeanos imagery was also left out to keep one clean rule. The 1998, 2023 and 2025 dives, the hangar finds and the law are told with animation and the real PD pages: Public Law 108-375 §1401/1402/1406 and Proclamation 9478.
- **Sources:** history.navy.mil was unreachable all day. DANFS, the action reports and War Damage Report 25 were read on the ibiblio HyperWar mirrors, and the Java Sea row (#91) uses Dutch MoD 2016/2017 sources. A human spot-check of the NHHC citations is advised.
- **Film rights:** John Ford's "The Battle of Midway" (1942) is a U.S. Navy Field Photographic work and public domain. The NARA item marked "restricted possibly" (77473) was not used. Every clip is in `full/MANIFEST.md` with what it does NOT show; non-Yorktown film is labelled ILLUSTRATIVE / NOT IDENTIFIED on screen.
- **Not done:**
  - A repeated "Think about that" was not re-voiced, because that would shift every timing.
  - The NH 95578 jettison photo was not downloaded (Commons rate limit). It isn't needed.
  - The I-168 photo was dropped (rights doubt), so I-168 is an animation.
- **Low-res or soft:** a few 1942 film backgrounds are soft. The Fletcher portrait is a crop.
