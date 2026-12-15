#!/bin/sh
# critic r1 fix round: specs, segments (label fit), blank gate, lemo, maps, all chapters, sound, mix, paperwork
R=/home/user/ship-channel; V=$R/videos/uss_yorktown
PRERENDER=0 python3 make_chapters.py > mc4.log 2>&1 || { echo "MAKE_CHAPTERS FAILED"; exit 1; }
(cd $R/templates && for c in c01 c02 c03 c04 c05 c06 c07 c08 c09; do GRADE=none python3 build_chapter.py $V/full/chapter/$c.json --no-media > /dev/null 2>&1 || echo "spec $c failed"; done)
python3 clean_stale.py > clean4.log 2>&1
python3 segs.py 4 > segs5.log 2>&1
python3 $R/tools/qa/blank_segments.py $V/full > blank_gate4.log 2>&1 || { echo "BLANK GATE FAILED"; cat blank_gate4.log | tail -3; exit 1; }
python3 lemo_shots.py > lemo5.log 2>&1
WORKERS=3 sh prerender.sh > prerender8.log 2>&1
echo "$(date +%T) parts done"
HF_WORKERS=3 bash render_all.sh > render_all4.log 2>&1 || { echo "RENDER FAILED"; exit 1; }
python3 sfx_design.py > sfx_design4.log 2>&1 || { echo "SFX DESIGN FAILED"; exit 1; }
python3 sfx.py > sfx4.log 2>&1 || { echo "SFX FAILED"; tail -3 sfx4.log; exit 1; }
OUT=$V/full/uss_yorktown_full_v2.mp4 python3 mix.py > mix4.log 2>&1 || { echo "MIX FAILED"; exit 1; }
python3 paperwork.py > paperwork4.log 2>&1
echo "$(date +%T) CHAIN4 DONE"
