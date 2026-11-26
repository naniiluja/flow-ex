#!/usr/bin/env python3
"""timing_vbee.py [max_pause]: voice/vbee.mp3 (Vbee web studio, voice "Vy quảng cáo", speed 1.05) -> build/voice.wav with
(VOICE_IN / VOICE_TEXT override the take and its spoken text, e.g. the Vy v1 Higgs take voice/voice.wav) every silence longer than max_pause (default 0.55 s; the 1.4 s paragraph breaks) shortened to it, and build/words.json
{words:[{w,s,e}], dur}. Word times: whisper.cpp word-level timestamps, aligned to the spoken text (story-voice.md), then
mapped onto the story.md spelling (names are phonetic in the voice text). Unheard words share the gap by letter count."""
import difflib, json, os, re, subprocess, sys, unicodedata
import numpy as np
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAXP = float(sys.argv[1]) if len(sys.argv) > 1 else .55; SR = 48000
WH = os.path.expanduser("~/Developer/projects/flow-ex/be/.whisper-cache")
os.makedirs("build", exist_ok=True)
a = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", os.environ.get("VOICE_IN", "voice/vbee.mp3"), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
# ---- shorten long silences ----
h = SR // 100; n = len(a) // h; r = np.sqrt((a[:n * h].reshape(n, h) ** 2).mean(1) + 1e-12); q = r < r.max() * 10 ** (-38 / 20)
out, i, cut = [], 0, 0.0
while i < n:
    j = i
    while j < n and q[j] == q[i]: j += 1
    seg = a[i * h: j * h]
    if q[i] and 0 < i and j < n and (j - i) * .01 > MAXP:
        keep = int(MAXP * SR); seg = np.concatenate([seg[: keep // 2], seg[len(seg) - (keep - keep // 2):]]); cut += (j - i) * .01 - MAXP
    out.append(seg); i = j
out.append(a[n * h:]); y = np.concatenate(out)
lead = int(np.argmax(np.abs(y) > .01)); y = y[max(0, lead - int(.05 * SR)):]                       # no dead air before the first word
tail = len(y) - int(np.argmax(np.abs(y[::-1]) > .01)); y = np.concatenate([y[: tail + int(.1 * SR)], np.zeros(int(.5 * SR), np.float32)])
subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "build/voice.wav"], input=y.tobytes(), check=True)
TEMPO = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0        # owner 2026-11-12: "cho giọng nhanh chút xíu"
if TEMPO != 1.0:
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", "build/voice.wav", "-af", f"atempo={TEMPO}", "-ar", str(SR), "build/voice_t.wav"], check=True); os.replace("build/voice_t.wav", "build/voice.wav")
subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", "build/voice.wav", "-ar", "16000", "-ac", "1", "build/voice16.wav"], check=True)
DUR = round(len(y) / SR / TEMPO, 3)
# ---- whisper word times, one run per stretch of speech (whisper's word times drift across long silences) ----
z = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", "build/voice.wav", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
hh = 160; nn = len(z) // hh; rr = np.sqrt((z[:nn * hh].reshape(nn, hh) ** 2).mean(1) + 1e-12); qq = rr < rr.max() * 10 ** (-38 / 20)
segs, i = [], 0
while i < nn:
    j = i
    while j < nn and qq[j] == qq[i]: j += 1
    if not qq[i]: segs.append([i * .01, j * .01])
    elif segs and (j - i) * .01 < .28 and j < nn: pass                      # a short gap stays inside the stretch
    i = j
merged = []
for s in segs:
    if merged and s[0] - merged[-1][1] < .28: merged[-1][1] = s[1]
    else: merged.append(s)
nz = lambda s: re.sub(r"[^\w]", "", unicodedata.normalize("NFC", s.lower()))
H = []
for k, (s0, s1) in enumerate(merged):
    a0 = max(0, s0 - .15); x = z[int(a0 * 16000): int((s1 + .15) * 16000)]
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "f32le", "-ar", "16000", "-ac", "1", "-i", "-", "build/_seg.wav"], input=x.tobytes(), check=True)
    subprocess.run([f"{WH}/main", "-m", f"{WH}/ggml-medium.bin", "-l", "vi", "-ml", "1", "-sow", "-oj", "-of", "build/_seg", "-f", "build/_seg.wav"], capture_output=True, check=True)
    for tk in json.load(open("build/_seg.json"))["transcription"]:
        if nz(tk["text"]): H.append((nz(tk["text"]), min(s1, max(s0, a0 + tk["offsets"]["from"] / 1000)), min(s1 + .05, max(s0, a0 + tk["offsets"]["to"] / 1000))))
print(len(merged), "stretches of speech")
def spread(tokens, t0, t1):
    wt = [max(1, len(nz(w))) for w in tokens]; acc, res = 0, []
    for w, g in zip(tokens, wt): res.append((w, t0 + (t1 - t0) * acc / sum(wt), t0 + (t1 - t0) * (acc + g) / sum(wt))); acc += g
    return res
def align(tokens, ref):
    """tokens: words to time; ref: [(norm, s, e)] heard words. Equal runs take the heard times, the rest share the gaps."""
    sm = difflib.SequenceMatcher(None, [nz(w) for w in tokens], [x[0] for x in ref], autojunk=False); res = [None] * len(tokens); hit = 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1): res[i1 + k] = (tokens[i1 + k], ref[j1 + k][1], ref[j1 + k][2]); hit += 1
    i = 0
    while i < len(tokens):
        if res[i] is None:
            j = i
            while j < len(tokens) and res[j] is None: j += 1
            t0 = res[i - 1][2] if i else 0.0; t1 = res[j][1] if j < len(tokens) else DUR - .5
            res[i:j] = spread(tokens[i:j], t0, max(t1, t0 + .05 * (j - i)))
            i = j
        else: i += 1
    return res, hit / len(tokens)
voice = open(os.environ.get("VOICE_TEXT", "story-voice.md")).read().split()
VT, ratio = align(voice, H)
story = re.sub(r"\[[^\]]*\]", "", open("story.md").read().split("\n", 1)[1]).split()
ST, ratio2 = align(story, [(nz(w), s, e) for w, s, e in VT])
W = [dict(w=w, s=round(s, 3), e=round(max(e, s + .02), 3)) for w, s, e in ST]
for x, y2 in zip(W, W[1:]):
    if y2["s"] < x["s"]: y2["s"] = x["s"]
json.dump(dict(words=W, dur=DUR), open("build/words.json", "w"), ensure_ascii=False, indent=0)
print(f"pauses cut {cut:.1f}s, dur {DUR}, heard {ratio:.0%} of the spoken words, story match {ratio2:.0%}, pace {len(W) / (DUR - .6):.2f} words/s")
print("heard:", " ".join(x[0] for x in H)[:1600])
