# Critic C: USS Yorktown full v1, 7:01-14:06 (chapters 6-9)

**Score: 6/10**

The story works: the salvage, the I-168 attack, the Hammann loss told soberly (white type, the 81 dead shown as dimmed marks, never red), the 2025 hangar finds, the law, a three-part answer, and the closing map that repeats the hook. I found no wreck imagery anywhere. Every present-day scene is line art marked "NOT THE WRECK", or an official document. Five things hold it back:
- The last line never lands on screen.
- One kinetic line is missing.
- Eight captions run off the frame.
- Several photo zooms sit on empty sky.
- About eight map flights cross featureless ocean.

The 11:42-12:28 stretch is also almost wall-to-wall big type.

## Findings (most important first)

1. **13:50-13:53 (830.7) - MUST. The final line never lands.** The "AND NO ONE IS ALLOWED / TO TOUCH HER." shot lasts 1.7 s. The red "TO TOUCH HER." is only half faded in when the cut to the christening photo comes (frame 832.25), so the title payoff is never readable. Fix: hold the 830.7 card at least 3 s, with line 2 fully in by the word "touch" and held about 1.5 s after the voice ends. Then a 0.5-1 s fade into the end screen. Take the time from the end-screen photos.

2. **12:42-12:45 (762.3) - MUST. A kinetic line is missing and the type overlaps the map.** The shot list calls for "2025 / A NATIONAL MARINE SANCTUARY", but only a large red "2025" ever appears (checked at 765.0 and 765.9). The "2025" also sits on top of the NOAA map's place names ('Ōnūnui, Gardner Pinnacles). With line 2 missing, the "2025" means nothing. Fix: render line 2. Put the type block in the empty ocean at lower right, or dim the map labels under a plate. Keep red on one word only.

3. **Captions cut off at the right edge, 8 places - MUST.** 7:02 "...4 JUNE 1942 · U.S. NA"; 8:12 "...PEARL HARBOR (NOT Y"; 9:36 "...SEEN FROM A DESTROYER · U.S. NAV"; 9:45 "...(NARA, 80-G-3"; 11:01 "...(SHIP NOT IDI"; 11:11 "...(NOT IDENTIFIED) (NARA"; 13:09 "...WILDCAT ON DECK (SHIP NOT IDE"; 13:25 "...IDENTIFIED AS YORKTOWN, 4 JUNE 1942 · NATIONAL NAV". Fix: give the caption renderer a maximum width (frame minus the 48 px safe margin) and wrap to two lines, or shorten the text (drop "1942" where the title already dates the clip). Add an overflow check to `check_video.py`.

4. **Photo zooms that sit on empty sky or drift off the subject - MUST (owner rule: zooms aim at the subject, never at white or empty frame).**
   - 9:36-9:40 (575.9) and 12:55-12:57 (774.6), NH 95575: the capsized Yorktown is a thin sliver along the bottom edge, and about 85% of the frame is blank grey-white sky. The ship is the whole point of both shots. Fix: crop to the lower third and push in on the hull.
   - 14:02-14:05 (842.1), North Island: the push drifts away from Yorktown, which ends up cut off at the top edge, and lands on hangar roofs. Fix: aim the push at the carrier at the pier.
   - 12:34-12:36 (752.7), albatross film: the shot ends on an almost empty white sky with a corner of a tree. Fix: trim to the first 1.5 s, where the bird is in frame, or use a better section.

5. **12:47-12:51 (766.3) - MUST. Overlapping text.** "HER PROTECTION DOES NOT DEPEND ON THEM" runs into the labels baked into the USFWS photo ("SAND ISLAND 1117 acres", "EASTERN ISLAND 366 acres"). Fix: move the type block to the top third, which is open lagoon, or crop or mask the baked labels.

6. **7:06-7:08 (425.5) - MUST. The label is false.** "AN SBD DAUNTLESS IN FLIGHT", but the clip shows SBDs parked on a deck, with a gunner in the rear seat. Fix: relabel ("SBDs ON A CARRIER DECK") or use a real in-flight clip, which suits "flying from the Enterprise" better.

7. **7:31-7:36 (450.6) - MUST. Six seconds of near-empty sky.** The "destroyer on the horizon" can't be seen at phone size, and the caption fades after about 1.5 s. What is left is a blank grey sky and sea under the "USS HUGHES" lower third. That breaks the rule against empty shots and the hard 6 s cap in spirit. Pairing a "USS HUGHES" lower third with a "(NOT HUGHES)" caption also reads as a contradiction. Fix: use an NHHC public-domain photo of USS Hughes (DD-410), which exists, with a push. Or split into two shots: a 3 s clip where a destroyer is clearly visible, then a line-art beat on "heard machine-gun fire from her".

8. **8:53-8:59 (527.1-535.0) - MUST (owner rule: red never marks the dead).** The impact circle on the Hammann and the "1 HIT HAMMANN" label are red. That hit killed 81 men. The shot also carries two red labels, which breaks the one-red-point rule. Fix: draw the Hammann hit and its label in ice/white. Keep red only for "2 HIT YORKTOWN", or for the torpedo tracks.

9. **Maps over empty ocean, repeated - SHOULD.** 7:52, 8:32, 9:55, 10:19, 10:29, 12:17, 12:29 and 13:44 are all the same teal satellite ocean with a pin and nothing else in frame: no land, no scale, no distance. 12:17 (737.4) opens on a frame with no banner at all, an empty teal screen. On a phone these read as blank screens, and they all look alike. Fix: frame Midway Atoll and the wreck pin together, with a "~150 NM" dashed distance line, on at least the first one and the 2023 and 2025 ones. Merge 10:19 and 10:29 into one flight. Make 12:17 start with its banner already in place.

10. **11:42-12:28 (702-748) - SHOULD. Wall-to-wall text.** 10 of the 12 shots in this stretch carry big type ("6 FIGURES", "ELSEWHERE", "SOME ALMOST COMPLETELY", "GRAVES, SOLD FOR STEEL", "LEGALLY", the extraordinary-character card, "THE ONLY PERMITS", "LOOK. RECORD. LEAVE."), right after almost 30 s of law documents and boards (673-702). Fix: drop the type from 709 ("ELSEWHERE" is plain filler) and from 741 ("THE ONLY PERMITS..."), and let the picture carry those lines. Keep "GRAVES, SOLD FOR STEEL" and "LOOK. RECORD. LEAVE." as the two type beats.

11. **10:06-10:09 (606.1) - SHOULD. The date on screen contradicts the words.** The voice says "May 1998, Robert Ballard... found her". The screen shows "PRESIDENTIAL PROCLAMATION 9478 · 26 AUGUST 2016". The document proves "16,000 feet", but the 2016 date confuses the 1998 beat. Fix: move this page to 748-757, where 2016 is spoken ("expanded over her in 2016"). At 606, continue the depth schematic with "FOUND · MAY 1998 · ROBERT BALLARD, WITH THE NAVY". Note also that the brief's shot list marks 606.1, 677.6 and 687.8 as "archive film" with blank labels, though they are documents. Fix the shot-list export so the QA script can check those labels.

12. **Document captions sit on top of the body text - SHOULD.** At 10:07, 11:19 and 11:29 the semi-transparent "PUBLIC LAW 108-375 ... SEC. 1401/1406" and "PROCLAMATION 9478" plates cover lines of the document, including the line above the highlight. Fix: use an opaque plate in the page margin or the top gutter, or slide the page so the plate covers only the section list.

13. **10:37-10:39 (636.7) and 11:32-11:34 (691.8) - SHOULD. Boards hold empty.** The header sits alone on the dim background for 2.8 s and 3.4 s before the first card arrives. "What it found was still there" plays over an empty board. Fix: bring the first card in at about 0.8 s, on "found" or "disturbing".

14. **10:37-10:51 (636.7-652.1) - SHOULD. The act's wow shown only as text.** For 15 s the mural, the Ford and three Dauntlesses appear as text cards only. Wreck imagery is banned, so draw each find as line art in the house style: an SBD side view with a 500-lb bomb on the crutch, a 1941 Ford wagon silhouette, and a strip of the mural chart. Drop each one into the hangar cutaway from 632.4.

15. **10:44 (644.5) - SHOULD. A grey veil reads as a render glitch.** On the "shutter" tick for the Ford card, the whole frame washes flat grey for about 0.2 s, and the mural card at 639.5 had no such flash. Fix: drop the full-frame veil and limit the flash to the incoming card. Or make it consistent and much shorter, under 2 frames.

16. **8:42-8:46 (521.8) - SHOULD. "Inside the ring of destroyers" is not shown.** The periscope shows one carrier only, and in the top view the escorts are small unlabelled dashes. Fix: label the dashes "DESTROYER SCREEN" in the 517.1 top view, and animate the I-168 marker crossing that ring.

17. **8:27-8:31 (506.5) - SHOULD. "The list coming back" does not move.** The hull is drawn at the same angle in every frame. Only the red "BACK BY 2 DEGREES" appears. Fix: animate a slow 24° to 22° roll with a degree readout (the fact sheet, line 48, gives WDR 24° to 22°).

18. **9:31-9:33 (570.8) - SHOULD. The mast overlaps the kicker.** The tilted island mast cuts through "SEEN FROM ASTERN · 7 JUNE 1942, JUST AFTER DAWN", and the date is printed twice (in the kicker and in the label "JUST AFTER DAWN · 7 JUNE 1942"). Fix: drop the date from the kicker and move the hull down about 60 px.

19. **9:50 (590.2) - SHOULD. A bright band looks like an error.** On the "WHERE WAS SHE?" timeline, a bright white strip of the chart runs across the full width between two dark bands. It looks like a background sized wrong. Fix: dim the whole chart evenly to the timeline's background level.

20. **13:06-13:18 (785.9-799.0) - SHOULD. The answer lands, but softly.** The polaroid captions ("SHE STILL BELONGS TO THE NAVY", etc.) are about 20 px tall at 1080p, too small on a phone for the video's key beat. The Wildcat clip at 789.2 breaks up the answer board without proving anything. The third tick (798.9) lands 0.1 s before the cut. Fix: enlarge the active card about 1.6 times when its reason is spoken, with the caption at 40 px or more. Replace the 789.2 film with the card 1 enlargement into the SMCA Sec. 1401 highlight. Extend 796.7 so the third tick stays on screen at least 0.8 s.

21. **13:53-14:06 (832.5-845.9) - SHOULD. End screen.** Three full-frame photos (the christening, the launch, North Island) carry full-width caption bars where the YouTube end-screen elements will sit, and none of them is dimmed. They show 1936-1940 with no explanation right after the closing line. Fix: one dimmed, slowly moving plate, for example the launch photo pushing in. Leave two clear element slots, put the logo and wordmark in the free area, and move the photo credits to the description or `CREDITS.md`. The ending from the closing question (810.7) to the end runs about 35 s, so it is within the 45 s limit.

22. **12:25 (745.2) - SHOULD. The label doesn't match the picture.** "AN OFFICER AT THE RAIL SHADES HIS EYES", but the frames show two officers at a rail, one with a cigar, and nobody shading his eyes. Fix: relabel to what is shown.

23. **Sound - SHOULD.** The "boom / sub thud" under the text card at 7:04 (424.7) and the "pop" on the "4 OF 6" card (439.9) are card accents, the short-form habit the owner banned on 2026-12-03. Fix: cut both, and let the music carry "It wasn't." I could not confirm from the frames that the Hammann loss (540-557) and the sinking (568-584) sit in the planned music silences. Check on the stems.

24. **Minor - SHOULD.** The 540.3 and 543.0 Hammann photos carry no catalogue number. Add 80-G-32320 and 80-G-32321 (fact sheet line 86). The 657.5 clip repeats the 429.0 label "AN SBD LANDS ON USS ENTERPRISE, EARLY 1942". The gap is about 3.8 min, so it is within the reuse rule, but check that it is the same source counted only twice.
