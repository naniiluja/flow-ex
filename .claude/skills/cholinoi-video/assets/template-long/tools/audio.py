# audio.py: build/voice.wav (holes opened by holes.py) + clips/memes with their ORIGINAL audio + a music bed that follows
# the story's mood + the To Be Continued SFX -> build/mix.wav. Music: Kevin MacLeod (incompetech.com, CC BY 4.0), one
# track per part, 2 s crossfade at each change (never a hard cut), -21 dB under the voice, ducked 12 dB under every
# clip/meme, faded out 1.5 s before the TBC card, which has no music at all (only its own SFX).
import json, os, re, subprocess, unicodedata, numpy as np
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SR = 48000; TBC = 4.5; ENDCARD = 15.0                                                                   # seconds of TBC card after the last word
def load(f, ch=2, ss=None, t=None):
    a = ["ffmpeg", "-nostdin", "-loglevel", "error"] + (["-ss", str(ss)] if ss is not None else []) + ["-i", f] + (["-t", str(t)] if t else []) + ["-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(a, capture_output=True, check=True).stdout, dtype=np.float32).reshape(-1, ch).copy()
def save(f, x): subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", f], input=np.clip(x, -1, 1).astype(np.float32).tobytes(), check=True)
A = json.load(open("build/words.json")); W = A["words"]; END = W[-1]["e"]; DUR = round(END + .35 + TBC + ENDCARD, 3); n = int(DUR * SR)
nz = lambda s: re.sub(r"[^\w]", "", unicodedata.normalize("NFC", s.lower()))
def AT(phrase, k=1):
    p = [nz(x) for x in phrase.split()]; hit = 0
    for i in range(len(W) - len(p) + 1):
        if [nz(w["w"]) for w in W[i:i + len(p)]] == p:
            hit += 1
            if hit == k: return W[i]["s"]
    raise SystemExit(f"AT: phrase not spoken: {phrase!r}")
CUES = [  # (where the part starts, track, extra dB)
    (0.0, "Unholy_Knight", 0), (AT("Cái giá trả ngay"), "Heavy_Heart", 0), (AT("Nghe tới đây chắc"), "Quirky_Dog", -3),
    (AT("Trong truyện gốc, Jotaro tìm"), "Spellbound", 0), (AT("Mà khoan, trong sổ"), "The_Other_Side_of_the_Door", 0),
    (AT("Hãy tưởng tượng một"), "Ossuary_5_-_Rest", 0)]
rms = lambda x: float(np.sqrt((x ** 2).mean() + 1e-12))
v = load("build/voice.wav"); v = np.pad(v, ((0, max(0, n - len(v))), (0, 0)))[:n]
v *= 10 ** (-3 / 20) / max(1e-6, np.abs(v).max())
VL = rms(v[np.abs(v).max(1) > .02]); fx = np.zeros_like(v); duck = np.ones(n, np.float32)
def place(x, t, gain):
    k = int(t * SR); x = x[: n - k]; fx[k: k + len(x)] += x * gain
for m in json.load(open("build/memes.json")):
    x = load(m["src"], ss=m["ss"], t=m["dur"]); f = int(.02 * SR); x[:f] *= np.linspace(0, 1, f)[:, None]; x[-f:] *= np.linspace(1, 0, f)[:, None]
    act = x[np.abs(x).max(1) > .02]
    place(x, m["t"], VL / rms(act) * 10 ** (-1 / 20) if len(act) > .2 * SR else VL / rms(x) * 10 ** (-12 / 20))
    k0, k1, r = int(m["t"] * SR), int((m["t"] + m["dur"]) * SR), int(.25 * SR); g = 10 ** (-12 / 20)
    duck[k0 - r: k0] = np.minimum(duck[k0 - r: k0], np.linspace(1, g, r)); duck[k0: k1] = g; duck[k1: k1 + r] = np.minimum(duck[k1: k1 + r], np.linspace(g, 1, r))
# ---- music bed: each part's track from its start, looped if short, 2 s crossfades ----
MEND = END + .3; XF = int(2 * SR); bed = np.zeros_like(v)
for i, (t0, name, db) in enumerate(CUES):
    t1 = CUES[i + 1][0] if i + 1 < len(CUES) else MEND
    k0 = max(0, int(t0 * SR) - XF // 2); k1 = min(n, int(t1 * SR) + XF // 2)
    m = load(f"music/cand/{name}.mp3"); m = np.concatenate([m] * (1 + (k1 - k0) // len(m)))[: k1 - k0]
    m = m * (VL / rms(m)) * 10 ** ((-21 + db) / 20)
    env = np.ones(len(m), np.float32)
    if i: env[:XF] = np.linspace(0, 1, XF)
    if i + 1 < len(CUES): env[-XF:] = np.linspace(1, 0, XF)
    else: fo = int(1.5 * SR); env[-fo:] = np.linspace(1, 0, fo)
    bed[k0:k1] += m * env[:, None]
bed *= duck[:, None]
EC = END + .35 + TBC                                                                    # end card: music only, no voice
m = load("music/cand/Ossuary_5_-_Rest.mp3", ss=60, t=ENDCARD); k0 = int(EC * SR); m = m[: n - k0]
env = np.ones(len(m), np.float32); fi = int(1.0 * SR); fo = int(3 * SR); env[:fi] = np.linspace(0, 1, fi); env[-fo:] = np.linspace(1, 0, fo)
bed[k0:k0 + len(m)] += m * (VL / rms(m)) * 10 ** (-20 / 20) * env[:, None]
# ---- To Be Continued SFX (synthesized, no copyrighted sting): rising whoosh into a low hit as the arrow lands ----
t = np.arange(int(1.1 * SR)) / SR; rng = np.random.default_rng(7)
noise = rng.standard_normal(len(t)).astype(np.float32); sw = np.cumsum(noise); sw -= np.convolve(sw, np.ones(64) / 64, "same")   # high-passed noise
whoosh = sw / np.abs(sw).max() * (t / t[-1]) ** 2 * .5
ht = np.arange(int(.9 * SR)) / SR; hit = (np.sin(2 * np.pi * 55 * ht) + .5 * np.sin(2 * np.pi * 110 * ht)) * np.exp(-ht * 6) * .9
s = np.concatenate([whoosh, hit]).astype(np.float32); s = np.stack([s, s], 1)
TBC_T = END + .35; place(s, TBC_T, VL / rms(s[np.abs(s).max(1) > .02]) * 10 ** (-2 / 20))
json.dump(dict(tbc=round(TBC_T, 3), endcard=round(EC, 3), arrow=round(TBC_T + 1.1, 3), dur=DUR, cues=[(round(a, 2), b) for a, b, _ in CUES]), open("build/audio.json", "w"), indent=1)
save("build/mix.wav", v + fx + bed); print("DUR", DUR, "bed %.1f dB under voice" % (20 * np.log10(VL / rms(bed[: int(END * SR)]))), "cues", [(round(a, 1), b) for a, b, _ in CUES])
