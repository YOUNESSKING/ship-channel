#!/bin/sh
# Did Her Torpedo Hit Chokai?: one-command build (picture, sound, master). LIB = the Lemo-Opuscar library folder.
set -e
LIB=${LIB:-/home/user/lemomo-ai/lemo-opuscar}
export LIB
HERE=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$HERE/out"
cd "$LIB"
node core/render/events.mjs "$HERE"
node core/render/video.mjs "$HERE" --fps 30 --workers 3 --out "$HERE/out/video.mp4"
"$LIB/.venv/bin/python" "$HERE/mix.py"
sh core/render/mux.sh "$HERE/out/video.mp4" "$HERE/out/mix.wav" "$HERE/sbr-chokai.mp4" 30 2 || {
  echo "mux.sh failed (ffmpeg 6 here); plain mux instead"
  ffmpeg -loglevel error -y -i "$HERE/out/video.mp4" -i "$HERE/out/mix.wav" -c:v copy -af loudnorm=I=-14:TP=-1.5 -c:a aac -b:a 192k -shortest "$HERE/sbr-chokai.mp4"; }
