#!/usr/bin/env bash
# Upload the master (and extras) to Gofile, check the md5 Gofile reports against the local file (FLEETS_END_V6_BRIEF 2.8).
# usage: deliver.sh FILE [FILE...]   -> prints "file md5 link" lines; all files go into one Gofile folder.
set -uo pipefail
FOLDER=""; TOKEN=""
for f in "$@"; do
  local_md5=$(md5sum "$f" | cut -d' ' -f1)
  args=(-s -F "file=@$f"); [ -n "$FOLDER" ] && args+=(-F "folderId=$FOLDER" -H "Authorization: Bearer $TOKEN")
  r=$(curl "${args[@]}" "https://${GOFILE_HOST:-upload.gofile.io}/uploadfile")
  st=$(echo "$r" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('status'))")
  [ "$st" = "ok" ] || { echo "UPLOAD FAILED $f: $r"; exit 1; }
  read -r page md5 fid tok < <(echo "$r" | python3 -c "import json,sys; d=json.load(sys.stdin)['data']; print(d.get('downloadPage'), d.get('md5'), d.get('parentFolder'), d.get('guestToken',''))")
  [ -z "$FOLDER" ] && { FOLDER=$fid; TOKEN=$tok; }
  ok=$([ "$md5" = "$local_md5" ] && echo "MD5 OK" || echo "MD5 MISMATCH (local $local_md5)")
  echo "$(basename "$f") $md5 $page $ok"
done
