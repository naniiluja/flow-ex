# Chấm kịch bản và giới hạn cảnh

> **Cập nhật 28/11/2026:** cổng soát bằng máy, bảng 6 mục tự phản biện, `LISTEN.md` và agent kiểm chứng đã bỏ cho video Chô li (chủ kênh: "kệ cha phần máy soát"). Còn lại duy nhất một cổng: Claude kiểm dữ kiện và ghi `FACTCHECK.md` kết bằng `SAI 0`, câu sai dữ kiện thì Claude tự sửa đúng câu đó (không viết lại, không hỏi chủ kênh). Phần dưới giữ làm tư liệu (bảng lỗi viết đã gặp, công thức thời lượng).

Làm sau khi viết (`script-writing.md`) và TRƯỚC khi tạo project hoặc gen audio.

## Tự phản biện: 6 mục, mỗi mục kèm câu trích dẫn

Chấm "Có" mà không trích câu là chưa chấm (đã bị người dùng chê "không đúng ngữ pháp và quy định" vì chấm đạt bằng lời). Mục nào "Không" thì sửa rồi chấm lại.

1. Hook nêu cái gì đang bị đe doạ hoặc gây tò mò, không chỉ giới thiệu chủ đề.
2. Có ít nhất một chi tiết cụ thể (số, tên riêng, thời điểm) mỗi khoảng 15 giây.
3. Câu nào xoá đi mà nghĩa không đổi thì xoá; liệt kê câu đã xoá.
4. Kết vòng lại hook (payoff thật sự xuất hiện ở đoạn kết).
5. Đọc to có giống người nói: đếm khuôn câu AI, từ Hán Việt hoa mỹ, chỗ phải ngừng lấy hơi giữa câu.
6. Người chưa biết gì theo kịp: mỗi đại từ chỉ ra nó trỏ về ai, mỗi tên riêng chỉ ra câu giới thiệu nó.

Kiểm bằng máy được thì chạy máy: đếm từ, câu, độ dài câu, em-dash, chữ số, chuẩn NFC. Sau khi có audio, nghe hoặc đo `silencedetect` trước khi render cả video.

## Lỗi viết đã gặp

| Lỗi | Cách tránh |
|---|---|
| Từ mượn nước ngoài ("nữ hoàng" cho Lý Chiêu Hoàng) | Dùng thuật ngữ bản địa của thời đó |
| Đại từ trỏ nhầm ("sợ người ta nhớ đến ông": ông nào?) | Gọi tên hoặc chức danh |
| Quy chiếu không có gốc ("năm ấy" khi chưa nêu năm) | Nêu trước rồi mới "ấy", "đó" |
| Sai thì ("đang làm vua, rồi tự nhường") | "đã làm vua, rồi tự nhường" |
| Dấu phẩy chen ("chép, rằng") | "chép rằng" |
| Mâu thuẫn dữ kiện giữa cảnh (trường bỏ trống mười năm nhưng sổ ghi ngày trường đóng cửa) | Đọc liền các cảnh, soát hai câu có cãi nhau |
| Hai "vua" trong một truyện | Chỉ một người là "vua" |
| Kết kiểu khẩu hiệu đứng trơ | Nối lại về hook |

## Thời lượng lời nói

`số_từ / 3,85 + số_dấu_ngắt_câu × 0,62` giây (`estimateNarrationSeconds` trong `packages/shared-schemas/src/presets.ts` là nguồn duy nhất), sai số lớn nhất 1,3%, đo trên MỘT giọng. Một tỉ lệ từ/giây phẳng đã sai ba lần vì trộn thời gian đọc với thời gian nghỉ; đổi giọng hoặc `clientPause` thì đo lại bằng một đoạn thật. Hệ số được fit khi mặc định còn `speed` 0,85 và ngắt câu 0,9s (chưa fit lại từ khi đổi sang 0,95 và 0,4s): trên truyện ma 3.502 từ, 235 dấu ngắt, công thức cho 1.055s còn audio thật 975s (lệch +8%), nên coi kết quả là cận trên và đo một cảnh thật trước khi chốt số từ. Chỉ trích sai số trên dữ liệu mà phép fit chưa thấy. Khoảng nghỉ giữa cảnh nằm NGOÀI công thức.

## Giới hạn cảnh cho pipeline gen audio từng cảnh

Chỉ áp khi KHÔNG dùng một file audio liền (`voice-tuning.md`): `tiktok` mỗi cảnh 3-6 giây (7-18 từ), `youtube` 8-16 giây (26-57 từ), vì mỗi cảnh là một ảnh tĩnh và cảnh dài thì trông đơ; đoạn ý dài hơn thì tách thành hai cảnh với hai `imagePrompt`. Truyện kể một mạch thì cảnh dài 20-70 từ là bình thường.

## Soát bắt buộc trước khi đưa người dùng xem (người dùng yêu cầu, 2026-10-28)

Mỗi lần có kịch bản, storyboard hay video (kể cả do agent làm và reviewer đã chấm), tự soát rồi SỬA trước khi đưa:
1. Khoanh tròn: có nhiều quá không (tối đa một vòng mỗi nhịp, chỉ khi có vật cần chứng minh), có khoanh đúng vật
   mà lời đọc đang nói và đang thấy trong khung không (phóng to để xác nhận). Nhãn chữ trên hình soát cùng cách.
   Không nhãn/mũi tên giải thích câu đùa ("tư vấn đa cấp", "bậc thang", "ảnh thờ bỏ túi": người dùng chê "xàm",
   2026-10-29); hình tự nói được thì không chỉ. Chỉ giữ: tên nhân vật một lần, bằng chứng mà hình không tự nói được
   (bìa sách tiếng Nhật), một vòng cho payoff.
2. Chính tả: `check_script.py` rồi đọc tay theo bảng tự soát của vi-writing-guide, cả chữ trên hình.
3. Kịch bản có xàm, có nhạt không: móc 3 giây đầu, payoff thật, câu đùa khoảng 15 giây một lần, không khuôn câu AI.
   Nhạt thì viết lại, không đưa.

## Kiểm chứng độc lập trước khi gọi Vbee (người dùng hỏi "script đã được fact check đàng hoàng chưa", 2026-11-02)

- (2026-11-07) Không dùng agent kiểm chứng nữa: Rem tự tách mọi khẳng định, tự mở JoJo Wiki/nguồn Nhật/footage, ghi
  FACTS.md; câu nghi sai trong bản đã duyệt thì hỏi người dùng, không tự viết lại.
- Lần đầu chạy (Nhớ sai #2) bắt được 5 câu sai trong kịch bản đã duyệt, gồm một lỗi cốt lõi ("Memetaa" là tiếng cú
  đấm, không phải tiếng ếch). Câu sai phát hiện sau khi đã gen giọng thì phải đọc lại, dựng lại: rẻ nhất là kiểm trước.
- Agent có thể bỏ sót bản lưu nguồn trong thư mục phim (TV Tropes Common Knowledge): đưa đường dẫn bản lưu vào prompt,
  và tự xem lại mọi kết luận SAI/CHƯA CHẮC trước khi sửa.

## Soát một lần nghe bằng máy trước Vbee (chủ kênh, 2026-11-09)

Video dài Diego bị ẩn vài phút sau khi đăng, chủ kênh nhận xét "nghe chẳng hiểu mẹ gì" và "đáng nhẽ bạn phải review tường tận chứ đợi gen xong rồi tôi nghe". Kịch bản đó nêu 40 cái tên, có 52 cờ. Từ nay chạy `python3 ~/Developer/lemo-films/style-refs/listen_check.py <film> [--short]` để ghi `LISTEN.md`. Hook voice chặn mọi lần gọi Vbee cho tới khi `LISTEN.md` báo `FLAGS 0`. Các mục máy soát:
- Số tên riêng: tối đa 10 với video dài, 6 với Short. Tên chỉ nghe một hai lần thì gọi theo vai.
- Mọi phiên âm phải có trong `phien-am.md` và đã được chủ kênh duyệt bằng tai.
- Bản đọc cho Vbee không còn chữ Latin thô (Higgs thì ngược lại: giữ tên gốc, không phiên âm).
- Không có câu cụt ngay sau dấu chấm.
- Không có dấu hai chấm nằm ngoài ngoặc kép.

Cờ ngắt nghỉ của `qc_video.py` không còn được miễn.
