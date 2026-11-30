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
