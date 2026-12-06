# USS Iowa (BB-61): delivery

**Link:** https://gofile.io/d/vWrvDdFk (master + 3 thumbnails, one folder)

| file | md5 (checked against Gofile's) |
|---|---|
| USS_Iowa_Fleets_End_v1.mp4 (= `full/uss_iowa_full_v1.mp4`) | 435f59b9f75e6d72952d61a1301cc633 · MD5 OK |
| T1_never_fixed.jpg | ce534a788a7d94aadf8dfee112c5c961 · MD5 OK |
| T2_undetermined.jpg | dc3eca026bd1f753636c138ff911d5e5 · MD5 OK |
| T3_since_1989.jpg | d495d44c58816f38f255f14e147e4a61 · MD5 OK |

## The video
- Length 14:04 (844.3 s incl. end screen; narration 13:52). 1920x1080, 30 fps, H.264 + AAC stereo, 984 MB.
- Loudness: -14.0 LUFS integrated, true peak -1.5 dBTP, LRA 2.1 LU (linear loudnorm). Sound lock OK (render + static): 36 cues, all within 3 frames of their event, every cue silent by its shot end, music under speech -18.7 dB, no horn, no drone or sea bed, no sound over the 1989 photos, 16-inch guns only on film of guns firing.
- Screen mix: animation 34 %, film 23 %, photos 22 %, text 13 %, maps 7 % (all inside the brief's ranges; every chapter >= 25 % animated). 7 animation looks.
- QA: `python3 tools/qa/check_video.py videos/uss_iowa/full --listen` = **0 fail**, 2 warnings (two 1.3 s action cuts, allowed).
- Frame check: 72 animation jobs, 0 real problems (2 flags = the red WITHDRAWN stamp drawn inside its own card, by design). Safe-text check PASS on all 8 chapters.

## Critics
- Round 1 (5 critics, `CRITICS_r1.md`): first 2 min 6.5 / 6.5; chapters c02 7, c03 7.5, c04 7, c05 6, c06 4, c07 7, c08 6.5. 37 fixes made, incl. a real bug: '@word' times inside lists were never resolved, so the drop rig never moved and the answer board never ticked.
- Verification critic after the re-render: 33/37 fixed, 4 partly; **first 2 min 7.5, whole video 7**. The 4 partly-fixed points then got one more small pass (caption, drop 18, answer board, two quote wordings) and were checked by eye.

## Packaging (`PACKAGING.md`)
- Titles (vidIQ, 15 credits): **91** "Why the Navy Never Fixed the USS Iowa's Turret Two" (recommended), 88, 86.
- Thumbnails T1 "NEVER FIXED" (main), T2 "CAUSE: UNDETERMINED", T3 "BROKEN SINCE 1989" for Test & Compare.
- Description credits: Chris Zabriskie "Neptune Flux" CC BY 4.0; shutter.wav InspectorJ CC BY 4.0; CC BY-SA photos by Mys 721tx, Jonathan Williams, Lovemedead (full list `full/CREDITS.md`). Altered or synthetic content: **Yes**.

## Open issues for the owner
1. The Norfolk "We Remember Turret Two" marker clip (13:24, 3 s) is from a DVIDS video made by the Hampton Roads Naval Museum. That museum is a U.S. Navy command (federal work, public domain), not the Iowa museum, and the museum-logo graphics are cut out. If "no museum-produced video" was meant to cover Navy museums too, swap it for the 26 Oct 1990 plaque photo already used at 13:21.
2. The 1943 reels at 1:16-1:25 are the sharpest Iowa film of that year on file but still soft.
3. The 6:13 Washington Post card is shown as a paraphrase (no quotation marks): the exact 3 May 1989 headline was not verified.
4. Spend: 0 money; vidIQ 15 credits (balance 2,881 -> 2,866). Epidemic files stay git-ignored.
