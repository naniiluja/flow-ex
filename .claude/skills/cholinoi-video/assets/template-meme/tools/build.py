# build.py: "Diego nhưng giọng DIO" meme Short, 1080x1920.
# Part A = the Bilibili clip's picture with the ORIGINAL voice (BV1hUWB64EoG, offset measured by tools/sync.py),
# Part B = the same picture with the Koyasu-dub voice (BV1qvWi6tENt p1). Picture: bottom Chinese subs cropped,
# bilibili logo removed with delogo. Layout copies valentine-beer-meme (black, logo + link on top, caption, whole frame).
# Run: uv run --with pillow python tools/build.py
import os, subprocess
from PIL import Image, ImageDraw
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P1, ORIG = "src/koyasu_p1.mp4", "src/BV1hUWB64EoG.mp4"
OFF = 7.947                       # orig_t = p1_t + OFF
A0, A1 = 14.0, 21.6               # part A on the p1 clock (original voice)
BSEG = [(13.9, 21.6), (62.4, 64.45)]  # part B on the p1 clock (Koyasu voice): sniff lines, then jump to the coffee ask;
                                   # both cuts sit in measured silences (<-40 dB at 21.4-22.1 and 61.6-62.5)
DA = A1 - A0
DB = sum(e - s for s, e in BSEG)
FONT = os.path.abspath("../scary-weakness-short/fonts")
CLIP_Y, CLIP_H = 700, 523         # 1280x620 crop scaled to 1080 wide

# Vietnamese subtitles on the p1 clock: (start, end, text)
SUBS = [
    (14.36, 16.0, "Đây là cà phê."),
    (16.0, 20.0, "Có mùi cà phê."),
    (20.0, 22.0, "Thơm quá đi mất."),
    (22.0, 24.6, "Mày… mày làm gì ở đó hả, Dio?"),
    (24.6, 26.0, "Có gì đâu?"),
    (26.0, 28.0, "Có gì đâu á?!"),
    (28.0, 30.0, "Này! Đừng có vào đây!"),
    (30.0, 36.0, "À… chắc cậu thấy tôi vừa ăn sỏi nên để ý hả?"),
    (36.0, 41.0, "Không biết à? Thuốc tiêu hoá đấy, cậu Joestar."),
    (41.0, 44.0, "Nó nghiền nát đồ ăn trong dạ dày."),
    (44.0, 49.0, "Gọi là sỏi dạ dày. Con vật ăn thịt nào cũng làm thế."),
    (49.0, 53.0, "Cách giữ sức khoẻ đấy. Học theo chim với cá sấu."),
    (53.0, 56.0, "Mà cậu đang pha cà phê hả?"),
    (56.0, 59.0, "Mùi không bằng Blue Mountain,"),
    (59.0, 62.0, "nhưng trông ngon lắm."),
    (62.0, 64.45, "Cho tôi một cốc được không?"),
]
CAPS = [("Gơn dễ thương xin cà phê", ["1f97a", "2615"]), ("Ma cà rồng 100 tuổi xin cà phê", ["1f9db", "2615"])]  # Noto Emoji, src/emoji/SOURCES.txt

def ts(t):
    t = max(0, t); return "%d:%02d:%05.2f" % (t // 3600, t % 3600 // 60, t % 60)

def ass():
    ev = []
    def sub(t0, t1, txt, style): ev.append("Dialogue: 0,%s,%s,%s,,0,0,0,,%s" % (ts(t0), ts(t1), style, txt))
    for s, e, txt in SUBS:                                    # part A shows the lines inside A0..A1, part B everything
        if s < A1: sub(max(s, A0) - A0, min(e, A1) - A0, txt, "Sub")
        t = DA
        for b0, b1 in BSEG:
            if s < b1 and e > b0: sub(max(s, b0) - b0 + t, min(e, b1) - b0 + t, txt, "Sub")
            t += b1 - b0
    sub(0, DA + DB, "youtube.com/@cholinoi", "Link")
    head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Be Vietnam Pro Black,72,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,5,0,2,60,60,%d,1
Style: Sub,Be Vietnam Pro Black,54,&H0000E6FF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,4,0,8,70,70,%d,1
Style: Link,Be Vietnam Pro Black,34,&H99FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,170,0,250,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" % (1920 - CLIP_Y + 40, CLIP_Y + CLIP_H + 50)
    open("build/subs.ass", "w").write(head + "\n".join(ev) + "\n")

def caption(text, icons, out, size=70, maxw=1000):
    # Caption line = outlined text + colour emoji, rendered once to a PNG (ffmpeg's libass draws no colour emoji).
    from PIL import ImageFont
    while True:
        f = ImageFont.truetype(FONT + "/BeVietnamPro-Black.ttf", size); e = int(size * 1.15); gap = int(size * .25)
        tw = int(f.getlength(text)); w = tw + len(icons) * (e + gap) + 20
        if w <= maxw: break
        size -= 2
    im = Image.new("RGBA", (w, e + 40)); d = ImageDraw.Draw(im)
    d.text((10, (e + 40) // 2), text, font=f, fill="white", anchor="lm", stroke_width=5, stroke_fill="black")
    x = 10 + tw + gap
    for c in icons:
        g = Image.open("src/emoji/emoji_u%s.png" % c).convert("RGBA").resize((e, e), Image.LANCZOS)
        im.alpha_composite(g, (x, 20)); x += e + gap
    im.save(out); return im.size

def avatar():
    im = Image.open("src/avatar.jpg").convert("RGB").resize((96, 96), Image.LANCZOS)
    m = Image.new("L", (96, 96), 0); ImageDraw.Draw(m).ellipse((0, 0, 95, 95), fill=255)
    out = Image.new("RGBA", (96, 96)); out.paste(im, (0, 0), m); out.save("build/avatar.png")

ass(); avatar()
CW = [caption(t, i, "build/cap%d.png" % k) for k, (t, i) in enumerate(CAPS)]
CAP_Y = CLIP_Y - 30
pic = "crop=1280:620:0:0,delogo=x=14:y=18:w=186:h=56,scale=1080:-2,setsar=1,fps=30"
fc = (f"[0:v]trim={A0}:{A1},setpts=PTS-STARTPTS,{pic}[va];"
      + "".join(f"[0:v]trim={b0}:{b1},setpts=PTS-STARTPTS,{pic}[vb{k}];" for k, (b0, b1) in enumerate(BSEG))
      + "[va]" + "".join(f"[vb{k}]" for k in range(len(BSEG))) + f"concat=n={len(BSEG) + 1}:v=1:a=0[clip];"
      f"color=black:s=1080x1920:r=30:d={DA + DB:.3f}[bg];[bg][clip]overlay=0:{CLIP_Y}:shortest=1[v1];"
      f"[v1][2:v]overlay=60:226[v2];"
      f"[v2][3:v]overlay=(W-w)/2:{CAP_Y}-h:enable='lt(t,{DA:.3f})'[v3];"
      f"[v3][4:v]overlay=(W-w)/2:{CAP_Y}-h:enable='gte(t,{DA:.3f})'[v4];"
      f"[v4]subtitles=build/subs.ass:fontsdir={FONT}[v];"
      f"[1:a]atrim={A0 + OFF}:{A1 + OFF},asetpts=PTS-STARTPTS,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,afade=t=out:st={DA - 0.08:.3f}:d=0.08[aa];"
      + "".join(f"[0:a]atrim={b0}:{b1},asetpts=PTS-STARTPTS,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,afade=t=in:d=0.03,afade=t=out:st={b1 - b0 - 0.08:.3f}:d=0.08[ab{k}];" for k, (b0, b1) in enumerate(BSEG))
      + "[aa]" + "".join(f"[ab{k}]" for k in range(len(BSEG))) + f"concat=n={len(BSEG) + 1}:v=0:a=1[a]")
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", P1, "-i", ORIG, "-loop", "1", "-i", "build/avatar.png",
                "-loop", "1", "-i", "build/cap0.png", "-loop", "1", "-i", "build/cap1.png",
                "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", str(DA + DB), "-c:v", "libx264", "-crf", "16",
                "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", "build/raw.mov"], check=True)
# two-pass loudnorm to -14 LUFS / TP -1.2
import json, re
r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", "build/raw.mov", "-af", "loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
m = json.loads(re.search(r"\{[^{}]*\}\s*$", r).group(0))
ln = "loudnorm=I=-14:TP=-1.2:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true" % (m["input_i"], m["input_tp"], m["input_lra"], m["input_thresh"], m["target_offset"])
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", "build/raw.mov", "-c:v", "copy", "-af", ln + ",aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo",
                "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "diego-dio-voice-meme.mp4"], check=True)
print("OK %.2f s" % (DA + DB))
