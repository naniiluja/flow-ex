# Gemini viết lời đọc, Claude kiểm dữ kiện (quy trình từ 28/11/2026)

> **Cập nhật 4/12/2026:** chủ kênh tự đưa kịch bản; Rem không viết, không sửa, không fact check, không có cổng `FACTCHECK.md` hay cổng giọng (chủ kênh: "bạn chỉ kiểm soát chất lượng video thôi"). Tài liệu này chỉ còn dùng khi chủ kênh nhờ Gemini viết giúp; mọi câu nói về fact check, `SAI 0`, hook chặn giọng bên dưới là quy trình cũ.

Chủ kênh chốt sau khi so ba bản của bài "20 Stand ngố": "kệ cha phần máy soát đi... giờ để gemini viết hay hơn. claude giờ chỉ có là fact check. xong nếu sai fact thì đưa gemini viết lại". Bản Gemini cách 1 (chỉ đưa nguồn Nhật, Gemini tự dịch và viết) được chọn hơn bản Rem và bản Gemini viết lại từ bản Rem. Quy trình này THAY cho "Rem tự viết" và cổng soát 13 mục trong các tài liệu cũ.

## Việc của từng bên

- **Gemini viết**: nhận bộ quy tắc, bản mẫu Jian và nguồn, viết toàn bộ lời đọc.
- **Claude kiểm dữ kiện và chỉ sửa đúng câu sai dữ kiện** (không viết lại văn, không đổi giọng): đối chiếu từng khẳng định với FACTS.md, JoJo Wiki (WebFetch) và bản chép video nguồn, ghi `FACTCHECK.md`. Không chạy `check_script.py`, `check_clauses.py`, `listen_check.py`, không lập `GRAMMAR.md`, không chấm 34 tiêu chí (chủ kênh bỏ). Chủ kênh vẫn duyệt bản cuối và vẫn là người sửa chữ ("Chô li nói" thành "Chô li", 28/11).
- Dữ kiện nào wiki và video nguồn cãi nhau thì lời đọc theo wiki, trừ khi chủ kênh duyệt giữ; ghi mục đó là LỆCH và hỏi chủ kênh.

## Các bước

1. Gom tệp: `scripts/gemini_bundle.sh <film-dir> <out-dir>` ra 01 (quy tắc), 02 (bản mẫu Jian), 03 (FACTS), 04.. (nguồn `ref/*.txt`). Đặt `<out-dir>` trong thư mục scratchpad của phiên (`file_upload` chỉ nhận tệp trong các thư mục phiên được phép).
2. Mở Gemini bằng Claude in Chrome: `tabs_context_mcp` (createIfEmpty), `navigate https://gemini.google.com/app`, `find` nút "Bật cuộc trò chuyện tạm thời" rồi bấm, bấm "Nội dung tải lên và công cụ" để hiện ô file ẩn, `find` "file-input", `file_upload` các tệp (tối đa vài tệp, tổng dưới 10 MB).
3. Gõ lời nhắc MỘT đoạn (không xuống dòng) vào ô "Nhập câu lệnh cho Gemini", Return. Mọi lần `type` và `key` phải truyền `tabId` (đã có lần gõ nhầm sang tab khác). Chỉ gõ chữ Unicode thường, đừng dùng escape `\u` (một lần gõ ra "nhói" thay vì "nói").
4. Video dài: bảo Gemini viết theo PHẦN (mỗi phần năm mục, "viết xong dừng chờ tôi nói tiếp"), nhắc lại kỷ luật "dữ kiện chỉ lấy từ nguồn, không thêm" ở mỗi phần, vì phần sau dễ trượt.
5. Lấy chữ: bấm nút "Sao chép" dưới từng câu trả lời (`find` "Sao chép", `scroll_to` rồi `left_click`), rồi `pbpaste > tệp` trong Bash. JS `navigator.clipboard.writeText` treo; `javascript_tool` cắt kết quả ~1.000 ký tự, chỉ dùng để đếm độ dài.
6. Kiểm dữ kiện (Claude): ghi `FACTCHECK.md` (bảng câu sai | nguồn đúng, mục LỆCH, kết bằng dòng riêng `SAI 0` khi hết lỗi). Cái nào Gemini tự thêm mà nguồn không có (tên lạ, "chính X cũng thừa nhận", lời kêu gọi bình luận) tính là sai. Cả những câu nhắc "video gốc", "chủ video gốc", "người làm video gốc" cũng tính là sai (video là của chủ kênh, `script-writing.md`): Claude đổi đúng câu đó sang ý của người kể ("mình so...", "đầu tiên mình tính..."), và dặn Gemini ngay trong lời nhắc đầu tiên.
7. Có câu sai: **Claude tự sửa đúng những câu sai dữ kiện, tối thiểu (đổi đúng cụm sai), tuyệt đối không viết lại cả đoạn hay cả bài, không hỏi chủ kênh** (chủ kênh, 28/11/2026: "chỉ sửa những chỗ sai fact chứ không được sửa toàn văn, từ sau trở đi đều như thế, không cần phải hỏi tôi"). Dữ kiện wiki và video nguồn cãi nhau thì theo wiki. Câu chỉ có ở video nguồn và wiki không nói thì giữ. Ghi từng sửa vào `FACTCHECK.md` (câu cũ, câu mới, nguồn), kiểm lại câu vừa sửa. Gemini chỉ được gọi lại khi cả bài hỏng (ví dụ bỏ nguồn), không phải cho từng câu sai.
8. Tạo lại `story-vy.txt` (mỗi câu mở bằng `<|prosody:speed_fast|>`, đoạn cách nhau dòng trống), rồi hook giọng mới cho gen khi `FACTCHECK.md` có `SAI 0` và mới hơn `story.md`.
9. Đóng các tab đã mở (cuộc trò chuyện tạm thời tự huỷ).

## Bẫy đã gặp

- Gemini bỏ lời nhắc hoàn toàn và trả bản đánh giá thay vì bản viết lại khi bị đưa bản nháp có sẵn: nhắc lại "không nhận xét, chỉ xuất lời đọc đã viết lại".
- Bản "dịch từ nguồn Nhật" câu rất dài (42 từ một câu) và Gemini hay tự thêm tên (ví dụ "Wu Tomoki" thay cho Urban Guerrilla). Chủ kênh vẫn chọn nó vì lời hay hơn: kiểm dữ kiện chặt, đừng sửa độ dài.
- Danh sách tên nhân vật trong nguồn chép lời Nhật hay bị máy nghe sai; luôn đối chiếu wiki.
