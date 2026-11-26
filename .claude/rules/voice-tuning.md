# Chỉnh giọng đọc (Vbee) và nhấn nhá

Mọi thông số dưới đây người dùng đã chọn bằng tai qua mẫu A/B ngắn (2026-10-17/18). Rem không nghe được: số đo
`silencedetect` không chứng minh giọng tự nhiên, chỉ tai người dùng chứng minh.

## Giọng và thông số

- Giọng: `s_hochiminh_female_vyquangcao_advertise_vc` (ưa thích); `n_hn_male_ngankechuyen_ytstable_vc` (nam, kể chuyện, "ổn"). `n_yenbai_female_giang20260720203822824_book_vc` bị chê hai lần, không dùng lại trừ khi được yêu cầu, và khi người dùng nêu mã giọng thì đưa MỘT mẫu ngắn (~30 giây, một lệnh `afplay`) trước khi gen cả video.
- `tts`: `speed` 0,95; `clientPause` phẩy 0,2, `majorBreak` 0,3, chấm 0,4, ngắt đoạn 1,4 (giây). `speed` 0,85 (mặc định preset) nghe uể oải và giả. Dấu chấm và phẩy để ngắn, nếu không nghe "ngắt vụn".
- Ngắt đoạn 1,4s là khe "dừng kịch tính": chỉ đặt trước chi tiết lộ ra và trước lời thoại sau dấu hai chấm (người dùng khen nhịp dừng trước "Phạm Văn Út!").
- Vbee không có tham số cao độ: `emphasisIntensity` trả 400 trên mọi giọng đã thử, tài liệu không nêu SSML, đừng chèn thẻ hay chữ in hoa.
- Khoảng nghỉ đo thật: chấm 0,45-0,54s; phẩy 0,22-0,29s; "…" khoảng 0,22s; hai chấm KHÔNG ỔN ĐỊNH (0 đến 0,26s); câu ≤4 từ sau dấu chấm có thể bị nuốt nghỉ. Cần chắc có nghỉ thì dùng chấm, phẩy hoặc ngắt đoạn.
- Lời thoại sau dấu hai chấm đặt trong ngoặc kép “…” (narrate-expressive tách khối); không đặt từ đệm ngay trước dấu hai chấm.
- Sau narrate-expressive luôn chạy `collage-broll/scripts/prosody/pauses.py` (cần `WHISPER_DIR`): mỗi cuối câu ≥0,45s, chọn khoảng lặng DÀI nhất trong ±0,5s quanh mốc whisper; chỗ không có khoảng lặng thật chỉ cắt khi whisper nghe nửa trước tận cùng đúng chữ cuối câu và nửa sau mở đầu đúng chữ kế (so sau khi bỏ dấu, lệch ≤1 ký tự), không thì in `SKIP`.
- Mỗi dòng `SKIP` phải xử lý tay: cắt thử các điểm quanh ranh giới, whisper hai nửa, áp điểm đúng bằng `prosody/insert_pause.py <t:dur>`. Sau mọi lần chèn, whisper nghe hai phía của từng khoảng chèn (không chèn giữa một từ).
- Lời hô một chữ trong ngoặc kép (“Đánh!”): `prosody/shout.py` rút khoảng trước về 0,7s và chèn 0,6s sau; điểm tách chọn bằng whisper như trên vì Vbee nối âm cuối chữ hô sang chữ kế.
- Đọc danh sách đáp án (A/B/C): nghỉ ~0,3 s sau chữ cái, ~0,6 s sau trọn một đáp án rồi mới sang đáp án kế (người dùng chê
  "đọc hơi liền nhau", Short dừng thời gian 2026-11-03); soát khe nghỉ bằng silencedetect trước khi dựng.
- Câu đếm ngắn ("còn ba giây"): gọi Vbee từng câu riêng qua narrate-expressive rồi chồng tiếng tích tắc 0,45 làm bản đếm bị
  "méo". Lấy từ một lần gọi dài hơn (raw.wav), tích tắc thấp hơn giọng ≥15 dB và không đè lên chữ, soát true-peak.
- Vbee trả 400 "hate speech" cho chữ tục ("đéo"): lời đọc dùng chữ thay ("quái"), bản trộn đè tiếng bíp 1 kHz, chữ
  trên hình ghi "đ**". Tên nước ngoài khó đọc: đưa mẫu A/B vài cách phiên âm ("Stand" chọn "Xờ ten", "Xtan" đọc thành "tan").
- **Higgs (Vy v1) không cần phiên âm** (chủ kênh, 2026-11-15): viết tên tiếng Anh nguyên gốc trong `story-vy.txt`; bản phiên âm
  "sờ tiu bo răn" làm Higgs ngắt giữa "bo" và "răn". Quy tắc phiên âm dưới đây chỉ cho Vbee/VieNeu.
- Phiên âm tiếng Anh cho Vbee (người dùng chọn mẫu A/B 2026-10-29, `~/Developer/lemo-films/voice-test/phien-am-ab-2026-10-29.mp3`):
  đọc theo âm tiếng Anh thật, viết chữ THƯỜNG, mỗi âm tiết cách nhau một dấu cách, không gạch nối, không viết hoa
  ("sờ tiu bo răn" cho Steel Ball Run; "Xờ tiu Bôn Răn" đọc thành tên riêng tách rời, gạch nối thêm khoảng nghỉ ~0,23 s).
  Quy tắc Việt hoá (Ngo et al., chuyển tự Anh-Việt): cụm phụ âm đầu chèn "ờ" sau phụ âm thứ nhất ("st" → "sờ t"); phụ
  âm cuối tiếng Việt không có thì bỏ hoặc tách thành âm tiết "-ơ" ("Manchester" → "man chét sờ tơ"); "l" cuối sau
  nguyên âm dài thành "u" hoặc bỏ ("steel" → "tiu", "ball" → "bo"); âm nhấn mang thanh sắc hoặc ngang, âm lướt cuối là "ơ".
  Âm /w/ giữ chữ "w" (Speedwagon là ngoại lệ: "sờ pít goa gần", Vbee đọc "wa" sai; tên có "wa" thì thử A/B trước; "we đờ", "wi li ầm"), không đổi thành "oa", "oe", "uy" (người dùng, 2026-11-07).
  Tra IPA từ điển Anh trước khi viết, không đọc theo mặt chữ. Bảng tên đã duyệt: `~/Developer/lemo-films/style-refs/phien-am.md`.
- whisper không phân xử được tên phiên âm tự đặt hay cặp gần âm ("Xen men"/"Xao men" đều ra "Samen", "đàn ong" ra
  "đàn ông"): ghi lại mốc giây và nhờ người dùng nghe, không kết luận bằng whisper hay formant.
- Vbee có chỗ tự khựng giữa hai chữ (đã gặp: "khâu miệng | mẹ"), không do bước nhấn Praat. Phát hiện: whisper đoạn đó in dấu phẩy giữa hai chữ ("miệng, mẹ"). Sửa bằng đổi cách nói ("khâu miệng của mẹ"), thử vài cách qua Vbee và whisper, chỉ giữ cách không còn dấu phẩy, rồi cho người dùng nghe.
- Sửa lời một câu sau khi đã đo mốc: chỉ cho Vbee đọc lại ĐOẠN chứa câu đó, cắt sạch im lặng hai đầu, thay vào giữa hai
  khoảng nghỉ đoạn, whisper hai mối nối, rồi dời mọi mốc phía sau đúng độ dài chênh lệch.
- Nhấn cảm xúc bằng Praat sau Vbee (`emphasis.py --cues`, nới cao độ, đổi nhịp từng câu): người dùng nghe mẫu A/B và chê
  "quá tay, nghe giả", bản giảm một nửa cũng không chọn. Mặc định không dùng; muốn cảm xúc thật thì giọng người thu.

## Truyện dài: MỘT file audio

- Gen audio từng cảnh nghe "câu bị ngắt, không liền mạch": 1,01s im lặng ở cả 79 chỗ nối của truyện 80 cảnh (9% video). Một lần gọi Vbee cho cả truyện (15.428 ký tự, trần 100.000) hết khoảng lặng từ 1s trở lên.
- `collage-broll/scripts/narrate-expressive.mjs` làm trọn: truyện chia đoạn, khối riêng trước lời thoại sau dấu hai chấm, một lần gọi Vbee, dọn mối nối, whisper theo đoạn, nhấn cao độ, ghi `timeline.json`; ghép bằng `assemble-video.mjs --timeline`. `narrate-whole.mjs` là bản không xử lý cao độ.
- Mối nối đoạn của Vbee có nhiễu nhỏ (-29 đến -39 dB) rồi giọng bật lên đột ngột, nghe "giật cục nhẹ như nhiễu": `prosody/declick.py` xoá nhiễu và làm mờ 15 ms hai đầu.
- whisper gán thời gian sai quanh khoảng im lặng dài (từng gán 1,1s im lặng cho một từ), nên chạy theo từng đoạn rồi cộng offset.
- Không có file truyện gốc thì `prosody/paragraphs.py` khôi phục chỗ ngắt đoạn từ khoảng nghỉ của audio cũ (≤0,46s ngắt câu, ≥0,68s ngắt đoạn; khôi phục 45/45).

- Đổi lời mà giữ ảnh đã duyệt (đỡ gen lại ảnh): sao lưu project, đặt mọi cảnh về `generating_audio`, xoá `audioFile`, `audioDurationMs`, `audioRequestId`, `audioRequestSubmittedAt`, `captionsFile`, `runStatus: "idle"`, bỏ `runId` và `outputFile`, rồi `POST /api/projects/:id/render` (ghi `project.json` khi lượt render không chạy).

## Nhấn cao độ (`prosody/emphasis.py`, Praat PSOLA qua Parselmouth)

Chỉ chỉnh nhịp nghỉ thì giọng "ngang ngang". Nguyên tắc rút từ nghiên cứu ngữ âm:
- Ngôn ngữ có thanh điệu nhấn bằng MỞ RỘNG biên độ cao độ quanh từ, giữ hình dạng thanh, không cộng một "cục nhô" lên đường thanh (cách đó bẻ dấu). Không đổi cao độ bằng `asetrate`: đổi luôn âm sắc, nghe "chỉ to giọng lên".
- Nén biên độ 3 từ sau từ nhấn; kéo dài từ nhấn 15% (độ dài là dấu hiệu tin cậy nhất); mỗi câu trôi từ +4% xuống -7%; đầu đoạn reset cao thêm 6%.
- Từ nhấn chọn tự động: lời đáp ngắn trong ngoặc kép hoặc từ có "!" nâng (x1,4); câu chốt dưới 7 từ hạ từ cuối; từ sau "rất, chính, chỉ, vẫn, đúng" nâng nhẹ (quy tắc này chọn nhầm 2/7 ở mẫu thử).
- Thư viện Python chỉ chạy qua `uv run --with`; Praat PSOLA thay WORLD vì giữ âm sắc và kéo dài được từng từ. Kết quả truyện ma: 975s audio, 59 chỗ ngắt dài, 546 mối nối dọn, 81 từ nhấn, dài thêm 5s.
- Tìm hiểu thêm thì tra kỹ thuật kể chuyện của con người, rộng hơn một ngôn ngữ hay hãng, và repo GitHub nhiều sao (`gh search repos <từ khoá ngắn> --sort stars`).

## Giọng chính: Vy v1 trên Higgs TTS 3 (người dùng chốt 2026-11-15)

- **Cách đọc mặc định từ 2026-11-17 là "giọng eleven"** (chủ kênh: "cho thành voice chính kể từ nay"): mỗi câu trong
  `story-vy.txt` mở bằng `<|prosody:speed_fast|>`, không thẻ cảm xúc, gen bằng `vy_higgs.sh`, rồi ghép lại bằng
  `domino-reset-meme/tools/mkx.py <takes> story-vy.txt out 4.1` (khoảng nghỉ 0,3/0,45/0,6 s, tempo về 4,1 chữ/giây, tối đa 1,3).
  Mức 3,6 bị chủ kênh chê "nhịp độ hơi chậm" (Short bức tượng không tên, 2026-11-23); bản 4,1 ra thực tế 4,3 chữ/giây và được duyệt.

- Gen bằng `zsh ~/Developer/voices/tools/vy_higgs.sh story-vy.txt voice/voice.wav [i,j]` (tham số thứ ba chỉ gen lại
  các câu đó). Mô hình `~/Developer/voices/vy_higgs/v1/merged`, khoá `chflags uchg`: Higgs gốc cộng QLoRA dạy trên 64
  phút giọng ElevenLabs "Jolie Vy", trên laptop RTX 3050 Ti 4 GB. Mỗi câu kèm đoạn mẫu ElevenLabs 20 giây
  (`vy_higgs/ref/ref.wav`). Lấy mẫu temperature 0,8, top_p 0,8, top_k 30 (mặc định của sglang; mặc định 1,0 của
  mlx-audio đọc kém hơn).
- Nghe mù: v1 ngang bản Higgs chưa dạy với cùng đoạn mẫu. Bench cũng ngang (CER 0,047 so với 0,041). Người dùng vẫn giữ
  v1. Không dạy thêm bằng dữ liệu tổng hợp; chỉ dạy lại khi có bản thu thật có cảm xúc.
- Tốc độ ngang Vbee, khoảng 4 chữ/giây; 3,4 chữ/giây bị chê "chậm và diễn đạt quá" (2026-11-15): tempo cao hơn khi căn
  mốc, khoảng nghỉ ngắn, `HIGGS_TEMP=0.6`.
- Thẻ đặt đầu câu (`<|sfx:sigh|>Haah...`, `<|style:whispering|>`, `<|emotion:*|>`); thẻ sfx phải dính tiếng tượng
  thanh. Thẻ làm lệch âm sắc, chỉ dùng ở câu then chốt. Higgs chiếm khoảng 10 GB RAM của Mac 16 GB: chạy một việc MLX
  một lúc. Lúc trưa 15/11, chạy Higgs cùng whisper làm Mac tắt máy.
- Hook giọng (`lemo-films/style-refs/stage_hooks.py voice`) chặn `vy_higgs.sh … voice/` y như Vbee khi GATE.md chưa
  13/13 hoặc cũ hơn kịch bản.

## Giọng Vy VieNeu LoRA (dự phòng, người dùng chốt 2026-11-10, thay bằng Higgs v1 ngày 2026-11-15)

- Hạn mức Vbee API cả năm đã hết (2026-11-10). Giọng Vy là giọng của chính người dùng, nên được clone. Mô hình hiện dùng là `~/Developer/voices/vy/v8/merged` (dạy lại 2026-11-13 sau khi v6b bị xoá), `VY_SOUTH=1`, temperature 0,45. Mọi giọng (model, dữ liệu dạy, mp3 Vbee gốc) nằm ở `~/Developer/voices`, khoá `chflags uchg` và có bản sao ở laptop `D:\VoiceBackup`; không đặt giọng trong lemo-films (người dùng, 2026-11-13: "lưu các giọng ở vị trí riêng biệt, tránh xoá nhầm"). Cách mở khoá ở `~/Developer/voices/README.md`.
- Gen bằng `VY_SOUTH=1 VY_TEMP=0.45 ~/Developer/voices/tools/vy_voice.sh story.txt out.wav`. Script gen từng câu, cho whisper nghe lại, câu nào sai chữ thì gen lại (tối đa 4 lần). Khoảng nghỉ theo nhịp Jian: 0,25 s sau dấu chấm, 0,3 s sau "?" và "!", 0,6 s giữa hai đoạn. Đo trên Short của Jian: Jian nghỉ 0,25 s ở dấu chấm, Vy trên Vbee nghỉ 0,45 s, nên Vy nghe "khựng".
- Chỉ nhấn bằng độ to: +3 dB ở chữ đầu câu và ở chữ đánh dấu `*chữ*` trong kịch bản. Hai cách đã thử và bị bỏ: nắn cao độ (Praat) và kéo dài chữ, cả hai nghe "méo". Ở giọng Bắc, mỗi thanh đổi hình dạng cao độ theo một kiểu riêng khi được nhấn (Tjuka et al. 2024), nên nâng đều cao độ là bẻ sai thanh.
- Học nhấn nhá của người giọng Bắc (Jian) bằng cách đổi giọng thì không được. Seed-VC v1 giữ nguyên giọng Bắc. Seed-VC v2 có đổi giọng vùng miền nhưng làm nát tiếng Việt. Muốn học nhấn thật thì cần bản thu giọng Nam có nhấn.
- Trên chip Mac: lúc dạy phải bỏ `non_blocking` (để nguyên thì loss ra NaN). Lúc gen phải đặt `batch_size=1` (gen gộp nhiều đoạn thì lỗi xác suất NaN).
