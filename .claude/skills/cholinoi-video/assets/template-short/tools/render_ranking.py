# render.py: "Đứa nhóc dễ thương nhất SBR" ranking Short (1080x1920, 30 fps): countdown 4-3-2-1 with a portrait leaderboard strip,
# a character-select grid for the choice beat, and a shaken dinosaur reveal. Layout of the Johnny template:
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
def I(img, cx=.5, cy=.5, z0=1.0, z1=1.06, cx1=None, cy1=None, bg=False, shake=False): return dict(k="i", img="img/" + img, cx=cx, cy=cy, z0=z0, z1=z1, cx1=cx1, cy1=cy1, bg=bg, shake=shake)
def G(mode): return dict(k="g", mode=mode)   # character-select grid: "intro" / "ask" (cards pop in) or "choice" (selector hops, lands on Diego)
def T(text, y=170, size=110, at=0.0, jp=False): return dict(text=text, y=y, size=size, at=at, jp=jp)
LOW = 1200
def RANK(n, name): return [T(f"HẠNG {n}", 1010, 150), T(name, 1215, 105, at=.3)]
YD, MI, MS, MJ, GM, MA, MT = "Young_Diego_Anime.png", "Marco_Infobox_Anime.png", "Marco_Shoes_Anime.png", "MarcoJailedA.png", "Gyro_and_Marco.png", "Marco_Arrested_Anime.png", "Marco_trial_anime.png"
JC, GK, DH, DM = "Johnny_as_child_anime.png", "Gyro_Kid_Outfit.png", "Diego_as_a_child_with_horses_anime.png", "Diego's_Mother_feeding_Diego_anime.png"
SHOTS = [  # (start, cell, telops)
    (0.0, I(YD, .5, .36, 1.3, 1.36), [T("ĐỨA NHÓC\nDỄ THƯƠNG NHẤT\nSTEEL BALL RUN\nLÀ AI?", 900, 86)]),
    (AT("Tập mười"), I(YD, .47, .32, 1.7, 1.8), [T("TẬP 10", 150, 150)]),
    (AT("xếp hạng luôn"), G("intro"), []),
    (AT("Hạng tư"), I(MI, .5, .5, 1.0, 1.06), RANK(4, "MARCO")),
    (AT("Em đánh giày"), I(MS, .5, .5, 1.0, 1.06), []),
    (AT("Tới khi bị nhốt"), I(MJ, .5, .5, 1.0, 1.06), []),
    (AT("Marco là lý do"), I(GM, .5, .5, 1.0, 1.04, bg=True), []),
    (AT("Gyro bị ba la"), I(MA, .5, .5, 1.0, 1.06), []),
    (AT("nên ổng chỉ còn cách"), I(MT, .5, .45, 1.0, 1.06), []),
    (AT("Hạng ba"), I(JC, .5, .5, 1.0, 1.06), RANK(3, "JOHNNY")),
    (AT("đặt tay lên vai"), I(JC, .5, .78, 1.5, 1.55), []),
    (AT("mà mặt lạnh"), I(JC, .5, .36, 1.7, 1.76), []),
    (AT("Ba của Johnny"), I(JC, .5, .5, 1.0, 1.06), []),
    (AT("dù ông bác"), I(JC, .55, .4, 1.3, 1.36), []),
    (AT("Hạng nhì"), I(GK, .5, .5, 1.0, 1.06), RANK(2, "GYRO")),
    (AT("Ba của Gyro"), I(GK, .5, .6, 1.4, 1.46), []),
    (AT("Gyro nhào vô"), I(GK, .5, .35, 1.2, 1.26), []),
    (AT("Ba la một trận"), I(GK, .5, .5, 1.0, 1.06), []),
    (AT("Thằng nhóc tròn mắt"), I(GK, .5, .33, 2.2, 2.3), []),
    (AT("Hạng nhất"), I(YD, .5, .5, 1.0, 1.06), RANK(1, "DIEGO")),
    (AT("thương ngựa"), I(DH, .7, .45, 1.0, 1.06), []),
    (AT("Mà Diego mới"), I(DH, .22, .6, 1.8, 1.9), []),
    (AT("Có bữa"), I(YD, .82, .5, 2.0, 2.1), []),
    (AT("hết chỗ"), I(DM, .5, .55, 1.0, 1.06), []),
    (AT("mẹ chìa"), I(DM, .45, .72, 1.8, 1.9), []),
    (AT("Vậy đứa nào"), G("choice"), []),
    (AT("Mà thằng nhóc"), I(YD, .5, .5, 1.0, 1.06), [T("TẬP 9", 1010, 150, at=AT("tới tập chín") - AT("Mà thằng nhóc"))]),
    (AT("hoá khủng long"), I("Diego_First_Full_Transformation_Anime.png", .3, .45, 1.0, 1.06, shake=True), []),
    (AT("quất đuôi"), I("Scary_Monsters_Leap_Anime.png", .3, .5, 1.0, 1.0, cx1=.72, shake=True), []),
    (AT("rồi nhào vô"), I("Scary_Monsters_Roar_Anime.png", .5, .5, 1.0, 1.06, shake=True), []),
    (AT("Còn bạn"), G("ask"), [T("BẠN CHỌN AI?", 640, 120)]),
    (AT("Chô li nói"), I(YD, .5, .5, 1.0, 1.06), []),
]
T_RANK = {4: AT("Hạng tư"), 3: AT("Hạng ba"), 2: AT("Hạng nhì"), 1: AT("Hạng nhất")}
T_ASK, T_LAND = AT("Vậy đứa nào"), AT("Mình chọn")
SH = [(a[0], b[0], a[1], a[2]) for a, b in zip(SHOTS, SHOTS[1:] + [(DUR,)])]
for s in SH: assert s[1] > s[0] + .3, ("shot too short or out of order", s[0], s[1], s[2].get("img", s[2].get("ss")))
# ---------------- subtitles ----------------
txt = re.sub(r"\[[^\]]*\]", "", open("story.md").read().split("\n", 1)[1])
SUBREP = [("Tập mười", "Tập 10"), ("bốn đứa nhóc", "4 đứa nhóc"), ("Hạng tư", "Hạng 4"), ("chín tuổi", "9 tuổi"), ("Hạng ba", "Hạng 3"), ("Hạng nhì", "Hạng 2"),
          ("Hạng nhất", "Hạng 1"), ("năm tuổi", "5 tuổi"), ("hai bàn tay", "2 bàn tay"), ("tập chín", "tập 9")]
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
# ---------------- ranking leaderboard strip + character-select grid ----------------
PINK = (255, 90, 170)
FACES = {4: (MI, .5, .42, .8), 3: (JC, .5, .40, .8), 2: (GK, .5, .38, .85), 1: (YD, .47, .30, .55)}   # rank -> (image, cx, cy, side / short edge)
def face_sprite(rank, size, dark):
    img, cx, cy, side = FACES[rank]; im = load("img/" + img); iw, ih = im.size; s = side * min(iw, ih)
    x0 = min(max(cx * iw - s / 2, 0), iw - s); y0 = min(max(cy * ih - s / 2, 0), ih - s)
    f = im.resize((size, size), Image.LANCZOS, box=(x0, y0, x0 + s, y0 + s))
    if dark: f = f.point(lambda v: int(v * .13))
    sp = Image.new("RGB", (size + 16, size + 16), (150, 140, 165) if dark else (255, 255, 255)); sp.paste(f, (8, 8)); return sp
SLOT, SGAP, SY = 190, 24, 60
SLOTX = [(WD - (4 * (SLOT + 16) + 3 * SGAP)) // 2 + i * (SLOT + 16 + SGAP) for i in range(4)]   # left to right = rank 4, 3, 2, 1
def draw_strip(pic, t):
    d = ImageDraw.Draw(pic); cur = max((r for r in (4, 3, 2, 1) if t >= T_RANK[r]), key=lambda r: T_RANK[r])
    for i, r in enumerate((4, 3, 2, 1)):
        age = t - T_RANK[r]; sp = face_sprite(r, SLOT, age < 0); k = 1 + .32 * max(0, 1 - age * FPS / 7) if age >= 0 else 1
        if k > 1: sp = sp.resize((int(sp.width * k), int(sp.height * k)), Image.BILINEAR)
        cx, cy = SLOTX[i] + (SLOT + 16) // 2, SY + (SLOT + 16) // 2; pic.paste(sp, (cx - sp.width // 2, cy - sp.height // 2))
        if r == cur: d.rectangle([cx - sp.width // 2 - 9, cy - sp.height // 2 - 9, cx + sp.width // 2 + 9, cy + sp.height // 2 + 9], outline=PINK, width=10)
        d.text((SLOTX[i] + 16, SY + SLOT - 50), str(r), font=font(86), fill=(255, 255, 255), stroke_width=9, stroke_fill=RED, anchor="ls")
CARDS = {0: (MI, .5, .5, 1.0), 1: (JC, .5, .45, 1.0), 2: (GK, .5, .5, 1.0), 3: (YD, .5, .5, 1.0)}   # grid slot -> (image, cx, cy, z); 0 1 / 2 3 = Marco Johnny / Gyro Diego
CW, CH_, CGAP = 480, 620, 40
CPOS = {i: (40 + (i % 2) * (CW + 16 + CGAP), 90 + (i // 2) * (CH_ + 16 + CGAP)) for i in range(4)}
def card_sprite(i, dim):
    img, cx, cy, z = CARDS[i]; sp = Image.new("RGB", (CW + 16, CH_ + 16), (255, 255, 255)); sp.paste(cover(load("img/" + img), CW, CH_, cx, cy, z), (8, 8))
    return sp.point(lambda v: int(v * .4)) if dim else sp
def grid_frame(c, t, t0):
    pic = Image.new("RGB", (WD, BAND), (52, 24, 74)); d = ImageDraw.Draw(pic); a = t - t0
    ASK = t >= T_ASK and c["mode"] == "choice"; landed = ASK and t >= T_LAND
    n = max(4, round((T_LAND - T_ASK) / .32)); hop = [0, 1, 2, 0, 2, 1]
    sel = 3 if landed else (hop[min(n - 1, int((t - T_ASK) / ((T_LAND - T_ASK) / n))) % len(hop)] if ASK else None)
    for i in range(4):
        sp = card_sprite(i, landed and i != 3); k = 1.0
        if c["mode"] in ("intro", "ask"): k = min(1, max(0, (a - i * (.18 if c["mode"] == "intro" else .07)) * FPS / 6)); k = 0.55 + .45 * ease(k) if k > 0 else 0
        elif i == sel: k = 1.04
        if k <= 0: continue
        if k != 1: sp = sp.resize((int(sp.width * k), int(sp.height * k)), Image.BILINEAR)
        x, y = CPOS[i]; cx, cy = x + (CW + 16) // 2, y + (CH_ + 16) // 2; pic.paste(sp, (cx - sp.width // 2, cy - sp.height // 2))
        if i == sel: d.rectangle([cx - sp.width // 2 - 14, cy - sp.height // 2 - 14, cx + sp.width // 2 + 14, cy + sp.height // 2 + 14], outline=PINK, width=16)
    return pic
def flash_alpha(t):
    return max([0] + [.6 * (1 - (t - e) * FPS / 6) for e in list(T_RANK.values()) + [T_LAND] if 0 <= t - e < 6 / FPS])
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
    elif c["k"] == "g": pic = grid_frame(c, t, t0)
    else: pic = still(c, p, WD, BAND)
    k = (t - t0) * FPS
    if c.get("shake") and k < 14:  # dinosaur cuts: the picture is scaled up 6% and shaken, amplitude dying out over 14 frames
        amp = 20 * (1 - k / 14); pw, ph = int(WD * 1.06), int(BAND * 1.06); dx, dy = int(amp * np.sin(k * 2.3)), int(amp * np.cos(k * 3.1))
        pic = pic.resize((pw, ph), Image.BILINEAR); x0, y0 = (pw - WD) // 2 + dx, (ph - BAND) // 2 + dy; pic = pic.crop((x0, y0, x0 + WD, y0 + BAND))
    elif k < 5 and si > 0:  # small punch-in on every cut
        s = 1.04 - .04 * k / 5; pw, ph = int(WD * s), int(BAND * s); pic = pic.resize((pw, ph), Image.BILINEAR).crop(((pw - WD) // 2, (ph - BAND) // 2, (pw - WD) // 2 + WD, (ph - BAND) // 2 + BAND))
    if T_RANK[4] <= t < T_ASK: draw_strip(pic, t)
    fa = flash_alpha(t)
    if fa > 0: pic = Image.blend(pic, Image.new("RGB", pic.size, (255, 255, 255)), fa)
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
