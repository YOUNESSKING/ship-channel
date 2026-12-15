#!/bin/sh
# second render pass (chapters whose maps changed are re-rendered by stamp), then sound, mix, paperwork
R=/home/user/ship-channel; V=$R/videos/uss_yorktown
HF_WORKERS=3 bash render_all.sh > render_all3.log 2>&1 || { echo "RENDER FAILED"; exit 1; }
python3 sfx_design.py > sfx_design3.log 2>&1 || { echo "SFX DESIGN FAILED"; exit 1; }
python3 sfx.py > sfx3.log 2>&1 || { echo "SFX FAILED"; tail -3 sfx3.log; exit 1; }
OUT=$V/full/uss_yorktown_full_v1.mp4 python3 mix.py > mix3.log 2>&1 || { echo "MIX FAILED"; exit 1; }
python3 paperwork.py > paperwork3.log 2>&1
echo "$(date +%T) CHAIN3 DONE"
