# USS Indianapolis (CA-35): Lemo scene library

Built after `videos/uss_cole/lemo/` (same structure). Each `indy-*/scene.js` is wrapped into `index.html` by `python3 build_pages.py`
(it also copies `common/acr1.js` and the fonts into every scene). Run it after editing any scene or the ship module.

- Render: `node /home/user/lemomo-ai/lemo-opuscar/core/render/video.mjs indy-<scene> --fps 30 --workers 3 --q "p=<urlencoded json>" --out x.mp4`
- One still: `node still.mjs indy-<scene> '<json>' <t> out.jpg`
- Frame check (QUALITY_SYSTEM 2a point 10): `node framecheck.mjs [job names]` reads `framecheck/jobs.json`, writes 3+ stills per job
  and `framecheck/REPORT.txt` (overlaps, off-frame, bottom 10 %, top-right corner). Last run (2026-12-08): 43 jobs (19 library examples + 24 `pick_mXX` jobs = the picked decision-sheet looks), 0 problems.
- **Every example JSON below is a job in `framecheck/jobs.json`** (the `p` object). Times are seconds from the shot start; "@word"
  times are resolved upstream, scenes take numbers. Every scene exposes `window.DUR`, `window.render(t)`, `window.TEXTS(t)`, `window.EV`.
- Assets (`bg.jpg`, `img0..4.jpg`) are copied into the scene folder per job (git-ignored). The framecheck used stand-in frames from
  the NARA/DVIDS films; the real shot list must supply the right photos.
- Style: Oswald 700 (`IB`) / 500 (`JM`), Liberation Serif italic (`SI`) only for real quotations; navy / abyss / cyan / ice / steel,
  red #D9572B for the one point, paper #F4F1EA; no gold/yellow; labels >= 28 px; title band top-left; nothing in the bottom 10 % or
  top-right corner. No people, sharks, bodies or wreck imagery are drawn anywhere.

## The ship module `common/acr1.js`

Portland-class heavy cruiser, 1945, SCHEMATIC from published figures (610 ft overall, 66 ft beam, ~24 ft draught). Seen from
**starboard, bow to the RIGHT**: `screen x = x0 + x * s` (x = feet from the stern, y = feet above the waterline).
Exports (same names as the Cole module): `C, L, params, clamp, seg, eo, eio, lerp, theme, sheet, T, setHalo, pline, HULL, TURRETS,
turretGeom, turretCentre, GUNS5, CARGO, HITS, HOLE, hit, xf, pt, profile, SILHOUETTE, ROOMS, cutaway, hole`.

- Drawn: raked stem with sheer, forecastle break aft (x 200), turrets 1 (x 495) and 2 (x 452, superfiring) forward and 3 (x 140)
  aft facing aft, bridge + tripod foremast with director, two funnels (x 339, 297), boat deck with three single 5-inch mounts,
  hangar (x 210-248), catapult and crane, tripod mainmast (x 203), after deckhouse.
- `HITS` (APPROXIMATE): `t1` x 570 (bow, ~frame 10), `t2` x 398 (further aft: amidships-forward, under the forward part of the bridge,
  near a fuel tank and the forward magazine; moved from x 440 / turret 2 after the 2026-12-08 critics).
- Kamikaze, 31 March 1945: hit her PORT quarter, aft. Every drawing is a starboard view, so label it "PORT QUARTER, AFT (THE HIDDEN
  SIDE)", never "starboard". `through()` marks the deck entry with a ring, not an X.
- `CARGO` (APPROXIMATE): `crate` hangar x 228; `canister` officer's cabin x 385 (under the bridge; the exact cabin location is not
  verified: the label says only "officer's cabin").
- `ROOMS` (APPROXIMATE, for explanation only): bow, berth (forward berthing), fuel, mag (forward magazines), fuel2, boiler, engine,
  magaft, cabin, hangar.
- `profile(..., {tilt, pivot, roll, sink})`: bow-down pitch in degrees about a pivot, roll (0..1 squashes heights as she rolls toward
  the viewer), sink in feet. `hl` paints parts red: 'turrets' | 'turret1..3' | 'funnels' | 'hangar' | 'bridge' | 'catapult' | 'guns5'.

## Scenes

### 1. indy-plan: profile with callouts
Shows: the starboard profile drawing on; callouts on their words (`cargo: 'crate' | 'canister'` places them at CARGO; leaders stop below
the label block and can turn with `dx` + `elbow` so they never cut a sub-label or run up a mast); red hit points
or torn holes at `t1`/`t2`; optional red part (`hl`); a 610 FT scale bar; push-in to `fx` (ship feet).
Params: `dur, theme, title, kicker, draw, hl, hl_at, callouts [{text, sub, x, y | cargo, at, up, red, dx, elbow}], hits [{id, at, text, sub, hole}], zoom, zoom_at, fx, fy, scale {at, text}`.
Examples: `plan_cargo`, `plan_hits`.
```json
{"dur": 5, "draw": 1.2, "callouts": [{"cargo": "crate", "at": 1.4, "up": 260}, {"cargo": "canister", "at": 2.6, "up": 150}]}
```
Does not show: interior, the bomb parts themselves, exact cabin; hit sizes are illustrative.

### 2. indy-cut: cutaway, hits and flooding forward
Shows: ghost profile, compartments, holes tearing open (`holes`), rooms lit red (`lit`), cyan water rising (`flood`), room labels.
Params: `dur, theme, title, kicker, lit [{id, at, v}], labels [{id, at, text, red, dx, dy}], flood [{id, at, dur, to}], holes [{id, at, dur, text, dx, dy}], zoom, zoom_at, fx, ghost, draw, only`.
Example: `cut_flood`.
```json
{"dur": 6, "zoom": 1.6, "zoom_at": -2, "fx": 470, "holes": [{"id": "t1", "at": 0.6, "text": "TORPEDO 1"}, {"id": "t2", "at": 1.4, "text": "TORPEDO 2"}],
 "lit": [{"id": "bow", "at": 0.7}, {"id": "fuel2", "at": 1.5}, {"id": "mag", "at": 1.6}],
 "flood": [{"id": "bow", "at": 1.0, "dur": 2.5}, {"id": "fuel2", "at": 1.8, "dur": 2.5}, {"id": "mag", "at": 2.0, "dur": 2.5}],
 "labels": [{"id": "mag", "at": 2.6, "text": "MAGAZINE", "red": true}, {"id": "fuel2", "at": 2.9, "text": "FUEL TANKS"}, {"id": "bow", "at": 3.2, "text": "BOW TORN AWAY"}]}
```
Does not show: fire, explosion, people below decks; compartments are not from a plan (kicker says POSITIONS APPROXIMATE).

### 3. indy-sink: the 12 minutes
Shows: profile on a dark sea, both holes at minute 0, a clock bar 0..12 MIN with a running ship's clock (from `clock0`), the ship
settling, rolling, bow down and stern up, then under (faint ghost below the surface, rings on the water); one caption at a time on
its minute (right side), red only for the hits and GONE.
Params: `dur, title, kicker, t0, t1 (the 12 minutes run t0..t1), minutes, clock0, labels [{min, text, sub, red, short}], holes, pose [[min, tiltDeg, roll, sinkFt]...]`.
The clock bar sits low (y 900) on a see-through plate; the under-water ghost stops above it; `short` labels each dot on the bar.
Example: `sink_timeline`.
```json
{"dur": 6, "t0": 0.4, "t1": 5.4, "clock0": "00:14", "labels": [{"min": 0, "text": "00:14 · TWO TORPEDO HITS", "red": true}, {"min": 4, "text": "LISTING TO STARBOARD"}, {"min": 9, "text": "BOW DOWN, STERN RISING"}, {"min": 12, "text": "≈12 MIN · GONE", "red": true}]}
```
Does not show: people, rafts, propellers turning, fire, the wreck. The pose curve is illustrative, not a reconstruction.

### 4. indy-route: Pacific chart (dateline-safe)
Shows: paper chart, Natural Earth 1:50m land + 1:10m minor islands (public domain; Pacific subset in `indy-route/land.json`),
Pacific-centred (west longitudes are shifted +360; pass ordinary lon values). Dashed navy track (red only with `red: true`) with a ship
marker, pins with dates, `xs` = the sinking point as a navy ring with a cyan core (never a red X: red never marks the dead), dashed
steel ghost legs, optional camera drift `view0 -> view1`.
Params: `dur, title, kicker, route + draw | tracks [{pts, at, dur, ghost, marker, red}], pins [{lon, lat, text, sub, at, red, dx, dy, align}], xs [...], notes [{text, sub, x, y, at, red, align, size}], view0 {lon, lat, ppd}, view1, v_at, v_dur`.
Examples: `route_voyage` (San Francisco -> Pearl Harbor -> Tinian -> Guam, view lon 178 / ppd 14.5 = about 112°E..116°W),
`route_leg` (Guam -> X at 12°02'N 134°48'E -> ghost leg to Leyte, "DUE AT LEYTE 31 JULY").
```json
{"dur": 6, "title": "GUAM TO LEYTE, ALONE", "view0": {"lon": 135, "lat": 12, "ppd": 68},
 "tracks": [{"pts": [[144.75, 13.45], [134.8, 12.03]], "at": 0.5, "dur": 2.4}, {"pts": [[134.8, 12.03], [125.2, 10.9]], "at": 3.4, "dur": 1.2, "ghost": true}],
 "pins": [{"lon": 144.75, "lat": 13.45, "text": "GUAM", "sub": "SAILED 28 JULY", "at": 0.2, "align": "right", "dy": -56}, {"lon": 125.2, "lat": 10.9, "text": "DUE AT LEYTE 31 JULY", "at": 3.9, "dy": 60}],
 "xs": [{"lon": 134.8, "lat": 12.03, "text": "SUNK 30 JULY", "sub": "≈12°02′N 134°48′E", "at": 2.9, "dy": 40}]}
```
Does not show: the real track (straight legs between ports); equirectangular, not a nautical projection. Dates in the examples
must be checked against the fact sheet before use.

### 5. indy-top: the attack from above (night chart)
Shows: north-up night chart (or `theme: 'paper'`), her straight dashed track heading west, top-view hull moving, I-58 to the north
(her starboard side), a spread of six torpedo tracks (all steel/ice); the `hits` indices reach her starboard side forward and only the
two hit points are red (`spread.hit_text` labels them under the moving hull), the rest run on; optional ghost zigzag labelled "ZIGZAG (NOT IN USE THAT NIGHT)".
Params: `dur, theme, title, kicker, track_at, ship {x0, x1, at, dur}, sub {x, y, at, text, sub} | null, spread {at, dur, fan [u ft], hits [i], text} | null, zigzag {at, text, x, y, align} | null, labels [...]`.
Examples: `top_spread`, `top_zigzag`.
```json
{"dur": 5, "title": "ZIGZAG: A STEERING PATTERN", "spread": null, "sub": null, "ship": {"x0": 1500, "x1": 1200, "at": 0, "dur": 5}, "zigzag": {"at": 0.6}, "labels": [{"text": "USS INDIANAPOLIS", "sub": "STRAIGHT COURSE", "x": 1350, "y": 560, "at": 0.3}]}
```
Does not show: true range (about 1,500 m) or angles; NOT TO SCALE in the kicker. Two hits drawn (the published count).

### 6. indy-count: memorial count
Shows: one small mark per man (1,195) over a dimmed moving photo (`bg.jpg`), then phases by group (scattered, not blocks): ALL ice
-> the ≈300 who went down dim to steel -> the ≈900 in the water lit cyan -> only the 316 survivors stay lit in ice. Never red.
Params: `dur, bg, n, down, saved, at, rate, phases [{at, show: 'all'|'down'|'water'|'saved', big, sub, big_red}], title, kicker`.
Example: `count_memorial` (default phases).
```json
{"dur": 8, "n": 1195, "down": 300, "saved": 316, "phases": [{"at": 0.3, "show": "all", "big": "1,195", "sub": "ABOARD"}, {"at": 2.4, "show": "down", "big": "≈300", "sub": "WENT DOWN WITH HER"}, {"at": 4.2, "show": "water", "big": "≈900", "sub": "IN THE WATER"}, {"at": 6.0, "show": "saved", "big": "316", "sub": "SURVIVED"}]}
```
Does not show: individual names; which mark is which man is arbitrary.

### 7. indy-bars: days in the water
Shows: paper sheet over a dimmed photo, a DAY 1..5 grid with dates, bars from day `from` to `to` that grow on their words, a red
single marker (SPOTTED BY CHANCE, 2 AUG), short labels above the bars.
Params: `dur, bg, title, kicker, src, sheet_h, days [{label, sub}] | max + ticks, items [{label, sub, from, to, soft, at, dur, hero, marker}]`
(`soft` = the value where the bar starts to fade out: no hard edge for "close to 900" or "a few days").
Example: `bars_days` (default items).
Does not show: hour-exact timings (kicker says TIMES APPROXIMATE).

### 8. indy-board: evidence board
Shows: up to three cards over a dimmed moving photo; the camera moves card to card; kinds `text` (Oswald: charges, facts),
`quote` (serif: real quotations only), `number`; stamps (`stamp_red: false` = ink NOT GUILTY, default red GUILTY); optional verdict.
Params: `dur, bg, head, head_red, kicker, wide_at, cards [{tag, at, kind, lines[], small, stamp, stamp_at, stamp_red, strike, red}], verdict, verdict_at, verdict_red`
(`wide_at`: without a verdict, the camera pulls back so all cards are on screen together).
Examples: `board_court` (court-martial Dec 1945, two charges + witness Hashimoto), `board_warning` (ULTRA, captain not told, not
reported missing, verdict NOBODY CAME). Card wording and sources in the examples are placeholders to fact-check.

### 9. indy-case: case file
Shows: one card per shot (`focus`), its own photo (`img<i>.jpg`, halftone) left, tag/date/lines right, a dated strip, a stamp
(e.g. EXONERATED), over the same photo blurred and dimmed.
Params: `dur, focus, from, slide, at, stamp, stamp_at, stamp_red, title, kicker, strip, cards [{date, tag, lines[], red, quote, small, cap}]`
(`strip: false` drops the dated strip for a single-date card). Never a red EXONERATED stamp: quote the law instead.
Example: `case_record` (Oct 2000 Public Law 106-398 -> July 2001 Navy letter).

### 10. indy-tele: telestrator timeline
Shows: an ice timeline line over a real photo (`bg.jpg`, dimmed by `dim`, with a dark `band` behind the text), dates as DOTS (never
crosses: an X reads as crossed out) with big years and short labels (string or list of lines, `quote` serif lines, `sub`), a `note` line, `even` spacing + `alt`
staggered labels for 8 dates, optional red bracket (`span`, item indices when `even`), optional pen circle.
Params: `dur, bg, title, ph, y0, y1, even, alt, yfs, lfs, dim, band, line, note {text, at, red, size, y}, items [{year, text, label, quote, sub, at, red}], span {from, to, at, text}, circle {cx, cy, rx, ry, at}`.
Example: `tele_years` (1945, 1968, 1975, 1996, 2000, 2001, 2017, 2026; span 0..5 "56 YEARS").

### 11. indy-light: light table roadmap
Shows: three photo cards (img0..2) on a backlit table, red pen ticks on their words, optional lean toward one card.
Params: `dur, cards [{label, cap}], ticks [..] | tk0..tk2, focus, title, kicker`.
Example: `light_roadmap` (A SECRET CARGO / A WARNING THAT NEVER ARRIVED / A SCHOOLBOY'S PROJECT; captions are placeholders).

### 12. indy-eras: the I-58 view
Shows: night sea under drifting cloud; the moon comes out on its word, the horizon lifts, a moon path on the water; the dark
Portland-class silhouette (starboard, bow right) on the horizon; labels; `periscope: true` = round field with reticle and sway.
Params: `dur, title, kicker, moon {at, dur, x, y}, ship {x, s, drift, at}, labels [{text, sub, at, x, y, align, red, size}], periscope, bob`.
Examples: `eras_moon`, `eras_periscope`.
Does not show: the real sky that night, I-58 itself, torpedoes.

### 13. indy-depth: depth cutaway
Shows: navy drafting sheet, depth axis to scale (0..20,000 ft), the schematic profile at the surface (line art, NOT the wreck), a
red dashed drop to a red point on the floor (≈18,000 FT · 5,500 M), dashed comparisons (Titanic 12,500 ft), "FOUND AUG 2017 / WAR
GRAVE, PROTECTED BY LAW", "FLOOR OF THE PHILIPPINE SEA".
Params: `dur, title, kicker, depth_ft, axis_ft, depth_text, depth_sub, draw_at, drop {at, dur}, comps [{ft, text, sub, at}], found {at, text, sub}, floor_text, ship_x`.
Example: `depth_floor` (defaults). Does not show: any wreck imagery or wreck shape.

### 14. indy-scale: scale sheet (optional)
Shows: items to one scale on a foot ruler: `door` (human-scale stand-in, no drawn people), `canister`, `box` (crate, w x h ft),
`shell8`, `car`.
Params: `dur, theme, items [{kind, w, h, label, sub, at, red}], ftpx, gap, title, kicker, big, big_at`.
Example: `scale_cargo`. The crate (15 x 5 ft) and canister (≈1.7 x 2 ft) sizes are PLACEHOLDERS: confirm with the fact sheet.
