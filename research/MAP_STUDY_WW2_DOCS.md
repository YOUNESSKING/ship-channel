# How WW2 documentaries use maps (study 2026-12-03, owner: "look how World War documentaries use maps")

Watched with vidIQ (50 credits): Real Time History "The Biggest Naval Battle in History: Leyte Gulf 1944" (LA-sBbMopEM, 1.1M views,
maps by GEOlayers3/MapTiler) and TimeGhost "Week 270 - Battle of Leyte Gulf" (FstzP5LLub4, dedicated map animator).

What they do (both):
- Base: real satellite relief, desaturated, fine grain, dark vignette (RTH); or a nautical chart with a lat/long grid (TimeGhost).
- Camera: medium tilt (RTH 3D) or top-down; slow push-in when the narration names a place, pull-back for the big picture.
- Fleets as SYMBOLS, not models: blue diamond = US, red triangle = Japan; one colour per side, always.
- Title banner top-left on every map: event name + date + clock time ("BATTLE OFF SAMAR, CA. 08:30, 25 OCTOBER 1944").
- Tracks draw on in sync with the words; dashed for courses/decoys, arrows at the head; distance labels on lines ("2,500 km").
- Pulsing rings on the target; commander portrait badge on his fleet (TimeGhost); locator inset map (TimeGhost).
- Losses: sink markers / crossed-out icons the moment the narration says it.
- Maps hold 15-70 s there (presenter-led); we keep our 6 s cap, so each map shot shows ONE move.

Our kit (templates/lib/scenes/map_flight.js + style.css .pin3d.*): opts.film {grain, vignette}, opts.rings, opts.dashed,
pin classes banner / sym us / sym jp / badge (portrait) / dist / place / inset. Colours: US #3f8fe0, Japan #D9572B (brand red), no gold.
Preview: scratchpad docmap.py (owner sample frames DOCMAP_*.jpg).
