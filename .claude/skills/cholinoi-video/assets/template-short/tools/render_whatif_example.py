# render.py: "Cục đòn bánh tét trên tay Johnny" vertical Short (1080x1920, 30 fps), layout of valentine-fat-short / scary-monsters-short:
# image band 0-1460 (stills with a slow Ken Burns <= 1.06, anime clips with burned subs cropped), navy band below with
# subtitles (story.md spelling, timed by build/words.json), red-outlined telops (no boxes).
#   render.py                      -> build/video.mp4 (no audio; tools/mux.sh adds it)
#   render.py --board out.jpg      -> storyboard: the middle frame of every shot, shot number + time under it
#   render.py out.mp4 t0 t1        -> only that stretch
# Shots start on a spoken phrase (AT), so a new voice take moves every cut with it.
import json, os, re, subprocess, sys, unicodedata
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FPS, WD, HT, BAND = 30, 1080, 1920, 1460
NAVY = (12, 20, 44); RED = (226, 58, 58)   # deep navy band, red telop outline (this Short's look)
FJ = "fonts/DelaGothicOne-Regular.ttf"
FB = "fonts/BeVietnamPro-Black.ttf"
A = json.load(open("build/words.json")); W = A["words"]; DUR = A["dur"]
BIG = "src/Leli2QmAtyk.mp4"   # Satô Benkei "Notorious B.I.G vs Buccellati's gang" (burned English subs at the bottom -> crop_b)
MIH = "src/cx0AiMDbBLM.mp4"   # Alma Torran "Pucci and Made In Heaven Reset The Entire JoJo Universe" 45 s (burned subs near the end -> crop_b)
EP = "src/Ep9JIsFiGxc.mp4"   # Mrxuo "Pucci achieves Made in Heaven" 4K, clean (no burned subs)
MEMES = json.load(open("build/memes.json")) if os.path.exists("build/memes.json") else []
nz = lambda s: re.sub(r"[^\w]", "", unicodedata.normalize("NFC", s.lower()))
def AT(phrase, n=1):
    """Start time of the n-th place the phrase is spoken."""
    p = [nz(x) for x in phrase.split()]; hit = 0
    for i in range(len(W) - len(p) + 1):
        if [nz(w["w"]) for w in W[i:i + len(p)]] == p:
            hit += 1
            if hit == n: return W[i]["s"]
    raise SystemExit(f"AT: phrase not spoken: {phrase!r} #{n}")
def V(src, ss, f=.5, z=1.0, crop_b=0.0, rate=1.0): return dict(k="v", src=src, ss=ss, f=f, z=z, crop_b=crop_b, rate=rate)
def I(img, cx=.5, cy=.5, z0=1.0, z1=1.06, cx1=None, cy1=None, bg=False): return dict(k="i", img="img/" + img, cx=cx, cy=cy, z0=z0, z1=z1, cx1=cx1, cy1=cy1, bg=bg)
def T(text, y=170, size=110, at=0.0, jp=False): return dict(text=text, y=y, size=size, at=at, jp=jp)
LOW = 1200; CB = .2
SHOTS = [  # (start, cell, telops)
    (0.0, V(BIG, 90.3, .5, crop_b=CB), [T("AI CHẠY\nLẸ HƠN?", 140, 150)]),
    (AT("Made in Heaven thì"), V(EP, 18, .5), [T("MADE IN HEAVEN", LOW, 100)]),
    (AT("Chào mừng"), V(BIG, 133, .5, crop_b=CB), []),
    (AT("Trên bảng chỉ số"), V(EP, 49, .5), [T("TỐC ĐỘ VÔ HẠN", 150, 110)]),
    (AT("Nhưng cách tụi nó"), V(BIG, 136, .5, crop_b=CB), []),
    (AT("Notorious bi ai gi của Carne"), V(BIG, 86, .5, crop_b=CB), [T("NOTORIOUS B.I.G", LOW, 100)]),
    (AT("mù hoàn toàn"), V(BIG, 112, .5, crop_b=CB), []),
    (AT("cứ cảm được"), V(BIG, 126, .5, crop_b=CB), []),
    (AT("lao theo vật"), V(BIG, 184, .5, crop_b=CB), [T("VẬT NHANH NHẤT", LOW, 100)]),
    (AT("ép mình vượt"), V(BIG, 136, .5, crop_b=CB), []),
    (AT("Nó từng rượt kịp"), V(BIG, 190, .5, crop_b=CB), []),
    (AT("cả máy bay"), V(BIG, 229.2, .5, crop_b=CB), [T("800 KM/H", 150, 150)]),
    (AT("lại còn ăn"), V(BIG, 92, .5, crop_b=CB), []),
    (AT("đòn đánh của Stand"), V(BIG, 95, .5, crop_b=CB), []),
    (AT("Còn Made in Heaven của"), V(EP, 70, .5), [T("MADE IN HEAVEN", LOW, 100)]),
    (AT("Nó tăng tốc thời gian"), V(MIH, 24, .5, crop_b=CB), []),
    (AT("làm pu chi lẹ hơn"), V(EP, 17, .5), []),
    (AT("chém cổ người ta"), V(EP, 61, .5), []),
    (AT("trong chớp mắt"), V(EP, 53, .5), []),
    (AT("tăng miết tới"), V(MIH, 33, .5, crop_b=CB), []),
    (AT("khởi động lại vũ trụ"), V(MIH, 36, .5, crop_b=CB), []),
    (AT("Truyện không có kèo"), V(MIH, 11, .5, crop_b=CB), [T("MÌNH ĐOÁN", 150, 150)]),
    (AT("Nếu pu chi lao vô trước"), V(EP, 25, .5), []),
    (AT("Notorious bi ai gi sẽ"), V(BIG, 136, .5, crop_b=CB), []),
    (AT("Nhưng pu chi chỉ cần"), V(EP, 57, .5), []),
    (AT("hoặc nhảy xuống biển"), V(MIH, 13, .5, crop_b=CB), []),
    (AT("nơi sóng nước"), V(MIH, 4, .5, crop_b=CB), []),
    (AT("làm con quái"), V(BIG, 102, .5, crop_b=CB), []),
    (AT("rồi đứng ngoài"), V(MIH, 33, .5, crop_b=CB), []),
    (AT("tới vô hạn"), V(MIH, 38, .5, crop_b=CB), []),
    (AT("pu chi đâu cần"), V(EP, 17, .5), []),
    (AT("Theo bạn thì"), V(EP, 14, .5), [T("THOÁT NỔI\nKHÔNG?", 150, 150)]),
    (AT("Chô li nói và"), V(BIG, 156, .5, crop_b=CB), []),
]
SH = [(a[0], b[0], a[1], a[2]) for a, b in zip(SHOTS, SHOTS[1:] + [(DUR,)])]
for s in SH: assert s[1] > s[0] + .3, ("shot too short or out of order", s[0], s[1], s[2].get("img", s[2].get("ss")))
# ---------------- subtitles ----------------
txt = re.sub(r"\[[^\]]*\]", "", open("story.md").read()).replace("B.I.G", "B\u00a7I\u00a7G")
SUBREP = [("tám trăm cây số", "800 cây số")]
for a, b in SUBREP: assert a in txt, a; txt = txt.replace(a, b)
SC = [c.strip() for c in re.findall(r"[^.,?!]+[.,?!]", txt)]; VC = []; cur = []
for i, w in enumerate(W):
    cur.append(i)
    if w["w"][-1] in ".,?!": VC.append(cur); cur = []
assert len(SC) == len(VC), (len(SC), len(VC))
CUES = []
for k, (s, c) in enumerate(zip(SC, VC)):
    nxt = W[VC[k + 1][0]]["s"] if k + 1 < len(VC) else DUR
    s0, s1 = W[c[0]]["s"], min(W[c[-1]]["e"] + .25, nxt); ws = s.split(); n = -(-len(s) // 46)   # long clause -> pieces of <= ~46 letters
    SOFT = {"là", "thì", "mà", "và", "nên", "rồi", "vì", "để", "khi", "còn"}       # break before a function word, never inside a compound
    cut = [0] + [min(range(1, len(ws)), key=lambda j: abs(len(" ".join(ws[:j])) - len(s) * k2 / n) + (0 if ws[j].lower() in SOFT else 14)) for k2 in range(1, n)] + [len(ws)]
    for a2, b2 in zip(cut, cut[1:]):
        fa, fb = len(" ".join(ws[:a2])) / len(s), len(" ".join(ws[:b2])) / len(s)
        CUES.append((s0 + (s1 - s0) * fa, s0 + (s1 - s0) * fb, " ".join(ws[a2:b2]).replace("\u00a7", ".")))
fonts = {}
def font(sz):
    if sz not in fonts: fonts[sz] = ImageFont.truetype(FB, sz)
    return fonts[sz]
def wrap(text, f, maxw):
    words = text.split(); lines = [""]
    for w in words:
        t = (lines[-1] + " " + w).strip()
        if f.getlength(t) <= maxw: lines[-1] = t
        else: lines.append(w)
    if len(lines) == 2:  # balance two lines
        best = None
        for j in range(1, len(words)):
            a, b = " ".join(words[:j]), " ".join(words[j:])
            if max(f.getlength(a), f.getlength(b)) <= maxw:
                sc = abs(f.getlength(a) - f.getlength(b))
                if best is None or sc < best[0]: best = (sc, [a, b])
        if best: lines = best[1]
    return lines
cache = {}
def text_layer(key, lines, f, fill, stroke, sw, lh):
    if key in cache: return cache[key]
    h = int(lh * len(lines) + sw * 2 + f.size * .45); im = Image.new("RGBA", (WD, h)); d = ImageDraw.Draw(im)
    for n, ln in enumerate(lines):
        assert f.getlength(ln) + 2 * sw <= WD - 30, ("text wider than the frame", ln)
        d.text((WD // 2, int(sw + f.size * .3 + n * lh)), ln, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke, anchor="ma")
    cache[key] = im; return im
def sub_layer(i):
    f = font(60); lines = wrap(CUES[i][2], f, 980); assert len(lines) <= 2, ("subtitle over two lines", CUES[i][2])
    return text_layer(("sub", i), lines, f, (255, 255, 255), (0, 0, 0), 7, 80)
def telop_layer(t):
    f = ImageFont.truetype(FJ, t["size"]) if t.get("jp") else font(t["size"]); lines = t["text"].split("\n")
    return text_layer(("tel", t["text"], t["size"]), lines, f, (255, 235, 60) if t.get("jp") else (255, 255, 255), (20, 20, 20) if t.get("jp") else RED, max(6, t["size"] // 9), int(t["size"] * 1.25))
# ---------------- pictures ----------------
imgs = {}
def load(p):
    if p not in imgs:
        im = Image.open(p).convert("RGBA")
        if im.getextrema()[3][0] < 250:  # transparent cut-out: put it on navy
            bg = Image.new("RGBA", im.size, NAVY + (255,)); bg.alpha_composite(im); im = bg
        imgs[p] = im.convert("RGB")
    return imgs[p]
def cover(im, w, h, cx, cy, z):
    iw, ih = im.size; s = max(w / iw, h / ih) * z; cw, ch = w / s, h / s
    x0 = min(max(cx * iw - cw / 2, 0), iw - cw); y0 = min(max(cy * ih - ch / 2, 0), ih - ch)
    return im.resize((w, h), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))
def contain_on_blur(im, w, h, z, key):
    k = ("blur", key, w, h)
    if k not in imgs: imgs[k] = cover(im, w, h, .5, .5, 1.0).filter(ImageFilter.GaussianBlur(30)).point(lambda v: int(v * .55))
    out = imgs[k].copy(); iw, ih = im.size; s = min(w / iw, h / ih) * z
    r = im.resize((max(1, int(iw * s)), max(1, int(ih * s))), Image.BICUBIC)
    out.paste(r, (int(w / 2 - r.width / 2), int(h / 2 - r.height / 2))); return out
def ease(p): return p * p * (3 - 2 * p)
def still(c, p, w, h):
    im = load(c["img"]); z = c["z0"] + (c["z1"] - c["z0"]) * ease(p)
    cx = c["cx"] + ((c["cx1"] if c["cx1"] is not None else c["cx"]) - c["cx"]) * ease(p)
    cy = c["cy"] + ((c["cy1"] if c["cy1"] is not None else c["cy"]) - c["cy"]) * ease(p)
    if c["bg"]: return contain_on_blur(im, w, h, z, c["img"])
    return cover(im, w, h, cx, cy, z)
def video_frames(c, t0, t1, w, h):
    n = int(round((t1 - t0) * FPS)) + 2
    vf = (f"crop=iw:ih*{1 - c['crop_b']}:0:0,crop='min(iw,ih*{w}/{h})/{c['z']}':'min(ih,iw*{h}/{w})/{c['z']}':"
          f"'max(0,min(iw-ow,{c['f']}*iw-ow/2))':'(ih-oh)/2',scale={w}:{h}:flags=lanczos,setpts=PTS/{c['rate']},fps={FPS}")
    raw = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-ss", str(c["ss"]), "-i", c["src"], "-t", f"{(n / FPS + .2) * c['rate']:.3f}", "-an", "-vf", vf,
                          "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)
BG = Image.new("RGB", (WD, HT), NAVY); d = ImageDraw.Draw(BG)
for y in range(BAND, HT, 24): d.line([(0, y), (WD, y)], fill=(18, 28, 62), width=10)
d.rectangle([0, BAND, WD, BAND + 10], fill=RED)
vcache = {}
def frame(t, subs=True):
    si = next(i for i, s in enumerate(SH) if s[0] <= t < s[1] or i == len(SH) - 1)
    t0, t1, c, tel = SH[si]; p = min(1, max(0, (t - t0) / (t1 - t0))); fr = BG.copy()
    if c["k"] == "v":
        if si not in vcache: vcache.clear(); vcache[si] = video_frames(c, t0, t1, WD, BAND)
        arr = vcache[si]; pic = Image.fromarray(arr[min(len(arr) - 1, int((t - t0) * FPS))])
    else: pic = still(c, p, WD, BAND)
    k = (t - t0) * FPS
    if k < 5 and si > 0:  # small punch-in on every cut
        s = 1.04 - .04 * k / 5; pw, ph = int(WD * s), int(BAND * s); pic = pic.resize((pw, ph), Image.BILINEAR).crop(((pw - WD) // 2, (ph - BAND) // 2, (pw - WD) // 2 + WD, (ph - BAND) // 2 + BAND))
    fr.paste(pic, (0, 0))
    for tl in tel:
        if t - t0 < tl["at"]: continue
        L = telop_layer(tl); a = 1 if si == 0 and tl["at"] == 0 else min(1, (t - t0 - tl["at"]) * FPS / 4); y = tl["y"] - (1 - a) * 30   # frame 0 already carries the title, like the cover
        if a < 1: L = L.copy(); L.putalpha(L.getchannel("A").point(lambda v: int(v * a)))
        fr.paste(L, (0, int(y)), L)
    ci = next((i for i, (a, b, s) in enumerate(CUES) if a <= t < b), None)
    if subs and ci is not None:
        L = sub_layer(ci); fr.paste(L, (0, BAND + 60), L)
    return fr
if len(sys.argv) > 2 and sys.argv[1] == "--board":
    cols = 9; rows = (len(SH) + cols - 1) // cols; tw, th = 216, 384; S = Image.new("RGB", (cols * tw, rows * (th + 30)), (15, 15, 15)); dd = ImageDraw.Draw(S)
    for i, s in enumerate(SH):
        f = frame(min(s[1] - .05, max((s[0] + s[1]) / 2, s[0] + max((tl["at"] for tl in s[3]), default=0) + .3))).resize((tw - 4, th - 4), Image.LANCZOS)
        x, y = (i % cols) * tw, (i // cols) * (th + 30); S.paste(f, (x + 2, y + 2))
        dd.text((x + 4, y + th), f"{i + 1}  {s[0]:.1f}-{s[1]:.1f}s {'CLIP' if s[2]['k'] == 'v' else ''}", font=font(18), fill=(255, 230, 120))
    S.save(sys.argv[2], quality=88); print("board", sys.argv[2], len(SH), "shots", "longest %.1fs" % max(s[1] - s[0] for s in SH)); sys.exit()
if len(sys.argv) > 2 and sys.argv[1] == "--ends":   # first + last frame of every shot, to catch shot-cut leakage at clip edges
    cols = 8; tw, th = 216, 384; rows = (len(SH) * 2 + cols - 1) // cols; S = Image.new("RGB", (cols * tw, rows * (th + 24)), (15, 15, 15)); dd = ImageDraw.Draw(S)
    for i, s in enumerate(SH):
        for j, tt in enumerate((s[0] + .12, s[1] - .06)):
            k = i * 2 + j; f = frame(tt, subs=False).resize((tw - 4, th - 4), Image.LANCZOS); x, y = (k % cols) * tw, (k // cols) * (th + 24)
            S.paste(f, (x + 2, y + 2)); dd.text((x + 4, y + th), f"{i + 1}{'ab'[j]} {tt:.1f}s", font=font(16), fill=(255, 230, 120))
    S.save(sys.argv[2], quality=85); print("ends", sys.argv[2]); sys.exit()
if len(sys.argv) > 2 and sys.argv[1] == "--thumb": frame(0.0, subs=False).save(sys.argv[2], quality=93); print("thumb", sys.argv[2]); sys.exit()
out = sys.argv[1] if len(sys.argv) > 1 else "build/video.mp4"
only = (float(sys.argv[2]), float(sys.argv[3])) if len(sys.argv) > 3 else None
ff = subprocess.Popen(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{WD}x{HT}", "-r", str(FPS), "-i", "-",
                       "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
NF = int(round(DUR * FPS))
for fi in range(NF):
    t = fi / FPS
    if only and not (only[0] <= t < only[1]): continue
    ff.stdin.write(frame(t).tobytes())
ff.stdin.close(); ff.wait(); print("frames", NF, "->", out)
