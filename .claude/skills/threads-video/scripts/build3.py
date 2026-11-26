# build3.py <film>: batch-3 builder (2026-11-25). Same idea as build.py (Pexels background + Threads cards timed to the narration +
# Topic band), with the owner's three changes: faster pace (voice/fast.wav from mkfast.py, background cut every ~3.4 s with a
# fresh start offset on every pass), a music bed from music.txt (CC BY 4.0, Kevin MacLeod) ducked under the voice, and the card
# sitting lower (top at y=360) instead of at the top edge.
import json, os, subprocess, sys

F = os.path.abspath(sys.argv[1]); B = os.path.dirname(F); name = os.path.basename(F)
VOICE = f"{F}/voice/fast.wav"
spans = json.load(open(f"{F}/voice/fast.map.json"))
cfg = json.load(open(f"{F}/cards.json"))
MUSIC = open(f"{F}/music.txt").read().strip() if os.path.exists(f"{F}/music.txt") else ""   # empty = voice only (owner 2026-11-25: new clips without music)
CARD_Y, CUT, CLIP_START = 360, 3.4, 0.2
paras = [p for p in open(f"{F}/story.txt").read().split("\n\n") if p.strip()]
import re
def n_sent(p): return len([s for s in re.findall(r"[^.?!…]+[.?!…]+[\"”’')]*|[^.?!…]+$", p.replace("\n", " ")) if s.strip()])
counts = [n_sent(p) for p in paras]
assert sum(counts) == len(spans), (counts, len(spans))
first_sent = [sum(counts[:k]) for k in range(len(counts))]
first_para, k = [], 0
for c in cfg["cards"]: first_para.append(k); k += c["paras"]
def dur_of(path): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]))
end = dur_of(VOICE) + 0.8
starts = [0.0] + [spans[first_sent[p]][0] for p in first_para[1:]]
n_cards = len(starts)
ranges = [(starts[i], starts[i + 1] if i + 1 < n_cards else end) for i in range(n_cards)]
print(name, "cards", [(round(a, 2), round(b, 2)) for a, b in ranges], "dur", round(end, 2))

ids = next(l.split()[1:] for l in open(f"{B}/bg.txt") if l.split()[0] == name)
seq, acc, i = [], 0.0, 0
while acc < end:
    c = ids[i % len(ids)]; pass_no = i // len(ids); cd = dur_of(f"{F}/bg/{c}.mp4")
    start = CLIP_START + pass_no * CUT                      # a fresh stretch of the clip on every pass
    if cd - start < CUT + 0.3: start = CLIP_START
    d = min(CUT, cd - start - 0.1); seq.append((c, start, d)); acc += d; i += 1
inputs, filt = [], []
for j, (c, st, d) in enumerate(seq):
    inputs += ["-ss", f"{st:.3f}", "-t", f"{d:.3f}", "-i", f"{F}/bg/{c}.mp4"]
    filt.append(f"[{j}:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,"
                f"eq=brightness=-0.05:saturation=0.85[b{j}]")
n = len(seq)
filt.append("".join(f"[b{j}]" for j in range(n)) + f"concat=n={n}:v=1:a=0,trim=0:{end:.3f},setpts=PTS-STARTPTS[bg]")
inputs += ["-loop", "1", "-i", f"{F}/cards/band.png"]
filt.append(f"[bg][{n}:v]overlay=0:0:shortest=1[v0]")
for k2, (a, b) in enumerate(ranges):
    inputs += ["-loop", "1", "-i", f"{F}/cards/card{k2}.png"]
    filt.append(f"[v{k2}][{n + 1 + k2}:v]overlay=40:{CARD_Y}:enable='between(t,{a:.3f},{b:.3f})':shortest=1[v{k2 + 1}]")
inputs += ["-i", VOICE] + (["-stream_loop", "-1", "-t", f"{end:.3f}", "-i", MUSIC] if MUSIC else [])
va, ma = n + 1 + n_cards, n + 2 + n_cards
if MUSIC:
    filt.append(f"[{va}:a]apad=whole_dur={end:.3f},loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,asplit=2[vo][vsc]")
    filt.append(f"[{ma}:a]aresample=48000,loudnorm=I=-27:TP=-3:LRA=7,afade=t=in:d=1.2,afade=t=out:st={end - 2.2:.3f}:d=2.2[mu]")
    filt.append("[mu][vsc]sidechaincompress=threshold=0.02:ratio=5:attack=20:release=450:makeup=1[md]")
    filt.append("[vo][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.2:LRA=11,aresample=48000[a]")
else:
    filt.append(f"[{va}:a]apad=whole_dur={end:.3f},loudnorm=I=-14:TP=-1.2:LRA=11,aresample=48000[a]")
os.makedirs(f"{F}/out", exist_ok=True)
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(filt),
                "-map", f"[v{n_cards}]", "-map", "[a]", "-t", f"{end:.3f}", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
                "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{F}/out/video.mp4"], check=True)
print(f"{F}/out/video.mp4")
