#!/bin/sh
# wait for the running map pre-render, then: re-cut changed segments, re-run changed Lemo scenes, maps again (changed specs), all chapters
while pgrep -f "prerender.sh" >/dev/null; do sleep 20; done
python3 segs.py 4 > segs3.log 2>&1
python3 lemo_shots.py > lemo3.log 2>&1
WORKERS=3 sh prerender.sh > prerender2.log 2>&1
HF_WORKERS=3 bash render_all.sh > render_all.log 2>&1
