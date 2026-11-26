# Hướng dẫn cài đặt để video thread tới khán giả Việt (theo cách kênh Chô li nói đang làm)

Tờ này gom những thiết lập đã chạy ở kênh Chô li nói (YouTube) và áp cho kênh Phường Sợi Chỉ. Kênh Phường Sợi Chỉ chưa có id
trong ghi chú của Rem: điền id vào đây trước khi dùng `youtube-mcp`: ______. Tài khoản qhm.dev@gmail.com còn sở hữu kênh
"cobeanbone": tuyệt đối không đăng vào đó, và đầu mỗi phiên Studio phải bấm avatar kiểm tra đúng kênh (từng bị rơi về cobeanbone ba lần).

## A. Làm một lần cho cả kênh

1. Studio > Cài đặt > Kênh > Thông tin cơ bản: Quốc gia là Việt Nam, ngôn ngữ mặc định tiếng Việt, từ khoá kênh bằng tiếng Việt
   (threads, bình luận threads, chuyện đi làm, chuyện tình cảm). Mô tả kênh viết câu đủ chủ vị, không khẩu hiệu có dấu hai chấm.
2. Cài đặt nâng cao: đối tượng là "Không dành cho trẻ em"; đơn vị tiền tệ VND.
3. Cài đặt mặc định khi tải lên: ngôn ngữ video tiếng Việt, danh mục Giải trí (24), tắt chương tự động. Chân mô tả có sẵn dòng
   đăng ký và danh sách phát.
4. Chặn từ spam trong bình luận: sub chéo, nhà cái, tài xỉu, cá độ.
5. Danh sách phát theo chủ đề, mỗi video vào đúng một danh sách: chuyện đi làm, chuyện tình cảm và gia đình, chuyện học hành.
   Trang chủ kênh xếp các danh sách này trước, rồi tới video phổ biến.
6. Xác minh số điện thoại một lần (cần cho ảnh bìa tuỳ chỉnh, link bấm được trong mô tả và mục "Video có liên quan" của Short).
7. Không gắn thẻ thanh toán, không bật dùng thử nào trên tài khoản này.

## B. Làm với từng video (mỗi thư mục phim có sẵn `seo.md` và `thumb.jpg`)

1. Tiêu đề, mô tả, thẻ lấy từ `seo.md`. Thẻ lấy từ gợi ý tìm kiếm tiếng Việt của YouTube (`hl=vi&gl=VN`), nên khớp cụm người Việt gõ.
2. Gửi đủ ba tín hiệu ngôn ngữ: `defaultLanguage` là `vi`, `defaultAudioLanguage` là `vi` (cập nhật snippet mà thiếu trường này sẽ
   rơi về en-US), và phụ đề tiếng Việt (lời đọc trong `story.txt` đã sửa chính tả, dùng làm tệp phụ đề).
3. Ảnh bìa của Short không nhận từ API: sau khi tải lên, vào `studio.youtube.com/video/<id>/edit`, tải `thumb.jpg` lên ô ảnh bìa,
   bấm Lưu, tải lại trang để kiểm (từng bị YouTube tự đè bằng một khung giữa phim). `thumb.jpg` là khung 0 của phim.
4. Trong Hiện thêm: bỏ tick Địa điểm nổi bật, Tự động hiển thị khái niệm, chương tự động (API để bật sẵn). Tick "Xuất bản lên
   trang Kênh đăng ký và thông báo" nếu muốn báo cho người đăng ký.
5. Mục "Sử dụng AI": chủ kênh đã chốt ngày 31/10/2026 trả lời "Không" cho mọi video của kênh Chô li nói (`containsSyntheticMedia: false`).
   Video thread dùng giọng đọc tổng hợp, nên trước khi đăng chủ kênh tự cân nhắc xem câu hỏi khai báo của YouTube có áp vào không.
6. Thêm vào đúng một danh sách phát. Gắn "Video có liên quan" tới video dài mới nhất của kênh nếu kênh có video dài.
7. Ghim bình luận bằng câu hỏi trong `seo.md`, rồi trả lời bình luận trong giờ đầu sau khi đăng.

## C. Cách làm cho thuật toán đẩy tới người Việt

- Cả tiêu đề, mô tả, thẻ, phụ đề và giọng đọc đều tiếng Việt, không chen tiếng Anh dài. Nhắc tên bài đăng đang nóng (ví dụ Ngày
  Văn hoá 24/11) đúng lúc nó nóng: đăng trong 1 đến 3 ngày sau khi bài Threads nổi.
- Khung 0 là chính tấm thẻ bài đăng kèm dòng chủ đề: người lướt thấy câu chuyện ngay giây đầu. Giữ phim quanh 60 giây hoặc ngắn hơn:
  người xem kênh Chô li nói ở lại khoảng 35 đến 50 giây dù phim dài bao nhiêu, và Short 1 phút thắng.
- Đăng thưa và chất: một đến hai phim mỗi ngày, không dồn cả loạt trong một buổi. Thứ tự gợi ý cho lô hiện có: phim gắn Ngày
  Văn hoá trước (t33), rồi các bài mới nhất ngày 24/11 (t26, t28, t29, t30, t32), sau cùng bài cũ hơn (t34, t31, t27).
- Giờ đăng: chọn khung tối ở Việt Nam (19 đến 22 giờ) làm mốc thử, rồi chỉnh theo Studio > Phân tích > Đối tượng > "Khi người xem của
  bạn trực tuyến" sau khoảng mười phim. Con số này chưa đo trên kênh Phường Sợi Chỉ.
- Kiểm sau 48 giờ: lấy phân bố quốc gia bằng `call_api` (api analytics, `reports.query`, `ids: channel==MINE`, `dimensions: country`,
  `metrics: views`). Nếu Việt Nam dưới khoảng 90% thì soát lại ngôn ngữ tiêu đề, mô tả, thẻ, phụ đề và quốc gia của kênh.
- Facebook Reels hay Instagram Reels: dùng `meta-mcp`, chữ tiếng Việt; Reel Instagram dài hơn khoảng 40 giây qua API hay lỗi.

## D. Giữ kênh an toàn

- Chữ trên hình là bài của người khác: luôn giữ tên tài khoản trên thẻ và dòng nguồn trong mô tả; ai nhờ gỡ thì gỡ ngay.
- Nhạc là Kevin MacLeod (CC BY 4.0): dòng ghi công có sẵn trong `seo.md`; không dùng nhạc hãng đĩa.
- Không nhắc chuyện làm bằng AI trong nội dung, tiêu đề hay mô tả (quy ước chung của các kênh).
