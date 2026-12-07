#!/bin/sh
node framecheck.mjs > framecheck4.log 2>&1
python3 segs.py 4 > segs6.log 2>&1
python3 /home/user/ship-channel/tools/qa/blank_segments.py /home/user/ship-channel/videos/uss_cole/full > blank_gate4.log 2>&1 || { echo "BLANK GATE FAILED"; exit 1; }
python3 lemo_shots.py > lemo6.log 2>&1
WORKERS=3 sh prerender.sh > prerender5.log 2>&1
HF_WORKERS=3 bash render_all.sh > render_all4.log 2>&1 || { echo "RENDER FAILED"; exit 1; }
python3 sfx.py > sfx4.log 2>&1
OUT=/home/user/ship-channel/videos/uss_cole/full/uss_cole_full_v4.mp4 python3 mix.py > mix4.log 2>&1
echo CHAIN4 DONE
