# mkfast.py <film> [target_wps=4.6]: faster narration for batch 3 (owner 2026-11-25: "nhịp độ nhanh hơn").
# Re-joins the Higgs takes with shorter pauses (.45/.65/.8 s -> .3/.4/.55 s), speeds the whole track up to target_wps
# (tempo clamped to 1.0-1.15 so Jian stays natural), and writes voice/fast.wav + voice/fast.map.json (sentence spans, same
# shape as say.wav.map.json) which build3.py reads. Adapted from domino-reset-meme/tools/mkx.py.
import glob, json, re, subprocess, sys, numpy as np, soundfile as sf
F = sys.argv[1].rstrip("/"); target = float(sys.argv[2]) if len(sys.argv) > 2 else 4.6
words = len(open(f"{F}/story.txt").read().split())
parts, spans, t = [], [], 0.0
fs = sorted(glob.glob(f"{F}/voice/voice.takes/s[0-9][0-9][0-9].wav"))
GAP = {0.45: .3, 0.65: .4, 0.8: .55}
for k, f in enumerate(fs):
    x, sr = sf.read(f, dtype="float32")
    if x.ndim > 1: x = x.mean(axis=1)
    gap = GAP[round(float(open(f[:-4] + ".txt").readline()), 2)]
    spans.append([t, t + len(x) / sr]); parts.append(x); t += len(x) / sr
    if k < len(fs) - 1: parts.append(np.zeros(int(gap * sr), np.float32)); t += gap
raw = t; tempo = max(1.0, min(1.15, raw / (words / target)))
sf.write(f"{F}/voice/fast_raw.wav", np.concatenate(parts), sr)
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{F}/voice/fast_raw.wav", "-af", f"atempo={tempo:.4f}", f"{F}/voice/fast.wav"], check=True)
json.dump([[a / tempo, b / tempo] for a, b in spans], open(f"{F}/voice/fast.map.json", "w"))
print(F.split("/")[-1], f"{len(fs)} takes, raw {words/raw:.2f} w/s, tempo {tempo:.3f}, final {raw/tempo:.1f}s = {words/(raw/tempo):.2f} w/s")
