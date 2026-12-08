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
- **Commons files picked but NOT fetched (HTTP 429 rate limit, fetch by hand later):** NH 53231 (in a Pacific harbour 1944), NH 83607 (off San Francisco 1 May 1944), 'shelling Saipan June 1944', 'underway in 1944 (port)', NH 73857 (USS Ringness 1946), 'Little Boy target case and gun tube', 'B-29s Landing on Tinian 1944', 'Agnew 509thHQ', 'Deak Parsons supervises loading of Little Boy into Enola Gay'. Their licence checks are in `scratch/commons_info.jsonl` (all PD).
- **Not reviewed shot by shot:** `ia_NPC_4955` (Spruance on Saipan; no overview made) and the tails (after ~4:15) of the long NARA reels - noted per film.
