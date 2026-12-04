#!/bin/zsh
# run_film.sh <film-folder-name>: tag -> cards -> Jian voice (Higgs) -> mkfast -> build3 -> final/<n>-<film>.mp4. One film at a time (Higgs ~10 GB RAM).
# Needs <film>/story.txt, cards.json, music.txt, bg/ (film_template.py writes them). Prints FILM-DONE <time> or VOICE-FAIL / BUILD-FAIL.
S=${0:A:h}; B=${THREADS_BATCH:-$HOME/Developer/lemo-films/threads-batch}; d=$1; PY=~/Developer/tools/higgs3/.venv-mlx/bin/python
[[ -n $d && -d $B/$d ]] || { echo "usage: run_film.sh <film-folder-name> (inside $B)"; exit 2; }
$PY $S/meme_slots.py check $B/$d || exit 3                      # meme gate: exit 3 (MEME-WAIT) until every slot has its image or the owner skips
$PY $S/tag.py $B/$d || exit 1                                  # prints sentences under 4 words: fix them in story.txt first
node $S/cards.mjs $B/$d || exit 1
mkdir -p $B/$d/voice
HIGGS_MODEL=base HIGGS_REF=$B/ref/jian_ref.wav HIGGS_REF_TEXT=$B/ref/jian_ref.txt \
  zsh ~/Developer/voices/tools/vy_higgs.sh $B/$d/story.tagged.txt $B/$d/voice/voice.wav > $B/$d/voice/gen.log 2>&1 || { echo "VOICE-FAIL"; exit 1; }
$PY $S/mkfast.py $B/$d ${2:-4.6} > $B/$d/build.log 2>&1 && $PY $S/build3.py $B/$d >> $B/$d/build.log 2>&1 || { echo "BUILD-FAIL"; exit 1; }
ffmpeg -nostdin -v error -y -i $B/$d/out/video.mp4 -vf "fps=1/2,scale=180:-1,tile=9x4" -frames:v 1 $B/$d/out/sheet.jpg
n=$(( $(ls $B/final | sed 's/-.*//' | sort -n | tail -1) + 1 )); cp $B/$d/out/video.mp4 $B/final/$n-$d.mp4
echo "FILM-DONE $(date +%T) final/$n-$d.mp4"
