# Đăng Odd Atlas (YouTube, một lần, đủ bước)

Công cụ API: `mcp__youtube-josie__*` (kênh Odd Atlas). Studio qua Claude in Chrome. Không thêm thẻ thanh toán. Hook `qc_gate_hook.py` chặn upload khi thiếu `QC.pass` khớp mp4 hoặc `USER_APPROVED` mới hơn mp4: đó là cổng có chủ đích, không lách.

## Chuỗi đăng

1. `upload_video`: mp4 gốc, `privacyStatus` public chỉ khi chủ kênh đã bảo đăng công khai, categoryId 27, `defaultLanguage` en-US, `containsSyntheticMedia: false`, `madeForKids: false`, không `thumbnailPath` (API thumbnail không thành bìa Shorts). Nếu lệnh bị ngắt, chạy `list_videos` trước, đừng upload lần hai.
2. `list_videos` xác nhận đúng một bản mới. Hạn mức: upload 1.600 + vài lệnh ghi 50; sau upload thì mọi lệnh ghi tiếp theo có thể báo "exceeded your quota" (reset 00:00 giờ Thái Bình Dương, khoảng 15:00 giờ Việt Nam). Gặp thì sang Studio, không thử lại API liên tục.
3. Studio (`list_connected_browsers`, rồi Chrome trên Mac). Mở `studio.youtube.com`, đọc avatar: phải là Odd Atlas (la bàn có dấu hỏi). Nếu đang là Chô li nói: bấm avatar (khoảng 1420,27) > "Chuyển đổi tài khoản" > mục "Odd Atlas" dưới tài khoản Google thứ hai.
4. Mở `studio.youtube.com/video/<id>/edit`, chờ 6 s.
   - Tiêu đề và mô tả là ô contenteditable: `form_input` báo "DIV is not supported". Làm: click vào ô (tiêu đề khoảng 540,150; mô tả 540,400), `key cmd+a`, `type` toàn văn. Dán mô tả nhiều dòng bằng một lệnh `type` được; kiểm lại bằng ảnh chụp.
   - Bìa: `find` "hidden input type=file", `file_upload` `<film>/thumbnail-9x16.jpg`, rồi Lưu (khoảng 1116,87). Chỉ tải khi video đã xử lý xong. Nếu hiện hộp "Cần thực hiện xác minh một lần", kênh chưa xác minh và đã hết lượt bìa trong ngày: dừng, bấm Hủy, nhờ chủ kênh vào `youtube.com/verify` (mã điện thoại là việc của họ, Rem không nhập). Kênh đã xác minh ngày 28/11 nên các phim sau tải bình thường.
   - Danh sách phát: cuộn xuống, bấm ô "Chọn" (386,403), tick "Geography Mysteries" (267,404), bấm Xong (543,702).
   - "Hiện thêm" (280,769), cuộn xuống: bỏ tick "Cho phép chèn địa điểm tự động" và "Bật tính năng tự động thêm khái niệm"; mục "Sử dụng AI" phải là "Không"; thêm tag vào ô Thẻ (nhập dấu phẩy sau mỗi thẻ). Lưu, chờ toast "Đã lưu thay đổi".
5. Phụ đề tiếng Anh của riêng mình (không tốn hạn mức API): `studio.youtube.com/video/<id>/translations`, di chuột lên dòng "Tiếng Anh (Hoa Kỳ)", bấm bút chì (khoảng 663,192; KHÔNG bấm thùng rác ngay bên cạnh, và không bấm "Tải xuống"), trong trình sửa bấm ⋮ (689,123) > "Tải tệp lên" > "Có thông tin thời gian" > Tiếp tục. `find` "hidden file input for subtitle upload" và `file_upload` vào ô nằm trong hộp "Chọn loại tệp phụ đề", đưa `<film>/build/captions.en.srt`, rồi bấm "Xuất bản" (1165,70). Kết quả: một dòng "Tiếng Anh" do mình tải, đứng cạnh dòng phụ đề tự động. Làm xong khi API còn hạn mức thì `captions.insert` cũng được (khoảng 400 đơn vị).
6. Tải lại trang chi tiết, kiểm tiêu đề, mô tả, bìa (thanh trái hiện đúng ảnh bìa), playlist, nhãn AI, hai ô tick. Đóng tab đã mở. Không đọc tin nhắn.
7. Ghi `<film>/UPLOADED.txt`: videoId, link, trạng thái, ngày, playlist, bìa, phụ đề, kết quả QC, mọi điều bất thường. Rồi `/ccf:updatespec`.

## Bẫy

- Studio quay về kênh Chô li nói khi mở tab mới: kiểm avatar mỗi lần.
- `videos.update` snippet thiếu `defaultAudioLanguage` sẽ reset về en-US, ở kênh này là đúng, nhưng vẫn gửi "en-US" cho rõ.
- Đăng lại nhiều lần trong một giờ làm mất tiếp cận: chỉ đăng lại khi sai dữ kiện hoặc hỏng nặng, một lần, xoá bản lỗi sau khi chủ kênh đồng ý.
- Bìa Shorts có thể bị khung tự động đè khi video xử lý xong: tải lại bìa, Lưu, tải lại trang kiểm.
