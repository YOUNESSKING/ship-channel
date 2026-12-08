#!/bin/bash
# sheet_one.sh FILM : 1 s sheets + 4 s overview for one film unless its overview exists (used with xargs -P for parallel runs)
cd "$(dirname "$0")/.."; s=$(basename "$1" .mp4)
[ -e "sheets/overview/${s}_01.jpg" ] && exit 0
bash tools/make_overview.sh "$1" "$s" 4; bash tools/make_sheets.sh "$1" "$s" 1; echo "$s"
