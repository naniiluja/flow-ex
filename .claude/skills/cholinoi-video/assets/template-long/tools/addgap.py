#!/usr/bin/env python3
"""addgap.py t:dur ... : insert dur seconds of silence into build/voice.wav at time t (pick t inside a measured silence) and shift build/words.json.
Use where check_pauses.py flags a pause that is too short (after "?" < 0.60 s) and nothing longer can be cut."""
import json, os, sys, numpy as np, soundfile as sf
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
cuts = sorted((float(a), float(b)) for a, b in (x.split(":") for x in sys.argv[1:]))
x, sr = sf.read("build/voice.wav", always_2d=True); out = []; last = 0; ramp = np.linspace(1, 0, int(.006 * sr))[:, None]
for t, dur in cuts:
    k = int(t * sr); seg = x[last:k].copy(); out += [seg, np.zeros((int(dur * sr), x.shape[1]), x.dtype)]; last = k
out.append(x[last:]); y = np.concatenate(out); sf.write("build/voice.wav", y, sr, subtype="PCM_16")
d = json.load(open("build/words.json"))
for w in d["words"]:
    w["s"] = round(w["s"] + sum(du for t, du in cuts if t <= w["s"] + 1e-6), 3); w["e"] = round(w["e"] + sum(du for t, du in cuts if t < w["e"] - 1e-6), 3)
d["dur"] = round(len(y) / sr, 3); json.dump(d, open("build/words.json", "w"), ensure_ascii=False); print("dur", d["dur"])
