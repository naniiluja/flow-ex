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

# Gaps = beats inserted into the voice timeline: [{card, cut, dur, sfx, image, read_to}] sorted by cut.
#  - meme (meme_slots.py gate): a still + SFX in the middle of the pause after card k.
#  - zoom (cards.json card key "zoom": {"img", "kind"}, 2026-12-03): the card's own picture pops up full-size with a whoosh.
#      kind "text": the picture is words, so the LAST paragraph of the card is the voice reading them: the gap sits before that paragraph
#                   (whoosh + a beat of waiting), the picture stays up until the reading ends. kind "photo": no reading, hold ~2 s to look.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import meme_slots
ZOOM_SFX, ZOOM_TEXT_WAIT, ZOOM_PHOTO_HOLD, ZOOM_TAIL, POP_S = f"{meme_slots.SFX_DIR}/fast-whoosh.wav", 1.0, 2.2, 0.4, 0.4
def last_sent(k): return (first_sent[first_para[k + 1]] if k + 1 < n_cards else len(spans)) - 1
def mid(i): return (spans[i][1] + spans[i + 1][0]) / 2 if i + 1 < len(spans) else spans[i][1] + 0.1   # middle of the pause after sentence i
gaps = []
for m in meme_slots.load_memes(F):
    k = m["after_card"]; assert k + 1 < n_cards, f"meme after card {k}: it is the last card"
    gaps.append({**m, "card": k, "cut": mid(last_sent(k)), "read_to": None})
for k, c in enumerate(cfg["cards"]):
    z = c.get("zoom")
    if not z: continue
    img = f"{F}/{z['img']}"; assert os.path.exists(img), f"zoom picture missing: {img}"
    if z["kind"] == "text":
        fs = first_sent[first_para[k] + c["paras"] - 1]; assert fs > first_sent[first_para[k]], f"card {k}: zoom text needs card text before the picture's own paragraph"
        gaps.append({"card": k, "cut": mid(fs - 1) - 0.01, "dur": ZOOM_TEXT_WAIT, "sfx": ZOOM_SFX, "image": img, "read_to": spans[last_sent(k)][1]})
    else:
        gaps.append({"card": k, "cut": mid(last_sent(k)) - 0.01, "dur": ZOOM_PHOTO_HOLD, "sfx": ZOOM_SFX, "image": img, "read_to": None})
gaps.sort(key=lambda g: g["cut"])   # a zoom and a meme after the same card: zoom first (its cut is 0.01 earlier)
for j, g in enumerate(gaps):
    g["new_start"] = g["cut"] + sum(h["dur"] for h in gaps[:j])
def shift(t): return t + sum(g["dur"] for g in gaps if g["cut"] <= t)
if gaps:
    first_gap = {}
    for g in gaps: first_gap.setdefault(g["card"], g["new_start"])   # the card leaves the screen when its first gap starts
    ranges = [(shift(a), first_gap.get(i, shift(b))) for i, (a, b) in enumerate(ranges)]
    end += sum(g["dur"] for g in gaps)
    for g in gaps:   # window the picture stays on screen
        nxt = shift(starts[g["card"] + 1]) if g["card"] + 1 < n_cards else end
        g["ov"] = (g["new_start"], g["new_start"] + g["dur"] if g["read_to"] is None else min(shift(g["read_to"]) + ZOOM_TAIL, nxt))
    vin, vf, labels, prev = ["-i", VOICE], [], [], 0.0
    for j, g in enumerate(gaps):
        vf.append(f"[0:a]atrim={prev:.3f}:{g['cut']:.3f},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo[s{j}]")
        if g["sfx"]:
            vin += ["-i", g["sfx"]]
            vf.append(f"[{len(vin) // 2 - 1}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=0.6,apad=whole_dur={g['dur']:.3f},atrim=0:{g['dur']:.3f}[g{j}]")
        else:
            vf.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{g['dur']:.3f}[g{j}]")
        labels += [f"[s{j}]", f"[g{j}]"]; prev = g["cut"]
    vf.append(f"[0:a]atrim=start={prev:.3f},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo[sl]")
    labels.append("[sl]")
    vf.append("".join(labels) + f"concat=n={len(labels)}:v=0:a=1[out]")
    VOICE = f"{F}/voice/fast_meme.wav"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *vin, "-filter_complex", ";".join(vf), "-map", "[out]", VOICE], check=True)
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
last_v = f"v{n_cards}"
for q, g in enumerate(gaps):
    a, b = g["ov"]; mi = n + 1 + n_cards + q
    pop = f"(0.55+0.45*(1-pow(1-clip((t-{a:.3f})/{POP_S},0,1),3)))"   # the picture grows from 55% to full size in POP_S seconds, easing out
    inputs += ["-loop", "1", "-i", g["image"]]
    filt.append(f"[{last_v}]drawbox=x=0:y=0:w=iw:h=ih:color=black@0.6:t=fill:enable='between(t,{a:.3f},{b:.3f})'[d{q}]")
    filt.append(f"[{mi}:v]scale=960:1300:force_original_aspect_ratio=decrease,format=rgba,"
                f"scale=w='trunc(iw*{pop}/2)*2':h='trunc(ih*{pop}/2)*2':eval=frame[m{q}]")
    filt.append(f"[d{q}][m{q}]overlay=(W-w)/2:(H-h)/2:enable='between(t,{a:.3f},{b:.3f})':shortest=1[w{q}]")
    last_v = f"w{q}"
inputs += ["-i", VOICE] + (["-stream_loop", "-1", "-t", f"{end:.3f}", "-i", MUSIC] if MUSIC else [])
va, ma = n + 1 + n_cards + len(gaps), n + 2 + n_cards + len(gaps)
if MUSIC:
    filt.append(f"[{va}:a]apad=whole_dur={end:.3f},loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,asplit=2[vo][vsc]")
    filt.append(f"[{ma}:a]aresample=48000,loudnorm=I=-27:TP=-3:LRA=7,afade=t=in:d=1.2,afade=t=out:st={end - 2.2:.3f}:d=2.2[mu]")
    filt.append("[mu][vsc]sidechaincompress=threshold=0.02:ratio=5:attack=20:release=450:makeup=1[md]")
    filt.append("[vo][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.2:LRA=11,aresample=48000[a]")
else:
    filt.append(f"[{va}:a]apad=whole_dur={end:.3f},loudnorm=I=-14:TP=-1.2:LRA=11,aresample=48000[a]")
os.makedirs(f"{F}/out", exist_ok=True)
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(filt),
                "-map", f"[{last_v}]", "-map", "[a]", "-t", f"{end:.3f}", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
                "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{F}/out/video.mp4"], check=True)
print(f"{F}/out/video.mp4")
