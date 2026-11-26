# render.py [--board | --frame t ...]: 1920x1080 30 fps long video. Shots start at a spoken phrase (AT) and play anime
# footage (cropped 22 % from the bottom-centre: every source may carry burned-in subs) or a Flow still (Ken Burns <= 1.06).
# A shot longer than MAXSHOT is split over its next source points, so the picture changes every <= 4 s. Clips and memes
# (build/memes.json, holes opened by holes.py) play full-frame with their own audio; clips that speak get a Vietnamese
# line. Narration subtitles: outlined text, no box. Ends with a To Be Continued card: last frame frozen, sepia, arrow.
import json, os, re, subprocess, sys, unicodedata
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W_, H_, FPS, MAXSHOT = 1920, 1080, 30, 4.0
FF = "/opt/homebrew/bin/ffmpeg"
A = json.load(open("build/words.json")); WD = A["words"]; AU = json.load(open("build/audio.json")); DUR = AU["dur"]
MEMES = json.load(open("build/memes.json"))
nz = lambda s: re.sub(r"[^\w]", "", unicodedata.normalize("NFC", s.lower()))
def AT(phrase, k=1):
    p = [nz(x) for x in phrase.split()]; hit = 0
    for i in range(len(WD) - len(p) + 1):
        if [nz(w["w"]) for w in WD[i:i + len(p)]] == p:
            hit += 1
            if hit == k: return WD[i]["s"]
    raise SystemExit(f"AT: phrase not spoken: {phrase!r}")
FA, SC, SO, E48 = "FAwbIS45Tjw", "sN5L2pxkBwI", "eCH3aEK6YzM", "apTcEcrTyp8"
V = lambda src, ss: ("v", src, ss)
I = lambda path: ("i", path)
KSC = "flow/out/dio_ksc_v1_0.jpeg"
SHOTS = [  # (start phrase, [sources in order]); the first source of the first shot is frame 0 = the cover
    ("Nếu đêm cuối", [V(FA, 604.3), V(FA, 588.2), V(FA, 456)]),
    ("Mười năm sau, con", [V(SO, 392), V(SO, 10), V("pOgSPKTehqI", 58)]),
    ("Chào các bạn", [V("9SGxvmde8_o", 14.3)]),
    ("Lần trước mình", [V("9SGxvmde8_o", 9.5), V(FA, 352)]),
    ("Quay lại năm", [V(FA, 462), V(FA, 168), V(FA, 172)]),
    ("Ông ngoại Joseph", [V(E48, 172), V(FA, 378)]),
    ("Có máu nhà", [V(FA, 352), V(FA, 364)]),
    ("Từ lúc đó", [V(FA, 404), V(FA, 410)]),
    ("Thứ cứu nhà", [V(FA, 126), V(FA, 590.2)]),
    ("Tới cú cuối", [V(FA, 601), V(FA, 594)]),
    ("Hai nắm đấm", [V(FA, 598.5), V(FA, 607.6)]),
    ("Giờ mình đổi", [V(FA, 604.3), V(FA, 588.3)]),
    ("Ở dòng thời gian này, chân", [V(FA, 591.8), V(FA, 605.2)]),
    ("Cái giá trả ngay", [V(FA, 379), V(E48, 1000)]),
    ("Jotaro còn phải", [V(E48, 1062), V(E48, 1080)]),
    ("Ông tỉnh dậy", [V(E48, 1096.5)]),
    ("Ở dòng thời gian này, hổng", [V(FA, 381), V(FA, 342)]),
    ("Ông Joseph đi luôn", [V(FA, 480), V(FA, 384)]),
    ("Còn ở Nhật", [V("WSDkrInfcHA", 104), V("WSDkrInfcHA", 112), V("WSDkrInfcHA", 120)]),
    ("Trong truyện gốc, DIO vừa", [V(E48, 1374.6), V(E48, 1385.5)]),
    ("Ở đây thì", [V(E48, 892), V(FA, 470)]),
    ("Nghe tới đây", [V("diu01", 480), V("diu01", 500)]),
    ("Đứa thứ nhất", [V("diu01", 320), V("diu13", 300)]),
    ("Đứa thứ hai", [V("pOgSPKTehqI", 57), V("pOgSPKTehqI", 60.3)]),
    ("Nhưng mình hổng", [V("pOgSPKTehqI", 62), V(SO, 20)]),
    ("Thứ đáng kể", [V("3BRhAN2v418", 7.2)]),
    ("Trong truyện gốc, Jotaro tìm", [V("CP2uQnjCAkw", 22), V("CP2uQnjCAkw", 24.5)]),
    ("DIO có một người", [V("PCtQJ50ymJ0", 108), V("PCtQJ50ymJ0", 183)]),
    ("Hai mươi hai năm", [V("CP2uQnjCAkw", 26.5), V("CP2uQnjCAkw", 50.4)]),
    ("Còn nếu DIO thắng", [V(SO, 392), V(SO, 376.5)]),
    ("Trong sổ, DIO ghi", [V(SO, 30), V("3BRhAN2v418", 8.5)]),
    ("Hắn phải gom", [V("3BRhAN2v418", 19.5), V("3BRhAN2v418", 27)]),
    ("Mười bốn câu đó", [V("6KySBkJXEwY", 5.5), V("6KySBkJXEwY", 9.5), V("6KySBkJXEwY", 15)]),
    ("Cuối cùng, hắn phải", [V("3BRhAN2v418", 52), V("Ep9JIsFiGxc", 20.5), V("XRDnh_3YQmU", 83)]),
    ("Với một DIO", [V(SO, 494), V(SO, 500)]),
    ("Pucci thì thương", [V("PCtQJ50ymJ0", 121), V("PCtQJ50ymJ0", 189.2), V(SO, 437)]),
    ("Phần sáu phải chờ", [V("7lzwiwOEei8", 176), V("7lzwiwOEei8", 192)]),
    ("Mà khoan", [V("3BRhAN2v418", 32), V("q8I0QwPt2iE", 66)]),
    ("Vậy nếu DIO thắng", [V(FA, 169), V(SO, 393)]),
    ("Mình dám cá", [V(SO, 394), V(FA, 176)]),
    ("Nhớ lại trong", [V(FA, 614.4), V(SO, 486.5)]),
    ("Vì vậy, con đường", [V(SO, 469.5), V(SO, 496.5)]),
    ("DIO còn sống thì", [V(FA, 170), V(FA, 178)]),
    ("Mà DIO có dám", [V(SO, 324), V(SO, 328)]),
    ("Xong hắn thú thật", [V(SO, 466.5), V(SO, 484)]),
    ("Một ông trùm", [V(SO, 332), V(SO, 338)]),
    ("Hãy tưởng tượng", [I(KSC), V("Ep9JIsFiGxc", 21)]),
    ("Pucci đứng ngay", [V(SO, 436.5), V(SO, 511)]),
    ("Chỉ còn đúng", [V("3BRhAN2v418", 36), I(KSC)]),
    ("Gã từng dừng", [V(FA, 404.5), I(KSC)]),
    ("Hắn phải tin", [V("3BRhAN2v418", 13.5), V(SO, 510)]),
    ("DIO từng nói", [V("EWxkWkUxNg0", 30.5), V("EWxkWkUxNg0", 32.6)]),
    ("Vậy mà thứ", [V("3BRhAN2v418", 33), V(FA, 364)]),
    ("Một là tin", [V(SO, 512), V("PCtQJ50ymJ0", 150)]),
    ("Hai là can", [V("q8I0QwPt2iE", 66.5), V(FA, 171)]),
    ("Nên câu trả lời", [V(FA, 604.6), V(FA, 618)]),
    ("Còn trong truyện gốc, DIO thua", [V(SO, 486.5), V(SO, 526.5)]),
    ("Chô li nói", [V(SO, 528)]),
]
# ---- timeline: (t0, t1, source) with holes for clips/memes ----
starts = [AT(p) if i else 0.0 for i, (p, _) in enumerate(SHOTS)]
bad = [SHOTS[i][0] for i in range(1, len(starts)) if starts[i] <= starts[i - 1]]
if bad: raise SystemExit(f"shot starts out of order (phrase found earlier in the story): {bad}")
holes = [(m["t"] - .25, m["t"] + m["dur"] + .25, m) for m in MEMES]
END = AU["tbc"]
TL = []
for i, (p, srcs) in enumerate(SHOTS):
    t0 = starts[i]; t1 = starts[i + 1] if i + 1 < len(SHOTS) else END
    segs = [(t0, t1)]
    for h0, h1, m in holes:                                          # cut the hole out of the shot span
        nxt = []
        for a, b in segs:
            if h1 <= a or h0 >= b: nxt.append((a, b))
            else:
                if a < h0: nxt.append((a, h0))
                if h1 < b: nxt.append((h1, b))
        segs = nxt
    k = 0
    for a, b in segs:
        n = max(1, int(np.ceil((b - a) / MAXSHOT - 1e-6))); step = (b - a) / n
        for j in range(n):
            s = srcs[k % len(srcs)]; off = (k // len(srcs)) * MAXSHOT     # reuse a source later in its own footage
            TL.append((a + j * step, a + (j + 1) * step, s, off)); k += 1
for h0, h1, m in holes:
    TL.append((h0, m["t"], ("v", os.path.basename(m["src"])[:-4], m["ss"]), 0, ))             # .25 s lead-in on the clip's first frame
    TL.append((m["t"], m["t"] + m["dur"], ("v", os.path.basename(m["src"])[:-4], m["ss"]), 0))
    TL.append((m["t"] + m["dur"], h1, ("v", os.path.basename(m["src"])[:-4], m["ss"] + m["dur"] - .04), 0))
TL.sort(key=lambda x: x[0])
# ---- subtitles ----
FONT = "fonts/" + next(f for f in sorted(os.listdir("fonts")) if re.search(r"(Bold|Black|ExtraBold)\.ttf$", f))
fs = ImageFont.truetype(FONT, 50); fT = ImageFont.truetype(FONT, 118)
CUES = []
cur = []
for w in WD:
    cur.append(w)
    txt = " ".join(x["w"] for x in cur)
    if w["w"][-1] in ".?!" or (w["w"][-1] == "," and len(txt) > 34) or len(txt) > 70:
        CUES.append((cur[0]["s"], cur[-1]["e"], txt)); cur = []
if cur: CUES.append((cur[0]["s"], cur[-1]["e"], " ".join(x["w"] for x in cur)))
CUES = [(s, (CUES[i + 1][0] if i + 1 < len(CUES) and CUES[i + 1][0] - e < .6 else e + .3), t) for i, (s, e, t) in enumerate(CUES)]
for m in MEMES:
    if m.get("sub"): CUES.append((m["t"] + .1, m["t"] + m["dur"] - .05, m["sub"]))
def wrap(t, f, maxw=1500):
    words, lines = t.split(), [""]
    for w in words:
        c = (lines[-1] + " " + w).strip()
        if f.getlength(c) > maxw and lines[-1]: lines.append(w)
        else: lines[-1] = c
    if len(lines) == 2 and len(lines[1].split()) < 3 and len(words) > 4:   # no orphan word on line 2: balance
        half = len(words) // 2; lines = [" ".join(words[:half]), " ".join(words[half:])]
    return lines
def draw_text(img, t, f, y, fill=(255, 255, 255), stroke=6, anchor_bottom=True):
    d = ImageDraw.Draw(img); lines = wrap(t, f); lh = int(f.size * 1.28)
    y0 = y - lh * len(lines) if anchor_bottom else y
    for i, l in enumerate(lines):
        d.text((W_ // 2, y0 + i * lh), l, font=f, fill=fill, anchor="ma", stroke_width=stroke, stroke_fill=(0, 0, 0))
def is_hole(t): return any(h0 <= t < h1 and not m.get("sub") for h0, h1, m in holes)
# ---- frame sources ----
def video_frames(src, ss, n):
    path = f"src/{src}.mp4"
    vf = "crop=trunc(iw*0.76/2)*2:trunc(ih*0.76/2)*2:(iw-ow)/2:ih*0.02,scale=1920:1080:flags=lanczos,setsar=1,fps=30"
    raw = subprocess.run([FF, "-nostdin", "-v", "error", "-ss", f"{max(0, ss):.3f}", "-i", path, "-frames:v", str(n), "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, H_, W_, 3)
    if len(fr) == 0:                                                   # seek ran past the end of a short source: hold its last frame
        if ss > 1.5: return np.repeat(video_frames(src, ss - 1.5, 46)[-1:], n, 0)
        raise SystemExit(f"no frames from {src} @ {ss}")
    if len(fr) < n: fr = np.concatenate([fr, np.repeat(fr[-1:], n - len(fr), 0)])
    return fr
_still = {}
def still_frames(path, n, k):
    if path not in _still:
        im = Image.open(path).convert("RGB"); sw, sh = im.size; s = max(W_ * 1.06 / sw, H_ * 1.06 / sh) * 1.02
        _still[path] = im.resize((int(sw * s), int(sh * s)), Image.LANCZOS)
    im = _still[path]; out = []
    for i in range(n):
        p = i / max(1, n - 1); z = 1.06 - .06 * p if k % 2 else 1.0 + .06 * p     # Ken Burns, never above 1.06
        cw, ch = W_ * 1.06 / z, H_ * 1.06 / z
        cx = min(max(im.width * .42, cw / 2), im.width - cw / 2)                   # as far left/up as the frame allows:
        cy = min(max(im.height * .45, ch / 2), im.height - ch / 2)                 # the Gemini star sits bottom-right
        box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
        out.append(np.asarray(im.resize((W_, H_), Image.BICUBIC, box=box)))
    return out
GS = "tools/tbc_greenscreen.mp4"; GS_ARROW = 2.97   # the anime's own To Be Continued arrow on green
_gs = []
def gs_frames():
    if not _gs:
        raw = subprocess.run([FF, "-nostdin", "-v", "error", "-ss", f"{GS_ARROW - .05:.3f}", "-i", GS, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
        for a in np.frombuffer(raw, np.uint8).reshape(-1, H_, W_, 3):
            f = a.astype(np.float32); g = f[..., 1] - np.maximum(f[..., 0], f[..., 2])           # green excess
            al = np.clip(1 - (g - 40) / 80, 0, 1)                                               # key out the green screen
            f[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]))                # despill the edges
            _gs.append((f, al[..., None]))
    return _gs
def sepia(last, s):
    g = last.astype(np.float32)
    sep = np.stack([g @ [.393, .769, .189], g @ [.349, .686, .168], g @ [.272, .534, .131]], -1).clip(0, 255)
    return g * (1 - s) + sep * s
_end = {}
def end_card(last, t):  # YouTube end screen: video slot left, subscribe circle right (elements attached in Studio)
    if "bg" not in _end:
        bg = Image.fromarray(sepia(last, 1).astype(np.uint8)).filter(ImageFilter.GaussianBlur(22))
        bg = Image.fromarray((np.asarray(bg).astype(np.float32) * .42).astype(np.uint8)); d = ImageDraw.Draw(bg, "RGBA")
        d.rounded_rectangle((150, 300, 1070, 818), 14, outline=(255, 255, 255, 150), width=4)
        d.ellipse((1330, 355, 1690, 715), outline=(255, 255, 255, 150), width=4)
        f1 = ImageFont.truetype(FONT, 64)
        d.text((610, 210), "XEM TIẾP", font=f1, fill=(255, 214, 40), anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))
        d.text((1510, 790), "ĐĂNG KÝ KÊNH", font=f1, fill=(255, 255, 255), anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))
        d.text((1510, 210), "Chô li nói", font=f1, fill=(255, 255, 255), anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))
        _end["bg"] = np.asarray(bg).astype(np.float32)
    k = min(1, t / .5); prev = sepia(last, 1) * .42
    return (prev * (1 - k) + _end["bg"] * k).astype(np.uint8)
def tbc_card(last, t):  # t seconds into the card
    if t >= AU["endcard"] - AU["tbc"]: return end_card(last, t - (AU["endcard"] - AU["tbc"]))
    out = sepia(last, min(1, t / .5))
    i = int((t - (AU["arrow"] - AU["tbc"])) * FPS + 1)
    if i >= 0:
        fr = gs_frames(); f, al = fr[min(i, len(fr) - 1)]; out = f * al + out * (1 - al)
    return out.clip(0, 255).astype(np.uint8)
def render_range(T0, T1, out=None, every=None):
    n0, n1 = int(round(T0 * FPS)), int(round(T1 * FPS))
    pipe = None
    if out:
        pipe = subprocess.Popen([FF, "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W_}x{H_}", "-r", str(FPS), "-i", "-",
                                 "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    last = None; grabs = []; fi = n0
    for a, b, s, off in TL:
        if b * FPS <= n0 or a * FPS >= n1: continue
        fa, fb = max(n0, int(round(a * FPS))), min(n1, int(round(b * FPS)))
        if fb <= fa: continue
        lead = fa - int(round(a * FPS))
        frames = video_frames(s[1], s[2] + off + lead / FPS, fb - fa) if s[0] == "v" else still_frames(s[1], fb - fa, TL.index((a, b, s, off)))
        for k in range(fb - fa):
            t = (fa + k) / FPS; img = Image.fromarray(np.asarray(frames[k]))
            if t < 2.2:
                draw_text(img, "NẾU DIO THẮNG Ở CAIRO?", fT, 70, fill=(255, 214, 40), stroke=10, anchor_bottom=False)
            for c0, c1, txt in CUES:
                if c0 <= t < c1 and not is_hole(t): draw_text(img, txt, fs, H_ - 56)
            arr = np.asarray(img); last = arr
            if pipe: pipe.stdin.write(arr.tobytes())
            if every and (fa + k) % every == 0: grabs.append(((fa + k) / FPS, arr))
        fi = fb
    if n1 > int(round(END * FPS)):
        base = last if last is not None else np.zeros((H_, W_, 3), np.uint8)
        for f in range(max(n0, int(round(END * FPS))), n1):
            arr = tbc_card(base, f / FPS - END)
            if pipe: pipe.stdin.write(arr.tobytes())
            if every and f % every == 0: grabs.append((f / FPS, arr))
    if pipe: pipe.stdin.close(); pipe.wait()
    return grabs
def sheet(grabs, name, cols=6):
    tw, th = 480, 270; rows = (len(grabs) + cols - 1) // cols
    S = Image.new("RGB", (cols * tw, rows * th)); d = ImageDraw.Draw(S); f = ImageFont.truetype(FONT, 26)
    for i, (t, a) in enumerate(grabs):
        x, y = (i % cols) * tw, (i // cols) * th; S.paste(Image.fromarray(a).resize((tw, th)), (x, y))
        d.text((x + 6, y + 4), f"{int(t // 60)}:{t % 60:04.1f}", font=f, fill=(255, 230, 0), stroke_width=3, stroke_fill=(0, 0, 0))
    S.save(name, quality=82)
if __name__ == "__main__":
    os.makedirs("build/board", exist_ok=True)
    if "--board" in sys.argv:          # one grab per shot (middle), sheets of 36
        g = []
        for a, b, s, off in TL:
            m = (a + b) / 2; g += render_range(m, m + 1 / FPS, every=1)
        g += render_range(DUR - .5, DUR - .5 + 1 / FPS, every=1)
        for i in range(0, len(g), 36): sheet(g[i:i + 36], f"build/board/board_{i // 36 + 1}.jpg")
        Image.fromarray(render_range(0, 1 / FPS, every=1)[0][1]).save("thumbnail-16x9.jpg", quality=92)
        print("shots", len(TL), "board sheets", (len(g) + 35) // 36)
    elif "--tail" in sys.argv:         # the TBC card + end card only, sampled every 0.5 s
        sheet(render_range(END - .5, DUR, every=15), "build/board/tail.jpg"); print("tail sheet")
    else:
        render_range(0, DUR, out="build/video.mp4"); print("video", DUR)
