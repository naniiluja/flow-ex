---
name: oddatlas-video
description: Quy trình chuẩn làm và đăng một Short địa lý cho kênh YouTube tiếng Anh "Odd Atlas" (@oddatlas-k6z, khán giả Mỹ), giống hệt quy trình cholinoi-video của Chô li nói nhưng lời, tiêu đề, mô tả, tag đều bằng tiếng Anh và hình là ẢNH THẬT (NASA, USGS, Wikimedia) dựng theo kỹ thuật Chô li. Dùng skill này mỗi khi chủ kênh nói làm, dựng, sửa, SEO, đăng hay "tiếp tục" một Short cho Odd Atlas, kênh tiếng Anh về nơi chốn bí ẩn (Richat, Blood Falls, Darvaza), kể cả khi chỉ nói "làm tiếp kênh Mỹ", "đăng đi", "phim này tới đâu rồi". Không dùng cho Short JoJo tiếng Việt (dùng cholinoi-video).
---

# Làm video Odd Atlas

Kênh Odd Atlas (UCsjuCXX_9MbzrWP5o0OvKWw, handle `@oddatlas-k6z`) là kênh tiếng Anh cho người Mỹ. Chủ kênh yêu cầu (2026-11-28): quy trình làm và đăng GIỐNG HỆT Chô li nói, chỉ khác ngôn ngữ của video. Vì vậy skill này không chép lại từng cổng: đọc `../cholinoi-video/SKILL.md` cho định nghĩa 11 cổng và `../cholinoi-video/references/*` cho chi tiết, rồi áp các khác biệt dưới đây. Rem vẫn trả lời chủ kênh bằng tiếng Việt, theo phong cách của output style đang bật.

Phim nằm ở `~/Developer/lemo-films/odd-atlas/<film>/`, bộ công cụ ở `~/Developer/lemo-films/odd-atlas/tools/`. Bắt đầu bằng:

```bash
python3 ~/Developer/projects/flow-ex/.claude/skills/oddatlas-video/scripts/film_status.py ~/Developer/lemo-films/odd-atlas/<film>
```

Nó in cổng đã qua và bước kế tiếp.

## Cổng nào giữ nguyên, cổng nào đổi

| Cổng của cholinoi-video | Odd Atlas |
|---|---|
| 1 Pitch (chủ kênh chọn) | Giống. Hook là câu hỏi hoặc nghịch lý về một nơi có thật; đáp án ở payoff. Đo từ khoá Mỹ trước khi pitch (mục SEO). |
| 2 Nghiên cứu, `FACTS.md` | Giống. Nguồn Wikipedia kèm bài báo khoa học gốc, mỗi khẳng định một dòng. Địa danh, số liệu ghi cả đơn vị Mỹ (dặm, feet) và mét. |
| 3 Kịch bản `story.md` | Từ 28/11/2026 Gemini viết, Claude chỉ kiểm dữ kiện (`cholinoi-video/references/gemini-writing.md`), không máy soát, không agent review. Tiếng Anh nói, câu ngắn, ≤ 130 chữ (Short 45-50 s), hook trong 8 giây, câu hỏi payoff nói lại ngay trước đáp án, kết bằng một câu hỏi người xem. Quy tắc tiếng Việt của `script-writing.md` không áp; giữ tinh thần (một ý mỗi câu, đủ chủ vị, không khuôn câu AI, không em-dash). |
| 4 Cổng soát | `listen_check.py` và `script-gate.md` áp cho phần máy; chính tả tiếng Anh Rem tự đọc. |
| 5 Chủ kênh duyệt | Giống. |
| 6 Giọng | Higgs nữ đã chốt, giữ nguyên (`tools/voice_en.py`). Đổi giọng chỉ khi chủ kênh yêu cầu. |
| 7 Hình | ẢNH THẬT, không gen cảnh. Tìm bằng `tools/commons.py`, tải bằng `tools/fetch_real.py` (chờ 429, từng ảnh), chỉ giữ phạm vi công cộng, CC0, CC BY. Dựng `shots.json` rồi `tools/render_geo.py`: cắt cứng, chớp trắng, rung, lia chậm, `mode: card` cho ảnh nhỏ, Bangers cho tiêu đề, Oswald cho phụ đề, khung 0 là bìa. Flow chỉ gen hiệu ứng hoặc thứ không có ảnh (mặt cắt hồ dưới băng, cảnh khoan 1971). Từ 28/11 (lần 2): `fetch_real.py` chỉ tải cỡ thumbnail chuẩn 1920 px (bản gốc và cỡ lạ bị Wikimedia trả 429; chờ 10 phút không gọi gì thì hết chặn); ảnh dọc/khung bị cắt thì dùng `z0/z1` 1,5-2 cùng `cy` (ảnh ngang chỉ có `cx` tác dụng khi z=1); mỗi ảnh phải mở xem thật trước khi gắn lời (ảnh ISS tưởng là Blue Hole hoá ra là đảo khác). |
| 8 Ghép, QC | `tools/build_all.sh <film> <nhạc>` rồi `qc_video.py <mp4> --short --visual-ok`. Loudness trượt thì `LUFS=-13.3`. Tự nhìn khung 0 và tờ khung. Kiểu chữ đã duyệt (28/11): thẻ tối viền đỏ + Bangers trắng cho chữ đè hình, phụ đề Oswald trắng trên thanh đen, chữ canh GIỮA thanh theo chiều dọc (chủ kênh nhắc 28/11); `build_all.sh` giờ lấy bìa 9:16 từ khung 0 (`render_geo.py --cover`, QC đòi khung 0 = bìa nên phụ đề bắt đầu sau 0,12 s), tạo SFX CC0 theo từng cú cắt bằng `tools/sfx_track.py` và bìa 16:9 bằng `tools/cover_geo.py <film> <ảnh> "<≤3 chữ>"`. `pace.py` đã sửa lỗi chèn khoảng nghỉ vào giữa từ khi whisper kéo dài từ cuối câu. |
| 9 Chủ kênh xem bản cuối | Giống. Không tự ghi `USER_APPROVED`. |
| 10 Đăng một lần | Xem `references/publish.md`. |
| 11 Sau đăng | Tự chạy `/ccf:updatespec`, không cần hỏi. |

## SEO cho khán giả Mỹ (làm TRƯỚC khi chốt tiêu đề, giống bước "Từ khoá" của Chô li)

- `scripts/keywords.sh "<chủ đề>"` lấy gợi ý tìm kiếm YouTube Mỹ (`suggestqueries.google.com`, `ds=yt`, `gl=us`) và 12 video đứng đầu kèm lượt xem (`yt-dlp ytsearch12`). Từ khoá có lượng tìm kiếm thật đứng ĐẦU tiêu đề: "Door to Hell" thắng "Darvaza gas crater", "Eye of the Sahara" kèm góc Atlantis, "Blood Falls Antarctica".
- Tiêu đề dưới 60 ký tự, từ khoá đứng đầu, không clickbait vượt nội dung phim (chỉ ghi "Not Atlantis" khi phim có nói và có nguồn).
- Mô tả theo khuôn (đã áp cho cả ba phim 2026-11-28): hook 2-3 câu chứa từ khoá trong 150 ký tự đầu, câu hỏi bình luận lấy từ câu cuối của phim, "More Odd Atlas mysteries" kèm link hai Short khác, dòng đăng ký `?sub_confirmation=1`, một câu giới thiệu kênh, khối Sources, khối Photos (credit bắt buộc của CC BY, sinh bằng `tools/credits.py`), dòng "Images are cropped and edited by Odd Atlas. Narration is a synthetic voice.", dòng nhạc CC BY, đúng 3 hashtag (từ khoá, từ khoá, #shorts). `scripts/build_desc.py <film>` ghép toàn bộ từ `seo.json`.
- Tag lấy từ autocomplete; đơn vị Mỹ trước, mét trong ngoặc.

## Quy tắc riêng của kênh (mỗi dòng là một lần trả giá)

- `containsSyntheticMedia: false` (mục "Sử dụng AI" = Không), theo quy tắc chủ kênh. 28/11 Rem tự tick true, chủ kênh hỏi "sao YouTube nhận ra AI" và phải sửa lại cả ba. Câu "Narration is a synthetic voice." trong mô tả là lời ghi nguồn, vẫn giữ; nhãn thì không bật. Không bao giờ ghi "No AI".
- Kênh Odd Atlas nằm ở tài khoản Google khác với Chô li nói. Studio hay mở sẵn kênh Chô li nói: sau khi mở Studio, kiểm avatar la bàn có dấu hỏi; sai thì avatar > Chuyển đổi tài khoản > Odd Atlas. Không bao giờ sửa video của kênh khác.
- Mỗi lần đăng một video, không đăng hàng loạt: kênh mới bị chặn khi upload quá nhiều, và API còn 10.000 đơn vị mỗi ngày (upload 1.600, ghi 50). Phụ đề và bìa làm trong Studio để khỏi tốn hạn mức. Hạn mức upload của kênh: 28/11 sau 5 video trong ngày `upload_video` trả "exceeded the number of videos" (Blue Hole chờ ở `great-blue-hole/UPLOAD_PENDING.txt`); gặp thì dừng, không thử lại liên tục, đăng tiếp sau khoảng 24 giờ.
- Danh sách phát duy nhất: "Geography Mysteries". Kênh còn một playlist "JoJo Steel Ball Run memes" thừa từ trước, không đụng.
- "Video có liên quan": bỏ qua khi kênh chưa có video dài; có video dài thì dùng video dài mới nhất (như Chô li).
