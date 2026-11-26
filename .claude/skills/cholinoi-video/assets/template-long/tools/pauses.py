#!/usr/bin/env python3
"""pauses.py: build/voice.wav + build/words.json -> same files with every pause meeting the QC gate (check_pauses.py):
"." "!" >= 0.42 s, "?" >= 0.62 s, "," >= 0.14 s. Step 1 snaps each punctuated word's end (and the next word's start)
onto the silence actually measured near it. Step 2 inserts digital silence in the MIDDLE of an existing silence that is
too short. A comma with no measured silence at all is left alone and printed as SKIP (never cut inside speech)."""
import json, os, re, subprocess
import numpy as np
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SR = 48000; A = json.load(open("build/words.json")); W = A["words"]
def sil(f):
    r = subprocess.run(["ffmpeg", "-nostdin", "-i", f, "-af", "silencedetect=n=-40dB:d=0.04", "-f", "null", "-"], capture_output=True, text=True).stderr
    return list(zip([float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)], [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]))
S = sil("build/voice.wav"); need = {".": .42, "!": .42, "?": .62, ",": .14}; ins = []; skip = []
for i in range(len(W) - 1):
    w = W[i]; p = w["w"][-1]
    if p not in need: continue
    lo = w["e"] - (.7 if p != "," else .3); hi = w["e"] + (.7 if p != "," else .3)      # word times are estimates: look both ways
    c = [(a, b) for a, b in S if lo <= a <= hi]
    if not c: skip.append(f"{w['w']} | {W[i + 1]['w']} @ {w['e']:.2f}"); continue
    a, b = max(c, key=lambda x: x[1] - x[0]); w["e"] = round(a, 3); W[i + 1]["s"] = round(min(b, W[i + 1]["e"] - .02), 3)
    if b - a < need[p]: ins.append(((a + b) / 2, round(need[p] - (b - a) + .01, 3)))
x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", "build/voice.wav", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
ins.sort(); out = []; last = 0
for t, d in ins:
    k = int(t * SR); out += [x[last:k], np.zeros(int(d * SR), np.float32)]; last = k
out.append(x[last:]); y = np.concatenate(out)
subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "build/voice.wav"], input=y.tobytes(), check=True)
sh = lambda t: t + sum(d for ti, d in ins if ti <= t)
for w in W: w["s"] = round(sh(w["s"]), 3); w["e"] = round(sh(w["e"]), 3)
A["dur"] = round(A["dur"] + sum(d for _, d in ins), 3)
json.dump(A, open("build/words.json", "w"), ensure_ascii=False, indent=0); json.dump(W, open("build/words_list.json", "w"), ensure_ascii=False)
print(len(ins), "inserts, +%.2f s, dur %.2f" % (sum(d for _, d in ins), A["dur"]))
for s in skip: print("SKIP (no measured silence):", s)
