#!/bin/bash
# sheets_all.sh : make 1 s sheets and 4 s overviews for every film in src/film that has no overview yet
cd "$(dirname "$0")/.."
for f in src/film/*.mp4; do s=$(basename "$f" .mp4); [ -e "sheets/overview/${s}_01.jpg" ] && continue
  bash tools/make_sheets.sh "$f" "$s" 1; bash tools/make_overview.sh "$f" "$s" 4; echo "$s done"; done
