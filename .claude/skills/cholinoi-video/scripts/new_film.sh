#!/bin/sh
# new_film.sh <film-name> [short|meme|long]: create ~/Developer/lemo-films/<film-name>/ with the template tools of this skill.
#   short (default): render.py, audio.py, mux.sh, pauses.py, timing_vbee.py, sheet.py from the approved Johnny Short;
#                    fonts/ symlinked from scary-weakness-short when it exists.
#   meme:            tools/build.py from the approved 17 s DIO-voice meme.
#   long:            16:9 long-video kit from "Nếu DIO thắng ở Cairo": render.py (shots by spoken phrase, sub-crop,
#                    Ken Burns stills, TBC with the anime's own arrow, 15 s end card), holes.py (clip/meme holes in the
#                    voice), audio.py (one music track per part + TBC SFX), find_cut.py, vsheet.py, tbc_greenscreen.mp4.
# Refuses to touch a folder that already exists. The template tools still carry their source film's SHOTS / cut points:
# rewrite those for the new film, keep the machinery.
set -e
N="$1"; K="${2:-short}"
[ -n "$N" ] || { echo "usage: new_film.sh <film-name> [short|meme|long]"; exit 1; }
S="$(cd "$(dirname "$0")/.." && pwd)"; F="$HOME/Developer/lemo-films/$N"
[ -e "$F" ] && { echo "exists: $F (open it instead)"; exit 1; }
mkdir -p "$F/tools" "$F/src" "$F/img" "$F/music" "$F/build" "$F/voice" "$F/flow/out"
cp "$S/assets/template-$K/tools/"* "$F/tools/"
[ -d "$HOME/Developer/lemo-films/scary-weakness-short/fonts" ] && ln -s ../scary-weakness-short/fonts "$F/fonts"
OUT=$(echo "$N" | sed 's/[^a-z0-9-]//g')
[ -f "$F/tools/mux.sh" ] && sed -i '' -e "s/johnny-arm-short/$OUT/g" -e "s/dio-thang-long/$OUT/g" "$F/tools/mux.sh"
[ -f "$F/tools/build.py" ] && sed -i '' "s/diego-dio-voice-meme\.mp4/$OUT.mp4/" "$F/tools/build.py"
echo "created $F ($K)"; ls "$F" "$F/tools"
