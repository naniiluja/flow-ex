#!/usr/bin/env python3
"""sheet.py imgs <out.jpg>            -> contact sheet of img/ (name under each thumb)
   sheet.py frames <mp4> <out.jpg> t1 t2 ... -> one frame per time from a video, time under each"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
F = ImageFont.truetype("fonts/BeVietnamPro-Black.ttf", 18)
def grid(items, out, tw, th, cols):
    rows = (len(items) + cols - 1) // cols; S = Image.new("RGB", (cols * tw, rows * (th + 26)), (20, 20, 20)); d = ImageDraw.Draw(S)
    for i, (im, label) in enumerate(items):
        im = im.convert("RGB"); im.thumbnail((tw - 6, th - 6)); x, y = (i % cols) * tw, (i // cols) * (th + 26)
        S.paste(im, (x + (tw - im.width) // 2, y + (th - im.height) // 2)); d.text((x + 4, y + th), label[:int(tw / 9.5)], font=F, fill=(255, 230, 120))
    S.save(out, quality=85); print(out, S.size)
if sys.argv[1] == "imgs":
    fs = sorted(f for f in os.listdir("img") if f.lower().endswith((".png", ".jpg", ".jpeg")))
    grid([(Image.open("img/" + f), f"{i} {f}") for i, f in enumerate(fs)], sys.argv[2], 320, 200, 6)
else:
    items = []
    for t in sys.argv[4:]:
        subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-ss", t, "-i", sys.argv[2], "-frames:v", "1", "/tmp/_sheet.png"], check=True)
        items.append((Image.open("/tmp/_sheet.png").copy(), t + " s"))
    grid(items, sys.argv[3], 270, 480, 8)
