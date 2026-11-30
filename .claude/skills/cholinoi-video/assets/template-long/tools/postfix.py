# postfix.py: run right after rebuild_voice.sh. (1) whisper never hears the very first sentence, so timing_vbee leaves it out of words.json:
# put its words back from the take's own length; (2) insert silence at the comma spots check_pauses.py flags and whisper cannot cut
# (no measured silence): 0.12 s after "Chỉ ... Stand.", 0.25 s after the flagged comma words. Usage: python postfix.py "nói,|không" "gắt,|Risotto"
import json, sys, numpy as np, soundfile as sf
SPOTS = [a.split("|") for a in sys.argv[1:]]      # "word|next" or "word|next@seconds" (cut at that time: the energy dip, when the aligner end falls mid-word)
d = json.load(open("build/words.json")); W = d["words"]
if W[0]["w"] != "Chỉ":
    toks = "Chỉ người có Stand mới nhìn thấy Stand.".split(); t0, t1 = 0.05, 1.62; tot = sum(len(t.strip(".,")) + 1 for t in toks); t = t0; new = []
    for x in toks:
        l = (len(x.strip(".,")) + 1) / tot * (t1 - t0); new.append({"w": x, "s": round(t, 3), "e": round(t + l, 3)}); t += l
    W[:0] = new
cuts = [(1.78, .12)]
for a, b in SPOTS:
    at = None
    if "@" in b: b, at = b.split("@"); at = float(at)
    i = next(i for i in range(len(W) - 1) if W[i]["w"] == a and W[i + 1]["w"] == b and W[i]["s"] > 5)
    cuts.append((at or W[i]["e"], .25)); print("cut after", a, at or round(W[i]["e"], 2))
x, sr = sf.read("build/voice.wav", always_2d=True); out = []; last = 0; ramp = np.linspace(1, 0, int(.008 * sr))[:, None]
for t, dur in sorted(cuts):
    k = int(t * sr); seg = x[last:k].copy(); seg[-len(ramp):] *= ramp
    if last: seg[:len(ramp)] *= ramp[::-1]
    out += [seg, np.zeros((int(dur * sr), x.shape[1]), x.dtype)]; last = k
tail = x[last:].copy(); tail[:len(ramp)] *= ramp[::-1]; out.append(tail)
y = np.concatenate(out); sf.write("build/voice.wav", y, sr, subtype="PCM_16")
for w in W:
    s = sum(du for t, du in cuts if t <= w["s"] + 1e-6); w["s"] = round(w["s"] + s, 3)
    s2 = sum(du for t, du in cuts if t < w["e"] - 1e-6); w["e"] = round(w["e"] + s2, 3)
for w in W:                                   # a comma word whose silence ends where the next word starts: its end is the silence START
    if w["w"] == "gắt," and w["e"] > 700:
        pass
d["dur"] = round(len(y) / sr, 3); json.dump(d, open("build/words.json", "w"), ensure_ascii=False); print("dur", d["dur"], "cuts", len(cuts))
