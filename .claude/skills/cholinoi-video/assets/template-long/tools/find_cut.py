# find_cut.py <wav> <t> <left_word> <right_word>: for a comma with no measured silence, try the 6 lowest-energy points
# within +-0.3 s of t, whisper 2.5 s on each side, print points where the left side ENDS with left_word and the right
# side STARTS with right_word (folded, first 3 letters). Use the printed point with fix_flow.py I:<t>:<dur>.
import os, subprocess, sys, unicodedata, numpy as np
wav, t0, L, R = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4]
WH = os.path.expanduser("~/Developer/projects/flow-ex/be/.whisper-cache"); SR = 16000
fold = lambda s: "".join(c for c in unicodedata.normalize("NFD", s.lower().replace("đ", "d")) if c.isalnum() and not unicodedata.combining(c))
x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", wav, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
h = 160; c = []
for k in range(int((t0 - .3) * 100), int((t0 + .3) * 100)):
    c.append((float(np.sqrt((x[k * h:(k + 1) * h] ** 2).mean())), k / 100))
cand = []
for e, t in sorted(c):
    if all(abs(t - u) > .05 for u in cand): cand.append(t)
    if len(cand) == 6: break
def hear(a, b):
    y = np.concatenate([x[int(a * SR):int(b * SR)], np.zeros(int(.4 * SR), np.float32)])
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "/tmp/fc.wav"], input=y.tobytes(), check=True)
    return subprocess.run([f"{WH}/main", "-m", f"{WH}/ggml-medium.bin", "-l", "vi", "-nt", "-f", "/tmp/fc.wav"], capture_output=True, text=True).stdout.split()
for t in sorted(cand):
    a, b = hear(t - 2.5, t), hear(t, t + 2.5)
    ok = a and b and fold(a[-1])[:3] == fold(L)[:3] and fold(b[0])[:3] == fold(R)[:3]
    print(f"{'OK ' if ok else '   '}{t:.2f} | ...{' '.join(a[-3:])} || {' '.join(b[:3])}...")
