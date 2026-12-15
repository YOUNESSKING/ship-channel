#!/bin/bash
# make_overview.sh SRC [STEM] [STEP=10] : review overview sheets/overview/<stem>_NN.jpg, one frame every STEP s, timestamp burned in, 8x8 = 64 frames per sheet.
src="$1"; stem="${2:-$(basename "${src%.*}")}"; step="${3:-10}"
cd "$(dirname "$0")/.."; mkdir -p sheets/overview
ffmpeg -v error -y -i "$src" -vf "fps=1/$step,scale=240:180:force_original_aspect_ratio=decrease,pad=240:180:(ow-iw)/2:(oh-ih)/2,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf:text='%{pts\:hms}':x=4:y=3:fontsize=15:fontcolor=yellow:box=1:boxcolor=black@0.55,tile=8x8" -q:v 4 "sheets/overview/${stem}_%02d.jpg"
