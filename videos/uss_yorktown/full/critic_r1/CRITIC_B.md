# Critic B: USS Yorktown full v1, 2:50-7:01 (chapters 3-5)

**Score: 6/10**

The script structure works: there's a twist about every minute (PATCHED at 3:48, "they did not expect her" at 4:10, "most would have called it over" at 5:27, the trap at 5:47, REMEMBER THAT DESTROYER at 6:55). Numbers land on their words, and the schematics (bombs 1-3, the list) are clear. What drags the score down is execution: two labels are factually wrong, one map is blank, the same crane shot appears twice, a run of murky dark shots plays under the repair, and captions run off the right edge on many shots, which removes "NOT YORKTOWN" / "NOT IDENTIFIED" exactly where those words matter.

## Findings (most important first)

1. **4:37-4:40 MUST: wrong label, and the shot proves the wrong thing.** The label reads "JAPANESE PLANES OVER MIDWAY ISLAND, THE MORNING RAID". The film actually shows a US Marine dive bomber (SB2U Vindicator type, US tail and wing markings) taking off from Midway, with a B-17 parked behind it. It does not show Japanese planes. The narration is about Hiryu's planes heading for Yorktown, not the morning raid on Midway. Fix: drop this shot. Use a clearly identified Japanese aircraft shot labelled ILLUSTRATIVE · NOT IDENTIFIED, or a line-art strike arrow from Hiryu toward Yorktown, as in the 4:40 chart.

2. **4:02-4:05 MUST: label contradicts the picture.** The label says "TASK FORCE 17 SAILS FROM PEARL HARBOR, 30 MAY 1942". The animated chart itself reads **TF16** and **MAY 28**: that is Enterprise and Hornet, not Yorktown. Fix: cut it, or relabel it truthfully ("TASK FORCE 16 SAILS, 28 MAY · ANIMATED CHART, 1950") and move it away from the "Yorktown sailed" line. Better: extend the 4:06 yk-route animation to cover 242-246 s.

3. **4:20-4:25 MUST: blank map for 5.3 s.** The 3D map for "the carrier battle at Midway began" is flat teal with no terrain, no Midway Atoll and no pin for the Japanese carriers (the text "JAPANESE CARRIERS" floats over nothing). The only pin, USS YORKTOWN, sits at the far right edge. It also breaks "something new every 1.5-4 s". Fix: re-render the flight so Midway Atoll is visible with a pin, add a pin for the Japanese carriers and a dashed strike track, and keep the Yorktown pin at least 10% in from the edge.

4. **Many shots MUST: captions overflow the right edge (cut-off text).** Times: 3:06 ("…NOT YORKTOWN) (" cut), 3:18-3:19 ("(NOT" cut, so "NOT YORKTOWN" is lost), 3:20-3:22 ("(NAR"), 4:02, 4:31, 4:37, 4:51, 5:10, 5:13, 5:24, 5:30, 5:32, 6:07, and above all **5:47-5:49**, where "(NOT IDENTIFI…" is cut on a stand-in carrier shown right after "this is what they bought" (it reads as Yorktown). Fix: in the caption renderer, auto-shrink or wrap any caption wider than the frame minus the safe margin (about 90% width). Shorten long ones too, e.g. "ILLUSTRATIVE · YORKTOWN-CLASS CARRIER, NOT IDENTIFIED (NARA)". Re-check every caption in the whole film, not only this section.

5. **3:02 and 3:31 MUST: the same clip twice, 29 s apart, under two different labels.** The "YARD GANTRY CRANE" shot (3:02) and the "HAMMERHEAD CRANE AND DOCKS" shot (3:31) are the same footage: same crane truss, same far shore. This breaks the reuse rule (at most twice, 3+ min apart) and makes one label untrue. Fix: replace the 3:31 shot ("Think about the scale of it") with something new, such as a slow push across the 80-G-13065 dry-dock photo showing the full hull length, or another yard clip.

6. **3:18-3:22 MUST: murky, near-blank frames.** "YARD WORKERS ALONG A DAMAGED HULL" is a smeared grey mush, and "YARD CREWS AT WORK" is almost black: no hull, no workers, no welding is readable on a phone. These run under "They cut away torn steel / They welded plates over the holes", so the shots don't prove the words. Fix: replace them with legible yard footage (welding or burning sparks, plate work). If none exists, extend the yk-cut schematic with a "cut away torn steel" and "weld plates" animation step.

7. **6:07-6:10 MUST: the photo push misses its subject.** On the Pensacola torpedo photo (80-G-414423) the move is zoomed into the flak bursts in the sky. The ship and the water column only appear at the bottom-left at 6:10, while the narration says "a column of water and smoke climbing her side". This breaks the owner's rule that zooms aim at the subject. Fix: start the push framed on the hull and the water column at the lower left, then slowly push in on it.

8. **5:53 MUST: dark text card.** The "THEY THOUGHT THEY HAD FOUND / A SECOND, UNDAMAGED CARRIER" shot uses film so dark that no carrier is visible (the frame is near-black for about 1 s, then the text sits on black). That reads as a plain dark text card, which the owner banned on 2026-11-05. Fix: lift the clip's exposure, or swap in a brighter stand-in carrier shot (still labelled NOT IDENTIFIED) so the moving carrier is clearly visible behind the type.

9. **3:45-3:47 SHOULD: label probably wrong, and the shot doesn't prove the line.** "A 5-INCH GUN CREW AT SEA" shows a multi-barrel 40 mm Bofors mount in colour. That is later-war equipment, not a 5-inch gun, and "1942" is doubtful. The line it covers is "some yard workers were still aboard when she sailed, finishing the job at sea", and gunners don't prove yard workers at sea. Fix: relabel it correctly or drop it. A better fit is a carrier underway (NOT IDENTIFIED) with the kinetic type "STILL WORKING AT SEA".

10. **5:13-5:15 SHOULD: Fletcher photo opens headless, and the text collides.** The push starts on his chest with his head out of frame for about 2 s. "THE ADMIRAL ABOARD" fades in on top of the source caption at 5:13-5:14, and the caption is also cut off. Fix: open on his face (subject-aimed push). Place the lower third above the caption with at least 1 line of clear space, or fade the caption in after it.

11. **3:27 and 3:48 SHOULD: the same photo twice in 21 s.** The dry-dock photo 80-G-13065 is the full-screen proof at 3:27 and the case-card photo at 3:48. The Pearl-entry photo 80-G-21931 also comes back as the timeline background at 5:42. Fix: on the 3:48 case card, use another view (for example an NHHC Dry Dock No. 1 / yard image, or a cropped detail of workers on the hull) so each beat brings something new.

12. **5:42-5:46 and 6:36-6:40 SHOULD: timeline backgrounds look broken.** Both yk-tele scenes show three stacked bands: a dark title band, a pale band of empty sky, then the timeline over a carrier you can barely see. It reads as a letterbox or rendering fault. Fix: run one dimmed, slow-moving photo full-frame behind the timeline with the ship in view (the CLAUDE.md "dimmed moving background" rule), and drop the band layout.

13. **3:14-3:17 SHOULD: weak proof for a specific claim.** "HONOLULU ON A WAR FOOTING" (boarded windows, a car) runs 4.5 s under "Oahu put up with rolling blackouts to feed the welders". Nothing shows blackouts or welders. Fix: trim it to 2 s and add a second beat that does prove the line, such as night or blackout street film (ILLUSTRATIVE), welding sparks, or a small animated "POWER → YARD" schematic.

14. **4:13 SHOULD: possible respect problem in the 1950 film.** The frame "INFORMATION AVAILABLE TO THE JAPANESE COMMANDER" uses period stereotype lettering and a caricature-style figure, and its caption drops out for that second. Fix: trim the clip to end at 4:12 on the Kiska/Midway arrows chart.

15. **6:24-6:30 SHOULD: list numbers don't match the words.** The narration says "then more than twenty", but the schematic shows a hard **22°**. "BY HER CAPTAIN'S OWN ACCOUNT" appears at about 6:29-6:30 while the number still reads 22°, before it changes to 26°. The fact sheet calls the list angle contested. Fix: show "20°+" on "more than twenty", and make 26° and its attribution appear together on "twenty six".

16. **6:44-6:46 SHOULD: push aims at the wrong part of the photo.** 80-G-17061 is captioned "OIL AND LIFERAFTS ON THE WATER" and runs under "men lined up at the edge and went down ropes". The crop holds the island and the escort, and the caption bar covers the water and rafts. Fix: re-aim the push at the waterline and the rafts and lines, and keep the caption clear of them.

17. **6:47-6:50 SHOULD: weak, soft shot for the rescue.** "A DESTROYER AT SEA" shows a pair of gun barrels in the foreground and distant ships, blurred, under "Destroyers moved in and picked them up". Fix: use a destroyer close alongside or a rescue / men-in-water stand-in (ILLUSTRATIVE, no casualties visible). Failing that, a line-art "destroyers close in" animation with the 2,000+ number.

18. **6:57-7:01 SHOULD: Buckmaster shown too late and not clearly identified.** He's named at 6:30 ("Buckmaster believed…") with no face, and only appears 27 s later on a 5.1 s static ceremony photo that doesn't prove "went over the side last". "(RIGHT)" is ambiguous with three men in the frame, and the caption disappears from 6:59. Fix: put this photo with a lower third (CAPT. ELLIOTT BUCKMASTER · YORKTOWN'S CAPTAIN) at about 6:30, aiming the push at the man at the microphone. Change the caption to "(AT THE MICROPHONE)". Cover 6:56-7:01 with the yk-list schematic or the 80-G-21694 abandon photo (a line-art "last man off over the stern" beat would be ideal).

19. **6:55-6:56 SHOULD: red on the ship whose men will die.** "THAT DESTROYER" is in brand red over Hammann, which loses 81 men in the next chapter. Red never marks the dead. Fix: set it in ice (#CFE8F2) or white and save the red accent for a non-casualty point.

20. **6:33-6:35, 6:59-7:01 SHOULD: captions drop out on photos.** The source caption fades out while the 2,000 MEN ABOARD number shows on 80-G-17062, and again at the end of the Buckmaster photo. The house rule is a label on every film or photo. Fix: keep the caption visible, or move the number so both fit.

21. **4:09-4:10 SHOULD: text sits on top of the route.** The red "72 HOURS OF REPAIRS" is crossed by the dashed route line. Fix: move the callout into the empty paper area at the lower left, or clip the line under a label backing.

22. **4:11-4:12 SHOULD: chart word hidden.** On the 1950 "Japanese estimate" chart, the word MIDWAY at the arrowhead is half hidden by the caption bar. Fix: lift the clip about 8% (scale or reposition) so MIDWAY is clear, or move the caption to the top.

23. **4:31-4:34 SHOULD: chart doesn't show what's said.** "By late morning, three of Japan's four carriers were burning" plays over a chart that only spells out KAGA and AKAGI, with nothing burning. Fix: add a line-art overlay that strikes or flames three silhouettes and leaves HIRYU lit, so the 4:35 Hiryu photo pays it off.

24. **4:40-4:43 SHOULD (check): geometry.** The radar chart puts Hiryu well SOUTH-west of Yorktown. On 4 June the Japanese carriers were roughly west to northwest of TF17. Fix: check the relative bearing against the fact sheet or NHHC chart and redraw if needed ("POSITIONS APPROXIMATE" doesn't cover a wrong quadrant).

**Count: 8 MUST, 16 SHOULD.**
