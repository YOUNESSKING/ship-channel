#!/bin/sh
# Pre-render every documentary-map shot frame-exactly (Lemo-Opuscar video.mjs, 2x supersampled; owner 2026-12-03 "the maps are
# shaking": never live WebGL in the capture). Specs come from chapter/work/cNN/three_specs/sXX.json (build_chapter.py --no-media with
# PRERENDER=0 chapter JSONs); output segments/p_cNN_sXX.mp4. Skips a shot whose output is newer than its spec. WORKERS=2 by default.
LIB=${LIB:-/home/user/lemomo-ai/lemo-opuscar}
B=$(cd "$(dirname "$0")" && pwd); FULL=$B/..; PR=$FULL/../lemo/prerender; SEG=$FULL/segments
mkdir -p "$PR/three_specs"
for f in "$FULL"/chapter/work/c0*/three_specs/*.json; do
  ck=$(basename "$(dirname "$(dirname "$f")")"); id=${ck}_$(basename "$f" .json); out=$SEG/p_$id.mp4
  if [ -f "$out" ] && cmp -s "$f" "$PR/three_specs/$id.json"; then echo "skip $id (spec unchanged)"; continue; fi
  cp "$f" "$PR/three_specs/$id.json"
  (cd "$LIB" && node core/render/video.mjs "$PR" --fps 30 --workers ${WORKERS:-2} --q "spec=$id" --out "$PR/out_$id.mp4" 2>&1 | tail -1)
  ffmpeg -loglevel error -y -i "$PR/out_$id.mp4" -c:v libx264 -pix_fmt yuv420p -crf 16 -preset veryfast -r 30 -an "$out" && rm -f "$PR/out_$id.mp4" && echo "done $id"
done
echo "ALL MAPS DONE"
