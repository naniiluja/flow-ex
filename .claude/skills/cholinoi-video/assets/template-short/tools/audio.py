# audio.py: build/voice.wav (memes holes already opened by meme_holes.py) + memes' own sound + SFX + music bed -> build/mix.wav.
# Bed: "Hidden Agenda" (Kevin MacLeod, CC BY 4.0), -22 dB under the voice, ducked another 12 dB under each meme
# (crossfade 0.25 s, never cut), 1.5 s fade-out. Memes play their original audio, level-matched to the voice.
import json, os, re, subprocess, unicodedata, numpy as np
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SR = 48000
def load(f, ch=2, ss=None, t=None):
    a = ["ffmpeg", "-nostdin", "-loglevel", "error"] + (["-ss", str(ss)] if ss is not None else []) + ["-i", f] + (["-t", str(t)] if t else []) + ["-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(a, capture_output=True, check=True).stdout, dtype=np.float32).reshape(-1, ch).copy()
def save(f, x): subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", f], input=np.clip(x, -1, 1).astype(np.float32).tobytes(), check=True)
A = json.load(open("build/words.json")); W = A["words"]; DUR = A["dur"]; n = int(DUR * SR)
nz = lambda s: re.sub(r"[^\w]", "", unicodedata.normalize("NFC", s.lower()))
def AT(phrase, k=1):
    p = [nz(x) for x in phrase.split()]; hit = 0
    for i in range(len(W) - len(p) + 1):
        if [nz(w["w"]) for w in W[i:i + len(p)]] == p:
            hit += 1
            if hit == k: return W[i]["s"]
    raise SystemExit(f"AT: phrase not spoken: {phrase!r}")
def END(word, k=1):
    hit = 0
    for w in W:
        if nz(w["w"]) == nz(word):
            hit += 1
            if hit == k: return w["e"]
    raise SystemExit(f"END: word not spoken: {word!r} #{k}")
SFX = []
rms = lambda x: float(np.sqrt((x ** 2).mean() + 1e-12))
v = load("build/voice.wav"); v = np.pad(v, ((0, max(0, n - len(v))), (0, 0)))[:n]
v *= 10 ** (-3 / 20) / max(1e-6, np.abs(v).max())                      # voice peak at -3 dBFS before the loudnorm pass in mux.sh
VL = rms(v[np.abs(v).max(1) > .02]); fx = np.zeros_like(v); duck = np.ones(n, np.float32)
def place(x, t, gain):
    k = int(t * SR); x = x[: n - k]; fx[k: k + len(x)] += x * gain
for m in (json.load(open("build/memes.json")) if os.path.exists("build/memes.json") else []):
    x = load(m["src"], ss=m["ss"], t=m["dur"]); f = int(.01 * SR); x[:f] *= np.linspace(0, 1, f)[:, None]; x[-f:] *= np.linspace(1, 0, f)[:, None]
    act = x[np.abs(x).max(1) > .02]                                    # a meme with no speech (Mr Bean: birds) stays an ambience, 12 dB under
    place(x, m["t"], VL / rms(act) * 10 ** (-1 / 20) if len(act) > .2 * SR else VL / rms(x) * 10 ** (-12 / 20))
    k0, k1, r = int(m["t"] * SR), int((m["t"] + m["dur"]) * SR), int(.25 * SR); g = 10 ** (-12 / 20)
    a0 = max(0, k0 - r); duck[a0: k0] = np.minimum(duck[a0: k0], np.linspace(1, g, r)[r - (k0 - a0):]);   # meme ở t=0 (cold open): k0 - r < 0 duck[k0: k1] = g; duck[k1: k1 + r] = np.minimum(duck[k1: k1 + r], np.linspace(g, 1, r))
for (f, ss, ln), t, db in SFX:
    x = load(f, ss=ss, t=ln); fo2 = int(.03 * SR); x[-fo2:] *= np.linspace(1, 0, fo2)[:, None]; place(x, t, VL / rms(x[np.abs(x).max(1) > .02]) * 10 ** (db / 20))
m = load("music/Hidden_Agenda.mp3"); m = np.concatenate([m, m])[:n]
bed = m * (VL / rms(m)) * 10 ** (-22 / 20) * duck[:, None]; fo = int(1.5 * SR); bed[-fo:] *= np.linspace(1, 0, fo)[:, None]
save("build/mix.wav", v + fx + bed); print("DUR", DUR, "bed %.1f dB under voice" % (20 * np.log10(VL / rms(bed))), "memes + %d sfx" % len(SFX))
