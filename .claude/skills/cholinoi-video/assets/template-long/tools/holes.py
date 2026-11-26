# holes.py: open a hole in build/voice.wav after every [CLIP]/[MEME] mark of story.md, play the clip's ORIGINAL audio
# there (audio.py reads build/memes.json), shift every later word. Run AFTER pauses.py + check_pauses (FLAGS 0).
# Each hole = PAD + clip + PAD, placed in the middle of the measured pause after the anchor word (never inside speech).
import json, os, re, subprocess
import numpy as np
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SR = 48000; PAD = 0.25
# order = order of the marks in story.md; sub = Vietnamese line shown under a clip that speaks
INS = [
    dict(kind="meme", src="src/9SGxvmde8_o.mp4", ss=17.3, dur=1.8),                                   # Kakyoin rero rero
    dict(kind="clip", src="src/FAwbIS45Tjw.mp4", ss=38.2, dur=3.3, sub="The World! Thời gian, ngừng lại!"),
    dict(kind="clip", src="src/FAwbIS45Tjw.mp4", ss=613.8, dur=5.0),                                  # The World shatters, DIO splits
    dict(kind="clip", src="src/apTcEcrTyp8.mp4", ss=1126.9, dur=4.6, sub="Nhờ ngươi mà ta sống lại rồi đây!"),
    dict(kind="meme", src="src/P-3GOo_nWoc.mp4", ss=23.9, dur=2.3),                                   # Oh my God!
    dict(kind="meme", src="src/FAwbIS45Tjw.mp4", ss=92.6, dur=2.4),                                   # DIO laughs in his aura
    dict(kind="clip", src="src/EWxkWkUxNg0.mp4", ss=35.6, dur=4.6, sub="Tìm sự yên lòng chính là mục đích của mọi con người."),
]
body = open("story.md").read().split("\n", 1)[1]
marks = [m for m in re.finditer(r"\[(CLIP|MEME):[^\]]*\]", body)]
assert len(marks) == len(INS), (len(marks), len(INS))
A = json.load(open("build/words.json")); W = A["words"]
anchors = [len(re.sub(r"\[[^\]]*\]", "", body[: m.start()]).split()) - 1 for m in marks]
def sil(f):
    r = subprocess.run(["ffmpeg", "-nostdin", "-i", f, "-af", "silencedetect=n=-40dB:d=0.1", "-f", "null", "-"], capture_output=True, text=True).stderr
    return list(zip([float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)], [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]))
S = sil("build/voice.wav")
x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", "build/voice.wav", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
cuts = []
for k, m in zip(anchors, INS):
    w = W[k]; nxt = W[k + 1]["s"] if k + 1 < len(W) else w["e"] + .5
    c = [(a, b) for a, b in S if a >= w["e"] - .25 and a <= nxt]
    if not c: raise SystemExit(f"no pause after {w['w']!r} @ {w['e']}")
    a, b = c[0]; t = round((a + b) / 2, 3); d = m["dur"] + 2 * PAD
    print(f"hole after {w['w']!r:16} pause {a:.2f}-{b:.2f} -> cut at {t:.2f}, +{d:.2f}s")
    cuts.append((t, d, m))
out, last, memes, shift = [], 0, [], 0.0
for t, d, m in cuts:
    i = int(t * SR); out += [x[last:i], np.zeros(int(d * SR), np.float32)]; last = i
    memes.append(dict(m, t=round(t + shift + PAD, 3))); shift += d
out.append(x[last:]); y = np.concatenate(out)
subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "build/voice.wav"], input=y.tobytes(), check=True)
sh = lambda tt: tt + sum(d for ti, d, _ in cuts if ti <= tt)
for w in W: w["s"] = round(sh(w["s"]), 3); w["e"] = round(sh(w["e"]), 3)
A["dur"] = round(A["dur"] + shift, 3)
json.dump(A, open("build/words.json", "w"), ensure_ascii=False, indent=0)
json.dump(memes, open("build/memes.json", "w"), ensure_ascii=False, indent=1)
print("holes", len(memes), "added", round(shift, 2), "s, dur", A["dur"])
