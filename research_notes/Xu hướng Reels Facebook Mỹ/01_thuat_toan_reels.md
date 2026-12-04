# Thuật toán Facebook Reels cho khán giả Mỹ (cập nhật 2026-11-09)

Ghi chú nghiên cứu cho kênh JoJo commentary Shorts + caption-meme tiếng Anh, mở rộng từ YouTube Shorts sang Facebook. Nguồn chính thức của Meta được đánh dấu [META]; blog/agency được đánh dấu [3RD] (độ tin cậy thấp hơn, nhiều bài lặp nguyên văn nhau). Chỉ đọc được qua WebSearch/WebFetch; trang Transparency Center của Reels (system card) trả 404 nên KHÔNG đọc được nội dung gốc.

## 1. Tín hiệu Meta nói dùng để xếp hạng Reels, và thay đổi 2025-2026

### Takeaway
Meta công khai ba thứ: (a) mô hình retrieval + ranking dựa trên hành vi xem (xem hết, dừng sau vài giây, lưu, "Not interested"), (b) từ 1/2026 thêm khảo sát UTIS (1-5 sao "video này hợp sở thích bạn đến đâu") vào cả retrieval lẫn ranking, (c) từ 7/2025 đến 3/2026 ưu tiên rõ rệt nội dung gốc và hạ nội dung tái sử dụng. Trọng số cụ thể của watch time/completion/share KHÔNG được Meta công bố; các bài nói "share > like" đều từ blog bên thứ ba.

### Cited Findings
- Meta (3/2026): cam kết "ưu tiên nội dung gốc trong Feed và Reels, đồng thời giảm phạm vi tiếp cận nội dung không gốc"; lượt xem và thời gian xem Reels gốc "xấp xỉ gấp đôi" ở H2/2025 so với H2/2024; năm 2025 gỡ hơn 20 triệu tài khoản giả mạo creator lớn, báo cáo giả mạo giảm 33% [META] — [about.fb.com 2026/03](https://about.fb.com/news/2026/03/rewarding-original-creators-on-facebook/)
- Định nghĩa "gốc" theo hướng dẫn cập nhật 3/2026: nội dung do creator/chủ Page tự quay hoặc tự làm; Reel có remix/overlay vẫn là gốc nếu creator thêm điều thực sự mới (thông tin mới, phân tích, cải tiến cốt truyện đáng kể) [META] — [about.fb.com 2026/03](https://about.fb.com/news/2026/03/rewarding-original-creators-on-facebook/)
- Bị coi là KHÔNG gốc và bị hạ ưu tiên: xem cùng/phản ứng bằng nét mặt, ghép clip, thuyết minh lên cảnh có sẵn mà không thêm gì có ý nghĩa; nội dung trùng lặp hoặc chỉnh sửa nhẹ (viền, caption, đổi tốc độ). Nếu tiếp tục đăng chủ yếu nội dung không gốc, tài khoản có thể bị coi là "non-recommendable" và mất kiếm tiền. Có quyền kháng nghị [META] — [about.fb.com 2026/03](https://about.fb.com/news/2026/03/rewarding-original-creators-on-facebook/); xác nhận lại bởi [Social Media Today 15/3/2026](https://www.socialmediatoday.com/news/meta-adds-more-measures-to-ensure-original-creators-get-credit/814764/)
- Chính sách 14/7/2025: tài khoản đăng lại nhiều lần nội dung người khác bị tạm mất quyền kiếm tiền và giảm phân phối toàn bộ nội dung; bản sao trùng lặp bị giảm phân phối; Meta thử gắn link tới bản gốc trên video trùng. "Chỉ ghép clip hoặc thêm hình mờ là chưa đủ." Cho phép: thêm bình luận thể hiện cảm xúc/theo trend, dùng lại nội dung có phép nếu thêm dấu ấn riêng (biên tập, thuyết minh, bình luận sáng tạo). Khoảng 500.000 tài khoản bị xử lý spam/tương tác giả trong H1/2025, ~10 triệu hồ sơ giả mạo bị gỡ [META] — [Meta for Creators](https://creators.facebook.com/blog/combating-unoriginal-content/)
- Khuyến nghị thực hành của Meta cùng bài: đăng nội dung tự quay/tự làm để được phân phối cao nhất; tránh watermark bên thứ ba rõ ràng và nội dung trông như dựng lại từ app/nguồn khác; caption tốt nhất khi không có link, ít chữ hoa, không quá 5 hashtag; tránh video quá ngắn ít giá trị (không nêu độ dài tối thiểu) [META] — [Meta for Creators](https://creators.facebook.com/blog/combating-unoriginal-content/)
- Content protection (từ 11/2025): cảnh báo khi người khác đăng Reel giống bản gốc; đang thử cảnh báo tài khoản mạo danh [META] — [Social Media Today](https://www.socialmediatoday.com/news/meta-adds-more-measures-to-ensure-original-creators-get-credit/814764/)
- User True Interest Survey (UTIS), blog kỹ thuật Meta 14/1/2026: mỗi ngày một phần phiên xem được hỏi 1 câu thang 1-5 "video này khớp sở thích bạn đến đâu" (hàng nghìn phản hồi/ngày, có trọng số chỉnh thiên lệch). UTIS chạy ở ranking giai đoạn muộn (video dự đoán hợp sở thích được boost nhẹ, video dự đoán không hợp bị hạ) và ở retrieval giai đoạn đầu (dựng lại hồ sơ sở thích để chọn ứng viên). Offline: accuracy 59,5% lên 71,5%, precision 48,3% lên 63,2%, recall 45,4% lên 66,1%. A/B trên >10 triệu người dùng: +5,4% đánh giá cao, -6,84% đánh giá thấp, +5,2% tổng tương tác, -0,34% vi phạm integrity; nhiều nội dung ngách chất lượng hơn, giảm đề xuất theo độ phổ biến chung [META] — [Meta Engineering](https://engineering.fb.com/2026/01/14/ml-applications/adapting-the-facebook-reels-recsys-ai-model-based-on-user-feedback/); tóm tắt bởi [Social Media Today 15/1/2026](https://www.socialmediatoday.com/news/metas-outlines-how-its-improved-its-reels-recommendations/809804/)
- Meta nói chính các tín hiệu watch time/like/share là proxy "nhiễu" của sở thích thật và mô hình chỉ huấn luyện theo chúng thiên về giá trị ngắn hạn [META] — [Meta Engineering](https://engineering.fb.com/2026/01/14/ml-applications/adapting-the-facebook-reels-recsys-ai-model-based-on-user-feedback/). (Ngụ ý: watch time/like/share vẫn là tín hiệu nền, nhưng hợp sở thích được kiểm bằng khảo sát.)
- Tín hiệu Meta liệt kê công khai (10/2025): bấm "Not interested", gắn cờ bình luận lạc đề, và Lưu (save) giúp tinh chỉnh đề xuất; engine "đang đưa ra thêm 50% Reels do creator đăng trong ngày"; Reels trên 1 phút chiếm 1/4 số Reels từ creator >10.000 follower và >50% thời gian xem Facebook; thời gian xem video Facebook tăng >20% YoY ở Mỹ (công bố tháng 7/2025) [META] — [about.fb.com 2025/10](https://about.fb.com/news/2025/10/finding-sharing-reels-facebook-just-got-easier-more-fun/)
- Giải thích hệ thống đề xuất (bài 6/2023, CŨ): retrieval thu hẹp hàng tỷ bài xuống vài nghìn rồi vài trăm; ranking pointwise + listwise có cân bằng chủ đề và nội dung phổ biến/ngách. Tín hiệu tích cực: xem hết video, like; tiêu cực: dừng sau vài giây, bấm đi; rõ ràng: Show more/less, ẩn, snooze [META, cũ] — [ai.meta.com](https://ai.meta.com/blog/ai-unconnected-content-recommendations-facebook-instagram/). Bài này nói ">20%" nội dung Feed Facebook/Instagram là AI đề xuất từ nguồn không theo dõi (số cũ 2023, gộp hai nền tảng).
- "Your algorithm" (13/10/2026): trong menu ba chấm, người dùng thêm/quản lý chủ đề cho Feed và Reels, mô tả sở thích bằng lời của mình; sau khi bấm Interested/Not interested Meta có thể hỏi thêm; đề xuất cập nhật real-time trong cùng phiên; LLM diễn giải ngôn ngữ tự nhiên kết hợp với like/comment/lịch sử xem. Trang không nêu quốc gia/ngôn ngữ và không nói gì về creator [META] — [about.fb.com 2026/10](https://about.fb.com/news/2026/10/introducing-your-algorithm-facebook/); [Unite.AI](https://www.unite.ai/meta-brings-your-algorithm-topic-controls-to-facebook-feed-and-reels/)
- Friends tab (3/2025, Mỹ/Canada): chỉ hiện nội dung từ bạn bè, không có nội dung được đề xuất hay không kết nối [3RD] — [Business Insider](https://www.businessinsider.com/facebook-update-friend-only-feed-og-mark-zuckerberg-2025-3)
- Mọi video mới trên profile/Page mặc định đăng thành Reels, bỏ giới hạn độ dài 90 giây; Meta nói thay đổi không đổi cách đề xuất cá nhân hoá [3RD] — [RouteNote](https://routenote.com/blog/all-facebook-videos-are-now-reels/), [Hans India](https://www.thehansindia.com/technology/tech-news/meta-merges-all-facebook-videos-into-reels-drops-time-limits-980744). Giới hạn 3 phút là của Instagram, không phải Facebook.
- Blog agency (độ tin thấp, không có trọng số chính thức): completion rate là tín hiệu chính; share/send nặng hơn like; seed audience trong giờ đầu rồi mở rộng theo velocity; loop (xem lại ≥1,5 lần) đẩy nhanh; save được tính nặng [3RD] — [SocialPilot](https://www.socialpilot.co/blog/facebook-algorithm), [ContentStudio 8/2026](https://contentstudio.io/blog/facebook-reels), [Jetfuel](https://jetfuel.agency/facebook-and-instagram-reels-for-brands-in-2026-how-the-andromeda-algorithm-distributes-your-content/)
- Facebook trả creator gần 3 tỷ USD năm 2025 (+35% YoY); Reels chiếm 60% khoản chi; Content Monetization nay có chỉ số Qualified View, Earnings Rate, Non-Qualified Views; Meta nói thanh toán ưu tiên nội dung gốc, tương tác sâu, xem lâu [META] — [about.fb.com 2026/03 Creator Fast Track](https://about.fb.com/news/2026/03/creator-fast-track-grow-your-audience-earn-money-on-facebook/)

### Inferences
- Với kênh JoJo commentary: bình luận có phân tích/ý kiến riêng chồng lên cảnh anime có bản quyền nằm đúng vùng Meta liệt kê là "thuyết minh lên cảnh có sẵn" và "ghép clip" bị hạ ưu tiên; chỉ an toàn khi lời bình thêm giá trị rõ ràng (phân tích luật truyện, thông tin mới) và có sự hiện diện sáng tạo riêng (nhân vật dẫn Chô li, dựng, đồ hoạ). Chưa có quy tắc nào của Meta nêu rõ anime/clip phim; đây là suy luận.
- Caption-meme tiếng Anh trên clip anime thô, chỉ thêm một dòng chữ, gần với "chỉnh sửa nhẹ (caption)" bị liệt kê là không gốc; rủi ro cao hơn nhóm commentary dài. Đây là suy luận từ định nghĩa của Meta, không phải quy tắc về meme.
- Kênh vốn có Short hook mạnh + completion cao vẫn hợp với tín hiệu nền, nhưng UTIS nghĩa là "xem hết" không đủ nếu người xem chấm thấp độ hợp sở thích (video chung chung thu hút nhầm đối tượng).
- Meta nhấn mạnh "fresher content" nên Reel mới có cơ hội phân phối lại ngay cả từ tài khoản mới.

### Gaps
- Không đọc được trang system card Reels trên Transparency Center (404); chưa có trọng số chính thức giữa watch time, completion, share, save.
- Không tìm được tuyên bố chính thức của Meta về "send/DM share nặng hơn like" cho Facebook (chỉ blog agency).
- Số liệu "41% lượt xem Feed Mỹ là nội dung không kết nối Q4/2025 theo Widely Viewed Content Report" chỉ gặp ở một blog (gyre.pro), chưa xác minh với báo cáo gốc; đừng trích như số chính thức.
- Khẳng định "SilverTorch", "Andromeda" mở rộng pool cho tài khoản nhỏ chỉ từ blog thứ ba, chưa xác minh.

## 2. Page mới / hồ sơ chế độ chuyên nghiệp có phân phối tới người không theo dõi không? Page vs profile 2026

### Takeaway
Meta nói cả Page và hồ sơ professional mode đều có thể được đề xuất (discovery) và nhận kiếm tiền; không có số liệu chính thức về tỷ lệ view từ người không theo dõi. Các nguồn bên thứ ba nói Reels chủ yếu được phân phối cho người chưa theo dõi nên tài khoản mới không bị phạt vì ít follower, nhưng không có dữ liệu kiểm chứng được.

### Cited Findings
- Bảng so sánh chính thức: professional mode kết nối "bạn bè và người theo dõi", dùng chung feed với hồ sơ cá nhân, không có Ad Manager, vai trò admin, Meta Business Suite; Page chỉ có followers, feed riêng, có Ad Manager/admin/Business Suite. Cả hai có thể tham gia chương trình kiếm tiền (Stars, subscriptions, content monetization, branded content) và đều "thu hút discovery, như đề xuất trong feed" [META] — [Meta for Creators: Pages and profiles](https://creators.facebook.com/tools/facebook-pages-and-profiles/)
- Meta hợp nhất Page thành hai loại: Business Page (quảng cáo, lead) và Creator Page (organic reach, cộng đồng) [3RD] — [Neongoldfish](https://neongoldfish.com/facebook-page-update-business-vs-creator/)
- Content Monetization là chương trình chỉ mời (invite-only); đăng ký quan tâm trong Professional Dashboard (app di động) > Monetization > Content Monetization; hỗ trợ video ngắn/dài (Reels), Stories, ảnh/văn bản [META] — [about.fb.com 2026/03](https://about.fb.com/news/2026/03/creator-fast-track-grow-your-audience-earn-money-on-facebook/)
- Creator Fast Track (3/2026): dành cho creator đã có tên tuổi mới/quay lại Facebook; "tăng reach cho Reels đủ điều kiện" để tăng follower nhanh; 3 tháng trả đảm bảo $1.000/tháng (≥100K follower trên IG/TikTok/YouTube) hoặc $3.000/tháng (>1 triệu); bài không nêu quốc gia, không nêu Page hay profile, không nêu điều kiện chi tiết (xem creators.facebook.com/creator-fast-track) [META] — [about.fb.com 2026/03](https://about.fb.com/news/2026/03/creator-fast-track-grow-your-audience-earn-money-on-facebook/)
- Meta nói Page/profile được phân phối cao nhất khi chủ yếu đăng nội dung tự làm; Support home trong menu Page/profile cho biết có nguy cơ mất kiếm tiền/đề xuất không [META] — [Meta for Creators](https://creators.facebook.com/blog/combating-unoriginal-content/)
- Blog bên thứ ba: bài thường chỉ tới "1-2% followers", một Reel tín hiệu sớm tốt có thể tới "hàng chục nghìn người chưa từng thấy Page" (không có nguồn gốc) [3RD] — [ContentStudio](https://contentstudio.io/blog/facebook-reels). Tăng trưởng audience của Page gần gấp đôi từ 12,2% (2024) lên 23,2% (2025) theo SocialPilot [3RD] — [SocialPilot](https://www.socialpilot.co/facebook-marketing/facebook-statistics)

### Inferences
- Nếu đăng một mình, chưa cần Ad Manager/nhiều admin, hồ sơ professional mode đơn giản hơn nhưng dùng chung feed với đời tư; Page cho phép tách thương hiệu "Chô li kể" và dùng Business Suite lên lịch. Không có dữ liệu cho thấy bên nào có reach cao hơn (Meta nói cả hai đều được đề xuất).
- Creator Fast Track không áp dụng được cho kênh nhỏ (cần >=100K follower ở nền tảng khác).
- Điều kiện kiếm tiền gắn với quốc gia cư trú (xem mục 4); đây là rào cản lớn hơn so với reach.

### Gaps
- Không có số liệu chính thức của Meta về % view từ người không theo dõi cho Reels hoặc cho Page mới.
- Không có nghiên cứu độc lập so sánh reach Page vs professional-mode profile năm 2026.

## 3. Độ dài, tỉ lệ khung, tần suất, giờ đăng cho khán giả Mỹ

### Takeaway
Meta không khuyến nghị một độ dài tối ưu; đã bỏ trần 90 giây. Khung 9:16 (1080x1920) vẫn là chuẩn. Dữ liệu bên thứ ba cho thấy Reels dưới 30 giây hoàn thành tốt hơn, nhưng Meta lại nói Reels >1 phút chiếm >50% thời gian xem. Giờ đăng và tần suất chỉ có số liệu từ agency/công cụ, không có số chính thức riêng cho Reels Mỹ.

### Cited Findings
- Reels >1 phút là 1/4 Reels từ creator >10K follower và >50% thời gian xem trên Facebook (10/2025) [META] — [about.fb.com 2025/10](https://about.fb.com/news/2025/10/finding-sharing-reels-facebook-just-got-easier-more-fun/)
- Meta nói không có độ dài tối thiểu cụ thể nhưng khuyên tránh video quá ngắn ít giá trị [META] — [Meta for Creators](https://creators.facebook.com/blog/combating-unoriginal-content/)
- Emplifi (dữ liệu Reels của brand, bài 19/3/2026; không nêu cỡ mẫu/khoảng thời gian): video siêu ngắn <=7 giây có loop mượt: replay +18,7%, reach +23,6%, ER +16,1%; lời nói trong 3 giây đầu so với chỉ nhạc: giữ chân 3s +11,7%, 10s +24,7%, 30s +6,6%; có người hiện >=1 giây trong 3 giây đầu: giữ chân 3s +3,6%, 10s +10,1% nhưng reach -7,4%; định dạng dọc so với khác: reach +20,9%, giữ chân 30s +38,5%; chữ chồng lên nhạc +9,8% giữ chân 30s nhưng trên video có lời -4,5%; không nêu độ dài tối ưu. Bảng số có chỗ nghi sai chép (số 20,9% lặp) [3RD] — [Emplifi](https://emplifi.io/resources/facebook-reels-data/)
- Socialinsider: video >180 giây chỉ đạt engagement 0,22% và phẳng ra [3RD] — [Socialinsider](https://www.socialinsider.io/blog/how-long-can-a-video-be-on-facebook/)
- Spec: 9:16, 1080x1920 vẫn khuyến nghị; tất cả video dùng chung phân phối Reels từ giữa 2025 [3RD] — [Postfa.st](https://postfa.st/sizes/facebook/reels). ContentStudio: <30 giây hoàn thành cao hơn; hashtag 3-5 [3RD]. (Meta tự khuyên tối đa 5 hashtag, không link.)
- Tần suất: 4-6 Reels/tuần có follower tăng +41% so với <2 lần/tuần (dẫn lại Amra & Elma/PostEverywhere 5/2026, chưa xác minh gốc) [3RD] — [AutoFaceless](https://autofaceless.ai/blog/facebook-reels-statistics-2026); ContentStudio khuyên 2-3 Reels/tuần đều đặn [3RD]
- Giờ đăng (bài đăng Facebook nói chung, không riêng Reels): Sprout: Thứ Ba-Tư 12:00-20:00 giờ địa phương, Chủ nhật thấp nhất; Buffer 2026 (>14 triệu bài): sáng ngày thường, không có breakdown Reels riêng; Hootsuite (lược thuật thứ cấp): Thứ Hai-Ba khoảng 10:00 [3RD] — [Sprout](https://sproutsocial.com/insights/best-times-to-post-on-facebook/), [Buffer](https://buffer.com/resources/best-time-to-post-on-facebook/). Thread Reddit khuyên đăng giờ vàng Mỹ 18-21h EST (ý kiến cộng đồng) [3RD, yếu].
- Ngoài ra: Meta nói engine đẩy "50% thêm Reels đăng trong ngày", nên độ tươi quan trọng (cả cho Reels mới đăng) [META] — [about.fb.com 2025/10](https://about.fb.com/news/2025/10/finding-sharing-reels-facebook-just-got-easier-more-fun/)

### Inferences
- Short 40-59 giây của kênh nằm trong dải hợp lệ; không có bằng chứng chính thức nào cần cắt ngắn xuống dưới 30 giây. Có thể thử nghiệm A/B hai độ dài trên cùng chủ đề.
- Với lịch đăng Mỹ, múi giờ ET/PT: giờ Việt Nam lệch +11-15 giờ, nên lên lịch trước (Meta Business Suite hỗ trợ Page, không có cho professional-mode theo bảng so sánh chính thức) -- suy luận từ bảng so sánh.
- Phần "đúng giờ" nhiều khả năng ít quan trọng hơn chất lượng giữ chân sớm, do Meta nhấn mạnh độ tươi trong ngày nhưng không nêu giờ.

### Gaps
- Không có nghiên cứu theo độ dài Reels riêng cho Facebook Mỹ 2026 với cỡ mẫu rõ ràng; Emplifi không nêu cỡ mẫu.
- Không có best-time riêng cho Reels (Sprout/Buffer/Hootsuite gộp mọi loại bài); không đọc được trang gốc Hootsuite.

## 4. IP/vị trí Việt Nam, tài khoản tiếng Việt, và dịch/lồng tiếng Meta AI

### Takeaway
Không tìm thấy tuyên bố chính thức nào của Meta nói IP hay nơi đăng làm giới hạn reach tại Mỹ; đề xuất dựa trên sở thích người xem, ngôn ngữ/nội dung. Rào cản rõ nhất là kiếm tiền (điều kiện quốc gia cư trú), không phải phân phối. Meta AI Translations: Việt là ngôn ngữ đích dự kiến cho Facebook (công bố 4/6/2026, trạng thái "sắp có"); tiếng Anh đã hỗ trợ từ 10/2025.

### Cited Findings
- Meta AI Translations: 9/10/2025 hỗ trợ Anh, Tây Ban Nha, Hindi, Bồ Đào Nha; 16/1/2026 thêm Bengali, Tamil, Telugu, Marathi, Kannada; 4/6/2026 Facebook "sắp mở rộng" sang Ả Rập, Indonesia, Pháp, Thái, Việt; 14/7/2026 Instagram thêm Pháp, Đức, Ý, Nhật, Hàn. Miễn phí; Facebook cần >=1.000 follower; chỉ ở nước có Meta AI; Reel nhãn "Translated with Meta AI"; người xem bật/tắt hoặc chọn "Don't translate"; bắt chước giọng creator, lip sync tuỳ chọn; trang không nêu số liệu reach/watch time [META] — [about.fb.com 2025/10 (cập nhật 2026)](https://about.fb.com/news/2025/10/discover-reels-around-world-meta-ai-translation/)
- Nhiều nguồn thứ cấp nói tới 14 ngôn ngữ giữa 2026 [3RD] — [Sociodigitals](https://sociodigitals.com/resources/meta-ai-reels-translation-global-reach-2026). Chưa xác minh tiếng Việt đã chạy thật trên Facebook.
- Về điều kiện đề xuất ở Mỹ: nội dung phải theo Recommendation Guidelines (chặt hơn Community Standards): loại bỏ nội dung chất lượng thấp, giật gân, clickbait, tuyên bố chưa kiểm chứng [3RD] — [SocialChamp](https://www.socialchamp.com/blog/facebook-algorithm/). (Nguồn này không phải trang chính thức của Meta.)
- Ý kiến cộng đồng: Facebook thiên về phân phối vùng; thử ở khu vực của creator trước; thuật toán dùng ngôn ngữ thiết bị, caption, metadata, âm thanh, hashtag; viết toàn bộ metadata bằng tiếng Anh; VPN/proxy Mỹ ít hiệu quả nếu không có tương tác [3RD, thấp] — [Reddit r/SocialMediaMarketing](https://www.reddit.com/r/SocialMediaMarketing/comments/1rd8kxs/how_to_get_to_a_different_countrys_audience/), [BlackHatWorld](https://www.blackhatworld.com/seo/can-i-use-vpn-to-target-audience-from-another-countries.1520564/)
- Content Monetization: chỉ mời; tổng hợp bên thứ ba nói có ở khoảng 70 quốc gia/37 ngôn ngữ và Việt Nam KHÔNG thuộc nhóm đủ điều kiện, trong khi Stars thì có thể [3RD, trang đề ngày "11/2026", chưa xác minh với danh sách chính thức] — [ContentMonetizing](https://contentmonetizing.com/en/facebook-monetization-countries/), [Lilach Bullock](https://www.lilachbullock.com/facebook-monetization-requirements-eligible-countries/). Trang chính thức chỉ nêu kênh mời qua app/email/Business Suite/Professional dashboard [META] — [creators.facebook.com](https://creators.facebook.com/tools/facebook-content-monetization/)

### Inferences
- Meta nói tín hiệu quyết định là phản hồi người xem (UTIS, watch, skip); do đó Reel tiếng Anh, caption/metadata tiếng Anh, chủ đề JoJo hợp với nhóm khán giả Mỹ quan tâm anime có thể được đề xuất cho họ, nhưng ngay cả khi vị trí đăng không bị phạt, khởi đầu "seed audience" nhiều khả năng dựa trên người đã tương tác với nội dung tương tự. Đây là suy luận, không có xác nhận chính thức.
- Vì Meta AI Translations chỉ cho Facebook >=1.000 follower, kênh mới chưa dùng được; và vì kênh làm bằng giọng Việt (Vbee) lẫn caption-meme tiếng Anh, tính năng dịch/lồng tiếng chủ yếu có ích cho hướng NGƯỢC (Anh sang Việt) khi tiếng Việt chính thức lên Facebook, không giúp thâm nhập Mỹ.
- Nên kiểm tra tài khoản dùng Meta Rights Manager/đối chiếu bản quyền clip anime: Meta chỉ nêu content protection cho nội dung gốc, nhưng không có quy định riêng về clip anime; rủi ro bản quyền vẫn là rủi ro riêng.

### Gaps
- Không có tuyên bố chính thức của Meta về việc vị trí/IP người đăng ảnh hưởng đến reach ở nước khác.
- Chưa xác minh danh sách quốc gia chính thức của Content Monetization (Việt Nam có được mời không); phải xem Professional dashboard của chính tài khoản.
- Chưa xác minh Meta AI Translations tiếng Việt trên Facebook đã ra mắt chính thức hay chưa (chỉ có thông báo "sắp có" ngày 4/6/2026).
- Chưa có số liệu hiệu quả (reach/watch time) của tính năng dịch Meta AI.
- Không có dữ liệu về xử lý nội dung anime có bản quyền trên Facebook Reels của Meta (ngoài chính sách nội dung gốc).

## Ghi chú độ tin cậy chung
- Số liệu và tuyên bố đánh dấu [META] được đọc trực tiếp từ trang của Meta (about.fb.com, creators.facebook.com, engineering.fb.com). Một số trang tóm tắt qua công cụ fetch, nên cần đọc gốc nếu trích nguyên văn.
- Trang blog agency lặp lại nhau, không có trọng số, không có phương pháp; dùng như giả thuyết cần kiểm bằng analytics của chính kênh.
- Ngày "11/2026" trên một số trang bên thứ ba có thể không đáng tin (chưa kiểm).
