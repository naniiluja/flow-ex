# Quy trình thao tác gắn link Shopee affiliate vào video và Short YouTube (cho agent duyệt web)

Ghi chú nghiên cứu ngày 2026-12-01. Không đăng nhập, không thao tác trình duyệt. Nhãn tiếng Việt chỉ ghi khi trang nguồn nêu đúng chữ; chỗ không xác minh được ghi ở mục Gaps. Cần phân biệt HAI cơ chế khác nhau, nguồn trộn lẫn chúng:
(A) link Shopee Affiliate dán vào mô tả, bình luận ghim (tạo ở affiliate.shopee.vn);
(B) YouTube Shopping: gắn thẻ sản phẩm ngay trong YouTube Studio hoặc ứng dụng YouTube, không dán link.

## 1. Cổng Shopee Affiliate: đăng nhập, tìm sản phẩm, tạo link, sub_id, link rút gọn, xem hoa hồng, báo cáo

### Takeaway
Trên web, vào affiliate.shopee.vn, tìm sản phẩm ở mục Hoa hồng, rồi dùng "Custom link" (affiliate.shopee.vn/offer/custom_link): dán link gốc, điền Sub_id tuỳ chọn, bấm "Lấy link". Theo dõi bằng "Báo cáo click" và "Báo cáo chuyển đổi". Chưa tìm thấy nguồn chính thức mô tả nút "Link nhanh" hay bộ lọc theo ngành hàng/hoa hồng chi tiết.

### Cited Findings
- Cổng web là `affiliate.shopee.vn/dashboard`; trong app Shopee đi "Tôi" rồi "Shopee Tiếp Thị Liên Kết". — [Trung tâm trợ giúp Shopee VN](https://help.shopee.vn/portal/10/article/152867)
- Menu web theo trợ giúp chính thức: "Thông tin tài khoản", "Dashboard", "Hoa hồng" (gồm "Hoa hồng Shopee", "Hoa hồng Xtra", "Hoa hồng sản phẩm", "Ưu đãi độc quyền", "Custom link"), "Chiến dịch" ("Chiến dịch liên kết"), "Báo cáo" ("Báo cáo chuyển đổi", "Báo cáo click"), "Thanh toán" ("Lịch sử thanh toán"). — [Trung tâm trợ giúp Shopee VN](https://help.shopee.vn/portal/10/article/152867)
- "Hoa hồng sản phẩm" là danh sách sản phẩm có hoa hồng, hiển thị tỷ lệ và link sản phẩm; "Hoa hồng Xtra" là sản phẩm có hoa hồng cộng thêm; "Custom link" chuyển link sản phẩm thành link Affiliate để hệ thống ghi nhận đơn/hoa hồng. — [Trung tâm trợ giúp Shopee VN](https://help.shopee.vn/portal/10/article/152867)
- Dashboard web có "Dữ liệu tổng quát" (lượt click, chuyển đổi, tỉ lệ chuyển đổi, giá trị đơn, thanh toán ước tính) và "Bảng xếp hạng" (top 5 sản phẩm/ngành hàng, có nút "Lấy link"). — [Hướng dẫn Affiliate Dashboard](https://help.shopee.vn/portal/10/article/122906-H%C6%B0%E1%BB%9Bng-d%E1%BA%ABn-thao-t%C3%A1c-tr%C3%AAn-trang-Affiliate-Dashboard)
- Dashboard có mục "Top 5 sản phẩm của tôi" với hai cách lọc "Top sản phẩm được bán" và "Hoa hồng dự kiến cao nhất". — [Cập nhật Trang thông tin Shopee Affiliate](https://help.shopee.vn/portal/10/article/141547-C%E1%BA%ADp-nh%E1%BA%ADt-m%E1%BB%9Bi-v%E1%BB%81-Trang-th%C3%B4ng-tin-Shopee-Affiliate)
- Quy trình web theo Rio Media (học viện đối tác, 07/01/2026): vào `affiliate.shopee.vn/offer/custom_link`; vào shop, chọn sản phẩm, sao chép link gốc; dán vào ô tạo link, có thể thêm sub-id; nhấn "Lấy link"; sao chép link Tiếp thị liên kết. — [Rio Media](https://academy.riomedia.vn/huong-dan-tao-link-tiep-thi-lien-ket-de-chia-se-/47)
- Cùng nguồn: link Trang chiến dịch hoặc Trang danh mục cũng dán vào Custom Link được, gom nhiều sản phẩm trong một link. — [Rio Media](https://academy.riomedia.vn/huong-dan-tao-link-tiep-thi-lien-ket-de-chia-se-/47)
- Trong app: "Tôi" > "Shopee Tiếp Thị Liên Kết" > "Tài khoản" > "Chuyển đổi liên kết"; dán link vào khung "Liên kết Shopee" (có thể nhiều link); thêm Sub ID (tuỳ chọn); nhấn "Chuyển đổi" rồi "Chia sẻ". — [Rio Media](https://academy.riomedia.vn/huong-dan-tao-link-tiep-thi-lien-ket-de-chia-se-/47), [Rio Media 05/2026](https://academy.riomedia.vn/cap-nhat-nam-2026-cac-cach-lay-link-affiliate-shopee-/82)
- Cách khác trong app: mở sản phẩm, "Chia sẻ", "Sao chép đường dẫn" hoặc copy mã. — [Rio Media](https://academy.riomedia.vn/huong-dan-tao-link-tiep-thi-lien-ket-de-chia-se-/47)
- Sub_id là chuỗi chữ tự do để phân biệt các link; muốn xem hiệu quả thì nhập Sub_ID vào Click Report hoặc Conversion Report. FAQ của Shopee SG không nêu giới hạn số lượng hay định dạng. — [Shopee Help Center SG FAQ](https://help.shopee.sg/portal/10/article/126383-Shopee-Affiliate-Program-FAQ)
- Nguồn bên thứ ba (không chính thức, tự quảng bá công cụ): link dạng `https://s.shopee.vn/an_redir?origin_link=<URL mã hoá>&affiliate_id=<ID>&sub_id=<sub1-sub2-sub3-sub4-sub5>`, tối đa 5 giá trị nối bằng "-", mỗi giá trị không chứa "-"; cho rằng rút gọn trước khi gắn tracking hoặc thêm UTM tay sẽ mất hoa hồng. — [addlivetag (bên thứ ba)](https://data.addlivetag.com/shopee/aff-link.html)
- Cách xác minh link là của mình: mở rộng link rút gọn và so `utm_source=an_` với Affiliate ID. — [Shopee Help Center SG FAQ](https://help.shopee.sg/portal/10/article/126383-Shopee-Affiliate-Program-FAQ)
- Trang Shopee Uni "Sub_Id trong link Tiếp Thị Liên Kết là gì?" tồn tại (banhang.shopee.vn/edu/article/18869) nhưng công cụ lấy trang chỉ trả về khung rỗng, nội dung không đọc được. — [Shopee Uni](https://banhang.shopee.vn/edu/article/18869)

### Inferences
- Agent nên dùng web Custom link (không dùng app), vì nhãn nút "Lấy link", ô Sub_id và URL cố định, dễ định vị. Nhập nhãn Sub_id theo mẫu có cấu trúc, không dấu gạch ngang và không khoảng trắng, ví dụ `yt-<videoId>` (an toàn cả khi `-` là dấu tách trường; xem Gaps). Chưa xác minh chuỗi `-` trong một ô có bị tách không, nên dùng chữ thường và số, nối bằng chữ hoặc gạch dưới.
- "Link nhanh" có thể là tên cũ/khác của một chức năng; chưa thấy nguồn, đừng tìm nút này, hãy tìm "Lấy link" và "Custom link".

### Gaps
- Nhãn chính xác của bộ lọc tìm sản phẩm theo từ khoá, ngành hàng, mức hoa hồng trong "Hoa hồng sản phẩm" (không nguồn nào tả chi tiết); agent phải đọc giao diện thật.
- Nhãn và vị trí chính xác của ô Sub_id trên giao diện web hiện tại (nguồn chỉ nói "có thể thêm sub-id"); số ô Sub_id (1 hay 5) chưa xác minh bằng nguồn chính thức VN; trang Shopee Uni không đọc được.
- Định dạng thực tế của link do cổng trả về (shope.ee hay s.shopee.vn) chưa được nguồn chính thức VN nêu; chỉ có nguồn bên thứ ba về `s.shopee.vn/an_redir`. Không tìm thấy nguồn xác nhận "shope.ee".
- Nút "text with image / định dạng chia sẻ" (văn bản kèm ảnh) chưa tìm thấy nguồn.
- Cách xem hoa hồng tỷ lệ theo sản phẩm sau khi chọn trong giao diện, và có lọc "Báo cáo click" theo Sub_id hay không (FAQ SG nói nhập Sub_ID ở Click/Conversion Report, nhưng giao diện VN chưa thấy tả).
- Captcha, giới hạn tần suất tạo link, thời hạn link: không thấy nguồn.

## 2. Phía YouTube Studio: gắn thẻ sản phẩm, Shorts, giới hạn, mô tả, bình luận ghim, khai báo quảng cáo trả phí, API

### Takeaway
Cơ chế (B) của YouTube là chính thức và có thao tác hàng loạt trong Studio: "Kiếm tiền" > "Mua sắm" > "Gắn thẻ cho sản phẩm", chọn nhiều video rồi "GẮN THẺ". Gắn thẻ từng video dài qua trang "Thông tin chi tiết" > "Sản phẩm" (tối đa 60). Shorts chỉ chỉnh sticker trên ứng dụng điện thoại. Khai báo quảng cáo trả phí nằm ở "Tuỳ chọn khác" của video. API videos.update chỉ sửa được mô tả/tiêu đề/thẻ, không có thao tác gắn thẻ sản phẩm trong tài liệu đã đọc.

### Cited Findings
- Trợ giúp YouTube liệt kê "Việt Nam" trong danh sách nước có chương trình tiếp thị liên kết YouTube Shopping. Điều kiện: kênh ở YPP, đủ ngưỡng người đăng ký của YPP, người sáng tạo sống ở nước hỗ trợ, không phải kênh âm nhạc/nghệ sĩ chính thức, không đặt "dành cho trẻ em". — [YouTube Trợ giúp 13376398](https://support.google.com/youtube/answer/13376398?hl=vi)
- Tham gia: YouTube Studio > "Kiếm tiền" > mục "Chương trình" > "Tham gia ngay" > chấp nhận điều khoản. — [YouTube Trợ giúp 13376398](https://support.google.com/youtube/answer/13376398?hl=vi)
- Gắn thẻ hàng loạt: "Kiếm tiền" > tab "Mua sắm" > "Gắn thẻ cho sản phẩm"; bấm ảnh sản phẩm rồi "GẮN THẺ" cạnh từng món, hoặc "GẮN THẺ TẤT CẢ"; để gắn trên nhiều video, chọn các video rồi "GẮN THẺ". Chỉ gắn được sản phẩm của người bán nằm trong danh sách hỗ trợ. — [YouTube Trợ giúp 13376398](https://support.google.com/youtube/answer/13376398?hl=vi)
- Video dài (Studio máy tính): đăng nhập Studio, tải lên hoặc chọn "Nội dung" > video; ở "Thông tin chi tiết", mở phần mô tả và bấm "Sản phẩm"; bấm biểu tượng tìm kiếm, nhập tên sản phẩm, kéo vào vùng gắn thẻ. Giới hạn tối đa 60 sản phẩm mỗi video. — [YouTube Trợ giúp 10191533](https://support.google.com/youtube/answer/10191533?hl=vi)
- Dấu thời gian cho sản phẩm: "Thêm dấu thời gian" > chọn sản phẩm > kéo trên dòng thời gian > "Xong" > "Lưu"; chỉ máy tính, chỉ video dài từ 1 phút trở lên, Shorts không hỗ trợ, mỗi mốc 15 đến 60 giây. — [YouTube Trợ giúp 10191533](https://support.google.com/youtube/answer/10191533?hl=vi)
- Shorts: trong ứng dụng, biểu tượng hình dán > "Sản phẩm" > tìm tên > chọn; tối đa 60 sản phẩm; sản phẩm đầu danh sách hiện trên hình dán, sắp xếp lại để đổi. Sửa Short có sẵn: thẻ "Bạn" > "Video của bạn" > chọn Short > Trình đơn > "Chỉnh sửa" > "Sản phẩm được gắn thẻ" > "Tiếp theo" > chỉnh sticker > "Xong". — [YouTube Trợ giúp 10191533](https://support.google.com/youtube/answer/10191533?hl=vi)
- Khai báo quảng cáo trả phí (Studio máy tính): "Nội dung" > chọn video > "Tuỳ chọn khác" > đánh dấu ô "Video của tôi có chứa nội dung được trả tiền để quảng cáo" > "LƯU". Trang không nhắc trực tiếp link affiliate. — [YouTube Trợ giúp 154235](https://support.google.com/youtube/answer/154235?hl=vi)
- Trang YouTube Shopping nói nếu nội dung cần khai báo nội dung thương hiệu thì phải theo chính sách nội dung thương hiệu của YouTube. — [YouTube Trợ giúp 13376398](https://support.google.com/youtube/answer/13376398?hl=vi)
- Chính sách: không chuyển hướng lưu lượng từ nguồn ngoài YouTube tới link affiliate của người bán; chia sẻ link Shopping affiliate ngoài YouTube có thể bị phạt, kể cả tạm ngưng tính năng; đơn trả hàng đảo hoa hồng; hoa hồng trả qua AdSense sau 60 đến 120 ngày. — [YouTube Trợ giúp 13376398](https://support.google.com/youtube/answer/13376398?hl=vi)
- Điều kiện thực tế tham khảo (bên thứ ba, 05/11/2026): kênh Việt cần YPP đã được chấp nhận, 500 người đăng ký, 3 video công khai trong 90 ngày, và hoặc 3.000 giờ xem video dài/365 ngày hoặc 3 triệu lượt xem Shorts/90 ngày; có tài khoản Shopee Affiliate; có đủ điều kiện chưa chắc hiện nút "Tham gia ngay". — [Quasa](https://quasa.io/vi/media/kenh-viet-nao-du-dieu-kien-bat-youtube-shopping-affiliate)
- Blog Shopee: Shopee x YouTube Shopping cần tài khoản Shopee Affiliate và YPP; theo blog, tối đa 60 sản phẩm; Shorts: "Stickers" > "Products"; video dài: "Sản phẩm"; hoa hồng cơ bản tới 12,15% từ 01.07.2025 cộng Xtra tới 35%; xem hiệu quả ở Affiliate Dashboard và YouTube Analytics (nguồn tiếp thị của Shopee, nên đối chiếu). — [Shopee blog](https://shopee.vn/blog/shopee-x-youtube-shopping-la-gi)
- Giới hạn sản phẩm mâu thuẫn: trợ giúp chính thức YouTube và Shopee BR nêu 60 — [YouTube](https://support.google.com/youtube/answer/10191533?hl=vi), [Shopee BR](https://help.shopee.com.br/10/article/189593-Como-marcar-produtos-da-Shopee-no-YouTube); Accesstrade (06/2025) nêu 30 và yêu cầu 20.000 người đăng ký, chỉ Mỹ/Hàn cho sản phẩm bên thứ ba — [Accesstrade](https://accesstrade.vn/youtube-shopping). Nên tin trợ giúp YouTube hiện hành (có "Việt Nam" trong danh sách).
- API `videos.update`: bắt buộc `id`; `snippet.title` và `snippet.categoryId` bắt buộc khi cập nhật snippet; tốn 50 đơn vị quota mỗi lệnh; thuộc tính có sẵn mà không gửi lại sẽ bị xoá (trừ `status.selfDeclaredMadeForKids` và `status.containsSyntheticMedia`). — [YouTube Data API videos.update](https://developers.google.com/youtube/v3/docs/videos/update)
- Mẫu an toàn: đọc snippet hiện tại (1 đơn vị), chỉ thay description, gửi lại mọi trường ghi được; mô tả tối đa 5.000 ký tự (theo bài blog, không phải tài liệu chính thức); hạn mức mặc định 10.000/ngày, khoảng 196 lần cập nhật. — [bài blog Hashnode](https://aiools.hashnode.dev/youtube-data-api-description-update)

### Inferences
- Phải làm trên giao diện (không có API đã xác minh): gắn thẻ sản phẩm, dấu thời gian sản phẩm, sticker Short (ứng dụng điện thoại), có thể cả hộp "nội dung được trả tiền để quảng cáo" (xem Gaps). Có thể làm bằng API hoặc giao diện: sửa mô tả hàng loạt. Với kênh này đã có MCP `youtube-josie` / `youtube` (`update_video`, `call_api`): mô tả nên sửa bằng API theo mẫu đọc-sửa-ghi để khỏi phải duyệt từng trang; nhưng cần kiểm tra công cụ đó có giữ nguyên tags không (rủi ro xoá thẻ).
- Bình luận ghim: Studio > "Bình luận"/trang xem video; không tìm thấy nguồn đã đọc cho nhãn chính xác; `comments.insert` qua API tạo được bình luận nhưng ghim thì không có trong tài liệu đã đọc, nên coi là chỉ làm bằng giao diện.
- Cơ chế (A) và (B) có thể xung đột chính sách khi dùng cùng lúc (xem Gaps); không nên giả định link Shopee affiliate trong mô tả là vi phạm hay không.

### Gaps
- Chưa xác minh: tab "Mua sắm" hiện nay có xuất hiện ngay cho kênh vừa bật không; trình tự đúng giữa liên kết tài khoản Shopee Affiliate với tài khoản YouTube (blog Shopee nói không có bước liên kết trong Studio; trợ giúp YouTube chỉ nói "Tham gia ngay").
- Không có nguồn chính thức về việc dán link Shopee affiliate (cơ chế A) vào mô tả video YouTube có hợp lệ cùng lúc với YouTube Shopping không. Trợ giúp YouTube chỉ cấm đưa lưu lượng ngoài YouTube vào link affiliate của người bán và phạt chia sẻ link Shopping affiliate ngoài YouTube; chưa rõ áp dụng cho link Shopee Affiliate thường.
- Nhãn UI chính xác để ghim bình luận và chỉnh mô tả hàng loạt (Studio có tính năng "Chỉnh sửa hàng loạt" cho nhiều trường nhưng chưa có nguồn đã đọc nên không ghi nhãn).
- Hộp "nội dung được trả tiền để quảng cáo" có điều khiển qua API (`status.containsPaidProductPlacement`) hay không: chưa đọc tài liệu trường này.
- Không rõ hộp có bắt buộc cho link affiliate hay không: nguồn chính thức không nói, chỉ nói tuỳ luật địa phương (Việt Nam: nên hỏi chuyên gia pháp lý).
- Ảnh chụp giao diện: không thể xem, chỉ có văn bản.

## 3. Cạm bẫy: phiên đăng nhập, captcha, giới hạn, hết hạn, mất tracking, hoa hồng không ghi nhận, trình duyệt trong ứng dụng

### Takeaway
Link phải tạo từ cổng Affiliate và dán nguyên vẹn; rút gọn, sửa tay, mở trong ứng dụng/trình duyệt trong app có thể làm mất tracking. Thời hạn cookie (khoảng 7 ngày theo Rio Media) chưa được Shopee xác nhận ở nguồn đã đọc. Hoa hồng cần khoảng 2 tháng để xác nhận.

### Cited Findings
- Cookie affiliate thường 7 ngày; đơn phải đặt và thanh toán trong khoảng đó mới được hoa hồng. Không tự bấm link của mình hoặc nhờ người bấm mua; Shopee dò IP/thiết bị và có thể huỷ đơn. — [Rio Media 05/2026](https://academy.riomedia.vn/cap-nhat-nam-2026-cac-cach-lay-link-affiliate-shopee-/82); FAQ SG không nêu thời hạn cookie — [Shopee SG](https://help.shopee.sg/portal/10/article/126383-Shopee-Affiliate-Program-FAQ)
- Tự mua qua link của mình hay hộ gia đình rất có thể bị gắn gian lận; đơn bị "Cancelled" có thể do gắn gian lận và không đảo ngược được; đội Affiliates không điều tra đơn/chuyển đổi bị thiếu. — [Shopee SG FAQ](https://help.shopee.sg/portal/10/article/126383-Shopee-Affiliate-Program-FAQ)
- Click mất 1 đến 2 ngày để hiện ở Click Report; đơn vài ngày mới hiện ở Conversion Report; đơn chưa thanh toán không hiện; xác nhận hoa hồng thường khoảng 2 tháng. — [Shopee SG FAQ](https://help.shopee.sg/portal/10/article/126383-Shopee-Affiliate-Program-FAQ)
- Link thường không gắn với tài khoản affiliate; sửa tay hoặc sao chép thiếu có thể phá tracking; rút gọn/sửa/dán qua nền tảng khác có thể làm mất thông tin tracking; link của affiliate khác bấm sau có thể chiếm ghi nhận; nên thử link mở từ TikTok/Instagram/blog/WhatsApp. — [Miura Visual 09/2026](https://miuravisual.com/shopee-affiliate-link-not-tracking)
- Một số mặt hàng/shop bị loại không có hoa hồng; hàng cấm (sữa công thức bậc I, II, vé/voucher/dịch vụ, ShopeePay Near Me) không có hoa hồng — [Shopee SG FAQ](https://help.shopee.sg/portal/10/article/126383-Shopee-Affiliate-Program-FAQ) (quy định SG, VN có thể khác).
- Đừng spam link ở nhóm/bình luận không liên quan; có thể bị khoá bài hoặc báo cáo. — [Rio Media 05/2026](https://academy.riomedia.vn/cap-nhat-nam-2026-cac-cach-lay-link-affiliate-shopee-/82)
- Trên YouTube Shopping: người xem có thể không thấy giỏ hàng trên trình duyệt; nên xem trong ứng dụng YouTube khoảng 5 giây; cần app Shopee bản mới. — [Shopee blog](https://shopee.vn/blog/shopee-x-youtube-shopping-la-gi)

### Inferences
- Nhiều rủi ro (hết hàng, link không hợp lệ, "link không hợp lệ") chỉ phát hiện được bằng cách mở link ra xem trang đích; không có nguồn nào mô tả thông báo chính xác.
- Phiên đăng nhập hết hạn hay captcha khi tạo link: không có nguồn; agent cần dừng và báo chủ kênh khi gặp, không tự giải captcha.

### Gaps
- Thời hạn cookie chính thức của Shopee VN; hành vi khi người xem dùng mã giảm giá khác hay rời đi lâu; hành vi trình duyệt trong ứng dụng YouTube/Facebook/TikTok chưa có nguồn đã xác minh; thời hạn hiệu lực của link; thông báo "link không hợp lệ" và cách xử lý; giới hạn tần suất; captcha.

## 4. Kiểm tra link có tracking đúng mà không tự mua, không bấm giả

### Takeaway
Kiểm bằng hình dạng link (khớp Affiliate ID khi mở rộng) và bằng số "Báo cáo click" đối chiếu sau 1 đến 2 ngày với lượt click thật của người xem, kèm Sub_id riêng mỗi video; không tự bấm nhiều lần, không tự mua.

### Cited Findings
- Khi mở rộng link rút gọn, `utm_source=an_` phải khớp Affiliate ID của mình. — [Shopee SG FAQ](https://help.shopee.sg/portal/10/article/126383-Shopee-Affiliate-Program-FAQ)
- Quy trình kiểm: bấm link xem đúng trang; chờ Click Report cập nhật; lọc đúng khoảng ngày; nếu có click thì khả năng tracking đúng; đối chiếu Conversion Report; dùng Sub ID mỗi link/nền tảng. — [Miura Visual](https://miuravisual.com/shopee-affiliate-link-not-tracking)
- Tự bấm link của mình để đặt đơn bị cấm và bị dò. — [Rio Media](https://academy.riomedia.vn/cap-nhat-nam-2026-cac-cach-lay-link-affiliate-shopee-/82)

### Inferences
- Bấm thử một lần để xác nhận trang đích đúng là việc người dùng làm bình thường; nhưng không lặp lại để "tăng click" và không mua. Kiểm tracking thật dựa vào click của người xem thật xuất hiện ở Báo cáo click kèm Sub_id đúng video (sau 1 đến 2 ngày).
- Với YouTube Shopping (B): xem số liệu trong YouTube Studio Analytics/hiệu suất mua sắm và trên Shopee Dashboard (blog Shopee nói cả hai); trợ giúp YouTube nói hoa hồng trả qua AdSense, hai nguồn có thể không khớp.

### Gaps
- Không có nguồn nói rõ có lọc "Báo cáo click" theo Sub_id trong giao diện VN; không tìm được cách kiểm tra mà không cần click của chính mình ngoài việc chờ lượt xem thật.

## 5. Danh sách việc cho mỗi video và mẫu mô tả (đề xuất, không phải từ nguồn)

### Takeaway
Quy trình gợi ý: chọn sản phẩm khớp nội dung video, tạo link có Sub_id theo video, sửa mô tả (API hoặc Studio), khai báo quảng cáo trả phí, ghim bình luận, gắn thẻ nếu đủ điều kiện, rồi kiểm tra.

### Cited Findings
- YouTube yêu cầu sản phẩm gắn thẻ phải được nhận diện rõ, liên quan tự nhiên, trình bày rõ ràng và dùng đúng mục đích. — [Shopee Help BR](https://help.shopee.com.br/10/article/189593-Como-marcar-produtos-da-Shopee-no-YouTube)
- Mô tả tối đa 5.000 ký tự; chương cần 00:00 đầu, ít nhất 3 mốc tăng dần, mỗi chương ít nhất 10 giây. — [bài blog Hashnode](https://aiools.hashnode.dev/youtube-data-api-description-update)

### Inferences
Checklist cho agent (mỗi video):
1. Xác nhận video đã xử lý xong, ghi `videoId`; xác nhận sản phẩm khớp lời nói/hình trong video.
2. Cổng Shopee Affiliate (web): mở `affiliate.shopee.vn`; nếu thấy trang đăng nhập hoặc captcha thì dừng, báo chủ kênh.
3. Tìm sản phẩm ở "Hoa hồng" > "Hoa hồng sản phẩm" (hoặc "Hoa hồng Xtra"); ghi tỷ lệ hoa hồng hiển thị.
4. Mở trang sản phẩm Shopee, kiểm tra còn hàng, đúng sản phẩm, sao chép link gốc.
5. Vào `affiliate.shopee.vn/offer/custom_link`, dán link, điền Sub_id (ví dụ `yt_<videoId>`), bấm "Lấy link", sao chép link; không rút gọn, không sửa.
6. Dán link vào mô tả (qua API `videos.update` kiểu đọc-sửa-ghi hoặc Studio); mở lại video xem mô tả đã lưu và link bấm được.
7. Studio > "Nội dung" > video > "Tuỳ chọn khác": đánh dấu "Video của tôi có chứa nội dung được trả tiền để quảng cáo" nếu thuộc diện cần khai; "LƯU".
8. Ghim bình luận chứa link (giao diện); kiểm bằng cách tải lại trang xem video.
9. Nếu kênh đã "Tham gia ngay" chương trình tiếp thị liên kết: gắn thẻ sản phẩm (video dài qua "Thông tin chi tiết" > "Sản phẩm"; Short qua ứng dụng).
10. Ghi `videoId`, tên sản phẩm, link, Sub_id, thời điểm vào một nhật ký; 1 đến 2 ngày sau xem "Báo cáo click" theo Sub_id.

Mẫu mô tả (tiếng Việt, điền chỗ trống):
```
<tóm tắt video 1-2 câu>

Sản phẩm trong video:
- <tên sản phẩm>: <link affiliate>   (giá/ưu đãi có thể thay đổi, xem trên Shopee)

Có chứa liên kết tiếp thị liên kết: mình có thể nhận hoa hồng nếu bạn mua qua link, giá bạn trả không đổi.

<chương/mốc thời gian nếu có: 00:00 ...>
<hashtag>
```
Giữ dòng công bố ở trên cùng dòng link, vì người xem thường chỉ đọc vài dòng đầu mô tả (suy luận, chưa có nguồn).

### Gaps
- Chưa có nguồn xác nhận câu công bố tiếng Việt bắt buộc theo luật Việt Nam; cần chủ kênh hoặc chuyên gia pháp lý.
