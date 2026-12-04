# USS Enterprise (CVN-65) - footage list

Built 2026-12-04 for the Enterprise video. Files sit in `src/` (git-ignored): `src/photos/` (stills, longest side capped at 3840 px, JPEG q90; DVIDS stills are the 2000 px CDN copies) and `src/film/` (DVIDS mp4 as published, NARA mp4 720x480, archive.org MPEG-2 originals). Contact sheets: `sheets/<stem>_NN.jpg` (one frame every 2 s, timestamp burned in, 36 per sheet) and review overviews `sheets/overview/<stem>_NN.jpg` (64 frames per sheet). Machine-readable copy: `footage.json` (`photos`, `films` with `windows` [{start,end,shows,note}], `groups`, `film_groups`). Tools in `tools/` (copied from the SBR folder; `dvids_fetch.py` patched to remux HLS-only 2010-11 DVIDS items; `build_catalog.py` builds this file). **Nothing here is committed.**

**Rights basis.** DVIDS: every item page was read and carries the line "PUBLIC DOMAIN" (quoted per item; US Navy / DoD / USACE works). NARA: each record's `useRestriction` was read through the catalog proxy: stills and deck logs "Unrestricted"; RG 428 Navy reels "Undetermined" = NARA's default for unreviewed Navy camera-unit film (federal work, same basis as Nevada/SBR). Items marked "Restricted - Possibly" were NOT used (all 111-DD Army newsreel prints incl. "Operation Sea Orbit" 111-DD-199-64 and "Fire and explosions aboard ... Enterprise" 111-DD-20-69; 342-USAF-45623A "USS Enterprise fire, Pearl Harbor, Hickam AFB"; 330-DIMOC-6048 "Enterprise operations in the Arabian Gulf"; 428-NPC-43712; 428-NPC-52886 "Evacuation ... from Saigon"). archive.org: Universal Newsreel items carry licenseurl creativecommons.org/licenses/publicdomain; DoD DIMOC films carry CC0 (quoted). Wikimedia Commons: each file page read; only PD-USGov/PD US Navy/CC-PD-Mark kept. DOE/Navy EIS-0524 figures: US federal document (Navy + DOE), no third-party credit on the figures. **Not used:** HII / Newport News Shipbuilding photos and videos (contractor copyright: the 2013 dry-dock move, defuel, 2026 tow pictures credited "HII" or "Chris Rose/HII"), all TV/press (WALA FOX10, USNI News, AP, gCaptain), PeriscopeFilm uploads ("Yankee Do", "The Nuclear Navy" re-upload, "The Story of Naval Aviation"), American Petroleum Institute "Inside the Big E" (1963, private sponsor), Star Trek material.

**Honesty rules.** The "does NOT show" fields are binding. The 1969 fire film (`nara_86865`, b/w) and the PLAT camera film (`nara_87634`) are real 14 Jan 1969 footage; the colour reel `nara_86864` is the damaged ship arriving at Pearl Harbor afterwards. 2012 "fire and mass casualty drill" (`dvids_vid_144257`) is a DRILL. Trench 94 / barge pictures show cruiser and submarine reactor compartments, not Enterprise's. The christening reel shows the bottle at the bow, NOT the hull sliding down the ways. Record titles can mislead: `nara_85617` "awards presentation" is air-to-air + aerials; `nara_85867` "Yankee Station" is interiors only.

**Resolution reality.** 1960s film is SD 720x480 (4:3: pillarbox or upscale). DVIDS 2011-12 video is 720x406 (2010-11 items 640x360); only the 2017 decommissioning is 1280x720. No 1080p of CVN-65 at sea was found. Sharpest stills: DVIDS originals (2000 px copies here), NARA 330-CFD 1980s-90s scans (~3000 px), Commons NHHC scans.

## Best items for the hook (sharpest, most dramatic)

| # | item | why |
|---|---|---|
| 1 | `nara_86865` 1:44-1:51 | the 1969 fire: a bomb explodes on the flight deck (b/w Navy film) |
| 2 | `nara_86865` 1:12-1:41 | the island with the 'E' in black smoke, hoses arcing |
| 3 | `nara_87634` 3:20-3:50 | PLAT crosshair camera: smoke bursts, men run past the lens |
| 4 | `nara_86864` 1:20-1:50 | colour: the burned-out stern arriving at Pearl Harbor, wrecks hanging over the edge |
| 5 | `dvids_vid_144278` 0:03-0:18 | 2012 aerial: Enterprise charges at camera, bow wave, '65' island (best modern moving shot) |
| 6 | `nara_86122` 7:30-8:20 | 1968 colour aerial passes of Enterprise with air wing |
| 7 | `nara_85617` 8:50-10:00 | 1967 colour aerial, bow-on with A-6s on deck |
| 8 | `nara_87571` 0:38-1:15 | 1970 low helicopter pass along the island and packed deck |
| 9 | `ia_gov_dod_dimoc_25027` 19:30-19:39 (+19:14 Rio, 20:00 fireboats) | Sea Orbit on film: E=mc2 on deck with Long Beach and Bainbridge; Enterprise passing Sugar Loaf |
| 10 | `nara_558526` | Sea Orbit E=mc2 still (NARA 428-N-1103601) |
| 11 | `nara_83225` 7:14-7:45 / 7:58-8:12 | 1960 christening: the 'ENTERPRISE' sign, sponsor at the giant bow |
| 12 | `ia_gov_dod_dimoc_25082` 0:12-0:15 | the box island rising on the bare deck at the yard (colour) |
| 13 | `dvids_vid_144463` 4:00-5:55 | 11 Mar 2012: last departure from Norfolk, aerial |
| 14 | `dvids_img_10094094` | 13 Nov 2026: tugs bring the former Enterprise into Mobile Harbor (USACE) |
| 15 | `nara_6034902_deck_log_jan1969_p30` | the deck log page: "0825 Explosion on flight deck aft ... 0826 Explosion ..." |
| + | `cm_USS_Enterprise_CVN_65_burning_stern_view` | COLOUR still: the whole carrier with a fireball and black smoke column at the stern, 14 Jan 1969 (Commons, PD US Navy; 1280 px) - best single fire still |
| + | `cm_USS_Enterprise_CVAN_65_fire_1969_explosions2` / `_explosions3` | b/w: a bomb fireball bursts over the deck, crew in silhouette |
| + | `cm_428_GX_USN_1140826`, `_1140831`, `_1140832` | b/w: black smoke wall over burning aircraft (NARA 428-GX via Commons) |
| + | `dvids_img_725242` | 2 Oct 2012: Enterprise silhouetted in a golden sunset with a helicopter (DVIDS 4288 px original) |

## Best items per story beat

| beat | items |
|---|---|
| Build 1958-61 | `nara_24740487/497/493/495` (19-NN construction prints), `ia_gov_dod_dimoc_25082` 0:00-0:33 (hull on the ways, island rising, leaving the pier), Commons `CVAN-65 keel laying NAN4-58`, `Aerial view of the launching ... September 24, 1960`, `nara_83225` christening film |
| Trials / commissioning 1961 | `nara_24740593` (print captioned "trial photograph ... November 3 1961"), `nara_24740595/603/599/597/601`, plaque `nara_24740605`, 1961 interiors (group J) |
| Cuba 1962 / Kennedy | `nara_83452` (aboard Enterprise, April 1962, 'PRES US VISIT' slate; Kennedy not in frame), Commons `President Kennedy aboard USS Enterprise ... April 1962`, `USS Enterprise (CVAN-65) underway in October 1962` |
| Sea Orbit 1964 | `nara_558526`, `ia_gov_dod_dimoc_25027` 18:45-20:17 (route map, Rio, E=mc2, fireboat welcome), `ia_1965-08-30_Enterprise_in_War` (Bainbridge), Commons Sea Orbit category (Cape Horn, KN-29719 etc.), `dvids_img_6649437` (2021 Navy graphic) |
| Vietnam 1965-68 | `ia_1965-12-09_Vietnam_Action` 0:00-0:22, `nara_85148`, `nara_86437` (200-mission pilots, '65' island), `nara_86122` ('THE BIG E' lettering, aerials), `nara_86077` (Sea of Japan Jan 1968), `nara_86043` (LBJ), `nara_558507` |
| 1969 fire | `nara_86865`, `nara_87634`, `nara_86864`, deck log `nara_6034902_deck_log_jan1969_p30` (+p29/31/32), Commons 1969-fire category (428-GX-USN-1140814..1181007 series) |
| Frequent Wind 1975 | Commons `USS Enterprise (CVAN-65) returning from Saigon evacuation 1975`, `... South China Sea 1975`; NARA 127-GVB-279 Frequent Wind stills exist (Marine Corps, not Enterprise) - not downloaded |
| Last cruise 2012 | `dvids_vid_144463` (departure), `dvids_vid_144229`, `dvids_vid_144278` (aerial), `dvids_vid_144258` (strike group), `dvids_vid_141412`/`141444` (flight ops, 'USS ENTERPRISE CVN 65' sign), `dvids_vid_141429` (Suez), `dvids_vid_144270` (heavy-sea UNREP), group E stills |
| Homecoming / inactivation 2012 | `dvids_img_774230-774233`, `775123`, `dvids_vid_192172` (ceremony; Mabus names CVN-80 at 1:05:30), `dvids_vid_191823` (interviews), `dvids_img_793661-793700` |
| Move to Newport News 2013 | `dvids_img_1011931-1011938` (20 Jun 2013, leaving Norfolk with tugs) |
| Decommission 2017 | `dvids_vid_508338` (hangar ceremony, 720p), `dvids_img_3143544-3143571` |
| Tow 2026 / Mobile | `dvids_img_10094094` only (see gaps) |
| Reactor compartments / Hanford | `eis0524_fig_2_10_trench94_oct2021`, `eis0524_fig_2_11_barge_cruiser_rc`, `eis0524_fig_ES2_barge`, `eis0524_fig_ES2_trench94`; reactor diagram in `ia_gov_dod_dimoc_25027` 7:15-8:00 |
| CVN-80 | `dvids_img_3708052` (first cut of steel 2017, 6406 px original), `dvids_img_3707917`, `dvids_img_9602815` (rudder 2026), `dvids_img_7056017` (graphic), `dvids_vid_673790` (metal from CVN-65 machined, 2019) |

## Gaps (no public-domain source found so far)
- **2026 tow and Mobile arrival video:** none on DVIDS/Navy (DVIDS news 578404 "Ex-Enterprise (CVN 65) Begins Final Voyage" has no media; tow photos are HII-copyright; arrival video is TV news). Only still: USACE `dvids_img_10094094`. Use maps + the 2013 tug photos + 2012 aerials.
- **Defuelling / dry dock 2013-2017:** only HII (copyright) imagery. DVIDS 2015 items titled "Enterprise" are older footage re-posted.
- **Launch (hull sliding down the ways, 24 Sep 1960):** no film found; Commons aerial still only.
- **Cuban missile crisis 1962 film of Enterprise:** none found (Kennedy April 1962 reel is the nearest). Deck logs Oct 1962 exist (NARA 93165794, Unrestricted) if a document shot is wanted.
- **Frequent Wind 1975 film from Enterprise:** none public domain (NARA 428-NPC-52886 is "Restricted - Possibly").
- **Hanford barge on the Columbia / Trench 94 film:** none; EIS figures only (low resolution).
- **CVN-80 construction video:** none on DVIDS (HII only).
