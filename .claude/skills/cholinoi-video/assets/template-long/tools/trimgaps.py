#!/usr/bin/env python3
"""trimgaps.py a:b [a:b ...]: the owner heard a stall ("khựng") inside a phrase. Each a:b is the silence start:end in seconds on
build/voice.wav (find it with `ffmpeg -i build/voice.wav -af silencedetect=n=-35dB:d=0.12 -f null -` around the word pair the owner named).
The middle of each silence is cut out (KEEP 0.04 s left, 6 ms fades), build/words.json is shifted, voice16.wav rebuilt. First run saves
build/voice-before-trim.wav and build/words-before-trim.json and always works from them, so re-running with a new list is safe.
check_pauses.py does NOT see these stalls (it only judges punctuated words); only the owner's ear does, and a comma-less silence of
0.15-0.45 s is normal phrasing in most places (247 of them in a 14-minute take), so trim only the spots the owner names.
Run audio.py, render.py and mux.sh again afterwards (the video gets shorter)."""
import json, os, shutil, subprocess, sys
import numpy as np
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SR = 48000; KEEP = .04
if not os.path.exists("build/voice-before-trim.wav"):
    shutil.copy("build/voice.wav", "build/voice-before-trim.wav"); shutil.copy("build/words.json", "build/words-before-trim.json")
SPOTS = sorted(tuple(map(float, a.split(":"))) for a in sys.argv[1:])
x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", "build/voice-before-trim.wav", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
cuts, out, last = [], [], 0; ramp = np.linspace(1, 0, int(.006 * SR)).astype(np.float32)
for a, b in SPOTS:
    ca, cb = a + KEEP / 2, b - KEEP / 2
    seg = x[last:int(ca * SR)].copy(); seg[-len(ramp):] *= ramp
    if last: seg[:len(ramp)] *= ramp[::-1]
    out.append(seg); last = int(cb * SR); cuts.append((ca, cb))
tail = x[last:].copy(); tail[:len(ramp)] *= ramp[::-1]; out.append(tail); y = np.concatenate(out)
def mp(t):
    return round(t - sum((cb - ca) if t >= cb else max(0, t - ca) for ca, cb in cuts), 3)
A = json.load(open("build/words-before-trim.json"))
for w in A["words"]: w["s"] = mp(w["s"]); w["e"] = mp(w["e"])
A["dur"] = round(len(y) / SR, 3); json.dump(A, open("build/words.json", "w"), ensure_ascii=False)
subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "build/voice.wav"], input=y.tobytes(), check=True)
subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", "build/voice.wav", "-ar", "16000", "-ac", "1", "build/voice16.wav"], check=True)
print("removed", round(sum(b - a for a, b in cuts), 2), "s; dur", A["dur"])
