#!/bin/sh
# wait for the running map pre-render; re-cut changed segments; blank-film gate (stop on failure); Lemo; maps; all chapters
while pgrep -f "prerender.sh" >/dev/null; do sleep 20; done
python3 segs.py 4 > segs3.log 2>&1
python3 /home/user/ship-channel/tools/qa/blank_segments.py /home/user/ship-channel/videos/uss_cole/full > blank_gate.log 2>&1 || { echo "BLANK GATE FAILED"; exit 1; }
python3 lemo_shots.py > lemo3.log 2>&1
WORKERS=3 sh prerender.sh > prerender2.log 2>&1
HF_WORKERS=3 bash render_all.sh > render_all.log 2>&1
