#!/usr/bin/env bash
# Render the 2 test chapters (same chain as full/build/render_all.sh: GRADE=none, HyperFrames 0.8.188, 30 fps, standard).
set -uo pipefail
T3="$(cd "$(dirname "$0")/.." && pwd)"; ROOT="$(cd "$T3/../../.." && pwd)"; export NODE_PATH="$(npm root -g)"
for k in ${*:-c01 c02}; do
  echo "$(date +%T) build $k"; (cd "$ROOT/templates" && GRADE=none python3 build_chapter.py "$T3/chapter/$k.json" > "$T3/chapter/build_$k.log" 2>&1) || { echo BUILD FAILED $k; exit 1; }
  rm -rf /tmp/hyperframes-extract-cache-*; OUT="$T3/chapter/render_$k.mp4"
  ok=0; for try in 1 2; do (cd "$T3/chapter/work/$k" && npx -y hyperframes@0.8.188 render --fps 30 --quality standard --output "$OUT.part.mp4" > "$T3/chapter/render_$k.log" 2>&1) && { ok=1; break; }; echo "  try $try failed"; done
  [ $ok = 1 ] || { echo RENDER FAILED $k; exit 1; }
  mv "$OUT.part.mp4" "$OUT"; echo "$(date +%T) done $k $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT")"
done
echo ALL DONE
