#!/bin/sh
# verify fix round (v3): specs, segments (label fit), blank gate, lemo, maps, all chapters, sound, mix, paperwork
R=/home/user/ship-channel; V=$R/videos/uss_yorktown
PRERENDER=0 python3 make_chapters.py > mc5.log 2>&1 || { echo "MAKE_CHAPTERS FAILED"; exit 1; }
(cd $R/templates && for c in c01 c02 c03 c04 c05 c06 c07 c08 c09; do GRADE=none python3 build_chapter.py $V/full/chapter/$c.json --no-media > /dev/null 2>&1 || echo "spec $c failed"; done)
python3 clean_stale.py > clean5.log 2>&1
python3 segs.py 4 > segs6.log 2>&1
python3 $R/tools/qa/blank_segments.py $V/full > blank_gate5.log 2>&1 || { echo "BLANK GATE FAILED"; cat blank_gate5.log | tail -3; exit 1; }
python3 lemo_shots.py > lemo6.log 2>&1
WORKERS=3 sh prerender.sh > prerender9.log 2>&1
echo "$(date +%T) parts done"
HF_WORKERS=3 bash render_all.sh > render_all5.log 2>&1 || { echo "RENDER FAILED"; exit 1; }
python3 sfx_design.py > sfx_design5.log 2>&1 || { echo "SFX DESIGN FAILED"; exit 1; }
python3 sfx.py > sfx5.log 2>&1 || { echo "SFX FAILED"; tail -3 sfx5.log; exit 1; }
OUT=$V/full/uss_yorktown_full_v3.mp4 python3 mix.py > mix5.log 2>&1 || { echo "MIX FAILED"; exit 1; }
python3 paperwork.py > paperwork5.log 2>&1
echo "$(date +%T) CHAIN5 DONE"
