# Viết kịch bản (bộ quy tắc đưa cho Gemini)

> **Từ 28/11/2026 Gemini viết lời đọc, Claude chỉ kiểm dữ kiện** (`references/gemini-writing.md`). Tài liệu này và các rules kèm theo là bộ quy tắc ĐƯA CHO GEMINI (qua `scripts/gemini_bundle.sh`). Phần nào nói "Rem tự viết", "agent không review", "cổng 13 mục", "check_script", "GRAMMAR.md" hay "34 tiêu chí" là quy trình cũ, đã bỏ.

Quy tắc đầy đủ: `flow-ex/.claude/rules/script-writing.md`, `script-fan-voice.md`, `script-review.md`,
`video-retention.md`, và `write-video-script/references/vi-writing-guide.md`, `style-refs/HUONG-DAN-VAN-PHONG-v2.md`.
`style-refs/script-rules-bundle.sh` in toàn bộ chúng một lần. File này chỉ giữ những điều hay bị quên nhất và lời chê
thật đã nhận, vì đó là chỗ bản nháp thường hỏng.

## Mẫu để bắt chước

- Lối viết chuẩn của kênh là lối viết của Jian (kênh JoJo Việt lớn nhất, giọng Bắc). `style-refs/caesar-what-if.md` chính
  là bản phiên âm video what-if Caesar của Jian. Chủ kênh (2026-11-15): "viết theo lối viết jian, nhưng giữ giọng miền
  nam". Đọc lại bản đó trước mỗi kịch bản, rồi chuyển chữ sang phương ngữ Nam (mục dưới).
- Bài đã duyệt gần nhất: `scary-monsters-short/story.md` và `johnny-arm-short/story.md` bản 5. Cấu trúc: hook nghịch lý,
  cảnh canon có chi tiết hài cụ thể ("kêu vo vo như ong bắp cày"), nhánh cảm hứng của Araki gắn vào luận điểm, bằng chứng
  chắc nhất để cuối, hỏi lại câu hook, payoff, câu chào.

## Câu hook (đo trên 35 Short, 22/11/2026, `reports/Hook Short giữ người xem tháng 11 2026.md`)

Tỉ lệ "ở lại xem" quyết định lượt xem: trên 85% thì vượt 13 nghìn, dưới 70% thì dưới 4 nghìn.
- Câu đầu là thứ người xem vừa thấy tuần này (tập mới, trailer, một hình đang trên màn hình): 97,3% và 95,9%.
- Câu đầu là nghịch lý về nhân vật được thương, có số hoặc biến cố ("hai Dio", "97 tuổi mới có Stand", "về nhất vẫn thua").
- KHÔNG mở bằng năm tháng hay bối cảnh ("Năm 1990…", "Năm một tám tám chín…", "Trong JoJo…, tấm bản đồ…"): cả bốn
  Short mở kiểu này đều dưới 74% (hố 1191 chỉ 40%). Năm đặt từ câu hai.
- So sánh kiểu Việt ngay trong hook giúp ("béo tròn như Đỗ Nam Trung bản bỏ túi"). Không tóm tắt điều fan đã biết.

## Lối viết Jian: câu đùa nằm TRONG câu đang kể

Jian không bao giờ kể xong một ý rồi thêm một câu đùa đứng riêng. Câu đùa thay vào chính chữ mà câu kể cần dùng, nên câu
đó vừa đẩy chuyện đi vừa gây cười. Bốn cách Jian dùng (trích bản Caesar):
- Biệt danh thay tên ngay trong câu kể: "xách vali đi bụi cùng thằng già nhìn mẹ tắm", "một con ma cà rồng cao tuổi",
  "thằng Kem", "gà lửa", "hội đi bụi".
- Tả quyền năng hay sự kiện canon bằng hình ảnh tầm thường: "Dio đánh rắm một tiếng là cả thế giới đứng hình", "tiễn Titi
  đi lưu diễn", "ngủ dậy thấy có con vong theo sau" (thức tỉnh Stand), "Jotaro chỉ khoanh tay mà song sắt nó tự cong".
- So sánh làm vị ngữ của câu kể: "Gia Hùng lúc đó chả khác gì một con cá đang nằm trên thớt".
- Chi tiết hài cụ thể trong cảnh "hãy tưởng tượng": "ngồi vắt chân trong xà lim đọc truyện uống bia".
Ngoài ra: người kể nói ý mình ngôi thứ nhất ("tôi không tin…", "tôi dám cá…"); mọi thay đổi kéo theo hậu quả cho từng
nhân vật, kể bằng sự việc chứ không bằng nhận xét; điểm rẽ của what-if lấy từ một chi tiết canon có thật (Caesar "kìm máu
nóng" đúng lúc định nhảy lên).

Ví dụ sai và cách sửa (bản 1 phim `dio-thang-long`, chủ kênh nhắc lại 2026-11-15):
- Sai: "Hắn dừng thời gian được tới chín giây. Chín giây đủ cho hắn đi bộ qua đường mua ổ bánh mì rồi quay lại đâm người
  ta." Đúng: "DIO chỉ cần hô một tiếng là cả Cairo đứng hình liền chín giây."
- Sai: "...Giorno, con của DIO. DIO thắng cả dòng họ mà trong sổ hộ khẩu vẫn còn sót hai đứa con nít." Đúng: "Cuốn sổ hộ
  khẩu nhà Joestar vẫn còn sót hai đứa con nít." đặt làm câu mở đoạn rồi mới kể hai đứa.
Soát: đọc câu cuối của mỗi đoạn; câu nào xoá đi mà chuyện vẫn đủ ý và chỉ mất tiếng cười thì đó là câu đùa chêm, phải
nhét câu đùa vào một câu kể.

Jian viết câu liền hơi rất dài. Kênh vẫn giữ quy tắc của chủ kênh: mỗi câu dưới 30 âm tiết và vế nào cũng đủ chủ vị. Muốn
có độ liền của Jian thì nối các câu bằng "rồi", "còn", "nhưng", "nên", không dồn chúng thành một câu dài.

## Những lời chê đã nhận (gặp lại là viết lại)

- "xàm", "lục bìa là cmg": dùng chữ người Việt không ai nói. Bị bắt: luật, lật, gỡ, mẹo, tả, quầng, toả, mấu, lục bìa,
  nhớ lệch, đánh hơi theo, bẻ hướng, trả lại danh dự, cảnh nền, vật chủ. Đọc to mọi cặp động từ + tân ngữ: "quán cà phê có ai
  nói vậy?".
- "câu đùa ở trong câu tự nhiên": không kể xong rồi thêm câu đùa. Đùa nằm trong cách kể (so sánh, chữ chọn, mỉa).
- "quấn dây y như đòn bánh tét nghe không mượt": so sánh phải trôi khi đọc to, thử vài cách nói.
- "tự nhiên cái giới thiệu rồi…": không tự giới thiệu chen trong hook; vào thẳng chuyện.
- "Sai rồi / không hề / không phải A mà là B": nói dữ kiện canon theo thể khẳng định, không kiểu đi bác bỏ.
- "lặp DIO nhiều quá": phản diện duy nhất gọi "hắn" sau lần giới thiệu.
- "một luật là sao?": không báo trước "có một luật". Không dùng chữ "luật", "mẹo", "gỡ".
- "nghe chẳng hiểu gì" (video dài Diego bị ẩn, 40 tên riêng): ít tên, gọi theo vai, mỗi quyền năng/nguyên nhân nói thẳng
  ra cho người nghe một lần.
- "ba gai": không "cuối video mình sẽ nói…"; mở khoảng trống bằng chính dữ kiện.

## Bắt buộc về câu chữ

- Phương ngữ Nam vì giọng Vy là giọng Nam: KHÔNG dùng "khứa" (chủ kênh cấm 2026-11-19; gọi tên, "ổng", "gã", "hắn"), không → hổng (chỉ khi thật cần: chủ kênh 2026-11-26 "hạn chế dùng từ hổng", cười "làm giúp được hổng" khi Short có 3 chữ; mặc định "không", tối đa một "hổng" mỗi video), vào → vô, sang → qua, cốc → ly (nhưng chủ kênh nói "cốc" cho đúng vật trong anime: "Diego bị thủng cốc", không phải "bể chén", 2026-11-26; dùng đúng vật chủ kênh nêu), bố → ba (giữ "ba
  mẹ", không "ba má"), ngã → té; không tiếng Anh trong lời đọc (anime → hoạt hình, spoiler → lộ truyện). Không gọi người xem kiểu "dân ghiền", "dân chơi", "dân X" (chủ kênh cấm 2026-11-22): nói "ai từng xem…", "người xem phần một".
- Đủ chủ ngữ + vị ngữ ở từng vế; câu < 30 âm tiết; một câu một ý; không nhánh rẽ chen giữa câu; không ba vế song song.
- Không em-dash, không dấu hai chấm giải thích ngoài ngoặc kép, số viết bằng chữ trong lời đọc (phụ đề hiện số).
- Tên Stand/kỹ năng/vật giữ nguyên gốc (Tusk, ACT2, Spin, Saint's Corpse); bản cho Vbee mới phiên âm; Higgs đọc tên gốc, không phiên âm.
- "mình" chỉ người kể. Câu đùa dark kiểu Việt Gen Z/wibu, móc vào canon, không chế nỗi đau thật, không đùa chính quyền.
- Meme và clip ghi `[MEME: tên, nhịp]`, `[CLIP: nhân vật – câu]`; không lời giải thích meme. Câu thoại kinh điển của nhân
  vật phát bằng clip gốc, không bằng giọng Vy.

## Tự soát (chép bằng chứng vào GATE.md)

`script-review.md` 6 mục + fan-voice (a)-(g), mỗi mục trích câu. Thêm ba câu hỏi chủ kênh hay hỏi: có câu nào nghe xàm,
có câu nào nhạt, người lạ nghe một lần có theo kịp không. Nhạt thì viết lại, không đưa.

## Người nói của câu clip gốc (Short bức tượng không tên, 2026-11-23)

- Hook gọi tên người nói của câu clip dùng làm cold open phải xác nhận bằng phụ đề Anh hoặc nghe lại, không suy từ ngữ cảnh: Rem gán câu 「スタンドの形!」 cho Gyro, chủ kênh sửa "giọng ban đầu là của Johnny". Sửa tên thì sửa cả `story.md`, `sub.md`, `story-vy.txt`, nhãn phụ đề `CUES` trong `render.py`, gen lại các câu đổi bằng `vy_higgs.sh … [i,j]`, và ghi dòng sửa vào GATE, GRAMMAR, FACTS.

- Bản "lan man, nghe còn không hiểu" (Short Spin của Gyro, 2026-11-25, chủ kênh chê bản 5): một đoạn một ý theo thứ tự nghe được (hook, nguyên nhân, đối thủ, hệ quả, đòn kết); thuật ngữ trung tâm gọi đúng tên chính thức ("hình chữ nhật có tỉ lệ vàng") và giải thích ngay một câu; đọc trang truyện để biết thứ nào là bản gốc, thứ nào chỉ là bản sao (khoá thắt lưng, bàn tay chỉ là bản sao), rồi chỉ nói thứ gốc.

## 34 tiêu chí, mỗi tiêu chí một đầu việc (chủ kênh, 28/11/2026)

Mọi video Chô li nói: tạo 34 đầu việc trước khi viết chữ đầu tiên và làm tới khi cả 34 xong.
- G1-G13: `style-refs/script-gate.md` (máy, ngữ pháp, từ ngữ, chữ không ai nói, chủ vị, "mình", giọng Jian, câu đùa, FACTS, bằng chứng, không agent, bản cho giọng, meme/clip).
- R1-R6: `script-review.md` (hook, chi tiết cụ thể, xoá câu thừa, kết vòng hook, đọc to, người lạ theo kịp).
- F(a)-F(g): `script-fan-voice.md` (móc, quan điểm ngôi thứ nhất, lý do bằng canon, "hãy tưởng tượng", đùa mỗi 15 giây, kết đối chiếu, từ lóng).
- S1-S8 (output style chống văn máy): không em-dash; không mở bằng cụm sáo rỗng; không lặp một khuôn cảm thán; không tóm tắt lại ở cuối; không tính từ hoa mỹ rỗng; xen câu ngắn câu dài; ẩn dụ chỉ khi hợp; thuật ngữ khó giữ gốc kèm giải thích ngắn.
Lối viết là lối Jian (`caesar-what-if.md`) cộng từ lóng game/fandom (OP, ulti, solo, bay màu, cục tạ, buff, nerf, gánh team, toang, bá đạo, hổ báo, cá mè một lứa...), mỗi từ lóng không lặp quá hai lần và phải nghe hiểu ngay.

## Viết đúng nghĩa ngay từ đầu (chủ kênh hỏi "lần nào cũng phải soát", 28/11/2026)

Lỗi lọt qua ở phim "Hai mươi Stand ngố" không phải chính tả (máy bắt được) mà là NGHĨA: nhắc thứ chưa nói ("người mình kể ở hạng hai" khi hạng hai chưa tới), câu vòng tròn ("cái làm cậu thua là ngố thiệt"), chi tiết Rem tự thêm không có trong FACTS ("cành cây trong tay"), ví von không khớp ("như một Stand làm bằng cát"). Máy không bắt được loại này, nên chặn ở lúc viết:
1. Viết từng mục một, mỗi câu kể phải trỏ được tới một dòng FACTS.md. Không có dòng thì không viết (chỉ được thêm nhận xét của người kể, không thêm sự kiện).
2. Câu đùa và ví von chỉ thêm khi mô tả đúng vật đó (chất nhầy thì ví với nhầy, không ví với cát). Không có ví von đúng thì để câu trơn.
3. Mỗi câu chốt "cái làm X thua là …" phải nêu hành động hay tính cụ thể, khác với chữ đã dùng để mô tả ở trên (không "ngố" chốt "ngố").
4. Không dùng quy chiếu tới mục khác ("hồi nãy", "sắp kể", "tập này", "ở hạng N") trừ khi mục đó đã nói xong trước hoặc đã được nêu tên; chạy `grep -n "hồi nãy\|sắp kể\|tập này\|ở hạng" story.md` sau mỗi mục.
5. Sau MỖI mục (không chờ viết xong cả phim) chạy `check_script.py` và đọc to mục đó một lần với câu hỏi "người chưa xem có hiểu từng câu không?".
