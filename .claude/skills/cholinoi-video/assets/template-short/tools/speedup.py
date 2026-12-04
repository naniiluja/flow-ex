# speedup.py <tempo>: speeds every Higgs take up by <tempo> (pitch kept) and re-joins them with the ORIGINAL pauses, so sentence gaps stay >= check_pauses' minimums.
# Reads voice/voice.takes (sNNN.wav + sNNN.txt, say.wav.map.json) and voice/voice.words.orig.json; writes voice/voice.wav + voice/voice.words.json.
import json, glob, subprocess, sys, numpy as np, soundfile as sf
T = float(sys.argv[1]); D = "voice/voice.takes"
spans = json.load(open(f"{D}/say.wav.map.json")); W = json.load(open("voice/voice.words.orig.json"))
fs = sorted(glob.glob(f"{D}/s[0-9][0-9][0-9].wav")); assert len(fs) == len(spans), (len(fs), len(spans))
parts = []; starts = []; t = 0; sr = None
for k, f in enumerate(fs):
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f, "-af", f"atempo={T}", "/tmp/_t.wav"], check=True)
    x, sr = sf.read("/tmp/_t.wav", dtype="float32"); gap = float(open(f[:-4] + ".txt").readline())
    starts.append(t); parts.append(x); t += len(x) / sr
    if k < len(fs) - 1: parts.append(np.zeros(int(gap * sr), np.float32)); t += gap
y = np.concatenate(parts); sf.write("voice/voice.wav", y, sr)
words = []
for w in W["words"]:
    k = max(i for i, (a, b) in enumerate(spans) if a - 1e-3 <= w["s"]); a = spans[k][0]
    words.append({"w": w["w"], "s": round(starts[k] + (w["s"] - a) / T, 3), "e": round(starts[k] + (w["e"] - a) / T, 3)})
for p, q in zip(words, words[1:]):
    if q["s"] > p["s"]: p["e"] = min(p["e"], q["s"])
dur = round(len(y) / sr, 3); json.dump({"words": words, "dur": dur}, open("voice/voice.words.json", "w"), ensure_ascii=False)
print("dur", dur, "w/s %.2f" % (len(words) / dur), "sr", sr)
