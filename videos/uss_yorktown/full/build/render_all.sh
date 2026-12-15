#!/usr/bin/env bash
# Build + render every chapter (SBR full/build/render_all.sh chain: templates/build_chapter.py GRADE=none, HyperFrames 0.8.188,
# 30 fps, standard). Detached and resumable:  nohup bash build/render_all.sh > build/render_all.log 2>&1 &
# Before each chapter: regenerate the chapter JSONs with the pre-rendered maps swapped in (make_chapters.py, PRERENDER=1) and wait
# until every clip the chapter uses exists (segments are cut in parallel by segs.py / lemo_shots.py / prerender.sh).
# A chapter is skipped when chapter/render_cNN.mp4 exists with an unchanged stamp; renders go to .part files first. FORCE=1 re-renders.
set -uo pipefail
B="$(cd "$(dirname "$0")" && pwd)"; FULL="$B/.."; ROOT="$(cd "$FULL/../../.." && pwd)"
KEYS="${*:-c01 c02 c03 c04 c05 c06 c07 c08 c09}"
export NODE_PATH="$(npm root -g)"
for k in $KEYS; do
  J="$FULL/chapter/$k.json"; OUT="$FULL/chapter/render_$k.mp4"; W="$FULL/chapter/work/$k"
  while :; do
    (cd "$B" && python3 make_chapters.py > /dev/null) || { echo "make_chapters failed"; exit 1; }
    miss=$(python3 - "$J" <<'PY'
import json, os, sys
j = sys.argv[1]; c = json.load(open(j)); d = os.path.join(os.path.dirname(j), c["clips_dir"])
m = [s["id"] for s in c["shots"] if s["template"] == "three_scene" or ((s.get("clip") or {}).get("file") and not os.path.exists(os.path.join(d, s["clip"]["file"])))]
print(" ".join(m))
PY
)
    [ -z "$miss" ] && break
    echo "$(date +%T) $k waiting for: $miss"; sleep 60
  done
  STAMP=$(python3 - "$J" <<'PY'
import json, os, sys, hashlib
j = sys.argv[1]; c = json.load(open(j)); d = os.path.join(os.path.dirname(j), c["clips_dir"]); h = hashlib.md5(open(j, "rb").read())
for s in c["shots"]:
    f = (s.get("clip") or {}).get("file")
    if f: p = os.path.join(d, f); h.update((f + str(os.path.getsize(p)) + str(int(os.path.getmtime(p)))).encode())
print(h.hexdigest())
PY
)
  if [ "${FORCE:-0}" != "1" ] && [ -f "$OUT" ] && [ "$(cat "$OUT.stamp" 2>/dev/null)" = "$STAMP" ]; then echo "$(date +%T) skip $k (done)"; continue; fi
  echo "$(date +%T) build $k"
  (cd "$ROOT/templates" && GRADE=none python3 build_chapter.py "$J" > "$FULL/chapter/build_$k.log" 2>&1) || { echo "BUILD FAILED $k"; tail -3 "$FULL/chapter/build_$k.log"; exit 1; }
  node "$ROOT/templates/check_safe_text.js" "$W/index.html" 0.5 > "$FULL/chapter/safe_$k.txt" 2>&1; echo "  safe-text $k: $(tail -1 "$FULL/chapter/safe_$k.txt")"
  rm -rf /tmp/hyperframes-extract-cache-*; rm -f "$OUT.part.mp4"; ok=0
  for try in 1 2; do
    (cd "$W" && npx -y hyperframes@0.8.188 render --fps 30 --quality standard --workers ${HF_WORKERS:-3} --output "$OUT.part.mp4" > "$FULL/chapter/render_$k.log" 2>&1) && { ok=1; break; }
    echo "  render $k try $try failed: $(grep -m1 -E 'Low disk|Failed|Error' "$FULL/chapter/render_$k.log")"; rm -rf /tmp/hyperframes-extract-cache-* "$OUT.part.mp4"
  done
  [ $ok = 1 ] || { echo "RENDER FAILED $k"; exit 1; }
  rm -rf "$W/assets/clips"; mv "$OUT.part.mp4" "$OUT" && echo "$STAMP" > "$OUT.stamp"
  echo "$(date +%T) done $k $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT") s"
done
echo "$(date +%T) ALL CHAPTERS DONE"
