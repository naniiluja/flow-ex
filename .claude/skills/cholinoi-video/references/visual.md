# Hình, dựng, bìa, nhạc

## Nguồn hình

- Footage anime: tập Netflix/YouTube tải bằng yt-dlp vào `src/` (đừng dùng `player_client=mweb`, nó ra 360p). Dưới 1080p
  thì phóng bằng Real-ESRGAN `animevideov3` x2. Cắt 22% phần phụ đề in sẵn ở mọi nguồn, rồi OCR `film.mp4` tìm phụ đề lọt
  trước khi đăng.
- Trang manga, bìa chương, ảnh infobox: static.jojowiki.com, ghi nguồn vào `img/SOURCES.txt`.
- Ảnh thật cho chơi chữ: ảnh giấy phép tự do (Unsplash, Wikimedia), ghi tên tác giả. Unsplash có trang chặn bot: lấy URL
  CDN qua JS trang trong Chrome rồi tải, không vượt challenge.
- Vật không có hình: Flow gen trên nền trắng rồi bóc nền, không vẽ bằng code. Không bịa hình nhân vật canon chưa có thiết
  kế (mẹ Kakyoin): dùng khung thật hoặc bóng người.
- Footage anime giữ ngắn: một clip lồng tiếng Netflix ~1 phút đã dính claim.
- **Ảnh Flow luôn có ngôi sao Gemini ở góc dưới phải: gỡ trước khi dựng**, kể cả khi Ken Burns có vẻ cắt mất góc (phim DIO
  thắng ở Cairo bị chủ kênh bắt lỗi "quên xoá ngôi sao"). `python unstar.py measure <ảnh> alpha.npy` rồi
  `apply alpha.npy <ảnh> <ra>` (`collage-broll/scripts/unstar.py`; góc tối, phẳng thì đo ngay trên chính ảnh đó), lọc
  trung vị 5 px vùng sao, phóng góc lên 3 lần độ sáng để soát, rồi cắt một khung từ mp4 cuối xem lại góc đó.
- Ảnh Flow cho cảnh không có footage: ảnh 1 là khung anime thật (giữ cảnh, góc máy, bố cục), ảnh 2 là nhân vật; prompt
  "keep … exactly; only add …". Đưa ảnh so sánh cạnh khung gốc cho chủ kênh.
- Khung bị loại vì chữ in sẵn: credit OP/ED tiếng Nhật (Stone Ocean ở đầu và cuối tập), phụ đề tiếng Anh nằm ở ĐỈNH khung
  (cắt đáy không bỏ được), chữ tường thuật trên footage tổng hợp. Mở tờ khung `tools/vsheet.py <src> <tên> t0 t1 bước`
  trước khi chọn giây, và chọn lại khi storyboard còn thấy chữ.

## render.py (Short: `assets/template-short/tools/render.py`; video dài 16:9: `assets/template-long/tools/render.py`)

- `SHOTS = [(AT("cụm từ trong lời"), V(src, ss, f, rate) | I(img, cx, cy, z0, z1, bg), [T(text, y, size, at)]), ...]`.
  Shot bắt đầu theo một cụm từ được nói, nên giọng mới thì mọi điểm cắt tự dời theo.
- `render.py --board out.jpg`: storyboard khung giữa mỗi shot. `render.py out.mp4 t0 t1`: render một đoạn để thử.
- `SUBREP` đổi số chữ trong phụ đề sang số ("Tập chín" → "Tập 9").
- Shot đầu: kiểm khung 0 và cả nửa giây đầu. Clip bắt đầu ở `ss` có thể còn cảnh cũ vài khung (lỗi bìa Johnny).
- Clip ngắn hơn shot thì đặt `rate` để không đứng hình ở khung cuối.
- Bản dài: `SHOTS = [("cụm từ", [V(src, ss), I(ảnh), ...]), ...]`; shot dài hơn 4 s tự chia qua các nguồn trong danh sách,
  lỗ clip/meme tự khoét. Cụm từ phải là lần xuất hiện ĐẦU trong lời (render.py dừng khi thứ tự shot đảo: "Một DIO còn
  sống" trùng với "Với một DIO còn sống" ở trước). Nguồn nối tiếp cùng một video có thể chạy vào cảnh khác hoặc tới đúng
  meme sắp phát (Kakyoin liếm cherry lộ trước meme): soát khung giữa shot trên storyboard.

## Quy tắc hình (chủ kênh đã chê từng cái)

- Đổi hình mỗi 2-3 s với Short; không ảnh tĩnh đứng quá 5 s; Ken Burns ≤ 1,06 (mạnh hơn bị chê "phèn").
- Vòng khoanh tối đa một mỗi nhịp, chỉ trên vật lời đang chứng minh và đang thấy trong khung; nhãn nằm đúng thứ nó gọi tên;
  không nhãn giải thích câu đùa ("xàm").
- Không chữ trên hộp/nền tối ở bất cứ đâu (bìa, thẻ, phụ đề): chữ viền, telop, giấy xé.
- Font phải có glyph: Be Vietnam Pro không có chữ Hán ("TUSK = 牙" ra ô trống); telop dài thì tự thu cỡ hoặc xuống dòng.
- Jolie xuất hiện lúc đang kể thì miệng phải mấp máy (viseme theo whisper), không PNG đứng yên.

## Bìa

- Làm `thumbnail-9x16.jpg` cùng lúc với storyboard, theo đúng phong cách phim (băng tách, nền navy halftone, telop trắng
  viền đỏ, một câu hỏi lớn). Khung 0 của video = bìa (QC so hai cái).
- Bìa phải đúng nội dung câu hỏi (bìa Johnny đúng là bàn tay có cục quấn dây, không phải cảnh nắm cổ tay).
- Video đã đăng thì đổi bìa trong Studio, không đăng lại vì bìa.

## Nhạc và tiếng

- Nhạc CC BY (Kevin MacLeod incompetech) CHƯA dùng ở phim nào (`ls ~/Developer/lemo-films/*/music`), hợp bối cảnh, ghi
  `music/CREDITS.txt`. Không nhạc hãng, kể cả đuôi TBC.
- Nhạc liền: -22 dB dưới giọng, hạ thêm ~12 dB dưới meme/clip, crossfade khi đổi bài, fade 1,5 s cuối; không cắt cứng.
- Video dài: mỗi phần truyện một bài theo cảm xúc (`CUES` trong template-long `audio.py`, crossfade 2 s), nhạc tắt trước
  To Be Continued, màn hình kết có nhạc nhỏ riêng.
- Meme mỗi cái 1-1,5 s đúng nhịp chốt, lỗ đặt ở khoảng lặng cuối câu đã whisper hai phía; tiếng meme phát nguyên.
- Chỉ dùng meme MỚI của 2026 (chủ kênh, 2026-11-23: "đừng sử dụng mấy cái meme cũ như coffin nữa"). Không coffin dance và các meme cùng thế hệ. Tra meme hot bằng WebSearch (Know Your Meme "Meme of the Month 2026", TikTok Việt Nam), ghi tên + tháng + nguồn vào FACTS.md; không chứng minh được là của 2026 thì bỏ. Meme KHÔNG cần khớp chủ đề phim (chủ kênh, cùng ngày): chèn ở nhịp phản ứng của nhân vật (bị đánh, chết, bày tỏ cảm xúc) là đủ; mỗi Short 1-2 cái, ghi `[MEME: tên, nhịp]` trong kịch bản.
- Tiếng tục bị TTS chặn: lời đọc dùng chữ thay, bản trộn đè bíp 1 kHz, chữ trên hình "đ**".

## Soát trước khi đưa chủ kênh

Mở storyboard và tờ khung cuối, xem từng khung: vòng/nhãn, chính tả chữ trên hình, hình khớp lời, khung 0 có chủ thể,
không chữ tràn mép, không dữ liệu bịa. Ghi lỗi + cách sửa, sửa xong mới đưa.

## Footage từ bản đăng lại có watermark trôi (Short bức tượng không tên, 2026-11-23)

- Clip YouTube do kênh khác đăng lại (tập 10: `ZarmxVmv_5c`, `eKZpXeEjcrI`) chèn watermark mờ trôi qua lại (`@yamato_kaga`, `@meowtoo-v8g`, ngày giờ). Ở cỡ điện thoại gần như không thấy, nên soát mắt thường bỏ sót.
- Quét trước khi dùng: `ffmpeg -vf fps=2,eq=contrast=2.5:brightness=0.12` ra ảnh, rồi OCR (`uv run --with ocrmac`, lọc `@|meow|yamato|kag|v8g|\d{4}-\d`) từng khung của clip nguồn, rồi từng khung của mp4 cuối ở 4 fps. Cần 0 trúng. OCR thường chỉ bắt được khi đã tăng tương phản và đừng thu nhỏ ảnh. Sau mỗi lần dựng lại, cắt khung MỚI từ mp4 vừa render vào thư mục mới: khung cũ trong thư mục cũ cho "0 trúng" giả (Short Lucia 24/11 quét nhầm khung bản 1).
- Ảnh người khác đăng làm bằng chứng (ảnh ghép TikTok): chụp lại từ trang gốc, lời đọc chỉ nói điều ảnh cho thấy ("có người chơi chụp lại"), ghi nguồn trên hình và trong mô tả, ghi "chưa đủ hai nguồn" vào FACTS.md.
- Gặp watermark thì tìm bản khác sạch (`yt-dlp "ytsearch15:…"`, thử cả clip cảnh lồng tiếng Anh, chỉ lấy hình). Dò độ lệch giữa hai bản bằng so khớp khung (ảnh xám 32x18, tương quan chuẩn hoá, cửa sổ 10 khung ở 5 fps; tương quan ≥ 0,98 là khớp), rồi cộng độ lệch vào mọi `V(src, ss)`. Tiếng gốc cần giữ (câu hét tiếng Nhật ở cold open) vẫn lấy từ clip cũ.
- Clip AV1 phải đổi sang H.264 (`libx264 -crf 14`) trước khi `render.py` đọc.

- Chưa có cảnh anime (tập chưa chiếu) thì dùng trang manga bản màu, đừng bịa hình: MangaDex API, truyện "JoJo no Kimyou na Bouken: Part 7 - Steel Ball Run Color-ban" (id 1044287a-73df-48d0-b0b2-5327f32dd651), bản tiếng Anh của Jojo's Colored Adventure Team; lấy `/at-home/server/<chapterId>` rồi tải `data` từng trang. Mở trang thật để xác nhận vật trên hình khớp lời đọc, ghi trang vào FACTS.md và CREDITS.md. Chủ kênh duyệt hướng này ngày 2026-11-25 ("cứ quất manga"); khung 0 có thể là một trang manga (Short Spin của Gyro).

## Dựng bài xếp hạng và lựa chọn (Short bốn đứa nhóc SBR, 2026-11-26)

- Chủ kênh: "dùng kĩ thuật dựng sao cho thú vị, đây là bài so sánh và lựa chọn". Khuôn đã duyệt: đếm ngược 4-3-2-1; mỗi hạng mở bằng chữ viền "HẠNG n" + tên nhân vật (một lần) và tia chớp trắng 6 khung; dải bốn ô chân dung trên đầu khung (ô chưa tới hạng tối đen, ô tới hạng bật sáng, phình 1,3 lần rồi lắng, một vòng hồng quanh ô hiện hành, số hạng viền chữ ở góc ô); câu "Vậy đứa nào…" chuyển sang lưới 2x2 như màn chọn nhân vật, một vòng chọn nhảy qua ba thẻ rồi dừng đúng chữ "Mình chọn X", các thẻ khác tối 60%; cú sốc cuối là cắt thẳng sang hình khác hẳn với rung 14 khung tắt dần (phóng 6%).
- Mã nằm ở `assets/template-short/tools/render_ranking.py`: ô `G("intro"|"choice"|"ask")`, `I(..., shake=True)`, `T_RANK`/`T_ASK`/`T_LAND` lấy từ `AT()` nên cắt hình theo giọng. Vòng hồng tối đa một mỗi nhịp.
- Ảnh anime ngang cắt dọc mất đầu hoặc đuôi: dùng `cx` → `cx1` để lia từ đầu sang đuôi trong cùng một cảnh; cảnh có tấm áo choàng che đầu chỉ nên dài dưới 1 s.
- Chữ trên lưới thẻ đặt ở khe giữa hai hàng (y 640) thay vì đè mặt; tên nhân vật chỉ hiện ở chữ HẠNG, không đặt nhãn trên thẻ.

## Clip anime cắt từ video đăng lại (video dài, 27/11/2026)

- Cắt clip 3 s bằng `lemo-films/stand-diem-yeu-long/tools/cutclips.py` (SPEC theo khoá, cắt trên 80% chiều cao để bỏ phụ đề Anh cháy sẵn, tuple `(bắt đầu, độ dài)` cho shot ngắn),
  phóng trang manga cao hẹp bằng `tools/upscale.py` (Real-ESRGAN `realesr-animevideov3 -s 2`, ~3 s/trang) rồi `render.py` loại "band" lia cửa sổ qua trang.
  Bẫy cắt clip (phụ đề hai dòng, rò shot kề, không có khung ACT4/Love Train): ghi nhớ `feedback_anime_clip_cutting_traps`.

## Video giải thích có bảng/đồ thị thật (Staying Power là gì, 27/11/2026)

- Chủ kênh cấm tự vẽ biểu đồ, radar, vòng, đồng hồ, thẻ bằng code ("đừng vẽ gì bằng code cả"): mọi hình là ảnh thật tìm trên mạng (ảnh eyecatch anime, khung manga, ảnh JoJo Wiki qua MediaWiki API `jojowiki.com/api.php?list=search&srnamespace=6`, bảng Parameter của sách chính thức). Code chỉ được làm chữ (Bangers tiêu đề, Oswald Bold phụ đề, chữ động) và thao tác dựng (cắt, phóng vào một trục của bảng, chớp trắng ≤ 0,3 s khi đổi cảnh, rung).
- Bảng chỉ số = ảnh eyecatch của anime phóng vào đúng trục đang nói; toạ độ tâm bảng của từng ảnh nằm trong `CHART` của `stand-chi-so-long/tools/render_stat.py` (mẫu dựng, chữ dùng `tools/hud.py`). Chữ cái chỉ số đọc trực tiếp trên ảnh thật và ghi vào FACTS.md.
- Video trả lời bình luận: thẻ bình luận là ẢNH CHỤP THẬT của bình luận trên trang YouTube (Chrome: cuộn tới bình luận, `computer zoom` vùng bình luận với `save_to_disk`), giao diện tối, ghi nguồn vào `img/web/SOURCES.txt`. Không dựng lại giao diện bằng code. Mốc "x giờ trước" trong ảnh sẽ cũ dần, nói với chủ kênh.
- Chớp trắng kéo dài nhiều khung gây loá: tối đa một lần chớp ≤ 0,3 s cho mỗi chỗ đổi cảnh.
- Python dựng khung (numpy + PIL) chạy bằng `uv run -q --with numpy --with pillow python <script>`; python hệ thống không có numpy. ffmpeg cho script cần `export PATH="$HOME/Developer/lemo-films/.ffbin:$PATH"`.
