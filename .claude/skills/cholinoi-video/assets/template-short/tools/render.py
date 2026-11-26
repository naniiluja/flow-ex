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
NAVY = (34, 14, 50); RED = (214, 72, 168)   # Tusk purple band, pink telop outline (this Short's look)
FJ = "fonts/DelaGothicOne-Regular.ttf"
FB = "fonts/BeVietnamPro-Black.ttf"
A = json.load(open("build/words.json")); W = A["words"]; DUR = A["dur"]
B9 = "src/ep9_clip.mp4"   # ep 9 clip z1yibfqT84E (English dub, no burned subs): dinosaur lunge, nail shot 96-106 s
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
LOW = 1200
SHOTS = [  # (start, cell, telops)
    (0.0, V(B9, 102.9, .45, rate=.35), [T("CỤC GÌ ĐÂY?", 150, 140)]),
    (AT("Mỗi lần bắn"), I("Johnny_Star_Hand_Tusk.png", .62, .62, 1.0, 1.06), []),
    (AT("lại hiện ra"), V(B9, 103.0, .4, rate=.35), []),
    (AT("Vậy mà tới giờ"), I("hand2.jpg", .3, .35, 1.0, 1.06), [T("CHƯA AI BIẾT", LOW, 130)]),
    (AT("Tập chín"), V(B9, 97.8, .55), [T("TẬP 9", 150, 150)]),
    (AT("Khứa liệt hai"), V(B9, 101.5, .5), []),
    (AT("chỉ chĩa được"), V(B9, 102.15, .55, rate=.5), []),
    (AT("Móng tay khứa xoay"), V(B9, 102.6, .5, rate=.45), []),
    (AT("rồi bay thẳng"), V(B9, 104.7, .5, rate=.6), []),
    (AT("Đúng lúc đó"), V(B9, 103.4, .4, rate=.35), []),
    (AT("và cái cục"), I("hand1.jpg", .22, .3, 1.5, 1.6), []),
    (AT("Tusk nghĩa là"), I("Tusk_ACT1_SBR_Infobox_Anime.png", .5, .5, bg=True), [T("TUSK", 150, 150), T("= CÁI NGÀ", LOW, 140, at=.6)]),
    (AT("Mà cái ngà thật"), I("Tusk_ACT1_SBR_Infobox_Anime.png", .44, .5, 1.6, 1.75), []),
    (AT("Cục trên tay Johnny thì"), I("hand1.jpg", .25, .35, 1.0, 1.06), []),
    (AT("lồi ra mấy"), I("SBR_Chapter_30.jpg", .76, .15, 2.6, 2.7), []),
    (AT("Bác Araki vẽ cục"), I("SBR_Chapter_30.jpg", .74, .15, 1.6, 1.7), [T("BÌA CHƯƠNG 30", LOW, 110)]),
    (AT("và bốn mươi hai"), I("SBR_Chapter_42.jpg", .55, .45, 1.0, 1.06), [T("BÌA CHƯƠNG 42", 150, 110)]),
    (AT("nhưng mình chưa thấy"), I("SBR_Chapter_28_Cover_B.jpg", .5, .25, 1.0, 1.06), []),
    (AT("Bên Nhật"), I("SBR_Chapter_42.jpg", .57, .5, 1.8, 1.9), [T("MIẾNG BẢO HỘ?", LOW, 110, at=.8)]),
    (AT("có fan thấy"), I("SBR_Chapter_30.jpg", .76, .15, 2.4, 2.5), [T("LƯNG BỌ\nCÁNH CỨNG?", LOW - 120, 110)]),
    (AT("Manh mối nằm"), I("SBR_Chapter_42.jpg", .58, .55, 1.6, 1.7), []),
    (AT("Sao trên tay Johnny"), I("SBR_Chapter_42.jpg", .5, .45, 2.2, 2.3), []),
    (AT("y chang sao"), I("Tusk_ACT1_SBR_Infobox_Manga.png", .5, .4, 1.0, 1.06, bg=True), []),
    (AT("Bác Araki kể"), I("Tusk_ACT1_SBR_Infobox_Manga.png", .5, .5, 1.0, 1.06), []),
    (AT("theo con kỳ giông"), I("axolotl.jpg", .62, .55, 1.0, 1.06), []),
    (AT("mà dân nuôi"), I("axolotl.jpg", .7, .6, 1.2, 1.28), [T("CÁ KHỦNG LONG", LOW, 110)]),
    (AT("Ngoài đời, con này"), I("axolotl.jpg", .25, .7, 1.3, 1.4), [T("MỌC LẠI CHÂN", LOW, 120)]),
    (AT("Johnny cũng vậy"), V(B9, 102.6, .5, rate=.5), [T("MỌC LẠI MÓNG", LOW, 120, at=.8)]),
    (AT("Bằng chứng chắc nhất"), I("SBR_Chapter_43.jpg", .5, .5, 1.0, 1.06, bg=True), [T("CHƯƠNG 43", 150, 140)]),
    (AT("con Tusk lớn lên"), I("Act2firstappearance.png", .55, .3, 1.0, 1.06), [T("ACT2", 150, 150)]),
    (AT("Lúc đó trên tay"), I("Act2johnny.jpg", .2, .45, 1.0, 1.06), []),
    (AT("còn cục đòn bánh tét thì"), I("Act2johnny.jpg", .2, .45, 1.6, 1.7), [T("CỤC KIA ĐÂU?", LOW - 320, 110)]),
    (AT("Vậy cục đòn bánh tét"), I("hand1.jpg", .3, .4, 1.0, 1.06), []),
    (AT("Khả năng cao"), I("Tusk_Reveals.png", .55, .45, 1.0, 1.06), []),
    (AT("lớn rồi thì"), I("Act2johnny.jpg", .5, .2, 1.0, 1.06), []),
    (AT("Chô li nói"), V(B9, 104.2, .45, rate=.5), []),
]
SH = [(a[0], b[0], a[1], a[2]) for a, b in zip(SHOTS, SHOTS[1:] + [(DUR,)])]
for s in SH: assert s[1] > s[0] + .3, ("shot too short or out of order", s[0], s[1], s[2].get("img", s[2].get("ss")))
# ---------------- subtitles ----------------
txt = re.sub(r"\[[^\]]*\]", "", open("story.md").read().split("\n", 1)[1])
SUBREP = [("Tập chín", "Tập 9"), ("chương ba mươi và bốn mươi hai", "chương 30 và 42"), ("chương bốn mươi ba", "chương 43")]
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
        CUES.append((s0 + (s1 - s0) * fa, s0 + (s1 - s0) * fb, " ".join(ws[a2:b2])))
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
