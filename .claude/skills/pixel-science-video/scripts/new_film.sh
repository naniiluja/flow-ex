#!/bin/sh
# new_film.sh <name>: start a pixel science film from the approved "No Oxygen for 30 Seconds" engine.
# Copies code, fonts, models and Earth maps; symlinks the shared SFX library and node_modules; leaves voice/audio/out/stills behind.
set -e
[ -n "$1" ] || { echo "usage: new_film.sh <kebab-name>"; exit 2; }
SRC="$HOME/Developer/lemo-films/oxy-5-giay"; DST="$HOME/Developer/lemo-films/$1"
[ -e "$DST" ] && { echo "exists: $DST"; exit 1; }
mkdir -p "$DST/voice" "$DST/audio" "$DST/out" "$DST/stills" "$DST/music"
for f in index.html main.js post_ts.js px.js kit.js fx.js city.js cityset.js models.js burn.js orbit.js lung.js ui.js film.js \
         tools_timeline.mjs mix.py mux.sh sheet9.py; do cp "$SRC/$f" "$DST/"; done
cp -R "$SRC/fonts" "$SRC/assets" "$DST/"; rm -rf "$DST/assets/models/dl"
ln -s "$SRC/sfx" "$DST/sfx"; ln -s "$HOME/lemo-opuscar/node_modules" "$DST/node_modules"
echo "film: $DST"
echo "next: research -> BRIEF.md -> story.md -> voice/ -> rewrite film.js shots and the SFX block of mix.py"
