#!/usr/bin/env python3
"""film_status.py <film dir>: which production gate a Chô li film has passed, read from the files in its folder.
A gate counts only when its file exists AND is newer than what it checks (a GATE.md older than story.md is stale:
the script changed after the review). Prints one line per gate and the next step. Read-only."""
import json, os, re, sys

d = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
name = os.path.basename(d)
P = lambda *p: os.path.join(d, *p)
ex = lambda f: os.path.exists(P(f))
mt = lambda f: os.path.getmtime(P(f)) if ex(f) else 0
newer = lambda f, *deps: ex(f) and all(mt(f) >= mt(x) for x in deps if ex(x))
read = lambda f: open(P(f), encoding="utf-8", errors="ignore").read() if ex(f) else ""

meme = ex("tools/build.py") and not ex("story.md")       # meme Shorts: clip + caption, no narration
mp4 = P(name + ".mp4")
mp4f = name + ".mp4"
story_deps = ("story.md", "story-voice.md")
voice = next((f for f in ("story-vy.txt", "story-voice.md") if ex(f)), None)

def gate_ok():
    t = read("GATE.md"); m = re.findall(r"(\d+)\s*/\s*13", t)
    return newer("GATE.md", *story_deps) and bool(m) and m[-1] == "13"
def listen_ok():
    return newer("LISTEN.md", *story_deps) and re.search(r"FLAGS 0\b", read("LISTEN.md")) is not None
def qc_ok():
    if not (ex("QC.pass") and os.path.exists(mp4)): return False
    q = json.load(open(P("QC.pass"))); st = os.stat(mp4)
    return q.get("size") == st.st_size and abs(q.get("mtime", 0) - st.st_mtime) < 1

G = []
def g(label, ok, todo): G.append((label, ok, todo))
if not meme:
    g("FACTS.md (nguồn cho mọi khẳng định)", ex("FACTS.md"), "nghiên cứu, ghi FACTS.md")
    g("story.md (kịch bản)", ex("story.md"), "viết story.md theo references/script.md")
    g("GATE.md 13/13 mới hơn kịch bản", gate_ok(), "chạy cổng soát 13 mục, ghi GATE.md")
    g("GRAMMAR.md mới hơn kịch bản", newer("GRAMMAR.md", *story_deps), "lập bảng vế câu GRAMMAR.md sau lần sửa cuối")
    g("bản cho giọng (story-voice.md / story-vy.txt)", voice is not None, "viết bản phiên âm cho giọng")
    g("LISTEN.md FLAGS 0", listen_ok(), "python3 ~/Developer/lemo-films/style-refs/listen_check.py <film> --short")
    g("giọng voice/*.wav", any(f.endswith(".wav") for f in os.listdir(P("voice"))) if ex("voice") else False,
      "gen Vy v1: zsh ~/Developer/voices/tools/vy_higgs.sh story-vy.txt voice/voice.wav (references/voice.md)")
    g("build/words.json (mốc chữ)", newer("build/words.json", "build/voice.wav") and ex("build/words.json"),
      "timing_vbee.py rồi pauses.py, check_pauses FLAGS 0")
g("bìa thumbnail-9x16.jpg", ex("thumbnail-9x16.jpg") or ex("thumbnail.jpg"), "làm bìa cùng storyboard, từ khung 0")
g("video " + mp4f, os.path.exists(mp4), "render + audio + mux" if not meme else "uv run --with pillow python tools/build.py")
g("final-contact-sheet.jpg cắt từ mp4 cuối", newer("final-contact-sheet.jpg", mp4f) and os.path.exists(mp4),
  "cắt tờ khung từ mp4, mở xem từng khung")
g("QC.pass khớp mp4", qc_ok(), "qc_video.py <mp4> --short [--content|--no-narration] --visual-ok")
g("USER_APPROVED (chủ kênh duyệt trong chat)", newer("USER_APPROVED", mp4f) and os.path.exists(mp4),
  "gửi build/preview-720p.mp4, chờ chủ kênh nói đồng ý")
# an UPLOADED.txt older than the mp4 belongs to an earlier cut (a re-made film), so this cut is not published yet
g("UPLOADED.txt mới hơn mp4 (bản này đã đăng)", newer("UPLOADED.txt", mp4f) and ex("UPLOADED.txt"), "chuỗi đăng ở references/publish.md")

print(f"{name} ({'meme Short' if meme else 'phim có giọng'})")
nxt = None
for label, ok, todo in G:
    print(("  [x] " if ok else "  [ ] ") + label)
    if not ok and nxt is None: nxt = todo
if os.path.exists(mp4):
    import subprocess
    try:
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4],
                                   capture_output=True, text=True).stdout)
        print(f"  thời lượng: {dur:.1f} s")
    except (ValueError, FileNotFoundError):
        pass
if ex("UPLOADED.txt"):
    v = re.findall(r"videoId(?: mới)?:\s*(\S+)", read("UPLOADED.txt"))
    print("  UPLOADED.txt ghi videoId:", ", ".join(v) if v else "(không thấy)", "- đọc dòng cuối để biết bản nào còn công khai")
print("Bước kế:", nxt or "xong, chỉ còn việc sau khi đăng (claim, ghi bài học)")
