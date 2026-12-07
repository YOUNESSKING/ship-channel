# USS Maine: delivery (2026-12-07)

**Download (one folder): https://gofile.io/d/Zo1fmAG1**

| file | md5 (checked against Gofile) |
|---|---|
| uss_maine_full_v2.mp4 (master, 1080p30, 1.03 GB) | 157b71b57601c25163be13b216aa039d ✔ |
| T1_sunk_twice.jpg | 0e986007e0fe7df7195d2b74efb1c1d4 ✔ |
| T2_mine_or_fire.jpg | 4a3f700ea659c65996966029444e135b ✔ |
| T3_still_off_cuba.jpg | aa07f0cfe3997bdc664fb6e0ac85b59f ✔ |

## Facts about the master
- **Length:** 14:02 (841.7 s), including a 12 s end screen. The title question is spoken at 0:48, the answer at 13:13.
- **Loudness:** -14.0 LUFS, true peak -1.5 dBTP, LRA 2.1 LU. Sound lock OK (static + render): 30 cues, all within 3 frames; no recording used more than 3 times; no drone or waves bed; nothing over the dead or the funeral.
- **Screen mix:** animation 34%, film 21%, photo 20%, text 19%, map 7%. At least 1 in 4 shots is animated in every chapter. 11 animation looks.
- **QA:** `check_video.py --listen` 0 fail, 0 warn; blank-film gate 0/132.
- **Critics:**
  - round 1 on v1: 9 critics, 3-6/10, mostly a render bug that blanked old film
  - one fix round (`CRITICS_r1.md`)
  - verification critic on v2: 7.5/10, 35/39 MUST fixed; its 6 open items were then fixed and spot-checked on the final master
- **Cause of the explosion:** never stated as fact. Each finding is credited to its investigation (Sampson 1898, Vreeland 1911, Rickover 1976, National Geographic 1998).

## Packaging (`PACKAGING.md`)
- **Titles (vidIQ):**
  - 93: "Why the USS Maine Is Still at the Bottom Off Cuba" (recommended)
  - 87: "Sunk Twice: Why the USS Maine Is Still Off Cuba"
  - 86: "America Raised the USS Maine, Then Sank Her Again"
- **Thumbnails:** T1-T3 for Test & Compare.
- **Description:** credits are in `full/CREDITS.md`. Tick "altered or synthetic content": Yes.

## Spend
- vidIQ: 20 credits (title scores). No other paid spend.

## Open issues
- The Havana monument photo (Commons, CC BY-SA) is only 1280 px wide; it looks fine dimmed and at its crop.
- No film of the 1911-12 raising exists in a free archive; that stretch uses photos and schematics.
- The Library of Congress was down (503) during the fixes, so no 1898 harbour chart was added. The buoy and wreck positions are shown with labels on the satellite map (its 500 m/px cannot show the harbour).
- The 1898 Hearst-yacht film used for "open sea" is soft; it is used once, pillarboxed.
- One early commit was authored "Claude" instead of YOUNESSKING; it was already pushed, so it was left as is.
