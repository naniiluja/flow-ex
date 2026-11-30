# cine.py: a virtual camera over REAL manga pages. One shot = one panel of the page (panels.py), filmed with a move chosen from
# push-in / pull-out / pan / tilt / dutch-angle push, or (panel too small to fill the frame) the panel floated over a blurred copy of itself.
# Nothing is drawn: every pixel comes from the page. Also: grade() = one film look (contrast, warm shadows, vignette, grain) for every shot.
import math
import numpy as np
from PIL import Image, ImageFilter
from panels import find_panels
W_, H_ = 1920, 1080
_pan = {}
def panels_of(key, im):
    if key not in _pan:
        bx = find_panels(im); good = []
        for b in bx:                                                                    # keep only panels that can fill a 16:9 frame without a huge upscale
            pw, ph = b[2] - b[0], b[3] - b[1]; bw = ph * 16 / 9 if pw / ph >= 16 / 9 else pw
            if .55 <= pw / ph <= 3.6 and bw >= .5 * im.width: good.append(b)
        bx = good or [(0, 0, im.width, im.height)]                                    # none usable: film the whole page (pan / tilt)
        _pan[key] = sorted(bx, key=lambda b: (round(b[1] / (im.height * .12)), b[0]))      # reading order: rows top to bottom, then left to right
    return _pan[key]
def ease(e): return e * e * (3 - 2 * e)
def affine(img, cx, cy, s, ang):
    """output 1920x1080 whose centre is (cx, cy) of img; s = source px per output px; ang in degrees (camera roll)."""
    c, sn = math.cos(math.radians(ang)), math.sin(math.radians(ang)); a, b, d, e = s * c, -s * sn, s * sn, s * c
    return img.transform((W_, H_), Image.AFFINE, (a, b, cx - a * W_ / 2 - b * H_ / 2, d, e, cy - d * W_ / 2 - e * H_ / 2), Image.BICUBIC)
MOVES = ("push", "pan", "pull", "tilt", "dutch", "push", "pan", "dutch", "pull", "tilt")
def shot(im, key, n, f0, nf, lap, si, ti):
    """frames f0 .. f0+n-1 of a shot that is nf frames long (so a partial render still lands on the right camera position)."""
    boxes = panels_of(key, im); x0, y0, x1, y1 = boxes[lap % len(boxes)]
    pw, ph = x1 - x0, y1 - y0; a = pw / ph
    bw, bh = (ph * 16 / 9, ph) if a >= 16 / 9 else (pw, pw * 9 / 16)
    seed = si * 7 + lap * 3 + ti
    pad = .12; ex0, ey0 = max(0, int(x0 - pw * pad)), max(0, int(y0 - ph * pad)); ex1, ey1 = min(im.width, int(x1 + pw * pad)), min(im.height, int(y1 + ph * pad))
    g = min(1.0, 2300 / bw); crop = im.crop((ex0, ey0, ex1, ey1))
    if g < 1: crop = crop.resize((int(crop.width * g), int(crop.height * g)), Image.LANCZOS)
    px0, py0, px1, py1 = (x0 - ex0) * g, (y0 - ey0) * g, (x1 - ex0) * g, (y1 - ey0) * g; bw, bh = bw * g, bh * g       # panel and base window in crop space
    spx, spy = (px1 - px0) - bw, (py1 - py0) - bh
    mv = MOVES[seed % len(MOVES)]
    if mv == "pan" and spx < .10 * bw: mv = "tilt" if spy >= .10 * bh else "push"
    if mv == "tilt" and spy < .10 * bh: mv = "pan" if spx >= .10 * bw else "pull"
    ang0 = ang1 = 0.0; flip = seed % 3 == 0
    if mv == "push": z0, z1 = 1.0, 1.32; c0 = ((px0 + px1) / 2, (py0 + py1) / 2); c1 = ((px0 + px1) / 2 + (-1 if flip else 1) * .10 * (px1 - px0), (py0 + py1) / 2 - .10 * (py1 - py0))
    elif mv == "pull": z0, z1 = 1.34, 1.0; c0 = ((px0 + px1) / 2 + (-1 if flip else 1) * .10 * (px1 - px0), (py0 + py1) / 2 - .10 * (py1 - py0)); c1 = ((px0 + px1) / 2, (py0 + py1) / 2)
    elif mv == "pan": z0 = z1 = 1.0; cy = (py0 + py1) / 2; c0, c1 = ((px0 + bw / 2, cy), (px1 - bw / 2, cy)) if not flip else ((px1 - bw / 2, cy), (px0 + bw / 2, cy))
    elif mv == "tilt": z0 = z1 = 1.0; cx = (px0 + px1) / 2; c0, c1 = ((cx, py0 + bh / 2), (cx, py1 - bh / 2)) if not flip else ((cx, py1 - bh / 2), (cx, py0 + bh / 2))
    else: z0, z1 = 1.30, 1.50; c0 = ((px0 + px1) / 2, (py0 + py1) / 2); c1 = ((px0 + px1) / 2 + (-1 if flip else 1) * .06 * (px1 - px0), (py0 + py1) / 2); ang0, ang1 = (3.5, 1.0) if flip else (-3.5, -1.0)
    out = []
    for i in range(n):
        e = ease((f0 + i) / max(1, nf - 1)); z = z0 + (z1 - z0) * e; cx = c0[0] + (c1[0] - c0[0]) * e; cy = c0[1] + (c1[1] - c0[1]) * e; ang = ang0 + (ang1 - ang0) * e
        hw, hh = bw / z / 2 * (1.1 if ang else 1.0), bh / z / 2 * (1.1 if ang else 1.0)
        cx = min(max(cx, px0 + hw), px1 - hw) if px1 - px0 > 2 * hw else (px0 + px1) / 2; cy = min(max(cy, py0 + hh), py1 - hh) if py1 - py0 > 2 * hh else (py0 + py1) / 2
        out.append(np.asarray(affine(crop, cx, cy, bw / z / W_, ang)))
    return out
# ---- one film look for manga, anime and PV alike ----
_vig = None; _grain = None
def grade(fr, k):
    global _vig, _grain
    if _vig is None:
        y, x = np.mgrid[0:H_, 0:W_].astype(np.float32); r = np.sqrt(((x - W_ / 2) / (W_ / 2)) ** 2 + ((y - H_ / 2) / (H_ / 2)) ** 2)
        _vig = (1 - .24 * np.clip(r - .45, 0, 1) ** 1.6)[..., None]; rs = np.random.RandomState(7); _grain = [rs.normal(0, 3.0, (H_, W_, 1)).astype(np.float32) for _ in range(6)]
    f = fr.astype(np.float32) / 255
    f = f + .10 * (f - .5) * (1 - np.abs(2 * f - 1))                                  # gentle S-curve
    lum = f.mean(2, keepdims=True); f = lum + (f - lum) * 1.07                          # a touch more colour
    f[..., 0] += .012 * (1 - lum[..., 0]); f[..., 2] -= .010 * (1 - lum[..., 0])        # warm shadows
    return np.clip(f * _vig * 255 + _grain[k % 6], 0, 255).astype(np.uint8)
# ---- whip pan: the first frames of a shot arrive smeared sideways ----
def whip(fr, fk, direction=1):
    dx = (28, 14, 5)[fk] if fk < 3 else 0
    if not dx: return fr
    acc = np.zeros(fr.shape, np.float32); offs = [-dx, -dx // 2, 0, dx // 2, dx]
    for o in offs:
        o *= direction; acc += np.roll(fr, o, axis=1).astype(np.float32)
    return (acc / len(offs)).astype(np.uint8)
