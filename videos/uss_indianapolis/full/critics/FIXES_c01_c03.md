# Critic round 1: fixes in c01-c03 (shots_c01.py, shots_c02.py, shots_c03.py)

New cropped stills (footage/src/photos, git-ignored, made with PIL; `_c` stems): `dvids_img_4576813_c` (2018 photo, Bray only, crop 130,0,1080,534),
`dvids_img_8052293_c` (2023 photo, centred on Bray, crop 362,150,1462,769), `nara_204976297_c` (North Field without the scan border and
handwriting, crop 370,305,3505,2800), `cm_Mochitsura_Hashimoto_c` (303x415 portrait set on a dark 1920x1080 canvas).

## c01
- First map: GUAM pin, "USS INDIANAPOLIS · LOST HERE" pin and its ring now appear at 0.1 s, so frame 1 is no longer an empty sea.
- "of the USS Indianapolis": the soft Saipan colour film is replaced by the sharp 1939 underway still (cm_..._underway_in_1939). The push aims at the ship [0.72, 0.5].
- Bray stills swapped and recropped:
  - "Today, one of them": the 2018 photo cropped to Bray alone, labelled "(AGE 91)".
  - "His name is Harold Bray / 99": the 2023 Benicia photo cropped and centred on Bray, labelled "(AGE 96)". The number block now sits over the young sailors, not over a woman.
- Torpedoes: TORPEDO 1 at "@Japanese", TORPEDO 2 at "@torpedoes", so both hit before the cut.
- 1975 number: side="left", so it is off the survivor's face.
- "AND GOT PARTS OF IT WRONG": now over the NHHC memorial name wall (dvids_vid_1010719 @0.4, first use), no survivor's face.
- Thread-2 card: small line "CONGRESS LATER FOUND (2000)".

## c02
- "To understand those days": the modern swim call is replaced by a 3D map push toward the sinking site ("THE PHILIPPINE SEA · 30 JULY 1945 / WHERE SHE WENT DOWN"). This map needs a pre-render.
- "start with a crate": now the indy-plan schematic with the crate callout (title "START WITH A CRATE"). The SPRING 1945 kicker and the July 1944 film are gone.
- Courier stand-in film now labelled ILLUSTRATIVE (92 characters).
- McVay lower third over the bridge photo is now kicked "HER BRIDGE · HER CAPTAIN WAS". The McVay photo is already used twice (0:37, 3:54), so it could not be used here.
- North Field: the `_c` crop, with no scan border.

## c03
- Tinian–Guam map: camera moved west and lower, staying inside the baked tiles, so there is no right-edge seam.
- "SHE WOULD GO ALONE": the film in-point moved to nara_78371 @64.0, which shows the ship and her wake (luma about 50, std about 28, so it passes the blank gate). The subline clears the label via the central N y=370.
- "McVay said only… HE WAS GIVEN NONE": now over a dimmed photo of Indianapolis at Mare Island, Apr 1942 (19_N_29298, first use), not over other admirals.
- Stand-in submarines cut from 6 to 2. Only the U.S. boat on "had been hunting" remains, plus the c04 opener.
  - "The route was not safe": an indy-route map (Guam to Leyte) with a red note "THE ROUTE WAS NOT SAFE" on "@safe".
  - "Four days before she left": the real photo of I-53 (left) and I-58, Kure, 1945.
  - "Somewhere ahead of her": I-58 on her trial run, Sept 1944.
  - Hashimoto lower third: over his own wartime portrait (PD-Japan, LOW-RES in the label, "in_s" push).
  - The I-400 clip is no longer repeated within 3 min. The same clip is still used once at 260.8 in c04.
- Underhill map: the Luzon pin moved to 122.2E 17.4N and the camera moved slightly west, so the label stays in frame.
- LST-779 subline: handled by the central N y=370.

Not done (NICE): the white sky on the 26.4 flying-boat clip; the pier and repairs stills out of date order; the "Remember that crate" callback picture; the I-58 pin on the 212.5 photo; the LST hull number "52"; the 74½ HOURS big number; the board background label.
