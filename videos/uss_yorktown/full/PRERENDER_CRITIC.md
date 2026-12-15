# USS Yorktown (CV-5): pre-render critic, words vs picture

Inputs read: `full/PRERENDER_PACK.md` (222 shots), `research/FACT_SHEET.md`, `footage/footage.json` (shows / not_shows / windows),
CLAUDE.md, STYLE_LOCK_V6.md. I also spot-checked the framecheck stills in `lemo/framecheck/` (built 2 min after the pack).
Totals: **18 MUST, 31 SHOULD**. Most important first.

## MUST

1. **MUST · c04:s27 (349.6): Enterprise film presented as Yorktown.** The words are "When the Hiryu's second strike found her" over
   `ia_NPC_11589 @4.2`. footage.json names this carrier ENTERPRISE (window 4-8 "Carrier on the horizon, Enterprise"), but the label only says
   "A U.S. CARRIER ON THE HORIZON", so viewers will read it as Yorktown. Fix: either label it
   `ILLUSTRATIVE · U.S. NAVY FILM, 1942 · USS ENTERPRISE, YORKTOWN'S SISTER SHIP (NOT YORKTOWN) (NARA)`, or (better) cut to a real
   Yorktown picture of the second strike: `cm_Japanese_torpedo_bombers_fly_past_USS_Yorktown_C` (80-G-32241, unused) with the label
   `HIRYU'S TORPEDO PLANES PASS YORKTOWN, MID-AFTERNOON, 4 JUNE 1942 · U.S. NAVY (NHHC, 80-G-32241)`.

2. **MUST · c01:s09, c04:s19, c05:s01: the `nara_81737` "burning carrier" shots carry no ILLUSTRATIVE / NOT IDENTIFIED tag.** The NARA
   title of this reel is "John Ford footage *simulating* Battle of Midway", a 1957 compilation, and footage.json says the burning carrier
   is "not named in the record". The labels still state "A U.S. CARRIER BURNING ON THE HORIZON, MIDWAY, JUNE 1942" and
   "LOW-FLYING ATTACK PLANES PASS THE SMOKE, MIDWAY, JUNE 1942" (the window note says "Japanese by silhouette - check"). The words
   then tie the shots to her: "three bombs and two torpedoes hit her", "a black column climbing from her funnel", "This time it was
   torpedo planes". That breaks the rule that nothing may claim the film shows Yorktown. Fix:
   - c01:s09 / c04:s19: `ILLUSTRATIVE · U.S. NAVY FILM, 1942 · A CARRIER BURNING ON THE HORIZON (SHIP NOT IDENTIFIED) (NARA)`.
   - c05:s01: `ILLUSTRATIVE · U.S. NAVY FILM, 1942 · LOW-FLYING PLANES PASS THE SMOKE (NOT IDENTIFIED) (NARA)`.
   - c04:s19 is better off on a real photo: `cm_USS_Yorktown_CV_5_burning_after_the_first_attack` (80-G-32301, unused). Per
     footage.json, do not cut it straight after 80-G-32300 in c04:s18; push in on the funnel smoke.

3. **MUST · c04:s25 (342.3): the timeline puts a docking date on screen.** It reads "27 MAY · INTO DRY DOCK". FACT_SHEET #14 marks the
   docking date CONTESTED (27 vs 28 May): "give no docking date". Fix the item to `{"text": "27 MAY", "label": "ARRIVES PEARL HARBOR"}`.

4. **MUST · c03:s22 (246.1): "ABOUT 72 HOURS" sits on the Pearl Harbor to Midway route, so it reads as the voyage time.** The 72 hours
   is the yard's repair count. The framecheck REPORT also flags the overlap between "SAILED 30 MAY" and "ABOUT 72 HOURS" (t4.83). Fix:
   take the note off the route map and move "ABOUT 72 HOURS · THE YARD'S COUNT" onto the dry-dock photo `cm_80_G_13065` (a number
   card over a slow push-in), or show a 27→30 May calendar strip. If the map stays, the note must read "72 HOURS OF REPAIRS ·
   THE YARD'S COUNT", placed clear of the Pearl Harbor pin.

5. **MUST · c06:s05-s06 (435.5): the head reads "4 JUNE 1942" over "LOST · 4 OF 4 CARRIERS".** Hiryu and Akagi went down on
   5 June. The narration of s06 is right ("wrecked in a single day"); the card is not. Fix: tag `WRECKED` (not LOST) under head
   "4 JUNE 1942", or head `MIDWAY · 4-5 JUNE 1942` with tag LOST. The big "4" is red over Japanese losses. Keep red only on one
   point and consider ice for the losses (respect rule).

6. **MUST · c09:s11-s14 (711.4-728.6): the Java Sea section is not on the fact sheet, and its pictures mislead.**
   (a) "Allied warships sunk in 1942 ... torn apart by illegal salvagers ... some almost completely gone" has no row in FACT_SHEET.md
   (fact-sheet-first rule). Add a checked row (named ships, sources) before render.
   (b) The c09:s12 board background is `nara_280957396` (USS Atlanta and USS Hornet at Midway) under "ALLIED WARSHIPS · TORN APART FOR
   SCRAP". Viewers will take those ships for the scrapped wrecks. Replace it with the Java Sea map frame from c09:s11.
   (c) c09:s13-s14 put "GRAVES, SOLD FOR STEEL" over "A U.S. CRUISER IN HEAVY SEAS" (`nara_79158`). That invites the reading "this is
   USS Houston". The same 20-44 s cruiser window is also used 3 times within 18 s (c09:s09 @21, s13 @26, s14 @33, which also
   jump-cuts from 30.2 to 33). Fix: run s13-s14 over the c09:s11 Java Sea map (dimmed, slow drift), and give c09:s09 another
   background, e.g. `ia_NPC_11589 @658` (cruiser turrets in spray, unused) or the yk-depth sheet from c01:s02.

7. **MUST · c09:s26 (774.6): respect.** "Men died with her. Some of them are still inside." plays over 80-G-312018
   (`cm_Battle_of_Midway_June_1942_23902373581`), a close photo of identifiable living men on her deck. It implies these men are the
   dead inside her. Fix: use a ship-only picture, e.g. `cm_USS_Yorktown_CV_5_sinking_7_June_1942` (NH 95575, slow push-in, no
   people) or `nara_496079773` (1937 bow view, unused).

8. **MUST · c07:s02 (517.1): rights.** footage.json marks `cm_I_68_2` "RIGHTS DOUBT / no source on page". The label still says
   "U.S. NAVY (WIKIMEDIA COMMONS)". The channel rule is to read and log the rights field before use. Fix: find a sourced PD original
   (NHHC/NARA number) and log it in CREDITS.md. Otherwise drop the photo and put the lower third "I-168 · UNDER LT. CDR. YAHACHI
   TANABE" over the c07:s01 map, continuing, or over the yk-eras periscope scene.

9. **MUST · c04:s21 and c09:s35: the NMNA flight-deck photo is used before its checks.**
   `cm_Flight_deck_of_USS_Yorktown_CV_5_after_damage_at` per footage.json: the identification "rests on the NMNA caption only ...
   cross-check with NHHC" and "No bodies visible in this copy; check at full size before use." Both checks must be done and logged.
   Until the NHHC cross-check is done, label it `DAMAGE-CONTROL PARTIES FIGHT FIRES ON A CARRIER'S FLIGHT DECK, IDENTIFIED AS
   YORKTOWN, 4 JUNE 1942 · NATIONAL NAVAL AVIATION MUSEUM`. If a body is visible at full size, replace it with
   `cm_CXAM_radar_on_USS_Yorktown_CV_5_in_June_1942` (flag at the foretop) for c04:s21 and with 80-G-21694 for c09:s35.

10. **MUST · c02:s01, c02:s15, c02:s30: one Enterprise broadside window (`ia_NPC_11589` 688-724) is used 3 times in 108 s.** The cap is
    two uses, at least 3 min apart. Keep c02:s01 @690. Fixes:
    - c02:s15 → `nara_79156 @153` (carrier at speed from a ship, unused), label `ILLUSTRATIVE · U.S. NAVY FILM, 1942 · A U.S.
      CARRIER AT SPEED (NOT YORKTOWN) (NARA)`.
    - c02:s30 ("Even a broken one.") → `ia_NPC_11587 @600` (Pearl Harbor and Ford Island, unused), label `ILLUSTRATIVE · U.S. NAVY
      FILM, 1942 · PEARL HARBOR AND FORD ISLAND (NARA)`. It also bridges into c03:s01.

11. **MUST · c01:s13, c03:s25, c09:s01: one bow-on window (`nara_81714` 252-262) is used 3 times; c01:s13 and c09:s01 share the same
    in-point (@253).** Fix: c09:s01 → `nara_81737 @299` (Yorktown-class carrier seen from a plane; 2nd use, 323 s after c04:s26),
    label `ILLUSTRATIVE · U.S. NAVY FILM, 1942 · A YORKTOWN-CLASS CARRIER SEEN FROM A PLANE (NOT IDENTIFIED) (NARA)`.

12. **MUST · c02:s19, c06:s10, c07:s09, c09:s38: the sunset window (`nara_79079` 396-424) is used 4 times; c06:s10 and c07:s09 are
    86 s apart.** The @406 in-point also overlaps the 400-410 window "PBY at the ramp, men in the water". Without a frame check,
    "A SHIP AT DUSK" may be untrue there, and men in water would be wrong under "two men, alone". Fixes:
    - c06:s10 → slow push-in on `cm_USS_Yorktown_CV_5_listing_and_abandoned_on_4_Jun` (80-G-21666, no people: "alone on a
      crippled carrier"). This frees it from c05:s14 (see SHOULD 2).
    - c09:s38 → `nara_496079773` (1937 bow view, unused).
    - Keep c02:s19 and c07:s09. Check that the c07:s09 frames 412-416 hold no PBY or men in the water.

13. **MUST · c06:s08 / c07:s12: the same destroyer-on-horizon shot (`nara_79156` 232-248) is used 109 s apart.** Fix c07:s12 ("after a
    long hunt by the destroyers above it") → `nara_79080` destroyer depth-charge racks / K-guns. footage.json lists them in shows
    but gives no window, so take the in-point from the 1 s sheets. Label `ILLUSTRATIVE · U.S. NAVY FILM, 1942 · A DESTROYER'S
    DEPTH-CHARGE RACKS (NOT FROM THE HUNT) (NARA)`. No depth-charge SFX (fact-sheet never-say).

14. **MUST · c06:s14 / c07:s18: the "crew massed on the flight deck" shot (`ia_NPC_11588` 624-676) is used 102 s apart.** Fix c07:s18
    ("Most of her crew survived ...") → `nara_404794435` (Yorktown survivors packing USS Fulton, Pearl Harbor), label
    `YORKTOWN SURVIVORS PACK THE DECKS OF USS FULTON, PEARL HARBOR, 8 JUNE 1942 · U.S. NAVY (NARA, 80-G-312058)`. This picture proves
    the words exactly (see SHOULD 2 for c05:s15).

15. **MUST · c01:s15 / c03:s05: the submarine dry-dock shot (`ia_NPC_11587` 460-496) is used 140 s apart.** Fix c01:s15 (hook, so it
    needs sharp footage) → `nara_81715 @274` (battleship under repair with tugs, Pearl Harbor, unused), label `ILLUSTRATIVE · U.S.
    NAVY FILM, 1942 · A DAMAGED BATTLESHIP UNDER REPAIR, PEARL HARBOR NAVY YARD (NOT YORKTOWN) (NARA)`.

16. **MUST · two more `nara_81714` reuses under 3 min.**
    (a) The 5-inch gun crew window 148-172: c03:s16 @150 and c04:s24 @160, 114 s apart. Fix c04:s24 → `nara_81714 @94` (5-inch
    mount and wake at sea, window 92-112), label `ILLUSTRATIVE · U.S. NAVY FILM, 1942 · A WARSHIP UNDER WAY, WAKE (NARA)`.
    (b) The officers-at-the-rail window 8-30: c09:s19 @10 and c09:s39 @20, 74 s apart. Fix c09:s39 → `ia_NPC_11589 @645` (sailor
    shading his eyes, scanning the sea, unused), label `ILLUSTRATIVE · U.S. NAVY FILM, 1942 · A SAILOR SCANS THE SEA (NARA)`.

17. **MUST · c05:s17 / c07:s11: the destroyer torpedo-tube window (`nara_79158` 636-664) is used 143 s apart.** Both uses stand in for
    Hammann without saying NOT HAMMANN. Fixes:
    - c05:s17 ("Remember that destroyer.") → kinetic over `nara_496084529` (USS Hammann at sea, 10 Aug 1939, unused), label
      `USS HAMMANN AT SEA, 10 AUGUST 1939 · U.S. NAVY (NARA, 19-N-20768)`.
    - c07:s11 ("The ship that came to save the Yorktown died before her") → `nara_496084533` (Hammann fitting out, 1939, unused),
      label `USS HAMMANN FITTING OUT, KEARNY, NEW JERSEY, 1939 · U.S. NAVY (NARA, 19-N-26592)`. That is soberer than weapon tubes
      under a death line.

18. **MUST · c01:s16 and c09:s29/s31/s32: the framecheck shows the wrong picture on a law card.** In `framecheck/c01_s16_2.jpg`, card 3
    is captioned "FINDERS ARE NOT KEEPERS · PUBLIC LAW 108-375, 2004" but shows the 1937 Yorktown catalog print. In `c09_s29_2.jpg`,
    card 1 is captioned "SHE STILL BELONGS TO THE NAVY · PUBLIC LAW 108-375, 2004" but shows Yorktown entering Pearl Harbor. The
    pack lists `pl108_375_p287.jpg` / `pl108_375_p284.jpg` for those cards. Re-run the framecheck and confirm each card's picture
    matches its caption (law page on the law card) before the render.

## SHOULD

1. **SHOULD · c05:s04-s05 (367.4): the described photo leaves the screen while it is being described.** The words "a column of water
   and smoke climbing her side" play over 80-G-32242 (planes passing *after* the drop; footage.json says "Not the moment of the hit").
   Fix: make s05 a tight push-in on the water column of the same torpedo-hit photo (`cm_USS_Yorktown_CV_5_is_hit_by_a_torpedo_on_4_June`),
   and move 80-G-32242 to c05:s02 or drop it.
2. **SHOULD · c05:s13-s15 (400.9-410.7): the abandonment photos don't match their lines.** s14 "went down ropes into an oily sea" is over
   80-G-21666, which shows "No people visible". s15 "Destroyers moved in and picked them up" is over the Fulton at Pearl Harbor on
   8 June. Fix:
   - s13 → `cm_USS_Yorktown_CV_5_being_abandonded_4_June_1942` (80-G-21694, crew abandoning; 2nd use, 370 s after c01:s10).
   - s14 → `cm_Sinking_of_the_USS_Yorktown_CV_5_01` (80-G-17061, oil slick, liferafts).
   - s15 → number card "2,000+ · PICKED UP" over a slow pan across 80-G-17061 to USS Balch at right, label `USS BALCH STANDS BY AS
     YORKTOWN IS ABANDONED, 4 JUNE 1942 · U.S. NAVY (NHHC, 80-G-17061)`.
   - Fulton goes to c07:s18 (MUST 14).
3. **SHOULD · c03:s11-s12 (206.9): the dry-dock photo cuts away mid-sentence.** "in Dry Dock Number One, with men swarming over her
   hull" plays over generic hammerhead-crane film (`nara_79080 @178`). Hold the real picture: s12 = push-in on the NARA master of the
   same photo (`nara_221949055`, men on the dock floor; count once) toward the dock floor. footage.json says 80-G-13065 shows no
   close-up of workers, so a softer line, "with the yard at work around her", would be truer.
4. **SHOULD · c04:s02-s03 (265.7): Soryu is named but never shown.** "set the Japanese carrier Soryu ablaze" plays over an SBD
   overhead. Fix: s03 → `ia_gov_archives_arc_13196 @500` (the Mobile Force chart lists Soryu) with a red ring on SORYU; give c04:s04
   a yk-board "BY LATE MORNING · 3 OF 4 · BURNING" over `nara_152914619`.
5. **SHOULD · c04:s06 (277.3): Ford's planes are the morning raid on Midway Island, not Hiryu's strike on Yorktown.** Under "her planes
   were already on their way" it implies Hiryu's strike. Change the label to `JAPANESE PLANES OVER MIDWAY ISLAND, THE MORNING RAID, 4 JUNE
   1942 · JOHN FORD ... (NARA)`, or use `nara_79079 @533` (Japanese planes in the sky).
6. **SHOULD · c03:s19-s20 (236.1): "pilots and planes from the Saratoga" plays over a label shouting "USS ENTERPRISE".** Use an
   unnamed SBD shot: `nara_81715 @26` (deck park of SBDs from above, window 24-34, unused), label `ILLUSTRATIVE · U.S. NAVY FILM, 1942 · SBDs ON A CARRIER DECK (NARA)`.
7. **SHOULD · c02:s05-s06 (77.8): "out of sight of the ships that sent them" plays over SBDs landing on their carrier**, which is the
   opposite. Fix: s06 → `nara_81714 @228` (SBD passes, banking; window 226-236, unused), label `ILLUSTRATIVE · U.S. NAVY FILM, 1942 ·
   AN SBD IN FLIGHT (NARA)`.
8. **SHOULD · c02:s03 (66.9): "On the eighth of May 1942" plays over a label dated "1 MAY 1942".** Viewers see two dates at once. Add
   context: `THE OILER NEOSHO REFUELS YORKTOWN A WEEK BEFORE THE BATTLE, 1 MAY 1942 · U.S. NAVY (NHHC)`.
9. **SHOULD · c01:s08 (24.7): the kicker says "ANIMATION · DAYS" but the axis ticks are months ("{v} MO").** Change the kicker to
   `ANIMATION · MONTHS · DANFS AND PEARL HARBOR NAVAL SHIPYARD`.
10. **SHOULD · c02:s11 (94.3): "A DELAYED-ACTION BOMB".** FACT_SHEET #8 says "armor-piercing", 250 kg. Either add the delay fuze to
    the fact sheet with its source (AR-CS) or change the kicker to `AN ARMOR-PIERCING BOMB OF ABOUT`.
11. **SHOULD · c02:s13 (103.1): phase 1 shows all 66 marks lit under "≈40 KILLED".** Use `"show": "down"` for phase 1, so the count
    on screen matches the number (the scene dims the dead to steel, never red: good).
12. **SHOULD · c02:s12 (97.8), also c01:s06: the schematic is off.**
    (a) The bomb track runs through the island's tripod mast. Set dx so it enters the flight deck clear of the island ("near the
    island").
    (b) The deck numbers 3-4 sit under the label "IT WENT OFF FOUR DECKS DOWN"; move the label below the "4".
    (c) A whole compartment is filled red where the repair party died. Keep red on the blast star only and light the compartment in
    ice/steel (red never marks the dead).
13. **SHOULD · c01:s02 (3.5): "≈16,600 FT · NORTH OF MIDWAY" runs across the red dashed line and the floor dot** (framecheck
    c01_s02_2). Shift it left or shorten the line to `≈16,600 FT`; "NORTH OF MIDWAY" is already on the floor label.
14. **SHOULD · c07:s06 (535.0): "2 HIT YORKTOWN" sits on top of the torpedo track lines** (framecheck c07_s06_2) and is hard to read.
    Move it with dx/dy into clear water above the tracks.
15. **SHOULD · c01:s02-s03: the same line twice in a row.** "NO ONE ALLOWED TO TOUCH HER" lands at the end of s02 and is the head of
    s03. Change the s03 head to `WHO MAY NOT TOUCH HER`.
16. **SHOULD · c08:s19 (664.0): "83 YEARS ON".** The video goes out in December 2026, 84 years after June 1942. Either re-voice the
    line as "More than eighty years on" and match the card, or tie it to the dive ("83 YEARS ON · APRIL 2025").
17. **SHOULD · c09:s17 (737.4): "classed her grave as a site of extraordinary character" plays over officers shaking hands at a 1942
    ceremony**, which implies a ceremony that never happened. Keep the yk-case card from s16 on screen (push in on the card text),
    or use a slow move on `nara_496079775_c`.
18. **SHOULD · c09:s19 (745.2): "LOOK. RECORD. LEAVE." reads as an official Navy motto**, but it is our summary (the fact sheet has
    only "look, don't touch"). Add the kicker `IN SHORT` or `WHAT THE PERMITS ALLOW`.
19. **SHOULD · c08:s08 (618.5): "went back, with NOAA's backing, and streamed the dives live" plays over 1942 film of Oahu from the
    air.** It has nothing to do with the line. Use the c08:s07 tele sheet continuing, or the MAP north of Midway with a "LIVE ·
    SEPTEMBER 2023" banner.
20. **SHOULD · c08:s15-s18 (646.6-664.0): four SBD-on-a-deck film shots in a row (17 s), the same motif.** Put the c08:s12 hangar
    cutaway, or a yk-board card "AT LEAST 3 SBDs · ONE WITH A 500-LB BOMB" over the `nara_158704916` deck plans, under s15, and keep
    film for s17-s18.
21. **SHOULD · c08:s19-c09:s28: too many text cards.** 15 of the 45 c09 shots are kinetic, with runs of three (c08:s19→c09:s01,
    c09:s08→s10). Turn at least four into picture shots, e.g. c09:s10 → a Java Sea map push-in; c09:s18 → the yk-case card; c09:s23 →
    `cm_Map_PMNM_2016` with the 2025 number as a number_clip; c09:s24 → `cm_Midway_Atoll_aerial_photo_2008` with only a lower third.
22. **SHOULD · c04:s16 (313.4): the photo shows Fletcher with vice-admiral stripes, but the lower third says REAR ADM.** The label is
    true but invites a "wrong rank" comment. Change it to `FRANK JACK FLETCHER, THREE MONTHS AFTER MIDWAY, AS A VICE ADMIRAL, 17 SEPT
    1942 · U.S. NAVY (NARA, 80-G-14193)`.
23. **SHOULD · c02:s08 / c05:s18: "(RIGHT, READING)" / "(RIGHT)".** footage.json only says Buckmaster presents a Navy Cross to Capt.
    Updegraff. Check which man is Buckmaster on the full print, and aim the push-in at him (zoom on the subject, not the centre).
24. **SHOULD · c07:s07-s08: the Hammann photos have no ID number.** footage.json: "no Commons description". The labels assert
    "U.S. NAVY (NHHC)". Match them to 80-G-32320 / 80-G-32321 (FACT_SHEET #86, photographer William G. Roy, from Yorktown) and add
    the numbers, or soften the credit to "U.S. NAVY".
25. **SHOULD · c07:s10 (550.7): the kicker credits "NHHC" for 81 of 241.** The 81 is the Hammann loss report's own sum (DANFS says
    "over 80"). Use `ANIMATION · ONE MARK PER MAN · HAMMANN LOSS REPORT, 1942`. The sub "81 OF 241 · DIED" repeats the big "81";
    use `OF 241 · DIED`.
26. **SHOULD · c04:s28 (353.5): `ia_NPC_11588 @177` runs 3.5 s, ending at 180.5, past the 176-180 window.** Move the in-point to 176.4.
27. **SHOULD · c02:s24 (144.4): "code breakers at Pearl Harbor" plays over a signalman at a searchlight.** That reads as signalling,
    not codebreaking. Use the 1950 film's "Information available to the American commander" chart (`ia_gov_archives_arc_13196`;
    take the in-point from the sheets), or a dimmed `nara_152914619` chart with "CODEBREAKERS · PEARL HARBOR" as a lower third.
28. **SHOULD · c06:s16 (489.5): "They pushed planes over the side" plays over SBDs parked on a deck.** FACT_SHEET #49 names NH 95578
    (a TBD readied for jettison in her hangar, 6 June 1942, W. G. Roy, PD). Download it and use it here; it is the real moment.
29. **SHOULD · Ford's "The Battle of Midway" (`nara_77484`; c01:s14, c04:s06, c09:s21, c09:s34): rights.** FACT_SHEET #89 says "use
    only after the NARA catalog record's use-restrictions field is read and logged". The field reads "Undetermined", and the 20th
    Century Fox release/score was not checked. Log the reasoning (Navy Field Photographic work, Ford's track stripped) in CREDITS.md
    before the render.
30. **SHOULD · narration tic: "Think about ..." comes four times** (c02:s21, c03:s13, c06:s10, c07:s11; c07:s11 is "Think about that"
    again 94 s after c06:s10). Re-voice one or two (e.g. c07:s11 → "The ship that came to save the Yorktown died before her.").
31. **SHOULD · c07:s04: "In the early afternoon" vs the fact sheet.** The narration is right by the clock warning (15:36 zone +10 ≈
    13:36 local), but FACT_SHEET's key-dates table says "6 Jun 1942 mid-afternoon". Fix the table so the next checker does not "correct"
    the narration.

## Checked and fine (no action)
- No real wreck imagery anywhere. Every deep-sea scene is labelled SCHEMATIC, NOT THE WRECK.
- yk-count never colours the dead red (c02:s13, c07:s10 dim them to steel).
- c07:s09, c07:s11 and c09:s38 carry no red.
- Fletcher is "REAR ADM."; "just after noon" and "mid-afternoon" are used, never clock times.
- The 26° list is attributed to the captain.
- The "three days" quote is marked "AS THE STORY IS TOLD".
- I-168 (never I-158); Hammann 81 of 241; "about four minutes"; "most likely her own depth charges".
- The 2023 visit is OET's Nautilus with NOAA backing; 2025 is Okeanos Explorer; the car is TENTATIVE.
- Sanctuary 2025, monument 2006/2016, SMCA sections and dates all match the fact sheet.
- Shot lengths are all within 1.5-6 s.
- The first frame is a map, the title question comes at 0:39-0:43, and the closing map repeats the hook image.
