#!/usr/bin/env python3
"""fixwords.py: build/words.json + build/voice.wav -> snap every punctuated word whose end is not on a measured silence (whisper
mistimed it) to the nearest silence >= 0.2 s within +-0.5 s: word end = silence start, next word start = silence end."""
import json, os, re, subprocess
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
A = json.load(open("build/words.json")); W = A["words"]
r = subprocess.run(["ffmpeg", "-nostdin", "-i", "build/voice.wav", "-af", "silencedetect=n=-40dB:d=0.05", "-f", "null", "-"], capture_output=True, text=True).stderr
sil = list(zip([float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)], [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]))
for i in range(len(W) - 1):
    w = W[i]
    if w["w"][-1] not in ".?!,": continue
    if any(w["e"] - .25 <= a <= w["e"] + .35 for a, b in sil): continue
    c = [(abs(a - w["e"]), a, b) for a, b in sil if b - a >= .2 and abs(a - w["e"]) <= .5]
    if c:
        _, a, b = min(c); w["e"] = round(a, 3); W[i + 1]["s"] = round(b, 3); W[i]["s"] = min(w["s"], a - .05); W[i + 1]["e"] = max(W[i + 1]["e"], b + .05)
        print("snapped", w["w"], "->", a, b)
json.dump(A, open("build/words.json", "w"), ensure_ascii=False, indent=0)
