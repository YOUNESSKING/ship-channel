# USS Indianapolis (CA-35) - footage list

Built 2026-12-08 for the Indianapolis video (launched 7 Nov 1931, Camden NJ; FDR's ship for the 1933 fleet review and the 1936 Good Neighbor cruise to South America; Spruance's Fifth Fleet flagship 1943-45; hit by a kamikaze off Okinawa 31 Mar 1945; repaired at Mare Island; left San Francisco 16 Jul 1945 with Little Boy components, delivered to Tinian 26 Jul; torpedoed by I-58 (Cdr Mochitsura Hashimoto) just after midnight 30 Jul 1945 in the Philippine Sea, sank in about 12-15 min; some 880 of 1,195 went into the water, 316 survived after four to five days; found by Lt Wilbur Gwinn's PV-1 Ventura 2 Aug, Lt Adrian Marks landed his PBY on the open sea; survivors taken to Peleliu and on USS Tranquillity to Guam; Capt Charles B. McVay III court-martialed Dec 1945, Hashimoto testified; exonerated by Congress 2000; Harold Bray the last survivor, 99 in Jun 2026). Files sit in `src/` (git-ignored by this folder's `.gitignore`): `src/photos/` (stills, longest side capped at 3840 px, JPEG q90) and `src/film/` (mp4). Contact sheets: `sheets/<stem>_NN.jpg` (ONE FRAME PER SECOND, timestamp burned in, 36 per sheet) and `sheets/overview/<stem>_NN.jpg` (one frame every 4 s, 64 per sheet); photo thumbnails `sheets/photos/`. Machine-readable copy: `footage.json` (Cole schema: `photos` with stem, group, file, title, url, rights, date, shows, not_shows, source, w, h, res_flag, orig_px, got; `films` with duration, res, illustrative, windows [{start,end,shows,note}], avoid, status; `groups`; `film_groups`). Built by `tools/build_catalog.py` from `dvids_meta.jsonl`, `nara_photos_meta.jsonl`, `nara_film_meta.jsonl`, `ia_meta.jsonl`, `commons_meta.jsonl`, `overrides.json`, `tools/film_notes.jsonl` and this head. Tools copied from the Cole folder and patched (NARA type filter now client-side, `tools/nara_films.py`, `tools/ia_get.py`, Commons thumbnail widths, DVIDS `MAXW`); User-Agent "FleetsEndResearch/1.0". **Nothing here is committed.**

**Film review method.** Every film was watched on its 4 s overview sheets (`sheets/overview/`); 1 s sheets exist for the films downloaded first (`sheets/<stem>_NN.jpg`) for frame-exact trimming. Window times are from the overviews: trim +-1 s on the 1 s sheets or in the editor. Long films (> 4:15) were reviewed on their first 1-2 overview sheets only where the note says so.

**Rights basis (read per item, quoted in each row).**
- **NARA films (`nara_*` film)**: RG 428 Naval Photographic Center films (428-NPC), US Navy productions = US federal works. The catalog `useRestriction` is quoted per item: mostly `"Undetermined"` (NARA's default for Navy film; no copyright claim in the record), some `"Unrestricted"`.
- **archive.org films (`ia_*`)**: uploads of the same NARA 428-NPC / RG 434 Navy and DOE films by the wwIIarchive collection, licenseurl = Public Domain Mark. The NARA record status of each source was checked: `ia_NPC_8708` and `ia_NPC_11032` Unrestricted; `ia_NPC__5211`, `ia_NPC_4641`, `ia_NPC_4955`, `ia_NPC_2649`, `ia_InsideEnolaGay` Undetermined; **`ia_NPC_11035` (B-29s land at Saipan) and `ia_NPC_14038` (Nimitz B-29) are flagged by NARA "Restricted - Possibly" (copyright)** - probably a blanket flag on Navy film, but RIGHTS DOUBT: ask the owner before use.
- **DVIDS** (films and modern stills): every item page read; each carries the licence line "PUBLIC DOMAIN" (US Navy / USMC / NHHC works). Stills are the 2000 px CDN copies (originals 2200-6700 px, recorded per row).
- **NARA stills**: RG 19 (Bureau of Ships, 19-N / 19-LCM, incl. the Mare Island July 1945 photos), RG 80 (80-G, 80-GK colour), RG 77 (Manhattan Project 77-BT, Little Boy loading at Tinian), RG 342 (USAF), FDR Library; each record's `useRestriction` quoted (all used items "Unrestricted").
- **Wikimedia Commons**: each file page read; kept only PD US Navy / PD US Government / PD US Air Force / PD US DOE / PD US NPS / CC-PD-Mark, plus CC BY 2.0 (BUMED Library photo - credit "U.S. Navy BUMED Library and Archives") and CC BY-SA 3.0 (2008 aerial of North Field - credit the author, share-alike). Commons originals answer HTTP 429 to this IP: stills are 1280-3840 px standard thumbnails (orig px recorded per row).
- **Off limits / not used:** the 2017 R/V Petrel wreck footage (it appears inside `dvids_vid_760743` 2:56-3:03 - avoid), all TV news and news interviews, anything from *Jaws*, the 2016 film *USS Indianapolis: Men of Courage*, paintings of the sinking (several appear inside Navy videos - avoid as noted), and **any photo of the dead**: NARA 80-G-490314-A "Photograph of USS Indianapolis Shipmates" (caption: the body of a bluejacket at Peleliu) was downloaded by the search and then **deleted**.

**Honesty rules (binding "does NOT show").**
- **No photo or film of the sinking, the torpedo hits or the men in the water during the 4-5 days exists.** Nothing here shows the ship sinking. Shark footage exists only inside third-party re-enactments (`dvids_vid_420971` 2:48-3:48, `dvids_vid_629970`) - never use.
- **Indianapolis herself on film (real):** `ia_NPC__5211` 1:24-1:44 (at anchor off Saipan, colour, July 1944; burned timecode), `ia_NPC_8708` (aboard her at Iwo Jima Feb-Mar 1945: Nimitz piped aboard, mail balloon, PB4Y, officers on her deck; washed-out), `ia_NPC_4641` / `ia_NPC_4955` (Spruance at Saipan, not the ship). No NARA film of the 1936 FDR cruise or the 1933/1934 fleet reviews was found online.
- **The rescue and the survivors on film (real Aug 1945):** `nara_79345` 4:52-4:59 (two survivors on a raft alongside a ship - the rescue section of a mixed reel; the rafts at 3:06-3:23 are UNVERIFIED), `nara_79442` (Peleliu: ambulances, stretchers hoisted onto the hospital ship), `nara_79723` / `nara_79722` / `nara_79728` (USS Tranquillity at Guam, survivors down the gangway; survivors flown out by transport).
- **ILLUSTRATIVE, not Indianapolis:** `nara_79810`, `nara_79804` (sister ship USS Portland at the Truk surrender, Sep 1945), `nara_78469` (aboard USS Chester, Northampton class, Iwo Jima), `nara_78107`, `nara_79102`, `nara_77256`, `nara_78623` (bombardments, ships unidentified), `nara_79867` (I-400, not I-58), `ia_NPC_2649` (a US submarine), `nara_80214` (US torpedo tests 1945), `nara_79321`, `nara_78371`, `ia_NPC_11036` (PBM / PB2Y flying boats, not Marks' PBY), `ia_NPC_1940`, `ia_NPC_16244` (PBYs 1942-43), **`ia_NPC_11032` 3:56-4:32 (men in life jackets swimming to rafts on the open sea - a Feb 1945 air-sea rescue demonstration, the closest PD image of men in the water)**, `ia_NPC_11035` / `ia_NPC_14038` (B-29s on Saipan/Guam, not Tinian), modern sea b-roll `dvids_vid_895105`, `dvids_vid_1015244`, `dvids_vid_640884`. Stills: `nara_496082674` is **USS Louisville (CA-28)** per its original caption although filed under Indianapolis; Portland/Northampton/Chester class shots in group H.
- `ia_InsideEnolaGay`: the 'ENOLA GAY' nose name is real (0:04-0:12), but the air-to-air B-29 shots may be other 509th planes; the two mushroom clouds at 2:16-2:35 must be checked (Hiroshima vs Nagasaki) before captioning.
- **Harold Bray (NHHC video `dvids_vid_1010719`)**: usable NHHC footage = memorial wall, the '317 SURVIVED' exhibit panel, the ship's bell 1932, the 2005 survivors photo with SECNAV England. Bray's boot-camp and police portraits and family photos are shown by courtesy of the family; segments labelled "Courtesy of Sara Vladic / USS Indianapolis: The Legacy" are third-party copyright - do not use. DVIDS stills of Bray: `dvids_img_4576813` (2018 reunion, with RADM Cox), `dvids_img_8052293` (2023, CPO selectees at his home in Benicia).
- The modern items (2015-2026) show today's Navy and the survivors as old men; never cut them as 1945.

**Resolution reality.** All 1944-45 film is SD (NARA 720x480 4:3; archive.org copies 1280x720 upscales of SD with burned timecode on NPC-4641/5211/1940/2649): pillarbox and keep it small or graded. DVIDS videos 1080p. Stills: NARA 3000-3840 px (FDR Library 600 px only), Commons 1280-3840 px thumbnails, DVIDS 2000 px.

## Best items for the hook (sharpest, most dramatic, real unless marked)

| # | item | why |
|---|---|---|
| 1 | `nara_148727930` / `nara_505631723` | THE LAST PHOTOS: Indianapolis off Mare Island 10 Jul 1945, her final paint - 6 days before she sailed with the bomb |
| 2 | `ia_NPC__5211` 1:24-1:44 | the ship herself on colour film, at anchor off Saipan 1944 (crop the timecode) |
| 3 | `nara_76048570` / `nara_76048645` | Little Boy hoisted into Enola Gay's bomb bay on Tinian - the cargo she delivered |
| 4 | `nara_79345` 4:52-4:59 | two sunburnt survivors on a raft alongside a ship, Aug 1945 |
| 5 | `ia_NPC_11032` 3:56-4:32 | ILLUSTRATIVE: men in kapok life jackets swimming in the open sea toward rafts (1945 Navy colour) |
| 6 | `nara_79722` 0:56-1:10 | bow lettering U.S. NAVY HOSPITAL SHIP TRANQUILLITY arriving at Guam |
| 7 | `nara_79722` 1:58-2:18 | survivors' young faces coming down the gangway, Guam |
| 8 | `nara_148728696` | two survivors on their hospital beds at Peleliu |
| 9 | `nara_148728704` | Capt McVay talking to correspondents after the sinking |
| 10 | `nara_79321` 5:24-5:56 + 6:12-6:20 | ILLUSTRATIVE: empty open sea from a flying boat, then a man alone in a raft |
| 11 | `nara_80214` 1:44-2:08 | ILLUSTRATIVE: torpedo detonation, a column of white water (US test) |
| 12 | `nara_79867` 0:52-1:04 | ILLUSTRATIVE: a Japanese submarine's conning tower with flag (I-400) |
| 13 | `ia_InsideEnolaGay` 0:04-0:12 | the name ENOLA GAY on the nose, Tinian night |
| 14 | `dvids_vid_1010719` 0:12-0:15 | the ship's bell, U.S.S. INDIANAPOLIS 1932 (NHHC) |
| 15 | `nara_148727894` | the bow towering on the building ways, launch 1931 |

## Best for each moment

| moment | items |
|---|---|
| The ship 1931-41 | launch `nara_148727894`/`96`/`98`; trials 19-N series `nara_496082655`-`672`; plans `nara_6919451`, Commons inboard profile; FDR 1936 `nara_197103`/`197053`/`197104` (600 px), Commons FDR set; heavy cruisers off San Pedro `nara_404794633` |
| Flagship 1943-45 | `ia_NPC__5211`, `ia_NPC_8708`, `ia_NPC_4641`, `ia_NPC_4955`; stills `nara_148728526` (Spruance and staff), `nara_148728514` (under fire off Saipan), Commons NH 49705 (Spruance, Mitscher, Nimitz, Lee aboard) |
| Mare Island July 1945 | `nara_148727930`, `nara_505631723`, `nara_148727932`/`34`/`36` (12 Jul 1945 at the pier), Commons 19-N-86911 |
| Tinian and the bomb | 77-BT series (`nara_76048570`, `645`, `653`, `660`, `664`, `676`, `681`, `688`, `712`, `731`, `519394`), Enola Gay `nara_204974223`, `nara_204972598`, `nara_76048554`, `nara_76048622`, `nara_519393`, North Field `nara_204976297`; film `ia_InsideEnolaGay`, `ia_NPC_11035` / `ia_NPC_14038` (ILLUSTRATIVE, rights doubt) |
| I-58 and the torpedoes | Commons I-58 / I-53 (80-G-351895), Hashimoto portrait (PD-Japan), film `nara_79867` (I-400), `ia_NPC_2649` (US sub), `nara_80214` (torpedo hits) |
| The water, 4-5 days | ILLUSTRATIVE only: `ia_NPC_11032` 3:56-4:32, `dvids_vid_895105` 0:40-0:57 (modern, water level and underwater), `nara_79321` 5:24-5:56 (empty sea), `dvids_vid_640884` (Philippine Sea today) |
| Found and rescued | `nara_404794473` (Lt Marks), `nara_520976` (PBY-5A), Commons PV-1 Ventura, Cecil J. Doyle, Ringness, Bassett `nara_7575265`/`66`; film `nara_79345`, `ia_NPC_16244`, `ia_NPC_1940` |
| Peleliu and Guam | film `nara_79442`, `nara_79723`, `nara_79722`, `nara_79728`; colour stills 80-GK `nara_148728734`-`742`, `nara_100311133`/`35`; hospital `nara_148728694`, `96`, `702`, `706` |
| McVay and the court-martial | `nara_148728704`; Commons McVay portrait (rights doubt, see row) |
| Memory | DVIDS memorial stills (group I), `dvids_vid_1010719`, `dvids_vid_420942`, `dvids_vid_420971`, `dvids_vid_618346`, `dvids_vid_761118`, `dvids_img_9232828` (80th, 2025) |

## Gaps (no free source found)
- **The sinking, the men in the water, sharks**: no photo or film exists (only re-enactments and paintings, all third-party).
- **Indianapolis on film in the 1930s** (1933/1934 fleet reviews, FDR's 1936 cruise): only FDR Library stills (600 px). NARA lists Universal/Paramount newsreels (copyright) - not used.
- **The court-martial (Dec 1945, Washington Navy Yard)**: no PD photo of the courtroom or of Hashimoto testifying was found; NARA 208-PU-85A-10 "Arrives to testify at McVay court martial" is "Restricted - Possibly" (OWI/press) - not downloaded. No film.
- **Hunter Scott 1998-2000** and the 2000 Congress resolution: no PD imagery found.
- **The Indianapolis memorial (canal walk)**: only Navy photos of ceremonies at it (2021, 2025); no clean PD wide shot.
- **Lt Wilbur Gwinn** portrait, **PV-1 of VPB-152**: none found PD (only generic PV-1 photos).
- **I-58 at sea in 1945**: only the 1944 trial-run photo (600 px, PD-Japan) and the 1945 surrender photo with I-53.
- NHHC's own NH-series web pages (history.navy.mil) could not be reached from this machine (connection refused); NH photos came through Commons copies.


## Films

### Film group A: INDIANAPOLIS HERSELF ON FILM (1944-45 Navy film) (4)

- `ia_NPC_4641` Admirals King, Nimitz, Spruance & Lt. General Holland M. Smith, At Saipan, 07/17/1944 (archive.org NPC-4641) | 1944-07-17 | 1280x720 | 7:38 | https://archive.org/details/NPC-4641 | rights: archive.org licenseurl: http://creativecommons.org/publicdomain/mark/1.0/ (Public Domain Mark); creator: United States. Navy; copy of NARA 77170 (useRestriction status: Undetermined); US Navy / US gov film
  - shows: REAL 17 Jul 1944 NAVY FILM (NPC #4641 'Admirals King, Nimitz, Spruance & Lt Gen Holland M. Smith at Saipan'; NARA: 'PB4Y taxis on strip; Smith in jeep; Adms King & Spruance greeted by Smith; King talks to Spruance; Nimitz & Spruance converse on strip; King interviewed; King & Nimitz board PB4Y'): admirals in khakis and sun helmets on Aslito airfield, Saipan, beside a PB4Y Liberator; Marines in a USMC jeep; groups of officers talking
  - does NOT show: Not the ship. Burned-in RTC timecode at the bottom of every frame (crop). Identify Spruance by face before captioning. SD upscaled.
  - avoid: Burned timecode on every frame
  - 0:12-0:16 (12-16 s): PB4Y Liberator taxis on the strip
  - 0:20-0:46 (20-46 s): Admirals and generals meet beside the plane
  - 0:48-1:04 (48-64 s): Close: admirals talking in sun helmets [Spruance/King per NARA]
  - 1:08-1:18 (68-78 s): Admirals in a jeep at the shore
  - 2:16-2:32 (136-152 s): Admirals in a USMC jeep, the sea behind [good]
  - 3:32-3:56 (212-236 s): Admiral in white cap with a Marine officer, close
  - 5:24-5:48 (324-348 s): Liberator on the strip, admirals by a jeep
- `ia_NPC_4955` Lt Gen. Holland M. Smith & Admiral Spruance On Observation Point, Saipan, 07/17/1944 (archive.org NPC-4955) | 1944-07-17 | 1280x720 | 5:21 | https://archive.org/details/NPC-4955 | rights: archive.org licenseurl: http://creativecommons.org/publicdomain/mark/1.0/ (Public Domain Mark); creator: United States. Navy; copy of NARA 77289 (useRestriction status: Undetermined); US Navy / US gov film
  - shows: REAL 17 Jul 1944 NAVY FILM (NPC #4955 'Lt Gen Holland M. Smith & Admiral Spruance on observation point, Saipan'; NARA 77289: 'Smith & Spruance on high ground; pan over terrain, smoke and water; Smith; Marines drink, use binoculars; Smith & Spruance with binoculars'): Admiral Raymond A. Spruance - Indianapolis' admiral - with Marine Lt Gen Holland Smith on a Saipan hilltop
  - does NOT show: Not the ship. Not reviewed shot-by-shot (overview not made in time): check before use; IA copy may carry a burned timecode like NPC-4641.
  - avoid: Review before use
  - **no usable window** (see does NOT show)
- `ia_NPC_8708` USS Indianapolis (CA-35), Iwo Jima, 1945 (archive.org NPC-8708) | 1945-02 | 1280x720 | 6:20 | https://archive.org/details/NPC-8708 | rights: archive.org licenseurl: http://creativecommons.org/publicdomain/mark/1.0/ (Public Domain Mark); creator: United States. Navy; copy of NARA 78599 (useRestriction status: Unrestricted); US Navy / US gov film
  - shows: REAL Feb-Mar 1945 NAVY FILM ABOARD USS INDIANAPOLIS (NPC #8708 'USS Indianapolis (CA-35), Iwo Jima, 1945'; NARA 78599: '1) fire bombs burst on Iwo Jima 2) CL bombards Iwo Jima 3) Adm. Nimitz piped aboard USS INDIANAPOLIS 4) balloons for air-to-sea mail 5) PB4Y passes 6) sea-to-air mail transfer, balloon on deck of USS INDIANAPOLIS 7) Japanese prisoners climbing out of a motor whaleboat 8) Nimitz & officers piped aboard USS INDIANAPOLIS 9) officers pose on deck for a picture'): bomb bursts and smoke on Iwo Jima, a camouflaged light cruiser and a battleship firing, officers in khakis at the rail watching, Nimitz climbing the ladder aboard Indianapolis, a mail balloon rising from her deck, a PB4Y flying low to snatch the line, sailors handling the balloon on deck, Japanese prisoners hoisted aboard from a whaleboat, a whaleboat alongside, a large group of officers posed on her deck (Spruance's staff), an admiral at the rail
  - does NOT show: Washed-out, low-contrast, grainy ('not in the greatest shape'); SD upscaled to 1280x720 by the uploader. Which ship each Iwo bombardment shot was taken from is not stated. No sinking. Prisoners' faces visible (5:04-5:12) - avoid close faces.
  - avoid: 1:56-2:40 grey sky/blank; 3:44 overexposed; 4:52 and 5:04-5:12 blurred close-ups (prisoners); washed-out overall
  - 0:08-0:28 (8-28 s): Bomb bursts and black smoke on Iwo Jima
  - 0:44-1:04 (44-64 s): Light cruiser firing at Iwo Jima
  - 1:04-1:20 (64-80 s): Camouflaged battleship firing, flash and smoke [good]
  - 1:24-1:40 (84-100 s): Battleship and destroyer off Iwo
  - 1:40-1:56 (100-116 s): Battleship broadside, low
  - 2:40-2:52 (160-172 s): Officers in khakis at Indianapolis' rail watching [aboard per NARA]
  - 2:52-3:00 (172-180 s): Admiral (Nimitz) climbs the ladder aboard Indianapolis [THE SHIP; good]
  - 3:08-3:16 (188-196 s): Mail balloon floats up from the deck [unusual]
  - 3:20-3:34 (200-214 s): PB4Y Liberator swoops low over the sea
  - 3:36-3:48 (216-228 s): Sailors on Indianapolis' deck with a mail bag on a line
  - 4:14-4:24 (254-264 s): Big balloon on deck, men handling it [aboard Indianapolis]
  - 4:24-4:34 (264-274 s): PB4Y passes low toward camera
  - 5:16-5:26 (316-326 s): Officers piped aboard on deck
  - 5:40-6:06 (340-366 s): Large group of officers posed on Indianapolis' deck [Spruance's staff (check)]
  - 6:12-6:18 (372-378 s): Admiral at the rail, sea behind
- `ia_NPC__5211` Invasion Of Saipan: USS Indianapolis (CA-35) & Admirals King, Nimitz, & Turner (archive.org NPC--5211) | 1944-07-10 | 1280x720 | 5:26 | https://archive.org/details/NPC--5211 | rights: archive.org licenseurl: http://creativecommons.org/publicdomain/mark/1.0/ (Public Domain Mark); creator: United States. Navy; copy of NARA 77402 (useRestriction status: Undetermined); US Navy / US gov film
  - shows: REAL July 1944 NAVY COLOUR FILM (Naval Photographic Center #5211 'Invasion of Saipan: USS Indianapolis (CA-35) & Admirals King, Nimitz & Turner'; NARA description: '1) MS Admirals Nimitz & King aboard a CA. 2) MS-Pan USS INDIANAPOLIS at anchor. 3) LS hospital ship off-shore. 4) officers touring island. 5) Admiral Turner talks to men. 6) flag raising'): admirals in khakis walk along a cruiser's deck past life rafts and stand talking at the rail (Spruance's flagship), then INDIANAPOLIS AT ANCHOR OFF SAIPAN, bow-on and quarter views, a ship offshore, admirals and Marine officers ashore on Saipan, bulldozed airfield, a US flag raised over the island
  - does NOT show: Burned-in VHS-style timecode at the bottom of EVERY frame (crop the bottom ~12 % or mask). Faded colour, soft (SD upscaled to 1280x720 by the uploader). Which admiral is which is per the NARA description - check faces before naming (Spruance may be among them). No combat.
  - avoid: Burned timecode on every frame; 4:12-4:27 dark; overexposed flag shots 4:44-4:50
  - 0:00-0:10 (0-10 s): Two admirals walk the cruiser's deck past life rafts [aboard Indianapolis per NARA; colour]
  - 0:12-1:20 (12-80 s): Three admirals in khakis talking at the rail, guns behind [long static; pick 4 s]
  - 1:24-1:44 (84-104 s): INDIANAPOLIS at anchor, bow-on, then turning broadside [THE SHIP IN COLOUR; best]
  - 1:44-2:04 (104-124 s): Distant ship off the shore of Saipan [pale]
  - 2:08-2:40 (128-160 s): Admirals and officers ashore, helmets, the sea behind
  - 2:48-3:20 (168-200 s): Officers gather by a hut, Marine generals, jeeps
  - 3:28-3:48 (208-228 s): Bulldozed airfield, vehicles (Aslito)
  - 4:40-4:56 (280-296 s): Crowd of troops at a flag-raising
  - 4:56-5:06 (296-306 s): US flag flying against clouds over Saipan [good]

### Film group B: The rescue at sea, Aug 1945 (real Navy film, mixed reel) (1)

- `nara_79345` 428-NPC-12522: RESCUE OF SURVIVORS FROM USS INDIANAPOLIS/TYPHOON DAMAGE ABOARD USS SALAMAUA | 1945-08-20 | 720x480 | 6:25 | https://catalog.archives.gov/id/79345 | rights: NARA useRestriction: {"status": "Undetermined"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - **ILLUSTRATIVE:** MIXED REEL: NARA title 'Rescue of survivors from USS Indianapolis / Typhoon damage aboard USS Salamaua' (428-NPC-12522). 0:12-2:44 = typhoon damage aboard the escort carrier Salamaua (June 1945), NOT Indianapolis. The record does not say which later shots belong to the Indianapolis rescue: treat 3:06-3:23 (one-man raft with a small sail, aviator-type) as UNVERIFIED.
  - shows: REAL 1945 NAVY FILM, Aug 1945 rescue section (from ~3:00): open-sea rescue - a small raft with a sail adrift on a grey sea (3:06-3:23), a ship's boat lowered in heavy swell, a patrol plane low over the sea (3:32-3:36), several small rafts on a dark sea at dusk (3:48-3:58), a destroyer escort silhouetted against the clouds at sea (4:12-4:23, hull number unreadable), crew silhouetted at the rail against the sky; then THE KEY SHOT: two sunburnt survivors, one in a kapok life jacket, on a balsa/floater raft alongside a ship, pulled in by a line (4:52-4:59); two exhausted survivors sitting on a deck (5:00-5:02); stretcher cases handled on a ship's deck and transferred to a landing craft (5:04-6:10)
  - does NOT show: No ship sinking, no dead (stretcher cases are covered with blankets: they are living injured in context, but check before use). Rescuing ship's name not legible; DE hull number not legible (do not caption as Cecil J. Doyle/Bassett without proof). Rafts at 3:06-3:23 may be a different rescue. 720x480 SD 4:3.
  - avoid: 0:00-0:11 NARA logo/title; 0:12-2:44 USS Salamaua typhoon damage (wrecked planes on a carrier deck) - not Indianapolis; 4:37-4:51 black; 6:12-end grey
  - 3:06-3:23 (186-203 s): One-man raft with a small sail on a grey swell, a man aboard [UNVERIFIED which rescue; good 'alone at sea' image]
  - 3:24-3:26 (204-206 s): Raft and a swimmer seen from a ship [unverified]
  - 3:44-3:51 (224-231 s): Ship's boat in heavy swell, seen from above
  - 3:52-3:56 (232-236 s): Patrol plane passing low against a grey sky [small in frame]
  - 3:48-4:00 (228-240 s): Small rafts on a dark sea at dusk [dark]
  - 4:12-4:24 (252-264 s): Destroyer escort silhouette under big clouds at sea [best wide, moody]
  - 4:26-4:36 (266-276 s): Crew silhouettes at the rail against the sky [silhouette]
  - 4:52-4:59 (292-299 s): TWO SURVIVORS ON A RAFT alongside, kapok life jacket, line thrown [THE KEY SHOT; living survivors]
  - 5:00-5:02 (300-302 s): Two survivors sitting on a deck, sunburnt, a cask beside them [faces]
  - 5:04-5:23 (304-323 s): Stretcher cases on a ship's deck, sailors carry them [living injured; check]
  - 5:24-6:10 (324-370 s): Stretchers transferred over the side to a landing craft

### Film group C: Survivors reach Peleliu and Guam, Aug 1945 (real Navy film) (4)

- `nara_79442` 428-NPC-12965: SURVIVORS OF USS INDIANAPOLIS (CA-35) | 1945-08-18 | 720x480 | 10:02 | https://catalog.archives.gov/id/79442 | rights: NARA useRestriction: {"status": "Undetermined"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - shows: REAL Aug 1945 NAVY FILM (428-NPC-12965, 'Survivors of USS Indianapolis (CA-35)', CINCPAC prod., dated 18 Aug 1945 in the record): survivors arrive by Navy ambulance (Dodge WC ambulances with red crosses) at a dock/airstrip on Peleliu (shattered palm trees), are carried on stretchers and helped by corpsmen, lifted in stretcher slings by crane up the side of a white hospital ship (USS Tranquillity / Bountiful class, red cross on the hull, crew lining the rails), landing craft bringing stretcher cases alongside; the hospital ship at anchor and steaming out past a breakwater
  - does NOT show: Not the sinking, not the water: no men in the sea. Living, injured survivors on stretchers (no dead). Hospital ship name not legible: do not name it on screen without a source. 720x480 SD, 4:3 (pillarbox).
  - avoid: 0:00-0:11 slate (428 NPC 12965) + white; 0:12-1:31 near-black frames; 7:12-8:04 dark/murky; 9:44-end END OF RECORDING card
  - 1:32-1:46 (92-106 s): Row of Navy ambulances on a coral road, shattered palms (Peleliu) [sharp]
  - 1:46-2:02 (106-122 s): Corpsmen lift stretcher cases from an ambulance at the pier
  - 2:10-2:30 (130-150 s): Survivors helped from ambulances, men in skivvies [faces of survivors]
  - 2:56-3:12 (176-192 s): Ambulances with red crosses drive past Quonset huts [sharp]
  - 3:36-3:50 (216-230 s): Stretcher in a sling hoisted up the hospital ship's side, clouds [strong]
  - 4:00-4:30 (240-270 s): Stretcher hoisted aboard, crew at the rails
  - 4:48-5:30 (288-330 s): Hospital ship's rails crowded with men, US flag, stretcher sling [good low angle]
  - 6:02-6:16 (362-376 s): Crew lining the hospital ship's rail, flag
  - 6:24-6:52 (384-412 s): Survivors walk out of a hut, helped into an ambulance
  - 8:12-8:30 (492-510 s): Landing craft with stretcher cases alongside, men standing in the boat
  - 8:46-9:10 (526-550 s): White hospital ship with red cross, a boat alongside [best wide]
  - 9:10-9:28 (550-568 s): Hospital ship steams away into open sea, big clouds [best wide, end of story]
- `nara_79722` 428-NPC-14350: 14350 PROD: CINCPAC SUBJ: SURYIVORS REACH GUAM 369" | 1945-01-01 | 720x480 | 9:32 | https://catalog.archives.gov/id/79722 | rights: NARA useRestriction: {"status": "Undetermined"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - shows: REAL Aug 1945 NAVY FILM, CINCPAC (428-NPC-14350 'Survivors reach Guam', sharpest of the Guam reels): Apra Harbor, Guam with hills behind; the white hospital ship USS TRANQUILLITY comes alongside the pier, bow lettering 'U.S. NAVY HOSPITAL SHIP TRANQUILLITY'; Navy nurses and officers at the rail; survivors (young men in dungarees and skivvies, tags on their shirts) walk down the gangway, close-ups of faces; stretcher cases carried down the brow to ambulances; nurses lining the rail at the end
  - does NOT show: Not the sea or the rescue; no dead. Survivors not named. 4:12 onward = an unrelated CINCPAC newsreel 'Project 11 / Lt Locke' (naval supply depot, Quonset huts, coins in a hand, men in a bus): NOT Indianapolis. 720x480 SD 4:3.
  - avoid: 0:00-0:07 NARA logo/title; 4:12-end unrelated 'Project 11' newsreel with slates
  - 0:08-0:34 (8-34 s): Apra Harbor, pier and hills, hospital ship in the distance [sharp establishing]
  - 0:36-0:42 (36-42 s): White hospital ship approaches across the harbour
  - 0:44-0:54 (44-54 s): Tranquillity alongside, full profile, clouds [best ship shot]
  - 0:56-1:10 (56-70 s): Low angle bow: U.S. NAVY HOSPITAL SHIP TRANQUILLITY, flag [name shot]
  - 1:12-1:22 (72-82 s): Hull side with the name, men on the pier
  - 1:24-1:32 (84-92 s): Nurses and officers at the rail
  - 1:36-1:56 (96-116 s): Survivors come down the gangway [good]
  - 1:58-2:08 (118-128 s): Survivor close-ups on the brow, tag on the shirt [strong faces]
  - 2:10-2:18 (130-138 s): Survivor walks past camera, young face [strong]
  - 2:20-2:32 (140-152 s): Crowd watches the gangway
  - 2:32-2:40 (152-160 s): Brow with a wheeled stretcher trolley, silhouette
  - 3:00-3:20 (180-200 s): Survivor helped down; stretcher case carried
  - 3:44-4:10 (224-250 s): Stretchers carried to ambulances at the foot of the stairs
  - 4:04-4:10 (244-250 s): Nurses lining the rail, TRANQUILLITY lettering, red cross [good]
- `nara_79723` 428-NPC-14352: SURVIVORS OF USS INDIANAPOLIS REACH GUAM | 1945-08-09 | 720x480 | 6:48 | https://catalog.archives.gov/id/79723 | rights: NARA useRestriction: {"status": "Undetermined"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - shows: REAL Aug 1945 NAVY FILM (428-NPC-14352 'Survivors of USS Indianapolis reach Guam', record date 9 Aug 1945): the white hospital ship USS TRANQUILLITY (AH-14) docks at Guam; rows of Navy ambulances on the pier, crowds of sailors waiting, the bow lettering 'U.S. NAVY HOSPITAL SHIP TRANQUILLITY' with the US flag, survivors walk down the gangway and brows, some on stretchers, carried to ambulances, officers greet them
  - does NOT show: Not the sea, not the rescue itself. No dead. Survivors are not identified by name. Harbour = Guam per the title (Apra Harbor). 720x480 SD 4:3.
  - avoid: 0:00-0:07 NARA logo + title card; 4:12-4:55 dark/silhouettes; 6:40 white, 6:44 End of Recording
  - 0:08-0:30 (8-30 s): Pier with Tranquillity's superstructure and a crowd, clouds [sharp, static]
  - 0:32-0:46 (32-46 s): Pier lined with ambulances, freighters in harbour [good establishing]
  - 1:24-1:36 (84-96 s): Tranquillity alongside, crowds of sailors on the pier
  - 1:36-1:42 (96-102 s): Hull side with the big red cross, ambulance on the pier
  - 1:44-2:16 (104-136 s): Brow lowered from the white hull, ambulances wait, crowd [good]
  - 2:16-2:20 (136-140 s): Ambulance with red cross drives along the pier
  - 2:20-2:40 (140-160 s): Survivors come down the brow, low angle against the sky [strong]
  - 2:56-3:14 (176-194 s): Survivor in white helped onto the brow; stretcher
  - 3:54-4:10 (234-250 s): Survivor on a stretcher carried through the crowd to an ambulance [faces]
  - 4:56-5:16 (296-316 s): Crowd of sailors and officers at the red cross, ambulance
  - 5:20-5:30 (320-330 s): Bow lettering U.S. NAVY HOSPITAL SHIP TRANQUILLITY, flag [name shot, best]
  - 5:32-5:56 (332-356 s): Survivors file down the gangway over a truck [good]
  - 6:00-6:10 (360-370 s): Men gathered at the big red cross on the hull
  - 6:12-6:36 (372-396 s): Men walk down the ladder from the deck
- `nara_79728` 428-NPC-14387: 14387 PROD: CINCPAC SUBJ: SURVIVORS REACH GUAM 386" | 1945-01-01 | 720x480 | 11:40 | https://catalog.archives.gov/id/79728 | rights: NARA useRestriction: {"status": "Undetermined"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - shows: REAL Aug 1945 NAVY FILM, CINCPAC (428-NPC-14387 'Survivors reach Guam'; the camera slates read 'SURVIVORS - INDIANAPOLIS', roll dated 8/9/45 or 8/10/45, location Guam): survivors - young sailors with sunburn and bandages, some on crutches - in wheelchairs and wheeled frames at an airfield on Guam, talking and smoking, an officer and a Navy nurse with them; they board a four-engine Navy transport (C-54/R5D, tail '50868') with a red-cross ambulance beside it; the plane taxis and takes off over the airfield
  - does NOT show: Not the sea or the ship; no dead. Survivors not named on film. Heavy white dust specks on the film (clean or keep small). 4:32-end = unrelated CINCPAC 'Project 11 / Lt Locke' newsreel (Naval Supply Depot radio branch, crane lifting aircraft parts, Quonset huts): NOT Indianapolis. 720x480 SD 4:3.
  - avoid: 0:00-0:14 slate 428 NPC 14387 + black; 0:16-0:22 and 2:24-2:27 hand-held subject slates; 1:58-2:02 and 3:04-3:10 dark; 3:28-3:44 washed-out; 4:32-end unrelated newsreel
  - 0:24-0:46 (24-46 s): Survivors crowded on wheeled frames, smiling, a man in a white coat [faces; dust specks]
  - 0:56-1:06 (56-66 s): Group of survivors in dungarees talking
  - 1:06-1:16 (66-76 s): Survivors at an ambulance, medical officer
  - 1:24-1:44 (84-104 s): Survivors in wheeled frames beside a plane
  - 2:00-2:20 (120-140 s): Survivor on crutches, officer and nurse [strong]
  - 2:20-2:27 (140-147 s): Navy ambulances under palm trees
  - 2:28-3:02 (148-182 s): Crowd at the transport plane's door, ambulance with red cross [best wide]
  - 3:12-3:25 (192-205 s): Close: transport plane nose with number 50868
  - 3:50-4:15 (230-255 s): Four-engine transport taxis and takes off across the airfield [the flight out]
  - 4:16-4:32 (256-272 s): Men at the plane's door, national insignia on the fuselage

### Film group D: Sister ships and the Pacific war 1944-45 (Portland, Chester; bombardments) - ILLUSTRATIVE unless stated (7)

- `nara_77256` 428-NPC-4888: BOMBARDMENT OF GUAM AND TINIAN: NAVAL ACTIVITY OF SAIPAN & TINLAN | 1944-07-29 | 720x480 | 8:42 | https://catalog.archives.gov/id/77256 | rights: NARA useRestriction: {"status": "Undetermined"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - **ILLUSTRATIVE:** ILLUSTRATIVE: Marianas bombardment July 1944 (Guam/Tinian) - battleships, cruisers and carriers of the US fleet; Indianapolis took part in the Marianas campaign but is NOT identified in any shot.
  - shows: REAL 1944 NAVY FILM (428-NPC-4888 'Bombardment of Guam and Tinian; naval activity off Saipan & Tinian', 29 Jul 1944): from a warship's deck - a line of battleships and cruisers off a hilly island, a smoke column rising from a hit ashore, a battleship broadside-on with the island behind, destroyers and LSTs, a fleet anchorage with a carrier and nested destroyers, a battleship's 5-inch gun firing at the flat island of Tinian, shell bursts and smoke on the shore
  - does NOT show: Not Indianapolis (no ship identified; several Colorado/New Mexico-class battleships). Distant, small ships; flat grey sky. 720x480 SD 4:3.
  - avoid: 0:00-0:07 NARA logo/title; 5:28-5:44 sky with lens flare; 7:40-7:48 rigging across frame; pale/overexposed skies
  - 0:20-0:28 (20-28 s): Two warships at sea, a cruiser's catapult in the foreground
  - 0:56-1:04 (56-64 s): Bombardment line off a hilly island, smoke ashore [good]
  - 1:08-1:12 (68-72 s): Battleship broadside, gun barrel in foreground
  - 1:16-1:24 (76-84 s): Smoke column rising from a hit ashore, ships below [good]
  - 1:28-1:44 (88-104 s): Battleship broadside with the island behind [best ship]
  - 1:44-2:04 (104-124 s): Battleship off the island under big clouds
  - 2:10-2:14 (130-134 s): Gun and superstructure close
  - 4:36-4:48 (276-288 s): Nested destroyers and a destroyer tender
  - 4:48-5:02 (288-302 s): Carrier and battleship at anchor
  - 5:56-6:20 (356-380 s): Flat island coast (Tinian) seen from the sea [Tinian establishing]
  - 6:20-6:32 (380-392 s): 5-inch gun fires at the shore, shell bursts [good]
  - 7:20-7:36 (440-456 s): Smoke clouds from hits on the island
- `nara_78107` 428-NPC-7508: BOMBARDMENT OF OKINAWA | 1945-04-01 | 720x480 | 9:42 | https://catalog.archives.gov/id/78107 | rights: NARA useRestriction: {"status": "Undetermined"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - **ILLUSTRATIVE:** ILLUSTRATIVE: Okinawa pre-invasion bombardment, late March 1945 (slate: 'Combat Photo Unit 10, 3/31/45, USS Nevada'). Indianapolis bombarded Okinawa in the same week and was hit by a kamikaze on 31 Mar 1945, but she is NOT identified here; the two-funnel cruiser at 3:08-3:48 is unidentified (do not call it Indianapolis).
  - shows: REAL 31 Mar 1945 NAVY FILM (428-NPC-7508 'Bombardment of Okinawa'), shot from USS Nevada: heavy shell bursts and black smoke rolling over the Okinawa shore and fields, a beach with a road, smoke along the coast; flak/aircraft specks in the sky; a two-funnel heavy cruiser with tripod mast firing toward the island, gun smoke
  - does NOT show: Burned-in timecode at the bottom of every frame (crop). Grey, low-contrast, soft. 3:36 white flash frame. 720x480 SD 4:3.
  - avoid: 0:00-0:11 slate (428 NPC 07508); 0:12-0:15 hand slate; burned timecode; 3:36 white frame; 3:44 blurred
  - 0:16-0:36 (16-36 s): Shell bursts and black smoke on the Okinawa shore [good]
  - 1:00-1:24 (60-84 s): Row of smoke columns from hits along the coast [best]
  - 1:40-1:52 (100-112 s): Beach and surf under the bombardment
  - 2:04-2:32 (124-152 s): Smoke drifting along the coast line
  - 3:08-3:28 (188-208 s): Unidentified heavy cruiser bow-on, smoke
  - 3:08-3:36 (188-216 s): Two-funnel cruiser firing toward the island [illustrative cruiser in action]
  - 3:40-3:54 (220-234 s): Cruiser broadside, island behind
- `nara_78469` 428-NPC-8383: PRELIMINARY ACTIVITY ABOARD BB & BOMBARDMENT OF IWO JIMA | 1945-02-09 | 720x480 | 11:17 | https://catalog.archives.gov/id/78469 | rights: NARA useRestriction: {"status": "Undetermined"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - **ILLUSTRATIVE:** SISTER-CLASS: filmed ABOARD USS CHESTER (CA-27), a Northampton-class heavy cruiser - the class Indianapolis' Portland class was developed from (near-identical profile). Label 'a heavy cruiser like Indianapolis', never Indianapolis.
  - shows: REAL 9-18 Feb 1945 NAVY COLOUR FILM (428-NPC-8383 'Preliminary activity aboard BB & bombardment of Iwo Jima'; hand slate at 1:36: 'USS Chester, CPU #10, 2-18-45'): a cruiser's 5-inch gun mount and the sea from her deck, shell bursts on Iwo Jima, Mount Suribachi, smoke over the island, a heavy cruiser's gun firing with a flash and smoke (3:04), battleships and cruisers in the bombardment line, 8-inch turret guns trained over the side, the view forward over a cruiser's bow and turrets (4:12)
  - does NOT show: Not Indianapolis (she was at Iwo Jima in the same days as Spruance's flagship, but not in this film). Pale, faded colour. Rest after 4:15 not reviewed in detail.
  - avoid: 0:00-0:23 slate (428 NPC 008383) + black/grey; 1:36 hand slate; 1:00-1:30 and 2:08-2:16 empty sky
  - 0:24-0:42 (24-42 s): Cruiser's 5-inch mount, blue sea alongside [colour]
  - 0:44-0:56 (44-56 s): Shell burst on Iwo Jima
  - 1:24-1:36 (84-96 s): Mount Suribachi with smoke [Iwo establishing]
  - 2:28-2:44 (148-164 s): Smoke and bursts along Iwo's shore, aircraft
  - 4:04-4:16 (244-256 s): Smoke clouds rising from the island
  - 3:04-3:08 (184-188 s): Cruiser gun FIRES, flash and smoke [best, short]
  - 3:08-3:28 (188-208 s): Battleship and cruisers in the bombardment line [good]
  - 3:52-4:10 (232-250 s): Gun barrels trained toward the smoking island
  - 4:12-4:15 (252-255 s): View over a cruiser's bow and forward turrets [sister-class deck]
- `nara_78623` 428-NPC-8823: Bombardment and invasion of Iwo Jima ; Iwo Jima ; Hospital ships off Iwo Jima ; General Scenes at Iwo Jima |  | 720x480 | 10:45 | https://catalog.archives.gov/id/78623 | rights: NARA useRestriction: {"status": "Unrestricted"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - **ILLUSTRATIVE:** ILLUSTRATIVE: Iwo Jima, Feb 1945, colour; the ship the officers stand on is NOT identified (Indianapolis was Spruance's flagship there, but nothing on film proves it - do not claim it).
  - shows: REAL Feb 1945 NAVY COLOUR FILM (428-NPC-8823 'Bombardment and invasion of Iwo Jima; hospital ships off Iwo Jima; general scenes'): Mount Suribachi from the sea with smoke of the bombardment, warships in line, landing craft, then a crowded ship's deck with a stretcher being passed, and a group of senior Navy and Marine officers in khakis talking on a warship's deck with the sea behind
  - does NOT show: Strong yellow-green cast, faded; 1:24-2:00 and 2:36-2:52 blank sky/grey. No ship named. Rest after 4:15 (hospital ships per title) not reviewed in detail.
  - avoid: 0:00-0:11 slate (428 NPC 008823) + black; colour cast; blank 1:24-2:00, 2:36-2:52
  - 0:12-0:26 (12-26 s): Mount Suribachi with smoke, seen from a ship's bow [colour]
  - 0:48-0:58 (48-58 s): Suribachi, smoke at its foot
  - 1:04-1:12 (64-72 s): Landing craft heading in under smoke
  - 2:56-3:12 (176-192 s): Deck of a transport with men and a stretcher
  - 3:16-4:12 (196-252 s): Senior officers in khakis confer on a warship's deck [unidentified ship]
- `nara_79102` 428-NPC-11665: AIR & SEA BOMBARDMENT OF OKINAWA | 1945-04-17 | 720x480 | 6:09 | https://catalog.archives.gov/id/79102 | rights: NARA useRestriction: {"status": "Undetermined"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - **ILLUSTRATIVE:** ILLUSTRATIVE: Okinawa bombardment, April 1945 - ships firing ashore; no ship identified, not Indianapolis (she left Okinawa damaged on 31 Mar 1945).
  - shows: REAL 17 Apr 1945 NAVY COLOUR FILM (428-NPC-11665 'Air & sea bombardment of Okinawa'): Ie Shima's peak seen from the sea, smoke over the island, aircraft formations overhead, shell bursts and smoke along the Okinawa shore and hills, burning coast, a distant warship silhouette on a dark sea
  - does NOT show: Faded colour, distant; no ship close. 720x480 SD 4:3. Rest after 4:15 not reviewed in detail.
  - avoid: 0:00-0:19 slate (428 NPC 011665) + black; 0:20-0:27 blank sky; 3:36-4:12 dark blue near-empty frames
  - 0:28-0:34 (28-34 s): Ie Shima peak across the water
  - 0:36-0:40 (36-40 s): Smoke rising from the island
  - 0:40-0:58 (40-58 s): Aircraft formations over the fleet
  - 1:04-1:24 (64-84 s): Bursts and smoke along the shore [good colour]
  - 2:24-2:40 (144-160 s): Hits on the hillside, smoke drifting
  - 3:04-3:34 (184-214 s): Bursts and dust along the shore at low angle [best]
- `nara_79804` 428-NPC-14592: SURRENDER OF TRUK ATOLL BY JAPS - CEREMONY ABOARD USS PORTLAND | 1945-09-02 | 720x480 | 3:41 | https://catalog.archives.gov/id/79804 | rights: NARA useRestriction: {"status": "Undetermined"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - **ILLUSTRATIVE:** SISTER SHIP: aboard USS PORTLAND (CA-33), 2 Sep 1945 - not Indianapolis. Good for 'what her deck looked like' and for Japanese officers signing (generic surrender, ILLUSTRATIVE for the war's end).
  - shows: REAL 2 Sep 1945 NAVY FILM, black and white, sharp (428-NPC-14592 'Surrender of Truk Atoll - ceremony aboard USS Portland'): Japanese officers come up Portland's accommodation ladder and are saluted aboard, a Japanese officer with a briefcase walks across the deck past the catapult/aircraft crane, Marines and sailors in ranks under the 8-inch turret, Japanese Army and Navy officers sign at a felt-covered table, a US vice admiral (Murray) signs, US officers read the document, the Japanese party leaves down the side into a launch, the launch heads back toward Truk's islands
  - does NOT show: Not Indianapolis. White dust specks. 720x480 SD 4:3.
  - avoid: 0:00-0:07 NARA logo/title; 3:26-end grey and film leader
  - 0:08-0:30 (8-30 s): Japanese officers saluted aboard at the rail, sea behind [sharp]
  - 0:30-0:36 (30-36 s): Japanese officer with briefcase crosses the deck
  - 0:40-0:54 (40-54 s): Accommodation ladder under the aircraft crane, men climb [Portland's deck detail]
  - 0:56-1:12 (56-72 s): Marines and sailors in ranks under the turret [good]
  - 1:16-1:38 (76-98 s): Japanese Army officer signs at the table [strong]
  - 1:40-1:44 (100-104 s): Japanese Navy officer signs, close
  - 1:44-2:00 (104-120 s): US vice admiral signs
  - 2:00-2:06 (120-126 s): Japanese officers stand watching, close faces [strong]
  - 2:08-2:22 (128-142 s): US officers read the document, flag behind
  - 2:24-2:50 (144-170 s): Japanese party goes down the side past sailors
  - 2:52-3:10 (172-190 s): Launch with the Japanese party heads away on the sea
  - 3:12-3:26 (192-206 s): Launch toward Truk's islands, gun mount in the foreground [good]
- `nara_79810` 428-NPC-14606: SURRENDER CEREMONY OF TRUK ATOLL BY JAPS ABOARD USS PORTLAND | 1945-09-02 | 720x480 | 9:19 | https://catalog.archives.gov/id/79810 | rights: NARA useRestriction: {"status": "Undetermined"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - **ILLUSTRATIVE:** SISTER SHIP: USS PORTLAND (CA-33), Indianapolis' sister, Truk surrender, 2 Sep 1945 (Indianapolis was already lost). Use as 'a Portland-class cruiser' / her sister, never as Indianapolis.
  - shows: REAL 2 Sep 1945 NAVY COLOUR FILM (428-NPC-14606 'Surrender ceremony of Truk Atoll by Japs aboard USS Portland'): high-angle view of Portland's quarterdeck packed with sailors in whites, officers at the signing table with the US flag draped, the Japanese delegation signing; crew massed on deck by a whaleboat and the superstructure; a destroyer (hull 478) comes alongside at speed and transfers the Japanese party; a destroyer bow-on in a heavy wake; distant islands (Truk) and ships
  - does NOT show: Not Indianapolis. High, static angles; colour faded and blue-shifted. 7:30-8:30 pale yellow, washed-out shots of an island and smoke (probably a different reel - Iwo Jima-like peak at 8:04: unverified). 9:00 a Kodak colour-test girl frame. 720x480 SD 4:3.
  - avoid: 0:00-0:19 slate (428 NPC 014606) + black; 2:00 and 2:48 flash frames; 3:32-3:39 overexposed; 7:30-9:00 faded/washed out; 9:00 Kodak test frame; 9:04-end END OF RECORDING
  - 0:20-0:32 (20-32 s): Portland's deck: officers at the surrender table, flag, crew in whites [colour]
  - 1:52-2:10 (112-130 s): Signing at the table, high angle
  - 3:04-3:16 (184-196 s): Close on the table with the US flag
  - 4:28-4:50 (268-290 s): Massed crew in whites on Portland's deck, whaleboat and superstructure [best crowd]
  - 4:50-5:10 (290-310 s): Crew in whites on deck with the sea behind
  - 5:12-5:30 (312-330 s): Crew and flag around the table
  - 5:40-5:56 (340-356 s): Destroyer 478 approaches at speed [good]
  - 5:56-6:16 (356-376 s): Destroyer alongside, men on her deck, hull number 478
  - 6:24-6:36 (384-396 s): Destroyer bow-on in heavy wake, crowded deck [good]
  - 6:36-6:52 (396-412 s): Islands of Truk on the horizon, blue sea

### Film group E: Survivors remember (official Navy / NHHC / USMC video 2015-2026) (7)

- `dvids_vid_1010719` Harold Bray: The Last Survivor from the USS Indianapolis (CA 35) | 06.12.2026 | 1920x1080 | 3:16 | https://www.dvidshub.net/video/1010719 | rights: DVIDS page licence line: "PUBLIC DOMAIN". Page: "This work, Harold Bray: The Last Survivor from the USS Indianapolis (CA 35), by Rachel Rakoff, identified by DVIDS, must comply with the res"
  - shows: NHHC video 'Harold Bray: The Last Survivor from the USS Indianapolis (CA 35)' (June 2026, 3:16, page licence PUBLIC DOMAIN). Contents in order: the Indianapolis memorial name wall, the NHHC exhibit panel 'ONLY 317 SURVIVED!', the ship's bell 'U.S.S. INDIANAPOLIS 1932' (NHHC museum), archive stills of the ship, Little Boy crate work at Tinian, text cards (battle stars, 'After midnight on July 29, 1945 a Japanese submarine, I-58 ... fired six torpedoes', '1,195 men'), Bray in 2019 (courtesy Sara Vladic) and in 2018 at Benicia Public Library talking, Bray's Navy boot-camp portrait (age 18) and as an old man, NARA raft film (same as nara_79345), PV-1 Ventura film, Lt Adrian Marks portrait, PBY painting, USS Cecil J. Doyle photo, survivors on Guam photo, Bray's police portrait (Benicia), the bronze Bray statue in Benicia, family photos, survivors in 2005 with SECNAV England, NHHC and Navy 250 logos
  - does NOT show: RIGHTS INSIDE AN OFFICIAL VIDEO: segments labelled 'Courtesy of Sara Vladic' / 'USS Indianapolis: The Legacy' (2019 Bray interview 1:04-1:07; burning-ship and sinking CGI/painting 0:48-1:03; colour PV-1 at 1:44; rescue painting 2:12-2:19) are third-party copyrighted material licensed to NHHC, NOT public domain - do not use. Bray's boot-camp and police portraits and family photos are family photos shown by courtesy: use only as they appear in the NHHC video and credit NHHC, or ask. Burned-in captions on most shots.
  - avoid: All 'Courtesy of Sara Vladic' segments (0:48-1:03, 1:04-1:07, 1:44-1:47, 2:12-2:19); text cards; end logos 3:04-end
  - 0:00-0:03 (0-3 s): Memorial wall of names, shallow focus [NHHC footage]
  - 0:04-0:11 (4-11 s): NHHC exhibit panel 'ONLY 317 SURVIVED!' [burned caption]
  - 0:12-0:15 (12-15 s): Ship's bell 'U.S.S. INDIANAPOLIS 1932' [best NHHC shot; burned caption]
  - 1:08-1:11 (68-71 s): Harold Bray, 18, in Navy whites (boot-camp portrait) [family photo via NHHC; check]
  - 1:12-1:15 (72-75 s): Harold Bray as an old man in suit, smiling [family photo via NHHC]
  - 1:24-1:30 (84-90 s): Bray at Benicia Public Library 2018 talking [check source label]
  - 4:04-4:10 (244-250 s): Bronze statue of Bray in Benicia (Benicia Community Foundation) [public statue; sculptor copyright - incidental use only]
  - 4:24-4:28 (264-268 s): Survivors in 2005 with SECNAV Gordon England: Jacob, Buckett, Bray, Jarvis, James [Navy photo]
- `dvids_vid_420942` All Hands Update: USS Indianapolis Survivors Reunite | 08.25.2015 | 1920x1080 | 0:59 | https://www.dvidshub.net/video/420942 | rights: DVIDS page licence line: "PUBLIC DOMAIN". Page: "This work, All Hands Update: USS Indianapolis Survivors Reunite, by Kevin Dawson, identified by DVIDS, must comply with the restrictions sho"
  - shows: Navy All Hands Update (DMA, Aug 2015): 70th survivors' reunion in Indianapolis - sailors in dress whites present roses to elderly survivors in wheelchairs in a hotel ballroom; a survivor in a USS Indianapolis cap gestures while speaking; a second survivor interviewed
  - does NOT show: Anchor on a studio set with lower-third (0:00-0:15, 0:50-end). 0:24-0:31 archive stills (ship, Japanese officer at a periscope) shown on a background - take originals instead. 0:38-0:46 a PAINTING of the ship burning at night: artist/rights not stated - do NOT use. 1080p.
  - avoid: 0:00-0:15 and 0:50-end anchor/studio + graphics; 0:24-0:31 re-shot stills; 0:38-0:46 painting (rights unknown)
  - 0:16-0:24 (16-24 s): Sailors in whites give roses to survivors at the 2015 reunion [best]
  - 0:32-0:38 (32-38 s): Survivor in a USS Indianapolis cap speaks, raises his hand [interview]
  - 0:48-0:50 (48-50 s): Second survivor, interview framing [short]
- `dvids_vid_420971` Survivors of the Sinking of the USS Indianapolis | 08.25.2015 | 1920x1080 | 5:23 | https://www.dvidshub.net/video/420971 | rights: DVIDS page licence line: "PUBLIC DOMAIN". Page: "This work, Survivors of the Sinking of the USS Indianapolis, by PO1 Jeremy Starr, identified by DVIDS, must comply with the restrictions sho"
  - shows: Navy DMA feature 'Survivors of the Sinking of the USS Indianapolis' (Aug 2015, 5:23): 2015 interviews with survivors in reunion caps (lower-thirds name e.g. Fire Controlman Cleatus Lebow, Corporal Edgar Harrell, a Captain/Lt (name on lower third)); survivors' wartime portraits and a named plaque 'CLEATUS A. LEBOW US NAVY USS INDIANAPOLIS (CA-35) 1943-1945'; the ship's bell 1932; the NHHC '317 SURVIVED' panel; reunion rose ceremony; a SURVIVOR cap; a kapok life jacket; a raft; the memorial wall with a survivor looking at the names (5:04)
  - does NOT show: Mixed sources: SHARK re-enactment footage (2:48-3:48, sharks, fins, men in the water - stock or third-party, do NOT use), sinking/rescue PAINTINGS (0:56-1:03, 1:40-1:47, 1:56-2:03, 4:04-4:23, 4:32-4:35, 5:00-5:03 - artists not credited, do NOT use), 1:04-1:07 a photo of men lying on a deck (could be casualties - do NOT use), re-shot archive stills. Title cards 0:00-0:15 white.
  - avoid: 0:00-0:19 title cards; all paintings; 1:04-1:07 photo of men lying on deck; 2:48-3:48 shark/swimmer re-enactment; 5:08-end black/text
  - 0:20-0:23 (20-23 s): Survivor in USS Indianapolis cap (lower third) [official interview]
  - 0:24-0:31 (24-31 s): Signed wartime portrait of a young sailor [family photo shown by Navy]
  - 0:32-0:35 (32-35 s): Survivor in navy polo, interview
  - 0:36-0:39 (36-39 s): Named plaque: CLEATUS A. LEBOW, USS INDIANAPOLIS (CA-35) 1943-1945 [detail]
  - 0:40-0:47 (40-47 s): Survivor Lebow interview (lower third)
  - 0:48-0:51 (48-51 s): Survivor Edgar Harrell interview (lower third)
  - 0:52-0:55 (52-55 s): Ship's bell U.S.S. INDIANAPOLIS 1932 [good]
  - 3:36-3:48 (216-228 s): Reunion: sailors give roses to survivors
  - 3:56-4:00 (236-240 s): SURVIVOR cap close-up
  - 4:12-4:15 (252-255 s): Kapok life jacket close-up
  - 5:48-5:51 (348-351 s): Kapok raft/float detail
  - 5:04-5:12 (304-312 s): Memorial wall; survivor in T-shirt reads the names [strong; text overlay at end]
- `dvids_vid_618346` Sgt. Edgar Harrell /  USS Indianapolis Survivor | 08.10.2018 | 1920x1080 | 10:49 | https://www.dvidshub.net/video/618346 | rights: DVIDS page licence line: "PUBLIC DOMAIN". Page: "This work, Sgt. Edgar Harrell /  USS Indianapolis Survivor, by Sgt Jamie Arzola, identified by DVIDS, must comply with the restrictions show"
  - shows: USMC video 'Sgt. Edgar Harrell / USS Indianapolis Survivor' (Aug 2018, 10:49): a Marine Corps ceremony in a church hall in Kentucky honouring Marine survivor Edgar Harrell (aged 93): a Marine officer in khakis speaks to the audience, Harrell's family and young Marines watch, the officer pins an insignia/medal on Harrell's lapel and hands him a red certificate folder, applause
  - does NOT show: A 2018 ceremony, not 1945; handheld, mixed indoor light. Reviewed on the first 4 min overview (rest = same ceremony).
  - avoid: Handheld pans and blurred transitions (2:04, 3:04)
  - 0:08-0:20 (8-20 s): Marine officer addresses the hall, Harrell and family seated
  - 3:12-3:20 (192-200 s): Harrell in suit with Marine Corps emblem, close [face]
  - 3:32-3:56 (212-236 s): Officer pins an emblem on Harrell's lapel, close [best]
  - 3:56-4:10 (236-250 s): Officer hands Harrell a red certificate folder
- `dvids_vid_629970` USS Indianapolis: Jim Jarvis | 09.29.2018 | 1920x1080 | 3:29 | https://www.dvidshub.net/video/629970 | rights: DVIDS page licence line: "PUBLIC DOMAIN". Page: "This work, USS Indianapolis: Jim Jarvis, by Anthony McKinney, identified by DVIDS, must comply with the restrictions shown on https://www.dv"
  - shows: Navy video 'USS Indianapolis: Jim Jarvis' (Sep 2018, 3:29): survivor James K. Jarvis interviewed on his porch, holding a ship model; author Sara Vladic interviewed; re-enactment footage of men swimming in the ocean, underwater swimmers, sharks, flares, rafts; Jarvis with his daughter Sue; his medals case and nameplate 'AM2C James K. Jarvis ... USS Indianapolis CA-35 survivor'; his wartime portrait
  - does NOT show: End credit reads 'Special Thanks Sara Vladic, Films by Serendipity': the re-enactments, paintings, colour archive and probably the interviews come from the copyrighted documentary 'USS Indianapolis: The Legacy' - RIGHTS DOUBT, treat the whole video as NOT usable unless the owner clears it. Contains SHARK re-enactment imagery.
  - avoid: Whole video (third-party documentary material)
  - **no usable window** (see does NOT show)
- `dvids_vid_719008` Navy All Hands: The Sinking of the USS Indianapolis | 10.31.2019 | 1920x1080 | 1:59 | https://www.dvidshub.net/video/719008 | rights: DVIDS page licence line: "PUBLIC DOMAIN". Page: "This work, Navy All Hands: The Sinking of the USS Indianapolis, by Kevin Dawson, identified by DVIDS, must comply with the restrictions show"
  - shows: Navy All Hands 'The Sinking of the USS Indianapolis' (Oct 2019, 1:59): memorial wall, a stylised painting of the ship, the Japanese officer at a periscope photo, 2015 survivor interviews (survivor in a USS Indianapolis cap; another survivor in a striped shirt), sinking paintings, NARA rescue-film inserts (a burst on the sea), NHHC 'ONLY 317 SURVIVED' panel, sailors giving roses to survivors at the 2015 reunion, a young sailor's portrait, a 'SURVIVOR' cap, a kapok life jacket, pen drawings of men floating in life jackets (All Hands animation)
  - does NOT show: Paintings at 0:08, 0:28-0:39, 0:48-0:55 are of unknown authorship (several are from Sara Vladic's 'The Legacy') - do NOT use. Interviews are 2015 Navy DMA material (official). 1080p with burned 'ah' bug at the end.
  - avoid: Paintings (0:08-0:11, 0:28-0:39, 0:48-0:55); 0:12-0:19 re-shot stills; 1:52-end logo
  - 0:00-0:03 (0-3 s): Memorial name wall
  - 0:20-0:27 (20-27 s): Survivor in USS Indianapolis cap interview [official 2015 interview]
  - 1:00-1:06 (60-66 s): NHHC museum light effect / exhibit [abstract]
  - 1:08-1:12 (68-72 s): Elderly survivor, interview close-up
  - 1:12-1:19 (72-79 s): Sailors give roses to survivors at the reunion [good]
  - 1:28-1:32 (88-92 s): Back of a blue SURVIVOR cap [nice detail]
  - 1:32-1:40 (92-100 s): Survivor speaks
  - 1:40-1:44 (100-104 s): Kapok life jacket close-up (museum) [detail]
  - 1:44-1:56 (104-116 s): Pen drawings: man floating in a life jacket, crowd of heads in the water [All Hands graphic - credit Navy; check]
- `dvids_vid_760435` USS Indianapolis Reunion Video | 07.20.2020 | 1280x720 | 13:07 | https://www.dvidshub.net/video/760435 | rights: DVIDS page licence line: "PUBLIC DOMAIN". Page: "This work, USS Indianapolis Reunion Video, by PO1 Christopher Henry, identified by DVIDS, must comply with the restrictions shown on https:/"
  - shows: NHHC 'USS Indianapolis Reunion Video' (Jul 2020, 13:07): talking head of NHHC Director RADM (ret.) Samuel J. Cox in his office (Golden Gate painting behind) recounting the ship's service, sinking and the court-martial, cut with NHHC archive stills (crew group photo, a ship painting, Marines detachment with officer, the ship under an aircraft formation)
  - does NOT show: Mostly one static talking-head shot; stills shown small on black - take the originals instead (80-G-287122 group photo etc. are in the photo list). The ship painting at 2:32 is of unknown authorship. Reviewed on the 4 s overview of the first 4:15 only; the rest is the same set-up.
  - avoid: Stills on black (take originals); painting at 2:32
  - 0:00-0:08 (0-8 s): RADM Sam Cox (NHHC Director) speaking [only if Cox is quoted]

### Film group F: USS Indianapolis (LCS 17) and memorial ceremonies 2019-2022 (4)

- `dvids_vid_717176` USS Indianapolis (LCS 17) commissioning preview | 10.24.2019 | 1920x1080 | 1:03 | https://www.dvidshub.net/video/717176 | rights: DVIDS page licence line: "PUBLIC DOMAIN". Page: "Asset contains copyrighted materialPortions of the asset are subject to restrictions under U.S. copyright law and are not licensed for distr"
  - shows: Navy promo 'USS Indianapolis (LCS 17) commissioning preview' (Oct 2019): Freedom-class LCS 17 at speed from the air, wake, bow cutting water, sunset run; a newspaper headline 'U.S. CRUISER SUNK - Cruiser Indianapolis Lost Off Okinawa; 1,196 Casualties'; stylised archive images; ship's crest 'LEGACY OF WAR'; title card 'USS INDIANAPOLIS (LCS 17) COMMISSIONING October 26, 2019 Burns Harbor, Indiana'
  - does NOT show: LCS 17 is the 2019 ship, not CA-35. The newspaper clipping is a 1945 newspaper (publisher copyright unclear: don't use). Heavily graded promo with motion graphics.
  - avoid: 0:16-0:35 newspaper and stylised archive graphics; 0:48-end title card and logos
  - 0:00-0:15 (0-15 s): LCS 17 at speed from the air, bow wave [modern; 1080p]
  - 0:36-0:47 (36-47 s): LCS 17 underway, sunset run
- `dvids_vid_760743` USS INDIANAPOLIS (LCS 17) Crew Members Discuss Service on an LCS, Namesake | 07.23.2020 | 1920x1080 | 3:28 | https://www.dvidshub.net/video/760743 | rights: DVIDS page licence line: "PUBLIC DOMAIN". Page: "This work, USS INDIANAPOLIS (LCS 17) Crew Members Discuss Service on an LCS, Namesake, by CPO David Holmes, identified by DVIDS, must comply"
  - shows: Navy video 'USS INDIANAPOLIS (LCS 17) Crew Members Discuss Service on an LCS, Namesake' (Jul 2020, 3:28): LCS 17 at speed (0:00-0:07), then 2020 crew interviews (named lower thirds) in front of a 'USS INDIANAPOLIS (LCS 17) LEGACY OF WAR' banner, the ship's plaque wall and the pier at Mayport; CO Cmdr Colin Kane speaks
  - does NOT show: OFF-LIMITS INSIDE: 2:56-3:03 underwater WRECK footage of CA-35 (2017 R/V Petrel / Paul Allen) - never use. 3:04-3:11 re-shot archive stills; 3:12 1945 newspaper; graphics at the end. Interviews are today's LCS crew, not the 1945 crew.
  - avoid: 2:56-3:03 Petrel wreck footage (OFF-LIMITS); 3:04-end archive graphics/newspaper/crest
  - 0:00-0:07 (0-7 s): LCS 17 underway at speed, bow wave [modern]
  - 0:40-0:52 (40-52 s): Sailor in front of the INDIANAPOLIS (LCS 17) LEGACY banner [only as 'today's Navy remembers']
  - 1:08-1:20 (68-80 s): Chief by the ship's plaque wall USS INDIANAPOLIS LCS 17
- `dvids_vid_761118` USS INDIANAPOLIS (LCS 17) HONORS USS INDIANAPOLIS (CA 35) | 07.20.2020 | 1920x1080 | 11:40 | https://www.dvidshub.net/video/761118 | rights: DVIDS page licence line: "PUBLIC DOMAIN". Page: "This work, USS INDIANAPOLIS (LCS 17) HONORS USS INDIANAPOLIS (CA 35), by CPO David Holmes, identified by DVIDS, must comply with the restric"
  - shows: Navy video 'USS INDIANAPOLIS (LCS 17) HONORS USS INDIANAPOLIS (CA 35)' (20 Jul 2020, 11:40, 1080p): 75th-anniversary ceremony at sea on LCS 17's flight deck - crew in dress whites (masks, 2020) in ranks along the rail, colour guard with the US, Navy and Indianapolis flags marches across the deck, officers at a lectern, grey sea and overcast sky behind; title overlay 'USS INDIANAPOLIS (LCS 17) HONORS USS INDIANAPOLIS (CA 35)' at 0:00-0:03
  - does NOT show: Today's crew; COVID masks. Reviewed on the first 4:15 only (rest = speeches, the reading of names and the wreath per the DVIDS story - check before use).
  - avoid: 0:00-0:03 title overlay; long speeches after 3:36
  - 0:04-0:14 (4-14 s): Officers salute, crew and flags on the flight deck
  - 0:16-0:50 (16-50 s): Crew in dress whites in ranks along the rail, sea behind [static]
  - 0:52-1:10 (52-70 s): Crew and colour guard in front of the hangar
  - 1:12-1:36 (72-96 s): Colour guard marches with US, Navy and Indianapolis flags [best]
  - 1:36-3:20 (96-200 s): Colour guard presents the colours, wind in the flags
- `dvids_vid_847303` #USSIndianapolis #CA35 | 05.20.2022 | 1280x720 | 1:00 | https://www.dvidshub.net/video/847303 | rights: DVIDS page licence line: "PUBLIC DOMAIN". Page: "This work, #USSIndianapolis #CA35, by Quentin Melson, identified by DVIDS, must comply with the restrictions shown on https://www.dvidshub.n"
  - shows: Navy Personnel Command social video '#USSIndianapolis #CA35' (May 2022, 1:00): text cards over darkened imagery - 'July 30, 1945 USS Indianapolis was struck by 2 Japanese torpedoes', 'The ship sank in 15 minutes', 'Of the 1,195 aboard ... 316 survived', '13 sailors once listed as unaccounted for have had their status updated to buried at sea as of May 27, 2022', the 13 names, a quote from the USS Indianapolis Burial at Sea project
  - does NOT show: Text over paintings and stills of unknown origin - NOT usable as picture. Useful only as a FACT SOURCE (13 status updates, 27 May 2022, names list).
  - avoid: Whole video as picture (paintings under the text)
  - **no usable window** (see does NOT show)

### Film group G: Submarines and torpedoes (ILLUSTRATIVE: I-400, US subs, torpedo tests) (5)

- `ia_NPC_15446` Japanese Submarines At Kure Harbor (archive.org NPC-15446) |  | 1280x720 | 8:49 | https://archive.org/details/NPC-15446 | rights: archive.org licenseurl: http://creativecommons.org/publicdomain/mark/1.0/ (Public Domain Mark); creator: United States. Navy; copy of NARA 80021 (useRestriction status: Undetermined); US Navy / US gov film
  - **ILLUSTRATIVE:** ILLUSTRATIVE for I-58: surrendered Japanese submarines at Kure, autumn 1945 (I-402 and smaller boats). I-58 surrendered at Sasebo and is NOT identified here.
  - shows: REAL late-1945 NAVY FILM (NPC #15446 'Japanese submarines at Kure Harbor'; NARA 80021 'GV Japanese submarines in Kure Harbor, pans, conning tower with mountains behind, large sub with plane catapult...'): Japanese submarines moored in Kure harbour under bare hills, the giant I-402 with hull number '1402' on the conning tower and the camouflaged aircraft hangar, conning towers close, smaller boats nested together, a midget sub
  - does NOT show: Not I-58. Contrasty, soft (SD upscaled), white flash frames.
  - avoid: 0:00-0:03, 1:16, 2:20, 3:32 white flash frames
  - 0:04-0:20 (4-20 s): Japanese submarines moored under the hills of Kure
  - 0:20-0:36 (20-36 s): Nested submarines at the quay
  - 1:16-1:32 (76-92 s): Large submarine with gun and hangar, close
  - 1:36-1:40 (96-100 s): Conning tower with '1402' (I-402) [strong]
  - 1:44-1:52 (104-112 s): Camouflaged hangar of a big submarine
  - 2:16-2:32 (136-152 s): Two conning towers side by side [good 'enemy sub' shape]
  - 2:40-3:00 (160-180 s): Boats nested, bows, conning towers [good]
  - 3:00-3:16 (180-196 s): Low submarine hulls on still water
- `ia_NPC_15514` 1945 U.S. Submarine Film (archive.org NPC-15514) | 1945 | 1280x720 | 7:47 | https://archive.org/details/NPC-15514 | rights: archive.org licenseurl: http://creativecommons.org/publicdomain/mark/1.0/ (Public Domain Mark); creator: United States. Navy; copy of NARA 80058 (useRestriction status: Undetermined); US Navy / US gov film
  - **ILLUSTRATIVE:** ILLUSTRATIVE: a US fleet submarine in 1945 colour - surfacing, periscope, running on the surface. Not I-58 (use for 'a submarine surfaces in the dark sea' only generically, never captioned Japanese).
  - shows: REAL 1945 NAVY COLOUR FILM (NPC #15514 '1945 U.S. submarine film'; NARA 80058: 'American submarine underway; periscope; submarine surfacing; conning tower with small Japanese flags designating kills; mooring lines; bow cutting through water. QUALITY: fair to poor, shaky'): a submarine running fast on a deep-blue sea, a PERISCOPE trailing a feather of spray across an empty ocean (0:28-0:44), the boat surfacing in a rush of water, the conning tower with lookouts and kill flags, docking alongside a tender, crew on deck, the boat at sea bow-on
  - does NOT show: US submarine, not I-58. Faded/shaky in places (1:20-2:12).
  - avoid: 1:20-2:12 faded/shaky; 2:44 blur
  - 0:00-0:14 (0-14 s): Submarine running fast on the surface, wake [good]
  - 0:28-0:46 (28-46 s): PERISCOPE feather crossing an empty blue sea [KEY 'hunter' image]
  - 0:48-1:02 (48-62 s): Submarine surfaces, water pouring off [strong]
  - 1:04-1:20 (64-80 s): Conning tower with lookouts and deck gun
  - 3:20-3:36 (200-216 s): Submarine low on the horizon at sea
  - 3:32-3:56 (212-236 s): Submarine comes bow-on toward camera
  - 3:56-4:16 (236-256 s): Submarine on deep-blue sea under clouds [good colour]
- `ia_NPC_2649` WW2 USN Submarine; PBY; SBD Dauntless (archive.org NPC-2649) |  | 1280x720 | 2:08 | https://archive.org/details/NPC-2649 | rights: archive.org licenseurl: http://creativecommons.org/publicdomain/mark/1.0/ (Public Domain Mark); creator: United States. Navy; copy of NARA 76499 (useRestriction status: Undetermined); US Navy / US gov film
  - **ILLUSTRATIVE:** ILLUSTRATIVE: a US fleet submarine running on the surface (outtakes from the 1944 Navy film 'Distinguished Service', MN-3690) - a US boat, NOT I-58; use for 'a submarine on the surface at night/at sea' only with care.
  - shows: REAL 1944 NAVY FILM (NPC #2649; NARA 76499 'Out takes and supplements from Distinguished Service (MN-3690)'): the view from a submarine's bridge forward over the deck gun and bow as she runs fast through the swell, bow wave breaking over the deck, then submerging; a fleet anchorage with a PBY taking off in the foreground; escort carriers and submarines putting out to sea; SBD Dauntless dive bombers in formation
  - does NOT show: Not Japanese. Burned-in RTC timecode on every frame (crop). SD upscaled.
  - avoid: Burned timecode
  - 0:00-0:50 (0-50 s): From the bridge: the sub's bow and deck gun cutting through the swell [strong 'hunter' image]
  - 0:56-1:04 (56-64 s): Bridge rail, the boat starts to dive
  - 1:08-1:12 (68-72 s): Escort carrier at sea
  - 1:12-1:20 (72-80 s): PBY takes off past the anchored fleet [PBY]
  - 1:20-1:36 (80-96 s): Carriers and submarines putting out to sea
  - 1:40-2:04 (100-124 s): SBD Dauntlesses in formation
- `nara_79867` 428-NPC-14788: SURRENDER OF Japanese SUB 1-400 | 1945-08-29 | 720x480 | 8:57 | https://catalog.archives.gov/id/79867 | rights: NARA useRestriction: {"status": "Undetermined"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - **ILLUSTRATIVE:** ILLUSTRATIVE for I-58: this is the giant submarine-carrier I-400 (and US ships) at her surrender, 29 Aug 1945 - a Japanese submarine, NOT I-58 (I-58 was a smaller B3/C-type boat).
  - shows: REAL Aug 1945 NAVY COLOUR FILM (428-NPC-14788 'Surrender of Japanese sub I-400'): the huge I-400 under way, silhouetted against a bright sea, Japanese flag at the conning tower; a US destroyer escort standing by; a US boarding party goes across; men on the submarine's deck and bridge; the US flag goes up over the Japanese flag; the Japanese crew massed on the after deck; sailors at a US ship's rail watching; a US sub tender/fleet in Sagami Bay
  - does NOT show: Not I-58. Mostly backlit silhouettes; faded blue colour. 720x480 SD 4:3.
  - avoid: 0:00-0:19 slate (428 NPC 014788) + black; 3:24-3:32 near-black; 4:44-4:56 out-of-focus close-ups; overexposed flag 4:56-5:06
  - 0:24-0:48 (24-48 s): Long submarine hull with conning tower against a bright sea [silhouette; good 'enemy sub' image]
  - 0:52-1:04 (52-64 s): Conning tower with Japanese flag, close [strong]
  - 1:24-1:38 (84-98 s): US destroyer escort beside the sub
  - 1:44-2:04 (104-124 s): Sub's conning tower with the Japanese flag, men on deck [best]
  - 2:28-2:40 (148-160 s): Sub at speed, crew on deck
  - 3:16-3:24 (196-204 s): Silhouettes of men on the conning tower
  - 3:52-4:00 (232-240 s): Submarine low on the water against the light [eerie]
  - 4:16-4:28 (256-268 s): Sub at anchor, islands behind
  - 5:08-5:28 (308-328 s): Sub under way, wake, from the escort's bow [good]
  - 5:28-5:44 (328-344 s): Conning tower broadside, crew aboard
  - 6:00-6:16 (360-376 s): US and Japanese flags on the conning tower [the hand-over]
  - 7:08-7:40 (428-460 s): Japanese crew massed on the deck
  - 8:24-8:32 (504-512 s): US flag at the masthead
- `nara_80214` 428-NPC-15887: SUBMARINE TORPEDO HITS TEST OF EXPLODER MECHANISM: FIRING SUB USS MENHADEN |  | 720x480 | 10:07 | https://catalog.archives.gov/id/80214 | rights: NARA useRestriction: {"status": "Undetermined"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - **ILLUSTRATIVE:** ILLUSTRATIVE: US Navy torpedo exploder tests, Dec 1945 (firing submarine USS Menhaden, target ex-LST 43, off Pearl Harbor) - torpedoes exploding under a target hulk seen from the air. Not I-58's torpedoes and not Indianapolis.
  - shows: REAL 11 Dec 1945 NAVY TEST FILM (428-NPC-15887 'Submarine torpedo hits - test of exploder mechanism Mk 10 Mod 3', Commander Submarine Training Command, Pacific Fleet): title cards ('Tests of exploder mechanism Mk 10 Mod 3', 'Firing submarine USS Menhaden', 'Torpedo 1 ... set depth 30 ft, target draft 7 ft'), then aerial views of torpedo detonations against the hulk - huge white water columns rising from the sea, spray collapsing, the target hulk shattered and settling, finally only a stub and a ring of foam on the sea
  - does NOT show: Not a Japanese torpedo and not a cruiser. The target is a small hulk. Title cards between each shot.
  - avoid: 0:00-0:07 NARA logo/title; 0:08-0:55, 1:20-1:35, 2:16-2:27 title cards (text)
  - 0:56-1:06 (56-66 s): Torpedo detonation: white water column at the target
  - 1:40-1:48 (100-108 s): Target hulk on the sea before the hit
  - 1:44-2:04 (104-124 s): TALL water column from a torpedo hit, collapsing [best explosion]
  - 2:04-2:14 (124-134 s): Spray falls on the broken hulk
  - 2:28-2:50 (148-170 s): Torpedo 4: burst and huge column of white water [strong]
  - 3:10-3:50 (190-230 s): Hulk settles; only debris and a foam ring remain [aftermath; 'gone in minutes']

### Film group H: Tinian, B-29s, Enola Gay (1945) (3)

- `ia_InsideEnolaGay` Inside The Enola Gay (archive.org InsideEnolaGay) |  | 1280x720 | 2:37 | https://archive.org/details/InsideEnolaGay | rights: archive.org licenseurl: http://creativecommons.org/publicdomain/mark/1.0/ (Public Domain Mark); creator: United States. Department of Energy; copy of NARA 88425 (useRestriction status: Undetermined); US Navy / US gov film
  - shows: REAL Aug 1945 Manhattan Project film (NARA 88425, RG 434 Dept of Energy, 'E-6 10 sec (Inside the Enola Gay)', b&w version made by the uploader from a faded colour print): night on Tinian - men under the nose with the name ENOLA GAY, the crew posing before take-off, a propeller silhouetted at dawn, a crewman at the cockpit window, the B-29 taxiing and in flight, an island seen from the air, B-29s in formation, inside the nose: the bombardier at the Norden bombsight, the navigator, the bomb-bay, an instrument dial; a B-29 banking away; then the MUSHROOM CLOUDS seen from the air
  - does NOT show: An edited compilation: the plane in each air-to-air shot is not proven to be Enola Gay (other 509th B-29s). The two mushroom clouds at 2:16-2:35 - check which is Hiroshima and which is Nagasaki before captioning (the tall column at 2:28 looks like Nagasaki). Strong vignetting, contrasty; SD upscaled. No victims shown.
  - avoid: Vignetting; check the cloud shots' city
  - 0:04-0:12 (4-12 s): Men under the nose lettered ENOLA GAY at night [THE NAME; best]
  - 0:12-0:20 (12-20 s): Crew members pose before the flight
  - 0:20-0:24 (20-24 s): Propeller silhouetted at dawn [strong]
  - 0:32-0:36 (32-36 s): Crewman at the cockpit window
  - 0:52-1:00 (52-60 s): B-29 over the sea / clouds
  - 1:12-1:20 (72-80 s): B-29 in flight over clouds, side view [good]
  - 1:24-1:32 (84-92 s): Bombardier at the bombsight inside the glazed nose
  - 1:44-1:56 (104-116 s): Bomb-bay and fuselage in flight
  - 2:04-2:14 (124-134 s): B-29 banks away against the sky
  - 2:16-2:35 (136-155 s): Mushroom cloud from the air [verify city]
- `ia_NPC_11035` B-29s Land At Saipan, 03/28/1945 (archive.org NPC-11035) | 1945-03-28 | 1280x720 | 7:54 | https://archive.org/details/NPC-11035 | rights: archive.org licenseurl: http://creativecommons.org/publicdomain/mark/1.0/ (Public Domain Mark); creator: United States. Navy; copy of NARA 79048 (useRestriction status: Restricted - Possibly); US Navy / US gov film - RIGHTS DOUBT: NARA flags "Restricted - Possibly" (copyright); ask before use
  - **ILLUSTRATIVE:** ILLUSTRATIVE for Tinian 1945: B-29s landing at Isley Field, SAIPAN (Mariana Islands), 28 Mar 1945 - the next island to Tinian, same bombers; not North Field Tinian and not the 509th.
  - shows: REAL 28 Mar 1945 NAVY COLOUR FILM (NPC #11035 'B-29s land at Saipan'; NARA 79048): B-29 Superfortresses one after another touching down on a long coral runway, wheels smoking, low passes close to the camera, a bomber taxiing, distant approaches over the flat island
  - does NOT show: Not Tinian, not Enola Gay. Strong yellow-green colour cast (grade to neutral or B&W). SD upscaled to 1280x720. 2:48 'NUMBER 15' card and 2:52 a punched leader.
  - avoid: Colour cast; 1:04-1:16 empty runway; 2:28-2:44 sky; 2:48-2:55 card and leader
  - 0:04-0:08 (4-8 s): B-29 rolls past on the runway
  - 0:24-0:28 (24-28 s): B-29 touches down close to the camera [good]
  - 0:36-0:48 (36-48 s): B-29s landing, wheels smoking [good]
  - 0:52-1:00 (52-60 s): B-29 flares and lands
  - 1:24-1:40 (84-100 s): B-29 rolls past, nose close [best close]
  - 2:20-2:30 (140-150 s): B-29 landing, low angle
  - 2:56-3:06 (176-186 s): B-29 rolls out
  - 3:16-3:24 (196-204 s): B-29 thunders past close
  - 3:52-4:06 (232-246 s): B-29 approaches head-on and lands
- `ia_NPC_14038` Admiral Chester W. Nimitz Inspects B-29 "Fleet Admiral Nimitz," 1945 (archive.org NPC-14038) | 1945 | 1280x720 | 5:41 | https://archive.org/details/NPC-14038 | rights: archive.org licenseurl: http://creativecommons.org/publicdomain/mark/1.0/ (Public Domain Mark); creator: United States. Navy; copy of NARA 2519033 (useRestriction status: Restricted - Possibly); US Navy / US gov film - RIGHTS DOUBT: NARA flags "Restricted - Possibly" (copyright); ask before use
  - **ILLUSTRATIVE:** ILLUSTRATIVE for the Marianas B-29 force, 1945 (Guam/Saipan airfield, B-29 'Fleet Admiral Nimitz' 42-63650) - not the Enola Gay, not Tinian.
  - shows: REAL 1945 NAVY FILM (NPC #14038 'Admiral Chester W. Nimitz inspects B-29 Fleet Admiral Nimitz'; NARA 2519033): crowds of airmen on a Marianas airfield, Nimitz arrives and walks to the bomber, the nose art 'Fleet Admiral NIMITZ' with five-star flag, Nimitz speaks at a microphone, the B-29 crew lined up under the wing and propellers, close-ups of AAF officers, Nimitz looks into the bomber, crew with papers
  - does NOT show: Not Tinian, not the 509th. Dark, grainy, some flash frames. SD upscaled.
  - avoid: 0:00-0:24 dark crowd silhouette; 0:52, 1:28-1:39, 2:00, 2:32 dark/blank; 2:56-3:08 flared
  - 0:28-0:36 (28-36 s): Officers walk across the airfield, B-29s behind
  - 0:56-1:08 (56-68 s): Crowd of airmen at the bomber
  - 1:12-1:20 (72-80 s): Nimitz walks past the nose art 'Fleet Admiral Nimitz' [good]
  - 1:40-1:58 (100-118 s): Nimitz speaks at the microphone
  - 2:04-2:16 (124-136 s): B-29 crew in line under the wing and props [good]
  - 3:12-3:20 (192-200 s): Nose art 'Fleet Admiral NIMITZ' close
  - 3:20-3:36 (200-216 s): B-29 props and crowd
  - 4:00-4:20 (240-260 s): Crew with papers in front of the bomber

### Film group I: Flying boats and air-sea rescue (ILLUSTRATIVE: PBM, PBY 1942-45) (6)

- `ia_NPC_11032` B-29 Air-Sea Rescue Devices, 02/23/1945 (archive.org NPC-11032) | 1945-02-23 | 1280x720 | 8:19 | https://archive.org/details/NPC-11032 | rights: archive.org licenseurl: http://creativecommons.org/publicdomain/mark/1.0/ (Public Domain Mark); creator: United States. Navy; copy of NARA 79046 (useRestriction status: Unrestricted); US Navy / US gov film
  - **ILLUSTRATIVE:** ILLUSTRATIVE (Feb 1945 air-sea rescue demonstration, Marianas): MEN IN KAPOK LIFE JACKETS SWIMMING TO RAFTS ON THE OPEN SEA after a PBM drops life rafts - the closest PD film to 'men in the water' that exists; these are B-29 aircrew in a rescue exercise/demonstration, not Indianapolis survivors.
  - shows: REAL 23 Feb 1945 NAVY COLOUR FILM (NPC #11032 'B-29 air-sea rescue devices'; NARA 79046: '1) runway, many B-29s land 2) B-29 with port engines stopped, outboard smoking 3) looking up into the nacelle life-raft doors 4) PBM low over the water dropping 4-5 life rafts, men in the water swim to the rafts and open them 5) large number of men hanging on to a raft in the water 6) airport tower at Guam'): B-29s landing at a Marianas airfield, close B-29 taxiing (tail 'T square 10'), the life-raft compartment doors under a B-29 nacelle, a PBM Mariner swooping low over a fleet anchorage dropping rafts, a LINE OF MEN SWIMMING IN THE OPEN SEA toward yellow rafts, close-up of men in kapok life jackets in the water, a coral-and-stone control tower on Guam with a signalman, an officer in sunglasses
  - does NOT show: Not the Indianapolis sinking; daylight exercise near ships. 'NUMBER 4/5/6' cards; 4:32-5:27 washed-out blank sky. SD upscaled.
  - avoid: 0:00-0:03, 2:44-2:47, 5:28-5:31 NUMBER cards; 4:32-5:27 blank washed-out sky
  - 0:04-0:20 (4-20 s): B-29s on the runway, tail fins, hangars
  - 0:56-1:04 (56-64 s): B-29 taxis close past camera
  - 1:12-1:28 (72-88 s): B-29 nose and engines close, silver [good]
  - 1:32-1:36 (92-96 s): B-29 tail 'T square 10'
  - 2:48-3:04 (168-184 s): Life-raft doors under a B-29 engine nacelle open
  - 3:24-3:34 (204-214 s): PBM swoops low over the anchorage
  - 3:34-3:42 (214-222 s): Rafts falling toward the sea
  - 3:46-3:56 (226-236 s): Open sea, ships on the horizon
  - 3:56-4:22 (236-262 s): LINE OF MEN SWIMMING IN THE OPEN SEA toward yellow rafts [KEY ILLUSTRATIVE]
  - 4:24-4:32 (264-272 s): Close: men in kapok life jackets in the water, yellow rafts [KEY ILLUSTRATIVE]
  - 5:32-6:00 (332-360 s): Guam control tower with signal flags
  - 6:40-7:00 (400-420 s): Signalman waves flags on the tower
- `ia_NPC_11036` Air-Sea Rescue Ships & Planes At Saipan, 02/23/1945 (archive.org NPC-11036) | 1945-02-23 | 1280x720 | 10:03 | https://archive.org/details/NPC-11036 | rights: archive.org licenseurl: http://creativecommons.org/publicdomain/mark/1.0/ (Public Domain Mark); creator: United States. Navy; copy of NARA 79049 (useRestriction status: not checked); US Navy / US gov film
  - **ILLUSTRATIVE:** ILLUSTRATIVE: the Navy's air-sea rescue set-up at Saipan, Feb 1945 - flying boats (PB2Y Coronado / PBM) at a seaplane base, the rescue ready room. Not the Indianapolis rescue (which was flown from Peleliu).
  - shows: REAL 23 Feb 1945 NAVY COLOUR FILM (NPC #11036 'Air-sea rescue ships & planes at Saipan'): a big four-engine flying boat (PB2Y Coronado) on the ramp beside the steel skeleton of an unfinished hangar, its twin tail fins, a mechanic high on the hangar frame, flying boats parked in a row, then aircrew in the air-sea rescue ready room - officers at a table, a phone, smiling pilots
  - does NOT show: Not Peleliu, not a PBY, not Aug 1945. Colour faded.
  - avoid: 0:00-0:03 black; 1:44-1:52 dark; 2:56-3:56 underexposed room
  - 0:04-0:30 (4-30 s): PB2Y Coronado flying boat beside the hangar frame
  - 0:48-1:24 (48-84 s): Twin tail of the flying boat, jeep, hangar frame [good]
  - 2:00-2:20 (120-140 s): Flying boats lined up seen through the hangar frame
  - 2:16-2:52 (136-172 s): Man climbs the hangar frame, planes below
  - 4:00-4:12 (240-252 s): Smiling pilots in the ready room
  - 4:12-4:16 (252-256 s): Officer on the phone in the ready room [the call for help]
- `ia_NPC_16244` PBY On Patrol, 08/1942 (archive.org NPC-16244) | 1942-08 | 1280x720 | 5:47 | https://archive.org/details/NPC-16244 | rights: archive.org licenseurl: http://creativecommons.org/publicdomain/mark/1.0/ (Public Domain Mark); creator: United States. Navy; copy of NARA 80347 (useRestriction status: not checked); US Navy / US gov film
  - **ILLUSTRATIVE:** ILLUSTRATIVE: PBY-5 Catalina preparing for patrol, Aug 1942 - the type Lt Adrian Marks flew (his was a PBY-5A amphibian).
  - shows: REAL Aug 1942 NAVY FILM (NPC #16244 'PBY on patrol'; NARA: gunners load parachutes and .50 cal machine gun into a PBY-5, crew climbs in through the waist hatch, plane captain checks the engines...): a PBY on its beaching gear, crew loading gear through the big waist blister, the bow turret, men climbing over the hull, the nose star insignia and hull number, engines and propellers turning, a PBY beside sandbags, PBYs taxiing in a lagoon and taking off
  - does NOT show: Not Marks' plane, not 1945, not the open sea. SD upscaled, soft.
  - avoid: 5:24 white frame; soft overall
  - 0:00-0:30 (0-30 s): Crew load gear into the PBY's waist blister
  - 1:24-1:40 (84-100 s): Man climbs into the bow turret
  - 2:16-2:40 (136-160 s): Mechanic on the engine above the star insignia
  - 3:36-3:56 (216-236 s): Big star insignia on the hull [good]
  - 3:52-4:04 (232-244 s): Engine and propeller start turning [good]
  - 4:04-4:50 (244-290 s): PBY beside sandbag revetment
  - 5:04-5:30 (304-330 s): PBY taxis on the water and takes off [best]
  - 5:36-5:46 (336-346 s): PBYs on the water at a seaplane base
- `ia_NPC_1940` PBY Rescues Downed USMC (VMF-213) Pilot Lt. Milton N. Vedder, 4/25/1943 (archive.org NPC-1940) | 1943-04-25 | 1280x720 | 5:13 | https://archive.org/details/NPC-1940 | rights: archive.org licenseurl: http://creativecommons.org/publicdomain/mark/1.0/ (Public Domain Mark); creator: United States. Navy; copy of NARA  (useRestriction status: not checked); US Navy / US gov film
  - **ILLUSTRATIVE:** ILLUSTRATIVE: a 1943 PBY Catalina rescue in the Solomons (Lt Milton N. Vedder, VMF-213, 25 Apr 1943) - a PBY on the water, the rescue boat, the rescued pilot. Not Marks' PBY and not Indianapolis survivors.
  - shows: REAL 1943 NAVY FILM (NPC #1940 'PBY rescues downed USMC (VMF-213) pilot Lt Milton N. Vedder'): from a PBY - its wing float over the water, island shoreline and palms, fighters escorting overhead, a crewman scanning with binoculars, islanders paddle a canoe and boat out with the downed pilot, the smiling pilot with a cigarette, men climb aboard, the PBY's interior with the rescued pilot, Corsairs in formation, sunset over the water with the flying boat
  - does NOT show: Burned-in RTC timecode at the bottom of every frame (crop). Not open-ocean; a lagoon. Faces of Solomon Islanders.
  - avoid: Burned timecode; 1:08 flare; 2:56-3:10 blurred
  - 0:12-0:20 (12-20 s): PBY's wing float on the water, island behind [good PBY detail]
  - 0:36-0:44 (36-44 s): Fighters overhead seen past the PBY's wing
  - 1:04-1:10 (64-70 s): Crewman scans with binoculars [the search]
  - 1:12-1:16 (72-76 s): PBY float and wing over calm water
  - 1:56-2:04 (116-124 s): Rescued pilot with a cigarette, close
  - 3:12-3:20 (192-200 s): Fighters in formation
  - 3:44-3:56 (224-236 s): Sunset over water, flying boat [mood]
- `nara_78371` 428-NPC-8114: AIR SEA RESCUE | 1945-05-06 | 720x480 | 9:21 | https://catalog.archives.gov/id/78371 | rights: NARA useRestriction: {"status": "Undetermined"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - **ILLUSTRATIVE:** ILLUSTRATIVE: a 1945 Navy flying-boat rescue (PBM Mariner, off Okinawa?), not the Indianapolis rescue and not a PBY.
  - shows: REAL 6 May 1945 NAVY COLOUR FILM (428-NPC-8114 'Air sea rescue'): from a flying boat in flight - the wing float over the deep-blue ocean, a ship's long wake far below, a destroyer/submarine running at speed seen from above; smoke over a burning island coast (Okinawa); then the flying boat on the water: a yellow multi-man raft with rescued airmen pulled alongside the hull, men climb in through the hatch
  - does NOT show: Not Indianapolis' survivors (these are downed aviators). Faded colour; 2:12-3:10 washed-out yellow. 720x480 SD 4:3.
  - avoid: 0:00-0:15 slate (428 NPC 008114) + black; 2:12-3:10 washed-out; 3:12-3:18 dark
  - 0:20-0:40 (20-40 s): Deep-blue ocean from the air, a ship's wake far below [good 'search from the air' POV]
  - 0:40-0:56 (40-56 s): Wing float of the flying boat over the sea [good]
  - 1:12-1:40 (72-100 s): Ship at speed seen from the air
  - 1:44-2:08 (104-128 s): Long white wake on blue sea from above
  - 3:12-3:36 (192-216 s): Yellow raft with airmen beside the hull
  - 3:44-4:20 (224-260 s): Rescued men climb from the raft into the hatch [best rescue shot]
- `nara_79321` 428-NPC-12408: AIR SEA RESCUE BY PBM | 1945-06-28 | 720x480 | 10:56 | https://catalog.archives.gov/id/79321 | rights: NARA useRestriction: {"status": "Undetermined"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - **ILLUSTRATIVE:** ILLUSTRATIVE for Lt Adrian Marks' open-sea landing (2 Aug 1945): this is a PBM Mariner (gull wing, twin tail), not Marks' PBY-5A Catalina, rescuing a downed airman off Okinawa/Kerama Retto, June 1945.
  - shows: REAL 28 Jun 1945 NAVY COLOUR FILM (428-NPC-12408 'Air sea rescue by PBM'): a rescued airman in a kapok life jacket being debriefed beside a flying boat's hull (star insignia), a rubber boat taking men ashore, PBM Mariners landing and taking off in plumes of spray in an anchorage, then FROM THE AIR: the empty open sea seen from the flying boat (5:24-5:56), the hatch opens, a pilot in a yellow one-man raft on the swell, pulled to the hull on a line and hauled in through the hatch past the star insignia, the raft cut loose and left behind, taxiing and take-off spray from the waist hatch
  - does NOT show: Not a PBY and not the Indianapolis rescue. Faded blue colour, SD 720x480 4:3. Rest of reel (after 8:30) not reviewed in detail.
  - avoid: 0:00-0:19 slate (428 NPC 012408) + black; 5:20 blurred; colour cast
  - 1:04-1:44 (64-104 s): Rescued airman in kapok life jacket beside the flying boat's hull, being questioned [colour; human]
  - 2:08-2:20 (128-140 s): Rubber boat with rescued men heads in
  - 2:56-3:20 (176-200 s): Flying boat lands on the water, spray
  - 4:16-5:00 (256-300 s): Flying boat takes off in a plume of spray [good]
  - 5:00-5:16 (300-316 s): PBM banks low overhead
  - 5:24-5:56 (324-356 s): EMPTY OPEN SEA seen from the aircraft, horizon [best 'search' POV]
  - 6:00-6:10 (360-370 s): From the hatch: a man in a raft far below on the swell
  - 6:12-6:20 (372-380 s): Airman in a yellow raft paddles to the hull [strong]
  - 6:44-7:04 (404-424 s): Man in raft hauled to the hull past the star insignia [strong]
  - 7:20-7:40 (440-460 s): Empty yellow raft adrift, cut loose [poignant]
  - 8:00-8:20 (480-500 s): Taxiing spray seen past the engine nacelle

### Film group J: The sea today and other ILLUSTRATIVE b-roll (4)

- `dvids_vid_1015244` USS John Paul Jones (DDG 53) conducts underway operations in the Philippine Sea | 07.11.2026 | 1920x1080 | 1:28 | https://www.dvidshub.net/video/1015244 | rights: DVIDS page licence line: "PUBLIC DOMAIN". Page: "This work, USS John Paul Jones (DDG 53) conducts underway operations in the Philippine Sea, by SN Caleb Kissner, identified by DVIDS, must c"
  - **ILLUSTRATIVE:** ILLUSTRATIVE (modern, Jul 2026): a destroyer's crew at sea in the Philippine Sea - the waters where Indianapolis sank. Modern ship, not 1945.
  - shows: Navy video 'USS John Paul Jones (DDG 53) conducts underway operations in the Philippine Sea' (1:28, 1080p): a Phalanx CIWS firing over a deep-blue Philippine Sea, damage-control training - sailors in red helmets patch a spraying pipe, axe and wooden wedge, pipe patching in sprays of water, a sailor in a firefighting coat, a grinder throwing sparks
  - does NOT show: Modern destroyer; training only. The open-sea shots are short.
  - avoid: Faces in close-up; 1:00-1:12 dark
  - 0:00-0:18 (0-18 s): CIWS fires over the deep-blue Philippine Sea [the place, today]
  - 0:28-0:40 (28-40 s): Damage-control drill: water spraying from a pipe, sailors clamp it [illustrative 'flooding']
  - 0:44-0:50 (44-50 s): Axe drives a wooden wedge (shoring)
- `dvids_vid_640884` 181116-N-PJ626-0001 | 11.16.2018 | 1280x720 | 1:34 | https://www.dvidshub.net/video/640884 | rights: DVIDS page licence line: "PUBLIC DOMAIN". Page: "This work, 181116-N-PJ626-0001, by PO2 Kaila Peters, identified by DVIDS, must comply with the restrictions shown on https://www.dvidshub.ne"
  - **ILLUSTRATIVE:** ILLUSTRATIVE (modern, Nov 2018): a dual-carrier strike group in the Philippine Sea - only for 'the Philippine Sea today / ships on an empty ocean', never 1945.
  - shows: Navy B-roll '181116-N-PJ626-0001' (1:34, 1080p): aerial views of USS John C. Stennis and USS Ronald Reagan strike groups in formation on a dark-blue Philippine Sea, wakes, low sun glinting on the water, then the flight deck of a carrier with jets and the island
  - does NOT show: Modern carriers; no WWII content.
  - avoid: 0:00-0:03 black; modern carrier decks
  - 0:04-0:10 (4-10 s): Formation of carriers and escorts from high above, dark sea [empty-ocean scale]
  - 0:20-0:28 (20-28 s): Ships with long wakes on open sea, haze
  - 0:36-0:40 (36-40 s): Sun glitter on the sea, ships in silhouette [good mood]
  - 0:48-1:04 (48-64 s): Two carriers and escorts from above
- `dvids_vid_895105` Marines and Sailors swim in the open sea | 08.23.2023 | 2704x1520 | 0:57 | https://www.dvidshub.net/video/895105 | rights: DVIDS page licence line: "PUBLIC DOMAIN". Page: "This work, Marines and Sailors swim in the open sea, by Cpl Bridgette Rodriguez, identified by DVIDS, must comply with the restrictions show"
  - **ILLUSTRATIVE:** ILLUSTRATIVE (modern, 2023): Marines and sailors on a 'swim call' in the open Pacific - use only for 'the open sea / a man's eye level in the water', never as 1945.
  - shows: Navy/USMC video 'Marines and Sailors swim in the open sea' (Aug 2023, 0:57, 1080p): view down from a ship's side to swimmers in deep blue water, men jumping in from the side port, splash from above, UNDERWATER view of a swimmer descending into deep blue, WATER-LEVEL view of heads bobbing in the swell with the grey ship behind and big clouds
  - does NOT show: Modern swimmers in daylight, a calm swim call; some wear red buoyant gear; a modern amphibious ship. Not survivors.
  - avoid: 0:08-0:23 faces of sailors at the side port; anything that reads as recreation
  - 0:24-0:31 (24-31 s): Men jump in, splashes from above, deep blue sea
  - 0:32-0:34 (32-34 s): Underwater: bubbles of a diver entering
  - 0:40-0:47 (40-47 s): Underwater: swimmer sinks into deep blue [strong for 'below them, miles of water']
  - 0:48-0:51 (48-51 s): Water-level: swimmer in the swell, ship behind
  - 0:52-0:57 (52-57 s): Water-level: heads bobbing in open ocean under clouds [best 'men in the water' POV (modern)]
- `nara_80316` 428-NPC-16145: SHIPBUILDING ACTIVITIES Mare Island, Calif | 1942-07-01 | 720x480 | 12:30 | https://catalog.archives.gov/id/80316 | rights: NARA useRestriction: {"status": "Undetermined"} - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)
  - **ILLUSTRATIVE:** ILLUSTRATIVE: 1942 shipyard work - per the NARA title 'Shipbuilding activities, Mare Island, Calif.', but the ships seen are freighters and the yard is not identified on film. Use only as generic 'a West Coast navy yard at war', not as Indianapolis' July 1945 overhaul.
  - shows: REAL Jul 1942 NAVY FILM (428-NPC-16145): high-angle pans over a busy shipyard - cranes, shop roofs, a US flag on a roof, smoke stacks; prefabricated double-bottom/hull sections marked 'PORT' and frame numbers on the ways, welders working inside the sections, freighters fitting out at the pier, timber shoring on the building ways
  - does NOT show: Not Indianapolis, no cruiser seen in the reviewed part (first 4:15 of ~12 min). Freighters, not warships.
  - avoid: 0:00-0:15 slate + grey; 1:32 blur; rest of reel not reviewed
  - 0:16-0:30 (16-30 s): Shipyard cranes and shops from above
  - 1:04-1:30 (64-90 s): Roofs with US flag, yard behind
  - 2:16-2:40 (136-160 s): Prefabricated hull section with frame markings
  - 3:00-3:20 (180-200 s): Rows of double-bottom sections on the ways [good texture]
  - 3:20-3:32 (200-212 s): Welder inside a hull section marked PORT
  - 3:32-3:48 (212-228 s): Freighters fitting out at the pier, crane


## Photos

### A. The ship 1931-1945: launch, the 1930s (FDR cruise), wartime, the last photos off Mare Island (10-12 Jul 1945), plans (38)

| stem | date | got px (orig) | shows | does NOT show | record | rights |
|---|---|---|---|---|---|---|
| `cm_80_G_463063` | 31 May 1934 | 1920x1512 (2987x2352) | Commons description: 80-G-463063 (16536653633).jpg 80-G-463063: USS Indianapolis (CA 35) entering the Hudson River, New York City, New York, May 31, 1934. (4/14/2015). |  | https://commons.wikimedia.org/wiki/File:80-G-463063_(16536653633).jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "This image was originally posted to Flickr by Photograph Curator at https://flickr.com/photos/127906254@N06/16536653633 ( archive ). It was reviewed on 12 July 2018 by FlickreviewR 2 and was confirmed" Source field: 80-G-463063 |
| `cm_Franklin_D_Roosevelt_aboard_the_USS_Indianapolis` | 17 November 1936 date QS:P571,+1936-11-17T00:00:00Z/11 Colle | 1280x997 (3000x2337) | Commons description:  |  | https://commons.wikimedia.org/wiki/File:Franklin_D._Roosevelt_aboard_the_USS_Indianapolis,_Cruise_to_South_America_-_NARA_-_197103.jpg | Wikimedia Commons licence: US National Archives series: Franklin D. Roosevelt Library Public Domain Photographs, compiled 1882 - 1962, CC-PD-Mark, PD US Government. Licence text: "This file was provided to Wikimedia Commons by the National Archives and Records Administration as part of a cooperation project . The National Archives and Records Administration provides images depi" Source field: U.S. National Archives and Records Administration |
| `cm_Franklin_D_Roosevelt_aboard_the_U_S_S_Indianapol` | 11 December 1936 date QS:P571,+1936-12-11T00:00:00Z/11 Colle | 1280x998 (3000x2423) | Commons description:  |  | https://commons.wikimedia.org/wiki/File:Franklin_D._Roosevelt_aboard_the_U.S.S._Indianapolis_in_Trinidad_-_NARA_-_197053.jpg | Wikimedia Commons licence: US National Archives series: Franklin D. Roosevelt Library Public Domain Photographs, compiled 1882 - 1962, CC-PD-Mark, PD US Government. Licence text: "This file was provided to Wikimedia Commons by the National Archives and Records Administration as part of a cooperation project . The National Archives and Records Administration provides images depi" Source field: U.S. National Archives and Records Administration |
| `cm_Franklin_D_Roosevelt_aboard_the_U_S_S_Indianapol` | 11 December 1936 date QS:P571,+1936-12-11T00:00:00Z/11 Colle | 1280x998 (3000x2338) | Commons description:  |  | https://commons.wikimedia.org/wiki/File:Franklin_D._Roosevelt_aboard_the_U.S.S._Indianapolis_in_Trinidad_-_NARA_-_197104.jpg | Wikimedia Commons licence: US National Archives series: Franklin D. Roosevelt Library Public Domain Photographs, compiled 1882 - 1962, CC-PD-Mark, PD US Government. Licence text: "This file was provided to Wikimedia Commons by the National Archives and Records Administration as part of a cooperation project . The National Archives and Records Administration provides images depi" Source field: U.S. National Archives and Records Administration |
| `cm_Franklin_D_Roosevelt_and_others_posed_under_larg` | 31 May 1934 | 1490x1100 (1490x1100) | Commons description: Franklin D. Roosevelt and others posed under large guns on battleship.jpg Franklin D. Roosevelt and others standing under big guns on the cruiser USS Indianapolis (CA-35), during a fleet review off New York City, May 31, 1934. Front row, left to right: Pa Watson , Frances Perkins , Claude A. Swanson , Franklin D. Roosevelt , George H. Dern (?), Henry Morgenthau, Jr. , Homer S.  |  | https://commons.wikimedia.org/wiki/File:Franklin_D._Roosevelt_and_others_posed_under_large_guns_on_battleship.jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "" Source field: This image is available from the United States Library of Congress 's Prints and Photographs division under the digital ID cph.3b42737 . Thi |
| `cm_Indianapolis_Heavy_CA35_Aerial_Starboard_Bow_Und` | 27 September 1939 date QS:P571,+1939-09-27T00:00:00Z/11 Coll | 1920x1520 (3000x2375) | Commons description:  |  | https://commons.wikimedia.org/wiki/File:Indianapolis_(Heavy_CA35),_Aerial,_Starboard_Bow,_Underway_-_NARA_-_513030.jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "This file was provided to Wikimedia Commons by the National Archives and Records Administration as part of a cooperation project . The National Archives and Records Administration provides images depi" Source field: U.S. National Archives and Records Administration |
| `cm_Indianapolis_heavy_CA35_Aerial_starboard_bow_und` | 27 September 1939 date QS:P571,+1939-09-27T00:00:00Z/11 Coll | 1920x1491 (3000x2329) | Commons description:  |  | https://commons.wikimedia.org/wiki/File:Indianapolis_(heavy_CA35)._Aerial,_starboard_bow,_underway,_09-27-1939_-_NARA_-_520785.jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Government. Licence text: "This file was provided to Wikimedia Commons by the National Archives and Records Administration as part of a cooperation project . The National Archives and Records Administration provides images depi" Source field: U.S. National Archives and Records Administration |
| `cm_NH_124466` | between May 1943 and May 1944 date QS:P571,+1943-00-00T00:00 | 1280x870 (3000x2039) | Commons description: English: The U.S. Navy heavy cruiser USS Indianapolis (CA-35) underway at sea between May 1943 and May 1944. She is painted in Camouflage Measure 21. |  | https://commons.wikimedia.org/wiki/File:USS_Indianapolis_(CA-35)_underway_at_sea,_in_1943-1944_(NH_124466).jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "This image is available from the Naval History and Heritage Command under the digital ID NH 124466 . Most of the photos found in the NHHC collection are in the public domain and may be downloaded and " Source field: U.S. Navy photo NH 124466 |
| `cm_NH_53230` | circa 1937 date QS:P571,+1937-00-00T00:00:00Z/9,P1480,Q57279 | 3840x2560 (5556x3704) | Commons description: English: The U.S. Navy heavy cruiser USS Indianapolis (CA-35) at Pearl Harbor, Hawaii, circa in 1937. |  | https://commons.wikimedia.org/wiki/File:USS_Indianapolis_(CA-35)_at_Pearl_Harbor,_circa_in_1937_(NH_53230).jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "This image is available from the Naval History and Heritage Command under the digital ID NH 53230 . Most of the photos found in the NHHC collection are in the public domain and may be downloaded and u" Source field: U.S. Navy photo NH 53230 |
| `cm_NH_68040` | November 1936 date QS:P571,+1936-11-00T00:00:00Z/10 Collecti | 1280x1017 (740x588) | Commons description: English: Crewmen aboard the U.S. Navy heavy cruiser USS Indianapolis (CA-35) display the Presidential Flag below the ship's brass data plaque, as she carried President Franklin D. Roosevelt on his "Good Neighbor" cruise to South America in late November 1936. |  | https://commons.wikimedia.org/wiki/File:Crewmen_aboard_USS_Indianapolis_(CA-35)_display_the_U.S._Presidential_Flag,_in_late_November_1936_(NH_68040).jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "This image is available from the Naval History and Heritage Command under the digital ID NH 68040 . Most of the photos found in the NHHC collection are in the public domain and may be downloaded and u" Source field: U.S. Navy photo NH 68040 |
| `cm_USS_Indianapolis_CA_35_19_N_29298` | 20 April 1942 date QS:P571,+1942-04-20T00:00:00Z/11 Collecti | 3840x3101 (5680x4587) | Commons description: English: Off the Mare Island Navy Yard, California, 20 April 1942, following her first wartime overhaul. Photograph from the Bureau of Ships Collection in the U.S. National Archives. |  | https://commons.wikimedia.org/wiki/File:USS_Indianapolis_(CA-35)_-_19-N-29298.jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "This image is available from the Naval History and Heritage Command under the digital ID 19-N-29298 . Most of the photos found in the NHHC collection are in the public domain and may be downloaded and" Source field: This image has been extracted from another file : USS Indianapolis (CA-35) - 19-N-29298.tiff |
| `cm_USS_Indianapolis_CA_35_19_N_29300` | 19 April 1942 date QS:P571,+1942-04-19T00:00:00Z/11 Collecti | 1920x1562 (5677x4617) | Commons description: English: Closeup view of her after half, from the port side, at the Mare Island Navy Yard, 19 April 1942, following overhaul. Note her SOC seaplanes, 5/25 guns and ready service ammunition, after smokestack, searchlights, horse collar emergency life float alongside the railing in lower right center and top edge of armor belt. USS Raleigh (CL-7) is in the background. Photograph  |  | https://commons.wikimedia.org/wiki/File:USS_Indianapolis_(CA-35)_-_19-N-29300.jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "This image is available from the Naval History and Heritage Command under the digital ID 19-N-29300 . Most of the photos found in the NHHC collection are in the public domain and may be downloaded and" Source field: This image has been extracted from another file : USS Indianapolis (CA-35) - 19-N-29300.tiff |
| `cm_USS_Indianapolis_CA_35_at_the_Mare_Island_Naval` | 19 April 1942 date QS:P571,+1942-04-19T00:00:00Z/11 Collecti | 1280x1035 (5658x4575) | Commons description: English: Closeup view of the well deck area, from the port side, of the U.S. Navy heavy cruiser USS Indianapolis (CA-35) at the Mare Island Naval Shipyard, California (USA), 19 April 1942, following overhaul. Note her forward smokestack, catapults, and the Curtiss SOC Seagull aircraft. The light cruiser USS Raleigh (CL-7) is in the background. Raleigh had beenn torpedoed during |  | https://commons.wikimedia.org/wiki/File:USS_Indianapolis_(CA-35)_at_the_Mare_Island_Naval_Shipyard_on_19_April_1942_(19-N-29299).jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "This image is available from the Naval History and Heritage Command under the digital ID 19-N-29299 . Most of the photos found in the NHHC collection are in the public domain and may be downloaded and" Source field: 19-N-29299 |
| `cm_USS_Indianapolis_CA_35_inboard_and_outboard_prof` | circa 1944 date QS:P,+1944-00-00T00:00:00Z/9,P1480,Q5727902 | 1280x830 (5973x3876) | Commons description: USS Indianapolis (CA-35) inboard and outboard profiles c1944.png Inboard and outboard profile of the U.S. Navy heavy cruiser USS Indianapolis (CA-35), showing her appearance after her 1944 refit. |  | https://commons.wikimedia.org/wiki/File:USS_Indianapolis_(CA-35)_inboard_and_outboard_profiles_c1944.png | Wikimedia Commons licence: CC-PD-Mark, PD US Government. Licence text: "Public domain Public domain false false This work is in the public domain in the United States because it is a work prepared by an officer or employee of the United States Federal Government as part o" Source field: This media is available in the holdings of the National Archives and Records Administration , cataloged under the National Archives Identifi |
| `cm_USS_Indianapolis_last_voyage_chart` |  | 1280x1624 (580x736) | Commons description:  |  | https://commons.wikimedia.org/wiki/File:USS_Indianapolis-last_voyage_chart.jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "Public domain Public domain false false This file is a work of a sailor or employee of the U.S. Navy , taken or made as part of that person's official duties. As a work of the U.S. federal government " Source field:  |
| `nara_148727894` | 1931-01-01 | 3000x3840 (NARA master (capped to 3840 px long side)) | Indianapolis' bow towering on the building ways, launch day 7 Nov 1931 |  | https://catalog.archives.gov/id/148727894 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |
| `nara_148727896` | 1931-01-01 | 3028x3840 (NARA master (capped to 3840 px long side)) | Indianapolis' stern with propellers on the ways before launch, 1931, name INDIANAPOLIS on the stern |  | https://catalog.archives.gov/id/148727896 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |
| `nara_148727898` | 1931-01-01 | 3840x2943 (NARA master (capped to 3840 px long side)) | Indianapolis on the building ways under the shipyard shed before her launch, 1931 (New York Shipbuilding, Camden NJ) |  | https://catalog.archives.gov/id/148727898 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |
| `nara_148727926` | 1942-12-12 | 3840x3084 (NARA master (capped to 3840 px long side)) | Mare Island, 12 Dec 1942: Indianapolis alongside in the yard, turret and 8-inch guns, yard work on deck (official Mare Island photo) |  | https://catalog.archives.gov/id/148727926 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |
| `nara_148727928` | 1942-12-12 | 3052x3840 (NARA master (capped to 3840 px long side)) | Mare Island, 12 Dec 1942: Indianapolis' deck during refit - work on fittings and gun tubs, clutter of yard equipment | Refit work, not battle damage | https://catalog.archives.gov/id/148727928 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |
| `nara_148727930` | 1945-07-10 | 3840x3140 (NARA master (capped to 3840 px long side)) | THE LAST PHOTOS: Indianapolis off Mare Island, 10 Jul 1945, in her final paint and configuration after the kamikaze repairs - 6 days before she sailed with the atomic bomb parts | Mare Island, not at sea in the Philippine Sea | https://catalog.archives.gov/id/148727930 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |
| `nara_148727932` | 1945-07-12 | 3106x3840 (NARA master (capped to 3840 px long side)) | Mare Island, 12 Jul 1945: Indianapolis alongside the pier from above, cranes, after her last overhaul (official yard photo) |  | https://catalog.archives.gov/id/148727932 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |
| `nara_148727934` | 1945-07-12 | 3840x3136 (NARA master (capped to 3840 px long side)) | Mare Island, 12 Jul 1945: aerial-angle view of Indianapolis' superstructure and guns at the pier, final configuration |  | https://catalog.archives.gov/id/148727934 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |
| `nara_148727936` | 1945-07-12 | 3840x3100 (NARA master (capped to 3840 px long side)) | Mare Island, 12 Jul 1945: Indianapolis' bridge, funnels and 5-inch guns close up, yard markings circled |  | https://catalog.archives.gov/id/148727936 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |
| `nara_197053` | 1936-12-11 | 600x485 LOW (NARA master (capped to 3840 px long side)) | President Franklin D. Roosevelt seated among officials aboard Indianapolis at Trinidad, 11 Dec 1936 (FDR Library) | Only 600 px (FDR Library scan): use small | https://catalog.archives.gov/id/197053 | NARA useRestriction: {"status": "Unrestricted"} (FDR Library / NARA; US federal work) |
| `nara_197103` | 1936-11-17 | 600x467 LOW (NARA master (capped to 3840 px long side)) | FDR on deck under Indianapolis' 8-inch guns during the 1936 Good Neighbor cruise to South America, 17 Nov 1936 | Only 600 px | https://catalog.archives.gov/id/197103 | NARA useRestriction: {"status": "Unrestricted"} (FDR Library / NARA; US federal work) |
| `nara_197104` | 1936-12-11 | 600x468 LOW (NARA master (capped to 3840 px long side)) | FDR and party aboard Indianapolis at Trinidad, 11 Dec 1936 (FDR Library) | Only 600 px | https://catalog.archives.gov/id/197104 | NARA useRestriction: {"status": "Unrestricted"} (FDR Library / NARA; US federal work) |
| `nara_496082655` |  | 3840x2882 (NARA master (capped to 3840 px long side)) | NARA: Photograph of USS Indianapolis (CA-35). Original Caption: USS Indianapolis (CA-35) - Cruiser. |  | https://catalog.archives.gov/id/496082655 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |
| `nara_496082657` |  | 3840x2882 (NARA master (capped to 3840 px long side)) | NARA: Photograph of USS Indianapolis (CA-35). Original Caption: USS Indianapolis (CA-35) - Cruiser. |  | https://catalog.archives.gov/id/496082657 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |
| `nara_496082659` |  | 3840x2882 (NARA master (capped to 3840 px long side)) | NARA: Photograph of USS Indianapolis (CA-35). Original Caption: USS Indianapolis (CA-35) - Cruiser, 10 knots. |  | https://catalog.archives.gov/id/496082659 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |
| `nara_496082661` |  | 3840x2882 (NARA master (capped to 3840 px long side)) | NARA: Photograph of USS Indianapolis (CA-35). Original Caption: USS Indianapolis (CA-35) - Cruiser, 10 knots. |  | https://catalog.archives.gov/id/496082661 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |
| `nara_496082664` |  | 3840x2897 (NARA master (capped to 3840 px long side)) | NARA: Photograph of USS Indianapolis (CA-35). Original Caption: USS Indianapolis (CA-35) - Cruiser, high speed. |  | https://catalog.archives.gov/id/496082664 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |
| `nara_496082666` |  | 3840x2962 (NARA master (capped to 3840 px long side)) | NARA: Photograph of USS Indianapolis (CA-35). Original Caption: USS Indianapolis (CA-35) - Cruiser, 15 knots. |  | https://catalog.archives.gov/id/496082666 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |
| `nara_496082668` |  | 3840x2913 (NARA master (capped to 3840 px long side)) | NARA: Photograph of USS Indianapolis (CA-35). Original Caption: USS Indianapolis (CA-35) - Cruiser, 25 knots. |  | https://catalog.archives.gov/id/496082668 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |
| `nara_496082670` |  | 3840x2882 (NARA master (capped to 3840 px long side)) | NARA: Photograph of USS Indianapolis (CA-35). Original Caption: USS Indianapolis (CA-35) - Cruiser, high speed. |  | https://catalog.archives.gov/id/496082670 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |
| `nara_496082672` |  | 3840x2920 (NARA master (capped to 3840 px long side)) | NARA: Photograph of USS Indianapolis (CA-35). Original Caption: USS Indianapolis (CA-35) - Cruiser, 15 knots. |  | https://catalog.archives.gov/id/496082672 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |
| `nara_505631723` | 1945-07-10 | 3840x3140 (NARA master (capped to 3840 px long side)) | THE LAST PHOTOS: Indianapolis off Mare Island, 10 Jul 1945, 45 degrees off the bow; alterations circled by the yard (original caption) | Circles are yard annotations on the print | https://catalog.archives.gov/id/505631723 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |
| `nara_6919451` | 1933-01-03 | 3045x1630 (NARA master (capped to 3840 px long side)) | Indianapolis General Plans, inboard and outboard profile (1933 drawing) - the ship's side and cutaway |  | https://catalog.archives.gov/id/6919451 | NARA useRestriction: {"status": "Unrestricted"} (FDR Library / NARA; US federal work) |

### B. Spruance flagship 1944-45: admirals and staff aboard, Saipan (5)

| stem | date | got px (orig) | shows | does NOT show | record | rights |
|---|---|---|---|---|---|---|
| `cm_80_G_231838` | 15 June 1944 date QS:P571,+1944-06-15T00:00:00Z/11 Collectio | 3840x2870 (1767x1321) | Commons description: English: LVTs move toward Saipan, past bombarding cruisers, on D-Day, 15 June 1944. The heavy cruiser firing in the background is USS Indianapolis (CA-35), flagship of Fifth Fleet commander Admiral Raymond A. Spruance. The photo was taken from the light cruiser USS Birmingham (CL-62). Depicted place Saipan |  | https://commons.wikimedia.org/wiki/File:D-Day,_15_June_1944_firing_by_USS_Indianapolis_(CA-35),_flagship_of_Fifth_Fleet_commander_Admiral_Raymond_A._Spruance_-_LVTs_move_toward_Saipan,_past_bombarding_cruisers,_on_15_June_1944_(80-G-231838)_(cropped).jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "This image is available from the Naval History and Heritage Command under the digital ID 80-G-231838 . Most of the photos found in the NHHC collection are in the public domain and may be downloaded an" Source field: U.S. Navy photo 80-G-231838 |
| `cm_80_G_231838` | 15 June 1944 date QS:P571,+1944-06-15T00:00:00Z/11 Collectio | 3840x2870 (5684x4248) | Commons description: English: LVTs move toward Saipan, past bombarding cruisers, on D-Day, 15 June 1944. The heavy cruiser firing in the background is USS Indianapolis (CA-35), flagship of Fifth Fleet commander Admiral Raymond A. Spruance. The photo was taken from the light cruiser USS Birmingham (CL-62). Depicted place Saipan |  | https://commons.wikimedia.org/wiki/File:LVTs_move_toward_Saipan,_past_bombarding_cruisers,_on_15_June_1944_(80-G-231838).jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "This image is available from the Naval History and Heritage Command under the digital ID 80-G-231838 . Most of the photos found in the NHHC collection are in the public domain and may be downloaded an" Source field: U.S. Navy photo 80-G-231838 |
| `cm_USS_Indianapolis_CA_35_at_anchor_in_1944` | 1944 | 1920x1432 (1951x1455) | Commons description: USS Indianapolis (CA-35) at anchor in 1944.jpg The U.S. Navy heavy cruiser USS Indianapolis (CA-35) at anchor in 1944, probably off Saipan. She wears Camouflage Measure 32/7D. |  | https://commons.wikimedia.org/wiki/File:USS_Indianapolis_(CA-35)_at_anchor_in_1944.jpg | Wikimedia Commons licence: PD US NPS. Licence text: "Public domain Public domain false false This image or media file contains material based on a work of a National Park Service employee, created as part of that person's official duties. As a work of t" Source field: U.S. National Park Service gallery WAPA 2910 Box 10 photo [1] . |
| `nara_148728514` | 1944-06-15 | 3680x3840 (NARA master (capped to 3840 px long side)) | Saipan, 15 Jun 1944: Indianapolis (distant) being fired at by a Japanese shore battery - splashes around her - taken from USS Birmingham | Distant, small in frame | https://catalog.archives.gov/id/148728514 | NARA useRestriction: {"status": "Unrestricted"} (RG 80 Navy Dept (80-G); US federal work) |
| `nara_148728526` | 1944-07-18 | 3840x2683 (NARA master (capped to 3840 px long side)) | Admiral Spruance and his Fifth Fleet staff posed under Indianapolis' 8-inch guns, 18 Jul 1944 (print on its caption card) | Print shows the caption card; crop to the photo | https://catalog.archives.gov/id/148728526 | NARA useRestriction: {"status": "Unrestricted"} (RG 80 Navy Dept (80-G); US federal work) |

### C. The rescue: PBY / Lt Marks, rescue ships (Cecil J. Doyle, Bassett, Ringness), patrol planes (4)

| stem | date | got px (orig) | shows | does NOT show | record | rights |
|---|---|---|---|---|---|---|
| `nara_404794473` | 1945-08-06 | 3840x2761 (NARA master (capped to 3840 px long side)) | Lt R. Adrian Marks (VPB-23) in front of his plane, 6 Aug 1945; he landed his PBY on the open sea to rescue Indianapolis survivors (print on caption card) | Small print on a card - crop; the plane behind is his PBY-5A (verify) | https://catalog.archives.gov/id/404794473 | NARA useRestriction: {"status": "Unrestricted"} (RG 80 Navy Dept (80-G); US federal work) |
| `nara_520976` | 1943-03-01 | 3000x2331 (NARA master (capped to 3840 px long side)) | A PBY-5A Catalina in flight against snow-covered Aleutian mountains, Mar 1943 | ILLUSTRATIVE: the type Marks flew, not his plane; Aleutians | https://catalog.archives.gov/id/520976 | NARA useRestriction: {"status": "Unrestricted"} (RG 80 Navy Dept (80-G); US federal work) |
| `nara_7575265` |  | 3150x2376 (NARA master (capped to 3840 px long side)) | USS Bassett (APD-73), one of the rescue ships, in 1951 (negative with frame number) | 1951 photo, not 1945 | https://catalog.archives.gov/id/7575265 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |
| `nara_7575266` |  | 3150x2420 (NARA master (capped to 3840 px long side)) | USS Bassett (APD-73) bow-on, hull 73, 1951 | 1951 photo, not 1945 | https://catalog.archives.gov/id/7575266 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |

### D. Survivors: Peleliu hospital, USS Tranquillity, Guam (Aug 1945) - living survivors only (15)

| stem | date | got px (orig) | shows | does NOT show | record | rights |
|---|---|---|---|---|---|---|
| `cm_Ambulances_on_Guam_pier_for_survivors_of_USS_Ini` | 8 August 1945 | 740x583 LOW (740x583) | Commons description: Ambulances on Guam pier for survivors of USS Inianapolis (CA-35) in August 1945.jpg Survivors of the heavy cruiser USS Indianapolis (CA-35) are brought ashore from the U.S. Navy hospital ship USS Tranquillity (AH-14) at Guam, 8 August 1945. They are being placed in ambulances for immediate transfer to local hospitals. |  | https://commons.wikimedia.org/wiki/File:Ambulances_on_Guam_pier_for_survivors_of_USS_Inianapolis_(CA-35)_in_August_1945.jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "Public domain Public domain false false This file is a work of a sailor or employee of the U.S. Navy , taken or made as part of that person's official duties. As a work of the U.S. federal government " Source field: Official U.S. Navy photo 80-G-K-5988 from the U.S. Navy Naval History and Heritage Command |
| `cm_Survivors_of_USS_Indianapolis_CA_35_arrive_at_Gu` | 8 August 1945 | 580x744 LOW (580x744) | Commons description: Survivors of USS Indianapolis (CA-35) arrive at Guam in August 1945.jpg Survivors of the heavy cruiser USS Indianapolis (CA-35) are brought ashore from the U.S. Navy hospital ship USS Tranquillity (AH-14) at Guam, 8 August 1945. Nurses and sailors are watching from the hospital ship's deck. Note Tranquillity 's nested lifeboats and the busses on the pier. |  | https://commons.wikimedia.org/wiki/File:Survivors_of_USS_Indianapolis_(CA-35)_arrive_at_Guam_in_August_1945.jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "Public domain Public domain false false This file is a work of a sailor or employee of the U.S. Navy , taken or made as part of that person's official duties. As a work of the U.S. federal government " Source field: Official U.S. Navy photo 80-G-K-5986 from the U.S. Navy Naval History and Heritage Command |
| `cm_USS_Tranquillity_AH_14_at_Guam_in_August_1945` | 8 August 1945 date QS:P571,+1945-08-08T00:00:00Z/11 Collecti | 1280x1003 (740x580) | Commons description: English: The U.S. Navy hospital ship USS Tranquillity (AH-14) arrives at Guam, carrying survivors of the heavy cruiser USS Indianapolis (CA-35), 8 August 1945. |  | https://commons.wikimedia.org/wiki/File:USS_Tranquillity_(AH-14)_at_Guam_in_August_1945.jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "This image is available from the Naval History and Heritage Command under the digital ID 80-G-K-5979 . Most of the photos found in the NHHC collection are in the public domain and may be downloaded an" Source field: U.S. Navy photo 80-G-K-5979 |
| `nara_100311133` | 1945-08-08 | 3039x3840 (NARA master (capped to 3840 px long side)) | Colour: USS Tranquillity (AH-14) returns to Guam with Indianapolis survivors, 8 Aug 1945 (colour transparency, film-edge markings) |  | https://catalog.archives.gov/id/100311133 | NARA useRestriction: {"status": "Unrestricted"} (RG 80 Navy Dept (80-G); US federal work) |
| `nara_100311135` | 1945-08-08 | 2982x3840 (NARA master (capped to 3840 px long side)) | Colour: Indianapolis survivors lined up along the side of USS Tranquillity as she docks at Guam, 8 Aug 1945 |  | https://catalog.archives.gov/id/100311135 | NARA useRestriction: {"status": "Unrestricted"} (RG 80 Navy Dept (80-G); US federal work) |
| `nara_148728694` | 1945-08-01 | 3712x2985 (NARA master (capped to 3840 px long side)) | Admiral Spruance pins a Purple Heart on an Indianapolis survivor in a hospital bed (Guam/Peleliu, Aug 1945) |  | https://catalog.archives.gov/id/148728694 | NARA useRestriction: {"status": "Unrestricted"} (RG 80 Navy Dept (80-G); US federal work) |
| `nara_148728696` | 1945-08-01 | 3669x2959 (NARA master (capped to 3840 px long side)) | Two Indianapolis survivors eating on their beds in the Peleliu hospital, Aug 1945 (named in the caption: Joseph A. Jacquemot S2c and another) |  | https://catalog.archives.gov/id/148728696 | NARA useRestriction: {"status": "Unrestricted"} (RG 80 Navy Dept (80-G); US federal work) |
| `nara_148728700` | 1945-08-01 | 3700x2976 (NARA master (capped to 3840 px long side)) | Landing craft carrying injured Indianapolis survivors on stretchers ashore for hospitalisation at Peleliu, Aug 1945 (caption) | Men lying covered on stretchers - LIVING injured per the caption, but they read as bodies: use with care or not at all | https://catalog.archives.gov/id/148728700 | NARA useRestriction: {"status": "Unrestricted"} (RG 80 Navy Dept (80-G); US federal work) |
| `nara_148728702` | 1945-08-01 | 3048x3706 (NARA master (capped to 3840 px long side)) | Survivors in the hospital on Peleliu being fed, Aug 1945 |  | https://catalog.archives.gov/id/148728702 | NARA useRestriction: {"status": "Unrestricted"} (RG 80 Navy Dept (80-G); US federal work) |
| `nara_148728706` | 1945-08-01 | 3840x2661 (NARA master (capped to 3840 px long side)) | Survivors carried on stretchers to an ambulance at Peleliu, Aug 1945 (print on caption card) |  | https://catalog.archives.gov/id/148728706 | NARA useRestriction: {"status": "Unrestricted"} (RG 80 Navy Dept (80-G); US federal work) |
| `nara_148728734` | 1945-08-08 | 3840x3100 (NARA master (capped to 3840 px long side)) | Colour: ambulances lined up on the Guam pier awaiting Tranquillity, 8 Aug 1945 |  | https://catalog.archives.gov/id/148728734 | NARA useRestriction: {"status": "Unrestricted"} (RG 80 Navy Dept (80-G); US federal work) |
| `nara_148728736` | 1945-08-08 | 3840x3117 (NARA master (capped to 3840 px long side)) | Colour: USS Tranquillity arrives at Guam with survivors, 8 Aug 1945 |  | https://catalog.archives.gov/id/148728736 | NARA useRestriction: {"status": "Unrestricted"} (RG 80 Navy Dept (80-G); US federal work) |
| `nara_148728738` | 1945-08-08 | 2999x3840 (NARA master (capped to 3840 px long side)) | Colour: Tranquillity landing survivors at Guam, nurses and sailors watching, nested lifeboats |  | https://catalog.archives.gov/id/148728738 | NARA useRestriction: {"status": "Unrestricted"} (RG 80 Navy Dept (80-G); US federal work) |
| `nara_148728740` | 1945-08-08 | 3840x3115 (NARA master (capped to 3840 px long side)) | Colour: Tranquillity arrives at Guam; bow of USS Steele (DE-8) in the foreground |  | https://catalog.archives.gov/id/148728740 | NARA useRestriction: {"status": "Unrestricted"} (RG 80 Navy Dept (80-G); US federal work) |
| `nara_148728742` | 1945-08-08 | 3840x3089 (NARA master (capped to 3840 px long side)) | Colour: survivors brought ashore from Tranquillity and placed in ambulances, Guam, 8 Aug 1945 (red-cross ambulances from above) |  | https://catalog.archives.gov/id/148728742 | NARA useRestriction: {"status": "Unrestricted"} (RG 80 Navy Dept (80-G); US federal work) |

### E. Capt Charles B. McVay III and the court-martial; Cdr Mochitsura Hashimoto (3)

| stem | date | got px (orig) | shows | does NOT show | record | rights |
|---|---|---|---|---|---|---|
| `cm_McVay_conference_after_sink` | 6 August 1945 | 200x150 LOW (200x150) | Commons description: McVay conference after sink.jpg English: USS Indianapolis' last Commanding Officer, Captain Charles B. McVay III, tells War Correspondents about the sinking of his ship. Photographed on Guam in August 1945, following the rescue of her survivors. Official U.S. Navy Photograph |  | https://commons.wikimedia.org/wiki/File:McVay_conference_after_sink.jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Government. Licence text: "Public domain Public domain false false This work is in the public domain in the United States because it is a work prepared by an officer or employee of the United States Federal Government as part o" Source field: http://en.wikipedia.org/wiki/File:G490321t.jpg |
| `cm_Mochitsura_Hashimoto` | unknown. Originally used in: 広島原爆とサメ Date 14 August 2008 (or | 303x415 LOW (303x415) | Commons description: Mochitsura Hashimoto.jpg Lt.Commander Mochitsura Hashimoto of the Japanese Imperial Navy. |  | https://commons.wikimedia.org/wiki/File:Mochitsura_Hashimoto.jpg | Wikimedia Commons licence: PD-Japan-oldphoto, PD-1996 (with a reason). Licence text: "Public domain Public domain false false This photograph is in the public domain in Japan because its copyright has expired according to Article 23 of the 1899 Copyright Act of Japan ( English translat" Source field: [1] |
| `nara_148728704` | 1945-08-01 | 3700x2982 (NARA master (capped to 3840 px long side)) | Captain Charles B. McVay III, in hospital whites, talks to correspondents after the sinking (Guam, Aug 1945) |  | https://catalog.archives.gov/id/148728704 | NARA useRestriction: {"status": "Unrestricted"} (RG 80 Navy Dept (80-G); US federal work) |

### F. I-58 and Japanese submarines (4)

| stem | date | got px (orig) | shows | does NOT show | record | rights |
|---|---|---|---|---|---|---|
| `cm_80_G_351895` | 16 October 1945 | 1920x1508 (6166x4844) | Commons description: 80-G-351895 I-58 (Japanese Submarine, 1944-1946) I-53 (Japanese Submarine, 1943-1946).jpg English: Title: I-58 (Japanese Submarine, 1944-1946) I-53 (Japanese Submarine, 1943-1946) Description: Photo #: 80-G-351895 I-58 (Japanese Submarine, 1944-1946), outboard of I-53 (Japanese Submarine, 1943-1946) At Kure, Japan, 16 October 1945. I-58 sank USS Indianapolis (CA-35) on 30 July  | Japanese submarine as captioned; I-58 itself only where the title says so | https://commons.wikimedia.org/wiki/File:80-G-351895_I-58_(Japanese_Submarine,_1944-1946)_I-53_(Japanese_Submarine,_1943-1946).jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "This image is available from the Naval History and Heritage Command under the digital ID 80-G-351895 . Most of the photos found in the NHHC collection are in the public domain and may be downloaded an" Source field: https://www.history.navy.mil/content/history/nhhc/our-collections/photography/numerical-list-of-images/nara-series/80-g/80-G-350000/80-G-351 |
| `cm_IJN_SS_I_58_II_on_trial_run_in_1944` | 4 September 1944 | 1280x640 (600x300) | Commons description: IJN SS I-58(II) on trial run in 1944.jpg English: I-58(II), modified B type 2 of submarine of the Imperial Japanese Navy, on trial run inside the Tokyo Bay. 日本語: 日本海軍乙型改2潜水艦「伊号第58潜水艦」昭和19年9月4日、東京湾で公試中。 | Japanese submarine as captioned; I-58 itself only where the title says so | https://commons.wikimedia.org/wiki/File:IJN_SS_I-58(II)_on_trial_run_in_1944.jpg | Wikimedia Commons licence: PD-Japan-oldphoto, PD-1996 (with a reason). Licence text: "Public domain Public domain false false This photograph is in the public domain in Japan because its copyright has expired according to Article 23 of the 1899 Copyright Act of Japan ( English translat" Source field: 日本語: 呉市海事歴史科学館編『日本海軍艦艇写真集 潜水艦・潜水母艦』ダイヤモンド社、2005年。 40頁。 ISBN 4-478-95061-X |
| `cm_I_58TorpedoRoom` | 28 January 1946 | 1280x958 (688x515) | Commons description: I-58TorpedoRoom.jpg English: Forward torpedo room of I.58 on 28 January 1946 while awaiting scuttling at Sasebo, Japan. This submarine torpedoed and sank USS Indianapolis (CA-35) on 30 July 1945. USMC Photograph # 139986 | Japanese submarine as captioned; I-58 itself only where the title says so | https://commons.wikimedia.org/wiki/File:I-58TorpedoRoom.jpg | Wikimedia Commons licence: PD US Marines. Licence text: "Public domain Public domain false false This file is a work of a United States Marine or employee, taken or made as part of that person's official duties. As a work of the U.S. federal government , it" Source field: http://www.navweaps.com/Weapons/WTJAP_WWII.htm |
| `cm_USS_Indianapolis_in_1945_off_Mare_Island_CA` | 10 July 1945 | 1280x872 (5778x3936) | Commons description: USS Indianapolis in 1945 off Mare Island (CA).tiff English: USS Indianapolis (CA-35) is shown off the Mare Island Navy Yard, in Northern California, July 10, 1945, after her final overhaul and repair of combat damage. The photo was taken before the ship delivered atomic bomb components to Tinian and just 20 days before she was sunk by a Japanese submarine. US Navy photo 19-N-86 | Japanese submarine as captioned; I-58 itself only where the title says so | https://commons.wikimedia.org/wiki/File:USS_Indianapolis_in_1945_off_Mare_Island_(CA).tiff | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "" Source field: " New Details Surface on Loss of WWII USS Indianapolis " |

### G. Tinian 1945: Little Boy, Enola Gay, 509th, North Field, Project Alberta (18)

| stem | date | got px (orig) | shows | does NOT show | record | rights |
|---|---|---|---|---|---|---|
| `nara_204972598` |  | 3840x2972 (NARA master (capped to 3840 px long side)) | Ground and flight crew of the Enola Gay posed in front of the plane after the Hiroshima mission (print from Col. Tibbets; USAF card) | Tinian / the bomb - not Indianapolis | https://catalog.archives.gov/id/204972598 | NARA useRestriction: {"status": "Unrestricted"} (RG 342 USAF; US federal work) |
| `nara_204974223` |  | 3840x3019 (NARA master (capped to 3840 px long side)) | The B-29 Enola Gay on Tinian with the circle-R tail marking and number 82 (USAF caption card) | Tinian / the bomb - not Indianapolis | https://catalog.archives.gov/id/204974223 | NARA useRestriction: {"status": "Unrestricted"} (RG 342 USAF; US federal work) |
| `nara_204976297` |  | 3840x2988 (NARA master (capped to 3840 px long side)) | Aerial of the 313th Bomb Wing B-29 base on Tinian (North Field) - 'bigger than LaGuardia Field' (USAF caption card) | Tinian / the bomb - not Indianapolis | https://catalog.archives.gov/id/204976297 | NARA useRestriction: {"status": "Unrestricted"} (RG 342 USAF; US federal work) |
| `nara_348341916` | 1945-01-01 | 800x483 LOW (NARA master (capped to 3840 px long side)) | Little Boy-type bomb on its stand (postwar museum/DoE photo) | Only 800 px | https://catalog.archives.gov/id/348341916 | NARA useRestriction: {"status": "Unrestricted"} (NARA still; US federal work) |
| `nara_519393` | 1945-08-06 | 3000x2433 (NARA master (capped to 3840 px long side)) | NARA: Enola Gay after strike at Hiroshima, entering hard-stand.  | Tinian / the bomb - not Indianapolis | https://catalog.archives.gov/id/519393 | NARA useRestriction: {"status": "Unrestricted"} (RG 77 Chief of Engineers (Manhattan Project, 77-BT); US federal work) |
| `nara_519394` | 1945-08-01 | 2432x3000 (NARA master (capped to 3840 px long side)) | NARA: LB (Little Boy) unit on trailer cradle in pit. [Note bomb bay door in upper right-hand corner.].  | Tinian / the bomb - not Indianapolis | https://catalog.archives.gov/id/519394 | NARA useRestriction: {"status": "Unrestricted"} (RG 77 Chief of Engineers (Manhattan Project, 77-BT); US federal work) |
| `nara_76048554` | 1945-08-06 | 3593x2836 (NARA master (capped to 3840 px long side)) | NARA: Enola Gay Taxiing to Hard Stand Upon Return from First Atomic Bomb Strike. Original Caption: Enola Gay Taxiing to Hard Stand upon Return from First Atomic Bomb Strike. | Tinian / the bomb - not Indianapolis | https://catalog.archives.gov/id/76048554 | NARA useRestriction: {"status": "Unrestricted"} (RG 77 Chief of Engineers (Manhattan Project, 77-BT); US federal work) |
| `nara_76048570` |  | 3783x3116 (NARA master (capped to 3840 px long side)) | NARA: Little Boy Unit Being Raised into Bomb Bay of Enola Gay at Loading Pit. Original Caption: LB Unit Being Raised Into Bomb Bay Of Enola Gay At Loading Pit. | Tinian / the bomb - not Indianapolis | https://catalog.archives.gov/id/76048570 | NARA useRestriction: {"status": "Unrestricted"} (RG 77 Chief of Engineers (Manhattan Project, 77-BT); US federal work) |
| `nara_76048622` |  | 3752x3138 (NARA master (capped to 3840 px long side)) | NARA: Enola Gay Returns Home After Strike at Hiroshima. Original Caption: Enola Gay Returns Home After Strike at Hiroshima. | Tinian / the bomb - not Indianapolis | https://catalog.archives.gov/id/76048622 | NARA useRestriction: {"status": "Unrestricted"} (RG 77 Chief of Engineers (Manhattan Project, 77-BT); US federal work) |
| `nara_76048645` |  | 3804x3055 (NARA master (capped to 3840 px long side)) | NARA: Photograph of Little Boy Unit Being Hoisted Into Bomb Bay of Enola Gay with Commander A. F. Birch Behind Unit. Original Caption: LB Unit Being Hoisted Into Bomb Bay Of Enola Gay. Comdr. A. F. Birch Behind Unit. | Tinian / the bomb - not Indianapolis | https://catalog.archives.gov/id/76048645 | NARA useRestriction: {"status": "Unrestricted"} (RG 77 Chief of Engineers (Manhattan Project, 77-BT); US federal work) |
| `nara_76048653` |  | 3793x3024 (NARA master (capped to 3840 px long side)) | NARA: Photograph of Little Boy Unit on Trailer Cradle in Pit. Original Caption: LB Unit On Trailer Cradle In Pit. | Tinian / the bomb - not Indianapolis | https://catalog.archives.gov/id/76048653 | NARA useRestriction: {"status": "Unrestricted"} (RG 77 Chief of Engineers (Manhattan Project, 77-BT); US federal work) |
| `nara_76048660` |  | 3804x3024 (NARA master (capped to 3840 px long side)) | NARA: Photograph of Little Boy Unit on Trailer Cradle Being Hoisted Into Bomb-Bay of Enola Gay. Original Caption: LB Unit On Trailer Cradle Being Hoisted Into Bomb-Bay Of Enola Gay. | Tinian / the bomb - not Indianapolis | https://catalog.archives.gov/id/76048660 | NARA useRestriction: {"status": "Unrestricted"} (RG 77 Chief of Engineers (Manhattan Project, 77-BT); US federal work) |
| `nara_76048664` |  | 3690x2983 (NARA master (capped to 3840 px long side)) | NARA: Photograph of a Loading Crew Tightening Sway Braces in Enola Gay to Secure Little Boy Unit in Bomb-Bay Prior to Mission. Original Caption: Loading Crew Tightening Sway Braces In Enola Gay To Secure LB Unit In Bomb-Bay Prior To Mission. | Tinian / the bomb - not Indianapolis | https://catalog.archives.gov/id/76048664 | NARA useRestriction: {"status": "Unrestricted"} (RG 77 Chief of Engineers (Manhattan Project, 77-BT); US federal work) |
| `nara_76048676` |  | 3762x3045 (NARA master (capped to 3840 px long side)) | NARA: Photograph of the Tail of Enola Gay Being Edged Over Pit and Into Position to Load Unit into Bomb Bay. Original Caption: Tail of Enola Gay being edged over pit and into position to load unit into bomb-bay. Unit shown in pit, covered with canvass. Various personnel and guards around the loading area. | Tinian / the bomb - not Indianapolis | https://catalog.archives.gov/id/76048676 | NARA useRestriction: {"status": "Unrestricted"} (RG 77 Chief of Engineers (Manhattan Project, 77-BT); US federal work) |
| `nara_76048681` |  | 3036x3823 (NARA master (capped to 3840 px long side)) | NARA: Photograph of Two Enlisted Men Removing Canvas Cover from Little Boy Unit in Loading Pit. Original Caption: Two Enlisted Men Removing Canvas Cover From Lb Unit In Loading Pit. | Tinian / the bomb - not Indianapolis | https://catalog.archives.gov/id/76048681 | NARA useRestriction: {"status": "Unrestricted"} (RG 77 Chief of Engineers (Manhattan Project, 77-BT); US federal work) |
| `nara_76048688` |  | 3840x2967 (NARA master (capped to 3840 px long side)) | NARA: Photograph of Enola Gay from Rear. Original Caption: Enola Gay from rear. | Tinian / the bomb - not Indianapolis | https://catalog.archives.gov/id/76048688 | NARA useRestriction: {"status": "Unrestricted"} (RG 77 Chief of Engineers (Manhattan Project, 77-BT); US federal work) |
| `nara_76048712` |  | 2965x3840 (NARA master (capped to 3840 px long side)) | NARA: Photograph of Little Boy Unit Being Hoisted into Bomb Bay. Original Caption: LB Unit being hoisted into bomb bay. | Tinian / the bomb - not Indianapolis | https://catalog.archives.gov/id/76048712 | NARA useRestriction: {"status": "Unrestricted"} (RG 77 Chief of Engineers (Manhattan Project, 77-BT); US federal work) |
| `nara_76048731` |  | 3773x2889 (NARA master (capped to 3840 px long side)) | NARA: Photograph of S. Dike Examining Fit of Little Boy Unit in Bomb Bay of Enola Gay. Original Caption: Lb Unit In Bomb-Bay Of Enola Gay. S. Dike Examining Fit Of Lb Unit. | Tinian / the bomb - not Indianapolis | https://catalog.archives.gov/id/76048731 | NARA useRestriction: {"status": "Unrestricted"} (RG 77 Chief of Engineers (Manhattan Project, 77-BT); US federal work) |

### H. Sister and class ships: USS Portland (CA-33), Northampton class (ILLUSTRATIVE) (4)

| stem | date | got px (orig) | shows | does NOT show | record | rights |
|---|---|---|---|---|---|---|
| `cm_80_G_287121` | 11 June 2015, 10:24 | 3840x2714 (5728x4048) | Commons description: 80-G-287121 (18087575853).jpg 80-G-287121: USS Indianapolis (CA 35), off Guam, July 18, 1944. Left to right: Admirals Chester W. Nimitz; Ernest J. King; and Raymond A. Spruance. Indianapolis was Spruance’s flagship. (6/11/2015). | ILLUSTRATIVE: a sister/class ship, NOT Indianapolis | https://commons.wikimedia.org/wiki/File:80-G-287121_(18087575853).jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "This image was originally posted to Flickr by Photograph Curator at https://flickr.com/photos/127906254@N06/18087575853 ( archive ). It was reviewed on 10 July 2018 by FlickreviewR 2 and was confirmed" Source field: 80-G-287121 |
| `cm_NH_49705` | February 1945 date QS:P571,+1945-02-00T00:00:00Z/10 Collecti | 1280x1041 (5696x4634) | Commons description: English: U.S. Navy Admiral Raymond A. Spruance, Vice Admiral Marc Mitscher, Fleet Admiral Chester W. Nimitz and Vice Admiral Willis A. Lee, Jr. (listed from left to right) aboard the heavy cruiser USS Indianapolis (CA-35) in February 1945. | ILLUSTRATIVE: a sister/class ship, NOT Indianapolis | https://commons.wikimedia.org/wiki/File:Admiral_Raymond_A._Spruance,_Vice_Admiral_Marc_Mitscher,_Fleet_Admiral_Chester_W._Nimitz_and_Vice_Admiral_Willis_A._Lee_aboard_USS_Indianapolis_(CA-35),_in_February_1945_(NH_49705).jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "This image is available from the Naval History and Heritage Command under the digital ID NH 49705 . Most of the photos found in the NHHC collection are in the public domain and may be downloaded and u" Source field: U.S. Navy photo NH 49705 |
| `nara_404794633` |  | 3840x2551 (NARA master (capped to 3840 px long side)) | Heavy cruisers on manoeuvres off San Pedro, California (1930s): nearest ships Northampton, INDIANAPOLIS, Portland, Chester per the caption card | Which hull is Indianapolis is not marked | https://catalog.archives.gov/id/404794633 | NARA useRestriction: {"status": "Unrestricted"} (RG 80 Navy Dept (80-G); US federal work) |
| `nara_496082674` | 1934-01-01 | 3840x2873 (NARA master (capped to 3840 px long side)) | Heavy cruiser entering San Juan, Puerto Rico, 1934 (filed under Indianapolis, 19-N-16449) | NOT INDIANAPOLIS: the original caption reads 'Louisville (CA-28) - Entering San Juan, Puerto Rico, 1934' - a Northampton-class cousin. Do not use as Indianapolis. | https://catalog.archives.gov/id/496082674 | NARA useRestriction: {"status": "Unrestricted"} (RG 19 Bureau of Ships; US federal work) |

### I. Memory: survivors later, memorials, Harold Bray, USS Indianapolis (LCS 17) 2019-2025 (23)

| stem | date | got px (orig) | shows | does NOT show | record | rights |
|---|---|---|---|---|---|---|
| `cm_US_Navy_100326_N_5549O_306_Secretary_of_the_Navy` | Taken on 26 March 2010 | 1920x1274 (2784x1848) | Commons description: US Navy 100326-N-5549O-306 Secretary of the Navy (SECNAV) the Honorable Ray Mabus, right, and Massachusetts Gov. Deval Patrick visit with WWII veteran and USS Indianapolis survivor Robert Bunai at his home.jpg English: BOSTON (March 26, 2010) Secretary of the Navy (SECNAV) the Honorable Ray Mabus, right, and Massachusetts Gov. Deval Patrick visit with WWII veteran and USS India |  | https://commons.wikimedia.org/wiki/File:US_Navy_100326-N-5549O-306_Secretary_of_the_Navy_(SECNAV)_the_Honorable_Ray_Mabus,_right,_and_Massachusetts_Gov._Deval_Patrick_visit_with_WWII_veteran_and_USS_Indianapolis_survivor_Robert_Bunai_at_his_home.jpg | Wikimedia Commons licence: CC-PD-Mark, PD US Navy. Licence text: "Public domain Public domain false false This file is a work of a sailor or employee of the U.S. Navy , taken or made as part of that person's official duties. As a work of the U.S. federal government " Source field: This image was released by the United States Navy with the ID 100326-N-5549O-306 (next) . This tag does not indicate the copyright status of |
| `dvids_img_4576813` | 07.20.2018 | 2000x1331 (2500x1664) | DVIDS caption: 180720-N-GK939-0069 (July 20, 2018) Harold Bray, left, an Indianapolis survivor, looks at his certificate of appreciation presented by Rear Adm. Sam Cox (Ret.), Director of Naval History and Heritage Command during the 2018 USS Indianapolis reunion at the Columbia Club of Indianapolis, July 20. During the luncheon Cox also presented the survivors who were able to attend with color photo copies of their own handwritte | Modern (2018-2025) event, not 1945 | https://www.dvidshub.net/image/4576813 | DVIDS page licence line: "PUBLIC DOMAIN" (US Navy/DoD work). Page: "This work, 180720-N-GK939-0069 [Image 10 of 10], by Lindsay A Metler, identified by DVIDS, must comply with the restrictions shown on https://www.dvid" |
| `dvids_img_5024694` | 01.07.2019 | 2000x1340 (4960x3324) | DVIDS caption: 190107-N-DA434-019  JACKSONVILLE, Fla. (Jan. 7, 2019) Survivors of the USS Indianapolis (CA 35) meet with future crew members of the fourth, to-be-commissioned, USS Indianapolis (LCS 17) to share history and watch “USS Indianapolis: The Final Chapter” together, at Naval Station Mayport, Jan 7, 2019. The film shares the story of the original Indianapolis, what the crew endured and the details of discovering its restin | Modern (2018-2025) event, not 1945 | https://www.dvidshub.net/image/5024694 | DVIDS page licence line: "PUBLIC DOMAIN" (US Navy/DoD work). Page: "This work, 190107-N-DA434-019 [Image 6 of 6], by PO3 Alana Langdon, identified by DVIDS, must comply with the restrictions shown on https://www.dvidsh" |
| `dvids_img_5863327` | 10.26.2019 | 1999x1333 (5568x3712) | Survivor Dick Thelen hands the long glass to LCS 17's navigator at her commissioning, Burns Harbor, 26 Oct 2019 | Modern (2018-2025) event, not 1945 | https://www.dvidshub.net/image/5863327 | DVIDS page licence line: "PUBLIC DOMAIN" (US Navy/DoD work). Page: "This work, USS Indianapolis commissioned, by PO2 Timothy Haggerty, identified by DVIDS, must comply with the restrictions shown on https://www.dvidshu" |
| `dvids_img_5864092` | 10.26.2019 | 1999x1333 (5568x3712) | DVIDS caption: 191026-N-UZ091-1275 BURNS HARBOR, Ind. (Oct. 26, 2019) The crew of the Navy's newest littoral combat ship, USS Indianapolis (LCS 17), brings the ship to life during its commissioning ceremony. LCS 17 is the 19th littoral combat ship to enter the fleet and the ninth of the Freedom-variant. It will be the fourth ship named for Indianapolis, Indiana's capital city. (U.S. Navy photo by Mass Communication Specialist 3rd C | Modern (2018-2025) event, not 1945 | https://www.dvidshub.net/image/5864092 | DVIDS page licence line: "PUBLIC DOMAIN" (US Navy/DoD work). Page: "This work, USS Indianapolis commissioned [Image 8 of 8], by PO2 Timothy Haggerty, identified by DVIDS, must comply with the restrictions shown on http" |
| `dvids_img_5864095` | 10.26.2019 | 2000x1333 (5568x3712) | DVIDS caption: 191026-N-UZ091-1276 BURNS HARBOR, Ind. (Oct. 26, 2019) The crew of the Navy's newest littoral combat ship, USS Indianapolis (LCS 17), brings the ship to life during its commissioning ceremony. LCS 17 is the 19th littoral combat ship to enter the fleet and the ninth of the Freedom-variant. It will be the fourth ship named for Indianapolis, Indiana's capital city. (U.S. Navy photo by Mass Communication Specialist 3rd C | Modern (2018-2025) event, not 1945 | https://www.dvidshub.net/image/5864095 | DVIDS page licence line: "PUBLIC DOMAIN" (US Navy/DoD work). Page: "This work, USS Indianapolis commissioned [Image 8 of 8], by PO2 Timothy Haggerty, identified by DVIDS, must comply with the restrictions shown on http" |
| `dvids_img_5864104` | 10.26.2019 | 2000x1333 (5568x3712) | DVIDS caption: 191026-N-UZ091-0604 BURNS HARBOR, Ind. (Oct. 26, 2019) Notre Dame NROTC Color Guard parades the colors during the commissioning ceremony of USS Indianapolis (LCS 17). LCS 17 is the 19th littoral combat ship to enter the fleet and the ninth of the Freedom variant. It will be the fourth ship named for Indianapolis, Indiana's capital city. (U.S. Navy photo by Mass Communication Specialist 3rd Class Timothy Haggerty) | Modern (2018-2025) event, not 1945 | https://www.dvidshub.net/image/5864104 | DVIDS page licence line: "PUBLIC DOMAIN" (US Navy/DoD work). Page: "This work, USS Indianapolis commissioned [Image 8 of 8], by PO2 Timothy Haggerty, identified by DVIDS, must comply with the restrictions shown on http" |
| `dvids_img_5864184` | 10.26.2019 | 2000x1334 (3223x2149) | DVIDS caption: BURNS HARBOR, Ind. (Oct. 26, 2019) Commanding Officer, Cmdr. Colin Kane (left) assumes command of USS Indianapolis (LCS 17) when directed by reporting senior Adm. Christopher W. Grady, commander, US Fleet Forces Command, during the commissioning ceremony of USS Indianapolis (LCS 17). LCS 17 is the 19th littoral combat ship to enter the fleet and the ninth of the Freedom variant. It will be the fourth ship named for I | Modern (2018-2025) event, not 1945 | https://www.dvidshub.net/image/5864184 | DVIDS page licence line: "PUBLIC DOMAIN" (US Navy/DoD work). Page: "This work, USS Indianapolis commissioned [Image 2 of 2], by PO2 Timothy Haggerty, identified by DVIDS, must comply with the restrictions shown on http" |
| `dvids_img_6291003` | 07.13.2020 | 2000x1331 (4928x3280) | DVIDS caption: Sailors assigned to the Ceremonial Rifle Detail render honors during a memorial wreath laying ceremony at sea aboard the USS Indianapolis (LCS 17). The memorial was held to commemorate the 75th anniversary of the USS Indianapolis (CA-35) sinking near the end of World War II. (U.S. Navy photo by Petty Officer 3rd Class Bea Vang/Released) | Modern (2018-2025) event, not 1945 | https://www.dvidshub.net/image/6291003 | DVIDS page licence line: "PUBLIC DOMAIN" (US Navy/DoD work). Page: "This work, USS Indianapolis (LCS 17) Memorial [Image 2 of 2], by PO1 Jacob Milham, identified by DVIDS, must comply with the restrictions shown on htt" |
| `dvids_img_6291005` | 07.13.2020 | 2000x1331 (4928x3280) | DVIDS caption: Electrician’s Mate 2nd Class Ashley Newman and Mineman 1st Class (SW) Justin Crabtree stand at the ready to ceremoniously set the wreath out to sea to commemorate the 75th anniversary of the USS Indianapolis (CA-35) sinking near the end of World War II. (U.S. Navy photo by Petty Officer 3rd Class Bea Vang/Released) | Modern (2018-2025) event, not 1945 | https://www.dvidshub.net/image/6291005 | DVIDS page licence line: "PUBLIC DOMAIN" (US Navy/DoD work). Page: "This work, 75th anniversary of the USS Indianapolis (CA-35) [Image 2 of 2], by PO1 Jacob Milham, identified by DVIDS, must comply with the restriction" |
| `dvids_img_6673182` | 05.29.2021 | 1999x1333 (5491x3661) | DVIDS caption: INDIANAPOLIS (May 29, 2021) Operations Specialist 1st Class Zachary Coffman, assigned to the Freedom-variant littoral combat ship USS Indianapolis (LCS 17), honors the Portland-class heavy cruiser USS Indianapolis (CA 35) while visiting the ship's memorial in Indianapolis, May 29, 2021.  USS Indianapolis (LCS 17) is homeported at Naval Station Mayport, Fla. (U.S. Navy photo by Mass Communication Specialist 3rd Class  | Modern (2018-2025) event, not 1945 | https://www.dvidshub.net/image/6673182 | DVIDS page licence line: "PUBLIC DOMAIN" (US Navy/DoD work). Page: "This work, USS INDIANAPOLIS (LCS 17) Sailors Honor USS Indianapolis (CA 35) in Wreath-Laying Ceremony [Image 17 of 17], by PO1 Juel Foster, identified" |
| `dvids_img_6673183` | 05.29.2021 | 2000x1333 (6720x4480) | DVIDS caption: INDIANAPOLIS (May 29, 2021) Operations Specialist 1st Class Zachary Coffman, assigned to the Freedom-variant littoral combat ship USS Indianapolis (LCS 17), honors the Portland-class heavy cruiser USS Indianapolis (CA 35) while visiting the ship's memorial in Indianapolis, May 29, 2021.  USS Indianapolis (LCS 17) is homeported at Naval Station Mayport, Fla. (U.S. Navy photo by Mass Communication Specialist 3rd Class  | Modern (2018-2025) event, not 1945 | https://www.dvidshub.net/image/6673183 | DVIDS page licence line: "PUBLIC DOMAIN" (US Navy/DoD work). Page: "This work, USS INDIANAPOLIS (LCS 17) Sailors Honor USS Indianapolis (CA 35) in Wreath-Laying Ceremony [Image 17 of 17], by PO1 Juel Foster, identified" |
| `dvids_img_6673184` | 05.29.2021 | 2000x1333 (6499x4333) | DVIDS caption: INDIANAPOLIS (May 29, 2021) Mineman 2nd Class Shane Cohen, assigned to the Freedom-variant littoral combat ship USS Indianapolis (LCS 17), honors the Portland-class heavy cruiser USS Indianapolis (CA 35) while visiting the ship's memorial in Indianapolis, May 29, 2021.  USS Indianapolis (LCS 17) is homeported at Naval Station Mayport, Fla. (U.S. Navy photo by Mass Communication Specialist 3rd Class Juel Foster/Releas | Modern (2018-2025) event, not 1945 | https://www.dvidshub.net/image/6673184 | DVIDS page licence line: "PUBLIC DOMAIN" (US Navy/DoD work). Page: "This work, USS INDIANAPOLIS (LCS 17) Sailors Honor USS Indianapolis (CA 35) in Wreath-Laying Ceremony [Image 17 of 17], by PO1 Juel Foster, identified" |
| `dvids_img_6673185` | 05.29.2021 | 2000x1333 (6176x4117) | DVIDS caption: INDIANAPOLIS (May 29, 2021) Sailors assigned to the Freedom-variant littoral combat ship USS Indianapolis (LCS 17) lay a wreath at the memorial site of the Portland-class heavy cruiser USS Indianapolis (CA 35) while visiting Indianapolis, May 29, 2021.  USS Indianapolis (LCS 17) is homeported at Naval Station Mayport, Fla. (U.S. Navy photo by Mass Communication Specialist 3rd Class Juel Foster/Released) | Modern (2018-2025) event, not 1945 | https://www.dvidshub.net/image/6673185 | DVIDS page licence line: "PUBLIC DOMAIN" (US Navy/DoD work). Page: "This work, USS INDIANAPOLIS (LCS 17) Sailors Honor USS Indianapolis (CA 35) in Wreath-Laying Ceremony [Image 17 of 17], by PO1 Juel Foster, identified" |
| `dvids_img_6673186` | 05.30.2021 | 2000x1333 (5991x3994) | DVIDS caption: INDIANAPOLIS (May 30, 2021) Chief Operations Specialist Marcos Lucero, assigned to the Freedom-variant littoral combat ship USS Indianapolis (LCS 17), prepares to participate in the Memorial Day celebration prior to the Indianapolis 500, May 30, 2021.  USS Indianapolis (LCS 17) is homeported at Naval Station Mayport, Fla. (U.S. Navy photo by Mass Communication Specialist 3rd Class Juel Foster/Released) | Modern (2018-2025) event, not 1945 | https://www.dvidshub.net/image/6673186 | DVIDS page licence line: "PUBLIC DOMAIN" (US Navy/DoD work). Page: "This work, USS INDIANAPOLIS (LCS 17) Sailors Honor USS Indianapolis (CA 35) in Wreath-Laying Ceremony [Image 17 of 17], by PO1 Juel Foster, identified" |
| `dvids_img_6673188` | 05.30.2021 | 1999x1333 (5655x3770) | DVIDS caption: INDIANAPOLIS (May 30, 2021) Servicemembers greet Indianapolis 500 fans during the speedway’s Memorial Day celebration, May 30, 2021.  The Indianapolis Motor Speedway hosted 135,000 fans at this year’s Indy 500. (U.S. Navy photo by Mass Communication Specialist 3rd Class Juel Foster/Released) | Modern (2018-2025) event, not 1945 | https://www.dvidshub.net/image/6673188 | DVIDS page licence line: "PUBLIC DOMAIN" (US Navy/DoD work). Page: "This work, USS INDIANAPOLIS (LCS 17) Sailors Honor USS Indianapolis (CA 35) in Wreath-Laying Ceremony [Image 17 of 17], by PO1 Juel Foster, identified" |
| `dvids_img_6673189` | 05.30.2021 | 1999x1333 (5964x3976) | DVIDS caption: INDIANAPOLIS (May 30, 2021) Sailors assigned to the Freedom-variant littoral combat ship USS Indianapolis (LCS 17) march in formation alongside other servicemembers during the Indy 500’s Memorial Day celebration, May 30, 2021.  USS Indianapolis (LCS 17) is homeported at Naval Station Mayport, Fla. (U.S. Navy photo by Mass Communication Specialist 3rd Class Juel Foster/Released) | Modern (2018-2025) event, not 1945 | https://www.dvidshub.net/image/6673189 | DVIDS page licence line: "PUBLIC DOMAIN" (US Navy/DoD work). Page: "This work, USS INDIANAPOLIS (LCS 17) Sailors Honor USS Indianapolis (CA 35) in Wreath-Laying Ceremony [Image 17 of 17], by PO1 Juel Foster, identified" |
| `dvids_img_6673190` | 05.30.2021 | 2000x1333 (5723x3815) | DVIDS caption: INDIANAPOLIS (May 30, 2021) Lt. Carter Bowman, assigned to the Freedom-variant littoral combat ship USS Indianapolis (LCS 17), watches the Indianapolis 500 race in the Indianapolis Motor Speedway, May 30, 2021.  USS Indianapolis (LCS 17) is homeported at Naval Station Mayport, Fla. (U.S. Navy photo by Mass Communication Specialist 3rd Class Juel Foster/Released) | Modern (2018-2025) event, not 1945 | https://www.dvidshub.net/image/6673190 | DVIDS page licence line: "PUBLIC DOMAIN" (US Navy/DoD work). Page: "This work, USS INDIANAPOLIS (LCS 17) Sailors Honor USS Indianapolis (CA 35) in Wreath-Laying Ceremony [Image 17 of 17], by PO1 Juel Foster, identified" |
| `dvids_img_7342872` | 07.29.2022 | 1999x1333 (4378x2919) | DVIDS caption: NAVAL STATION MAYPORT, Fla. (July 29, 2022) A wreath rests on the flight deck of the Freedom-variant littoral combat ship USS Indianapolis (LCS 17) during a ceremony held in remembrance of the attack on the Portland-class heavy cruiser USS Indianapolis (CA 35) at Naval Station Mayport, July 29, 2022.  The Indianapolis attack occurred on July 30, 1945, nearly 77 years ago. (U.S. Navy photo by Mass Communication Specia | Modern (2018-2025) event, not 1945 | https://www.dvidshub.net/image/7342872 | DVIDS page licence line: "PUBLIC DOMAIN" (US Navy/DoD work). Page: "This work, USS Indianapolis Hold Remembrance Ceremony [Image 9 of 9], by PO1 Juel Foster, identified by DVIDS, must comply with the restrictions shown" |
| `dvids_img_7342883` | 07.29.2022 | 2000x1334 (3301x2201) | DVIDS caption: NAVAL STATION MAYPORT, Fla. (July 29, 2022) Lt.j.g. Joseph Lupinski and Chief Operations Specialist Marcos Lucero, assigned to the Freedom-variant littoral combat ship USS Indianapolis (LCS 17), prepare to lay the wreath during a ceremony held in remembrance of the attack on the Portland-class heavy cruiser USS Indianapolis (CA 35) at Naval Station Mayport, July 29, 2022. The Indianapolis attack occurred on July 30,  | Modern (2018-2025) event, not 1945 | https://www.dvidshub.net/image/7342883 | DVIDS page licence line: "PUBLIC DOMAIN" (US Navy/DoD work). Page: "This work, USS Indianapolis Hold Remembrance Ceremony [Image 9 of 9], by PO1 Juel Foster, identified by DVIDS, must comply with the restrictions shown" |
| `dvids_img_8052293` | 09.27.2023 | 2000x1331 (2209x1470) | DVIDS caption: 230927-N-YS140-1106  Benicia, CA - Northern California chief petty officer (CPO) selectees pose with Harold Bray, the last USS Indianapolis (CA 35) survivor at his home on Sept. 27, 2023. After the CPO selectees sang Anchors Aweigh, Bray, 96, discussed circumstances related to the Indianapolis sinking including surviving in shark infested waters for five days and his direct contributions to saving the lives of 18 Sai | Modern (2018-2025) event, not 1945 | https://www.dvidshub.net/image/8052293 | DVIDS page licence line: "PUBLIC DOMAIN" (US Navy/DoD work). Page: "This work, Northern California Chief Selects Visit USS Indianapolis Survivor [Image 5 of 5], by CPO John Pearl, identified by DVIDS, must comply with " |
| `dvids_img_9064947` | 05.17.2025 | 2000x1500 (640x480) | DVIDS caption: INDIANAPOLIS (May 17, 2025) – FCC Brian Campbell pays tribute to the crew of USS INDIANAPOLIS (CA 35) at the ships memorial during a namesake visit to Indianapolis, IN. (U.S. Navy photo by Fire Control Chief Petty Officer Brian Campbell/Released.) | Only 640x480 (LOW) | https://www.dvidshub.net/image/9064947 | DVIDS page licence line: "PUBLIC DOMAIN" (US Navy/DoD work). Page: "This work, Indianapolis Namesake Visit May 2025 [Image 13 of 13], by CPO William Farmer, identified by DVIDS, must comply with the restrictions shown " |
| `dvids_img_9232828` | 08.01.2025 | 2000x1250 (6316x3947) | DVIDS caption: 250801-N-OZ224-4634    Sailors assigned to USS Indianapolis (LCS-17) render honors with a 21-gun salute during a ceremony commemorating the 80th anniversary of the USS Indianapolis (CA-35) at Naval Station Mayport, Aug. 1, 2025. The event honored the legacy of the ship’s crew, 879 of whom were lost when the vessel was sunk on July 30, 1945. (U.S. Navy photo by Mass Communication Specialist 1st Class Brandon J. Vinson | Modern (2018-2025) event, not 1945 | https://www.dvidshub.net/image/9232828 | DVIDS page licence line: "PUBLIC DOMAIN" (US Navy/DoD work). Page: "This work, 80th Anniversary of the USS Indianapolis (CA-35), by PO1 Brandon Vinson, identified by DVIDS, must comply with the restrictions shown on ht" |
