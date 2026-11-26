#!/bin/zsh
# rebuild_voice.sh: voice/voice.takes -> build/voice.wav + build/words.json (mkx tempo 4.1, whisper times, pauses, snap, checks)
set -e
cd ${0:A:h}/..
python3 -c "
import re;t=re.sub(r'<\|[^>]*\|>','',open('story-vy.txt').read());open('build/story-vy-plain.txt','w').write(t)"
uv run -q --with numpy --with soundfile python ~/Developer/lemo-films/domino-reset-meme/tools/mkx.py voice/voice.takes story-vy.txt voice/voice-eleven.mp3 4.1 | tail -1
VOICE_IN=voice/voice-eleven.mp3 VOICE_TEXT=build/story-vy-plain.txt uv run -q --with numpy python tools/timing_vbee.py 0.55 1.0 | sed -n 2p | cut -c1-160
uv run -q --with numpy python tools/pauses.py | tail -3
uv run -q --with numpy python tools/fixwords.py
python3 ~/Developer/lemo-films/style-refs/check_pauses.py build/words.json build/voice.wav | grep -E "^!!|FLAGS"
