# film_template.py: copy and edit (name, SRC, cards, MUSIC, BGFROM), then run it. Writes story.txt, cards.json, raw.md, music.txt, bg/ symlinks and the bg.txt line for each film in F.
# Each card = posts (ORIGINAL spelling, shown on screen) + voice paragraphs (corrected spelling, numbers in words, read by Jian).
# Comments = the most-liked ones the post page lists. The film below (t26) is a worked example of the contract.
import json, os
B = os.environ.get("THREADS_BATCH", os.path.expanduser("~/Developer/lemo-films/threads-batch"))  # batch folder that holds bg.txt and the films
def P(user, date, counts, text, author=False):
    d = {"user": user, "date": date, "counts": (counts + ["", "", "", ""])[:4], "text": text}
    if author: d["author"] = True
    return d
F, SRC = {}, {}

SRC["t26-du-hoc-that-nghiep"] = "https://www.threads.com/@st.luxifer/post/DgHN_3ugVyn"
F["t26-du-hoc-that-nghiep"] = ("Topic: Đi du học hai nước, tổng tầm 5 tỷ, giờ thất nghiệp ở Việt Nam", [
 ([P("st.luxifer", "24/11/2026", ["11,6K", "399", "245", "467"], "Đi du học 2 nước. Tổng tầm 5 tỷ. Giờ thất nghiệp ở VN")],
  ["Đi du học hai nước, tổng cộng tầm năm tỷ, giờ thất nghiệp ở Việt Nam."]),
 ([P("iamhuythinh", "24/11/2026", ["784", "9", "5"], "Ủa mình tưởng có tiền đi du học tức là gia đình có điều kiện mà thường hay đi kèm mqh vậy sao không xin được việc nhỉ. Và đã gọi là du học thì bạn cũng phải giỏi chứ nhỉ? Chắc do kén chọn công việc và mức lương đúng hông. Nếu giỏi bạn rẻ hướng dạy tiếng anh thử xem. Mình cũng đang thất nghiệp:))))")],
  ["Ủa, mình tưởng có tiền đi du học tức là gia đình có điều kiện, mà thường hay đi kèm mối quan hệ, vậy sao không xin được việc nhỉ? Và đã gọi là du học thì bạn cũng phải giỏi chứ nhỉ? Chắc do kén chọn công việc và mức lương, đúng không? Nếu giỏi, bạn rẽ hướng dạy tiếng Anh thử xem. Mình cũng đang thất nghiệp."]),
 ([P("nam_nguyen_sg", "24/11/2026", ["201"], "nếu gia đình có điều kiện làm kinh doanh thì cũng k quen biết dc ở cty tập đoàn lớn nên chưa chắc có tiền là có việc nha b , còn dạy tiếng Anh thì cũng phải có bằng giảng dạy còn gia sư thì có khi lại k thích làm")],
  ["Nếu gia đình có điều kiện làm kinh doanh thì cũng không quen biết được ở công ty tập đoàn lớn, nên chưa chắc có tiền là có việc nha bạn. Dạy tiếng Anh cũng phải có bằng giảng dạy, còn gia sư thì có khi lại không thích làm."]),
 ([P("tminhng_wey", "24/11/2026", ["446", "2", "7"], "Gd thừa tiền thì hẵng đi du học r về. Chứ gđ bthg đã tích tiền cho đi du học thì tìm cách ở đấy chứ về lgi đâu")],
  ["Gia đình thừa tiền thì hẵng đi du học rồi về. Chứ gia đình bình thường đã tích tiền cho đi du học thì tìm cách ở lại đó, chứ về làm gì đâu."]),
 ([P("onlyvannie_", "24/11/2026", ["198", "3", "1"], "kệ i bạn :)) mình vẫn lì mặt dù ai nói j, vẫn đang soạn vali đi London học kkk. Ko hề thất nghiệp nha 🤗 Về Vn vẫn lm MMO đủ tháng đi du lịch hai lần kkk. Có trong đầu sẽ có trong tay, và mình tin là những người con đã từng xa xứ ko một ai tầm thường !!!!"),
   P("st.luxifer", "24/11/2026", ["31", "1"], "Mình đồng tình với bạn. Bản năng sinh tồn ko ít thì nhiều cũng đã tôi luyện. Chúc bạn thành công đạt được điều bản thân mong muốn!", author=True)],
  ["Kệ đi bạn, mình vẫn lì mặt dù ai nói gì, vẫn đang soạn vali đi London học luôn. Mình không hề thất nghiệp nha, về Việt Nam vẫn làm MMO đủ tháng đi du lịch hai lần. Có trong đầu sẽ có trong tay, và mình tin là những người con đã từng xa xứ không một ai tầm thường.",
   "Mình đồng tình với bạn. Bản năng sinh tồn không ít thì nhiều cũng đã tôi luyện. Chúc bạn thành công, đạt được điều bản thân mong muốn."]),
 ([P("st.luxifer", "24/11/2026", ["558", "4", "2"], "Chợt nhận ra có nhiều ng tính xấu vl =)))")],
  ["Chợt nhận ra có nhiều người tính xấu kinh khủng."]),
])

MUSIC = {"t26-du-hoc-that-nghiep": "johnny-arm-short/music/Hidden_Agenda.mp3"}
BGFROM = {"t26-du-hoc-that-nghiep": "t12-ngon-ngu-anh"}
bg_old = {l.split()[0]: l.split()[1:] for l in open(f"{B}/bg.txt") if l.strip()}
lines = [l for l in open(f"{B}/bg.txt").read().splitlines() if l.strip() and l.split()[0] not in F]
for name, (topic, cards) in F.items():
    d = os.path.join(B, name); os.makedirs(f"{d}/bg", exist_ok=True)
    paras = [p for _, vs in cards for p in vs]
    open(f"{d}/story.txt", "w").write("\n\n".join(paras) + "\n")
    json.dump({"topic": topic, "cards": [{"paras": len(vs), "posts": ps} for ps, vs in cards]},
              open(f"{d}/cards.json", "w"), ensure_ascii=False, indent=1)
    raw = [f"# {SRC[name]} lấy 25/11/2026; bình luận = những bình luận nhiều like nhất trang bài liệt kê"]
    for ps, _ in cards:
        for p in ps: raw.append(f"{p['user']} {p['date']} [{'/'.join(c for c in p['counts'] if c)}]: {p['text']}")
    open(f"{d}/raw.md", "w").write("\n".join(raw) + "\n")
    open(f"{d}/music.txt", "w").write(os.path.expanduser(f"~/Developer/lemo-films/{MUSIC[name]}") + "\n")
    for c in bg_old[BGFROM[name]]:
        dst = f"{d}/bg/{c}.mp4"
        if not os.path.exists(dst): os.symlink(f"{B}/{BGFROM[name]}/bg/{c}.mp4", dst)
    lines.append(f"{name} " + " ".join(bg_old[BGFROM[name]]))
    print(name, len(cards), "cards", sum(len(p.split()) for p in paras), "words")
open(f"{B}/bg.txt", "w").write("\n".join(lines) + "\n")
