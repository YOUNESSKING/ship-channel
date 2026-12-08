# USS Cole (DDG-67) - footage list

Built 2026-12-07 for the Cole video (commissioned 8 Jun 1996; bombed in Aden harbour 12 Oct 2000, 17 killed, 37-39 injured; towed out by USNS Catawba 29 Oct; carried home on the Norwegian heavy-lift ship MV Blue Marlin, loaded off Aden 31 Oct, arrived Pascagoula 13 Dec 2000; repaired at Ingalls/Northrop Grumman, refloated Sep 2001, left Pascagoula 19 Apr 2002, back in Norfolk 25 Apr 2002; redeployed Nov 2003; still in service 2025; the accused planner al-Nashiri faces a military commission at Guantanamo). Files sit in `src/` (git-ignored by this folder's `.gitignore`): `src/photos/` (stills, longest side capped at 3840 px, JPEG q90) and `src/film/` (DVIDS mp4, best progressive rung offered). Contact sheets: `sheets/<stem>_NN.jpg` (ONE FRAME PER SECOND, timestamp burned in, 36 per sheet) and `sheets/overview/<stem>_NN.jpg` (one frame every 4 s, 64 per sheet). Machine-readable copy: `footage.json` (Maine schema: `photos` with stem, group, file, title, url, rights, date, shows, not_shows, source, w, h, res_flag [+ clean_file]; `films` with duration, res, illustrative, windows [{start,end,shows,note}], avoid, status; `groups`; `film_groups`). Built by `tools/build_catalog.py` from `dvids_meta.jsonl`, `dvids_meta2.jsonl`, `nara_photos_meta.jsonl`, `commons_meta.jsonl`, `grabs_meta.json`, `overrides.json`, `tools/film_notes.jsonl` and this head. Tools copied from Maine (+ `dvids_fetch.py` from Enterprise); User-Agent "FleetsEndResearch/1.0". **Nothing here is committed.**

**Rights basis (read per item, quoted in each row).**
- **DVIDS** (all films, many stills): every item page read; each carries the licence line "PUBLIC DOMAIN" plus the standard DVIDS note "must comply with the restrictions shown on https://www.dvidshub.net/about/copyright" (US Navy / DoD / Air National Guard works). DVIDS stills are the 2000 px CDN copies (the original-size download needs a login); originals are 3000-7360 px (recorded per row).
- **NARA**: RG 330 Defense Visual Information still photos (330-CFD), each record's `useRestriction` read through the catalog proxy: all used items `{"status": "Unrestricted"}`. Scans are 1300-3040 px; Lippold/Parlier aboard Cole in Aden are only ~710 px.
- **Wikimedia Commons**: each file page read; kept: PD US Navy / PD US Marines / PD US Military / PD US Army / PD US National Guard / PD NASA (US federal works), CC BY 4.0 and CC BY-SA 2.0/3.0/4.0 (Aden views: credit the author, share-alike). Commons originals answered HTTP 429 (rate limit) to this IP, so most Commons stills are 1280-1920 px thumbnails of 2000-3000 px originals: re-fetch the original by hand if a shot needs it.
- **Frame grabs** `grab_769201_*`: stills taken from DVIDS video 769201 (PD) - the Navy's 2020 roll-call name cards showing each of the 17 sailors' official Navy portrait; `_c.jpg` = portrait-only crop.
- **Not used / off limits:** all TV news (CNN/ABC/AP/Reuters/C-SPAN items on archive.org), NARA `330-DIMOC-DNDEE1710952` "USS Cole Inside and Outside FBI Covering Scene" (Navy Expeditionary Combat Camera video of the damage, Dec 2000, BUT the record says "Restricted - Possibly" / copyright: not downloaded - ask the owner whether to request clearance from NARA, it is the best damage video that exists), NARA "Memorial Service USS Cole 10/18/00" (Clinton Library items, "Restricted - Possibly"), courtroom sketches (copyrighted), HII/Ingalls company photos and videos (contractor copyright), archive.org community-TV uploads, Commons "President Clinton Addressing the Press on the USS Cole Attack.webm" (PD White House TV, but the download answered 429: fetch later by hand if wanted), any photo of the dead.

**Honesty rules (binding "does NOT show").**
- **No photo or film of the explosion exists in these sources.** The blast is never shown. The blue flash in `dvids_vid_867372` is an abstract effect. Battle Stations 21 footage inside `dvids_vid_769201` (~13:00-19:00) is a **recruit-training SIMULATION at Great Lakes that re-creates the Cole attack**: label it as a re-enactment if used, never as 2000 footage.
- The only REAL moving pictures of the 2000 damage are `dvids_vid_365987` (interior after the blast + the covered hole from outside, 512x288) and short archive inserts in `dvids_vid_578152` (0:16-0:24) and `dvids_vid_768849` (1:00): the exhausted crew asleep on deck in Aden, shoring timbers.
- The famous hole: stills `cm_Defense_gov_News_Photo_001012_N_0000N_002` / `_001` (12 Oct 2000), tow `cm_USS_Cole_DDG_67_Departs` (29 Oct 2000), Blue Marlin `nara_6610002` (31 Oct 2000), `cm_USS_Cole_DDG_67_MV_Blue_Marlin`.
- **ILLUSTRATIVE, not Cole:** `dvids_vid_568223` (USS Fitzgerald DDG 62 on Transshelf, 2017 - hull 62 visible), `dvids_vid_556716` (USS John S. McCain DDG 56 on MV Treasure, 2017), `dvids_vid_729296` (USS Kidd DC drill 2019), `dvids_vid_725546` (USS Pinckney DC drill 2019), stills `nara_6457022` and `nara_6493494` (USS Arleigh Burke DDG 51), `nara_6668930` / `cm_US_Navy_060109_N_3019M_010...` (Blue Marlin with the SBX radar in 2006), `dvids_img_3976835` (Fitzgerald on Transshelf).
- `dvids_vid_856784` minutes 0:00-3:06 are USS Bainbridge (DDG 96), not Cole.
- 2014-2025 crew/drill footage shows today's crew, not the 2000 crew. Cole's own 2025 DC drills (`dvids_vid_967475`, `967476`) are vertical 9:16.
- `dvids_img_3118310` is a 2017 photomosaic, not a clean photo.
- Guantanamo footage shows the empty Expeditionary Legal Complex / Camp Justice (2011-2014); no hearing, no defendant, no al-Nashiri. The commission photos on Commons are press conferences (defence counsel, chief prosecutor), not the courtroom.
- `dvids_vid_428101`: the civilian speaker at Arlington is not named on screen: verify before naming him.
- Aden views: `cm_ISS047_E_111687...` (NASA 2016), `cm_Green_Lighthouse` (2010, date stamp burned in), `cm_Port_of_Aden` (2023 night), Steamer Point (2013), `cm_Aden_997008136093605171` (historic, mid-20th c.) - none are from 2000 except `cm_Defense_gov_News_Photo_001015_N_0000X_003` (aerial of Aden harbour with Cole at anchor, 15 Oct 2000).

**Resolution reality.** Films: 2000 Navy video only 512x288 (DVIDS legacy uploads `365984`, `365987`); 2014 memorial 1280x720; 2017-2025 items mostly 1920x1080 (several 2025 clips and `867372` vertical 9:16). Guantanamo b-roll is SD only (720x406, 720x480, 640x480); Cole at GTMO 2025 `969811` is 1280x720. Stills: NARA 330-CFD 1300-3040 px; DVIDS 2000 px copies; Commons thumbnails 1280-1920 px.

## Best items for the hook (sharpest, most dramatic, real Cole)

| # | item | why |
|---|---|---|
| 1 | `cm_Defense_gov_News_Photo_001012_N_0000N_002` | THE HOLE, 12 Oct 2000: blackened gash at the waterline, soot up the superstructure |
| 2 | `dvids_vid_365987` 2:11-2:25 | REAL 2000 video: the port side with the hole patched, oil on the water |
| 3 | `nara_6610002` | Cole riding piggyback on Blue Marlin off Aden, 31 Oct 2000 |
| 4 | `dvids_vid_365984` 0:12-0:58 | REAL 2000 video: Cole floated onto Blue Marlin; the BLUE MARLIN name; at sea |
| 5 | `cm_USS_Cole_DDG_67_Departs` | Cole towed out of Aden by Catawba, hole visible |
| 6 | `dvids_vid_768853` 9:59-10:47 | 1080p aerial passes along Cole at sea after the 2020 wreath drop |
| 7 | `dvids_vid_768853` 9:42-9:58 | the wreath falls into the sea beside the grey hull |
| 8 | `dvids_vid_768849` 4:14-4:18, 4:28-4:41 | the passageway plaque "remove your cover while transversing this p-way", the Hall of Heroes, gold stars inlaid in a passage deck (verify their meaning) |
| 9 | `cm_Defense_gov_News_Photo_001015_N_0000X_003` | aerial of Aden harbour with Cole at anchor, 15 Oct 2000 |
| 10 | `dvids_vid_152596` 1:12-1:50 | Guantanamo: watch tower, CAMP JUSTICE sign |

## Best for each moment

| moment | items |
|---|---|
| Before 2000 | `nara_6495417` (1996 new ship), `nara_6518165`, `nara_6610460`-`62` (Persian Gulf 1998), `nara_6510391`, `nara_6517391` (Norfolk 1999), `nara_6610792`-`94` (14 Sep 2000, last photos before the attack), class `nara_6457022`, `nara_6493494` (DDG 51, illustrative) |
| Aden, 12 Oct 2000 | ISS map shot `cm_ISS047_E_111687...`, harbour `cm_..._001015_N_0000X_003`, hole `cm_..._001012_N_0000N_002`/`_001`, film `dvids_vid_365987`, crew asleep on deck `dvids_vid_578152` 0:20-0:23, Lippold `nara_6611612`/`13` (low res), CMC Parlier `nara_6611610`/`11`, sea bags `nara_6612154` |
| The 17 | portraits `grab_769201_*_c.jpg`; roll call film `dvids_vid_769201` 46:20-51:50 with the bell; end card `dvids_vid_768849` 13:00 |
| Coming home (dead and wounded) | Ramstein `nara_6514779`, `6514786`, `6514789`; Dover `nara_6514883`, `6514884`, `6514889`, `6514893`; injured return Norfolk `nara_6611690`, `nara_6612018`, `nara_6612061` |
| Memorial service 18 Oct 2000 | `nara_6612074`, `6612077` (Clinton with Eisenhower behind), `6612107`, `6612053`, `6612062`, `6612057` (crowd), `6612109` (Eisenhower manning the rails), `6612115` (Taps), `6612078`, `6612104` |
| Tow and Blue Marlin | `nara_6612201`-`04`, `nara_6610001` (crew on Catawba), `cm_USS_Cole_DDG_67_Departs`, `nara_6610002`, `cm_USS_Cole_DDG_67_MV_Blue_Marlin`, film `dvids_vid_365984` 0:04-1:03; method `dvids_vid_568223` 2:26-3:00 (illustrative) |
| Pascagoula | film `dvids_vid_365984` 1:04-2:56 (arrival, crowds with flags, props on the blocks), `dvids_vid_769201` 18:26-18:32 ("LET'S ROLL - RETURN USS COLE TO FLEET" banner), stills `cm_..._001224_N_3580W_540` (night at Ingalls), `cm_010914_N_0000X_002_USS_Cole_Refloat`, `nara_6640497`/`98` (leaving 19 Apr 2002), `cm_US_Navy_020419_N_1110A_511...` |
| Return to the fleet | `cm_US_Navy_020425_N_1110A_506...`, `cm_US_Navy_020425_N_3692H_007...` (families, 25 Apr 2002), `nara_6640500`, `nara_6640521`/`22` (Aug 2002), `cm_US_Navy_020809_N_6641E_501...` |
| Later service | `nara_6655069`, `nara_6640814` (Souda Bay 2004), `nara_6699960` (Gulf of Aden patrol 2006), DVIDS 2010-2024 stills (group G), films `dvids_vid_856784` 3:07-5:28 (2022 homecoming), `dvids_vid_939943`, `dvids_vid_971211`, `dvids_vid_967479` (RHIB) |
| Hall of Heroes / memorials | `dvids_vid_768849` 4:14-4:50 (plaque, Hall of Heroes, gold stars in the deck), `dvids_vid_578152` 0:24-0:28; Cole Memorial Norfolk `dvids_img_2231535`, `4814863`, `6883774`, `cm_USS_Cole_Memorial_at_Naval_Station_Norfolk_DVIDS...`; ceremonies `dvids_vid_365981`, `dvids_vid_768853`, `dvids_vid_428101` (Arlington), `dvids_vid_769201` |
| Guantanamo / the trial | films `dvids_vid_152596`, `dvids_vid_384521`, `dvids_vid_283025`, Cole at GTMO 2025 `dvids_vid_969811` 1:36-2:10, `dvids_vid_970910`; stills `dvids_img_71486`, `72577`, `64536`, `64538` (ELC/Camp Justice; 64536/64538 only 600 px), `cm_Former_air_terminal...`, press conferences `cm_Accused_USS_Cole_mastermind...`, `cm_US_Navy_111109_N_RF645_192...`, `cm_Defense_for_USS_Cole_bombing...` |
| Namesake | `cm_Cole_DS_USMC` (Sgt Darrell S. Cole, USMC portrait), `dvids_vid_768849` 6:00-6:24 (Medal of Honor, portrait), `dvids_vid_512226` 0:16-0:20 (bugler-to-machine-gunner request stamped DENIED) |

## Gaps (no free source found)
- **The explosion itself**: no photo or film exists in these sources.
- **The hole in high resolution / interior damage stills**: only the two 001012 DoD photos (Commons, 2670 px originals) and the 512x288 Navy video; NARA 330-DIMOC Navy combat-camera video of the scene is "Restricted - Possibly" (see above).
- **Commissioning ceremony 8 Jun 1996**: no photo of the ceremony found (only `nara_6495417`, the new ship at sea, Jul 1996). **Launch 1995 at Ingalls**: none.
- **Ingalls dry-dock repair work (2001)**: no PD photo of the hull being rebuilt; only the night arrival (Dec 2000), the refloat (Sep 2001) and the "Let's Roll" banner insert. HII photos exist but are company copyright.
- **Cdr Kirk Lippold official portrait**: only the two 710 px NARA photos aboard Cole in Aden.
- **Norfolk memorial service 18 Oct 2000 on film**: none free (Clinton Library video is restricted).
- **Arleigh Burke class line drawings/plans**: none found on Commons/NARA in PD; build the profile from photos.
- **Al-Nashiri / the trial in session**: no imagery allowed (only sketches, which are copyrighted).
- Commons stills are mostly 1280-1920 px thumbnails (originals rate-limited); 13 picked Commons files could not be fetched at all (HTTP 429): 'MV Blue Marlin carrying USS Cole' (900 px, the aerial piggyback - same scene as `nara_6610002`), 'US Navy 020418-N-1110A-505 Hall of Heroes aboard USS Cole', 'US Navy 020419-N-0000B-002 USS Cole leaves Pascagoula', 'US Navy 001015-N-5830P-006 Injured USS Cole Sailor returns home', 'Defense.gov News Photo 001030-M-0557M-006', '001103-N-5636P-004', 'US Navy 051012-N-8720O-020', 'USS Cole (DDG-67) 1998', 'USS Cole (DDG-67)', 'USS Cole 2007', and two Guantanamo commission press photos. Fetch by hand later.
