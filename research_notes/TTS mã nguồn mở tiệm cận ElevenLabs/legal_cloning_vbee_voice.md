# Rủi ro pháp lý và nền tảng khi nhân bản giọng Vbee "Vy quảng cáo" bằng mô hình mã nguồn mở (tính đến 11/2026)

> Ghi chú nghiên cứu, không phải tư vấn pháp lý. Mọi kết luận cần luật sư Việt Nam xác nhận trước khi hành động.
> Bối cảnh: dùng audio do Vbee sinh (giọng `s_hochiminh_female_vyquangcao_advertise_vc`) để fine-tune hoặc làm mẫu zero-shot cho một mô hình TTS mã nguồn mở, rồi dùng giọng nhân bản trên kênh YouTube tiếng Việt có kiếm tiền.

## (a) Điều khoản của Vbee: sở hữu audio, phạm vi cấp phép, dịch ngược, huấn luyện trên output

### Takeaway
Vbee giao quyền sở hữu Dữ liệu đầu ra (file audio) cho khách hàng, nhưng KHÔNG giao quyền sở hữu giọng nói trong thư viện: giọng chỉ được cấp phép "không độc quyền, không thể chuyển nhượng, không thể cấp phép lại và có thể thu hồi", mọi sử dụng vượt phạm vi đó bị cấm nếu không có thoả thuận văn bản. Không có điều khoản nào nói thẳng "cấm dùng output để huấn luyện mô hình khác", nhưng việc tạo ra một bản sao giọng thư viện để không phải dùng Vbee nữa gần như chắc chắn là "vượt phạm vi cấp phép" đối với giọng, và Phụ lục Voice Cloning đòi đồng ý bằng văn bản của chủ giọng.

### Cited Findings
- Điều 3.1.5: "Dữ liệu đầu vào và Dữ liệu đầu ra thuộc quyền sở hữu của khách hàng"; khách hàng chịu trách nhiệm về mục đích sử dụng Dữ liệu đầu ra. — [Điều khoản sử dụng dịch vụ Vbee AIVoice](https://policy.vbee.vn/chinh-sach-va-dieu-khoan/dieu-khoan-su-dung-dich-vu-vbee-aivoice)
- Điều 1.1: một số Dịch vụ "cho phép Khách hàng tải xuống Dữ liệu đầu ra và sử dụng Dữ liệu đầu ra này bên ngoài Hệ thống Dịch vụ", vẫn phải tuân theo chính sách của Vbee AITalk. — [Điều khoản Vbee AIVoice](https://policy.vbee.vn/chinh-sach-va-dieu-khoan/dieu-khoan-su-dung-dich-vu-vbee-aivoice)
- Điều 4.2: "khách hàng không được quyền sở hữu các giọng nói trên Thư viện giọng nói của Vbee AITalk" "(trừ các Giọng nói nhân bản do khách hàng tạo ra)"; giấy phép là "không độc quyền, không thể chuyển nhượng, không thể cấp phép lại và có thể thu hồi"; mọi sử dụng vượt phạm vi bị cấm trừ khi có thoả thuận riêng bằng văn bản. Vbee nêu mình giữ bản quyền và "quyền thương mại hoá" các giọng do mình cung cấp. — [Điều khoản Vbee AIVoice](https://policy.vbee.vn/chinh-sach-va-dieu-khoan/dieu-khoan-su-dung-dich-vu-vbee-aivoice)
- Điều 4.1: Vbee AITalk là chủ sở hữu website, ứng dụng, công nghệ, nhãn hiệu; không nội dung nào chuyển giao các quyền đó cho khách hàng. — [Điều khoản Vbee AIVoice](https://policy.vbee.vn/chinh-sach-va-dieu-khoan/dieu-khoan-su-dung-dich-vu-vbee-aivoice)
- Điều 4.3: "Mọi hành vi sao chép, trích dẫn, sửa đổi, phân phối, xuất bản, lưu thông hoặc tái sử dụng" nội dung trên website/ứng dụng bị cấm nếu không có chấp thuận trước bằng văn bản; dùng "vì mục đích thương mại hoặc bất kỳ mục đích nào khác" cũng cần chấp thuận văn bản (điều này nói về nội dung website/ứng dụng, không rõ có bao trùm Dữ liệu đầu ra không). — [Điều khoản Vbee AIVoice](https://policy.vbee.vn/chinh-sach-va-dieu-khoan/dieu-khoan-su-dung-dich-vu-vbee-aivoice)
- Bản điều khoản chính KHÔNG có điều khoản riêng về dịch ngược (reverse engineering) hay cấm dùng output huấn luyện/phát triển mô hình AI khác; Điều 3.1.6 chỉ cho Vbee dùng dữ liệu khách hàng để "cải tiến, phát triển sản phẩm". — [Điều khoản Vbee AIVoice](https://policy.vbee.vn/chinh-sach-va-dieu-khoan/dieu-khoan-su-dung-dich-vu-vbee-aivoice)
- Phụ lục 03 (Nội dung và hành vi bị cấm): 1.6(a) cấm "Can thiệp trái phép vào mã nguồn, API, cơ sở dữ liệu hoặc các thành phần kỹ thuật của Dịch vụ"; cấm "Sử dụng phần mềm, script, bot, công cụ tự động… để khai thác dịch vụ vượt quá hạn mức đã thanh toán hoặc được cấp phép"; cấm "Tải, sao chép, lưu trữ hoặc phân phối tệp âm thanh hoặc các Dữ liệu đầu ra khác" bằng phương thức không được phép; 1.4(b) cấm "Nội dung, hành vi mạo danh cá nhân, tổ chức khác mà không có sự cho phép". Chế tài (Điều 2): gỡ nội dung, giới hạn truy cập, tạm ngừng dịch vụ, báo cáo cơ quan chức năng, "Yêu cầu khách hàng bồi thường toàn bộ thiệt hại thực tế gây ra cho Vbee AITalk". — [Phụ lục 03](https://policy.vbee.vn/chinh-sach-va-dieu-khoan/dieu-khoan-su-dung-dich-vu-vbee-aivoice/phu-luc-03-noi-dung-va-hanh-vi-bi-cam.md)
- Phụ lục 01 (Voice Cloning), Điều 3.1: "Giọng nói gốc phải là giọng nói của khách hàng hoặc đã được sự đồng ý và ủy quyền từ chủ sở hữu giọng nói"; "Không thực hiện sao chép giọng nói của bất kỳ bên thứ ba nào khác mà không có sự đồng ý rõ ràng bằng văn bản"; Điều 3.3: "Khách hàng chịu hoàn toàn trách nhiệm về mục đích sử dụng Giọng nói nhân bản". — [Phụ lục 01 Điều 3](https://policy.vbee.vn/chinh-sach-va-dieu-khoan/dieu-khoan-su-dung-dich-vu-vbee-aivoice/phu-luc-01-dich-vu-voice-cloning/dieu-3.-quyen-va-nghia-vu-cua-khach-hang.md)
- Theo blog Vbee, giọng trong thư viện cộng đồng được dùng thương mại nếu tuân thủ phụ lục cấm; Vbee có quyền đổi điều khoản bất kỳ lúc nào không cần báo trước. — [Blog Vbee: Điều khoản dịch vụ](https://vbee.vn/blog/dieu-khoan-dich-vu/)
- Danh mục trang chính sách (llms.txt) không có trang điều khoản API riêng; có Chính sách thanh toán (cập nhật 15/07/2025). — [policy.vbee.vn/llms.txt](https://policy.vbee.vn/llms.txt)

### Inferences
- "Sở hữu file audio" ≠ "được dùng giọng để tạo giọng mới". File output có thể dùng thương mại trong video (đó là mục đích gói trả phí), nhưng huấn luyện/zero-shot một mô hình để tái tạo GIỌNG thư viện là khai thác chính tài sản Vbee giữ lại theo Điều 4.2 (giọng, quyền thương mại hoá), nên nhiều khả năng bị coi là sử dụng vượt phạm vi giấy phép. Chưa có câu chữ trực tiếp, nên đây là điểm mơ hồ, không phải "được phép".
- Rủi ro hợp đồng thực tế: bị khoá tài khoản (mất gói Special năm đang dùng) và đòi bồi thường thiệt hại thực tế. Vbee có động cơ thương mại rõ (giọng là sản phẩm của họ).
- Nếu dùng chính tính năng Voice Cloning của Vbee để clone "Vy" (đưa audio Vy vào), điều đó vi phạm thẳng Phụ lục 01 Điều 3.1 (giọng gốc không phải của khách hàng, không có văn bản đồng ý).

### Gaps
- Không tìm thấy điều khoản API riêng hay điều khoản gói Special/doanh nghiệp; hợp đồng điện tử mẫu ở policy.vbee.ai chưa đọc hết.
- Chưa xác minh bản điều khoản "cho ứng dụng điện thoại" có khác về huấn luyện mô hình.
- Không có phán quyết hay tranh chấp công khai nào về việc khách hàng huấn luyện mô hình trên output Vbee.

## (b) "Vy quảng cáo" có phải giọng một người thật?

### Takeaway
Không có nguồn công khai nêu tên người thu giọng "Vy quảng cáo". Nhưng CEO Vbee xác nhận giọng thư viện được dựng từ bản thu của người thật (cộng tác viên thu âm, MC, người đọc chuyên nghiệp), nên rất có khả năng giọng này có một người thật phía sau.

### Cited Findings
- Blog Vbee liệt kê "Vy Quảng Cáo" trong nhóm giọng quảng cáo: giọng nữ mềm, rõ, hợp quảng cáo sản phẩm trẻ em, gia đình, mỹ phẩm; "Tường Vy" là giọng khác. — [Blog Vbee: Quảng cáo âm thanh](https://vbee.vn/blog/phan-mem-va-cong-cu-so/quang-cao-am-thanh/)
- "MC Tường Vy" là giọng cao cấp Vbee ra mắt năm 2022, có ghi rõ là MC; không nguồn nào nối "Tường Vy" với "Vy quảng cáo". — [Nhịp Cầu Đầu Tư](https://m.nhipcaudautu.vn/doanh-nghiep/vbee-ra-mat-giong-doc-moi-tuong-vy--content-creator-video-editor-khong-the-bo-qua-3347555/)
- CEO Vbee Hồ Minh Đức (VnExpress 9/6/2026): dữ liệu giọng đến từ cộng tác viên thu âm, MC, người đọc chuyên nghiệp, và một phần nguồn có bản quyền công khai; "Chúng tôi chủ động tìm người có giọng đọc phù hợp"; từng có người dùng báo một giọng AI giống giọng mình, công ty phải truy lại dữ liệu huấn luyện. — [VnExpress: "Bán giọng nói" để dạy AI](https://vnexpress.net/ban-giong-noi-de-day-ai-5083283.html)
- Mâu thuẫn: một bài Viettel Store nói giọng Vbee cấp phép từ Nuance, Acapela, NeoSpeech; trái với lời CEO, có thể lỗi thời. — [Viettel Store](https://viettelstore.vn/tin-tuc/vbee-ai-giai-phap-chuyen-van-ban-thanh-giong-noi-thong-minh)

### Inferences
- Vì có người thật phía sau, nhân bản "Vy" chồng hai lớp quyền: quyền hợp đồng/thương mại của Vbee VÀ quyền nhân thân (giọng) của người thu âm, cộng các điều khoản họ ký với Vbee (thường giới hạn việc dùng giọng vào sản phẩm Vbee). Người đó không đồng ý cho bên thứ ba.
- Hậu tố "_vc" trong mã giọng có thể gợi ý giọng được làm bằng voice cloning, nhưng đây là suy đoán.

### Gaps
- Danh tính người thu giọng Vy, và hợp đồng giữa họ với Vbee, không công khai.

## (c) Pháp luật Việt Nam liên quan đến giọng nói và AI

### Takeaway
Việt Nam không có "quyền đối với giọng nói" thành văn riêng; giọng được bảo vệ chủ yếu qua quyền nhân thân (BLDS 2015), Luật Quảng cáo, và từ 1/3/2026 qua Luật Trí tuệ nhân tạo (134/2025/QH15) buộc gắn nhãn nội dung AI mô phỏng giọng người thật. Luật SHTT sửa đổi (hiệu lực 1/4/2026) cho phép dùng dữ liệu để huấn luyện AI nếu không "ảnh hưởng bất hợp lý" đến quyền chủ sở hữu, nhưng việc tạo bản sao giọng để thay thế sản phẩm của chủ sở hữu khó lọt vào ngoại lệ đó.

### Cited Findings
- Điều 32 BLDS 2015 bảo vệ quyền của cá nhân đối với HÌNH ẢNH (cần đồng ý; dùng thương mại phải trả thù lao); không nhắc giọng nói. Thực tiễn coi giọng là yếu tố nhận diện cá nhân, bảo vệ qua nhóm quyền nhân thân Điều 32-38. — [ACC Group: Điều 32 BLDS 2015](https://accgroup.vn/dieu-32-bo-luat-dan-su-2015); [Báo Tin Tức](https://baotintuc.vn/phap-luat/bao-dam-quyen-nhan-than-cua-ca-nhan-trong-bo-luat-dan-su-2015-20170102082611780.htm)
- KTSG (20/5/2026, GV Lawyers): "Luật pháp Việt Nam hiện hành vẫn chủ yếu bảo vệ các yếu tố này dưới góc độ quyền nhân thân và chỉ một phần thương mại"; "chưa có tiền lệ về việc bảo hộ giọng nói cá nhân"; Luật SHTT (sửa 2009, 2019, 2022, 2025) bảo hộ nhãn hiệu âm thanh nếu có tính phân biệt và thể hiện dạng đồ hoạ; Luật Quảng cáo cấm dùng hình ảnh cá nhân để quảng cáo khi chưa được phép. — [Tuổi Trẻ/KTSG: Bảo hộ giọng nói và hình ảnh cá nhân trong kỷ nguyên AI](https://tuoitre.vn/saigontimes/bao-ho-giong-noi-va-hinh-anh-ca-nhan-trong-ky-nguyen-ai/)
- Luật SHTT không bảo vệ trực tiếp "giọng nói"; giọng nghệ sĩ có thể được bảo vệ qua quyền nhân thân và quyền liên quan (quyền của người biểu diễn, như bảo vệ sự toàn vẹn của cuộc biểu diễn). — [Bản quyền Việt Nam](https://vietnamcopyright.com.vn/su-dung-ai-voice-gia-giong-nghe-si-co-pham-luat/)
- Luật SHTT sửa đổi, hiệu lực 1/4/2026, cho phép dùng dữ liệu cho nghiên cứu, thử nghiệm, huấn luyện AI nếu "không ảnh hưởng bất hợp lý" đến quyền, lợi ích hợp pháp của chủ sở hữu (theo VnExpress; chưa đọc nguyên văn điều luật). — [VnExpress](https://vnexpress.net/ban-giong-noi-de-day-ai-5083283.html)
- Luật Trí tuệ nhân tạo số 134/2025/QH15, thông qua 10/12/2025, hiệu lực 1/3/2026, 8 chương 35 điều; âm thanh, hình ảnh, video do AI tạo hoặc chỉnh sửa nhằm mô phỏng ngoại hình, giọng nói của người thật bắt buộc gắn nhãn dễ nhận biết; nội dung AI phải đánh dấu dạng máy đọc theo quy định Chính phủ. — [Tuổi Trẻ](https://tuoitre.vn/quoc-hoi-lan-dau-thong-qua-luat-tri-tue-nhan-tao-yeu-cau-gan-nhan-cac-san-pham-ai-20251210154340787.htm); [Nhân Dân](https://nhandan.vn/luat-tri-tue-nhan-tao-thiet-lap-co-che-kiem-soat-lua-dao-cong-nghe-cao-post936369.html); [Techz](https://www.techz.vn/209-326-2-luat-tri-tue-nhan-tao-chinh-thuc-ap-dung-tu-1-3-noi-dung-ai-bat-buoc-phai-gan-nhan-deepfake-lua-dao-bi-cam-ylt680911.html)
- Báo PLO: lần đầu luật cấm dùng AI để giả mạo người khác. — [PLO](https://plo.vn/lan-dau-tien-luat-quy-dinh-cam-dung-tri-tue-nhan-tao-de-gia-mao-nguoi-khac-post886328.html)
- Luật An ninh mạng 2025 cấm lợi dụng AI, deepfake giả mạo hình ảnh, lời nói để vi phạm pháp luật. — [Công an Cần Thơ](https://congan.cantho.gov.vn/tuyen-truyen-pho-bien-giao-duc-phap-luat/ai-deepfake-va-du-lieu-ca-nhan-se-duoc-quan-ly-chat-theo-luat-an-ninh-mang-2025-7934.html)
- LS Cao Ngọc Sơn: dùng AI giả giọng, hình người nổi tiếng để bán hàng vi phạm quyền nhân thân theo BLDS, có thể bị xử lý hình sự về lừa đảo (vụ Mỹ Tâm bị giả hình và giọng). — [PLO](https://plo.vn/coi-chung-bi-xu-hinh-su-khi-dung-ai-gia-giong-noi-hinh-anh-nguoi-noi-tieng-post880903.html)
- Vụ việc ở Việt Nam: Nhân Dân nêu giọng nghệ sĩ nhóm Đạt Phi, MC Lại Văn Sâm, Hữu Bằng, Thế Cương bị nhân bản cho quảng cáo trên mạng; giọng nhạc sĩ Nguyễn Đình Toàn bị nhân bản đọc video "dạy đời". Không thấy bản án nào. — [Nhân Dân: Khi tiếng nói con người bị nhân bản vô tính](https://nhandan.vn/khi-tieng-noi-con-nguoi-bi-nhan-ban-vo-tinh-post956399.html)
- Dân Trí (7/2026): diễn viên lồng tiếng (chủ yếu Trung Quốc) bị AI sao giọng, phải chứng minh mình là thật. — [Dân Trí](https://dantri.com.vn/lao-dong-viec-lam/bi-ai-cuop-giong-dien-vien-long-tieng-phai-chung-minh-minh-la-that-20260716143205502.htm)
- Cục SHTT (ông Trần Lê Hồng): bảo hộ giọng nói giờ cần quan tâm nghiêm túc; khó ở chỗ xác định yếu tố nào cấu thành một giọng. CEO Vbee: Việt Nam chưa có chuẩn xác định AI có sao giọng một cá nhân cụ thể hay không. — [VnExpress](https://vnexpress.net/ban-giong-noi-de-day-ai-5083283.html)

### Inferences
- Rủi ro pháp lý dân sự trực tiếp với người thu giọng Vy là có nhưng khó thực thi (họ ẩn danh, chưa có án lệ). Rủi ro lớn nhất vẫn là hợp đồng với Vbee.
- Luật AI 2026: nếu giọng nhân bản bị coi là "mô phỏng giọng nói của người thật" thì video phải gắn nhãn. Kênh hiện đăng với `containsSyntheticMedia: false` (theo `video-retention.md`); dùng giọng nhân bản một người thật mà không gắn nhãn có thể trái nghĩa vụ này. (Dùng Vbee TTS gốc cũng là nội dung AI; mức áp dụng nghĩa vụ gắn nhãn cho kênh cá nhân cần nghị định hướng dẫn.)
- Ngoại lệ huấn luyện AI của Luật SHTT sửa đổi khó áp dụng: mục đích là thay thế sản phẩm Vbee bằng bản sao giọng của họ, đúng loại "ảnh hưởng bất hợp lý". Ngoài ra output TTS không chắc là "cuộc biểu diễn" được bảo hộ quyền liên quan, nên lập luận vi phạm quyền người biểu diễn yếu hơn lập luận hợp đồng và nhân thân.

### Gaps
- Chưa đọc nguyên văn Luật AI 134/2025 (Điều 11 về nhãn), mức phạt cuối cùng và nghị định hướng dẫn gắn nhãn; chưa đọc nguyên văn điều khoản ngoại lệ huấn luyện AI của Luật SHTT sửa đổi 2025.
- Chưa kiểm tra Luật Bảo vệ dữ liệu cá nhân 2025 / Nghị định 13/2023 có coi giọng là dữ liệu sinh trắc nhạy cảm không (có thể liên quan nếu giọng định danh được người thu).
- Luật Công nghiệp công nghệ số: không tìm được điều khoản cụ thể về giọng nói trong lượt nghiên cứu này.
- Không tìm thấy vụ kiện/bản án nào tại Việt Nam về nhân bản giọng TTS thương mại.

## (d) Chính sách YouTube

### Takeaway
YouTube buộc khai báo nội dung tổng hợp chân thực, ví dụ làm người thật như đang nói điều họ không nói; nhân bản giọng CỦA CHÍNH MÌNH để lồng tiếng thì không phải khai báo. Người có giọng bị mô phỏng có thể yêu cầu gỡ qua quy trình khiếu nại quyền riêng tư, và gắn nhãn không chặn được khiếu nại đó. Gắn nhãn không ảnh hưởng kiếm tiền; không khai báo nhiều lần có thể bị phạt đến mức rút khỏi YPP.

### Cited Findings
- Phải khai báo nội dung GenAI "Makes a real person appear to say or do something they didn't do", "Generates a realistic scene that didn't actually occur"…; "Cloning one's own voice to create voice overs or dubs" được xếp là chỉnh sửa nhỏ, không cần khai báo. — [YouTube Help: Disclosing use of altered or synthetic content](https://support.google.com/youtube/answer/14328491)
- "Creators who consistently choose not to disclose this information may be subject to manual application of a label" và có thể bị "penalties from YouTube, including removal of content or suspension from the YouTube Partner Program"; "Disclosing AI content alone won't limit a video's audience or impact its eligibility to earn money." — [YouTube Help](https://support.google.com/youtube/answer/14328491)
- Ví dụ của YouTube về dùng hình ảnh người thật gồm "synthetically generating a person's voice to narrate a video"; khai báo bắt đầu 18/3/2024. — [YouTube Blog](https://blog.youtube/news-and-events/disclosing-ai-generated-content/)
- Người ta có thể yêu cầu gỡ nội dung AI mô phỏng một cá nhân nhận diện được, kể cả giọng, qua quy trình khiếu nại quyền riêng tư; YouTube xét: có phải tổng hợp, có khai báo không, có chân thực không, có tính nhại/châm biếm/lợi ích công cộng, có phải người nổi tiếng trong hành vi nhạy cảm (kể cả quảng cáo sản phẩm). — [YouTube Blog: Responsible AI innovation](https://blog.youtube/inside-youtube/our-approach-to-responsible-ai-innovation/); [Shelly Palmer](https://shellypalmer.com/2024/07/you-can-ask-youtube-to-take-down-ai-generated-content-that-simulates-your-face-or-voice/)
- Likeness detection (giống Content ID nhưng cho gương mặt) đang thử nghiệm; nhận diện giọng hát tổng hợp trong Content ID đang thí điểm với đối tác âm nhạc; chưa xác nhận được bản cho giọng nói thường. — [How YouTube Works: AI](https://www.youtube.com/howyoutubeworks/ai/); [YouTube Blog](https://blog.youtube/inside-youtube/our-approach-to-responsible-ai-innovation/)

### Inferences
- Giọng TTS chung chung không mô phỏng ai thì YouTube chưa có ví dụ rõ. Nhưng một bản sao giọng người thu Vy là "giọng của một người thật", nên rủi ro là: (1) phải khai báo; (2) người thu hoặc Vbee có thể khiếu nại quyền riêng tư; (3) Vbee có thể gửi khiếu nại bản quyền/hợp đồng ngoài YouTube.
- Rủi ro bị YouTube tự phát hiện bằng máy hiện thấp (chưa có Content ID cho giọng nói thường), rủi ro chủ yếu đến từ khiếu nại.

### Gaps
- Không có tiền lệ công khai về khiếu nại YouTube cho giọng TTS thương mại bị nhân bản.

## (e) Cách các hãng khác xử lý nhân bản không đồng ý và huấn luyện trên output

### Takeaway
Các hãng lớn đều cấm rõ ràng điều mà điều khoản Vbee chỉ ngầm hiểu: ElevenLabs cấm dùng output để huấn luyện bất kỳ mô hình AI nào và cấm nhân bản giọng người sống khi chưa đồng ý; Google Cloud cấm dùng output để tạo mô hình tương tự hoặc thay thế; Microsoft đòi người dùng chỉ được tạo giọng từ giọng của chính mình, ghi âm câu đồng ý. Đây là chuẩn ngành.

### Cited Findings
- ElevenLabs Prohibited Use Policy §12 cấm "Using our Services or Output to develop, train, fine-tune, or improve any AI model or service" và "…to research or develop products or services that compete with ours"; §3 cấm "Cloning, synthesizing, or impersonating the voice… of any living individual" "without their explicit and informed consent"; §8 cấm dịch ngược và vượt "voice verification systems such as Voice CAPTCHA". — [ElevenLabs Use Policy](https://elevenlabs.io/use-policy)
- ElevenLabs Terms §4(c)(ii): "you retain all rights in and to your Output"; §4(g): không tạo Output khi không có đủ quyền cần thiết. — [ElevenLabs Terms of Use](https://elevenlabs.io/terms-of-use)
- Google Cloud Service Specific Terms §17(a): khách hàng không dùng AI/ML Service hoặc Generated Output "to develop a similar or competing product or service"; §17(b): không dùng output để "(i) substitute, replace, or circumvent the use of a Google Model… or (ii) create or improve models similar to a Google Model". — [Google Cloud Service Specific Terms](https://cloud.google.com/terms/service-terms)
- Microsoft AI Code of Conduct (v4.0, 1/5/2026): cấm "impersonate any person without explicit and valid consent"; với tính năng giọng cá nhân hoá, người dùng "may create voice models based only on their own voice", "may not use any pre-existing recordings", phải ghi âm câu đồng ý do Microsoft cung cấp để đối chiếu giọng; phải công bố tính tổng hợp của giọng. — [Microsoft Code of Conduct for AI Services](https://learn.microsoft.com/en-us/legal/ai-code-of-conduct)
- So sánh thứ cấp: Microsoft đòi cam kết có văn bản đồng ý của voice talent; Google và OpenAI đòi câu đồng ý ghi âm; Professional Voice Clone của ElevenLabs chỉ tạo được từ giọng của chính chủ tài khoản. — [Forasoft](https://www.forasoft.com/learn/ai-for-video-engineering/articles-ai/elevenlabs-pricing-voice-cloning-no-fakes-act)

### Inferences
- Nếu sau này kênh chuyển sang ElevenLabs (theo kế hoạch đa kênh), không được dùng output ElevenLabs để huấn luyện mô hình riêng; điều này cấm rõ, không mơ hồ như Vbee.
- Thực tiễn ngành cho thấy một toà án/trọng tài sẽ dễ hiểu ý định của Vbee theo hướng cấm, dù câu chữ Vbee yếu hơn.

### Gaps
- Chưa đọc phần Text-to-Speech/Custom Voice của Google Cloud terms (trang bị cắt).

## (f) Phương án hợp pháp: nhân bản giọng của chính mình hoặc thuê người thu, có đồng ý bằng văn bản

### Takeaway
Nhân bản giọng chủ kênh hoặc giọng người được thuê, có hợp đồng văn bản cấp quyền nhân bản AI, là cách duy nhất sạch về cả hợp đồng, nhân thân và YouTube (giọng của chính mình không cần khai báo). Giá thị trường Việt Nam cho buổi thu đủ rẻ: vài trăm nghìn đến hơn 1 triệu đồng/giờ cho "AI voice trainer"; phòng thu 400-550 nghìn đồng/giờ.

### Cited Findings
- Người làm "AI voice trainer" ở Hà Nội được trả vài trăm nghìn đến hơn 1 triệu đồng/giờ, việc không đều; người đọc sách nói nhận 5.000-7.000 đồng/phút đọc; tin tuyển trả theo giờ, số câu hoặc khối lượng dữ liệu, có khi đòi giọng vùng miền, giới, tuổi cụ thể; chuyên gia PTIT khuyên phải nói rõ giọng dùng ở đâu, thế nào. — [VnExpress 9/6/2026](https://vnexpress.net/ban-giong-noi-de-day-ai-5083283.html)
- Giá thu âm 2025: lồng tiếng phim 200-500 nghìn/phút; sách nói 3-8 triệu/giờ thành phẩm; quảng cáo 30 giây 0,5-3 triệu tuỳ người. — [content.vn](https://content.vn/production/video/thu-am/)
- Phòng thu TP.HCM: 550 nghìn/giờ (voice talent), 800 nghìn/giờ (TVC truyền hình), 1 triệu/giờ (TVC lớn, lồng tiếng phim). — [Nguyễn Báu Studio](https://nguyenbau.studio/dich-vu-thu-am-quang-cao-chuyen-nghiep-chat-luong-cao/)
- Thuê phòng không người đọc 390 nghìn/giờ; giọng đọc rao bán 350-900 nghìn/bài. — [thuamviet.com](https://thuamviet.com/bang-gia/thu-am-quang-cao)
- Freelancer trên Beelancer: 1 triệu đồng cho file dưới 1 phút; 2-3 triệu cho TVC 15-30 giây. — [Beelancer](https://www.beelancer.vn/dich-vu/long-tieng/voice-talent-thu-am-giong-noi/)
- YouTube không đòi khai báo khi "Cloning one's own voice to create voice overs or dubs". — [YouTube Help](https://support.google.com/youtube/answer/14328491)
- Vbee chính nó có dịch vụ clone giọng của chính khách hàng (đọc kịch bản do Vbee cung cấp) và sở hữu thuộc về bên cung cấp dữ liệu. — [Phụ lục 01 Điều 3](https://policy.vbee.vn/chinh-sach-va-dieu-khoan/dieu-khoan-su-dung-dich-vu-vbee-aivoice/phu-luc-01-dich-vu-voice-cloning/dieu-3.-quyen-va-nghia-vu-cua-khach-hang.md)

### Inferences
- Ước tính thô (suy luận, chưa có báo giá thật): bộ dữ liệu fine-tune 1-3 giờ sạch cần khoảng 3-8 giờ thu → khoảng 2-8 triệu đồng tiền người đọc + phòng thu, cộng phí cấp quyền nhân bản AI vĩnh viễn (không có mức thị trường công khai; nên thương lượng riêng, có thể bằng vài lần tiền thu).
- Hợp đồng nên ghi: đồng ý nhân bản giọng bằng AI; phạm vi (kênh YouTube/Facebook, thương mại, thời hạn, lãnh thổ); độc quyền hay không; quyền rút lại và xoá mô hình; cấm dùng giọng cho nội dung lừa đảo/chính trị; thù lao; ghi âm câu đồng ý (theo mẫu Microsoft) làm bằng chứng. Cần luật sư soạn.
- Chủ kênh cần giọng miền Nam (Vy là giọng Sài Gòn): khi thuê, tuyển giọng nữ miền Nam, có thể nhờ đọc theo phong cách quảng cáo/kể chuyện giống Vy mà không sao chép giọng một người cụ thể.

### Gaps
- Không tìm được bảng giá công khai cho "bán quyền nhân bản giọng AI" (voice licensing buyout) ở Việt Nam.
