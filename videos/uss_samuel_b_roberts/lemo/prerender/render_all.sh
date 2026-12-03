#!/bin/sh
# Pre-render every three_scene shot of the built chapter frame-exactly (Lemo-Opuscar video.mjs) into test90/segments/p_<id>.mp4.
set -e
LIB=${LIB:-/home/user/lemomo-ai/lemo-opuscar}
HERE=$(cd "$(dirname "$0")" && pwd); SEG=$HERE/../../test90/segments
cd "$LIB"
for f in "$HERE"/three_specs/*.json; do id=$(basename "$f" .json)
  node core/render/video.mjs "$HERE" --fps 30 --workers 3 --q "spec=$id" --out "$HERE/out_$id.mp4" 2>&1 | tail -1
  ffmpeg -loglevel error -y -i "$HERE/out_$id.mp4" -c:v libx264 -pix_fmt yuv420p -crf 16 -preset veryfast -r 30 -an "$SEG/p_$id.mp4"
done
