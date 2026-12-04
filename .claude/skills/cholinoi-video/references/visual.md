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

## Chữ trên hình: bỏ vàng viền đen, theo mẫu đã duyệt (chủ kênh, 28/11/2026)

- Chủ kênh chê chữ vàng viền đen và font Be Vietnam Pro Black ở video 20 Stand ("giống AI quá", "bữa đã feedback rồi"): đúng ra font đã được chọn từ 27/11 là Bangers cho tiêu đề và số hạng, Oswald Bold cho phụ đề. Khi viết `render.py` mới, đọc memory `real-images-only-bangers` và dùng `../style-refs/text-style/recommended-2026-11-28.jpg` làm mẫu, đừng chọn font theo ý mình.
- Mẫu mặc định cho video dài từ nay: phụ đề Oswald Bold trắng cỡ 42 px (khung 720p) trên thanh đen mờ (alpha ~0,65) rộng hết ngang đáy; nhãn hạng là thẻ tối bo góc viền đỏ, số bằng Bangers trắng, tên Stand bằng Oswald Bold trắng trên thẻ tối kế bên (tính bề ngang thẻ theo `textlength`, đừng để chữ tràn mép). KHÔNG chữ vàng, KHÔNG viền đen dày. Màu nhấn (nếu cần) chỉ MỘT màu đỏ cho MỘT từ.
- Cơ sở đã đo: tải 60 s đầu video mới của MrBeast ($250,000 Hunger Games) và PewDiePie (I Failed) bằng yt-dlp, xem tờ khung (`style-refs/text-style/ref-*.jpg`). Cả hai KHÔNG có phụ đề chạy trên video chính: MrBeast chỉ có bộ đếm HUD nhỏ (thẻ tối bo góc, viền đỏ, số trắng) và chữ nằm trong cảnh; PewDiePie chỉ chèn thẻ ảnh có chữ sans đậm trắng, không viền. Chữ vàng viền đen dày là kiểu của công cụ phụ đề TikTok/Shorts (các blog gọi là "MrBeast style", tên font Komika Axis chưa được xác nhận), không phải cách các kênh lớn dựng video dài.
- Tên font không đoán được từ blog: nếu chủ kênh muốn sát hơn nữa thì mở khung thật của kênh đó, đừng tin bài SEO.

## Bìa và nhịp dựng kiểu MrBeast (chủ kênh, 28/11/2026: "từ video sau thì dùng cái của nó")

Kho mẫu nằm ở `~/Developer/lemo-films/style-refs/mrbeast/` (tờ bìa 16 video MrBeast, 8 video PewDiePie, tờ khung dựng, `make_thumb.py`, `sample-thumbnail-2026-11-28.jpg`) và kho SFX CC0 ở `style-refs/sfx/` (35 tiếng, `SOURCES.txt`, `LICENSE-CC0.txt`).
- **Bìa** (đo trên 16 bìa MrBeast gần nhất): MỘT chủ thể chiếm hơn nửa khung, mặt hoặc nhân vật biểu cảm cực mạnh (hét, hoảng, cười lố), màu bão hoà, tương phản cao, nền có chiều sâu; chữ tối đa 3 từ (thường chỉ "DAY 28", "100 COPS") đặt góc trên phải hoặc dưới trái, phông đậm trắng, không bao giờ cả tiêu đề; một vật cược (xe cảnh sát, rắn, bức tượng vàng) cạnh chủ thể. Bìa Chô li: lấy khung anime thật cận mặt nhân vật đang hoảng hoặc ngố nhất, chữ ≤3 từ bằng `make_thumb.py` (Bangers trắng trên thẻ tối viền đỏ, góc trên phải), không vàng, không viền đen dày, không ảnh tờ thiết kế nhân vật, không chữ quá nửa khung. Bìa cũ `stand-ngu-chu-nhan-long/thumbnail.jpg` (tờ vẽ nhân vật + tiêu đề vàng viền đen) là mẫu SAI.
- **Nhịp dựng** (đo trên các đoạn tải về): một cú cắt cứng mỗi 3,5-4 giây, không chuyển cảnh mờ; xen cận mặt và toàn cảnh, zoom vào (punch-in) ở câu đấm; chữ chỉ là HUD nhỏ (bộ đếm, nhãn hạng) và nhãn đặt trong cảnh, không phụ đề chạy.
- **SFX**: mỗi cú cắt gắn `fast-whoosh` hoặc `swish-whoosh-large`, câu đấm gắn `bass-impact` hoặc `pop-hand`, đổi hạng gắn `notification-ding`, câu hài khựng gắn `record-scratch`, vật lộ ra gắn `camera-shutter-1-shot`; thấp hơn giọng ít nhất 12 dB và không đè lên chữ. Không dùng quá một SFX mỗi 2 giây để khỏi thành tiếng ồn.
- Chưa kiểm chứng được: chính xác file SFX mà MrBeast dùng. Âm thanh trong video của họ có bản quyền, đã trộn với nhạc, nên KHÔNG tải làm kho; kho SFX trên là bản CC0 tương đương, chọn theo loại tiếng đo được ở các đoạn tham chiếu.

## Bài học video "21 Stand phá luật Stand" (29/11/2026)

- Hình ảnh thật từ JoJo Wiki chọn thủ công: `build/cand.json` + `build/ban.json` (chỉ số bị cấm) qua `build/mkban.py` ra `img/approved.json`; `render.py` chỉ rút ảnh từ danh sách đã duyệt. Ảnh quảng cáo game và ảnh không phải Stand bị loại ở bước này, không phải ở lúc xem video.
- Tấm "luật" của nhóm lấy hình từ nhóm Stand ngay sau nó (pool của mục kế), không rút ngẫu nhiên: bản đầu hiện ảnh Gyro không liên quan.
- Ảnh độ phân giải cao lặp lại thì crop chặt hơn mỗi lần lặp (`ex = 1 + 0,38·min(lap,2)`) để cú cắt cứng vẫn đổi khung.
- Khung 0 của video phải trùng bìa: `cover_card` trong `render.py` vẽ lại đúng thẻ của `style-refs/mrbeast/make_thumb.py` (Bangers 140, khung đỏ viền 8, góc trên phải) và ảnh nền giữ tâm cắt 0,5; `qc_video.py` đo lệch 3,5 (ngưỡng 10). Làm bìa từ ảnh đầu tiên của nhóm hook rồi mới sắp thứ tự ảnh.

## Dựng kiểu phim cho video dài (phim "Mười phút hiểu phần 7", 30/11/2026)

Chủ kênh chê bản đầu ("ủa rồi tưởng edit kiểu mới", "đừng làm giống slide nữa, góc quay các thứ, tham khảo cách dựng lemo-opuscar"): bản đó chép lại render.py cũ (thanh đen phụ đề, khung đỏ đen) và gắn SFX "bụp bụp" mỗi cú cắt. Mẫu đã duyệt và đăng nằm ở `lemo-films/phan-7-10-phut/tools/`; bộ mẫu `assets/template-long/tools/` có `panels.py`, `cine.py`, `abbrev.py`.
- Kết luận nghiên cứu 29/11 (kênh Nhật, MrBeast, Gigguk) phải được ÁP vào bộ dựng trước khi render: không thanh đen phụ đề, không khung đỏ đen ở bìa/tiêu đề; phụ đề trắng Oswald viền đôi, telop Bangers đập vào kèm rung và đếm số, bìa ba ô nhân vật. Soát `render.py` có còn kiểu cũ không trước khi chạy.
- Máy quay ảo trên trang manga thật (`panels.py` tách ô bằng XY-cut, `cine.py` quay đẩy vào, kéo ra, lia, nghiêng, xoay nhẹ): chỉ giữ ô có tỉ lệ 0,55-3,6 và rộng ≥ nửa trang, không thì quay cả trang. Ô nhỏ thả trên nền mờ của chính nó bị chê (tờ khung 1 và 10); lọc ô, không thả nổi.
- Chuyển cảnh theo ngữ pháp lemo-opuscar: câu mới vào bằng đập (slam) hoặc quét chéo, loé ở nhịp mạnh, giật ngang (whip), chia đôi màn hình thỉnh thoảng, chùm cắt nhanh 0,5/0,35/0,25 s trước câu then chốt. `plan.py` gán `s["tr"]`, `render.py` vẽ và `audio.py` đặt tiếng từ cùng nguồn đó. SFX chỉ đặt ở chỗ chuyển và nhịp mạnh, cách nhau ≥1,4 s, không đặt mỗi cú cắt.
- Màu phim và hạt (`cine.grade`): hạt σ 3,0 với crf 21 ra 855 MB cho 10:39 (σ nặng hơn với crf 18 ra 3,1 GB).
- Nhạc theo cảm xúc từng nhịp kể (vui, âm mưu, đua, căng, hành động, buồn khi nhân vật mất, quyết tâm, tối khi lật kèo, hài khi cú chốt, ấm ở kết): `PARTS` trong `audio.py` theo chỉ số câu, soát lại mỗi khi kịch bản đổi số câu (30/11 mở đầu thêm 2 câu làm lệch cả bảng). Không nghe được thì đo độ sáng phổ, nhịp, độ to bằng numpy để kiểm tên bài. Ghi nguồn vào `CREDITS.md` của phim.
- Chưa làm (nói thẳng với chủ kênh): đồng bộ cú cắt theo nhịp nhạc, vòng khoanh telestrator, nhân vật cắt rời, đồ hoạ kiểu Gigguk.

## Short glitch kiểu Bilibili (`lemo-films/gyro-glitch-short`, `johnny-glitch-short`, 30/11/2026)

- Dựng bằng numpy/OpenCV, không dựng trên engine lemo: `tools/render.py` (SHOTS, TRANS, STYLED, `--board`, `--sheet`), chạy qua `tools/py.sh` (`uv run --with opencv-python-headless --with numpy --with pillow`). Mốc cú cắt đo từ video gốc: whip/zoom/flash ở 1,84; 4,24; 6,54; 9,01; 11,34; melt + duotone xanh đảo 16,08-17,5; nhịp đen 10,14-11,34.
- Chủ kênh: không chữ nào trên hình và bìa; hình cận mặt ngầu từ MANGA (không dùng khung anime làm hậu cảnh); chuyển động tóc và thân để Flow làm động từ trang manga chủ kênh đưa (Omni 1.2, ảnh đầu = ảnh cuối, prompt khoá thân người), loại bản nhân đôi tay hay người.
- Đổi chữ trong nhạc gốc ("The World" thành "Tusk"): tách stem bằng demucs, thay `no_vocals` bằng crossfade, chèn tiếng hô của nhân vật (khớp RMS), chỉ hai lần hô, whisper kiểm; Rem không nghe được nên khớp theo tai chủ kênh.

## Bài học Short what-if B.I.G vs Made in Heaven (1/12/2026)

- Footage từ video tổng hợp có phụ đề Anh in sẵn ở đáy: `crop_b=.2` (0,14 vẫn sót dòng dưới). Điểm vào `ss` của shot phải nằm 0,3-1 s SAU chỗ đổi cảnh, nếu không khung đầu lộ cảnh trước; `render.py --ends out.jpg` (khung đầu + khung cuối mỗi shot) bắt lỗi này, `--board` chỉ cho khung giữa nên bỏ sót.
- Telop dùng chữ có dấu thì font Be Vietnam Pro Black đủ; ký tự "∞" không có trong font (mất âm thầm), viết "VÔ HẠN".
- Hình khớp lời ở mức "gần nghĩa" khi nguồn là video tổng hợp (Made in Heaven không có clip riêng từng chiêu): ghi vào `UPLOADED.txt` và báo chủ kênh.

## Bài học video review truyện fan "JoJo Go Legend" (2/12/2026, 16:06, đã đăng)

- Video dài dựng từ trang manga của người khác: bản đầu dùng máy quay ảo (lia, xoay, whip) bị chê "lia lia camera chóng mặt". Bản đã đăng theo kiểu "Nhớ sai #2" (soi bằng Chrome trên video D1YSVTPcF4k): nền kem #FBFAF7, 1-3 ô nghiêng viền mực 4-6 px trên mỗi trang, dải dưới có avatar Chô li trong vòng mực, phụ đề chữ viết tay Patrick Hand, dòng "Cảnh trích: …, dùng để bình luận" góc phải, telop Bangers đỏ viền trắng. Mỗi cú cắt chỉ thêm một ô vào trang, ô mới đẩy vào 3% và có nét mực quét 4 khung, không lia, không xoay, không chuyển cảnh trừ một nhịp flash nhẹ. Bộ dựng: `lemo-films/go-legend-review/tools/cine.py` + `plan.py` + `render.py`, ngữ pháp theo `lemo-opuscar/styles/manga-panels/STYLE.md`.
- Chủ kênh dặn "ngày xưa đã từng làm rồi, không có lưu à": trước khi dựng kiểu mới, tìm phim cũ cùng kiểu trong `lemo-films/` và video đã đăng rồi mới thiết kế lại.
- Tải font (Patrick Hand) là tải file: hỏi chủ kênh trước (đã được "tải đi"). Trang có thẻ ngân hàng (ch01 p24) và cảnh tự hại (ch19 p10-12) không chiếu; cắt ô bằng `tools/crops.json`.

## Bài học video what-if dịch lại "Nếu đội phần 3 chạy Steel Ball Run" (3-4/12/2026, 11:18, đã đăng)

- Bộ dựng `lemo-films/doi-phan-3-sbr-dich/tools/` (`plan.py` dòng thời gian chung, `audio.py`, `render.py`, `mux.sh`, `final_sheet.py`): cold open montage cắt theo phách với J-cut 1,5 s, bốn thẻ chương có whoosh, riser và tim đập (Mixkit, CC0-tương-đương, ghi ở `CREDITS.md`), đúng 0,5 s im lặng TOÀN BỘ trước câu lộ, L-cut nhạc qua mũi tên TBC và thẻ kết, 8 trang manga parallax 2.5D (Depth Anything V2 + DepthFlow, AGPL ghi credit), một vòng sáng `SPOTS` trong `layout.py` (hạ nền 50%, lên xuống 0,25 s).
- Nhạc ngắn hơn đoạn cần phủ: nối bằng `np.concatenate` gây rơi tiếng (bài Nonstop 191 s có đuôi lặng 4 s). `audio.py` dùng `tile_music` (cắt đuôi dưới -45 dB so với đỉnh, crossfade đều công suất 3 s); soát lại bằng silencedetect chỉ còn khoảng lặng cố ý.
- Sau MỖI lần mux phải chạy lại `final_sheet.py`, nếu không `qc_video.py` báo FAIL "contact sheet cut from THIS mp4". Khoảng đen 0,5 s chủ ý thì QC chạy `--content --visual-ok --allow-black`.
- So hai bản render để khỏi xem lại cả 13 tờ khung: ffmpeg `psnr=stats_file` giữa hai mp4, khung nào PSNR dưới vô cực là khung đã đổi (lần này đúng 246 khung của bốn thẻ chương). Render 1080p30 cho 11 phút mất khoảng 35 phút; chép mp4 cũ sang `-vN-tên.mp4` trước khi mux ghi đè.
- Lỗi đã gặp: hiệu ứng sóng xanh `wavy_b` che khung 9:53-10:07 (bỏ khỏi `FXAT`); nền thẻ chương lấy đuôi câu trước (dùng `hole["after"] + 1`); nhãn "CHƯƠNG 2" đụng dấu ngã của chữ "LẪN" (nhãn y 335); danh sách clip `CHAR` của Avdol, Polnareff, cả đội lẫn mặt nhân vật khác (soát từng clip bằng tờ khung).
- Video dựng lại ý tưởng từ kênh khác: chỉ dịch và kể lại bằng giọng mình, ghi tên và link video nguồn trong mô tả, không viết "đã xin phép". Footage là anime chính thức nên đăng công khai ngay, rồi xem tab bản quyền.
