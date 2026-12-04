# Giọng đọc

Quy tắc đầy đủ: `flow-ex/.claude/rules/voice-tuning.md`. Hạn mức Vbee API cả năm đã hết (2026-11-10); web studio còn
hạn mức riêng nhưng không dùng nữa trừ khi chủ kênh bảo. Giọng mặc định từ 2026-11-15 là Vy v1 trên Higgs TTS 3,
chạy local trên Mac, thay Vy LoRA VieNeu v8. Nghe mù thì v1 ngang bản Higgs chưa dạy; chủ kênh vẫn chọn v1 làm bản chính.

## Gen bằng Vy v1 (Higgs TTS 3)

```bash
cd <film>
zsh ~/Developer/voices/tools/vy_higgs.sh story-vy.txt voice/voice.wav           # cả bài
zsh ~/Developer/voices/tools/vy_higgs.sh story-vy.txt voice/voice.wav 3,7       # sửa lời câu 3 và 7, giữ các câu khác
```

- Mô hình `~/Developer/voices/vy_higgs/v1/merged` (Higgs gốc + LoRA dạy trên 64 phút giọng ElevenLabs "Jolie Vy", khoá
  `chflags uchg`, README trong thư mục). Mỗi câu được đọc kèm đoạn mẫu 20 giây `vy_higgs/ref/ref.wav`, nên âm sắc và cách
  nhấn nhá đi theo đoạn mẫu đó; đừng đổi `HIGGS_REF` khi chưa cho chủ kênh nghe. `HIGGS_MODEL=base` là Higgs chưa dạy (dự phòng).
- Phải chạy bằng `zsh` (script dùng `${0:A:h}`). Script gen từng câu, whisper nghe lại, giữ take nghe đúng nhất (tối đa 4),
  chặn take chạy rác, ghép khoảng nghỉ (chấm/chấm than 0,45 s, hỏi 0,65 s, hết đoạn 0,8 s), căn mốc chữ, ghi
  `voice/voice.words.json`. Nhấn chỉ bằng độ to: `*chữ*` +3 dB; nắn cao độ đã bị chê "méo".
- Thẻ Higgs đặt ĐẦU câu trong `story-vy.txt`: `<|sfx:sigh|>Haah...`, `<|sfx:laughter|>Haha,`, `<|style:whispering|>`,
  `<|emotion:surprise|>`... Thẻ sfx phải dính liền tiếng tượng thanh (không có "Haah" thì không ra tiếng thở). Thẻ làm
  lệch âm sắc (câu hét đo thấp nhất), nên chỉ dùng ở câu then chốt, vài chỗ mỗi phim. Script tự bỏ thẻ trước khi căn mốc.
  Câu có thẻ emotion/style ra nhỏ hơn câu bên cạnh 4-7 dB, nghe như giọng "xìu xuống" (video DIO 24/11: hai câu "Ta tự hỏi…"
  gắn thẻ suy tư, chủ kênh bắt ở 10:37 và 11:34). Thẻ suy tư/buồn bỏ hẳn; chỉ giữ amusement, whispering, sigh. Sau mỗi lần
  gen, đo `volumedetect` từng `sNNN.wav` có thẻ so với hai câu kề, lệch quá 3 dB thì gen lại câu đó không thẻ (tham số thứ ba).
- Mỗi câu dưới ~750 ký tự. Higgs chiếm ~10 GB RAM của Mac 16 GB: không chạy cùng lúc với render hay việc MLX khác.
- Sửa lời sau khi đã gen: dùng tham số thứ ba (chỉ số câu, đếm từ 0 như tên `voice/voice.takes/sNNN.wav`); không gen lại cả
  bài vì một câu (tốn thời gian và đổi nhịp các câu đã ổn).

## Căn mốc chữ và khoảng nghỉ

```bash
VOICE_IN=voice/voice.wav VOICE_TEXT=story-voice.md uv run -q --with numpy python tools/timing_vbee.py 0.55 1.04
uv run -q --with numpy python tools/pauses.py
python3 ~/Developer/lemo-films/style-refs/check_pauses.py build/words.json build/voice.wav   # cần FLAGS 0
```

- `timing_vbee.py <max_pause> <tempo>`: rút khoảng lặng dài, whisper mốc từng chữ, ánh xạ sang chữ của story.md. Tempo 1,04
  đã dùng để Short Johnny vào dưới 90 s; đừng đẩy cao hơn mà không cho chủ kênh nghe.
- Nhịp Vy nghỉ ngắn hơn ngưỡng QC, nên lần đầu thường ra hàng chục cờ: `pauses.py` sửa, rồi chạy lại check_pauses.
- Mỗi chỗ cắt/chèn phải whisper HAI phía (cửa sổ ≥ 2,5 s). Chỗ năng lượng thấp nhất không phải ranh giới chữ: từng chèn
  khoảng lặng vào giữa "Ri-kiel". Công cụ: `check_seams.py <film>`, `split_check.py`, `flow_check.py`, `syllable_scan.py`,
  `fix_flow.py` (đều ở style-refs, đọc docstring đầu file).
- Tốc độ phải ngang các phim Vbee cũ: khoảng 4 chữ/giây (`len(words)/dur` trong `build/words.json`; Johnny 4,0, Stand 3,9).
  Higgs đọc chậm hơn (3,4 chữ/giây bị chê "chậm và diễn đạt quá", 2026-11-15): tăng tempo, rút khoảng nghỉ, `HIGGS_TEMP=0.6` cho đỡ kịch.
- Câu hỏi payoff phải có ≥ 0,6 s nghỉ sau dấu "?" (để đoạn riêng trong bản cho giọng).

## Phiên âm

- **Higgs (giọng chính): KHÔNG phiên âm.** `story-vy.txt` giữ tên tiếng Anh nguyên gốc; Higgs tự đọc. Bản phiên âm
  "sờ tiu bo răn" làm Higgs dừng một nhịp giữa "bo" và "răn" (chủ kênh, 2026-11-15). Các mục dưới chỉ áp cho Vbee/VieNeu.
- Bảng duy nhất: `style-refs/phien-am.md`. Chỉ tên trạng thái "duyệt" mới được đọc trong phim; tên mới ghi "đề xuất" và làm
  mẫu A/B cho chủ kênh nghe. Ví dụ đã duyệt: Johnny "chôn ni", Gyro "gai rô", Tusk "tút".
- Quy tắc: chữ thường, âm tiết cách nhau dấu cách, theo âm tiếng Anh thật (tra IPA), /w/ giữ "w" (Speedwagon là ngoại lệ).
- Whisper không phân xử được tên phiên âm: ghi mốc giây và nhờ chủ kênh nghe.

## Khi nghe thử

Chủ kênh nghe trên điện thoại: gửi file nhỏ (720p < 30 MB) thay vì mở trên Mac, trừ khi họ nói đang ngồi ở máy.

## Khựng giữa câu (Short bức tượng không tên, 2026-11-23)

- Chủ kênh nghe ra chỗ khựng ở 0,16 s sau "Johnny" và 0,35 s sau "khủng long," khi vế sau thiếu chủ ngữ ("bị một ông bác sĩ…"). Nguyên nhân thứ nhất: mốc whisper của chữ liền trước bị kéo dài chồng lên chữ kế (`mười,` 3,57-4,22, `Johnny` 3,96-3,98), nên `pauses.py` tưởng đó là chỗ ngắt và chèn thêm 0,09 s. Sửa mốc trong `build/words.json` (chữ trước kết thúc ở khoảng lặng thật, chữ sau bắt đầu sau nó) rồi chạy lại `timing_vbee.py` → `pauses.py`.
- Nguyên nhân thứ hai: khe nghỉ dấu phẩy 0,3-0,35 s của Higgs quá dài giữa hai vế của một câu. Cắt khe đó xuống ~0,15 s ngay trong `voice-eleven.mp3` (ffmpeg `atrim` + `concat`, cắt giữa khoảng lặng đo bằng `silencedetect`), rồi chạy lại cả chuỗi (timing, pauses, sửa mốc cờ, meme_holes, audio); đo lại khe bằng `silencedetect` trên `voice.wav` cuối.
- Sau mỗi lần nghe lại, hỏi chủ kênh đúng chỗ nào khựng: họ nghe ra khe 0,06 s thừa so với nhịp thường.
- Short bốn đứa nhóc (2026-11-26, chủ kênh: "đoạn hất gyro bị khựng"): take có khe 0,42 s giữa "hất" và "Gyro" (whisper in "hất, Gyro"), còn `check_pauses.py` báo FLAGS 0 vì nó chỉ bắt khe không dấu câu dài hơn 0,8 s. Sau khi căn mốc, quét `silencedetect` (-35 dB, 0,2 s) và liệt kê mọi khe nằm giữa hai chữ không dấu câu, nhất là khe 0,28 s trở lên và khe trước lời trích ("hỏi | con lấy ra…" 0,45 s). Cắt khe ngay trong take `sNNN.wav` (giữ 0,1 s mỗi bên, fade 8 ms, `soundfile`), rồi chạy lại cả chuỗi.
- `VOICE_TEXT` của `timing_vbee.py` phải là bản KHÔNG thẻ (`build/story-vy-plain.txt`): thẻ `<|prosody:speed_fast|>` dính vào chữ đầu câu làm chữ đó không khớp, mốc đầu mỗi câu lệch.
- whisper hụt các câu ngắn ("Mình chọn Diego", "Chô li nói", "Ba la một trận"): mốc nội suy lệch tới 0,5 s và mốc cắt hình theo `AT()` lệch theo. `tools/fixwords.py` kéo mọi chữ có dấu câu vào khoảng lặng ≥ 0,2 s đo thật; câu cuối kiểm tay bằng `silencedetect` rồi sửa `build/words.json`.
- Thêm một câu vào giữa bài sau khi đã gen: đổi tên take của các câu phía sau (`mv s021.wav s022.wav`, cả `.txt`) rồi gen đúng chỉ số mới bằng tham số thứ ba; gen lại cả bài sẽ đổi nhịp mọi câu. `tools/rebuild_voice.sh` chạy trọn mkx 4,1 → timing → pauses → fixwords → check_pauses.
- `vy_higgs.sh` chạy qua Bash `run_in_background` thì để lệnh chạy thẳng, KHÔNG đặt `&` bên trong: vỏ ngoài thoát ngay và thông báo "completed" báo xong khi Higgs còn đang gen (2026-11-26, kiểm bằng `ps` và `EXIT` cuối log).
- Higgs nuốt tên riêng trong câu hỏi ngắn: "Vậy Ferdinand nghỉ hưu kiểu gì?" bị whisper nghe ra "What do you think?" (2026-11-27). Thêm chức danh trước tên ("Vậy bác sĩ Ferdinand…") rồi gen lại ĐÚNG chỉ số câu đó (điểm whisper 0,97). Câu có số ("8,5 trên 10") bị whisper chấm thấp (0,71-0,88) vì viết chữ số khác chữ đọc: chỉ là lỗi chấm, nghe lại rồi giữ.
- Khựng giữa "khủng long" và chữ sau dù không có dấu phẩy: cắt 0,16 s im lặng số trong `voice.wav`, dời mốc `build/words.json` phía sau đúng chừng đó, whisper hai phía mối cắt để chắc không cắt vào chữ.

## Bài học video 20 Stand ngố (28/11/2026)

- Câu có viết tắt chấm ("J. Geil") bị `higgs_say.py` tách làm hai câu, câu đầu cụt ("Hễ thấy cộng sự J.") đọc vấp. Trong `story-vy.txt` viết "J Geil" (không chấm), đổi số câu rồi dời tên take phía sau, gen lại đúng câu đó (mục "Thêm một câu vào giữa bài"). Phụ đề vẫn lấy chữ của `story.md`, nên `render.py` phải thay "J Geil" thành "J. Geil" khi hiện chữ.
- `check_pauses.py` báo cờ dấu phẩy "0.00" khi mốc whisper của chữ trước dấu phẩy trùm qua cả khoảng lặng (chữ kết thúc đúng chỗ khoảng lặng KẾT THÚC). Đo `silencedetect` quanh mốc trước: nếu đã có khoảng lặng 0,3-0,4 s ngay trước mốc thì chỉ chỉnh `words.json` (chữ trước kết thúc ở đầu khoảng lặng, chữ sau bắt đầu ở cuối nó), đừng chèn thêm nghỉ, kẻo nghỉ bị dài gấp đôi.
- Chủ kênh nghe ra chỗ "khựng" ở giữa cụm không dấu phẩy (khoảng lặng 0,16-0,42 s do Higgs tự ngập ngừng: "chui | thẳng", "cành | Locacaca", "một | trong nhóm"). `check_pauses.py` không bắt được loại này, và một máy dò khoảng lặng giữa cụm báo 247 chỗ trong bản 14 phút (phần lớn là nhịp tự nhiên), nên chỉ sửa đúng chỗ chủ kênh nêu: đo khoảng lặng quanh cặp chữ đó rồi chạy `tools/trimgaps.py a:b ...` (cắt giữa khoảng lặng còn 0,04 s, dời `words.json`), nghe lại bằng whisper hai phía, rồi chạy lại audio.py, render.py, mux.sh.

## Bài học video "21 Stand phá luật Stand" (29/11/2026)

- `higgs_say.py` tách câu ở mọi `[.?!…]`, nên chữ viết tắt có dấu chấm ("B.I.G") bị cắt thành mảnh và mọi chỉ số take phía sau lệch. Viết tên đó không dấu chấm ("B I G" hoặc phiên âm một cụm như "bi ai gi") ngay trong `story-vy.txt`. Chỉ số take không bằng số dòng: trước khi gen lại vài câu, đối chiếu `voice.takes/sNNN.txt` với câu cần sửa theo chữ.
- Chủ kênh chỉ phiên âm đúng chữ đọc hỏng ("bi ai gi"), còn tên đọc được ("Notorious") giữ nguyên gốc. Khi chủ kênh nói "ko cần check, gen lại đi" thì chạy `TRIES=1 vy_higgs.sh story-vy.txt voice/voice.wav <chỉ số>` và không soát lại bằng whisper.
- whisper không nghe câu đầu tiên của file, nên `words.json` thiếu các từ đó và `plan.py` dừng vì lệch số từ. `tools/postfix.py` chèn lại từ của câu đầu, chèn khe 0,12 s và cắt khe `"từ|từ_kế@giây"` (0,25 s) theo chủ kênh; chạy bằng `uv run -q --with numpy --with soundfile python tools/postfix.py [điểm_cắt]` sau `rebuild_voice.sh`.
- Cờ `check_pauses.py` ở từ có dấu phẩy mà khoảng lặng kết thúc đúng chỗ từ kế bắt đầu: kéo cuối từ về đầu khoảng lặng (+0,02 s) thay vì chèn thêm khe.

## Bài học video "Mười phút hiểu phần 7" (30/11/2026)

- Dấu chấm của chữ viết tắt ("Dr. Ferdinand") làm Higgs tách câu và chèn khe 0,43-0,5 s: chủ kênh nghe "Dr... khựng Ferdinand". Viết "Dr" không chấm trong `story-vy.txt` khi gen, hoặc cắt khe bằng `trimgaps.py`; sau `holes.py` chạy `assets/template-long/tools/abbrev.py` để `words.json` mang token "Dr" (nếu không `check_pauses` cờ giả 0,00-0,06 s), chữ trên màn hình vẫn in "Dr.".
- Chỗ khựng chủ kênh nêu bằng chữ ("số... hưởng") có thể không nằm ở mốc whisper: tìm bằng đường độ to (đáy năng lượng 556,98-557,13 s), rồi `trimgaps.py a:b` từ bản `voice` trước khi cắt. Mọi mốc cắt tính trên bản giọng CHƯA mở lỗ clip, rồi mới chạy `holes.py`.
- Sửa lời một câu cuối (được phong lại thành được phong ấn): `vy_higgs.sh story-vy.txt voice/voice.wav <chỉ số câu>` chỉ gen lại take đó; chờ tiến trình xong hẳn (thông báo nền của lệnh bọc có thể tới sớm), rồi `rebuild_voice.sh` và chuỗi sửa như trên.

## Bài học video "Nếu Jotaro gia nhập Passione" (1/12/2026, giọng Jolie ghép từng câu)

- Lời "giọng jian" trong yêu cầu không có nghĩa dùng file giọng Jian: kịch bản tự xưng Chô li thì đọc bằng Vy v1 (Higgs, `<|prosody:speed_fast|>` mỗi câu). Bộ máy mẫu: `lemo-films/jotaro-passione-long/tools/` (`make_vy.py` tạo `story-vy.txt`, `join_vy.py` ghép từng câu, `wtimes.py` mốc chữ, `words_check.py` ghi `build/voice.wav` và `build/words.json`); chạy bằng `uv run -q --with numpy --with pillow --with soundfile --with scipy python`.
- `join_vy.py <chữ/giây>` tăng tempo từng đoạn (không bao giờ chậm đi, tối đa 1,35) cho tới khi tốc độ ĐO CẢ khoảng nghỉ đạt khoảng 4,2 chữ/giây, rồi mới đặt khe 0,5 s sau "." và 0,7 s sau "?". Mức 3,6 chữ/giây bị chê "hơi chậm" ở cả Short lẫn video dài.
- Câu cửa miệng nhân vật bị Higgs kéo dài: tăng tốc riêng từ chữ "Yare" tới hết câu (atempo 1,4, giữ cao độ) trong `quick_yare`. Chữ lúc đọc "ma" lúc "mát" (MAD): viết "mát" trong `story-vy.txt`, phụ đề trên hình vẫn ghi "MAD". Cả hai cần chủ kênh nghe lại, whisper không phân xử được.
- Higgs chạy thẳng qua dấu phẩy nên `check_pauses.py` cờ hàng loạt: nới khe dấu phẩy tới 0,18 s tại 20 ms im nhất quanh mốc whisper, chạy whisper từng CÂU (không cả file), rồi kéo mốc chữ vào khoảng lặng thật (`snap_commas`): từ 25 cờ xuống 0. Đây là sửa phép đo, chủ kênh vẫn cần nghe thử chỗ nghỉ.
- Chữ trên hình lấy từ `build/timeline.json`: đổi mốc chữ trong `plan.py` thì chạy `build.py --timeline` trước `--frames` hay `--video`, nếu không khung xem trước còn mốc cũ.

## Bài học Short what-if "Notorious B.I.G vs Made in Heaven" (1/12/2026)

- Take Higgs gốc ra khoảng 3,6 chữ/giây tính cả khoảng nghỉ (76 s cho 270 chữ), chủ kênh chê "tốc độ chậm quá". `tools/speedup.py 1.33` (mẫu ở `assets/template-short/tools/`) tăng tempo TỪNG take `voice.takes/sNNN.wav` (atempo, giữ cao độ), nối lại bằng khe gốc 0,45/0,65/0,8 s và dời mốc `voice.words.orig.json` theo `say.wav.map.json`: 4,63 chữ/giây, 58,4 s, FLAGS 0. Chạy `atempo` thẳng trên cả `voice.wav` thì khe còn 0,35-0,5 s và `check_pauses.py` cờ 7 chỗ.
- Chủ kênh chọn đọc "bi ai gi" (B.I.G) và "pu chi" (Pucci) ngay cả trên Higgs; chỉ gen lại các câu có tên (`vy_higgs.sh story-vy.txt voice/voice.wav 0,4,6,7,9,10,11,12`), giữ take khác. Phụ đề vẫn viết "B.I.G", "Pucci" (lấy từ `story.md`); mọi mốc `AT("...")` trong `render.py` và `audio.py` phải đổi sang chữ đã phiên âm.
- Lời Gemini dài 266 chữ cho kịch bản Short: sau tăng tốc vẫn vừa 59 s, nên không cắt chữ; nếu giọng chậm hơn thì mới gửi Gemini rút gọn.

## Bài học video review "JoJo Go Legend" (2/12/2026)

- "Giật giật như băng bị rè" (chủ kênh, nói về "thành lập", "ngôi trường", sau "Stand") KHÔNG phải khoảng lặng: `silencedetect` không thấy gì ở các chỗ đó. Thủ phạm là `atempo` của ffmpeg khi kéo tempo mỗi đoạn lên 4,2 chữ/giây. Cách đã duyệt: đổi tốc độ bằng Praat PSOLA (`parselmouth` Manipulation + DurationTier) thay `atempo`, giữ nhịp 4,2 chữ/giây; mẫu A/B 3 file, chủ kênh chọn "3". Cũng đo: take Higgs gốc có khe 40-110 ms giữa các âm tiết trong cụm; bản "legato" (rút khe 45-160 ms về 25 ms) làm thêm bị chủ kênh bỏ, chốt bản PSOLA không legato (v5). Mặc định cho video dài: PSOLA, không legato.
- Mọi bản đã đưa chủ kênh nghe thì giữ nguyên tên riêng (mp4, `voice.wav`, `words.json`) trước khi dựng bản kế: `mux.sh` ghi đè `jojo-go-legend-review.mp4`, và bản v5 phải dựng lại 30 phút từ `voice-v5.wav` khi chủ kênh quay lại chọn nó.
