#!/bin/sh
# v1 render chain after the pre-render critic pass: wait for the first segs run, map specs, stale clean, segments, BLANK-FILM GATE,
# Lemo scenes, maps, chapters, sound, mix, paperwork. Resumable: sh chain2.sh > chain2.log 2>&1
R=/home/user/ship-channel; V=$R/videos/uss_yorktown
until grep -q SEGS_DONE $V/full/segs.log 2>/dev/null; do sleep 30; done
PRERENDER=0 python3 make_chapters.py > mc2.log 2>&1 || { echo "MAKE_CHAPTERS FAILED"; exit 1; }
(cd $R/templates && for c in c01 c02 c03 c04 c05 c06 c07 c08 c09; do GRADE=none python3 build_chapter.py $V/full/chapter/$c.json --no-media > /dev/null 2>&1 || echo "spec $c failed"; done)
python3 clean_stale.py > clean2.log 2>&1
python3 segs.py 4 > segs4.log 2>&1
python3 $R/tools/qa/blank_segments.py $V/full > blank_gate2.log 2>&1 || { echo "BLANK GATE FAILED"; exit 1; }
echo "$(date +%T) segments + blank gate ok"
python3 lemo_shots.py > lemo4.log 2>&1
echo "$(date +%T) lemo done: $(grep -c FAIL lemo4.log) fails"
WORKERS=3 sh prerender.sh > prerender4.log 2>&1
echo "$(date +%T) maps done"
python3 make_chapters.py > mc2b.log 2>&1
HF_WORKERS=3 bash render_all.sh > render_all2.log 2>&1 || { echo "RENDER FAILED"; exit 1; }
python3 sfx_design.py > sfx_design2.log 2>&1 || { echo "SFX DESIGN FAILED"; exit 1; }
python3 sfx.py > sfx2.log 2>&1 || { echo "SFX FAILED"; exit 1; }
OUT=$V/full/uss_yorktown_full_v1.mp4 python3 mix.py > mix2.log 2>&1 || { echo "MIX FAILED"; exit 1; }
python3 paperwork.py > paperwork2.log 2>&1
echo "$(date +%T) CHAIN2 DONE"
