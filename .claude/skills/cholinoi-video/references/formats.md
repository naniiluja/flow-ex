# Các loại video của kênh

Số liệu kênh (Analytics 10-11/2026): người xem ở lại khoảng 35-50 s bất kể độ dài; Short 1:06 giữ 66-80% ở giây 16-19,
Short 2:22 rơi còn ~47%. Chỗ mất người nhiều nhất là giây 6-19, nên hook phải mở khoảng trống tò mò ngay. 8-10 s cuối
(cảm ơn + câu hỏi bình luận) mất 20-30 điểm: câu hỏi bình luận để ở mô tả, kết ngay sau cú chốt. Ngoại lệ chủ kênh yêu cầu 2026-11-26 ("câu hỏi ở cuối video, xong mới chào"): một câu hỏi người xem ngắn (≤ 8 âm tiết, ví dụ "Còn bạn chọn đứa nhóc nào?") đặt ngay trước câu chào, hình bật lại thẻ lựa chọn kèm chữ viền; mô tả vẫn giữ câu hỏi bình luận.

## Short nội dung (loại chính)

- Phim mẫu: `johnny-arm-short` (Cục quấn dây trên tay Johnny, 89 s), `scary-monsters-short` (giọng Vy, khen "chất lượng
  tốt hơn vbee nhiều"), `sbr-stand-short`, `avdol-twice-short`, `valentine-fat-short`.
- Khung: hook nghịch lý/câu hỏi (≤ 3 s) → cảnh canon sống động có chi tiết hài cụ thể → luận điểm, bằng chứng, nhánh
  cảm hứng của Araki → hỏi lại câu hook → payoff → "Chô li nói, và Chô li chào các bạn."
- Độ dài theo chuyện, đích ~1:00-1:20, QC `--content` cho phép tới 90 s. Đừng bỏ phần dựng hay phần giải thích để kịp giây:
  chủ kênh nói "short bình thường phải làm đủ nội dung chứ cắt đi sao ngta hiểu".
- Tối đa 6 tên riêng (listen_check), lời đọc ~220-250 chữ cho ~80 s.
- Layout mẫu 1080x1920: băng hình 0-1460 (ảnh tĩnh Ken Burns ≤ 1,06, clip anime cắt phụ đề in sẵn), băng navy dưới có
  phụ đề theo chữ story.md, telop chữ trắng viền màu, không hộp.

## Meme Short (tiếng gốc, không giọng)

- Phim mẫu: `diego-dio-voice-meme` (17 s, giọng gốc rồi giọng Koyasu cùng lời, nhảy tới câu chốt), `valentine-beer-meme`,
  Humanity series (Joseph/DIO).
- Ngắn hết mức câu đùa cho phép: 10-30 s. Bản 58 s của meme DIO bị claim bản quyền rồi bị xoá; bản làm lại 17 s.
- Layout: nền đen, avatar Jolie + "youtube.com/@cholinoi" trên cùng, dòng caption có emoji (PNG dựng bằng PIL vì libass
  không vẽ emoji màu), trọn khung clip, phụ đề tiếng Việt vàng.
- Clip/meme giữ nguyên tiếng gốc, không nén, không cắt sớm, không zoom quá. Chỗ cắt chọn ở khoảng lặng đo được
  (RMS mỗi 50 ms < -40 dB), rồi whisper đoạn cuối kiểm không cụt chữ.
- Không ghi nguồn Bilibili cho meme DIO (chủ kênh dặn). QC: `--short --no-narration --visual-ok`.

## Caption meme tiếng Anh (Josie, @josiesbizarre)

- Một dòng slang Gen Z tiếng Anh trên clip anime gốc, 8-17 s, giữ trọn khung 16:9 (không zoom/crop), avatar mờ + link.
- Câu chữ phải đúng cảnh (chủ kênh bắt "ổng có uống đâu"). Kênh Mỹ, không giả danh người Mỹ. Token và script đăng riêng
  (ghi nhớ project_josie_en_channel). Bản lồng tiếng Anh của Short Việt: `josie-channel/diego-en/tools/` (Kokoro).

## Short dẫn vào video dài

- Cắt từ chính giọng của video dài (mẫu `xe-lu-short`, `nho-sai-2-short`, Caption News 9:16), ≤ 59 s, video liên quan =
  video dài, mô tả có dòng "Xem thêm video dài".

## Short trả lời bình luận

- Thẻ bình luận kiểu YouTube ở đầu, một chiêu trong thế giới truyện có tiếng gốc, gửi bản xem trước, sau khi đăng thì trả
  lời bình luận đó kèm link (giọng trả lời như chủ kênh: chữ thường, ngắn, "tớ", emoji, nháp đưa duyệt trước).
- Giọng đọc (Vbee, Vy) hay nuốt dòng một chữ: viết thành câu đủ.

## Short review tập mới (mẫu `gyro-ferdinand-reaction`, 2026-11-27, 58 s, đăng `dHQAqVmpzaw`)

- Chủ kênh đưa link reel người khác bàn về tập mới thì làm "Chô li review tập N" bằng giọng của mình (chấm điểm, nổi da gà, khoái chỗ nào), KHÔNG làm "đi xem người ta xem" (chủ kênh: "đừng có đi xem người ta xem"). Reel chỉ là nguồn dữ kiện và hình.
- Hình chỉ lấy phần anime ở nửa trên khung reel (bỏ mặt người phản ứng, bỏ tiếng của họ), toàn cảnh anime, không trang manga ("phải cho chuẩn cảnh anime chứ đừng cho truyện"); cảnh nhân vật chỉ lướt qua (Hot Pants) lấy từ cảnh anime của tập và thẻ nhân vật trong reel khác. Cameo giới thiệu theo giọng vui, không tiếc nuối.
- Chủ kênh không muốn ghi nguồn reel trong video và mô tả (2026-11-27); bỏ dòng nguồn khỏi `render.py` và `seo.md`, FACTS.md vẫn ghi reel nào cung cấp dữ kiện nào.
- Footage bên thứ ba: `licensedContent` của `videos.list` là chỗ xem nhanh có claim chưa; vẫn vào Studio xem lại sau vài giờ.

## Video dài

- 7-20 phút, thuộc chuỗi có tên (tiêu đề kết "| Nhớ sai #N"), playlist đúng chủ đề, phụ đề vi.
- Trước khi làm: tải 3-5 video dài cùng định dạng đang hot (yt-dlp ytsearch), phân tích cấu trúc rồi bắt chước.
- Không là slideshow ảnh tĩnh (Visual Investigation bị chê slop): footage màu, dựng nhanh, clip tiếng gốc 2-5 s, meme
  kín đáo ≤ 1 mỗi 60-90 s, không OST/Roundabout (Roundabout dính Content ID WMG).
- Phong cách đã chọn: Manga Panel (Nhớ sai #2 v6), Aura Edit (Weather, "rất ưng ý"), Broadcast News; dựng theo đoạn và
  render song song đúng cách ở `.claude/rules/lemo-long-video.md`. Bộ dựng 16:9 đơn giản (footage toàn khung + phụ đề viền)
  là `new_film.sh <tên> long`, quy trình bên dưới.

### Đoạn kết bắt buộc (chủ kênh chê cả ba khi thiếu, phim DIO thắng ở Cairo 2026-11-15)

1. Câu chốt, rồi "Chô li nói, và Chô li chào các bạn." (nếu kịch bản có).
2. **To Be Continued bằng mũi tên GỐC của anime**: khung cuối đứng hình, ngả vàng trong 0,5 s, mũi tên tách từ phông xanh
   `tools/tbc_greenscreen.mp4` (mũi tên vào ở giây 2,97 của file đó) trượt vào góc dưới trái. Mũi tên vẽ bằng code bị chê
   "không phải mũi tên gốc của phim, mà bạn tự chế ra". Tiếng đi kèm là tiếng tự tổng hợp, không dùng Roundabout.
   Khung đứng hình phải sạch: không credit, không phụ đề in sẵn, vì nó nằm trên màn hình 4,5 s.
3. **Màn hình kết 15 s** (YouTube cần 5-20 s): nền là khung cuối làm mờ và tối, ô video đề xuất bên trái, vòng tròn
   đăng ký bên phải, chữ viền "XEM TIẾP", "ĐĂNG KÝ KÊNH", chỉ có nhạc nhỏ, không lời. Lúc đăng gắn phần tử màn hình kết
   vào đúng hai ô này trong Studio.

### Quy trình bộ dựng `long` (đã chạy trọn một lần, phim `dio-thang-long`)

```bash
F=~/Developer/lemo-films/<film>; cd $F
# 1. giọng: Vy v1 Higgs (references/voice.md); sửa câu: zsh ~/Developer/voices/tools/vy_higgs.sh story-vy.txt voice/voice.wav <i,j>
VOICE_IN=voice/voice.wav VOICE_TEXT=story-vy.txt uv run -q --with numpy python tools/timing_vbee.py 0.55 1.04
uv run -q --with numpy python tools/pauses.py            # dòng SKIP: find_cut.py rồi chèn 0,2 s đúng chỗ whisper xác nhận
python3 ~/Developer/lemo-films/style-refs/check_pauses.py build/words.json build/voice.wav   # FLAGS 0
cp build/voice.wav build/voice_paused.wav; cp build/words.json build/words_paused.json      # holes.py ghi đè tại chỗ
# 2. clip/meme: điền INS trong holes.py theo đúng thứ tự dấu [CLIP]/[MEME] trong story.md
uv run -q --with numpy python tools/holes.py
# 3. nhạc: CUES trong audio.py, mỗi phần truyện một bài CC BY chưa dùng
uv run -q --with numpy python tools/audio.py
# 4. hình: SHOTS trong render.py; soát storyboard và đoạn kết trước khi render cả phim
uv run -q --with numpy --with pillow python tools/render.py --board     # build/board/board_N.jpg + thumbnail-16x9.jpg
uv run -q --with numpy --with pillow python tools/render.py --tail      # build/board/tail.jpg: TBC + màn hình kết
uv run -q --with numpy --with pillow python tools/render.py && sh tools/mux.sh   # ~3 phút cho 6 phút phim
```

Sửa lại giọng sau khi đã mở lỗ: chép `voice_paused.wav`/`words_paused.json` về rồi chạy lại từ holes.py (holes.py chạy
hai lần trên cùng file sẽ mở lỗ đôi). QC video dài: `qc_video.py <mp4> --content --visual-ok` (không `--short`), bìa đặt
tên `thumbnail.jpg` để QC so khung 0.

- Khán giả video dài kênh phần lớn xem trên TV (28/11/2026: điện thoại 51%, máy tính 27%, TV 19% lượt xem nhưng 37% thời gian xem), TV không bấm được nút đăng ký trên hình. Video dài thêm một câu nói "Thấy hay thì bấm đăng ký để xem phần sau nhé." ngay trước câu chào cuối; nó nằm trong lời đọc, không phải một dữ kiện cần kiểm.
