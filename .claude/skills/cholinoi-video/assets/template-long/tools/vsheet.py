# vsheet.py <src> <name> <t0> <t1> <step>: contact sheets (10x7 thumbs, source second printed on each) -> build/sheets/<name>_N.jpg
import subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
src, name, t0, t1, step = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
W, H = 288, 162
raw = subprocess.run(["/opt/homebrew/bin/ffmpeg", "-nostdin", "-v", "error", "-ss", str(t0), "-t", str(t1 - t0), "-i", src,
                      "-vf", f"fps=1/{step},scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
f = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 20)
per = 70
for k in range(0, len(fr), per):
    S = Image.new("RGB", (10 * W, 7 * H)); d = ImageDraw.Draw(S)
    for i, a in enumerate(fr[k:k + per]):
        x, y = (i % 10) * W, (i // 10) * H; S.paste(Image.fromarray(a), (x, y))
        t = t0 + (k + i) * step; d.rectangle([x, y, x + 62, y + 24], fill=(0, 0, 0)); d.text((x + 3, y + 2), f"{t:.0f}", font=f, fill=(255, 230, 0))
    S.save(f"build/sheets/{name}_{k // per + 1}.jpg", quality=80)
print(name, len(fr), "frames")
