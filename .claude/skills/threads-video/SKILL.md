---
name: threads-video
description: Làm video "thread" cho kênh Phường Sợi Chỉ từ bài đăng Threads đang trending: bài gốc và các bình luận nhiều like nhất hiện thành thẻ trắng trên nền clip Pexels, giọng Jian (Higgs) đọc bản đã sửa chính tả, nhịp nhanh; mỗi phim kèm ảnh bìa, bản chữ đăng SEO và tờ hướng dẫn thiết lập để tới khán giả Việt. Dùng skill này mỗi khi chủ kênh gửi link threads.com, nói "làm clip thread", "làm quả này", "chọn bài trending trên Threads", hoặc muốn làm thêm một lô video thread, kể cả khi chỉ dán mỗi cái link. Không dùng cho Short JoJo của Chô li nói (dùng cholinoi-video).
---

# Video thread (Phường Sợi Chỉ)

Khuôn đã chạy 34 phim (lô 1 ngày 22/11, lô 2 ngày 23/11, lô 3 ngày 25/11, t26 theo link chủ kênh gửi, lô 4 gồm t27-t34 cùng ngày). Thư mục làm việc là
`~/Developer/lemo-films/threads-batch` (mỗi phim một thư mục `tNN-tên`, thành phẩm vào `final/<số>-<tên>.mp4`). Bộ máy nằm trong
`scripts/` của skill này, chạy thẳng từ đây, không cần chép sang chỗ khác. Tài sản cố định: `threads-batch/ref/jian_ref.wav|txt`
(mẫu giọng Jian) và `threads-batch/bg.txt` (id clip nền của từng phim; clip nằm ở `<phim>/bg/`, hầu hết symlink từ phim cũ).

## 1. Chọn bài và lấy chữ

- Chủ kênh gửi link thì làm đúng bài đó. Không có link thì chọn bài đang trending: đăng trong 1-3 ngày, nhiều like và nhiều
  bình luận, chuyện nằm trong CHỮ. Bỏ bài mà chuyện nằm trong ảnh hay video, bài hại trẻ em, drama người nổi tiếng (K.O), chính
  trị. Bài chạm chuyện nhạy cảm thì chỉ giữ nếu bình luận chọn là lời cảnh báo an toàn (t23).
- Chủ kênh (25/11): chỉ cần bình luận NHIỀU LIKE NHẤT trang bài liệt kê, ít like cũng được; điều quan trọng là bài trending.
- Mở bài bằng Claude-in-Chrome (`navigate`, rồi `get_page_text`). Tiêu đề tab chính là chữ bài đăng; số đếm xếp theo thứ tự
  like / bình luận / chia sẻ lại / gửi; "Hàng đầu" ngăn bài với bình luận. Ngày tương đối ("22 giờ", "1 ngày") đổi ra ngày thật.
  Chụp một ảnh màn hình để chắc bài không có ảnh gánh nội dung. `scripts/scrape_search.js` lọc bài trending từ kết quả tìm kiếm
  (chạy bằng `javascript_tool` trên trang tìm kiếm), `scripts/scrape_replies.js` liệt kê bình luận theo like.
- Không đọc DM, chỉ vùng bài đăng; đóng tab mình mở khi xong.

## 2. Viết phim (`scripts/film_template.py`)

Chép template thành `threads-batch/tools/filmsN.py`, sửa tên phim, nguồn, thẻ, nhạc, nền rồi chạy `python3 filmsN.py`. Nó ghi
`story.txt`, `cards.json`, `raw.md`, `music.txt`, symlink `bg/` và dòng `bg.txt`. Quy tắc cho từng thẻ:

- Thẻ hiện chữ GỐC (sai chính tả, viết tắt, emoji giữ nguyên). Lời đọc là bản đã sửa: đúng chính tả, từ viết đủ ("không", "công
  ty", "gia đình"), số viết thành chữ ("năm tỷ"), tên riêng đọc như người Việt đọc. Chủ kênh yêu cầu "correct lại cho đúng chính
  tả rồi mới gen giọng".
- Một thẻ là một bình luận (hoặc bình luận và câu trả lời ngay dưới của tác giả, khi đọc là biết trả lời đúng người đó). Khoảng 6
  thẻ, 40-60 giây; thẻ đầu là bài gốc. Kết bằng bình luận hay bài thứ hai của tác giả có cú chốt.
- Mỗi câu lời đọc từ 4 từ trở lên: Higgs đọc sai câu một hai chữ ("Vô dụng." chấm 0, "Chắc tuỳ." thành "Chắc đùi"). `tag.py` in
  danh sách câu ngắn, gộp vào câu kế rồi chạy lại. Chữ tục ("vl") đổi thành từ nhẹ ("kinh khủng", "vãi").
- Bài về người thật chỉ kể điều bài và bình luận đã nói, không thêm lời đánh giá của mình.

## 2b. Cổng meme (chủ kênh 1/12/2026: "flow phân tích, báo cần 3 meme, người dùng up hình, rồi mới gen")

Sau khi `film_template.py` ghi `cards.json` và TRƯỚC khi gọi `run_film.sh`, Rem đọc các thẻ và chọn 0-3 chỗ hợp để chèn meme: ngay sau
một bình luận có cú đấm, cảnh bi hài hoặc phản ứng cảm xúc (không chèn sau thẻ cuối, không hai slot liền nhau, tối đa 1 slot mỗi
~15 giây phim). Ghi `<phim>/memes/slots.json`:
`{"skip": false, "slots": [{"id": 1, "after_card": 2, "dur": 1.3, "sfx": "record-scratch", "why": "...", "hint": "meme nên là gì"}]}`
(`sfx` là tên file trong `lemo-films/style-refs/sfx/` không kèm `.wav`; `dur` 1-1,5 s theo `feedback_meme_inserts_short`); SFX hài thêm 1/12: `sad-trombone`, `ba-dum-tss-crickets`, `awkward-cricket`, `cartoon-wink`, `funny-retro-lose`, `wrong-answer`, `drum-roll-rimshot`, `sitcom-laugh-applause`, `quick-record-scratch`, độ dài và cách dùng ở `SOURCES.txt` cùng thư mục; file dài hơn `dur` bị cắt đuôi).
Rồi chạy `python3 scripts/meme_slots.py show <phim>` và dán kết quả cho chủ kênh: cần mấy meme, đặt sau thẻ nào, SFX gì, hình kiểu gì.
Chủ kênh gửi ảnh (lưu thành `<phim>/memes/<id>.jpg|png|webp`) hoặc nói "bỏ meme" (`meme_slots.py skip <phim>`). Ảnh là ảnh tĩnh,
meme 2026 có nguồn, ghi nguồn vào `<phim>/memes/SOURCES.md`. `run_film.sh` tự dừng với `MEME-WAIT` (exit 3) khi còn slot thiếu ảnh,
nên chỉ gen giọng sau khi đủ ảnh hoặc đã bỏ. `build3.py` chèn ảnh (khung 960x1300 giữa màn, nền tối 60%) và SFX vào giữa khoảng nghỉ
trước thẻ kế, giọng dừng rồi tiếp, mọi mốc phía sau dời đúng `dur`. Không có `slots.json` thì phim dựng như cũ.

### 2c. Ảnh phóng to (chủ kênh 3/12/2026)

Thẻ nào có ảnh trong bài thì sau khi đọc xong thẻ, ảnh phóng dần lên giữa màn hình (55% → 100% trong 0,4 s, nền tối 60%) kèm tiếng `fast-whoosh`.
Khai trong `cards.json`, ở thẻ đó: `"zoom": {"img": "img/1.webp", "kind": "text"|"photo"}`.
- `photo` (meme, ảnh người, đồ vật): giữ 2,2 s cho người xem nhìn, không đọc gì.
- `text` (ảnh chụp tin nhắn, bài báo, biển hiệu): chờ 1 s rồi giọng đọc luôn chữ trong ảnh. Chữ đó là MỘT đoạn `story.txt` đặt cuối thẻ
  (nhớ tính vào `paras` của thẻ); ảnh ở lại tới hết lúc đọc cộng 0,4 s. Ảnh dài hơn ~45 từ chữ thì dùng `photo`.
`build3.py` gộp zoom và meme chung một cơ chế "gap" (`gaps`, sắp theo mốc cắt); zoom và meme sau cùng một thẻ thì zoom trước. Web laptop tự làm việc này:
Claude gắn `img_kind` (+ `img_voice` cho ảnh chữ) vào bài có ảnh, `pipeline.py` ghi `zoom` và đoạn đọc vào film. Phim làm tay trên Mac phải tự ghi `zoom` và đoạn đọc.

## 3. Dựng (`scripts/run_film.sh <thư-mục-phim> [chữ/giây]`)

Chạy nền bằng `run_in_background`, MỘT phim một lúc (Higgs chiếm khoảng 10 GB RAM, ba render song song từng làm sập máy). Chuỗi:
`tag.py` (thẻ `<|prosody:speed_fast|>` đầu mỗi câu) → `cards.mjs` (PNG thẻ và band, thẻ cao tối đa 940 px, tự thu nhỏ chữ) → Higgs
Jian (`HIGGS_MODEL=base` với mẫu Jian) → `mkfast.py` (khoảng nghỉ 0,3/0,4/0,55 s, tempo tối đa 1,15 về 4,6 chữ/giây) → `build3.py`
(nền clip Pexels cắt mỗi 3,4 s, thẻ ở y=360, loudnorm -14 LUFS). Nhạc: lô 3 có nhạc hạ dưới giọng bằng sidechaincompress; từ t26 chủ kênh bỏ nhạc (25/11: "mấy clip mới ko cần nhạc nữa"), nên `music.txt` để rỗng và `build3.py` dựng chỉ có giọng. Chủ kênh muốn có nhạc lại thì ghi đường dẫn mp3 vào `music.txt`. Xong in `FILM-DONE`.
Một phim 60 s mất chừng 10 đến 15 phút. Lô nhiều phim: dùng cùng vòng lặp, chờ file `voice/voice.wav` của phim trước.

Các thông số này là chủ kênh duyệt 25/11/2026: thẻ nằm thấp (không sát mép trên) và nhịp nhanh hơn lô 2.
Chưa có phản hồi bằng tai về 4,6 chữ/giây; nếu chê nhanh thì chạy lại `mkfast.py <phim> 4.3` rồi `build3.py`. Nếu thẻ speed_fast
làm Jian mất âm sắc thì bỏ thẻ, giữ tempo.

## 4. Soát trước khi đưa

- Tờ ảnh `out/sheet.jpg` (một khung mỗi 2 giây): thẻ không đè band chủ đề, không chữ tràn, nền khớp.
- Đo ebur128: -14 đến -14,5 LUFS, peak khoảng -1,2 dBFS. Thẻ cuối hiện dưới 3 giây thì nói với chủ kênh (lời đọc ngắn).
- Whisper kiểm lại lời đọc nếu nghi Higgs đọc sai; giọng Jian là giọng Bắc, "trầu" nghe ra "chầu" là chất giọng, không phải lỗi.
- Phim có nhạc (lô 3 trở về trước) dùng Kevin MacLeod, CC BY 4.0, phải ghi trong mô tả: "Music: <tên bài> by Kevin MacLeod (incompetech.com), CC BY 4.0".
  Bài đã dùng (nằm ở `lemo-films/*/music/`): Carefree, Scheming Weasel (faster), Funkorama, Dreamer, Sneaky Snitch, Fluffing a
  Duck, Pixel Peeker Polka (faster), Cipher, Local Forecast, Monkeys Spinning Monkeys, Hidden Agenda. Chọn bài theo không khí
  chuyện (châm biếm nhẹ: Hidden Agenda; vui: Carefree, Funkorama; căng: Cipher).

## 4b. Ảnh bìa và chữ đăng (chủ kênh yêu cầu 25/11: mỗi phim kèm thumbnail và script SEO)

`scripts/film_template.py` ghi thêm `seo.json` cho mỗi phim (tiêu đề tối đa 70 ký tự dạng "câu chuyện | Threads", hai câu tóm tắt,
câu hỏi bình luận, 3 cụm tìm kiếm, tên bài nhạc nếu có). Sau khi phim dựng xong chạy `python3 scripts/package.py <thư-mục-phim>`:
nó cắt `thumb.jpg` (khung 0,2 s của phim, chính là thẻ bài đăng và dòng chủ đề, khớp quy tắc "khung đầu giống ảnh bìa") và viết
`seo.md` (tiêu đề, mô tả theo mẫu kênh, thẻ lấy từ gợi ý tìm kiếm tiếng Việt của YouTube, hashtag, bình luận ghim, nhắc việc Studio).
Mô tả phải là câu đủ chủ vị, có dòng nguồn @tác giả và đường link bài Threads, dòng xin gỡ, và dòng ghi công nhạc khi phim có nhạc.
Thiết lập kênh và từng video để tới khán giả Việt nằm ở `references/reach-vn.md`; chép tờ đó cho chủ kênh kèm lô phim.

## 5. Giao phim

- Chủ kênh muốn link Drive thì: `rclone copy final gdrive:Backup/Developer/lemo-films/threads-batch/final --include "<số>-*.mp4"` và `thumb.jpg`, `seo.md` của phim vào `.../threads-batch/package/<phim>/`,
  link thư mục đã có sẵn (`rclone link gdrive:Backup/Developer/lemo-films/threads-batch/final`, ai có link cũng xem được, nói rõ
  điều đó). Chủ kênh đã nói "xong cứ bỏ vào folder drive ấy": phim nào xong thì tự tải lên và báo.
- Xem thử trên điện thoại: `SendUserFile` bản 720p dưới 30 MB. Không `open` hay `afplay` trên Mac.
- Chưa đăng video nào của loạt này. Đăng thì theo `reference_publishing_pipeline`, chạy `/ccf:updatespec` sau chuỗi đăng.

## Bẫy đã gặp

- `ls` trong shell của Claude bị gán sang `eza` và treo lệnh: dùng `command ls`, hoặc `pkill -f "eza --icons"` khi lệnh quá hạn.
- macOS không có `sed -i` kiểu GNU: dùng Edit hoặc `sed -i ''`.
- `get_page_text` trên trang tìm kiếm trả số đếm lẫn lộn giữa các bài; chỉ tin số đếm trên chính trang bài.
- Bình luận trực tiếp của bài mới ít like (vài đến vài chục) là bình thường; không chê, không bỏ.
- Cuối `final/` có 1-15 của lô cũ: số thứ tự phim mới lấy theo số lớn nhất hiện có cộng một.
