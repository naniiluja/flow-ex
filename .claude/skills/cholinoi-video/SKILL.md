---
name: cholinoi-video
description: Quy trình chuẩn làm một video cho kênh "Chô li nói" (JoJo, người dẫn Jolie, giọng Vy) từ chọn đề tài tới đăng YouTube, gom mọi bài học đã trả giá từ hơn 40 phim. Dùng skill này mỗi khi người dùng muốn làm, làm lại, sửa, rút ngắn, dựng, soát hay đăng một Short, meme Short, video dài, bản tiếng Anh cho Josie, hay video trả lời bình luận, kể cả khi họ chỉ nói ngắn kiểu "làm đi <id youtube>", "làm Short về tập mới", "làm lại meme X ngắn thôi", "đăng đi", "phim này tới đâu rồi". Không dùng cho việc sửa code của app flow-ex (be/, video/) hay cho video không thuộc các kênh của chủ kênh.
---

# Làm video Chô li nói

Kênh làm video bình luận JoJo cho người Việt (và kênh tiếng Anh Josie). Mỗi bước dưới đây tồn tại vì đã có một video
bị chê, bị ẩn, bị xoá hay bị claim khi bỏ qua nó. Phần "vì sao" đi kèm để em hiểu mà áp cho trường hợp mới, không chỉ làm
theo khuôn.

Phim nằm ở `~/Developer/lemo-films/<film>/` (thư mục kebab-case, ví dụ `johnny-arm-short`). Công cụ soát chung nằm ở
`~/Developer/lemo-films/style-refs/`. Quy tắc chi tiết nằm ở `~/Developer/projects/flow-ex/.claude/rules/` (đọc khi
skill trỏ tới, đừng chép lại). Giọng nằm ở `~/Developer/voices/` (khoá, đừng di chuyển hay xoá).

## Bắt đầu: biết phim đang ở đâu

Trước mọi việc, chạy:

```bash
python3 ~/Developer/projects/flow-ex/.claude/skills/cholinoi-video/scripts/film_status.py <film-dir>
```

Script đọc file trong thư mục phim và in cổng nào đã qua, cổng nào chưa, kèm bước kế tiếp. Phim mới thì tạo bằng
`scripts/new_film.sh <tên> [short|meme|long]` (chép bộ công cụ mẫu ở `assets/`). Tiếp phim cũ thì đọc `UPLOADED.txt`,
`story.md`, các ghi chú trong thư mục trước khi đụng vào.

## Chọn loại video trước

Loại video quyết định độ dài, có giọng hay không, và cổng nào áp dụng. Chi tiết từng loại ở `references/formats.md`.

| Loại | Độ dài | Giọng | Ghi chú nhanh |
|---|---|---|---|
| Short nội dung (lore, what-if, giải thích tập mới) | đủ chuyện, ~1:00-1:30, QC `--content` ≤ 90 s | Vy | Loại chính của kênh |
| Meme Short (clip gốc + chữ) | 10-30 s, tối đa 59 s | không, tiếng gốc | Ngắn để tránh claim |
| Caption meme tiếng Anh (Josie) | 8-17 s | không | Giữ trọn khung 16:9 |
| Short dẫn vào video dài | ≤ 59 s | cắt từ giọng video dài | Video liên quan = video dài |
| Short trả lời bình luận | như Short nội dung | Vy | Thẻ bình luận + trả lời có link |
| Video dài | 7-20 phút | Vy | Chuỗi có tên, TBC mũi tên gốc, màn hình kết 15 s |

## Các cổng (đi đúng thứ tự)

Mỗi cổng có điều kiện qua và có người duyệt. Không nhảy cổng: sửa một lỗi phát hiện muộn đắt gấp nhiều lần sửa sớm (một
câu sai sau khi gen giọng là đọc lại, căn lại, dựng lại; một video đăng hỏng là mất lượt đề xuất đầu tiên).

### 1. Đề tài và pitch (chủ kênh chọn)

- Short SBR gắn chi tiết canon của tập mới nhất thắng rõ (10-40 nghìn lượt so với 2-4 nghìn của phần 1-6). Chuyện ngoài
  đời chỉ được làm cú đấm phụ trong câu chuyện canon, không được làm đề tài (Short Bone Wars bị chê "nhảm").
- Pitch MỘT dòng hook + câu trả lời ở payoff + vì sao người xem tò mò. Meme thì pitch luôn câu chốt hài: copy kiểu dựng mà
  không có câu đùa bị chê "xàm".
- Kiểm hình trước khi pitch: nếu payoff dựa trên một vật trên hình, mở khung/trang thật xem vật đó là gì. Pitch Johnny
  từng khẳng định sai đó là "cái ngà".
- Gọi câu mở là "hook". Liệt kê lựa chọn bằng văn xuôi trong chat, không dùng công cụ hỏi.
- Dừng, chờ chủ kênh chọn. Chỉ làm tiếp sau khi họ chọn.

### 2. Nghiên cứu và FACTS.md

Mọi khẳng định trong lời đọc (kể cả chi tiết trong câu đùa) có một dòng trong `FACTS.md`: khẳng định, nguồn (JoJo Wiki
chương/tập, nguồn Nhật, khung anime), trạng thái. Câu hỏi sâu thì dùng skill `deep-research`, báo cáo vào
`flow-ex/reports/`. Chi tiết wiki không dẫn khung thì phải tự xem khung trước khi làm payoff, phần còn lại nói là "fan
đoán". Không Flow-gen nhân vật canon chưa có thiết kế chính thức.

### 3. Kịch bản `story.md` (Gemini viết, từ 28/11/2026)

**Gemini viết, Claude kiểm dữ kiện và chỉ sửa câu sai dữ kiện** (chủ kênh, 28/11/2026: "kệ cha phần máy soát đi... gemini viết hay hơn, claude check fact rồi sửa mấy câu sai fact thôi"). Rem không tự viết lời đọc, không sửa văn Gemini ngoài các câu sai dữ kiện. Quy trình đầy đủ (gom tệp, điều khiển Gemini qua Chrome, ghép phần, bẫy) ở `references/gemini-writing.md`; tệp tải lên gom bằng `scripts/gemini_bundle.sh`. Bộ quy tắc giọng (lối Jian, phương ngữ Nam, không "khứa", câu đùa thay vào câu đang kể, tên Stand giữ gốc, hỏi lại hook trước payoff, ...) vẫn nằm trong `references/script.md` và các rules, nhưng giờ là TÀI LIỆU ĐƯA CHO GEMINI, không phải bảng Rem chấm.

### 4. Kiểm dữ kiện (Claude) và viết lại (Gemini)

Claude đối chiếu từng khẳng định với `FACTS.md`, JoJo Wiki (WebFetch) và bản chép video nguồn, ghi `FACTCHECK.md`: bảng câu sai | nguồn đúng, mục LỆCH (wiki và video cãi nhau) hỏi chủ kênh, kết bằng dòng riêng `SAI 0` khi hết lỗi. Có câu sai thì Claude tự sửa đúng những câu đó, tối thiểu, không viết lại cả đoạn và không hỏi chủ kênh (chủ kênh 28/11: "chỉ sửa những chỗ sai fact chứ không được sửa toàn văn"); wiki và video nguồn cãi nhau thì theo wiki. Rồi kiểm lại câu vừa sửa. Hook giọng chặn gen cho tới khi `FACTCHECK.md` có `SAI 0` và mới hơn `story.md`. Đã BỎ: cổng 13 mục, `check_script.py`, `check_clauses.py`, `listen_check.py`, `GRAMMAR.md`, 34 đầu việc G/R/F/S, agent Opus review (các tài liệu cũ nhắc tới chúng là tồn dư).

### 5. Chủ kênh duyệt kịch bản

Đưa toàn văn bản Gemini kèm danh sách mục LỆCH. Bản đã duyệt thì giữ nguyên văn; chủ kênh tự sửa chữ ("Chô li nói" thành "Chô li", 28/11) thì áp đúng chỗ đó. Chủ kênh chê thì đưa lời chê cho Gemini viết lại, rồi kiểm dữ kiện lại.

### 6. Bản cho giọng và giọng đọc

`story-vy.txt` (Higgs): cùng lời, tên tiếng Anh viết NGUYÊN GỐC (Gyro, Diego, Steel Ball Run), KHÔNG phiên âm: Higgs tự
đọc được, còn bản phiên âm "sờ tiu bo răn" làm nó ngắt giữa "bo" và "răn" (chủ kênh, 2026-11-15). Câu hỏi payoff đứng
riêng một đoạn. Phiên âm theo `style-refs/phien-am.md` chỉ còn cho `story-voice.md` khi đọc bằng Vbee/VieNeu. Gen bằng Vy v1 (Higgs TTS 3, `vy_higgs.sh`), căn mốc
chữ, sửa khoảng nghỉ tới FLAGS 0. Lệnh và bẫy ở `references/voice.md`. Hook giọng chặn mọi lần gen (Vbee và `vy_higgs.sh … voice/`) khi `LISTEN.md`/`GATE.md` cũ
hơn kịch bản: đó là thiết kế, đừng tìm cách lách.

### 7. Hình, storyboard, bìa (chủ kênh duyệt storyboard với phim mới kiểu)

Dựng theo `references/visual.md`: footage anime màu và trang manga, đổi hình mỗi 2-3 s, khung 0 có chủ thể và giống bìa,
vòng khoanh tối đa một mỗi nhịp, chữ viền không hộp. Bìa `thumbnail-9x16.jpg` (video dài: `thumbnail.jpg` 16:9) làm CÙNG lúc với storyboard, từ chính khung 0. Ảnh Flow nào
cũng phải gỡ ngôi sao Gemini trước khi dựng (`references/visual.md`); video dài phải có đoạn kết To Be Continued bằng mũi
tên gốc của anime và màn hình kết 15 s (`references/formats.md`), soát bằng `render.py --tail` trước khi render cả phim.
Xuất `render.py --board` và tự soát từng khung trước khi đưa.

### 8. Tiếng, ghép, QC

`audio.py` (nhạc CC BY chưa dùng, hạ dưới giọng, không cắt cứng) → `mux.sh` (-14 LUFS, TP -1,2) → tờ khung
`final-contact-sheet.jpg` cắt từ mp4 cuối → mở xem từng khung → QC:

```bash
python3 ~/Developer/lemo-films/style-refs/qc_video.py <film>.mp4 --short [--content] [--no-narration] --visual-ok   # video dài: bỏ --short
```

QC không chỉ là cờ: nó so khung 0 với bìa nhưng không biết khung 0 có ĐÚNG hình không (Short Johnny qua QC với khung 0 là
cảnh nắm cổ tay). Tự nhìn khung 0 và nửa giây đầu.

### 9. Chủ kênh xem bản cuối

Gửi bản xem trước 720p (`build/preview-720p.mp4`) và tờ khung. Chỉ khi chủ kênh nói rõ đồng ý trong chat mới ghi
`USER_APPROVED` (lời của họ + ngày). Không bao giờ tự ghi file này.

### 10. Đăng (một lần duy nhất)

Theo đúng chuỗi ở `references/publish.md`: upload API (`containsSyntheticMedia: false`), `list_videos` xác nhận đúng một
bản, playlist đúng chủ đề, Studio qua Chrome (đổi đúng kênh Chô li nói, bìa Short bằng file input ẩn, video liên quan,
bỏ tick địa điểm/khái niệm, Lưu, tải lại kiểm), ghi `UPLOADED.txt`. Đăng lại làm mất lượt tiếp cận: chỉ đăng lại khi sai
dữ kiện hoặc hỏng nặng, và hỏi chủ kênh trước.

### 11. Sau khi đăng

Báo link, ghi `UPLOADED.txt`, rồi TỰ chạy `/ccf:updatespec` không cần hỏi (chủ kênh dặn 2026-11-23; hook sau `upload_video` nhắc). Short có footage dài hơn 60 s thì vào Studio xem claim/chặn và báo. Bài học mới (một lời chê,
một bẫy kỹ thuật) thì ghi vào ghi nhớ hoặc `.claude/rules/` để lần sau khỏi lặp.

## Giao tiếp với chủ kênh

Trả lời tiếng Việt, văn xuôi, ý chính trước, ít gạch đầu dòng. Báo thẳng chỗ chưa đạt kèm cách sửa, không chấm đạt bằng
lời. Việc dài chạy nền và chờ thông báo, không ngủ chờ. Xong việc dài thì `zsh ~/Developer/tools/vy-notify/vy_notify.sh "Render xong rồi nha."` (giọng Vy, câu đã cache phát ngay; câu mới tự gen bằng Higgs). Mỗi lần chỉ
render một phim (máy 16 GB từng sập khi chạy ba). Các bước có thể chạy song song khi không phụ thuộc nhau (tải footage, chọn
nhạc, phiên âm A/B trong lúc chờ duyệt kịch bản).

## Tài liệu kèm

- `references/formats.md`: từng loại video, cấu trúc, độ dài, ví dụ phim mẫu.
- `references/script.md`: cách viết và các lời chê đã nhận, đọc trước mỗi kịch bản.
- `references/voice.md`: Vy v1 trên Higgs (thẻ cảm xúc, sửa câu), căn mốc, khoảng nghỉ, phiên âm, sửa một câu.
- `references/visual.md`: render.py, footage, bìa, vòng/nhãn, nhạc, meme.
- `references/publish.md`: chuỗi đăng, Studio, playlist, mô tả, bẫy YouTube.
- `references/traps.md`: bẫy kỹ thuật đã gặp (ffmpeg, whisper, shell) và cách tránh.
- `references/gemini-writing.md`: Gemini viết lời đọc, Claude kiểm dữ kiện (từ 28/11/2026), cách điều khiển Gemini qua Chrome; `scripts/gemini_bundle.sh` gom tệp tải lên.
- `scripts/film_status.py`, `scripts/new_film.sh`; `assets/template-short/tools/` (render, audio, mux, pauses,
  timing, sheet của Short Johnny), `assets/template-meme/tools/build.py` (meme Diego giọng DIO),
  `assets/template-long/tools/` (bộ dựng 16:9 của video dài DIO thắng ở Cairo: render, holes, audio nhiều bài, find_cut,
  vsheet, mũi tên TBC phông xanh).
