#!/bin/sh
# v4 chain (10 July 1945 photo kept to 2 uses) (V9/V10 order): shot lists -> map specs -> stale clean -> segments -> BLANK-FILM GATE (stop on failure) -> Lemo -> maps ->
# chapters -> sound -> mix. Detached and resumable: nohup sh chain1.sh > chain1.log 2>&1 &
R=/home/user/ship-channel; V=$R/videos/uss_indianapolis
PRERENDER=0 python3 make_chapters.py > mc4.log 2>&1 || { echo "MAKE_CHAPTERS FAILED"; exit 1; }
(cd $R/templates && for c in c01 c02 c03 c04 c05 c06 c07 c08 c09; do GRADE=none python3 build_chapter.py $V/full/chapter/$c.json --no-media > /dev/null 2>&1 || echo "spec $c failed"; done)
python3 clean_stale.py > clean4.log 2>&1
python3 segs.py 3 > segs6.log 2>&1
python3 $R/tools/qa/blank_segments.py $V/full > blank_gate4.log 2>&1 || { echo "BLANK GATE FAILED"; exit 1; }
python3 lemo_shots.py > lemo6.log 2>&1
WORKERS=3 sh prerender.sh > prerender6.log 2>&1; python3 fix_map_glitch.py > glitch4.log 2>&1
python3 make_chapters.py > mc4b.log 2>&1
HF_WORKERS=3 bash render_all.sh > render_all4.log 2>&1 || { echo "RENDER FAILED"; exit 1; }
python3 sfx_design.py > sfx_design4.log 2>&1 || { echo "SFX DESIGN FAILED"; exit 1; }
python3 sfx.py > sfx4.log 2>&1 || { echo "SFX FAILED"; exit 1; }
OUT=$V/full/uss_indianapolis_full_v4.mp4 python3 mix.py > mix4.log 2>&1 || { echo "MIX FAILED"; exit 1; }
python3 paperwork.py > paperwork4.log 2>&1
echo CHAIN4 DONE
