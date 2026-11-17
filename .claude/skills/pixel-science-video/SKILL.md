---
name: pixel-science-video
description: Làm video khoa học "điều gì xảy ra nếu…" bằng đồ hoạ pixel 3D (sa bàn three.js, camera cao kiểu tilt-shift, pass pixel hoá), dọc 9:16 khoảng 90 s, lời đọc tiếng Anh Kokoro, phụ đề và đồng hồ câu chuyện, tiếng động thu thật lấy từ mạng, nhạc Kevin MacLeod. Phim mẫu chủ kênh đã duyệt là "No Oxygen for 30 Seconds" (2026-11-17). Dùng khi người dùng muốn làm video khoa học, giả lập thảm hoạ, "what if", "thế giới ra sao nếu…", video pixel art kiểu phim oxy, hay nói "làm như video oxy". Không dùng cho Short JoJo của Chô li nói (dùng cholinoi-video) hay cho code app flow-ex.
---

# Video khoa học pixel 3D (khuôn phim "No Oxygen for 30 Seconds")

Phim mẫu nằm ở `~/Developer/lemo-films/oxy-5-giay/`. Phim này chủ kênh đã khen ("tôi ưng ý về video này"). Mọi phim
mới đều bắt đầu bằng cách chép bộ máy của phim mẫu, không viết lại từ đầu. Máy render là lemo-opuscar (`~/lemo-opuscar`,
skill `lemo-opuscar`). Không theo khuôn Chô li nói: không câu chào, không người dẫn, lời đọc tiếng Anh.

## 1. Tạo phim mới

```bash
sh ~/Developer/projects/flow-ex/.claude/skills/pixel-science-video/scripts/new_film.sh <ten-phim>
```

Script chép code engine, font và mô hình CC0 sang `~/Developer/lemo-films/<ten-phim>/`, rồi symlink `sfx/` (kho 74 tiếng thu thật) và `node_modules`. Nó không chép `voice/`, `audio/`, `out/`, `stills/` của phim mẫu.

Các file của phim, mỗi file một việc:

| File | Việc |
|---|---|
| `film.js` | Timeline, nguồn duy nhất cho hình, đồng hồ, phụ đề, mốc tiếng. Gồm `GAP` (khoảng nghỉ trước mỗi câu), `MARK` (mốc theo chữ của whisper), mảng shot `SH` (`from`, `set`, `story`, `cam[2]`, `F(lt,u,t)`) |
| `cityset.js` | Sa bàn thành phố đêm (đường, nhà, quầy, xe, người, máy bay, xác, lửa), điều khiển bằng trường `F` |
| `orbit.js` / `lung.js` | Trái Đất (bản đồ NASA, đèn tắt theo `F.lights`), bên trong phổi |
| `models.js` | Mô hình có sẵn: xe và người Quaternius (CC0, người có clip Idle, Walk, Death…), 747 Miha Lunar (CC BY 3.0). Tư thế không có clip thì throw |
| `burn.js` | Lửa (`blaze`), khói billboard pixel (`smoke`), bụi |
| `main.js` / `post_ts.js` | Renderer 1080×1920, DOF và tilt-shift, bloom, pass pixel hoá (`?pix=5`, đặt SAU OutputPass) |
| `ui.js` | Đồng hồ viền đỏ, phụ đề theo cụm (chữ của kịch bản, giờ của whisper), viền xám, chớp trắng |
| `tools_timeline.mjs` | Xuất `audio/timeline.json` (câu, shot, mốc) từ `film.js` cho bước trộn tiếng |
| `mix.py` | Trộn giọng, tiếng thu thật và nhạc, hạ tiếng dưới giọng, ghi `audio/mix.wav` |
| `mux.sh` | Loudnorm hai lượt -14 LUFS / TP -1,2, libx264 crf 16, bản 720p, tờ khung `final-contact-sheet.jpg` |

## 2. Thứ tự làm (không nhảy bước)

1. **Nghiên cứu**: dùng skill `deep-research`, báo cáo để ở `flow-ex/reports/`. Mọi con số của lời đọc phải có nguồn, và phải ghi rõ chỗ nào là phóng đại phổ biến trên mạng. Hậu quả vật lý tính trước rồi mới dựng cảnh.
2. **Brief và treatment** (`BRIEF.md`, `TREATMENT.md`): chủ kênh chọn cấu trúc. Khuôn đã duyệt có ba chặng: con người cảm thấy gì, rồi cảnh vật xung quanh, rồi cả Trái Đất. Đồng hồ câu chuyện chạy suốt, và có một cao trào gắn đúng mốc vật lý (ở phim mẫu là lửa bùng lại ở giây 30).
3. **Kịch bản** `story.md`: tiếng Anh chính tả Mỹ, mỗi dòng một câu đánh số, khoảng 220 chữ cho 90 s. Câu đầu nói lại đúng lời hứa của tiêu đề. Không có câu chào.
4. **Giọng**: Kokoro `af_heart`, speed 1.0, ghi `voice/NN.wav`, `dur.json`, `words.json`. Soát bằng `core/tts/asr_check.py … --lang en` cho tới khi 0 mismatch.
5. **Board ảnh tĩnh** trước khi render video: `node core/render/still.mjs <film> --size 1080x1920 --range 0.5:88:2.5 --out <film>/stills/fN`, ghép bằng `python3 sheet9.py`, rồi tự soát từng khung: vật có trong khung không, có khối nhà nào che không, khói lửa có vỡ ô không.
6. **Render**: `node core/render/video.mjs <film> --fps 30 --workers 4 --size 1080x1920 --out <film>/out/video.mp4`. Phim 90 s mất khoảng 2 phút. Mỗi lần chỉ render một phim.
7. **Tiếng**: chạy `node tools_timeline.mjs`, sửa phần SFX trong `mix.py` theo shot của phim mới, rồi `uv run --with numpy --with scipy python mix.py`.
8. **Soát tiếng bằng whisper**: cắt `mix.wav` theo từng câu, chạy `asr_check.py voice/lines.json audio/mixcheck --lang en --model small.en`. Câu nào sai chữ thì dời mốc va chạm ra sau chữ đó (`wordEnd(...) + .1`), hoặc thêm `GAP`, hoặc hạ tiếng động. Không được hạ giọng đọc.
9. **Ghép**: chạy `./mux.sh`, rồi mở `final-contact-sheet.jpg` xem từng khung.
10. **Giao**: gửi `out/preview-720p.mp4` cho chủ kênh. Khi chủ kênh xin link thì đẩy lên Drive (mục 5). Chỉ đăng khi chủ kênh đồng ý rõ ràng.

## 3. Những gì chủ kênh đã chọn hoặc đã chê

- Máy bay, ô tô, người đều phải là mô hình 3D có sẵn, pixel hoá bằng pass sau render. Xe và máy bay tự dựng bằng hình hộp bị chê "như bị sida". Mô hình người có sẵn thì dùng luôn, không gen bằng Flow. Nguồn tìm mô hình: poly.pizza (lấy file glb từ trang của mô hình, gọi thẳng id sẽ trả về XML), Quaternius.
- Tiếng động phải là bản ghi thật trên mạng ("cái nào tận dụng lại được thì cứ tận dụng, không cần phải gen"). Kho có sẵn ở `oxy-5-giay/sfx/`, nguồn ghi trong `sfx/CREDITS.txt` (BigSoundBank CC0, Mixkit, archive.org). Thiếu tiếng thì tìm ở Mixkit, BigSoundBank, archive.org, Wikimedia Commons. Pixabay bị Cloudflare chặn, soundbible bị treo. Chỉ tự tạo tiếng (sfx.py: `thump`, `rumble`) để lót thêm.
- Âm thanh phải đúng vật lý: khi không có oxy thì không có tiếng nổ hay lửa. Động cơ tắt bằng `wind_down` (hạ tốc độ phát và nhỏ dần). Còi xe vẫn kêu vì chạy bằng ắc quy. Người vẫn nói chuyện cho tới lúc ngã.
- Nhạc: Kevin MacLeod (CC BY 4.0), chọn bài chưa phim nào dùng (`ls ~/Developer/lemo-films/*/music`). Nhạc dừng hẳn từ cú va chạm tới cú bùng lửa.
- Lửa trông thật nhưng vẫn là pixel. Khói dùng texture 64 px, ramp `dz` 0,12, vì 32 px nhìn gần thì vỡ ô bàn cờ.
- Góc máy đẹp kiểu phim Subaru/Rem: camera cao 3/4, tilt-shift, nhiều góc trong mỗi chặng (sát mặt đường, trên cao, bám theo máy bay).

## 4. Bẫy đã gặp

- Chú thích `//` chèn giữa một dòng code dài nuốt luôn phần sau của dòng. Sau mỗi lần sửa bằng script phải chạy `cp film.js $TMPDIR/f.mjs && node --check $TMPDIR/f.mjs`.
- Ảnh tĩnh mặc định ra 1920×1080, phải luôn thêm `--size 1080x1920`. Tên file theo giây (`t_11.5` khác `t_11.50`), nên dùng `--range` để tờ khung không lấy nhầm ảnh cũ.
- Pass pixel chia bậc màu trong không gian linear gây vệt băng màu, nên pass phải đặt sau OutputPass.
- Than hay lửa tô phẳng màu phát sáng trông như tấm nhựa, phải dùng texture pixel.
- Camera bám máy bay phải giữ máy bay trong khung nửa đầu shot rồi mới hạ xuống (`k = ease(cl((u - .5) / .5))`), nếu không máy bay ra khỏi khung ngay.
- Bộ khung nhà chắn trước camera: đặt camera trên trục đường, không đặt ở góc block.
- Trong zsh, `$X:linear` bị hiểu là modifier `:l`. Phải viết `${X}` (bẫy này từng làm hỏng tham số loudnorm).
- Hàm envelope và mảng tiếng phải cùng độ dài: `rec()` cắt hoặc độn đúng `int(d*SR)` mẫu.
- Cú va chạm đặt ở `word(...)` (đầu chữ) sẽ đè lên chữ đó, whisper nghe "airport" thành "aircraft". Đặt ở `wordEnd(...) + .1`.

## 5. Đẩy lên Drive và lấy link

Job launchd `com.naniiluja.rclone-developer-sync` sync `~/Developer` lên `gdrive:Backup/Developer` mỗi giờ. Khi chủ kênh xin link, không chờ job mà đẩy thẳng:

```bash
D="gdrive:Backup/Developer/lemo-films/<film>/out"
rclone copy out "$D" --include "<file>.mp4" --include "preview-720p.mp4"
rclone link "$D/<file>.mp4"     # mở quyền "ai có link đều xem được", nhớ nói cho chủ kênh biết
```

Lượt sync sau đó giữ nguyên ID file, nên link vẫn dùng được.

## 6. Tiêu đề, mô tả, ghi nguồn

Tiêu đề là câu hỏi chứa từ khoá ("What If Earth Lost Oxygen for 30 Seconds?"). Câu đầu mô tả lặp lại từ khoá đó. Đoạn giữa nêu chuyện xảy ra nhưng không lộ payoff. Câu hỏi bình luận để ở mô tả, không đọc trong video. Dùng tối đa 5 hashtag. Ghi nguồn bắt buộc: nhạc Kevin MacLeod (CC BY 4.0) và mọi mô hình CC BY (747: Miha Lunar). Bản mẫu có trong `CREDITS.txt` của phim mẫu. Không nhắc chữ "AI".
