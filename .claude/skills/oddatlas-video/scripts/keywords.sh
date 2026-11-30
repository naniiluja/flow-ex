#!/bin/sh
# keywords.sh "<topic>" ...: US YouTube autocomplete + top 12 competing videos with view counts, for choosing the title keyword.
# Only the search words leave the machine (no film or channel details).
for q in "$@"; do
  echo "== autocomplete: $q"
  curl -s "https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&hl=en&gl=us&q=$(python3 -c 'import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))' "$q")" \
    | python3 -c 'import sys,json;print(" | ".join(json.load(sys.stdin)[1][:8]))'
  echo "== top videos: $q shorts"
  yt-dlp --flat-playlist -j "ytsearch12:$q shorts" 2>/dev/null | python3 -c '
import sys, json
for l in sys.stdin:
    d = json.loads(l); print(d.get("view_count"), "|", (d.get("title") or "")[:70], "|", d.get("channel"))'
  sleep 1
done
