# USS Yorktown (CV-5) - footage list

Built 2026-12-15 for the Yorktown video (launched 4 Apr 1936 at Newport News, christened by Eleanor Roosevelt; commissioned 30 Sep 1937 at Norfolk; Pacific 1941-42: Marshalls-Gilberts raid, Lae-Salamaua, Coral Sea 7-8 May 1942 with one bomb hit amidships on 8 May; back at Pearl Harbor 27 May, in Dry Dock No. 1 for about 48-72 hours of round-the-clock repair, sailed 30 May; Midway 4 June 1942: three bomb hits from Hiryu dive bombers shortly after noon, back under way, then two torpedo hits in the mid-afternoon attack, list, abandoned; salvage party back aboard 6 June with USS Hammann (DD-412) alongside; submarine I-168 (Lt Cdr Yahachi Tanabe) hit Yorktown with two torpedoes and broke Hammann in two (Hammann sank in minutes, her depth charges exploded); Yorktown capsized and sank at dawn on 7 June 1942. Capt Elliott Buckmaster commanding; RAdm Frank Jack Fletcher, Task Force 17. Facts here are orientation only - the fact sheet decides). Files sit in `src/` (git-ignored by this folder's `.gitignore`): `src/photos/` (stills, longest side capped at 3840 px, JPEG q90) and `src/film/` (mp4). Contact sheets: `sheets/overview/<stem>_NN.jpg` (one frame every 4 s, timestamp burned in, 64 per sheet) for every film, and `sheets/<stem>_NN.jpg` (ONE FRAME PER SECOND, timestamp burned in, 36 per sheet) for frame-exact trimming; photo contact grids in `sheets/photos/`. Machine-readable copy: `footage.json` (same schema as Indianapolis/Cole: `photos` with stem, group, file, title, url, rights, date, shows, not_shows, source, w, h, res_flag, orig_px, got; `films` with duration, res, illustrative, windows [{start,end,shows,note}], avoid, status; `groups`; `film_groups`). Built by `tools/build_catalog.py` from `nara_photos_meta.jsonl`, `nara_film_meta.jsonl`, `ia_meta.jsonl`, `commons_meta.jsonl`, `overrides.json`, `tools/film_notes.jsonl` and this head. Tools copied from the Indianapolis folder and patched (User-Agent "FleetsEndBot/1.0", no personal data; `commons_html.py` now backs off on HTTP 429 and honours Retry-After). Only metadata, notes and tools are committed; `src/`, `sheets/`, `scratch/` stay local.

**Film review method.** Every film was watched on its 4 s overview sheets (`sheets/overview/`). Window times are from the overviews: trim +-1 s on the 1 s sheets or in the editor. Key Yorktown windows were checked on single full frames.

**Rights basis (read per item, quoted in each row).**
- **NARA films (`nara_*`)**: RG 428 Naval Photographic Center films (428-NPC), US Navy productions = US federal works. `useRestriction` is quoted per item: mostly "Undetermined" (NARA's default for Navy film, no copyright claim). **`nara_77473` (Ford's *The Battle of Midway*, Part II) is flagged "Restricted - Possibly"** - Ford's film was made by the US Navy Field Photographic Branch and is widely treated as public domain; Part I (`nara_77484`) is "Undetermined". Flag stays: owner decides.
- **archive.org (`ia_*`)**: uploads of NARA films (FedFlix / wwIIarchive), each item's `licenseurl` quoted (Public Domain Mark or "publicdomain"). `ia_gov_archives_arc_13196` is a 1950 Navy training film made under contract by Audio Productions Inc. (credits say so) - IA marks it public domain, NARA files it as 80-MN; note the contractor.
- **NARA stills**: RG 19 (19-N Bureau of Ships, 1937 trials), RG 80 (80-G), RG 342 (USAF, B-17 photo of Hiryu); `useRestriction` "Unrestricted" for all used items.
- **Wikimedia Commons (`cm_*`)**: every file page read; kept only PD US Navy / PD US Government / PD US Air Force / PD US NOAA / PD US FWS / CC-PD-Mark, plus three CC: `cm_USS_Yorktown_during_the_Battle_of_Midway_3496692` (CC BY 2.0, a third-party COLOURISED version of 80-G-312018 - prefer the B&W), `cm_PMNM_Diver_Documenting_Structure_At_Midway_Atoll` and `cm_WWII_era_Pillbox_on_Midway_Atoll` (CC BY 2.0, NOAA ONMS / PMNM Flickr - credit), `cm_Map_30_177_Midway_Islands` (CC BY-SA 4.0 - credit and share-alike). Commons originals answer HTTP 429 to this IP: stills are 1280-1920 px standard thumbnails (original px recorded per row).
- **Japanese photos**: Hiryu burning (NH 73064/73065, taken by a Hosho aircraft) carry PD-Japan-oldphoto + PD US Navy tags; I-68 (`cm_I_68`, NH 73504, 1934) is "PD other reasons" - **RIGHTS DOUBT for US use (URAA): check before use**.
- **Off limits / not used:** any Ballard 1998 / National Geographic / Ocean Exploration Trust / E/V Nautilus wreck footage or stills - including **NOAA Ocean Exploration's April 2025 Yorktown dive video on archive.org (`noaa-oe-video-game-changer`)**, which credits "NOAA Ocean Exploration and partners" (partner/ship not named in the item; very likely the OET / E/V Nautilus team) - NOT downloaded; owner decides if a clearly NOAA-only source turns up. All TV news, newsreels (Castle Films, Movietone, United News, PeriscopeFilm uploads, CSPAN) and NC/ND items. No photos of the dead were kept.

**Honesty rules (binding "does NOT show").**
- **No film of Yorktown being torpedoed by I-168, of Hammann sinking, or of Yorktown capsizing exists in this set.** The 6-7 June events are covered by stills only (Hammann alongside, Hammann going down seen from Yorktown, Yorktown sinking at dawn NH 95575), plus a Bel Geddes DIORAMA of Hammann's depth charges (`cm_USS_Hammann_DD_412_sunk_depth_charges_exploding`, 80-G-701902) - a model, label it as such.
- **Colour film of a burning carrier on the horizon and of Japanese torpedo planes skimming past it** is in `nara_81737` (3:12-4:10). The record does not name the ship and its 1957 title says "John Ford footage simulating Battle of Midway"; on 4 June 1942 Yorktown was the only US carrier hit within sight of US ships, so it almost certainly shows her - say "filmed from a nearby ship", do not claim more.
- **Ford's carrier footage is HORNET / Task Force 16, not Yorktown.** Other carrier shots in the MN-1433 reels are Yorktown-class ships (Yorktown, Enterprise or Hornet) that the records do not identify: use them only as "a carrier like her" (ILLUSTRATIVE).
- **Drydock repair:** only one photo shows Yorktown in Dry Dock No. 1 (80-G-13065, two Commons scans of it - same picture, use one). No film of the repair was found; `nara_80313` / `nara_79080` show the Pearl Harbor Navy Yard and salvage work in 1942 - ILLUSTRATIVE.
- **Same picture, several scans:** 80-G-414423 (NARA print + two Commons scans), 80-G-13065 (two scans), 80-G-312018 (three Commons versions incl. a colourised one). Count a picture once (QA same-picture check).


## Films

### Film group A: YORKTOWN UNDER ATTACK AT MIDWAY ON FILM (burning carrier, torpedo attack) (1)

- `nara_81737` 428-NPC-22080: JOHN FORD FOOTAGE SIMULATING BATTLE OF MIDWAY (HISTORICAL FOOTAGE WW-II) | 1957-02-26 | 720x480 | 7:18 | https://catalog.archives.gov/id/81737 | rights: NARA useRestriction: {"status": "Undetermined"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - shows: COLOUR MIDWAY FOOTAGE (428-NPC-22080, NARA title 'John Ford footage simulating Battle of Midway (historical footage WW-II)', 1957 compilation): a Yorktown-class carrier's island with tripod mast and crew on deck, F4F Wildcats with early-1942 striped rudders taking off, a lookout with binoculars, aircraft overhead, dense flak bursts, a dive-bomber attack seen from a ship, A BURNING CARRIER ON THE HORIZON pouring black smoke (3:12-3:46), Japanese torpedo planes skimming low past the smoke, one hit and burning, a plane crashing in flames into the sea (3:52-4:08), pilots posing in cockpits with Japanese flag kill marks, a Yorktown-class carrier at speed seen from an SBD, SBDs and F4Fs landing on a carrier deck, a ship's mast at dusk
  - does NOT show: IDENTITY: the burning carrier on the horizon is not named in the record; on 4 June 1942 the only US carrier hit within sight of US ships was YORKTOWN (dive-bomber hits ~12:10, torpedo attack ~14:40), so these shots almost certainly show her - but the NARA title says 'simulating', so check the cut (some shots are colour-shifted/tinted, e.g. pink at 3:08-3:12) and say 'filmed from a nearby ship' rather than claim the cameraman. The carriers at 0:08 and 5:00 are Yorktown-class but unidentified. Film is soft 16 mm blow-up, colour shifts between shots.
  - avoid: 0:00-0:07 NARA logo + slate; 0:56-1:40 small specks in sky; 3:08-3:12 and 3:20-3:24 colour-shifted (pink/cyan); 5:16-5:48 sky and rigging; 6:00 green frame; 7:12-end green + End of Recording
  - 0:08-0:14 (8-14 s): Yorktown-class island, tripod mast, crew and F4F on deck [class match]
  - 0:12-0:30 (12-30 s): F4F Wildcats with striped rudders take off [early 1942]
  - 0:36-0:54 (36-54 s): Lookout with binoculars scanning the sky [good]
  - 1:44-2:08 (104-128 s): Dense flak bursts over the sea [strong]
  - 3:08-3:16 (188-196 s): Plane over a ship hit and smoking (pink colour shift) [tinted - grade]
  - 3:16-3:20 (196-200 s): Ship hit, smoke, plane passes
  - 3:32-3:48 (212-228 s): BURNING CARRIER on the horizon, black smoke, island visible [almost certainly Yorktown - KEY]
  - 3:52-4:10 (232-250 s): Japanese torpedo planes low past the smoke, one burning [torpedo attack - KEY]
  - 3:56-4:08 (236-248 s): Plane crashes in flames into the sea [strong]
  - 4:16-4:48 (256-288 s): Pilots in yellow life vests, Japanese flag kill marks
  - 4:56-5:06 (296-306 s): Yorktown-class carrier at speed seen from a plane [stand-in class]
  - 6:04-6:40 (364-400 s): SBDs and F4Fs land on a carrier deck
  - 6:56-7:04 (416-424 s): SBD with striped rudder on deck

### Film group B: John Ford's 'The Battle of Midway' (1942) and Midway island under attack (5)

- `ia_NPC_1907` Planes In Flight; Admiral Mitscher; USS Lexington; Battle of Midway (archive.org NPC-1907) |  | 1280x720 | 6:01 | https://archive.org/details/NPC-1907 | rights: archive.org licenseurl: http://creativecommons.org/publicdomain/mark/1.0/; creator: United States. Navy; copy of NARA 76254 (useRestriction status: Undetermined); US Navy / US gov film
  - **ILLUSTRATIVE:** B&W print of Ford/Midway material: Hornet (TF 16) carrier scenes and Midway island damage - not Yorktown
  - shows: B&W (NPC #1907 'Planes in flight; Admiral Mitscher; USS Lexington; Battle of Midway' - IA comment: actually Midway and VT-8 footage): Japanese aircraft overhead and formations, flak bursts, Capt Marc Mitscher (Hornet's captain) and officers at the island, pilots, a crowd at the deck-edge guns, TBD/SBDs on deck, 5-inch guns trained over the sea, a carrier island (Hornet) from the deck, B-17s on the Midway strip, burning oil tanks and black smoke over Midway (3:12-4:40), bombs loaded under a wing, wrecked hangars and twisted steel, the Marine colour guard with flags, a burial party
  - does NOT show: Burned-in 'RTC' timecode on EVERY frame (crop/mask). Carrier is Hornet (Mitscher) - not Yorktown. Several shots are B&W prints of Ford's colour footage (same images as nara_77484/77473) - avoid doubling.
  - avoid: Burned-in RTC timecode on every frame; duplicates of Ford's colour footage
  - 0:08-0:24 (8-24 s): Japanese planes overhead, low [timecode burned in]
  - 0:36-0:52 (36-52 s): Formation over the sea, flak bursts
  - 0:52-1:12 (52-72 s): Mitscher and officers at the island [Hornet]
  - 1:24-1:36 (84-96 s): Planes on deck ready to launch
  - 1:40-2:00 (100-120 s): 5-inch guns trained over the sea
  - 2:16-2:32 (136-152 s): Carrier island from the deck (Hornet)
  - 2:52-3:00 (172-180 s): B-17 on the Midway strip
  - 3:12-4:40 (192-280 s): Burning oil tanks, black smoke over Midway [B&W of Ford's colour]
  - 4:44-5:28 (284-328 s): Wrecked hangar and twisted steel on Midway
- `nara_77473` 428-NPC-5382: Battle of Midway - Part II | 1944-09-21 | 1920x1080 | 9:03 | https://catalog.archives.gov/id/77473 | rights: NARA useRestriction: {"note": "Some or all of this material may be restricted by copyright or other intellectual property restrictions.", "status": "Restricted - Possibly"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record) - RIGHTS DOUBT: NARA flags "Restricted - Possibly" (probably a blanket flag; ask the owner before use)
  - **ILLUSTRATIVE:** Ford's carrier scenes were shot aboard USS Hornet (CV-8) and over Task Force 16, NOT Yorktown
  - shows: JOHN FORD 'THE BATTLE OF MIDWAY' (1942), PART II, NARA 428-NPC-5382 HD transfer: aerial of the task force with ships turning, a carrier seen from a plane (Hornet), SBDs in flight, SBD and TBD/F4F launches from a carrier deck, flak bursts and quad 1.1-inch guns firing, a downed plane smoking on the sea, a distant ship hit with smoke on the horizon, posed pilots in cockpits, wrecked Midway, PBY in flight, rescued and wounded airmen unloaded from a PBY into ambulances, wrecked hangar, funeral on Midway, PT boats carrying flag-draped caskets, oil smoke, tally cards
  - does NOT show: Not Yorktown: the carrier is Hornet (Ford's cameramen were in Hornet/TF 16 and on Midway). The smoke on the horizon at 2:12-2:20 is not identified on screen - do NOT caption it as Yorktown without proof. 6:16-7:44 funeral with flag-draped caskets (no bodies visible) - use with care. RIGHTS: NARA flags this item 'Restricted - Possibly' (blanket flag; Ford's film is a US Navy production, widely held PD) - note for owner.
  - avoid: 0:00-0:06 NARA logo; 6:16-7:04 funeral (flag-draped caskets) only with care; 8:08-8:56 tally cards (4 carriers sunk etc.); 8:56 end
  - 0:08-0:18 (8-18 s): Planes over the fleet, ships turning white wakes [good]
  - 0:20-0:28 (20-28 s): Carrier from the air (Hornet), escort behind [strong]
  - 0:28-0:36 (28-36 s): SBDs in formation over clouds
  - 0:44-1:00 (44-60 s): Deck crowded with planes; SBD/TBD take off
  - 1:00-1:08 (60-68 s): SBD lifts off the bow, close
  - 1:12-1:20 (72-80 s): Flak bursts against the sky
  - 1:40-1:44 (100-104 s): Downed plane burning on the sea, smoke [good]
  - 1:56-2:08 (116-128 s): Quad 1.1-inch gun firing, flak
  - 2:12-2:24 (132-144 s): Dense flak bursts
  - 2:28-2:40 (148-160 s): Distant ship hit: smoke and flame on the horizon [UNIDENTIFIED ship - do not name]
  - 2:48-3:00 (168-180 s): Pilot climbs from the cockpit, posed
  - 3:20-3:48 (200-228 s): Burned Midway: debris, smoke, albatross
  - 3:56-4:08 (236-248 s): PBY in flight from a nearby plane
  - 4:16-4:56 (256-296 s): Wounded airmen helped from a PBY, crowd [faces]
  - 5:40-6:12 (340-372 s): Wrecked hangar steelwork
  - 7:08-7:44 (428-464 s): PT boats with flag-draped caskets head out [solemn, no bodies]
  - 7:48-8:04 (468-484 s): Man with binoculars, black smoke behind
- `nara_77484` 428-NPC-5416: BATTLE OF MIDWAY (PART 1) |  | 1920x1080 | 9:49 | https://catalog.archives.gov/id/77484 | rights: NARA useRestriction: {"status": "Undetermined"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - **ILLUSTRATIVE:** Midway ISLAND (Sand/Eastern Island) under air attack 4 Jun 1942 - not Yorktown
  - shows: JOHN FORD 'THE BATTLE OF MIDWAY' (1942, US Navy, Field Photographic Branch), PART 1, NARA 428-NPC-5416 HD transfer (1920x1080, 4:3 pillarboxed, Technicolor blow-up of 16 mm Kodachrome): titles, animated globe, PBY patrol plane over clouds and its crew, Midway shoreline and PT boat, PBYs at the seaplane ramp, Marines marching, Laysan albatrosses, dusk silhouettes, B-17s and crews on the Midway airstrip, the 4 June Japanese air raid: AA guns firing, flak bursts, Japanese planes overhead, bomb bursts, the flag raised in smoke, burning hangar and the oil tanks burning with huge black smoke
  - does NOT show: No Yorktown, no carrier in Part 1. 4:48-5:12 are Ford's staged home-front inserts (family in a living room, girl on the phone) - avoid. Colour is Ford's grade; the film carries Ford's narration and music (strip it). Albatross shots and dusk silhouettes are staged/atmosphere.
  - avoid: 0:00-1:00 NARA logo, slate, titles, text card; 4:48-5:12 staged home-front inserts; 5:56-6:12 white/blank; 9:28 white; 9:36-end title, green frame, End of Recording
  - 1:04-1:20 (64-80 s): PBY Catalina in flight above clouds [colour, good]
  - 1:20-1:32 (80-92 s): PBY crew: waist gunner in goggles scanning
  - 1:56-2:08 (116-128 s): PBYs at the seaplane ramp, crew on the wings
  - 2:28-2:48 (148-168 s): Laysan albatrosses on Midway's sand (gooney birds) [atmosphere]
  - 3:52-4:32 (232-272 s): B-17s and crews on the Midway airstrip
  - 5:16-5:48 (316-348 s): B-17s taxi on the coral strip
  - 6:16-6:24 (376-384 s): Marine at an AA gun, gun firing
  - 6:20-6:28 (380-388 s): Flak bursts over the sea [good]
  - 6:44-6:52 (404-412 s): Japanese planes over Midway
  - 7:12-7:26 (432-446 s): Bomb bursts and smoke on Midway [shaky, real]
  - 7:44-7:52 (464-472 s): US flag raised amid smoke, Marines [iconic Ford shot]
  - 8:08-8:16 (488-496 s): Burning hangar
  - 8:40-9:04 (520-544 s): Oil tanks burn, huge black smoke and flames [strongest]
  - 9:08-9:20 (548-560 s): Burning hangar frame, smoke
- `nara_79079` 428-NPC-11584: BATTLE OF MIDWAY & PEARL HARBOR MN-1433 | 1942-01-01 | 720x480 | 12:35 | https://catalog.archives.gov/id/79079 | rights: NARA useRestriction: {"status": "Undetermined"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - **ILLUSTRATIVE:** Raw colour outtakes (MN-1433): PT boats, Midway, Pearl Harbor - not Yorktown except possibly the hazy carrier 7:08-7:28 (unidentified)
  - shows: MN-1433 RAW COLOUR FOOTAGE (428-NPC-11584 'Battle of Midway & Pearl Harbor'): searchlight on a ship's mast, PT boats running at speed toward Midway seen from a ship's rail, Midway shore, a submarine and a battleship at Pearl Harbor, PBY at the ramp, albatrosses, dusk silhouettes, a CARRIER AT SEA IN HAZE (7:08-7:28), Marine colour guard, cockpit of a moving vehicle on the Midway strip, bombs loaded under a wing, black smoke over Midway, a burning hangar and men watching, wreckage
  - does NOT show: Unedited 16 mm colour, blue cast, soft; no narration. The carrier at 7:08-7:28 is not identified - do not call it Yorktown. No Yorktown damage.
  - avoid: 0:00-0:23 slate and black; 9:04-9:20 sky only; 9:24-10:32 windshield POV (long); 12:12-end END OF RECORDING
  - 0:48-1:04 (48-64 s): PT boats run at speed in a line [good]
  - 3:44-4:08 (224-248 s): PT boat at speed, clouds [good]
  - 5:48-5:56 (348-356 s): Battleship at Pearl Harbor, mountains
  - 6:40-6:50 (400-410 s): PBY at the ramp, men in the water
  - 6:36-7:04 (396-424 s): Ship silhouette at sunset [atmosphere]
  - 7:08-7:28 (428-448 s): Carrier at sea in haze, broadside [UNIDENTIFIED carrier]
  - 7:44-8:00 (464-480 s): Marine colour guard, flags, AA gun
  - 8:52-9:00 (532-540 s): Japanese planes in the sky
  - 10:36-10:52 (636-652 s): Bombs hung under a wing
  - 10:56-11:08 (656-668 s): Black smoke over Midway
  - 11:08-11:36 (668-696 s): Burning hangar, men watching [strong]
- `nara_79156` 428-NPC-11847: BATTLE OF MIDWAY AND PEARL HARBOR (DAMAGE) MN-1433<*>NEW PRINT-12/14/77 | 1942-01-01 | 720x480 | 6:53 | https://catalog.archives.gov/id/79156 | rights: NARA useRestriction: {"status": "Undetermined"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - **ILLUSTRATIVE:** Midway island damage + a carrier deck in TF 16 (Hornet/Enterprise) - not Yorktown
  - shows: MN-1433 RAW COLOUR (428-NPC-11847, 1977 new print): Midway after the 4 June raid - wrecked buildings, a burning fuel tank farm with a huge black column of smoke behind a water tower, a corpsman with a Red Cross armband sitting in wreckage, flaming oil fire and burning roof, twisted hangar steel; a CARRIER at speed seen from a ship (2:32-2:40), aviators in yellow life vests on a carrier deck, a deck officer in white running, officers in a ready room/at the island, a destroyer on the horizon, the island superstructure silhouetted against the sky, SBD pilots posing by an SBD numbered 10 with mission flags, a TBD/SBD landing approach low over the sea
  - does NOT show: Carrier at 2:32 is not identified (TF 16 - Hornet or Enterprise per Ford's unit); do not call it Yorktown. 6:32 is a 1970s Kodak colour-test card (girl) - AVOID. Soft blue-cast 16 mm.
  - avoid: 0:00-0:15 slate/black; 6:12 dark; 6:32 Kodak colour-test girl (1970s) AVOID; 6:36-end END OF RECORDING
  - 0:16-0:28 (16-28 s): Wrecked buildings on Midway, smoke beyond
  - 0:40-1:00 (40-60 s): Black smoke column from burning tanks, water tower [strong]
  - 1:40-1:56 (100-116 s): Fire and black smoke, flames on a roof [strong colour]
  - 2:16-2:32 (136-152 s): Twisted hangar steel against the sky
  - 2:32-2:40 (152-160 s): Carrier at speed from a ship [UNIDENTIFIED carrier]
  - 2:44-2:56 (164-176 s): Aviators in yellow life vests on deck
  - 3:16-3:36 (196-216 s): Officers and pilots crowd at the island
  - 3:52-4:08 (232-248 s): Destroyer on the horizon
  - 4:16-4:44 (256-284 s): Carrier island silhouette against the sky [TF 16 carrier]
  - 4:48-5:00 (288-300 s): Pilots by SBD '10' with mission flags
  - 6:16-6:28 (376-388 s): Plane on approach low over the sea

### Film group C: Carrier operations 1942 - Yorktown-class stand-ins, SBD/TBD/F4F (ILLUSTRATIVE unless stated) (8)

- `ia_NPC_11588` Battle Of Midway & Pearl Harbor (Damage) 1942 (archive.org NPC-11588) | 1942 | 1280x720 | 11:45 | https://archive.org/details/NPC-11588 | rights: archive.org licenseurl: http://creativecommons.org/publicdomain/mark/1.0/; creator: United States. Navy; copy of NARA 79083 (useRestriction status: Undetermined); US Navy / US gov film
  - **ILLUSTRATIVE:** ILLUSTRATIVE: Task Force 16 carrier and escorts (Ford/MN-1433 raw colour) - NOT Yorktown; people not identified
  - shows: MN-1433 RAW COLOUR (NPC #11588, archive.org copy of NARA 79083; record: plane low over water, combat planes, .50-cal firing, crewmen carry fire bottles on a carrier's flight deck, deck-edge elevator rises with crewmen, two sailors look up, Marine looks out to sea, DD under way ...): a plane low over the sea past a cruiser, a gunner in silhouette, deck crew running with fire bottles on a pitching flight deck, an LSO waving, a Marine sergeant in an overcoat scanning the sky, a destroyer astern, a cruiser's bridge with flag, a carrier on the horizon and at speed (2:56), signalman with flags, SBD passing very close (3:20-3:28), ships and a plane splashing on the horizon, sailors and officers in khaki caps and leather jackets on a bridge wing, an officer in blues with four stripes at the bridge, a crowded carrier deck with planes, a 1.1-inch/20 mm mount firing, torpedo tubes, FLAK BURSTS filling the sky (9:36-10:08), the whole crew massed on a carrier's flight deck (10:16-11:16)
  - does NOT show: Not Yorktown; ship names not legible. The officers on the bridge are NOT identified - do not name them (no Fletcher/Spruance claims). Colour faded, yellow cast in places.
  - avoid: 0:00 white; 0:24-0:28 dark; 0:56 black; 1:04 dark; 5:24 dark; 6:20 dark; 8:16 flare; 9:28 dark; 11:20-11:28 black; 11:40 end flare
  - 0:16-0:24 (16-24 s): Plane low over the sea past a cruiser
  - 1:00-1:12 (60-72 s): Deck crew run with fire bottles on the flight deck [good]
  - 1:16-1:24 (76-84 s): LSO waves a plane in
  - 1:24-1:36 (84-96 s): Marine sergeant in overcoat scans the sky [faces]
  - 2:56-3:00 (176-180 s): Carrier at speed from a cruiser [TF 16]
  - 3:04-3:16 (184-196 s): Signalman with flags at a searchlight
  - 3:20-3:32 (200-212 s): SBD flashes past close [strong]
  - 4:24-4:56 (264-296 s): Officers in khaki caps and leather jackets on the bridge wing [UNIDENTIFIED officers]
  - 7:08-7:20 (428-440 s): Deck park and crowd on a carrier
  - 7:52-8:08 (472-488 s): Captain in blues on the bridge [UNIDENTIFIED]
  - 8:20-9:08 (500-548 s): AA mount firing, gunners in helmets [good]
  - 9:36-10:12 (576-612 s): Flak bursts fill the sky over the sea [strong]
  - 10:24-11:16 (624-676 s): Whole crew massed on the flight deck
- `ia_NPC_11589` Battle Of Midway & Pearl Harbor (Damage) MN-1433 1942 (archive.org NPC-11589) | 1942 | 1280x720 | 13:04 | https://archive.org/details/NPC-11589 | rights: archive.org licenseurl: http://creativecommons.org/publicdomain/mark/1.0/; creator: United States. Navy; copy of NARA 79084 (useRestriction status: Undetermined); US Navy / US gov film
  - **ILLUSTRATIVE:** ILLUSTRATIVE: USS ENTERPRISE (CV-6) and her cruisers (Salt Lake City, Northampton) per the NARA record, early 1942 - Yorktown's sister, NOT Yorktown
  - shows: MN-1433 RAW COLOUR (NPC #11589, archive.org copy of NARA 79084; record: '1) LS port side of carrier underway - ENTERPRISE CV-6 ... SALT LAKE CITY CA-25 ... NORTHAMPTON CA-26'): a carrier on the horizon, men on a cruiser's bridge, SBD in the sky, ships in line, a cruiser's wake, SOC floatplane hoisted aboard, a heavy cruiser at speed, SBDs with early-1942 red-and-white striped rudders on deck with crowds of crew, planes landing and catching the wire, deck crew running, SBDs low over the sea, a destroyer, a lookout in silhouette against a sunset, signal flags snapping, a fleet oiler refuelling in heavy seas, 5-inch gun crew in foul-weather gear, a sailor shading his eyes, cruiser turrets plunging into spray, the CARRIER (Enterprise) broadside in silhouette at sea (11:28-12:04), crew assembled in the hangar
  - does NOT show: Not Yorktown: the record names Enterprise. Uploader's 1280x720 .mov is an SD upscale; colour faded (yellow/blue casts). Japanese attack not shown.
  - avoid: 0:00-0:03 grey; 1:32-1:36 and 5:36-5:52 blank; 7:52 grey; 9:44 blur; 12:08-end dark hangar
  - 0:04-0:08 (4-8 s): Carrier on the horizon [Enterprise]
  - 1:04-1:12 (64-72 s): SOC floatplane hoisted aboard a cruiser
  - 1:20-1:32 (80-92 s): Heavy cruiser at speed (Salt Lake City)
  - 2:20-2:32 (140-152 s): SBD wing with star, close, on deck
  - 2:32-2:40 (152-160 s): SBD lands on the deck
  - 2:56-3:08 (176-188 s): SBDs with striped rudders, crew crowd the deck [early 1942 markings]
  - 3:28-3:40 (208-220 s): Plane lands and crew run to it
  - 4:16-4:28 (256-268 s): SBD low over the sea
  - 4:28-4:52 (268-292 s): Planes land on deck, sea behind
  - 5:12-5:16 (312-316 s): Lookout with binoculars at sunset [silhouette]
  - 6:28-6:36 (388-396 s): Signal flags whipping in the wind [colour]
  - 6:44-7:00 (404-420 s): SBD lands and taxis forward
  - 8:04-8:16 (484-496 s): Fleet oiler alongside in heavy seas [fuelling at sea]
  - 10:24-10:40 (624-640 s): 5-inch gun crew in foul-weather gear
  - 10:44-10:52 (644-652 s): Sailor shading his eyes scanning the sea
  - 10:56-11:12 (656-672 s): Cruiser turrets plunge into spray [strong]
  - 11:28-12:04 (688-724 s): Carrier broadside silhouette at sea (Enterprise) [best sister-ship shot]
- `ia_NPC_2704` Landings And Take Offs Aboard USS Enterprise (CV-6), 1941 - 1942 (archive.org NPC-2704) |  | 1280x720 | 9:35 | https://archive.org/details/NPC-2704 | rights: archive.org licenseurl: http://creativecommons.org/publicdomain/mark/1.0/; creator: United States. Navy; copy of NARA 76520 (useRestriction status: Undetermined); US Navy / US gov film
  - **ILLUSTRATIVE:** ILLUSTRATIVE: USS ENTERPRISE (CV-6), 1941-42, per NARA - Yorktown's sister; the deck work is the same as aboard Yorktown
  - shows: B&W (NPC #2704 'Landings and take-offs aboard USS Enterprise (CV-6), 1941-1942'): fleet units at sea at dusk, evening sky, the landing signal officer with paddles (many angles), SBD and TBD take-offs and landings, an SBD catching the wire, a plane boltering, deck park of TBDs/SBDs spotted aft, deck crews folding wings and pushing planes, plane-handlers in a crowd, an F4F/SBD crash on deck (7:40-7:48, planes piled), Vice Admiral Halsey with binoculars and a close-up (8:04-8:20), formations of planes overhead
  - does NOT show: Burned-in 'RTC' timecode on EVERY frame (crop/mask). Enterprise, not Yorktown. Overview reviewed to 8:30; the last 1:05 only skimmed.
  - avoid: Burned-in RTC timecode on every frame; 0:24 white, 0:28 black; 3:56-4:36 grey sky; 2:28 white
  - 0:32-0:44 (32-44 s): Fleet at sea at dusk, sun on the water [atmosphere]
  - 0:48-1:00 (48-60 s): LSO with paddles from below [strong]
  - 1:04-1:16 (64-76 s): SBD lands and taxis
  - 1:20-1:36 (80-96 s): Planes land on the deck
  - 2:16-2:40 (136-160 s): LSO waves aircraft in
  - 2:48-3:00 (168-180 s): SBD/F4F lands, gear down
  - 3:20-3:32 (200-212 s): Deck park of SBDs, crews at work [strong]
  - 3:32-3:52 (212-232 s): Deck crews fold wings, push planes
  - 4:44-5:16 (284-316 s): Formations of planes overhead
  - 5:44-6:12 (344-372 s): Planes land, seen down the deck [good]
  - 7:24-7:48 (444-468 s): Deck park spotted aft, crews
  - 7:40-7:52 (460-472 s): Crash on deck, crowd around the wreck [accident]
  - 8:04-8:20 (484-500 s): Halsey with binoculars, then close-up (8:04-8:20) [Halsey (Enterprise) - not a Yorktown person]
- `ia_NPC_4534` USS Wasp [Hornet] Operating: Planes Crash; Landings; Fueling At Sea; Tokyo Raid (archive.org NPC-4534) | 1942 | 640x360 | 8:36 | https://archive.org/details/NPC-4534 | rights: archive.org licenseurl: http://creativecommons.org/publicdomain/mark/1.0/; creator: United States. Navy; copy of NARA 77150 (useRestriction status: Undetermined); US Navy / US gov film
  - **ILLUSTRATIVE:** ILLUSTRATIVE: Hornet (record says 'USS Wasp [Hornet]') and TF 16, spring 1942 - not Yorktown
  - shows: B&W with burned-in RTC timecode (NPC #4534 'USS Wasp [Hornet] operating: planes crash; landings; fueling at sea; Tokyo Raid'): carriers on the horizon, a cruiser bow throwing spray, SOC floatplanes landing and being hoisted by crane (1:00-2:56), F4F and SBD landings on a carrier deck (3:12-5:40, very good set), a crowd around a crashed plane on deck, a lookout with binoculars in silhouette, men in foul-weather gear, sailors waving, a plane flying low, a CXAM-type radar/rangefinder dish
  - does NOT show: Burned-in RTC timecode on EVERY frame (crop/mask). Hornet, not Yorktown. Duplicates some shots of ia_NPC_11589.
  - avoid: Burned-in RTC timecode on every frame; 5:56-6:24 grey; 7:00-7:32 empty sea
  - 0:08-0:16 (8-16 s): Carrier on the horizon
  - 0:16-0:20 (16-20 s): Cruiser bow in spray
  - 0:56-1:24 (56-84 s): SOC floatplane taxis to the crane and is hooked
  - 1:44-2:20 (104-140 s): SOC hoisted aboard by crane, crew [good]
  - 3:08-3:20 (188-200 s): SBD lands past a destroyer
  - 3:24-3:36 (204-216 s): SBD on final approach, LSO [good]
  - 3:44-3:56 (224-236 s): SBD lands with tailhook down
  - 4:20-4:36 (260-276 s): Planes land, seen down the deck
  - 4:52-5:00 (292-300 s): Crowd around a crashed plane on deck
  - 5:20-5:40 (320-340 s): Plane lands, deck crew run
  - 5:44-5:56 (344-356 s): Lookout with binoculars in silhouette [strong]
- `ia_NPC_804` Aircraft Carrier Activities, 1942 Doolittle Raid (archive.org NPC-804) | 1942-04 | 640x360 | 6:41 | https://archive.org/details/NPC-804 | rights: archive.org licenseurl: http://creativecommons.org/publicdomain/mark/1.0/; creator: United States. Navy; copy of NARA 6535579 (useRestriction status: not checked); US Navy / US gov film
  - **ILLUSTRATIVE:** ILLUSTRATIVE: Task Force 16 (Hornet & Enterprise) April 1942, Doolittle Raid sortie - not Yorktown; same material as ia_NPC_11589 in another print
  - shows: COLOUR print with burned-in timecode (NPC #804 'Aircraft carrier activities, 1942 Doolittle Raid'; NARA: planes over task force - CVs, CAs, DDs; CA bow takes spray; SOC passes; HORNET & ENTERPRISE; SOC lands in slick, hooks on mat ...): carriers on the horizon, a cruiser bow in spray, SOC Seagull floatplanes flying, landing in the slick and hooked onto the recovery mat, an oiler refuelling a cruiser in heavy seas
  - does NOT show: Burned-in timecode at the bottom of EVERY frame (crop). Faded purple/green colour. Same footage as ia_NPC_11589 / ia_NPC_4534 - use once.
  - avoid: Burned-in timecode on every frame; 0:00-0:08 dark; 2:12-2:24 very dark
  - 0:12-0:20 (12-20 s): Carrier on the horizon [Hornet/Enterprise]
  - 0:28-0:36 (28-36 s): SOC floatplane in flight
  - 1:04-1:24 (64-84 s): SOC taxis onto the recovery mat in heavy sea
  - 3:16-4:00 (196-240 s): Oiler refuels alongside in heavy seas [good]
- `nara_79158` 428-NPC-11849: BATTLE OF MIDWAY AND PEARL HARBOR (DAMAGE) MN-1433<*>NEW PRINT-12/14/77 | 1942-01-01 | 720x480 | 12:08 | https://catalog.archives.gov/id/79158 | rights: NARA useRestriction: {"status": "Undetermined"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - **ILLUSTRATIVE:** ILLUSTRATIVE carrier operations 1942 (TF 16 carrier, cruisers) - not Yorktown; TBF Avengers at 9:20-10:12 suggest part is after Midway
  - shows: MN-1433 RAW COLOUR (428-NPC-11849): a cruiser's forward 8-inch turrets plunging through heavy seas, bow spray, flight crews in foul-weather gear, an SOC Seagull floatplane taxiing onto a recovery sled alongside a cruiser and hoisted, a carrier deck: planes landing past the island and spectators, SBDs taxi forward, landing signal officer with paddles waving planes in, deck park of SBDs with wings folded, SBD taking off and climbing away, 5-inch/38 AA gun crew in silhouette, SBD in flight close alongside the camera plane, TBF Avengers with folded wings spotted, a plane landing and catching the wire, a destroyer's torpedo tubes trained out over the sea
  - does NOT show: Not Yorktown: ship names not legible; NARA lists Enterprise / Salt Lake City / Northampton in this MN-1433 series. TBF Avengers (9:20-10:12) were not aboard Yorktown at Midway - do not use for VT-3. Blue cast, soft.
  - avoid: 0:00-0:15 slate; 0:16 '18' leader; 1:28-1:48 dark; 2:00-2:28 dark; 4:44-5:08 dark; 5:08-5:12 orange flash; 8:48 white; 11:48-end END OF RECORDING
  - 0:20-0:44 (20-44 s): Cruiser's forward turrets plunge into heavy sea [strong]
  - 2:28-3:04 (148-184 s): SOC floatplane taxis to the recovery sled [good]
  - 5:16-5:36 (316-336 s): Plane lands past the island, crowd on deck
  - 5:36-5:48 (336-348 s): Deck crew run, SBDs taxi forward
  - 6:08-6:24 (368-384 s): SBD takes off into a cloudy sky [good]
  - 6:40-7:00 (400-420 s): LSO with paddles brings a plane in [good]
  - 7:20-7:40 (440-460 s): Deck park of SBDs with folded wings
  - 8:04-8:16 (484-496 s): SBD climbs away past the camera [good]
  - 8:20-8:32 (500-512 s): 5-inch AA gun crew in silhouette, smoke
  - 8:56-9:08 (536-548 s): SBD in flight close alongside [good]
  - 10:16-10:32 (616-632 s): Plane lands and catches the wire
  - 10:36-11:04 (636-664 s): Destroyer torpedo tubes trained over the sea
- `nara_81714` 428-NPC-21953: BATTLE OF MIDWAY MN-1433 | 1957-01-01 | 1920x1080 | 4:28 | https://catalog.archives.gov/id/81714 | rights: NARA useRestriction: {"status": "Undetermined"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - **ILLUSTRATIVE:** Yorktown-class carrier bow-on at sea (UNIDENTIFIED) seen from an escort, 1942 - stand-in
  - shows: MN-1433 COLOUR (428-NPC-21953, 1957 compilation, HD 1920x1080 pillarboxed, clean restored colour): two officers in khakis/whites at a ship's rail, one shading his eyes, an officer with a clipboard; sailors handling 5-inch shells in harbour (ammunition loading with a cargo net, rows of shells); at sea from a cruiser/destroyer: a 5-inch/38 mount and the wake, a ship following astern, a twin 5-inch/38 gun crew training out, SBD Dauntlesses wheeling overhead, a splash in the sea, a YORKTOWN-CLASS CARRIER BOW-ON on the horizon past an AA gun, then closer bow-on, 20 mm gunners lining a rail
  - does NOT show: No record description. The carrier is a Yorktown-class ship but NOT identified (Yorktown, Enterprise or Hornet) - use only as 'a carrier of her class'. The planes are US SBDs, not Japanese - do not use as the attack. The splash 3:52-4:00 is unexplained.
  - avoid: 0:00-0:07 NARA logo + slate; 3:08 and 3:24-3:32 empty sky; 4:24-end End of Recording
  - 0:08-0:30 (8-30 s): Officers at the rail, one shades his eyes [HD colour, good faces]
  - 0:36-1:32 (36-92 s): Sailors load 5-inch shells in harbour [good activity]
  - 1:32-1:52 (92-112 s): 5-inch mount and wake at sea
  - 1:52-2:16 (112-136 s): Ship following astern in the wake
  - 2:28-2:52 (148-172 s): 5-inch/38 gun crew trains out, spray [strong]
  - 2:58-3:20 (178-200 s): SBD wheels overhead
  - 3:46-3:56 (226-236 s): SBD passes, banking
  - 4:04-4:12 (244-252 s): Yorktown-class carrier on the horizon past an AA gun [stand-in, class]
  - 4:12-4:22 (252-262 s): Yorktown-class carrier bow-on, closer [best stand-in carrier shot]
  - 4:22-4:24 (262-264 s): 20 mm gunners at the rail
- `nara_81715` 428-NPC-21954: BATTLE OF MIDWAY MN-1433 | 1942-01-01 | 720x480 | 11:13 | https://catalog.archives.gov/id/81715 | rights: NARA useRestriction: {"status": "Undetermined"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - **ILLUSTRATIVE:** Carrier landings by an UNIDENTIFIED Yorktown-class carrier, early 1942 (red-and-white striped rudders = before mid-May 1942); Pearl Harbor 1942
  - shows: MN-1433 COLOUR (428-NPC-21954, HD-scanned 720x480): quad 1.1-inch gun crew in spray, flak bursts, a deck park of SBDs seen from above, SBD Dauntlesses with early-1942 striped rudders landing on a carrier, the tall island with tripod mast behind them (Yorktown-class silhouette), a crowded warship with a hammerhead crane and flag at Pearl Harbor, a battleship under repair/refloated in the yard with tugs, a tray of medals, sailors in whites at an awards ceremony on a submarine and on the pier, flight over Oahu (Mokoli'i islet, Kaneohe), PBYs landing and beached at Kaneohe with a flagman, fighters over an airfield
  - does NOT show: The carrier is NOT identified in the record: Yorktown-class island (Yorktown, Enterprise or Hornet) - do not call it Yorktown on screen; at best 'a carrier like Yorktown'. The award ceremony is not identified as Coral Sea. Long empty-sky shots 0:36-1:08.
  - avoid: 0:00-0:07 NARA logo + slate; 0:36-1:08 empty sky; 5:08-5:16 sky/tilt; 8:00-8:08 dark; 10:04-10:40 cloud only; 11:00-end white/yellow leader
  - 0:08-0:22 (8-22 s): Quad 1.1-inch gun crew, waves breaking [good]
  - 0:24-0:34 (24-34 s): Deck park of SBDs from above
  - 1:12-1:20 (72-80 s): SBD touches down, close [good]
  - 1:20-1:40 (80-100 s): SBDs land past the tall island [Yorktown-class island, striped rudders]
  - 2:04-2:20 (124-140 s): SBD lands against the island
  - 2:32-2:44 (152-164 s): SBD with striped rudder lands, close [strong]
  - 3:16-3:24 (196-204 s): SBD lands, wheels close to camera
  - 3:24-3:56 (204-236 s): Crowded warship, hammerhead crane, flag, Pearl Harbor
  - 4:32-4:48 (272-288 s): Battleship under repair with tugs, Pearl Harbor [Pearl damage theme]
  - 4:48-4:56 (288-296 s): Tray of medals (Navy Cross / Silver Star)
  - 5:28-6:04 (328-364 s): Sailors in whites at an awards ceremony
  - 8:12-8:20 (492-500 s): Mokoli'i islet from the air, Oahu
  - 8:56-9:12 (536-552 s): PBY lands at Kaneohe, flagman
  - 9:40-10:00 (580-600 s): PBY beached, men in the water

### Film group D: Pearl Harbor and Oahu 1942 (Navy Yard, salvage) - ILLUSTRATIVE (5)

- `ia_NPC_11587` Battle Of Midway & Pearl Harbor (Damage) (archive.org NPC-11587) | 1942 | 1280x720 | 11:09 | https://archive.org/details/NPC-11587 | rights: archive.org licenseurl: http://creativecommons.org/publicdomain/mark/1.0/; creator: United States. Navy; copy of NARA 79082 (useRestriction status: Undetermined); US Navy / US gov film
  - **ILLUSTRATIVE:** ILLUSTRATIVE: Honolulu and the Pearl Harbor Navy Yard in 1942 (Ford/Toland unit, colour) - the yard and dry docks where Yorktown was patched, but NOT Yorktown
  - shows: MN-1433 RAW COLOUR (NPC #11587, archive.org copy of NARA 79082 'Battle of Midway & Pearl Harbor (Damage)'; record: boarded-up buildings, ships approach the harbour, CPO at a .50-cal in a building, sentry in the mountains, train, trenches dug by bulldozer, civilians dig trenches ...): boarded-up Honolulu storefronts with lattice blast screens, the harbour entrance with a freighter, a machine gun on a waterfront roof, a soldier with fixed bayonet silhouetted on a ridge, Oahu mountains, a steam train hauling lumber, a bulldozer digging trenches, civilians digging slit trenches under palms, an O.C.I. Ford-Toland slate, a SUBMARINE AND SHIPS IN A DRY DOCK at the Navy Yard (7:40-8:16), long pan over the Navy Yard and dry docks from a hammerhead crane (8:20-9:48), Pearl Harbor and Ford Island, the yard's gantry crane over a dock (10:48-11:00)
  - does NOT show: Not Yorktown, not her repair: the ship in the dry dock is a submarine/small craft. Date within 1942 not stated (the Ford-Toland unit filmed in early-mid 1942). The yard pan looks through crane girders.
  - avoid: 1:52 flash; 2:16-3:00 dark mountain landscape (long); 6:52 white flare; 7:36 O.C.I. CONFIDENTIAL slate; 11:04-end light flares
  - 0:08-0:32 (8-32 s): Boarded-up Honolulu storefront, car passes [war footing]
  - 0:44-1:00 (44-60 s): Lattice blast screens on shop windows, pedestrians
  - 1:20-1:32 (80-92 s): Freighter entering Pearl Harbor
  - 1:32-1:48 (92-108 s): Machine gun on a roof over the harbour [good]
  - 1:56-2:16 (116-136 s): Soldier with fixed bayonet silhouetted on a ridge [strong]
  - 3:04-3:48 (184-228 s): Steam train hauling lumber, sugar-mill landscape
  - 5:28-5:48 (328-348 s): Bulldozer digs a trench
  - 6:56-7:32 (416-452 s): Civilians dig slit trenches under palm trees
  - 7:40-8:16 (460-496 s): SUBMARINE AND SHIPS IN A NAVY YARD DRY DOCK, workers [best dry-dock b-roll (not Yorktown)]
  - 8:20-9:48 (500-588 s): Pan over the Navy Yard and dry docks from a crane [the yard that repaired her]
  - 9:52-10:40 (592-640 s): Pearl Harbor and Ford Island, ships at moorings
  - 10:48-11:00 (648-660 s): Yard gantry crane over a dock
- `nara_79080` 428-NPC-11585: BATTLE OF MIDWAY & PEARL HARBOR (DAMAGE) MN-1433 | 1942-01-01 | 720x480 | 12:45 | https://catalog.archives.gov/id/79080 | rights: NARA useRestriction: {"status": "Undetermined"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - **ILLUSTRATIVE:** Pearl Harbor / Honolulu 1942 and a destroyer at sea - not Yorktown
  - shows: MN-1433 RAW COLOUR (428-NPC-11585 'Battle of Midway & Pearl Harbor (Damage)'): workers on a hanging stage painting a huge warehouse wall at Pearl Harbor, Navy Yard buildings, a cargo ship at the pier, sailors at a pile of pneumatic tools, a 'CONFIDENTIAL' slate, cranes lifting concrete air-raid shelter arches, aerial pan over Pearl Harbor and Ford Island, the Navy Yard with a hammerhead crane and ships in dock (3:00-3:16), an MP directing traffic in downtown Honolulu, P-40 nose art, gun crews and men at sea, a destroyer's depth-charge racks/K-guns, a lookout, a mast, a floating drydock section, quad 1.1-inch mount, plotting room, a smoke generator firing, burning plane wrecks on an airfield, a burning battleship superstructure
  - does NOT show: Not Yorktown and not the drydock repair of Yorktown: the Navy Yard shots 3:00-3:16 show the yard in general. 11:24-12:16 burning cage-mast battleship looks like a STUDIO MINIATURE (Ford/Toland 'December 7th' style) - do NOT use as real Pearl Harbor. 10:00-11:20 burning planes on a strip: origin unclear (possibly staged) - check before use.
  - avoid: 0:00-0:15 slate and black; 1:24 CONFIDENTIAL slate; 6:32-7:44 very dark night/underexposed; 11:24-12:16 miniature battleship fire (staged); 12:20-end END OF RECORDING
  - 0:16-0:44 (16-44 s): Painters on a hanging stage, huge Pearl Harbor warehouse wall [1942 yard work]
  - 1:44-2:08 (104-128 s): Crane lifts concrete shelter arches, workers
  - 2:28-2:36 (148-156 s): Pearl Harbor from the air, Ford Island
  - 2:56-3:16 (176-196 s): Navy Yard: hammerhead crane, ships in dock, harbour [best yard view (generic)]
  - 3:16-3:40 (196-220 s): MP directs traffic in downtown Honolulu
  - 5:00-5:12 (300-312 s): Floating drydock section at sea
  - 8:00-8:12 (480-492 s): Quad 1.1-inch AA mount on a ship
  - 8:48-9:00 (528-540 s): Officer with binoculars on a bridge
  - 9:28-9:44 (568-584 s): Smoke generator puffs white smoke
- `nara_79157` 428-NPC-11848: BATTLE OF MIDWAY AND PEARL HARBOR (DAMAGE) MN-1433<*>NEW PRINT 12/15/77 | 1942-01-01 | 720x480 | 13:07 | https://catalog.archives.gov/id/79157 | rights: NARA useRestriction: {"status": "Undetermined"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - **ILLUSTRATIVE:** LOW VALUE: distant bomber formations, a US harbour, houses, a convoy - not Yorktown, not Midway battle action
  - shows: MN-1433 RAW COLOUR (428-NPC-11848): long runs of grey sky with distant formations of four-engine bombers (B-17s, 0:16-6:56), a close formation of B-17s banking at 6:48-6:58, a harbour with hammerhead cranes and a warship fitting out, men digging on a waterfront, wooden houses and a 'Remember Pearl Harbor' sign, a convoy at sea with crowded troops on deck, a candle and Navy eagle insignia (title insert), gun crews at sea, a smiling British/Merchant officer
  - does NOT show: Not Yorktown, not Midway combat. Location of the harbour and houses not stated (US West Coast?). Much of 0:16-6:44 is near-empty sky - skip.
  - avoid: 0:00-0:15 slate; 0:16-6:44 mostly empty sky; 2:12 orange flash; 10:08-10:20 and 11:04-11:12 candle title insert; 12:44-end END OF RECORDING
  - 6:48-7:00 (408-420 s): B-17 formation banks overhead, clear [only good bomber shot]
  - 7:00-7:24 (420-444 s): Harbour with hammerhead cranes and a warship
  - 10:24-10:40 (624-640 s): Gun crew at a deck gun at sea
- `nara_79159` 428-NPC-11850: BATTLE OF MIDWAY AND PEARL HARBOR (DAMAGE) MN-1433<*>NEW PRINT-12/14/77 | 1942-01-01 | 720x480 | 12:30 | https://catalog.archives.gov/id/79159 | rights: NARA useRestriction: {"status": "Undetermined"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - **ILLUSTRATIVE:** LOW VALUE: Army P-40 fighters under camouflage nets on Oahu, pilots in cockpits, sky - not Yorktown, not Midway
  - shows: MN-1433 RAW COLOUR (428-NPC-11850): US Army P-40s parked under camouflage netting on a Hawaiian airfield, nose art, 'CONFIDENTIAL' O.C.I. Ford slates, pilots in P-40 cockpits, coastline with a rock offshore, fighters in the sky, long runs of empty sky with tiny aircraft
  - does NOT show: Army fighters on Oahu, not Navy, not Midway. Long empty-sky runs.
  - avoid: 0:00-0:15 slate; 1:28, 3:24, 6:16-6:24 CONFIDENTIAL slates; 5:28-5:52 grey; 6:28-12:08 mostly empty sky; 12:12-end END OF RECORDING
  - 0:56-1:04 (56-64 s): P-40 under camouflage netting
  - 2:16-2:28 (136-148 s): P-40 pilots in cockpits
  - 4:24-4:40 (264-280 s): Pilot in cockpit adjusts headset, close
  - 6:04-6:12 (364-372 s): Fighters over the coast, rock offshore
- `nara_80313` 428-NPC-16142: PEARL HARBOR ACTIVITIES |  | 720x480 | 9:33 | https://catalog.archives.gov/id/80313 | rights: NARA useRestriction: {"status": "Undetermined"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - **ILLUSTRATIVE:** ILLUSTRATIVE: Pearl Harbor Navy Yard 1942 salvage of sunken battleships - context for the yard that patched Yorktown, not Yorktown
  - shows: B&W (428-NPC-16142 'Pearl Harbor Activities', 1942): the wrecked superstructure of a sunken battleship under salvage, PBYs and an SBD on a Hawaiian airstrip with ground crew pushing planes, PBY taxiing, crowds of yard workers and sailors on the deck of a raised battleship (California/West Virginia type), tugs alongside, pumps discharging water over the side in big arcs, cage/tripod masts, cranes and the yard's hammerhead/gantry, divers' boats, the battleship under the dockyard gantry
  - does NOT show: Not Yorktown and not her drydock repair (May 1942). Ships are not named in the record; the raised battleship is probably USS California (BB-44) - do not name without checking. Soft, grey 16 mm copy.
  - avoid: 0:00-0:15 slate/black; 6:48 white flash; 9:08-end END OF RECORDING
  - 0:16-0:28 (16-28 s): Wrecked battleship superstructure, crane
  - 1:16-1:32 (76-92 s): PBY taxis past sailors on an airstrip
  - 1:40-2:12 (100-132 s): Ground crew push an SBD/fighter, men waving
  - 2:56-3:20 (176-200 s): Crowd of workers on a raised battleship's deck, pumps discharging
  - 4:04-4:48 (244-288 s): Battleship superstructure under salvage, tugs
  - 5:36-6:08 (336-368 s): Workers along the hull, flag [yard work]
  - 6:16-6:24 (376-384 s): Cage mast close-up
  - 6:32-6:48 (392-408 s): Pumps discharge water in arcs from the raised hull [strong]
  - 7:20-7:28 (440-448 s): Battleship under salvage with gantry crane
  - 7:40-8:00 (460-480 s): Pumps pouring water, small boats alongside
  - 8:52-9:04 (532-544 s): Battleship mast under the yard gantry

### Film group E: Yorktown herself before Midway on film (1)

- `ia_NPC_3641` Planes Launched From Yorktown; Sub Scenes; Planes In Flight, WW2 (archive.org NPC-3641) |  | 1280x720 | 11:03 | https://archive.org/details/NPC-3641 | rights: archive.org licenseurl: http://creativecommons.org/publicdomain/mark/1.0/; creator: United States. Navy; copy of NARA 76877 (useRestriction status: Undetermined); US Navy / US gov film
  - **ILLUSTRATIVE:** Only 0:20-0:56 is relevant (carrier deck and launches; NARA says USS YORKTOWN with TBDs/F4Fs/SBDs - pre-war/1941 by the aircraft, ship not legible); the rest is unrelated
  - shows: B&W compilation (NPC #3641, archive.org copy; NARA: 'B-24s attacking ... Adm. Halsey ... various scenes of TBDs, F4Fs, SBs and SBDs being launched from the USS YORKTOWN ... sub interior ... O2Us ...'): bomber formation, a ship's wake, a crowded carrier deck park of biplanes/monoplanes seen from the island (0:24), officers over a chart (Halsey CU at 0:28-0:32), planes taking off from the deck (0:36-0:44), a Yorktown-class carrier broadside with a plane overhead (0:44-0:52), submarine interior and periscope, a diesel engine shop, 1930s biplanes, polo, yacht racing, a mountain, fleet off a beachhead, a 1944-45 carrier, bombs bursting on an island, battleships firing
  - does NOT show: Burned-in 'RTC' timecode on EVERY frame (crop bottom ~15 % or mask). Which carrier is not legible on screen; NARA's description says Yorktown - but the reel mixes years (polo, 1930s biplanes, 1944-45 landings). Do not use anything after 0:56 for Yorktown.
  - avoid: Burned-in RTC timecode on every frame; 0:00 leader; 0:56-11:00 unrelated (submarine, engines, polo, yachts, 1944-45 landings)
  - 0:20-0:24 (20-24 s): Ship's wake at sea [timecode burned in]
  - 0:24-0:28 (24-28 s): Deck park of planes on a carrier from above [Yorktown per NARA (pre-war)]
  - 0:36-0:44 (36-44 s): Planes take off down the deck [Yorktown per NARA]
  - 0:44-0:52 (44-52 s): Yorktown-class carrier broadside, plane passing [per NARA Yorktown - stand-in safe]

### Film group F: Damage control and other ILLUSTRATIVE b-roll (1)

- `nara_78767` 428-NPC-9523: Naval Damage Control Training Center aboard USS "Buttercup" |  | 720x480 | 10:14 | https://catalog.archives.gov/id/78767 | rights: NARA useRestriction: {"status": "Unrestricted"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - **ILLUSTRATIVE:** ILLUSTRATIVE ONLY: 1953 damage-control trainer 'USS Buttercup' (Philadelphia), not 1942, not Yorktown
  - shows: NAMC Philadelphia film of the Naval Damage Control Training Center mock-up ship 'USS Buttercup' (slates dated 2-6-53): sailors in helmets climb ladders through hatches, dog watertight doors and scuttles, open and close hatches, a man in a breathing apparatus lowered through a hatch, hoses run through doors
  - does NOT show: Black and white, 1953, a land-based training mock-up - not wartime, not a carrier. Clapper slates before almost every take (crop them out). Low value; use only as a generic 'damage control' texture, labelled training.
  - avoid: NAMC slates at 0:08, 0:40, 1:12, 1:44, 2:08, 2:32, 2:48, 3:16 and more (every take); 0:00-0:07 NARA logo
  - 0:16-0:36 (16-36 s): Sailor climbs a ladder through a hatch [trim slates]
  - 2:28-2:48 (148-168 s): Men run through a watertight door and up a ladder
  - 3:16-3:32 (196-212 s): Damage party dogs a hatch on deck
  - 7:16-7:24 (436-444 s): Man in breathing apparatus helped through a door, hose

### Film group G: Maps and animated charts (Navy training film) (1)

- `ia_gov_archives_arc_13196` BATTLE OF MIDWAY (archive.org gov.archives.arc.13196) | 1942 | 720x480 | 26:43 | https://archive.org/details/gov.archives.arc.13196 | rights: archive.org licenseurl: http://creativecommons.org/licenses/publicdomain/; creator: National Archives and Records Administration; copy of NARA 13196 (useRestriction status: not checked (FedFlix transfer of 80-MN-9168; IA licence publicdomain)); US Navy / US gov film
  - **ILLUSTRATIVE:** Animated maps and charts (1950 Navy training film); live-action inserts are mostly generic/stand-in
  - shows: US NAVY TRAINING FILM 'THE BATTLE OF MIDWAY, PART ONE: THE BACKGROUND OF THE ACTIONS AT MIDWAY AND IN THE ALEUTIANS' (MN-9168a, 1950, Naval War College advice; NARA 80-MN-9168D), B&W: animated globe and Pacific maps (Coral Sea ringed, Japanese sweep arrows, Midway and the Aleutians), Yamamoto's plan with a statue-like Japanese commander figure, 'Japanese estimate' vs 'actual' tables, US surface units table, Japanese order of battle silhouette charts (Mobile Force: Kaga, Akagi, Soryu, Hiryu...), animated track maps of every Japanese force from 26 May, 'Information available to the American commander' (Nimitz figure), Japanese ships table, Midway 200-mile search sectors fan chart, Aleutian map, US command photos (King, Nimitz, Fletcher, Spruance stills), TF 8/1/11/7 movements, TASK FORCE 16 chart, a carrier moored at the Pearl Harbor Navy Yard, TASK FORCE 17 CHART: '1 CV YORKTOWN, 2 CA ASTORIA, PORTLAND, 5 DD ... HAMMANN' (24:28-24:44), track of TF 17 leaving Pearl Harbor 30 May (24:48-25:08), Nimitz's 'calculated risk' letter of instruction (26:04-26:20)
  - does NOT show: No combat footage of Yorktown. Live inserts (carrier at Pearl Harbor 24:08-24:20, ships at sea 25:12-25:36) are not identified - stand-ins only. Made in 1950 by Audio Productions Inc. under Navy contract; IA licence 'publicdomain', NARA 80-MN - treat as US Navy film but note the contractor. Part One only (Parts Two/Three not found in this run).
  - avoid: 0:00-0:07 declassified card; 0:08-1:28 title and long text cards; 6:40 and 10:00, 11:04, 12:12, 18:40 black gaps; 26:36-end THE END card
  - 1:52-2:04 (112-124 s): Animated globe: Coral Sea ringed, Midway marked [map]
  - 2:16-2:40 (136-160 s): Japanese conquest sweep across the Pacific [map]
  - 2:56-3:16 (176-196 s): Japanese plan arrows toward Midway and the Aleutians [map]
  - 4:36-4:52 (276-292 s): 'No carriers' Japanese estimate disc
  - 8:16-8:56 (496-536 s): Japanese Mobile Force chart: Kaga, Akagi, Soryu, Hiryu [order of battle]
  - 12:16-13:40 (736-820 s): Animated tracks of Japanese forces converging on Midway [map]
  - 15:28-16:00 (928-960 s): TF 16/17 and the trap near Midway (circles) [map, strong]
  - 17:36-18:20 (1056-1100 s): Midway 200-mile search sectors fan [map]
  - 23:36-24:00 (1416-1440 s): Task Force 16 chart (Enterprise, Hornet...)
  - 24:12-24:20 (1452-1460 s): Carrier moored at Pearl Harbor Navy Yard, crane [UNIDENTIFIED carrier]
  - 24:28-24:44 (1468-1484 s): TASK FORCE 17 chart: Yorktown, Astoria, Portland, Hammann [KEY chart]
  - 24:48-25:08 (1488-1508 s): TF 17 sails from Pearl Harbor 30 May, track to Midway [KEY map]
  - 25:20-25:32 (1520-1532 s): Ships of a task force at sea from a bridge [stand-in]
  - 26:04-26:08 (1564-1568 s): Nimitz 'calculated risk' letter [document]

### Film group H: Awards and people (1)

- `ia_NPC_16148` Presentation By Admiral Nimitz Of Awards To Heroes Of Battle Of Coral Sea, Pearl Harbor, Territory Of Hawaii, 1942 (archive.org NPC-16148) | 1942 | 1280x720 | 8:13 | https://archive.org/details/NPC-16148 | rights: archive.org licenseurl: http://creativecommons.org/publicdomain/mark/1.0/; creator: United States. Navy; copy of NARA 80317 (useRestriction status: Undetermined); US Navy / US gov film
  - **ILLUSTRATIVE:** Awards ceremony on a carrier deck at Pearl Harbor, 1942 - the ship is not named in the record
  - shows: B&W (NPC #16148 'Presentation by Admiral Nimitz of awards to heroes of the Battle of Coral Sea, Pearl Harbor, T.H., 1942'; NARA: CU Nimitz presenting awards ... officers aboard aircraft carrier, crew in background; Nimitz shaking hands; reads names; cameramen; officer in plane with Japanese flag painted ...): ranks of officers and men in whites on a flight deck with a crane behind, Admiral Nimitz pinning medals and shaking hands, a sailor receiving a citation at a lectern, honoured officers in close-up with the Navy Cross on their whites, a young aviator grinning, fighter pilots in F4F cockpits with Japanese-flag kill marks, newsreel cameramen
  - does NOT show: Which carrier and which date are NOT stated; the men decorated are not named on screen - do not name them without the citation list. Faded, soft copy. Ceremony, not combat.
  - avoid: 7:12 white flash; general softness
  - 0:00-0:08 (0-8 s): Ranks in whites on the flight deck
  - 0:08-0:28 (8-28 s): Nimitz pins a medal on an officer [Nimitz]
  - 0:44-0:56 (44-56 s): Medal pinned, close
  - 1:36-1:52 (96-112 s): Ranks salute, crane behind
  - 2:16-2:28 (136-148 s): Officers shake hands
  - 3:36-3:48 (216-228 s): Nimitz reads a citation to a sailor
  - 5:04-6:00 (304-360 s): Decorated officer in whites, Navy Cross, close-up [faces - do not name]
  - 6:12-6:24 (372-384 s): Young aviator grins
  - 6:32-7:04 (392-424 s): Fighter pilots in F4F cockpits, Japanese-flag kill marks [good]


## Photos

### A. Yorktown before the war 1936-1941: launch and christening, fitting out, trials, commissioning, at sea, plans (12)

| stem | date | got px (orig) | shows | does NOT show | record | rights |
|---|---|---|---|---|---|---|
| `cm_80_CF_80301_1_USS_Yorktown_CV_5` | 4 April 1936 | 1280x1037 (1280x1037) | 80-CF-80301-1: Eleanor Roosevelt christens Yorktown at Newport News, 4 April 1936 | Small original (1280 px). | https://commons.wikimedia.org/wiki/File:80-CF-80301-1_USS_Yorktown_(CV-5).jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "This image is available from the Naval History and Heritage Command under the digital ID 80-CF-80301-1 . Most of the photos found in the NHHC collection are in the public domain and may be downloaded " Source field: https://www.history.navy.mil/our-collections/photography/numerical-list-of-images/nara-series/80-CF/80-CF-80301-1.html |
| `cm_TBDs_on_Yorktown_June_1940` | June 1940 | 1280x1019 (5720x4555) | NH 95314: VT-5 TBD Devastators parked on Yorktown's after flight deck at North Island, June 1940 (some in experimental colours), seen from above | 1940, pre-war markings. | https://commons.wikimedia.org/wiki/File:TBDs_on_Yorktown_June_1940.jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "Public domain Public domain false false This file is a work of a sailor or employee of the U.S. Navy , taken or made as part of that person's official duties. As a work of the U.S. federal government " Source field: Official U.S. Navy photo NH 95314 from the U.S. Naval History and Heritage Command |
| `cm_USS_Yorktown_CV_5_Jul1937` | 21 July 1937 | 1920x1475 (2842x2184) | Yorktown underway 21 July 1937 (NARA 513026 scan), starboard bow, fresh paint, no planes | Same photo as cm_Yorktown_CV5_Starboard_bow_underway_07_21_1937_N (count once). | https://commons.wikimedia.org/wiki/File:USS_Yorktown_(CV-5)_Jul1937.jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "Public domain Public domain false false This file is a work of a sailor or employee of the U.S. Navy , taken or made as part of that person's official duties. As a work of the U.S. federal government " Source field: This media is available in the holdings of the National Archives and Records Administration , cataloged under the National Archives Identifi |
| `cm_USS_Yorktown_CV_5_just_after_launching_4_April_1` | 4 April 1936 | 1280x944 (5635x4156) | 80-G-462850: Yorktown afloat just after launching, 4 April 1936, seen through the shipway gantry with the crowd in hats in the foreground | Hull only - no island or deck yet. | https://commons.wikimedia.org/wiki/File:USS_Yorktown_(CV-5)_just_after_launching,_4_April_1936.jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "Public domain Public domain false false This file is a work of a sailor or employee of the U.S. Navy , taken or made as part of that person's official duties. As a work of the U.S. federal government " Source field: Official U.S. Navy photo 80-G-462850 from the U.S. Naval History and Heritage Command |
| `cm_USS_Yorktown_CV_5_loading_planes_at_Naval_Air_St` | 29 March 1940 date QS:P571,+1940-03-29T00:00:00Z/11 Collecti | 1280x1017 (5718x4543) | 80-CF-2115-10: aerial of NAS North Island, San Diego, 29 March 1940 - Yorktown at the pier (top) embarking her air group; planes taxi through the station streets | Ship is small at the top of the frame. | https://commons.wikimedia.org/wiki/File:USS_Yorktown_(CV-5)_loading_planes_at_Naval_Air_Station_North_Island,_California_(USA),_29_March_1940_(80-CF-2115-10).jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "This image is available from the Naval History and Heritage Command under the digital ID 80-CF-2115-10 . Most of the photos found in the NHHC collection are in the public domain and may be downloaded " Source field: U.S. Navy photo 80-CF-2115-10 |
| `cm_Yorktown_CV5_Starboard_bow_underway_07_21_1937_N` | 21 July 1937 date QS:P571,+1937-07-21T00:00:00Z/11 Collectio | 1920x1492 (3000x2332) | Yorktown starboard bow underway, 21 July 1937 (NARA 513026) | Duplicate of cm_USS_Yorktown_CV_5_Jul1937 - use one. | https://commons.wikimedia.org/wiki/File:Yorktown_(CV5)._Starboard_bow,_underway,_07-21-1937_-_NARA_-_513026.jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "This file was provided to Wikimedia Commons by the National Archives and Records Administration as part of a cooperation project . The National Archives and Records Administration provides images depi" Source field: U.S. National Archives and Records Administration |
| `nara_496079763` | 1937-04-01 | 3840x2963 (NARA master (capped to 3840 px long side)) | 19-N-16445: Yorktown underway, 1 April 1937 (builder's trials) - distant starboard broadside | Card mount; small ship in frame; pre-commissioning. | https://catalog.archives.gov/id/496079763 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |
| `nara_496079765` |  | 3840x2963 (NARA master (capped to 3840 px long side)) | 19-N-17193: Yorktown lying in the stream off Rockland, Maine, July 1937 - full broadside, calm water, typed white caption on the print | Card mount + colour bar; caption text burned into the print lower left (crop or keep as document). 1937, not wartime. | https://catalog.archives.gov/id/496079765 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |
| `nara_496079769` | 1937-01-01 | 3840x2963 (NARA master (capped to 3840 px long side)) | 19-N-17419: Yorktown on preliminary standardization trials, run 30 at 30 knots, off Rockland, Maine, July 1937 - starboard side, bow wave, new ship | Mounted print with card, handwriting and colour bar - crop to the photo. No aircraft aboard. | https://catalog.archives.gov/id/496079769 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |
| `nara_496079773` | 1937-07-14 | 3840x2952 (NARA master (capped to 3840 px long side)) | 19-N-17192: Yorktown bow view lying in the stream, Rockland, Maine, 14 July 1937 - bow-on three-quarter, flight deck overhang, island | Card mount + colour bar; burned-in caption lower left. | https://catalog.archives.gov/id/496079773 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |
| `nara_496079775` | 1937-01-01 | 3840x3001 (NARA master (capped to 3840 px long side)) | 19-N-17415: Yorktown on trials, run 20 at 22.5 knots, Rockland, Maine, July 1937 - bow three-quarter at speed | Card mount + colour bar; burned-in caption. | https://catalog.archives.gov/id/496079775 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |
| `nara_496079779` | 1937-04-01 | 3840x2993 (NARA master (capped to 3840 px long side)) | 19-N-16446: Yorktown bow-on from low angle, 1 April 1937, fresh paint - dramatic bow and flight deck overhang | Card mount + colour bar. Pre-commissioning, no air group. | https://catalog.archives.gov/id/496079779 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |

### B. Early 1942 and the Coral Sea (Feb-May 1942): raids, Coral Sea operations, the 8 May bomb damage (1)

| stem | date | got px (orig) | shows | does NOT show | record | rights |
|---|---|---|---|---|---|---|
| `cm_USS_Neosho_refuel_USS_Yorktown` | 1 May 1942 | 740x583 LOW (740x583) | Oiler USS Neosho (AO-23) refuels Yorktown, 1 May 1942, heavy seas between the ships | Small (740 px). Neosho was sunk on 7 May. | https://commons.wikimedia.org/wiki/File:USS_Neosho_refuel_USS_Yorktown.jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "Public domain Public domain false false This file is a work of a sailor or employee of the U.S. Navy , taken or made as part of that person's official duties. As a work of the U.S. federal government " Source field: US Navy photo |

### C. Pearl Harbor 27-30 May 1942: return in whites, Dry Dock No. 1, the 72-hour repair (3)

| stem | date | got px (orig) | shows | does NOT show | record | rights |
|---|---|---|---|---|---|---|
| `cm_80_G_13065` | 29 May 1942 date QS:P571,+1942-05-29T00:00:00Z/11 Collection | 1280x1019 (5734x4565) | 80-G-13065: Yorktown in Dry Dock No. 1, Pearl Harbor Navy Yard, 29 May 1942, receiving urgent repairs for Coral Sea damage; wrecked USS West Virginia in the background; yard cranes and a rail car on the dock side | THE ONLY DRYDOCK PHOTO found. Same picture as nara_221949055 (NARA master on its catalog card) - count once; this Commons scan is the clean photo without the card. | https://commons.wikimedia.org/wiki/File:USS_Yorktown_(CV-5)_in_a_dry_dock_at_the_Pearl_Harbor_Naval_Shipyard,_29_May_1942_(80-G-13065).jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "This image is available from the Naval History and Heritage Command under the digital ID 80-G-13065 . Most of the photos found in the NHHC collection are in the public domain and may be downloaded and" Source field: U.S. Navy photo 80-G-13065 |
| `nara_221949055` |  | 3840x2570 (NARA master (capped to 3840 px long side)) | 80-G-13065 (NARA master, caption on the print "ASBF 20402 5-42. USS Yorktown in dry dock, Pearl Harbor, T.H."): Yorktown in Dry Dock No. 1 at the Pearl Harbor Navy Yard, May 1942 - bow and island, yard crane, rail car and men on the dock floor, lines to the dock walls | Catalog card around the photo (crop to the print; photo area ~2300 px wide). Same picture as cm_80_G_13065 (count once). The wrecked West Virginia mentioned in the Commons caption is not obvious at this crop. No close-up of workers or damage. | https://catalog.archives.gov/id/221949055 | NARA useRestriction: {"status": "Unrestricted"} (RG 80 Navy Dept (80-G); US federal work) |
| `nara_404794250` | 1942-05-27 | 3840x2553 (NARA master (capped to 3840 px long side)) | 80-G-21931: Yorktown returns to Pearl Harbor after the Coral Sea, 27 May 1942 - crew in whites along the deck edge (small print on a large catalog card) | Photo is small within a big catalog card (about 900 px wide usable) - the Commons scan cm_USS_Yorktown_CV_5_entering_Pearl_Harbor_May_1942 is the same picture at higher quality: use that. No visible damage. | https://catalog.archives.gov/id/404794250 | NARA useRestriction: {"status": "Unrestricted"} (RG 80 Navy Dept (80-G); US federal work) |

### D. Midway, 4 June 1942: morning strike, the noon dive-bomber hits, smoke, the afternoon torpedo hits (9)

| stem | date | got px (orig) | shows | does NOT show | record | rights |
|---|---|---|---|---|---|---|
| `cm_80_G_21668` | 4 June 1942 Collection Naval History & Heritage Command Pare | 1920x1440 (3061x2295) | 80-G-21668: TBD-1 Devastator (probably VT-3 from Yorktown) carrying a torpedo en route to the Japanese carriers, morning 4 June 1942 - blurred against a pale sky | Blurry, small subject. VT-3 lost 10 of 12. | https://commons.wikimedia.org/wiki/File:Douglas_TBD-1_Devastator_of_VT-3_in_flight_on_4_June_1942_(80-G-21668).jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "This image is available from the Naval History and Heritage Command under the digital ID 80-G-21668 . Most of the photos found in the NHHC collection are in the public domain and may be downloaded and" Source field: U.S. Navy photo 80-G-21668 |
| `cm_80_G_23978` | 4 June 1942 date QS:P571,+1942-06-04T00:00:00Z/11 Collection | 1920x2556 (2020x2689) | 80-G-23978: Yorktown's island shrouded in dense smoke from the bomb that punctured her uptakes, 4 June 1942 | Grainy. | https://commons.wikimedia.org/wiki/File:Island_of_USS_Yorktown_(CV-5)_after_bomb_hits_during_the_Battle_of_Midway,_4_June_1942_(80-G-23978).jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "This image is available from the National Museum of the United States Navy under the digital ID 80-G-23978 . All information on this site is in the public domain and may be distributed or copied unles" Source field: U.S. Navy photo 80-G-23978 |
| `cm_80_G_32221` | 17 May 2016, 10:56 | 1920x1283 (2871x1919) | 80-G-32221: Yorktown afire, stopped, surrounded by escorts after the noon bomb hits - smoke on the horizon seen from a cruiser deck | Distant, sepia; ship tiny. | https://commons.wikimedia.org/wiki/File:80-G-32221_(26987017772).jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "This image was originally posted to Flickr by Photograph Curator at https://flickr.com/photos/127906254@N06/26987017772 ( archive ). It was reviewed on 10 July 2018 by FlickreviewR 2 and was confirmed" Source field: 80-G-32221 |
| `cm_Battle_of_Midway_June_1942_23902373581` | 1 May 2015, 08:43 | 1920x1706 (5052x4489) | 80-G-312018 (William G. Roy): men on Yorktown's flight deck right after the three bomb hits, island and black smoke behind, a man kneeling with a hammer | THE iconic deck photo. Same picture as cm_Yorktown_dive_bombing (smaller) and part of cm_Damaged_USS_Yorktown... (combined) - count once. | https://commons.wikimedia.org/wiki/File:Battle_of_Midway,_June_1942_(23902373581).jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "This image was originally posted to Flickr by Photograph Curator at https://flickr.com/photos/127906254@N06/23902373581 . It was reviewed on 10 July 2018 by FlickreviewR 2 and was confirmed to be lice" Source field: Battle of Midway, June 1942 |
| `cm_CXAM_radar_on_USS_Yorktown_CV_5_in_June_1942` | 4 June 1942 | 1280x1288 (650x654) | 80-G-312018-A: Yorktown's CXAM radar and foretop with the US flag, 4 June 1942 (a crop of the 80-G-312018 negative) | Small (650 px). Part of the same negative as 80-G-312018. | https://commons.wikimedia.org/wiki/File:CXAM_radar_on_USS_Yorktown_(CV-5)_in_June_1942.jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "Public domain Public domain false false This file is a work of a sailor or employee of the U.S. Navy , taken or made as part of that person's official duties. As a work of the U.S. federal government " Source field: Official U.S. Navy photo 80-G-312018-A from the U.S. Navy Naval History and Heritage Command |
| `cm_USS_Yorktown_CV_5_burning_after_first_Japanese_a` | 4 June 1942 | 1920x1436 (5389x4030) | 80-G-32300: black smoke pours from Yorktown about 14:00 on 4 June after the dive-bomber hits, seen from an escort - full broadside |  | https://commons.wikimedia.org/wiki/File:USS_Yorktown_(CV-5)_burning_after_first_Japanese_attack_at_Midway_1942.jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "Public domain Public domain false false This file is a work of a sailor or employee of the U.S. Navy , taken or made as part of that person's official duties. As a work of the U.S. federal government " Source field: Official U.S. Navy photo 80-G-32300 from the U.S. Navy Naval History and Heritage Command |
| `cm_USS_Yorktown_CV_5_is_hit_by_a_torpedo_on_4_June` | 4 June 1942 | 1920x1515 (5660x4467) | 80-G-414423 (another Commons scan): the torpedo hit, 4 June 1942 | Duplicate of nara_221949041 / cm_80_G_414423. | https://commons.wikimedia.org/wiki/File:USS_Yorktown_(CV-5)_is_hit_by_a_torpedo_on_4_June_1942.jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "Public domain Public domain false false This file is a work of a sailor or employee of the U.S. Navy , taken or made as part of that person's official duties. As a work of the U.S. federal government " Source field: Official U.S. Navy Photograph 80-G-414423 , U.S. National Archives. |
| `cm_USS_Yorktown_during_the_Battle_of_Midway_3496692` | 29 May 2017, 06:03 | 1413x763 (1413x763) | COLOURISED version of 80-G-312018/312019 (Flickr, CC BY 2.0) | Third-party colourisation - NOT a period colour photo; prefer the B&W; credit if used. | https://commons.wikimedia.org/wiki/File:USS_Yorktown_during_the_Battle_of_Midway_(34966921235).jpg | Wikimedia Commons licence: CC-BY-2.0. Licence text: "This file is licensed under the Creative Commons Attribution 2.0 Generic license. You are free: to share – to copy, distribute and transmit the work to remix – to adapt the work Under the following co" Source field: USS Yorktown during the Battle of Midway |
| `nara_221949041` | 1942-06-06 | 3840x3202 (NARA master (capped to 3840 px long side)) | 80-G-414423 (NARA print, caption "Bombing of USS Yorktown", 6 Jun 42 file date): Yorktown heeling, a white column of water/explosion at her side, the sky full of black AA bursts - per NHHC it is the TORPEDO HIT on the port side amidships in the mid-afternoon attack of 4 June, photographed from USS Pensacola | The NARA caption says "bombing"; NHHC identifies the torpedo hit - narrate "torpedo". Same picture as cm_80_G_414423 and cm_USS_Yorktown_CV_5_is_hit_by_a_torpedo_on_4_June (count once). Printed caption strip at the bottom. | https://catalog.archives.gov/id/221949041 | NARA useRestriction: {"status": "Unrestricted"} (RG 80 Navy Dept (80-G); US federal work) |

### E. Listing and abandoned (4 Jun), survivors, Hammann alongside and both torpedoed (6 Jun), the sinking (7 Jun) (6)

| stem | date | got px (orig) | shows | does NOT show | record | rights |
|---|---|---|---|---|---|---|
| `cm_USS_Hammann_sinking_1942_06_06_seen_from_USS_Yor` |  | 740x593 LOW (740x593) | Hammann going down by the stern, seen from Yorktown's deck edge with men at the rail, 6 June 1942 | Small (740 px); no Commons description. Wreck debris only; no bodies visible. | https://commons.wikimedia.org/wiki/File:USS_Hammann_sinking_1942-06-06_seen_from_USS_Yorktown.jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "Public domain Public domain false false This file is a work of a sailor or employee of the U.S. Navy , taken or made as part of that person's official duties. As a work of the U.S. federal government " Source field:  |
| `cm_USS_Hammann_sunk_1942_06_06_seen_from_USS_Yorkto` |  | 1280x1003 (740x580) | Sea where Hammann went down, seen from Yorktown's side, 6 June 1942 - disturbed water, men on Yorktown at right | Small (740 px). No bodies visible. | https://commons.wikimedia.org/wiki/File:USS_Hammann_sunk_1942-06-06_seen_from_USS_Yorktown.jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "Public domain Public domain false false This file is a work of a sailor or employee of the U.S. Navy , taken or made as part of that person's official duties. As a work of the U.S. federal government " Source field:  |
| `cm_USS_Yorktown_CV_5_being_abandonded_4_June_1942` | 4 June 1942 | 1920x1417 (5591x4125) | 80-G-21694: Yorktown listing heavily, crew abandoning ship, destroyers Benham, Russell, Balch and Anderson standing by, 4 June 1942 | Men in the water are distant specks - no identifiable people, no dead visible. | https://commons.wikimedia.org/wiki/File:USS_Yorktown_(CV-5)_being_abandonded,_4_June_1942.jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "Public domain Public domain false false This file is a work of a sailor or employee of the U.S. Navy , taken or made as part of that person's official duties. As a work of the U.S. federal government " Source field: Official U.S. Navy photograph 80-G-21694 |
| `cm_USS_Yorktown_CV_5_listing_and_abandoned_on_4_Jun` | 4 June 1942 | 1280x908 (2767x1963) | 80-G-21666: Yorktown listing heavily after being abandoned, afternoon 4 June 1942; two VF-3 F4F-4s still parked aft of the island | No people visible. | https://commons.wikimedia.org/wiki/File:USS_Yorktown_(CV-5)_listing_and_abandoned_on_4_June_1942.jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "Public domain Public domain false false This file is a work of a sailor or employee of the U.S. Navy , taken or made as part of that person's official duties. As a work of the U.S. federal government " Source field: Official U.S. Navy photo 80-G-21666 from the U.S. Navy Naval History and Heritage Command |
| `cm_USS_Yorktown_CV_5_sinking_7_June_1942` | 7 June 1942 | 1920x1437 (2816x2107) | NH 95575: Yorktown capsized to port and sinking just after dawn, 7 June 1942, seen from a destroyer - starboard bilge exposed with the torpedo hole amidships | THE sinking photo. 2816 px. | https://commons.wikimedia.org/wiki/File:USS_Yorktown_(CV-5)_sinking,_7_June_1942.jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "Public domain Public domain false false This file is a work of a sailor or employee of the U.S. Navy , taken or made as part of that person's official duties. As a work of the U.S. federal government " Source field: Official U.S. Navy photo NH-95575 from the U.S. Navy Naval History and Heritage Command |
| `nara_404794435` |  | 3071x2476 (NARA master (capped to 3840 px long side)) | 80-G-312058 (NARA negative scan): the submarine tender USS Fulton, decks packed with Yorktown survivors, docks at Pearl Harbor on 8 June 1942, tugs alongside, palms and Navy Yard buildings, seen from a launch | NARA title is generic ("Small vessels moored alongside a large ship filled with sailors"); the ID 80-G-312058 matches NHHC caption for Fulton with Yorktown survivors. Same picture as cm_USS_Fulton_AS_11_arriving... if that downloads (count once). Negative edges visible. | https://catalog.archives.gov/id/404794435 | NARA useRestriction: {"status": "Unrestricted"} (RG 80 Navy Dept (80-G); US federal work) |

### F. USS Hammann (DD-412) (5)

| stem | date | got px (orig) | shows | does NOT show | record | rights |
|---|---|---|---|---|---|---|
| `cm_80_G_312064` | 9 June 1942 date QS:P571,+1942-06-09T00:00:00Z/11 Collection | 1280x893 (5622x3922) | 80-G-312064: Hammann survivors brought ashore at Pearl Harbor from USS Benham, 9 June 1942 - ambulance, crowds of sailors | Living survivors and onlookers; no bodies. | https://commons.wikimedia.org/wiki/File:Survivors_of_USS_Hammann_(DD-412)_are_brought_ashore_at_Pearl_Harbor_from_USS_Benham_(DD-397),_9_June_1942_(80-G-312064).jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "This image is available from the Naval History and Heritage Command under the digital ID 80-G-312064 . Most of the photos found in the NHHC collection are in the public domain and may be downloaded an" Source field: U.S. Navy photo 80-G-312064 |
| `cm_USS_Hammann_DD_412_completed_1939` |  | 1280x825 (740x477) | Hammann (DD-412) newly completed, 1939, starboard broadside | Small (740 px). | https://commons.wikimedia.org/wiki/File:USS_Hammann_DD-412_completed_1939.jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "Public domain Public domain false false This file is a work of a sailor or employee of the U.S. Navy , taken or made as part of that person's official duties. As a work of the U.S. federal government " Source field:  |
| `nara_496084529` | 1939-08-10 | 3840x2933 (NARA master (capped to 3840 px long side)) | 19-N-20768: USS Hammann (DD-412) at sea, 10 August 1939 (companion to 19-N-20769) | Card mount + colour bar. 1939. | https://catalog.archives.gov/id/496084529 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |
| `nara_496084531` | 1939-08-10 | 3840x2933 (NARA master (capped to 3840 px long side)) | 19-N-20769: USS Hammann (DD-412) new, starboard broadside at sea, 10 August 1939, "Released" stamp | Card mount + colour bar. 1939, not 1942 camouflage. | https://catalog.archives.gov/id/496084531 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |
| `nara_496084533` |  | 3840x3751 (NARA master (capped to 3840 px long side)) | 19-N-26592: USS Hammann (DD-412) fitting out alongside a shipyard pier (Federal Shipbuilding, Kearny NJ, 1939) - aerial view of the pier with cranes, smokestack, workers | Card mount + colour bar. Yard view; ship partly hidden. | https://catalog.archives.gov/id/496084533 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |

### G. People: Capt Elliott Buckmaster, RAdm Frank Jack Fletcher, aviators (2)

| stem | date | got px (orig) | shows | does NOT show | record | rights |
|---|---|---|---|---|---|---|
| `cm_80_G_33174` | 13 December 2016, 11:37 | 1280x1022 (2756x2200) | 80-G-33174: Rear Admiral Elliott Buckmaster presents the Navy Cross to Capt W.N. Updegraff, NAS Norman, Oklahoma, 6 Jan 1943 | Buckmaster after Yorktown (1943). | https://commons.wikimedia.org/wiki/File:80-G-33174_(31512365991).jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "This image was originally posted to Flickr by Photograph Curator at https://flickr.com/photos/127906254@N06/31512365991 ( archive ). It was reviewed on 12 July 2018 by FlickreviewR 2 and was confirmed" Source field: 80-G-33174 |
| `nara_213259666` | 1942-09-17 | 3840x2550 (NARA master (capped to 3840 px long side)) | 80-G-14193: Vice Admiral Frank Jack Fletcher in his cabin, dress blues, 17 September 1942 | Taken three months after Midway, as Vice Admiral (he was Rear Admiral at Midway). Catalog card frame - crop. | https://catalog.archives.gov/id/213259666 | NARA useRestriction: {"status": "Unrestricted"} (RG 80 Navy Dept (80-G); US federal work) |

### H. The Japanese side: Hiryu, submarine I-168 (ex I-68), Japanese aircraft (5)

| stem | date | got px (orig) | shows | does NOT show | record | rights |
|---|---|---|---|---|---|---|
| `cm_I_68_2` |  | 1280x698 (625x341) | Japanese submarine I-68 underway off a mountainous coast, hull number visible | RIGHTS DOUBT / no source on page (tags PD US Navy); 625 px. Not 1942. | https://commons.wikimedia.org/wiki/File:I-68.2.jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy, PD US Government. Licence text: "Public domain Public domain false false This file is a work of a sailor or employee of the U.S. Navy , taken or made as part of that person's official duties. As a work of the U.S. federal government " Source field:  |
| `cm_Japanese_aircraft_carrier_Hiryu_maneuvers_to_avo` | 4 June 1942 date QS:P571,+1942-06-04T00:00:00Z/11 Collection | 1280x953 (5024x3740) | USAF-3725: Hiryu turning under B-17 bombs, 4 June 1942 (Commons scan) | Same picture as nara_204977031 (NARA master is bigger). | https://commons.wikimedia.org/wiki/File:Japanese_aircraft_carrier_Hiryu_maneuvers_to_avoid_bombs_on_4_June_1942_(USAF-3725).jpg | Wikimedia Commons licence: PD US Air Force. Licence text: "This image is available from the Naval History and Heritage Command under the digital ID USAF-3725 . Most of the photos found in the NHHC collection are in the public domain and may be downloaded and " Source field: U.S. Navy photo USAF-3725 |
| `cm_NH_73064` | 5 June 1942 date QS:P571,+1942-06-05T00:00:00Z/11 Collection | 1280x823 (3846x2473) | NH 73064: Hiryu burning at sunrise 5 June 1942, photographed by a Hosho aircraft - collapsed flight deck, forward elevator thrown up against the island | Japanese photo; tags PD-Japan-oldphoto + PD US Navy. | https://commons.wikimedia.org/wiki/File:Japanese_aircraft_carrier_Hiryu_burning_on_5_June_1942_(NH_73064).jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy, PD-Japan-oldphoto, PD-1996 (with a reason). Licence text: "This image is available from the Naval History and Heritage Command under the digital ID NH 73064 . Most of the photos found in the NHHC collection are in the public domain and may be downloaded and u" Source field: U.S. Navy photo NH 73064 |
| `cm_NH_73065` | 5 June 1942 date QS:P571,+1942-06-05T00:00:00Z/11 Collection | 1280x850 (3683x2446) | NH 73065: Hiryu adrift and burning, 5 June 1942, from a Hosho aircraft | Japanese photo. | https://commons.wikimedia.org/wiki/File:Japanese_aircraft_carrier_Hiryu_adrift_and_burning_on_5_June_1942_(NH_73065).jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy, PD-Japan-oldphoto, PD-1996 (with a reason). Licence text: "This image is available from the Naval History and Heritage Command under the digital ID NH 73065 . Most of the photos found in the NHHC collection are in the public domain and may be downloaded and u" Source field: U.S. Navy photo NH 73065 |
| `nara_204977031` |  | 3840x2998 (NARA master (capped to 3840 px long side)) | 342-FH 3725AC (USAF): Japanese carrier HIRYU turning hard under B-17 bombs, 4 June 1942 ~08:15, from 20,000 ft by the 431st Bomb Sq - white wake curling, bomb splashes ahead and astern, a destroyer nearby | Print mount with typed headers (crop). The back of the print reads "Identification AKAGI (?)" - modern ID (NHHC) is Hiryu. B-17s missed: do not imply hits. Not Yorktown. | https://catalog.archives.gov/id/204977031 | NARA useRestriction: {"status": "Unrestricted"} (RG 342 USAF; US federal work) |

### I. Sister ships and other US ships of Coral Sea / Midway (ILLUSTRATIVE unless Yorktown is in frame) (4)

| stem | date | got px (orig) | shows | does NOT show | record | rights |
|---|---|---|---|---|---|---|
| `cm_80_G_16651` | 8 May 1942 date QS:P571,+1942-05-08T00:00:00Z/11 Collection  | 1280x901 (1205x848) | 80-G-16651: the great explosion aboard USS Lexington, 8 May 1942, mushroom of smoke (Yorktown at left in the original caption) | Lexington, not Yorktown. 1205 px. | https://commons.wikimedia.org/wiki/File:Large_explosion_aboard_USS_Lexington_(CV-2),_8_May_1942_(80-G-16651).jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "This image is available from the Naval History and Heritage Command under the digital ID 80-G-16651 . Most of the photos found in the NHHC collection are in the public domain and may be downloaded and" Source field: U.S. Navy photo 80-G-16651 |
| `cm_Battle_of_Midway_June_1942_23876676272` | 25 March 2014, 07:54 | 1280x1016 (4481x3558) | 80-G-457861: the burning Japanese cruiser Mikuma, 6 June 1942 | Japanese cruiser, not Yorktown; bodies may be visible on deck at full size - CHECK before use. | https://commons.wikimedia.org/wiki/File:Battle_of_Midway,_June_1942_(23876676272).jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "This image was originally posted to Flickr by Photograph Curator at https://flickr.com/photos/127906254@N06/23876676272 ( archive ). It was reviewed on 10 July 2018 by FlickreviewR 2 and was confirmed" Source field: Battle of Midway, June 1942 |
| `cm_Task_Force_16_underway_May_1942` | May 1942 | 723x513 LOW (723x513) | TF 16 (Enterprise, Hornet) at sea May 1942, frame grab from the film "Torpedo Squadron 8" | Film frame 723 px; not Yorktown. | https://commons.wikimedia.org/wiki/File:Task_Force_16_underway_May_1942.jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "Public domain Public domain false false This file is a work of a sailor or employee of the U.S. Navy , taken or made as part of that person's official duties. As a work of the U.S. federal government " Source field: U.S. Navy "Torpedo Squadron 8" movie screenshot [1] |
| `nara_280957396` | 1942-06-06 | 3840x3327 (NARA master (capped to 3840 px long side)) | 80-G-11645: the new light cruiser USS Atlanta (CL-51) close up with USS Hornet in the distance during the Battle of Midway, June 1942 | ILLUSTRATIVE: Hornet task force (TF 16), not Yorktown. | https://catalog.archives.gov/id/280957396 | NARA useRestriction: {"status": "Unrestricted"} (RG 80 Navy Dept (80-G); US federal work) |

### J. Maps, charts, dioramas and Midway Atoll / Papahanaumokuakea today (NOAA / USFWS) (6)

| stem | date | got px (orig) | shows | does NOT show | record | rights |
|---|---|---|---|---|---|---|
| `cm_Map_PMNM_2016` | 28 August 2016 | 1200x667 (1200x667) | NOAA map of Papahanaumokuakea Marine National Monument (2016 boundary), Hawaiian names | Map/chart/diorama or modern view - not a wartime photograph of Yorktown | https://commons.wikimedia.org/wiki/File:Map_PMNM_2016.jpg | Wikimedia Commons licence: PD US NOAA. Licence text: "Public domain Public domain false false This image is in the public domain because it contains materials that originally came from the U.S. National Oceanic and Atmospheric Administration , taken or m" Source field: http://www.papahanaumokuakea.gov/ |
| `cm_Midway_Atoll_aerial_photo_2008` | 2008 | 1280x1077 (730x614) | USFWS 2008 aerial of Midway Atoll with Sand, Eastern and Spit Islands labelled | Modern; labels burned in. | https://commons.wikimedia.org/wiki/File:Midway_Atoll_aerial_photo_2008.JPG | Wikimedia Commons licence: PD US FWS. Licence text: "Public domain Public domain false false This image or recording is the work of a U.S. Fish and Wildlife Service employee, taken or made as part of that person's official duties. As a work of the U.S. " Source field: U.S. Fish and Wildlife Service Papahānaumokuākea Marine National Monument Management Plan , Volume IV - Midway Atoll Conceptual Site Plan ,  |
| `cm_PMNM_OverviewMap` | 28 April 2010, 05:35:04 | 1920x1161 (2850x1723) | NOAA map of the monument (pre-2016 boundary) from Kure/Midway to Nihoa, with inset globe | Map/chart/diorama or modern view - not a wartime photograph of Yorktown | https://commons.wikimedia.org/wiki/File:PMNM_OverviewMap.jpg | Wikimedia Commons licence: PD US NOAA. Licence text: "Public domain Public domain false false This image is in the public domain because it contains materials that originally came from the U.S. National Oceanic and Atmospheric Administration , taken or m" Source field: Papahanaumokuakea National Marine Monument |
| `nara_152914619` | 1942-01-01 | 3840x2239 (NARA master (capped to 3840 px long side)) | Battle of Midway track chart (blueprint), "Track of the Battle of Midway 3-6 June 1942" with force tracks and annotations | Blueprint, hard to read at small size; detail crops only. Not a photograph. | https://catalog.archives.gov/id/152914619 | NARA useRestriction: {"status": "Unrestricted"} (NARA (series in the record); US federal work) |
| `nara_158704916` | 1937-07-21 | 3840x1354 (NARA master (capped to 3840 px long side)) | Booklet of General Plans, USS Yorktown (CV-5), 21 July 1937 - second, main and forecastle decks (three deck outlines) | Plan sheet with stains and tape marks; good for a technical "deck plan" insert. | https://catalog.archives.gov/id/158704916 | NARA useRestriction: {"status": "Unrestricted"} (NARA (series in the record); US federal work) |
| `nara_204976917` |  | 3840x2980 (NARA master (capped to 3840 px long side)) | 342-FH 26797AC: B-24 formation (Formation B-24, 7th AF) over the sea near Midway Island - four-engine bombers, gulls, barbed wire foreground | Not 1942 battle-day (copied 1944); B-24s, not B-17s. Low value - Midway sky b-roll only. | https://catalog.archives.gov/id/204976917 | NARA useRestriction: {"status": "Unrestricted"} (RG 342 USAF; US federal work) |
