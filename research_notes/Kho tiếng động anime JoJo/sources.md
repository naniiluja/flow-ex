# Kho tiếng động anime JoJo: nguồn SFX có sẵn, đã tách riêng (research notes, 2026-11-21)

Phương pháp: WebSearch + WebFetch + đọc metadata YouTube bằng `yt-dlp --skip-download` (chỉ đọc tiêu đề, mô tả, thời lượng; KHÔNG tải audio/video). Có 1 lần thăm dò byte-range 1 KB trên 2 URL rivierasoftware.net và 1 lần tải trang HTML của MediaFire để xác nhận link còn sống; không tải file nào về. Reddit, web.archive.org và sounds.spriters-resource.com chặn công cụ (403 / "unable to fetch" / Cloudflare), nên nội dung chi tiết các trang đó là KHÔNG kiểm chứng được và ghi ở phần Gaps.

## 1. Soundboard / thư viện clip lẻ (MyInstants, Voicy, Blerp, Zedge, Aigei, ...)

### Takeaway
Soundboard có rất nhiều clip JoJo tải thẳng mp3 được (MyInstants, QuickSounds, Soundboards.gg), nhưng phần lớn là clip meme lẫn giọng nhân vật hoặc nhạc (To Be Continued = bài Roundabout, Giorno's Theme...), không phải SFX đã tách sạch. Các hiệu ứng thuần như time stop, Bites the Dust, King Crimson time skip chỉ có vài bản, chất lượng và độ sạch không rõ. Freesound không có bản Za Warudo nào theo kết quả tìm kiếm.

### Cited Findings
- MyInstants tìm "jojo" ra 36 nút, gồm: "Za warudo time stop louder", "ZA WARUDO Dio (The World)", "time stop Jojo", "JJBA Eyes of Heaven - Time Stop", "Star Platinum Single ORA", "MUDA MUDA MUDA MUDA MUDA MUDA", "jojo punch", "Jojo- killa queen bites the dust", "King Crimson Time Skip Sound Effect", "Made in heaven sfx", "Made in heaven (with crucified)", "Hamon Sound Effect", "To Be Continued (Short) | Roundabout", "To be Continued (jojo)", "Tusk CHIMIMI!", "Jojo Running", "jojo - ayayay", "Pillar Men Theme (Awaken)"... — [MyInstants search "jojo"](https://www.myinstants.com/en/search/?name=jojo)
- Mỗi trang MyInstants có nút "Download MP3" trỏ thẳng file mp3, không cần đăng nhập. Ví dụ "Za warudo time stop louder" (mô tả "DIO time stop", uploader babyotter, 8.327 lượt xem), mp3 tại `https://www.myinstants.com/media/sounds/za-warudo-time-stop-louder.mp3` — [trang clip](https://www.myinstants.com/en/instant/za-warudo-time-stop-louder-84545/)
- Các clip MyInstants khác (trang trong mục trên): Hamon https://www.myinstants.com/en/instant/hamon-sound-effect-15718/ ; King Crimson time skip https://www.myinstants.com/en/instant/king-crimson-time-skip-sound-effect-5984/ ; Made in heaven sfx https://www.myinstants.com/en/instant/made-in-heaven-sfx-38151/ ; Bites the Dust https://www.myinstants.com/en/instant/jojo-killa-queen-bites-the-dust-78862/ ; time stop https://www.myinstants.com/en/instant/time-stop-jojo-58574/ ; "Steel Ball Run" https://www.myinstants.com/en/instant/steel-ball-run-60548/ (trang chỉ xuất hiện trong kết quả tìm kiếm, chưa mở) — [MyInstants search](https://www.myinstants.com/en/search/?name=jojo); [kết quả tìm Steel Ball Run](https://www.myinstants.com/en/instant/steel-ball-run-60548/)
- QuickSounds có 17 clip JoJo, link Download dẫn thẳng file mp3, gồm: "JoJo Stand Sound Effect", "time stop Jojo", "Jojo- killa queen bites the dust", "jojo-made-in-heaven", "jojo muda muda vs ora ora", "To be Continued (jojo)", "jotaro kujo ora ora ora jojo", "Jojo Running" ... Không ghi thời lượng — [QuickSounds JoJo](https://quicksounds.com/library/sounds/jojo)
- Soundboards.gg có 1 clip "jojo" (uploader gojicrusader, MP3, 198 lượt tải), nút Download hoặc bot Discord — [Soundboards.gg](https://soundboards.gg/sound/7033-jojo)
- Voicy được một kết quả tìm kiếm mô tả có khoảng 1.600 clip JoJo tải mp3; trang Voicy chặn truy cập (403) nên chưa kiểm chứng — [Voicy search](https://www.voicy.network/search/jojo-sound-effects); có trang riêng "jojo killa queen bites the dust" — [Voicy clip](https://www.voicy.network/sounds/APGShKnrHkOM_a8jw7941Q-jojo-killa-queen-bites-the-dust)
- Blerp có bộ sưu tập JoJo (To Be Continued, "SHIZAAAAA...") — [Blerp 1](https://blerp.com/sound-collection/611f2d35750397511462c912), [Blerp 2](https://blerp.com/sound-collection/611f2cff750397511462b274); chưa mở được, chỉ dựa vào snippet.
- SoundboardMax và SoundButtonsPro có trang soundboard JoJo (Ora, Muda, WRYYY, To Be Continued, Za Warudo) — [SoundboardMax](https://soundboardmax.com/jojo-soundboard/), [SoundButtonsPro](https://soundbuttonspro.com/jojos-bizarre-adventure-soundboard/); chưa mở trang.
- Zedge (nhạc chuông/thông báo, tải mp3): thể loại JoJo https://www.zedge.net/category/notification-sounds/jojo-bizarre-adventure-sound-effect ; "Za Warudo time stop" https://www.zedge.net/category/notification-sounds/za-warudo-time-stop ; "Steel Ball Spin" của Croxtism https://www.zedge.net/notification-sounds/61f2e053-b32f-4cc3-8a45-739a0fa918be ; Bites the Dust https://www.zedge.net/notification-sounds/3513acfc-9dff-4f75-93c9-d7dbf4e5104f — chỉ dựa snippet tìm kiếm.
- Voicemod Tuna có "Za Warudo time stop" https://tuna.voicemod.net/sound/40916f39-2b6b-4db9-a543-3bfd80eea996 và một clip Steel Ball Run https://tuna.voicemod.net/sound/d920f7a6-71aa-460f-a48e-27e113f470a4 — chỉ dựa snippet.
- Aigei (爱给网, tiếng Trung) có 4 trang thể loại: 时停音效, DIO 世界时停, 白金之星世界时停, 砸瓦鲁多 — http://www.aigei.com/sound/class/jojo_shi_t_3/ , https://www.aigei.com/sound/class/jojo_shi_t_2/ , https://www.aigei.com/sound/class/jojo_shi_t/ , https://www.aigei.com/sound/class/za_wa_lu_d/ . Trang trả 403 khi fetch; nội dung từng file, giấy phép, yêu cầu đăng nhập: không rõ — [kết quả tìm kiếm Aigei](https://www.aigei.com/sound/class/za_wa_lu_d/)
- Tosound (淘声网) có clip "JOJO时停" dài 3 giây, 90,4 KB, 44.100 Hz, ghi giấy phép CC0, nguồn 耳聆网 (thông tin lấy từ snippet; trang trả 521 khi fetch lại) — [Tosound](https://www.tosound.com/sound/sound-N2XkpNlV)
- Niconico Commons (tag ジョジョ / jojo / ゴゴゴ) chứa tài nguyên fan: chữ động ドドド/ゴゴゴ và âm "時止め"; chưa kiểm chứng từng file, cần tài khoản niconico — [tag ジョジョ](https://commons.nicovideo.jp/search?tags=%E3%82%B8%E3%83%A7%E3%82%B8%E3%83%A7&page=3), [tag ゴゴゴ](https://commons.nicovideo.jp/search?tags=%E3%82%B4%E3%82%B4%E3%82%B4)
- Freesound: tìm "Za Warudo time stop" không ra bản nào — [kết quả tìm kiếm](https://www.myinstants.com/en/instant/za-warudo-time-stop/) (các URL thay thế mà bước tìm kiếm trả về là Zedge, MyInstants, Voicemod Tuna, YouTube; không có URL freesound.org nào)
- App Android "JoJo SoundBoard" 10.000+ lượt tải — [Google Play](https://play.google.com/store/apps/details?id=com.frang.jojosound&hl=en_US) (không có đường tải file riêng).
- Steam Workshop (Source Filmmaker): "Jojo's Bizarre adventure Sound pack 3: ULTIMATE PACK 1" (20/10/2020), có lời thoại nhân vật và SFX Stand cho Giorno, Jotaro, Bruno... — [Steam](https://steamcommunity.com/sharedfiles/filedetails/?id=2264043480) (fetch bị 429, nội dung chỉ từ snippet; tải cần Steam/SFM).
- Gói âm cho addon World of Warcraft (BigWigs/DBM) "JoJo's Bizarre Adventure Soundpack" — [CurseForge](https://www.curseforge.com/wow/addons/jojos-bizarre-adventure-soundpack/files/all); khả năng chủ yếu là câu thoại, không phải SFX (snippet không nói rõ).

### Inferences
- Với soundboard, "menacing ゴゴゴ", "Killer Queen click" riêng và "D4C" gần như không có thành mục riêng trên MyInstants; phải dùng các gói SFX ở mục 2 thay cho soundboard.
- Clip "To Be Continued" trên soundboard là bài Roundabout cắt ngắn (nhạc có lời), không phải SFX trong anime.

### Gaps
- Không mở được Voicy, Blerp, Zedge, Aigei, SoundboardMax (403/không fetch được), nên chưa có danh sách chi tiết, thời lượng, bitrate, hay watermark của từng clip.
- Không tìm thấy trang 101soundboards nào có JoJo (kết quả tìm kiếm không trả URL của site này).
- Chưa đo bitrate/độ sạch (không tải file).

## 2. Gói SFX fan-made tải về được, tách sẵn (tốt nhất cho việc dựng)

### Takeaway
Nguồn đáng giá nhất tìm được là kênh YouTube Spybreak001 ("Jojo's Bizarre Adventure - ... sound effects"): các gói .wav 44.1 kHz tự thu từ anime, đã tách sạch nhạc và lời ở mức có thể, link MediaFire còn sống (kiểm tra 2026-11-21). Bổ sung có kênh Passione Sound (video SFX Collection, không có link tải) và Google Drive 853 file "Yasumasa Koyama" (không có link công khai đọc được).

### Cited Findings
**Kênh Spybreak001** — playlist đầy đủ (36 video) — [Playlist](https://www.youtube.com/playlist?list=PLbl0_HnTWZbyin1b9_ybJj9M-22_1X-vQ). Tên stand trong playlist: Epitaph, White Album, Grateful Dead/Clash, Red Hot Chili Pepper, Spice Girl, Green Day/Oasis, Phantom Blood, Silver Chariot (và Requiem), Highway Star, Purple Haze/Man in the Mirror, Aerosmith, Magician's Red, Gold Experience (và Requiem), Heaven's Door, Hamon/Battle Tendency, Killer Queen, Star Platinum, The World, Hierophant Green, Vanilla Ice/Cream, Crazy Diamond, Sticky Fingers, Echoes 1-3, Moody Blues, Mista gunshot, King Crimson (recreation), Time Skip, Scene Wipe, The Hand, Detonator. Không có gói Steel Ball Run (Tusk, D4C, Spin) trong playlist này.
- The World (Stardust Crusaders): 22 file .wav 44.100 Hz — tiếng xuất hiện/summon cry, whoosh, đấm, vài câu thoại, rút dao, nhiều biến thể time stop. Tác giả nói không tách được MUDA hay WRYYY vì nhạc và SFX quá dày. MediaFire "The World.zip" 8,29 MB (trang còn sống, kiểm tra 2026-11-21) — [Video mô tả + link](https://www.youtube.com/watch?v=mP4fkFjHoLM), [MediaFire](https://www.mediafire.com/file/scn9n74hl23b5zp/The_World.zip/file)
- Star Platinum The World time stop: một file `.wav`, ghép từ 2 tập để tái tạo âm gốc không nhạc nền, link http://www.rivierasoftware.net/the_world.wav (không kết nối được lúc kiểm tra, nhiều khả năng đã chết) — [Video](https://www.youtube.com/watch?v=tXD4GxrMDEA)
- Star Platinum: 3 tiếng xuất hiện, 1 tiếng biến mất, 3 cú đấm nặng, 3 cú đấm nhanh (tách khỏi nhạc, dạng isolated); lời Jotaro (Yare yare daze x3, ora đơn x3, 6 chuỗi ora) lấy từ Eyes of Heaven qua The Sounds Resource. MediaFire "Star Platinum.zip" 9,97 MB — [Video](https://www.youtube.com/watch?v=-Zix94Ars2M), [MediaFire](https://www.mediafire.com/file/yitt3svx0m5lnbi/Star_Platinum.zip/file)
- Killer Queen (Diamond is Unbreakable): 32 hiệu ứng — click kíp nổ và Bites the Dust thu lại sắc nét hơn bản cũ, tiếng lăn Sheer Heart Attack cắt để lặp vô hạn, chém, whoosh, âm màn hình chỉ số stand, tiếng bong bóng, 6 tiếng nổ. Ghi chú: các câu thoại và tiếng mèo "chỉ làm sạch ở mức tối thiểu nhạc" (nghĩa là còn nhạc nhẹ). MediaFire "Killer Queen.zip" 25,26 MB — [Video](https://www.youtube.com/watch?v=EDFeJOscsWE), [MediaFire](https://www.mediafire.com/file/0rytpwneput63yp/Killer_Queen.zip/file)
- Killer Queen Detonator (click): cắt từ trailer WB của arc Bites the Dust, "không có tiếng nền", kèm vài tiếng nổ không thuộc JoJo; file `Killer_Queen_Detonator_Sound.wav/.zip` trên rivierasoftware.net (zip phản hồi HTTP 200/206, wav không kết nối được) — [Video, 2016-12](https://www.youtube.com/watch?v=kqhxiTXDSX8)
- Bites the Dust (time loop): ghi từ tập cuối, cắt bỏ mọi câu thoại, kèm The Hand và một tiếng nổ Kira ngắn; có .wav và .mp3 trong `http://www.rivierasoftware.net/Bites_The_Dust.zip` (HEAD trả 200, 8.315.367 byte, kiểm tra 2026-11-21) — [Video, 2016-12](https://www.youtube.com/watch?v=JhctmaK-_Ws)
- The Hand: tiếng cào và tiếng xuất hiện lại, ghi từ tập cuối; MediaFire "The Hand.zip" 830,94 KB — [Video](https://www.youtube.com/watch?v=F4u4WE_RtJA), [MediaFire](https://www.mediafire.com/file/shzqzfauzh05vp5/The+Hand.zip/file)
- Time Skip (King Crimson): 4 tiếng từ tập 25 và 33 Golden Wind, có cả .wav và .mp3; MediaFire "Time Skips.zip" 1,3 MB — [Video](https://www.youtube.com/watch?v=Z53U8xZWLMM), [MediaFire](https://www.mediafire.com/file/1mxoscmzlthjcz2/Time_Skips.zip/file)
- Gold Experience: tiếng xuất hiện, 3 tiếng hoá sự sống, nhịp đấm (có file đấm lặp riêng), 3 tiếng nhấn cuối, và "có lẽ là cú muda không nhạc duy nhất của cả mùa" — [Video](https://www.youtube.com/watch?v=Rj7f7klkhZs); MediaFire https://www.mediafire.com/file/gzv5tqbb9yhqyjs/Gold_Experience.zip/file (chưa kiểm tra trạng thái)
- Gold Experience Requiem: 13 file, tiếng kích hoạt beatdown, mũi tên, nhấn xuất hiện, bass drop chậm, laser ngón tay, bóp méo thời gian/thực tại; muda rush còn nhạc nền một phần; "death loop" không dùng được vì lẫn tiếng Diavolo. MediaFire "GER.zip" 10,58 MB; tác giả ghi "đừng bán hay dùng kiếm tiền" nhưng cho dùng trong video, ghi nguồn là tuỳ chọn — [Video](https://www.youtube.com/watch?v=Slgviv4V_u8), [MediaFire](https://www.mediafire.com/file/s21p9mcks4bwhbk/GER.zip/file)
- Hamon / Battle Tendency: 52 file .wav độc lập (zap hamon, nạp hamon, clanker volley lặp, whoosh, impact, chuyển cảnh, đá đỏ Aja). MediaFire "Hamon.zip" 28,74 MB — [Video](https://www.youtube.com/watch?v=PgDqMAKswio), [MediaFire](https://www.mediafire.com/file/nhj481kvr6v1odp/Hamon.zip/file)
- Phantom Blood: 51 file .wav 32-bit 44.100 Hz (mặt nạ đá, hút máu, impact, whoosh, âm nhấn bí ẩn). MediaFire https://www.mediafire.com/file/ifpr2228dtboz6h/Phantom_Blood.zip/file (chưa kiểm tra trạng thái) — [Video](https://www.youtube.com/watch?v=pOQlhI8efjg)
- Scene Wipe/Zoom (âm chuyển cảnh/zoom khung stand dùng nhiều ở Diamond is Unbreakable): .wav, .mp3, .zip trên rivierasoftware.net (wav không kết nối được, zip trả 206) — [Video](https://www.youtube.com/watch?v=URKb7nVGsGE)
- Giấy phép/điều khoản: tác giả ghi "Feel free to use in your videos", ghi nguồn không bắt buộc, không bán — [GER video](https://www.youtube.com/watch?v=Slgviv4V_u8). Âm gốc thuộc về JoJo (David Production), nên nên coi là tài nguyên của fan, không phải bản quyền sạch.

**Kênh Passione Sound** (video SFX-only, không có link tải trong mô tả; chủ kênh có Discord https://discord.gg/N29MeamnyU):
- "Killer Queen [SFX Collection]", 3:27, 2023-05-08, có mốc: 0:00 summon/unsummon, 0:51 detonate, 1:00 boom, 1:24 Sheer Heart Attack, 1:59 combat, 2:18 stray cat, 2:44-2:58 Bites the Dust — [Video](https://www.youtube.com/watch?v=6XDD1u1bl_U). Mô tả ghi "một số âm lấy từ Cinematic Darkness".
- "King Crimson [SFX Collection]", 4:27, mốc: summon, Epitaph growls, Time Skip 1:22, bass 2:43, chặt tay Giorno 4:03; tác giả nói quên nguồn SFX, "hỏi trên Discord" — [Video](https://www.youtube.com/watch?v=soVZaff_5JQ)
- Sound design Tusk Act 3, Made in Heaven, White Snake, Kiss, C-Moon, Part 5 villains: đều ghi "SFX from Yasumasa Koyama", làm từ anime hoặc game All Star Battle (CyberConnect2) — [Tusk Act 3](https://www.youtube.com/watch?v=wrxxHnY2HZg), [Made in Heaven](https://www.youtube.com/watch?v=HY6jB5-LS50), [Part 5 villains](https://www.youtube.com/watch?v=sAq3VoEzmeg), [C-Moon](https://www.youtube.com/watch?v=wpx5X-QCGkE)
- Video đối chứng "Jotaro vs High DIO Sound Effects Only#2" (SFX-only, 297 nghìn lượt xem) — [Video](https://www.youtube.com/watch?v=sUmnKwt9uyA) (chưa đọc mô tả).

**Google Drive 853 file (Yasumasa Koyama)**
- Bài cộng đồng YouTube ngày 2019-09-27: "bạn muốn một đống SFX do sound designer JoJo Yasumasa Koyama dùng? đây là link tải" kèm link Google Drive (bị cắt, `...id=`); snippet tìm kiếm nói 853 file rip từ anime Koyama làm (JoJo, Fire Force, Dr. Stone), chưa phân loại, nhiều tên file vô nghĩa — [Bài đăng](https://www.youtube.com/post/UgzXlXbodIvSFS9FeHJ4AaABCQ). Con số 853 và "chưa phân loại" chỉ từ snippet của công cụ tìm kiếm; trang fetch được chỉ thấy câu mở đầu. Link Drive đầy đủ KHÔNG đọc được, có thể đã hết hạn.
- Reddit r/Samples (2020-05-04): một người chia sẻ bộ "JoJo sample pack" tự làm, có SFX và voice, link Google Drive — [Thread](https://www.reddit.com/r/Samples/comments/gddvaz/muda_muda_the_best_jojo_sample_pack_joins_the/) (Reddit chặn công cụ, chưa đọc).
- Reddit r/StardustCrusaders (2021-04-04): thread xin một SFX, có người dẫn Google Drive gom SFX nhiều anime — [Thread](https://www.reddit.com/r/StardustCrusaders/comments/mjnac7/i_need_help_to_get_a_sound_effect_i_really_like/) (chưa đọc).
- Việc nhiều kênh sound design ghi "SFX from Yasumasa Koyama" cho thấy Koyama là nguồn gốc bộ âm thanh được rip; xem bài đăng và các video Passione Sound ở trên.

### Inferences
- Combo thực dụng nhất để dựng: gói The World (summon, time stop), Time Skips, Killer Queen + Detonator + Bites the Dust, Star Platinum (đấm), Gold Experience/GER (muda rush), Hamon (zap/impact), The Hand, Scene Wipe: tất cả từ Spybreak001.
- "Isolated" ở đây nghĩa là người đăng tự cắt khoảng sạch trong tập; chính họ nêu các chỗ còn lẫn nhạc (muda rush GER, cú đấm, thoại Killer Queen), nên rush ORA/MUDA là chỗ yếu nhất.
- Quy mô của kho Spybreak001 là hàng trăm file wav 44.1 kHz, đủ cho video Short; gói rush nên nối từ whip + đấm nặng như tác giả hướng dẫn.

### Gaps
- Chưa tải thử nên chưa kiểm tra bitrate thật, độ sạch từng file, clipping.
- Link rivierasoftware.net: file `.wav` đơn lẻ không kết nối được (000) lúc kiểm tra, chỉ thấy `.zip` còn trả dữ liệu; MediaFire hiện trang tải bình thường nhưng chưa tải thật.
- Link Google Drive 853 file: không đọc được, không xác nhận còn sống.
- Không có gói Spybreak001 nào cho Steel Ball Run (Tusk, D4C, Spin), Bites the Dust bản mới, hay Part 4+ sau 2021.

## 3. Video YouTube/Bilibili tổng hợp JoJo SFX (nghe, không tải sẵn)

### Takeaway
Có nhiều video tổng hợp SFX Stand và "ゴゴゴ", nhưng hầu hết là video, không có link tải; yt-dlp có thể lấy audio nhưng đã bị trộn nhạc/âm lượng của người làm. Video "SFX Only" đáng tham khảo để biết âm nào sạch.

### Cited Findings
- "The Sound of Menace (ゴゴゴ) - Stardust Crusaders: Part 1", 2:18, kênh Jojo's Bizarre Sound Design, 2022-03-03: tổng hợp các tiếng ゴゴゴ của tập 1-24, "sound design by Yasumasa Koyama" — [Video](https://www.youtube.com/watch?v=Zgl4F9ThaNs)
- "Every JoJo's Main Villain Stand Sound Effects", 2:36, ProgMetalhead, 2020-04-12, 8,46 triệu lượt xem, không có mô tả — [Video](https://www.youtube.com/watch?v=h2rdM86M2QI)
- "Steel Ball Run OP 'SPIN' SFX Only Version (Fanmade)", 1:31, Jojo's Bizarre Sound Design, 2026-09-27, mô tả "Sound design by me" (là bản fan tự làm, không phải SFX gốc anime) — [Video](https://www.youtube.com/watch?v=Ssk1-AV2SAU)
- Sound design concept (video fan; ghi "SFX from Yasumasa Koyama", ghép lên cảnh khác) của kênh Jojo's Bizarre Sound Design: Tusk (2019-11-11) https://www.youtube.com/watch?v=qVPXkEkl1pw ; D4C (2019-09-19, hai bản có/không thoại) https://www.youtube.com/watch?v=oRhb5EfzUIs
- "Tusk Sound Design" của salesevent (2026-05-17), lấy cảm hứng từ GoneWelp; "Tusk Act 4 Beatdown SFX Redesign" https://www.youtube.com/watch?v=2N2ZusCvVI0 ; GoneWelp "TUSK STAND SOUND PROFILE" ghi nguồn SFX là Epidemic Sound và Artlist (tức không phải rip từ anime) — [salesevent](https://www.youtube.com/watch?v=k_FLp8Ro7Zw), [GoneWelp](https://www.youtube.com/watch?v=q1gqDpUFH0I)
- Kênh AnimeSoundeffects có "Hamon Sound Effect" (19 s, 2025-03-04, 3.065 lượt xem) — [Video](https://www.youtube.com/watch?v=HObCjp_17e8); kênh HeGe có "Hamon Sound Effect (JoJo's Bizarre Adventure)" 9 s — [Video](https://www.youtube.com/watch?v=0DNUP-Yc6uo)
- Bilibili: 「【JOJO】时间系替身 台词+音效素材」, uploader 木林MoRI (tag DIO, 绯红之王, 素材); trang không có mô tả và không có link tải — [BV1cf4y1d7ju](https://www.bilibili.com/video/BV1cf4y1d7ju/)
- Bilibili: 「jojo反派们替身技能音效（建议戴上耳机食用）」, uploader 封大爷瓦达西, ghi nguồn là kênh YouTube ProgMetalhead (tức bản đăng lại), không có link tải — [BV1SA411g7oa](https://www.bilibili.com/video/BV1SA411g7oa/)
- Video tìm kiếm cho Za Warudo nguyên bản: "ザ・ワールド" — [Dio Za Warudo (Empire064, 2,1 triệu lượt)](https://www.youtube.com/watch?v=NRBqnKjJ8AE); "The World Ultimate - stand sound effects" https://www.youtube.com/watch?v=qgoao58bwSA (là SFX tự làm cho tiểu thuyết Jorge Joestar, không phải anime).

### Inferences
- Với nhu cầu "đã tách": chỉ những video nào mô tả rõ "SFX only"/"isolated" mới đáng thử yt-dlp; các video "sound design concept" là bản fan nhào nặn, độ trung thành thấp.

### Gaps
- Chưa nghe nên chưa biết độ sạch của từng đoạn trong video tổng hợp.
- Chưa tìm được video JOJO音效/ジョジョ 効果音 dạng "tất cả hiệu ứng" có mô tả đầy đủ mốc thời gian ngoài 3 video trên.

## 4. Bản phát hành chính thức và rip từ game (The Sounds Resource)

### Takeaway
Không có bản phát hành chính thức nào tách riêng SFX anime. Rip từ game JoJo (arcade CPS-3, All-Star Battle, All-Star Battle R, Eyes of Heaven) có trên The Sounds Resource gồm tiếng đánh, SFX chung và giọng. Quan trọng: giọng và SFX Stand của All-Star Battle cùng gốc "Yasumasa Koyama" mà cộng đồng dùng, nhưng cần xác nhận lại từng file vì trang chặn công cụ.

### Cited Findings
- The Sounds Resource có trang cho JoJo arcade (Capcom CPS-3; 17 mục âm thanh chiến đấu/hệ thống) — [Arcade](https://sounds.spriters-resource.com/arcade/jojosbizarreadventure/)
- All-Star Battle R (PC): có SFX chiến đấu chung, gói SFX chiến đấu riêng và rip riêng theo nhân vật (DIO, Jotaro Kujo, Wonder of U...) — [ASBR PC](https://sounds.spriters-resource.com/pc_computer/jojosbizarreadventureallstarbattler/), ví dụ mục https://sounds.spriters-resource.com/pc_computer/jojosbizarreadventureallstarbattler/asset/444426/
- All-Star Battle (PS3): có SFX chiến đấu chung — [ASB PS3](https://sounds.spriters-resource.com/playstation_3/jojosbizarreadventureallstarbattle/), asset https://sounds.spriters-resource.com/playstation_3/jojosbizarreadventureallstarbattle/asset/433435/
- Eyes of Heaven (PS4): SFX nhóm Common/Menu, Generic Battle, Gimmicks, Minigames, Miscellaneous, Stages; giọng nhiều loại; người dùng Quasi-Detective ghi chú ngày 2021-02-11 là tiếng đánh/chịu đòn/chết đã có đầy đủ — [EoH](https://sounds.spriters-resource.com/playstation_4/jojosbizarreadventureeyesofheaven/). Spybreak001 dùng giọng Dio và Jotaro từ Eyes of Heaven (qua site này) cho gói của mình — [Star Platinum video](https://www.youtube.com/watch?v=-Zix94Ars2M)
- Thread The VG Resource lưu trữ: rip giọng roster gốc ASB (attack grunt, special move voice, hurt grunt, extras) — [VG Resource](https://archive.vg-resource.com/thread-31527.html)
- Kênh Passione Sound ghi SFX của Tusk/Made in Heaven lấy từ All Star Battle — [Tusk Act 3](https://www.youtube.com/watch?v=wrxxHnY2HZg)
- Công cụ fan cho ROM CPS-3 (không phải bản anime): StardustSoundPatcher — [GitHub](https://github.com/SaturnSH2x2/StardustSoundPatcher)
- archive.org không có bộ SFX JoJo riêng: chỉ có OST/OP ("Jojo's Bizarre Adventure OP 2" https://archive.org/details/jojosbizarreadventureop2 , "Great Days" https://archive.org/details/great-days-diamond-is-unbreakable ) và gói media 27,8 GB https://archive.org/details/JoJos_Bizzare_Adventure_2 (nội dung chưa kiểm chứng)
- Repo GitHub tìm thấy: không có kho SFX JoJo nào; chỉ có web soundboard lời thoại — [clemzouuu/Jojo-s-Bizarre-Adventure](https://github.com/clemzouuu/Jojo-s-Bizarre-Adventure)

### Inferences
- SFX trong game không đồng nghĩa với âm trong anime: nên dùng rip game làm nguồn giọng/tiếng đánh, rip anime của Spybreak001 cho âm Stand.
- Rip game có thể được dùng để bổ khuyết chỗ Spybreak001 không có (WRYYY, ORA/MUDA), nhưng cần kiểm chất lượng và điều khoản của The Sounds Resource.

### Gaps
- Sounds Resource trả 403 (Cloudflare) cho mọi công cụ nên chưa liệt kê được tên asset, định dạng, dung lượng hay nội dung từng gói; không xác nhận có asset SFX Stand cụ thể (Za Warudo, Killer Queen, Spin...).
- Không có đối chiếu cho "OST CD / Blu-ray extras / app soundboard chính thức chứa SFX tách riêng": không tìm thấy nguồn nào.
- Chưa tìm thấy rip SFX của game Steel Ball Run / anime Steel Ball Run 2026.

## 5. Chất lượng, và chỗ yếu theo từng hiệu ứng người xem hay nhận ra

### Takeaway
Spybreak001 là nguồn sạch nhất cho time stop, Bites the Dust, Killer Queen click, time skip, Hamon, Gold Experience. Chỗ yếu: ORA/MUDA rush, Tusk, D4C, Spin (Steel Ball Run), ゴゴゴ riêng, To Be Continued: không có bản isolated có link tải.

### Cited Findings (theo hiệu ứng)
- Time stop / Za Warudo + resume: gói The World (22 file) và bản Star Platinum TW 1 file — [mP4fkFjHoLM](https://www.youtube.com/watch?v=mP4fkFjHoLM), [tXD4GxrMDEA](https://www.youtube.com/watch?v=tXD4GxrMDEA); soundboard "Za warudo time stop louder" — [MyInstants](https://www.myinstants.com/en/instant/za-warudo-time-stop-louder-84545/)
- Killer Queen click: file detonator tách từ trailer WB, "zero background noise" — [kqhxiTXDSX8](https://www.youtube.com/watch?v=kqhxiTXDSX8); nổ: 6 biến thể trong gói Killer Queen — [EDFeJOscsWE](https://www.youtube.com/watch?v=EDFeJOscsWE)
- Bites the Dust: đã xoá lời thoại, wav+mp3 — [JhctmaK-_Ws](https://www.youtube.com/watch?v=JhctmaK-_Ws)
- ORA/MUDA rush: Star Platinum có 6 chuỗi ora (từ Eyes of Heaven, tức giọng game) và tác giả hướng dẫn tự dựng rush bằng cách lặp whip + đấm — [-Zix94Ars2M](https://www.youtube.com/watch?v=-Zix94Ars2M); Gold Experience có "muda beatdown không nhạc" duy nhất, GER rush còn nhạc một phần — [Rj7f7klkhZs](https://www.youtube.com/watch?v=Rj7f7klkhZs), [Slgviv4V_u8](https://www.youtube.com/watch?v=Slgviv4V_u8)
- King Crimson time skip: 4 tiếng wav+mp3 — [Z53U8xZWLMM](https://www.youtube.com/watch?v=Z53U8xZWLMM)
- Gold Experience Requiem: gói GER 13 file — [Slgviv4V_u8](https://www.youtube.com/watch?v=Slgviv4V_u8)
- Hamon: 52 file — [PgDqMAKswio](https://www.youtube.com/watch?v=PgDqMAKswio)
- ゴゴゴ menacing: chỉ có video tổng hợp để nghe, không link tải — [Zgl4F9ThaNs](https://www.youtube.com/watch?v=Zgl4F9ThaNs)
- To Be Continued: soundboard chỉ có Roundabout — [MyInstants](https://www.myinstants.com/en/instant/to-be-continued-short-roundabout-88137/)
- Steel Ball Spin, Tusk, D4C: không tìm thấy gói tải; chỉ có clip soundboard/Zedge và video sound design fan — [Zedge Steel Ball Spin](https://www.zedge.net/notification-sounds/61f2e053-b32f-4cc3-8a45-739a0fa918be), [Tusk concept](https://www.youtube.com/watch?v=qVPXkEkl1pw), [D4C concept](https://www.youtube.com/watch?v=oRhb5EfzUIs)

### Inferences
- Nếu cần Steel Ball Run (Spin, Tusk, D4C), phương án khả thi là tự tách từ tập anime hoặc dùng SFX tự làm; chưa có kho ready-made.
- Nguyên tắc dùng: ưu tiên .wav 44,1 kHz của Spybreak001; kiểm bằng tai trước khi dựng; ghi nguồn; vì âm gốc thuộc JoJo nên rủi ro bản quyền với video đăng công khai vẫn còn (ghi chú trong repo: video có clip anime dài từng bị claim).

### Gaps
- Chưa đo bitrate/clipping thật, chưa kiểm watermark hay tag giọng ở từng file vì không tải.
- Giấy phép: chỉ có lời nói của tác giả gói (dùng được cho video, không bán), không có xác nhận pháp lý.
