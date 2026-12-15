# USS Indianapolis: delivery (2026-12-09, updated 2026-12-15)

**Download (one folder): https://gofile.io/d/osb0QPEx** (v5, final)
Fallbacks: v4 https://gofile.io/d/Kw3fBr7W (md5 0cc1140e75df84a4f2feb121191eaad4), v3 https://gofile.io/d/A3JbAaHD.

| file | md5 (checked against Gofile) |
|---|---|
| uss_indianapolis_full_v5.mp4 (master, 1080p30, 698 MB) | 50f7331bc23cd19fddb5db0b24a5d45d ✔ |
| T1_one_left.jpg | 476aa862a677cf5b635f070e7aefbff4 ✔ |
| T2_12_minutes.jpg | 27b929fe59ce778c13a1ab5271d4663e ✔ |
| T3_1_of_1195.jpg | deb711c9286aa13f0bbb91725482b552 ✔ |

## Facts about the master
- **Length:** 14:40 (880.4 s), including a 12 s end screen.
  - The title question ("So how did nearly twelve hundred men come down to one?") is spoken at 0:44.
  - The answer comes back at 13:49.
- **Loudness:** -14.0 LUFS, true peak -1.5 dBTP, LRA 2.0 LU.
  - Sound lock OK: 24 cues; rendered sync within 1.1 frames.
  - No drone or waves bed; no sound on cuts.
  - The torpedo hits, the sinking, the water and McVay's death get music silences.
  - No hull-groan or explosion sound over crew photos.
- **Screen mix:**
  - animation 33 %, film 24 %, text 21 %, photo 11 %, map 11 %;
  - at least 1 in 4 shots animated in every chapter;
  - 11 animation looks; 26 pre-rendered 3D maps (no live WebGL).
- **QA:**
  - `check_video.py --listen` 0 fail, 0 warn (re-run after every fix round);
  - blank-film gate 0/144;
  - one-frame glitch scan of the master: 0 of 26,412 frames.
- **Critics:**
  - pre-render words-vs-picture critic: 53 MUST, all fixed before the first render;
  - round 1 on v1: 5 critics, first 2 min 6.5 / 7.5, chapters 6-7.5; about 45 MUST fixed (`CRITICS_r1.md`);
  - verification critic on v2 (`full/critics/verify/CRITIC_verify.md`): 45/53 done, 8 broken, 7/10. The 8 broken items, plus two one-frame map glitches and an off-frame map label, were fixed in v3 and checked frame by frame on the master.
  - parent review of v3: the 10 July 1945 Mare Island photo was used 4 times. In v4 it is used twice (c02 at about 1:40 and the end screen, 12+ min apart); 9:53 "ONLY 1" is now on NARA 19-N-14574 and the 10:20 McVay timeline on NARA 19-N-14582 (both PD, prewar, mount cropped off). Only c07 re-rendered; `check_video.py --listen` 0 fail / 0 warn; -14.0 LUFS, TP -1.5, LRA 2.0.
  - v5 (2026-12-15), new same-picture check in `check_video.py`: the 1939 underway photo was used 3 times (now 0:04 + 14:17 only; 10:30 on NARA 19-N-14575) and NH 124466 twice 175 s apart (5:19 now NARA 19-N-14578). With the owner's approval, three flat open-sea shots were also swapped for clearer 1945 film (0:27 empty sea under cloud, NARA 79345; 1:12 another moment of the Okinawa task-group film; the c06 flying-boat landing) and the 0:22 torpedo test starts on the splash. c01, c02, c04, c05, c06, c07 re-rendered; blank gate 0/144; `check_video.py --listen` 0 fail / 0 warn (same-picture check 144 shots); one-frame glitch scan 0; -14.0 LUFS, TP -1.5, LRA 2.0; length 880.4 s.
- **Respect rules:**
  - no photos of the dead, no shark imagery or shark counts;
  - Jaws named only (never shown or heard);
  - no 2017 wreck footage, no news footage;
  - Harold Bray only in U.S. Navy / NHHC / DVIDS material, with source and date on screen.

## Survivor check
- Harold Bray (born June 1927, Benicia, California) is the last living survivor.
- Re-checked **9 Dec 2026**: no death notice found; the latest report is his 99th birthday, June 2026 (Navy Times; NHHC birthday video, 12 June 2026). Details: `research/SURVIVOR_CHECK.md`.
- **Re-check again on the upload day.** If he has died, re-voice the hook and c09 and re-title.

## Packaging (`PACKAGING.md`)
- **Titles (vidIQ):**
  - 93: "Only One Man Is Left From the USS Indianapolis" (recommended)
  - 90: "The USS Indianapolis Sank in 12 Minutes. One Man Is Left."
  - 89: "The Last Survivor of the USS Indianapolis Is 99"
- **Thumbnails:** T1-T3 for Test & Compare (sidebar-size checks in `thumbnails/*_168.png`).
- **Description:** credits in `full/CREDITS.md`. Tick "altered or synthetic content": Yes.

## Spend
- vidIQ: 20 credits (4 title scores). No other paid spend.

## Open issues
- **history.navy.mil was unreachable from the build machine.** NHHC pages were checked through search extracts and the NHHC material on DVIDS; PL 106-398 was read in full on govinfo (`research/FACTCHECK_A_script.md`). A human spot-check of the NHHC citations is advised.
- **Low resolution:**
  - Hashimoto's portrait is LOW-RES (PD-Japan, labelled);
  - a few 1945 film backgrounds are soft;
  - the Kure film (around 9:25) is still washed out.
- **Missing material:**
  - no public-domain photo of the court-martial exists, so the court-martial is a case-file animation;
  - the searchlight shot stays: no PD night searchlight film exists.
- **Rights:**
  - ia_NPC_11035 / 14038 had unclear rights, so they were not used;
  - the "Courtesy of Sara Vladic" segments inside DVIDS videos were avoided.
- **Other:**
  - McVay's Guam photo (NARA 148728704) is used 3 times, each at least 3 min apart;
  - a white sky band shows at the top of the court-martial card at 0:40.
