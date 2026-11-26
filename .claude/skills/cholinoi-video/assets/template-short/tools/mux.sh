#!/bin/sh
# mux.sh: build/mix.wav -> two-pass loudnorm -14 LUFS / TP -1.2 + limiter -> muxed with build/video.mp4 -> johnny-arm-short.mp4
set -e
export PATH="$HOME/Developer/lemo-films/.ffbin:$PATH"
cd "$(dirname "$0")/.."
J=$(ffmpeg -nostdin -i build/mix.wav -af loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g() { echo "$J" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -nostdin -y -loglevel error -i build/mix.wav -af "loudnorm=I=-14:TP=-1.2:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,alimiter=limit=0.68:level=false" -ar 48000 build/mix_lim.wav
ffmpeg -nostdin -y -loglevel error -i build/video.mp4 -i build/mix_lim.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart -shortest johnny-arm-short.mp4
ffmpeg -nostdin -i johnny-arm-short.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)" | tail -2
ffmpeg -nostdin -y -loglevel error -i johnny-arm-short.mp4 -vf scale=720:-2 -c:v libx264 -crf 24 -preset fast -c:a aac -b:a 128k build/preview-720p.mp4
ls -la johnny-arm-short.mp4 build/preview-720p.mp4
