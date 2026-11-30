# panels.py: split a colour manga page into its panels (XY-cut on the white gutters). Returns boxes (x0, y0, x1, y1) in reading order.
import numpy as np
from PIL import Image
def _runs(mask, minrun):
    """spans of True (gutter) at least minrun long, as (start, end)."""
    out, i, n = [], 0, len(mask)
    while i < n:
        if mask[i]:
            j = i
            while j < n and mask[j]: j += 1
            if j - i >= minrun: out.append((i, j))
            i = j
        else: i += 1
    return out
def _cut(ink, x0, y0, x1, y1, minside, out, depth=0):
    sub = ink[y0:y1, x0:x1]
    if sub.size == 0: return
    ys = np.where(sub.any(1))[0]; xs = np.where(sub.any(0))[0]
    if len(ys) == 0: return
    x0, x1, y0, y1 = x0 + xs[0], x0 + xs[-1] + 1, y0 + ys[0], y0 + ys[-1] + 1       # trim blank margins
    sub = ink[y0:y1, x0:x1]; h, w = sub.shape
    if depth < 6 and h > 2 * minside:
        g = _runs(sub.mean(1) < .035, 2)
        g = [(a, b) for a, b in g if a > minside // 2 and b < h - minside // 2]
        if g:
            a, b = max(g, key=lambda r: r[1] - r[0]); _cut(ink, x0, y0, x1, y0 + a, minside, out, depth + 1); _cut(ink, x0, y0 + b, x1, y1, minside, out, depth + 1); return
    if depth < 6 and w > 2 * minside:
        g = _runs(sub.mean(0) < .035, 2)
        g = [(a, b) for a, b in g if a > minside // 2 and b < w - minside // 2]
        if g:
            a, b = max(g, key=lambda r: r[1] - r[0]); _cut(ink, x0, y0, x0 + a, y1, minside, out, depth + 1); _cut(ink, x0 + b, y0, x1, y1, minside, out, depth + 1); return
    out.append((int(x0), int(y0), int(x1), int(y1)))
def find_panels(im, min_area=.035):
    k = max(1, im.width // 400); g = np.asarray(im.convert("L").resize((im.width // k, im.height // k)))
    ink = g < 238                                                                   # anything not paper-white
    H, W = ink.shape; out = []
    _cut(ink, 0, 0, W, H, min(H, W) // 9, out)
    boxes = [(a * k, b * k, c * k, d * k) for a, b, c, d in out if (c - a) * (d - b) >= min_area * W * H and (c - a) > W * .12 and (d - b) > H * .08]
    return boxes or [(0, 0, im.width, im.height)]
if __name__ == "__main__":
    import sys, os
    from PIL import ImageDraw
    ch, p = sys.argv[1], int(sys.argv[2])
    fs = sorted(x for x in os.listdir(f"manga/{ch}") if not x.startswith("."))
    im = Image.open(f"manga/{ch}/{fs[p - 1]}").convert("RGB"); bx = find_panels(im); print(im.size, len(bx), bx)
    d = ImageDraw.Draw(im)
    for i, b in enumerate(bx): d.rectangle(b, outline=(255, 0, 0), width=max(6, im.width // 150)); d.text((b[0] + 20, b[1] + 20), str(i), fill=(255, 0, 0))
    im.thumbnail((700, 1000)); im.save(f"build/cov/pan_{ch}_{p}.jpg")
