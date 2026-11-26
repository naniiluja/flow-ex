# package.py <film-folder> [...]: cover + upload text for a finished thread film (needs out/video.mp4 and seo.json from films5.py-style scripts).
# Writes <film>/thumb.jpg (frame 0.2 s of the final video = what the viewer sees first; card + topic band, 1080x1920) and
# <film>/seo.md (title, description, tags from Vietnamese YouTube autocomplete, hashtags, pinned comment, Studio checklist).
import json, os, subprocess, sys, urllib.parse, urllib.request

def autocomplete(q):
    url = "https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&hl=vi&gl=VN&q=" + urllib.parse.quote(q)
    try:
        with urllib.request.urlopen(url, timeout=10) as r: return json.loads(r.read().decode("utf-8", "replace"))[1]
    except Exception as e:
        print("autocomplete failed for", q, e, file=sys.stderr); return []

def hashtag(s): return "#" + "".join(w.capitalize() for w in s.split())

for F in sys.argv[1:]:
    F = os.path.abspath(F); name = os.path.basename(F); S = json.load(open(f"{F}/seo.json"))
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "0.2", "-i", f"{F}/out/video.mp4", "-frames:v", "1", "-q:v", "2", f"{F}/thumb.jpg"], check=True)
    tags, seen = ["threads", "bài đăng threads", "bình luận threads", "phường sợi chỉ"], set()
    for kw in S["kw"]:
        for t in [kw] + autocomplete(kw)[:6]:
            if t.lower() not in seen: seen.add(t.lower()); tags.append(t)
    keep, n = [], 0
    for t in tags:                                  # YouTube allows 500 characters of tags in total
        if n + len(t) + 1 > 450: break
        keep.append(t); n += len(t) + 1
    tags = keep
    tagline = " ".join(["#Threads", "#PhườngSợiChỉ", "#Shorts", hashtag(S["kw"][0])])
    music_line = (f"Music: {S['music']} by Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0 (https://creativecommons.org/licenses/by/4.0/)\n\n" if S.get('music') else "")
    desc = f"""{S['hook']}

{S['ask']} Cho Phường Sợi Chỉ biết ở bình luận nhé.

Bài đăng gốc của @{S['user']} trên Threads có {S['views']} lượt xem: {S['url']}

Phường Sợi Chỉ gom những bài đăng cả Threads bàn tán và đọc lại cùng các bình luận nhiều lượt thích nhất.

Toàn bộ bài đăng và bình luận hiện trên hình là của các tài khoản Threads ghi tên trên hình. Nếu bạn là tác giả và muốn gỡ, hãy nhắn cho kênh, mình gỡ ngay.

{music_line}{tagline}
"""
    md = f"""# {name}: đăng

## Tiêu đề ({len(S['title'])} ký tự)
{S['title']}

## Mô tả
{desc}
## Tags ({sum(len(t) + 1 for t in tags)} ký tự)
{', '.join(tags)}

## Bình luận ghim
{S['ask']}

## Studio (xem HUONG-DAN-REACH-VN.md)
- Ảnh bìa: `thumb.jpg` (khung 0). Short: đặt ảnh bìa trong Studio sau khi upload, rồi tải lại trang để kiểm.
- Ngôn ngữ video `vi`, ngôn ngữ tiếng nói `vi`, phụ đề tiếng Việt, danh mục Giải trí, không dành cho trẻ em.
- Bỏ tick Địa điểm nổi bật, Tự động hiển thị khái niệm, chương tự động; chọn đúng danh sách phát.
"""
    open(f"{F}/seo.md", "w").write(md)
    print(name, "thumb.jpg", os.path.getsize(f"{F}/thumb.jpg") // 1024, "KB;", len(tags), "tags")
