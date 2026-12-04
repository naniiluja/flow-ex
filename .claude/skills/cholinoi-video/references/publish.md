# Đăng YouTube

Kênh "Chô li nói" (@cholinoi, UCNsXNTuvzwkMVYU6VHOdKKA), công cụ youtube-mcp (`mcp__youtube__*`). Cùng tài khoản Google
có kênh "cobeanbone": không bao giờ đăng lên đó, và Studio trên Mac hay tự quay về cobeanbone. Kênh tiếng Anh Josie dùng
`mcp__youtube-josie__*`. Không thêm thẻ thanh toán, không bật API tính phí.

Hook `qc_gate_hook.py` chặn upload khi không có `QC.pass` khớp đúng mp4 và `USER_APPROVED` mới hơn mp4. Đó là cổng có chủ
đích, không lách. Cờ `--owner-waive-*` chỉ dùng sau khi chủ kênh đồng ý trong chat, và ghi lời họ vào UPLOADED.txt.

## Chuẩn bị `seo.md`

- Tiêu đề < 60 ký tự, chứa từ khoá câu hook, kết "| JoJo Steel Ball Run tập N" hoặc "| JoJo phần N".
- Mô tả: hook 2-3 câu → câu hỏi bình luận → cảnh báo lộ truyện → nguồn → "Xem thêm" một video → 3 dòng ▶ playlist/đăng ký →
  một câu giới thiệu kênh → dòng © (Araki/Shueisha, David Production) + credit nhạc CC BY → hashtag (#JoJo
  #JoJosBizarreAdventure #<phần>). Mô tả cũng theo quy tắc viết (câu đủ, chạy check_script). Không nhắc AI.
- Từ khoá: YouTube autocomplete + `yt-dlp --flat-playlist -j "ytsearch25:<q>"`.

## Chuỗi đăng (làm một lần, đủ bước)

1. `upload_video`: file mp4 gốc, `containsSyntheticMedia: false`, category 24, ngôn ngữ vi, `defaultAudioLanguage: "vi"`.
   Nếu lệnh bị ngắt giữa chừng, nó có thể đã đi: `list_videos` trước, đừng upload lần hai.
2. `list_videos` xác nhận đúng một bản mới.
3. Playlist đúng chủ đề (thêm bằng `call_api` `playlistItems.insert`, không cần Studio; mỗi video một playlist): SBR PLWKDI3NOKOes; Araki quên PLBSTVLM6x2K4; Fandom nhớ sai
   PLNcQ9gwP6e5s; phần 3-5 PLFTCp8tZ7V14; truyền thuyết đô thị PLFqFBjlhnYCE; phần 6 PLCrrAl9OuqTQ; Meme Humanity
   PLJ3p0dowlNTs.
4. Studio qua Claude in Chrome (`list_connected_browsers` trước, phải là Chrome trên Mac):
   - Mở `studio.youtube.com/video/<id>/edit`, kiểm avatar là Chô li nói (không phải cobeanbone, nếu sai thì Chuyển đổi tài khoản).
   - Bìa Short: API thumbnail KHÔNG thành bìa Shorts. Hover hình thu nhỏ, bấm ⋮, `find` "input type=file" rồi `file_upload`
     thumbnail-9x16.jpg, không bấm "Thay đổi" (mở hộp chọn file hệ thống). Bìa có thể bị khung tự động đè khi video xử lý
     xong (Short Lucia 24/11: bìa bị khung meme đè): upload bìa lần hai khi hình thu nhỏ bên trái hiện thời lượng, Lưu, tải lại kiểm.
   - Khi có video dài mới, chủ kênh cũng muốn Short đăng ngày hôm trước đổi sang nó (23/11: Short Erina đổi từ Short "ngồi trên đầu DIO" sang "Trọn đời Kira"): sửa trong Studio, tải lại kiểm.
   - Đổi hàng loạt (24/11, 44 Short sang "Nhật ký của DIO"): API không đặt được "Video có liên quan" của Short, chỉ làm qua Studio.
     Một lượt mỗi video: `navigate` tới `/edit`, chờ 6 s, bấm ô "Video có liên quan" (khoảng 1010,795 ở cửa sổ 1456x838), CHỜ 2 s cho hộp
     chọn mở rồi mới bấm thẻ, bấm thẻ video dài, chờ 1 s, bấm Lưu (1117,87), chờ 3 s, `zoom` vào ô và đọc tên (thẻ sáng
     "Nhật ký của DIO…" là đạt, thẻ mờ tên cũ là bấm hụt, làm lại). Bỏ chờ 2 s thì thẻ bị bấm trước khi hộp mở (6/20 lượt hụt).
     Short có mô tả dài (2:22) đẩy ô xuống dưới: cuộn xuống rồi mới bấm; vị trí thẻ trong hộp chọn xếp theo video mới nhất nên đổi mỗi
     lần có video mới, chụp hộp chọn một lần trước khi chạy vòng.
   - Chạy lô (27/11, 49 Short sang "Stand mạnh mà dính điểm yếu ngớ ngẩn"): gom 5-6 video vào MỘT `browser_batch` (navigate, chờ 6 s, bấm ô,
     chờ 3 s, bấm thẻ đầu tiên (408,275), chờ 1 s, Lưu, chờ 2 s, `screenshot` scale 0.3); toast "Đã lưu thay đổi" ở đáy ảnh và nút
     Lưu mờ là đạt. Chờ 2 s sau khi bấm ô vẫn hụt 1/3 lượt, 3 s thì không. Short có hàng "Tên tệp" ở cột phải (video đăng bằng file, vd
     Funny Valentine) đẩy ô xuống dưới màn hình: không có toast, Lưu mờ ngay từ đầu; cuộn xuống 5 nấc, ô nằm ở (1010,405), làm lại.
     Danh sách Short: `playlistItems.list` của kênh (uploads `UU…`) rồi `videos.list` lấy `duration` ≤ 3 phút; video dài giữ nguyên.
- "Video có liên quan": video DÀI MỚI NHẤT của kênh, dù khác chủ đề (chủ kênh 2026-11-22: kéo tương tác cho video dài;
     tra `list_videos` + `contentDetails.duration` > 3 phút) (picker rỗng là đang ở kênh cobeanbone hoặc kênh chưa xác minh; ô tìm nuốt
     ký tự đầu).
   - Mô tả cũng phải trỏ về video dài mới (chủ kênh 2026-11-30, "trỏ hết mọi thứ vào video dài mới"): mọi dòng "▶ Video dài mới: …" của Short và mọi dòng "Xem thêm: …" của video dài đổi sang tên và link video mới; dòng link tới video dài cũ khác xoá (video private cũng vậy). Studio sửa hàng loạt chỉ có chèn đầu, chèn cuối, thay cả, xoá, KHÔNG có tìm-thay-thế, nên dùng `videos.list` (part snippet) lấy mô tả, tính mô tả mới bằng script rồi `update_video` từng video (giữ nguyên tag, danh mục, ngôn ngữ). Xong thì `videos.list` đọc lại và so từng chữ: có video đọc lại còn nội dung cũ, gửi lại một lần là xong.
   - Hiện thêm: bỏ tick "Cho phép chèn địa điểm tự động" và "Bật tính năng tự động thêm khái niệm"; video dài thì tick
     "Xuất bản lên trang Kênh đăng ký và thông báo".
   - Lưu, tải lại trang, kiểm cả ba thứ còn giữ. Đóng tab đã mở. Không đọc Messenger/tin nhắn.
5. `UPLOADED.txt`: videoId + link, kênh, trạng thái, ngày, playlist, video liên quan, bìa, giọng, kết quả QC, mọi điều bất
   thường.

## Bẫy

- `videos.update` snippet thiếu `defaultAudioLanguage` sẽ reset về en-US: luôn gửi "vi".
- Đăng lại nhiều lần trong một giờ làm mất tiếp cận (Sky High 4 bản, bản cuối 10 lượt xem). Chỉ đăng lại khi sai dữ kiện
  hoặc hỏng nặng, một lần, xoá bản lỗi. Short ì có thể đặt riêng tư rồi đăng lại cùng mp4 với tiêu đề mới (chủ kênh yêu cầu).
- Short > 60 s có footage: sau khi đăng vào Studio xem claim/chặn và báo.
- Kênh Josie mới: quá ~8 upload/24 h thì bị chặn upload.
- Màn hình kết video dài: các ô chỉ nằm trong y≈141-916 (khung 1080), dùng "Lấy màn hình kết thúc của video gần đây nhất"
  khi bố cục khớp (DIO 24/11: mẫu này ra đúng ô video + vòng đăng ký ở 21:53:28-22:08:27, Lưu là xong; nó gắn video dài
  cũ trước đó, đổi ô video nếu muốn trỏ chỗ khác); thời điểm gõ dạng m:ss:ff (khung hình). Ô video phóng tối đa ~44,8% bề ngang (860 px ở khung 1920),
  vòng đăng ký cỡ cố định ~296 px: vẽ khung chờ trong `end_card()` không lớn hơn hai cỡ này. Căn ô bằng cách đo
  `ytve-endscreen-editor-preview-overlay-item` qua DOM (tỉ lệ = bề ngang thẻ video xem trước / 1920) rồi kéo thả.

## Màn hình kết thúc video dài (Studio, 27/11/2026)

- Mở `studio.youtube.com/video/<id>/editor`, chờ 6 s, bấm dòng "Màn hình kết thúc" (khoảng 320,294 ở cửa sổ 1402x840), bấm "Áp dụng mẫu" ở menu hiện ra (khoảng 810,300), bấm mẫu "Lấy màn hình kết thúc của video gần đây nhất" (330,215), kiểm khung thời gian khớp thẻ kết 15 s (video 315 s: 5:00:13 đến 5:15:12), bấm Lưu (1322,82). Lưu xong dòng đổi thành "Chỉnh sửa" và đường thời gian hiện hai ô Đăng ký và Video.
- Trang chi tiết: "Hiện chế độ cài đặt nâng cao" nằm dưới cùng (`find` rồi `scroll_to`); ô địa điểm tự động và khái niệm tự động bấm bỏ tick, Lưu, tải lại để kiểm; "Xuất bản lên trang Kênh đăng ký" đã tick sẵn và bị khoá.
- Video trả lời bình luận: sau khi đăng, `commentThreads.list` (`videoId`, `searchTerms`) lấy id bình luận gốc, rồi `comments.insert` với `parentId` và link video mới trong giọng trả lời của chủ kênh.

## Studio cho Short mới đăng (làm một lượt, 27/11/2026, cửa sổ 1402x840)

- `list_videos` có thể chưa hiện bản mới ngay sau `upload_video` (trễ vài phút): xác nhận bằng `videos.list` (`id`), đọc `status.uploadStatus` = processed, `licensedContent` và `hasCustomThumbnail`.
- Mở `/edit`, chờ 6 s. Ô "Video có liên quan" ở (1000,765): bấm, chờ 3 s, thẻ đầu tiên (393,262) là video mới nhất của kênh (kiểm tên), rồi Lưu (1075,83).
- Cuộn 10 nấc, bấm "Hiện thêm" (270,774), cuộn thêm 15 nấc: ô "Cho phép chèn địa điểm tự động" (243,397) và "Bật tính năng tự động thêm khái niệm" (243,503), bấm bỏ tick, Lưu.
- Bìa: chỉ tải khi video đã xử lý xong (hàng hình thu nhỏ đã hiện ảnh, trước đó thì trống); `find` "hidden input type=file" lấy ref rồi `file_upload` `thumbnail-9x16.jpg`, Lưu. Tải lại trang, kiểm bìa, ô liên quan và hai ô tick còn giữ, rồi đóng tab.

## Bài học đăng "21 Stand phá luật Stand" (29/11/2026)

- Video dài không có ô "Video có liên quan" (chỉ Short có); video dài chỉ cần playlist, bỏ hai ô tick, màn hình kết thúc.
- Ô giờ của màn hình kết thúc chỉ nhận khi bấm ba lần, `cmd+a`, gõ `13:31:22`, `Return` (gõ sau một cú bấm thì thành giờ sai). Mẫu "Lấy màn hình kết thúc của video gần đây nhất" đặt ô Đăng ký, ô Video 15 s; thu ngắn cả hai về đúng 8 s của thẻ kết (video 13:40: 13:31:22 tới 13:39:21), ô Video chọn "Video đã tải lên gần đây nhất" thay vì video cố định cũ.
- Chủ kênh dặn "dẫn toàn bộ Short về video dài mới" mỗi khi có video dài mới: lấy danh sách bằng `playlistItems.list` kênh `UU…` + `videos.list` (`duration` ≤ 3 phút; 29/11 có 50 Short trên 65 video). Mỗi video: `navigate`, chờ 8 s, bấm ô liên quan (1010,795), chờ 5 s (picker tải chậm), bấm thẻ đầu (408,243, là video dài mới nhất), Lưu (1117,87), `zoom` vùng (870,740,1180,838) đọc tên. Tối đa 5 video mỗi `browser_batch` (8 video bị quá thời gian). Lượt hụt gặp ở ô nằm thấp hơn (mô tả dài): thử (1010,798) hoặc cuộn 5 nấc rồi ô ở (1010,405). Soát cuối bằng tải lại từng video, không tin ảnh toast nhỏ.

## Bài học đăng "Mười phút hiểu phần 7" (30/11/2026)

- Mẫu "Lấy màn hình kết thúc của video gần đây nhất" tự đặt cả ô Đăng ký lẫn ô Video vào 8 giây cuối (video 10:39: 10:31:08 tới 10:39:07, ô Video là "Video đã tải lên gần đây nhất"); chỉ cần kiểm và Lưu. Studio chỉ bật ô này khi video đã xử lý xong (hình thu nhỏ hiện thời lượng).
- Dẫn Short về video dài mới, lô 5 video: chờ 5 s sau khi bấm ô liên quan (3 s hụt 1/50, 5 s hụt 1/45), phóng vùng (560,700,1140,840) sau Lưu để đọc cả toast "Đã lưu thay đổi" và tên video; video nào ô vẫn hiện tên cũ thì làm lại với chờ 7 s. Short đăng bằng file (có hàng "Tên tệp", như Funny Valentine) đẩy ô xuống: cuộn 5 nấc, ô ở (1000,390); lô tự động bấm trượt mà Lưu vẫn mờ nên không đổi nhầm gì.
- Nhớ kiểm sau cùng: tải lại một vài video (đầu lô, video làm lại, video mô tả dài, video có "Tên tệp") và đọc ô liên quan, không chỉ tin toast.

## Bài học đăng Short glitch Johnny (30/11/2026)

- Chủ kênh nói "đăng đi" khi biết bản có khoảng đen cố ý: `qc_video.py … --allow-black` rồi ghi `USER_APPROVED` kèm lời đó; khoảng đen là chủ ý nên không dùng `--owner-waive-*`.
- Cửa sổ Chrome có thể là 1456x838 (không phải 1402x840): chụp màn hình trước khi bấm theo toạ độ cũ. Sau `upload_video` thì playlist, Video liên quan (thẻ đầu tiên, chờ 5 s) và bỏ hai tick làm được ngay; bìa chỉ tải khi hình thu nhỏ bên trái hết xám (xử lý xong): `find` "hidden input type=file" lấy ref, `file_upload`, Lưu. `navigate` báo "Leave site?" nghĩa là chưa lưu: chụp lại, nút Lưu mờ mới tải lại.
- Nhạc lấy từ video người khác (Bilibili) thì ghi credit trong mô tả và báo chủ kênh nguy cơ Content ID; cột "Thông báo" lúc mới đăng còn trống, xem lại sau khi xử lý xong.

## Bài học đăng "Nếu Jotaro gia nhập Passione" (1/12/2026, video dài dựng lại MAD của kênh khác)

- Thứ tự an toàn khi toàn bộ hình và tiếng là của người khác: `upload_video` ở chế độ riêng tư (kèm bìa), playlist, Studio (bỏ hai tick, màn hình kết thúc), đọc tab "Thông báo xác nhận quyền" của video, rồi `update_video` sang công khai. Video riêng tư vẫn cho làm đủ chuỗi Studio khi hình thu nhỏ đã hiện thời lượng.
- Khi chủ kênh chưa nói số "Nhớ sai #N" thì tiêu đề không có "#N" (hai video dài trước kết bằng "| JoJo"), và không để chữ giữ chỗ trong tiêu đề. Mô tả vẫn ghi nguồn MAD (kênh, link), "Chô li chỉ dịch, bình và dựng lại", không viết "đã xin phép" khi chưa được phép.
- Mẫu màn hình kết thúc cho video 6:58 tự đặt ô Đăng ký và ô "Video đã tải lên gần đây nhất" vào 6:49:17 tới 6:57:16; chỉ cần kiểm và Lưu. Chrome Mac có cửa sổ 1483x812: chụp màn hình trước khi bấm theo toạ độ.
- Bản xem trước gửi điện thoại: bản 720p của video 7 phút nặng 84 MB, vượt giới hạn 30 MiB của `SendUserFile`; nén `ffmpeg -vf scale=960:540 -c:v libx264 -preset slow -b:v 380k -maxrate 450k -bufsize 900k -c:a aac -b:a 80k` ra 18 MB.
- Việc "dẫn toàn bộ Short về video dài mới" CHƯA làm cho video này: video dài này có rủi ro claim, nên hỏi chủ kênh sau khi xem tab bản quyền vài ngày.

## Bài học Short what-if B.I.G vs Made in Heaven (1/12/2026)

- Chủ kênh nói "cook cả video" = chạy hết chuỗi (tải footage còn thiếu, dựng, giọng, QC, bìa) rồi dừng ở "đăng đi" mới upload; tải clip YouTube bằng `yt-dlp -f "bv*[vcodec^=avc1][height<=1080]+ba[ext=m4a]"` vì bản AV1 mà `ffbin` không giải mã được (báo "Missing Sequence Header").
- Hộp "Video có liên quan": lần bấm đầu có thể tự chọn thẻ đầu (video dài mới nhất) khi hộp vừa tải xong; luôn `screenshot` đọc tên trước khi Lưu. "Leave site?" lúc `navigate` nghĩa là Lưu chưa xong: chụp lại, chờ nút Lưu mờ rồi mới tải lại.
- Video dài mới nhất ("Nếu Jotaro gia nhập Passione") đang chờ xem bản quyền nên Short này trỏ tới "Mười phút hiểu phần 7" cả trong mô tả lẫn ô liên quan; đổi sang video mới sau khi chủ kênh duyệt.

## Bài học đăng review truyện fan "JoJo Go Legend" (2/12/2026)

- Chủ kênh nói "post đi" + "chốt v5" trong cùng một tin: coi là đồng ý, ghi lời đó vào `USER_APPROVED` rồi chạy hết chuỗi. `upload_video` nhận cả `thumbnailPath` và `privacyStatus: public` (video dài không có rủi ro claim); bìa API có tác dụng với video dài (Short mới cần Studio).
- Mốc "Chương" trong mô tả lấy từ `build/words.json`: tìm cụm đầu mỗi đoạn Gemini viết, đổi giây sang m:ss; mốc đầu phải là 0:00.
- Chuỗi Studio chạy được trọn trong một lượt sau khi hình thu nhỏ hiện thời lượng: `/edit` → `find` "Hiện chế độ cài đặt nâng cao" → bấm → cuộn 15 nấc → hai ô tick ở (227,427) và (227,527) (cửa sổ 1408x840) → Lưu (1002,78). `/editor` → "Màn hình kết thúc" (297,277) → "Áp dụng mẫu" (807,280) → mẫu "video gần đây nhất" (278,202) → Lưu (1334,76); mẫu đặt ô Đăng ký và ô Video vào 8 giây cuối (15:57:10 tới 16:05:09 cho video 16:06). Tải lại `/edit` kiểm cả bìa, playlist, hai tick.
- Chưa có playlist đúng chủ đề cho "review truyện fan": đã xếp vào "Fandom JoJo nhớ sai"; nếu có thêm review truyện fan thì tạo playlist riêng.

## Bài học đăng "Nếu đội phần 3 chạy Steel Ball Run" (4/12/2026, Chrome Mac 1512x805)

- Chủ kênh nói "đăng đi" ngay sau khi gỡ `/goal` (hook Stop của goal đòi xác nhận chủ kênh nên không thể thoả khi ông đang ngủ): chỉ khi đó mới ghi `USER_APPROVED` kèm lời đó, rồi chạy cả chuỗi. `upload_video` nhận luôn `thumbnailPath` và `privacyStatus: public`, thêm playlist bằng `playlistItems.insert`.
- Màn hình kết thúc: lần này "Áp dụng mẫu" mở bảng bố cục (không có mẫu "video gần đây nhất", "Nhập từ video" trả danh sách rỗng). Chọn bố cục "1 video, 1 đăng ký" (318,208), bấm từng thành phần trên đường thời gian (Đăng ký 1476,538; Video 1475,560), sửa giờ bắt đầu về mốc thẻ kết (ba lần bấm ô, `cmd+a`, gõ `11:02:22`, Return; mốc lấy từ `build/audio.json` khoá `endcard` đổi sang mm:ss:khung ở 30 fps) với giờ cuối = độ dài video, ô Video chọn "Video đã tải lên gần đây nhất" (238,228), Lưu (1436,77). Đọc lại giờ từng ô trước khi Lưu: lần gõ đầu có thể không ăn.
- `/edit`: bấm `find` "Hiện chế độ cài đặt nâng cao", cuộn tới "Hiện thêm", hai ô tick địa điểm (233,379) và khái niệm (233,481) sau khi cuộn 5 nấc, Lưu (1034,79). Tải lại `/edit` kiểm bìa, playlist, hai ô đã bỏ tick.
- Tab `/copyright` ngay sau khi đăng báo không có thông báo, nhưng bản HD xử lý xong mới có kết quả đủ: xem lại sau.

## Bản quyền nhạc và thẻ sản phẩm của video dài (Joseph, 4/12/2026)

- Thứ tự cho video dài dùng nhạc CC BY: upload riêng tư, `/claims` (hiện "Đang chờ bước kiểm tra hoàn tất" vài phút), chỉ khi tab ghi "Không tìm thấy nội dung có bản quyền" mới gắn thẻ sản phẩm, rồi công khai bằng `update_video`. Một bài bị xác nhận (Convergence của Scott Buckley, Sentric Music Publishing, loại giai điệu, 3:55-5:11) làm Studio tắt mua sắm cả video: mục Sản phẩm biến mất và hộp gắn thẻ báo "Không thể gắn thẻ cho sản phẩm". Bốn cách Studio đưa ra (xóa bài, thay bài, cắt đoạn, phản đối) đều sửa video hoặc nộp đơn thay chủ kênh: chủ kênh đã chọn xoá và dựng lại, không chọn cách nào trong Studio.
- Sửa nhanh: thay tên bài trong `CUES` của `tools/audio.py` (sed macOS cần `-i ''`), chạy lại `audio.py` rồi `mux.sh` (hình không đổi, bỏ qua `render.py`), cắt lại tờ khung (`tools/vsheet.py <mp4> final 0 <độ dài> <độ dài/70>` rồi chép `build/sheets/final_1.jpg` thành `final-contact-sheet.jpg`), chạy lại `qc_video.py`. Hook QC chặn upload nếu `QC.pass` cũ hơn mp4. Chỉ dùng `--owner-waive-pauses` khi chủ kênh đã nói OK cho đúng cờ đó và giọng không đổi. Penumbra (Scott Buckley) qua kiểm tra sạch; mọi bài mới của Scott Buckley vẫn phải qua tab `/claims`.
- Xoá video qua `call_api videos.delete` cần `confirmDestructive: true`; chỉ gọi sau khi chủ kênh đã nói rõ "xoá".
- Gắn thẻ video dài: `/edit` → bấm bút `ytcp-icon-button[aria-label="Chỉnh sửa sản phẩm"]` → chờ 9 s → bấm lần lượt bốn `ytcp-icon-button[aria-label="Gắn thẻ"]` (cách nhau 1,2 s) → "Tiếp theo" (1060,670) → bước mốc thời gian bỏ trống, "Xong" (1071,670) → `ytcp-button#save`. Tải lại: hàng chip "4 sản phẩm được gắn thẻ" xuất hiện dưới mô tả.
- Bật kiếm tiền cho một video: `/monetization/ads` → hộp thả (383,257) → "Bật" (248,260) → nút đổi thành "Tiếp" (508,340) → biểu mẫu "Thông tin về video": mở "Bạo lực" (600,455), chọn ô đầu (410,514) → "Gửi" (1076,769) → "Lưu" (941,131). Trạng thái sau khi tải lại là "Đang kiểm tra", chưa phải "Bật".
- Mô tả video dài có khối link Shopee affiliate (link `s.shopee.vn` đã duyệt, câu "Chô li có nhận hoa hồng nếu bạn mua qua link", "Chô li chưa tự dùng") chèn ngay sau đoạn tóm tắt; thẻ sản phẩm YouTube và link trong mô tả dùng cùng bốn món.
- `list_connected_browsers` có thể đánh dấu máy Windows là `inUse`: gọi `select_browser` với `deviceId` của máy macOS trước khi chạm Studio.
- Chủ kênh (4/12/2026, Joseph): "đăng lại" nghĩa là XOÁ bản cũ trước (`videos.delete` + `confirmDestructive`), đổi tít chưa dùng, rồi upload CÔNG KHAI ngay. "Hẹn giờ đăng" là hẹn Claude đăng đúng giờ (`CronCreate` một lần, giờ máy +07, phiên phải còn mở), KHÔNG dùng `publishAt` của YouTube và không để riêng tư rồi chuyển công khai sau (chủ kênh: như vậy "sẽ flop"). Chuỗi Studio (playlist, bỏ hai tick, thẻ sản phẩm, màn hình kết thúc, kiếm tiền, tab `/claims`) chạy sau khi upload.

## Short trả lời bình luận: chuỗi đã chạy (Love Train vs Wonder of U, 4/12/2026)

- Thẻ bình luận: Chrome mở `youtube.com/watch?v=<video>&lc=<commentId>` (bình luận lên đầu, giao diện tối), cuộn 8 nấc, `zoom` đúng vùng bình luận với `save_to_disk`, cắt bỏ dòng "Bình luận nổi bật" và hàng "phản hồi". Ảnh 1568 px quá nhỏ cho khung dọc: `render.py` trượt cửa sổ 800 px từ trái sang phải trong lúc đọc câu mở đầu.
- `timing_vbee.py` lấy chữ hiển thị từ `story.md` bỏ dòng đầu: mọi ghi chú (ai viết, ai dặn) để ở `FACTCHECK.md`, không để trong `story.md`, nếu không `words.json` mang chữ ghi chú và `check_pauses` cờ giả.
- Studio của Short sau khi xử lý xong: "Video có liên quan" nằm cột phải (`find` rồi `scroll_to`, bấm (1010,446), thẻ đầu (432,290) là video dài mới nhất, Lưu (1036,80)). Bìa: `find` "file input", `file_upload` ref đó với `thumbnail-9x16.jpg`, rồi Lưu. Thẻ sản phẩm Short không có bước mốc thời gian: hai nút "Gắn thẻ" đầu (Lenovo, Vention), Xong (1072,733), `ytcp-button#save`.
- Chủ kênh có thể đã trả lời bình luận từ trước: đọc `comments.list` với `parentId` trước khi nháp phản hồi kèm link, và đưa nháp duyệt, không tự đăng.

## Đổi hàng loạt "Video có liên quan" sang video dài mới (4/12/2026, 62 Short)

Bước cuối bắt buộc của mọi lần đăng video dài (chủ kênh: "sau này đăng video dài thì mặc định các short sẽ dẫn vào video mới"). Danh sách video lấy bằng `playlistItems.list` trên playlist uploads (`channels.list mine contentDetails`), vì `list_videos` chỉ trả 50 video gần nhất. Mỗi video: mở `studio.youtube.com/video/<id>/edit`, chờ 5 s, rồi chạy một đoạn JS có chờ điều kiện (poll 0,5 s, không dùng `sleep` cố định): đợi `#linked-video-editor-link`, nếu chữ đã chứa tên video dài thì bỏ qua, bấm nó, đợi `ytcp-video-pick-dialog-contents ytcp-entity-card` có thẻ bắt đầu bằng tiêu đề video dài, bấm thẻ, đợi 1,2 s, bấm `ytcp-button#save` nếu chưa `disabled`, đọc lại ô. Trả chuỗi ngắn (`ok`, `already`, `no-trigger`, `no-card`, `unset`); trả cả đoạn DOM dài thì bộ lọc đầu ra chặn. Video dài không có ô này nên ra `no-trigger` (khỏi phải phân loại trước). Chờ cố định 3 s từng cho `no-card` vì hộp chọn tải chậm. `browser_batch` 4 đến 5 video mỗi lượt (khoảng 80 đến 100 s), không dài hơn.
Bẫy: thẻ đầu tiên trong hộp chọn là Short mới nhất, nên chọn thẻ theo tiêu đề, không theo vị trí.

## Kiểm nhạc khi chọn, không chỉ sau khi upload (chủ kênh, 4/12/2026)

"Nhớ sau này check nhạc thì check bản quyền": lúc chọn bài cho `audio.py`, tra giấy phép và dấu hiệu bài bị claim (Content ID) rồi ghi vào `CREDITS.md`; ưu tiên bài từng qua tab `/claims` sạch (Penumbra). Tab claims sau upload vẫn là lớp kiểm thứ hai.

## Giỏ hàng và link Shopee là bước mặc định của mọi video mới (chủ kênh, 4/12/2026)

Chủ kênh: "nhớ thêm giỏ hàng hay link shopee mỗi khi có video mới". Cùng lượt Studio với playlist, bìa và video liên quan: Short gắn 2 thẻ sản phẩm (Lenovo ThinkPlus LE208 + Vention XGY40); video dài gắn 4 thẻ và thêm khối link Shopee affiliate sau đoạn mô tả đầu với Sub_id kế tiếp (v08 trở đi, `Sub_id1=yt`), kèm câu "Chô li chưa tự dùng nên không chấm điểm thay bạn". Mô tả Short hiện chỉ có thẻ giỏ hàng, không có link Shopee; muốn thêm link vào mô tả Short thì chủ kênh phải nói. Tải lại trang sửa và xác nhận thẻ còn trước khi công khai. Bẫy: danh sách sản phẩm tải chậm và bố cục dịch xuống sau lần bấm đầu, chụp màn hình giữa hai lần bấm "+".
