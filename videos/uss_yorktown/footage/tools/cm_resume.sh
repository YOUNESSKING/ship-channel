#!/bin/bash
# cm_resume.sh : resume the Commons still fetch politely (one probe every 5 min until upload.wikimedia.org stops answering 429, then 30 s between files; titles already on disk are skipped)
cd "$(dirname "$0")/.."
u=https://upload.wikimedia.org/wikipedia/commons/thumb/1/1f/USS_Yorktown_%28CV-5%29_entering_Pearl_Harbor_May_1942.jpg/1280px-USS_Yorktown_%28CV-5%29_entering_Pearl_Harbor_May_1942.jpg
for i in $(seq 1 30); do c=$(curl -sS -o /dev/null -w "%{http_code}" -A FleetsEndBot/1.0 "$u"); echo "$(date +%T) probe $c"; [ "$c" = "200" ] && break; sleep 300; done
CM_SLEEP=30 python3 tools/commons_html.py get src/photos commons_meta.jsonl tools/commons_info.jsonl tools/commons_titles.txt
echo CM_DONE
