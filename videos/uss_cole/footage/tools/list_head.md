# USS Maine (1889-1912) - footage list

Built 2026-12-07 for the Maine video (launched 1890; blew up in Havana harbour 15 Feb 1898; raised inside an Army Corps of Engineers cofferdam 1911-12; scuttled off Havana 16 Mar 1912). Files sit in `src/` (git-ignored by this folder's `.gitignore`): `src/photos/` (stills, longest side capped at 3840 px, JPEG q90; LoC = the archival TIFF master where one is online, else the largest service JPEG; NARA = the catalog's largest scan; NARA RG 19 ship plans kept up to 8000 px wide for line-art tracing; Commons = original or largest thumbnail; `news_*` = Chronicling America pages at half resolution), `src/film/` (LoC Paper Print / Edison / Biograph films, ProRes 1440x1080 .mov masters, 24 fps). **Clean crops:** `src/photos/<stem>_c.jpg` = the photo cut out of a stereo card (left image) or out of a NARA/LoC mount with colour bars; `footage.json` gives `clean_file`, `clean_px` and, where I set it, `crop` [x0,y0,x1,y1] fractions of the source and `stereo`. Contact sheets: `sheets/<stem>_NN.jpg` (one frame per second, timestamp burned in) and `sheets/overview/`. Machine-readable copy: `footage.json` (Iowa schema: `photos` with stem, group, file, title, url, rights, date, shows, not_shows, source, w, h, res_flag [+ clean_file, crop]; `films` with `windows` [{start,end,shows,note}], `illustrative`; `groups`; `film_groups`). Tools in `tools/` (copied from `videos/uss_iowa/footage/tools/`, no Iowa path left; new: `loc.py`/`loc_get.py` LoC JSON API search and download, `ca_page.py` Chronicling America pages, `commons_tree.py`, `commons_direct.py`, `autocrop.py`/`crop_fixed.py`, `redo.py`; `build_catalog.py` rewritten for the Maine and builds this file from the `meta_[A-I].jsonl`, `nara_*meta.jsonl`, `commons_meta.jsonl`, `loc_films_meta.jsonl`, `overrides.json`, `tools/film_notes.jsonl`, `tools/crops.json`, `tools/cc_authors.json` and this head). **Nothing here is committed.**

**Rights basis.**
- Everything from 1889-1915 is public domain in the US by age (published before 1931). Each LoC record's rights advisory is quoted per item (mostly "No known restrictions on publication."; Bain/American Photo Co./Corps of Engineers album items often "Rights status not evaluated", which for pre-1931 publications still means PD by age; the source and statement are recorded anyway).
- LoC films: Edison / Biograph paper prints deposited for copyright 1897-1903, long expired. **The LoC .mov/.mp4 files carry a MODERN MUSIC SCORE ("Music composed and performed by Andrew Simpson") and an LoC "Preserved by" logo + title card at the head: use the picture only, strip the audio, trim 0:00-0:12 and the end card.**
- NARA stills: `useRestriction` read per record and quoted; all used items `{"status": "Unrestricted"}` (RG 111 Signal Corps 111-SC, RG 77 Engineers 77-RM, RG 19 Bureau of Ships 19-N and plans, RG 127 Marine Corps, RG 42, RG 79, 330-CFD DoD 1995, Carter Library White House photos of Rickover 1977).
- Wikimedia Commons: page read; only CC BY-SA kept for modern photos (Havana monument: CC BY-SA 3.0, author "Escla"; Annapolis foremast: CC BY-SA 4.0, author "Culprit99"): credit required, share-alike.
- **Not used / off limits:** the 2000 Exploramar wreck video, any news or modern documentary footage, Méliès' 1898 "Divers at Work on the Wreck of the Maine" (a staged studio film, not online at LoC; would also be a re-enactment), the Commons Flickr images by NC/ND licences (none taken), postcards of unknown later date.

**Honesty rules (binding "does NOT show").**
- **No photograph or film of the explosion exists.** Every "explosion" image is a print or drawing made afterwards (`loc_98508281` Kurz & Allison, `loc_2003673011`, `nara_505633237`). Label them as artist's impressions.
- The 1898 Edison film `loc_98500970` shows the wreck only from a distance (a launch circling the harbour); the tall A-frame with a flag at 0:42-0:55 is a salvage sheer-legs on a lighter, not the Maine's mast.
- `loc_98500963` "Burial of the Maine victims" is **Key West, 27 Mar 1898**, not Havana. No film of the Havana funeral (17 Feb 1898) was found.
- Several stereographs titled "Maine" show the intact ship before 1898 (`loc_2005675861`) or other places; the 1905-era LoC items titled "U.S.S. Maine" are the NEW battleship Maine (BB-10) and were not downloaded.
- Crew photos are 1895-96 (Detroit Publishing / E. H. Hart): many of these men had left before Feb 1898; never caption them as "the men who died".
- War-fever films (fleet, Brooklyn, Texas, Oregon, Indiana, troops, Daiquirí, Vizcaya) are **ILLUSTRATIVE**: the Maine is in none of them. `loc_98500519` is the Spanish cruiser Vizcaya: never cut it into the Maine wreck beat.
- Fire-room photos are USS Massachusetts 1896 (ILLUSTRATIVE for coal bunkers/stokers).
- Rickover photos are 1977 portraits; his study is 1976.

**Resolution reality.** Films: LoC ProRes 1440x1080 masters (the frame is the 1898 4:3 picture filling 1440x1080; soft, scratched; best windows marked). Stills: LoC TIFF masters 3840 px (Detroit Publishing glass negatives, stereographs, Bain, Corps of Engineers album prints); NARA 111-SC / 19-N / 127-G mounted prints 3840 px (photo itself ~45-60 % of the frame: use `_c` crops). Under 1600 px: LoC film-copy negatives of the Corps of Engineers album (`loc_200271571x`, 1536 px), several stereographs only online at 1536 px, Hart negatives `loc_2016818412`-`16`, `loc_2016818781`/`82` (1024 px max online), `loc_2016795110` (516 px), `nara_174962` (Rickover, 1575). Panoramas (`loc_20076631xx`, `nara_311003283`, `nara_513477`) are native ~700-1000 px tall strips: pan across, do not fill frame. Plans: 7800-8000 px wide.

## Best items for the hook (sharpest, most dramatic, real Maine)

| # | item | why |
|---|---|---|
| 1 | `nara_512947` | the twisted forward superstructure close up, 1898: the most violent wreck photo, sharp (3000 px) |
| 2 | `loc_2016798783` / `loc_2016799341` | Detroit Publishing 1898: mainmast and fighting top over the mangled wreck, Havana behind (3840 px masters) |
| 3 | `nara_405228070` (`_c`) | "View of the USS Maine at sunrise" 16 Feb 1898: the wreck at first light, the morning after |
| 4 | `nara_531001` | the Maine entering Havana 25 Jan 1898 past Morro Castle, boys on the rocks: three weeks before |
| 5 | `loc_2013646054` | "anchored over her grave", Kodak of the afternoon of 15 Feb 1898 (1536 px) |
| 6 | `news_sn85066387_1898-02-16_p1` | San Francisco Call front page 16 Feb 1898: "MAINE DESTROYED IN HAVANA HARBOR" |
| 7 | `nara_300266` | Sigsbee's handwritten telegram draft: "Maine blown up in Havana harbor at nine forty tonight" |
| 8 | `nara_405228086` (`_c`) / `loc_2002715713` | 16 Mar 1912, 5:21 PM: the bow tilts up as she sinks - the last view |
| 9 | `nara_405227745` (`_c`) | the refloated hull under a huge US flag, tugs alongside, 16 Mar 1912 |
| 10 | `loc_98500970` 0:37-0:55 | REAL 1898 FILM: the wreck pile and salvage derrick in Havana harbour (soft) |
| 11 | `loc_98508281` | Kurz & Allison colour lithograph of the explosion (artist's impression: label it) |

## Best for each moment

| moment | items |
|---|---|
| Hook (sharpest) | `nara_512947`, `loc_2016798783`, `nara_405228070_c`, `news_sn85066387_1898-02-16_p1`, film `loc_98500970` 37-55 s |
| The ship before (New York 1895-97) | `loc_2016807864`, `loc_2016816177`, `loc_2016798838` (Brooklyn Bridge), `loc_2016798839`-`41`, `loc_2016795116` (launch 1890), crew `loc_2016806830`, `loc_2016795117` (mess), `loc_2010718456` (the cat Tom) |
| Havana, Jan-Feb 1898 | `nara_531001`, `loc_2003680190`, `nara_494088072`, Sigsbee `loc_2014686714` / `loc_2004669141`, Morro `loc_2016799693`, `loc_2019634860`, film `loc_00694250` 13-45 s |
| Explosion aftermath (Feb-Mar 1898) | `nara_405228070_c` (sunrise 16 Feb), `nara_512947`, `nara_512929`, `loc_2016798783`, `loc_2016799341`, divers `loc_2004682803_c`, `loc_2001699983_c`, `loc_2001699988_c`, court of inquiry `loc_2002715709`, `loc_2016795113`, telegram `nara_300266`, front pages `news_*`; prints `loc_98508281`, `loc_2003673011` (label as art) |
| Funerals 1898-99 | film `loc_98500963` 25-95 s (Key West 27 Mar 1898), `loc_2002707948_c` (Key West), `loc_93504905_c`, Arlington Dec 1899 `loc_2022637220_c`, `loc_2004682801_c`, `loc_2007681670` |
| The wreck rusts 1899-1910 | `loc_2013646058` (1906, Kentucky behind), `loc_2003680303_c`, `loc_95518056_c` (1902 flag), `nara_155823031` (colour slide), `loc_2016794068` (colour), `nara_405228078` (1910) |
| Cofferdam - the water goes down | in order: `loc_2002715716`/`17` (Feb 1911 cylinders), `nara_405228080_c`, `nara_405228082_c`, `loc_2002715711`, `loc_2002715715` (Mar 1911 filling), `nara_405228084_c` / `nara_405227743_c` (16 Jun 1911), `loc_2002715714` (6 Jun "water level -8"), `loc_2007663144`/`45`/`42` panoramas (7-21 Jun), `nara_405228092_c` (21 Jun), `loc_2007663147` (18 Jul), `nara_405228094_c` (2 Aug), `loc_2007663139` (18 Nov), `nara_405223295_c` / `nara_405223297_c` (8 Feb 1912, dry), close-ups `loc_2013646056`, `loc_2013646060`, `loc_2002715710` (captain's cabin) |
| Scuttling 16 Mar 1912 | `nara_405227745_c`, `loc_2013646055`, `loc_2002715712` (under tow), `nara_405228090_c` (crowds), panoramas `loc_2007663141`, `loc_2007663125`, then `loc_2002715713` and `nara_405228086_c` (last view) |
| Washington funeral 23 Mar 1912 | `nara_513477` (panorama), `loc_2007678661`, `loc_2016863602` |
| Memorials today | Arlington mast colour `nara_6491198`, `loc_va1847`; dedication 1915 `loc_hec2008002531`, `loc_2016866395`; Annapolis foremast `cm_USS_Maine_Foremast_USNA_20180915`; Havana `cm_Monumento_a_las_v_ctimas_del_Maine_La_Habana` (eagle gone); New York 1913 `loc_2014692356`, `loc_2014693081`; Rickover `nara_174343` |
| Plans for line art | `nara_6039420` (outboard profile + deck plan), `nara_167817746` (longitudinal elevation), `nara_100382239` (profile), `nara_76605518` (coal bunkers), `nara_86752212` (forward 6-in magazine), `nara_86752216` (bunker capacity), `nara_86751969` (main deck), `nara_78118023` (hold) |

## Gaps (no free source found)
- **Any photo or film of the explosion itself**: none exists. Only prints.
- **Film of the 1911-12 raising or the scuttling**: none found at LoC or NARA online (searched "Maine" 1911-12 films; LoC film hits are all 1898-99). The scuttling exists only as stills (NARA 111-SC, LoC Corps album, American Photo Co. panoramas).
- **Film/photos of the Havana funeral of 17 Feb 1898**: none found (Commons "Lying in state of USS Maine dead, Havana, 17 Feb 1898" = LoC cph.3c05468, 1626 px, not downloaded because Commons answered 429; fetch from LoC by hand).
- **Recovered remains / caskets in Havana 1912**: no photo found; only the Washington funeral (`nara_513477`, `loc_2007678661`, `loc_2016863602`).
- **The frames with painted numbers** (the 1911 Vreeland board): not identified in this set; look at `nara_405223295_c`, `loc_2013646056` closely.
- **Chart of Havana harbour**: not downloaded (LoC Geography & Map has 1898 charts; search `loc.py search "Havana harbor chart" --fa "online-format:image"`).
- **Commons blocked (HTTP 429) for most of this run**: not fetched: Malecón 18 (CC BY-SA 3.0), the PD Arlington ANC Flickr photos (`File:USS Maine Mast Memorial (19586007365).jpg`, 7360 px), Columbus Circle monument today, colour 1898 "USS Maine entering Havana Harbor" (Munsey's, 6085 px). `tools/commons_direct.py` can get them later.
- **Méliès "Divers at work on the wreck of the Maine" (1898)**: a staged reconstruction; not used.
