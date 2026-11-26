# Cách mở phim "what if Trái Đất ngừng quay" của các video nhiều view nhất

Ngày đo: 18/11/2026. Mục đích: học cách các video đứng đầu mở đầu để phim 90 giây dọc, pixel 3D, "What if Earth suddenly stopped spinning?" giữ người xem trong 1 đến 5 giây đầu.

## Cách chọn mẫu và giới hạn của số liệu

Tôi chạy hai lệnh tìm kiếm yt-dlp ("what if earth stopped spinning" và bản có chữ "shorts"), mỗi lệnh 15 kết quả. Điều đầu tiên cần biết: mọi video Shorts dưới 90 giây trong kết quả đều có dưới 100 lượt xem (1, 9, 22, 48, 370 view), nên chúng không phải bằng chứng về cách mở đầu hiệu quả. Nhóm có view cao đều là video dài 2 đến 10 phút. Vì vậy mẫu của tôi là 5 video dài nhiều view nhất (chỉ lấy 60 giây đầu) cộng một Short có nhiều view nhất trong nhóm Shorts (61 giây, chỉ 48 view, giữ lại để so khung giờ và để thấy một Short yếu trông ra sao).

Tôi bỏ video "What if Earth Stopped Spinning? + more videos" của aumsum (6,3 triệu view, 288 giây) vì đó là bản gộp nhiều video cho trẻ em, và lấy video "Colossal Questions" (5,5 triệu view) thay vào.

Lưu ý khi đọc số cắt cảnh: ngưỡng ffmpeg `scene > 0.3` chỉ bắt cắt cứng. Nó bỏ sót chuyển mờ và chuyển động máy liên tục, nên số "cắt trên 10 giây" dưới đây là số thấp nhất, không phải số lần hình đổi thật.

Dữ liệu, khung hình và bảng contact sheet nằm ở thư mục `/private/tmp/claude-501/-Users-naniiluja-Developer-projects-flow-ex/e5f2288e-b520-4e09-a3c3-7f84f6bd3b8f/scratchpad/refs/<id>/` (tệp `sheet.jpg` là 60 giây đầu, `end/endsheet.jpg` là 25 giây cuối). Cách đọc `sheet.jpg`: 8 ô mỗi hàng; 20 ô đầu là giây 0 đến 9,5 (mỗi 0,5 giây, hàng 1 là giây 0 đến 3,5, hàng 2 là 4 đến 7,5, hàng 3 mở đầu bằng 8; 8,5; 9; 9,5); từ ô thứ 21 là giây 10, 13, 16, 19, 22 và cứ thế mỗi 3 giây.

## Số liệu từng video

### 1. Vsauce, "What If The Earth Stopped Spinning?" (id K0-GxoJ_Pcg)

21,5 triệu view, dài 584 giây. Khung 0 là cận cảnh cát trên bãi biển, ống kính mắt cá úp xuống đất. Trong 10 giây đầu máy quay xoay chậm quanh người dẫn, nên bãi biển, trời mây và gương mặt anh ta lần lượt quay qua khung, như chính Trái Đất đang quay. Giây 0 đến 1,3 chỉ có nhạc. Câu nói đầu tiên: "Hey Vsauce, Michael here. The Earth is spinning and we are spinning along with it, but what if the Earth suddenly stopped spinning?" Câu hỏi hoàn tất ở giây 10,6.

Kỹ thuật giây 0 đến 3: hình tự diễn tả chủ đề (máy quay xoay là phép ẩn dụ cho vòng quay), nhạc trước lời, người dẫn nhìn thẳng ống kính. Số cắt cứng: 0 trong 10 giây đầu, 3 trong 10 đến 20 giây, 2 trong 20 đến 30 giây, nhưng máy quay xoay liên tục nên hình đổi gần như mỗi nhịp. Nội dung chính ("well first of all you would gain weight") bắt đầu ở giây 10,6, nghĩa là hook mất 10 giây. Phần tốc độ hiện bằng chữ khổng lồ trên Trái Đất có mũi tên: "465 m/s" ở giây 29 đến 33, "368 m/s" ở giây 41 đến 46. Với gió và quán tính, 60 giây đầu chỉ dùng con số và phép so sánh bản thân nhảy lên (giây 53 đến 59), chưa có cảnh đồ vật bay. Kết: chữ "Thanks for watching" viết trên cát, rồi màn nhạc và credit; không có lời kêu gọi đáng kể.

### 2. Unveiled, "What Would Happen If The Earth Stopped Spinning?" (id q_T7L8rt1Ec)

14,2 triệu view, dài 466 giây. Khung 0 là thẻ tựa đề phủ lên một Trái Đất phát sáng xanh: chữ "What Would Happen If the Earth Stopped Spinning?" nằm ngay trên hình. Câu nói đầu tiên, ở giây 0,1: "What would happen if the earth stopped spinning?" Kế đó người dẫn rẽ sang chuyện "billions of years from now" và "the Sun swallowing up the planet" (giây 5 đến 15), tức một đoạn dẫn trước khi vào việc.

Kỹ thuật giây 0 đến 3: lặp nguyên tiêu đề trên khung và trong lời. Cắt cứng: 1, 2, 1 mỗi 10 giây (giây 3,4 chuyển từ thẻ tựa sang thiên hà). Logo Unveiled xuất hiện ở giây 27,5 và HUD hình cầu hiện "1000 miles per hour" ở giây 34 đến 40, nên nội dung chính bắt đầu rất chậm, khoảng giây 28 đến 34. Gió và quán tính: không có cảnh nào trong 60 giây đầu, chỉ có HUD số và Trái Đất tô đỏ theo vùng. Kết: màn cuối làm mờ Trái Đất, có nút Like, Comment, logo kênh, người dẫn nhờ bình luận ("let us know what you would do ... in the comments below").

### 3. Neil deGrasse Tyson, "If Earth Stopped Rotating For a Second" (id C7kubIYu69c)

6,77 triệu view, dài 261 giây. Khung 0 là Larry King áo tím, cúi nhìn xuống như đọc câu hỏi, và thanh tweet màu xanh trượt vào ở khoảng giây 0,5 với chữ "What would happen if the Earth stopped rotating for a second?" Câu nói đầu tiên (người dẫn đọc): "At Johnny Bash via Twitter wants to know what would happen if the earth stopped rotating for a second?" Giây 6,3 Neil trả lời ngay: "Oh yeah, that would be disastrous."

Kỹ thuật giây 0 đến 3: câu hỏi của người xem hiện trên màn như tweet (cold open dạng hỏi đáp), đáp án ngắn "disastrous" trước khi giải thích. Cắt cứng: 1 trong 10 giây đầu, 2 trong 10 đến 20, 0 trong 20 đến 30 (hai máy quay luân phiên, có chuyển mờ). Nội dung chính vào lúc câu trả lời bắt đầu, giây 6 đến 7. Con số "800 miles an hour due east" xuất hiện ở giây 14 đến 27 bằng lời, không có đồ hoạ. Quán tính được diễn đạt toàn bằng lời và tay: "you would fall over and roll 800 miles an hour due east ... people flying out of windows" (giây 22 đến 34) và phép so sánh chiếc xe đâm vào bức tường gạch khi không thắt dây an toàn (giây 47 đến 50). Kết: Neil nói về tuế sai trục quay, "we don't flip", rồi cắt đột ngột, không có CTA.

### 4. What If, "What If the Earth Stopped Spinning for 5 Seconds and Winds Hit 1,670 km/h?" (id UJwkj82BJjo)

6,72 triệu view, dài 328 giây. Khung 0 là một người mặc đồ tối nghiêng hẳn về phía trước, hai tay dang ra, chống lại gió trên nền mây xám (ảnh gần như đứng yên suốt 4 giây đầu). Giây 0 đến 2 chưa có lời (tôi không nghe được âm thanh, chỉ biết transcript trống). Câu nói đầu tiên ở giây 2,1: "Hang on because we're about to screech to a halt. That's right. The Earth is going to stop spinning for 5 seconds."

Kỹ thuật giây 0 đến 3: mở bằng hình hậu quả (người bị gió ép) trước khi nói gì, và câu lệnh "hang on". Giây 4,5 cắt sang cảnh camera hành trình trên đường phố: xe đạp đang chạy bị hất văng ra khỏi yên (giây 4,5 đến 8), thể hiện quán tính rất rõ. Giây 8 sang Trái Đất xanh, giây 13 đến 28 liên tiếp ba thẻ chữ hỏi: "How much damage would this cause?", "What would you experience?", "Would Earth still be habitable?" Câu "This is What If" ở giây 30 đến 33, thẻ tựa "What if the Earth stopped spinning for 5 seconds" ở khoảng giây 34, nội dung giải thích thật sự bắt đầu ở giây 39. Cắt cứng: 2, 1, 0 mỗi 10 giây. Đây là video duy nhất trong mẫu hiển thị rõ gió/quán tính ngay từ giây 0 bằng người thật bị gió và người đi xe đạp ngã, nhưng đoạn đặt cảnh quan thành phố dựng từ drone lại lấn hết 20 giây (13 đến 38) trước khi vào nội dung. Kết: lời "that's a story for another What If", cảnh Mặt Trời phình thành sao khổng lồ đỏ rồi logo IF trên tinh vân.

### 5. Colossal Questions (DreamWorksTV), "What Happens if the Earth Stops Spinning?" (id QLaczYCV1sg)

5,53 triệu view, dài 137 giây. Khung 0 là hoạt hình vector phẳng: một cậu bé nằm ngủ trong võng giữa hai cái cây, trái bóng đá nằm cạnh. Câu nói đầu tiên: "Living on Earth, it can be easy to forget that we're hurtling through space on a tiny rocket at mind-boggling speeds. But what would happen if the Earth suddenly stopped spinning?" Câu hỏi hoàn tất ở giây 10,7, rồi "Let's find out on today's episode of Colossal Questions".

Kỹ thuật giây 0 đến 3: tương phản yên bình và tốc độ (cậu bé ngủ trong khi Trái Đất lao đi), Trái Đất cartoon có đuôi lửa, dấu "?" khổng lồ che mặt hành tinh ở giây 4 đến 9 (câu hỏi bằng hình). Cắt cứng: khoảng 2, 3, 1 mỗi 10 giây (có chớp trắng ở giây 0,2 và nhiều cắt nhanh quanh giây 13). Màn tựa chương trình (hố đen, chữ QUESTIONS) chiếm giây 10 đến 14, nội dung chính ở giây 15, tức nhanh nhất trong số các video có màn tựa. Gió và tốc độ: giây 17 đến 23 so Trái Đất 1.040 mph (1.670 km/h) với một máy bay (con số hiện trên màn hình, kèm chữ "SUPER SUPER FAST"), giây 30 đến 38 dùng phép so sánh xe hơi phanh gấp (cậu bé trong xe, mắt sao quay vòng), giây 41 đến 58 là cảnh mọi thứ bị bắn sang ngang "at over 1,000 mph" kèm chữ "OVER 1,000 MPH", người bay, cá voi, nhà cửa. Kết: "Feel better? I didn't think so." rồi nhờ bình luận và đăng ký, nhân vật phi thuyền ngoài hành tinh và logo DreamWorksTV.

### 6. Short, "What If Earth Suddenly Stopped Spinning? #Shorts" (id TWvMmtFNj3w), chỉ 48 view

Dài 61 giây. Khung 0 là Trái Đất cực kỳ chi tiết nhìn từ vũ trụ, nền sao, đang quay chậm (có ngôi sao Gemini ở góc, cho thấy video do AI tạo). Câu nói đầu tiên, ở giây 0: "Right now, beneath your feet, the ground is moving faster than the speed of sound. You don't feel it, but what if it suddenly stopped?" rồi "At the equator, Earth spins at roughly 1,670 km/h" ở giây 10,4 đến 15,1.

Kỹ thuật giây 0 đến 3: câu mở "ngay lúc này, dưới chân bạn" đưa người xem vào cuộc, nhưng chỉ có một cảnh Trái Đất xoay chậm, không chữ, không số, không chuyển động nào khác. Số cắt cứng: 1, 0, 1 mỗi 10 giây, tức chậm nhất mẫu, và đó có lẽ là lý do video này chỉ có 48 view (không chứng minh được, chỉ là tương quan). Nội dung chính (hậu quả, gió siêu thanh, đại dương dồn về hai cực) vào ở giây 22. Gió được thể hiện bằng cảnh quay trên không: mây bão, sóng đập vào vách đá (giây 31 đến 45), không có đồ vật hay người bay. Kết: "Subscribe to the Wonder Journal, where every question opens a new world." Một lời kêu gọi chung chung ở giây 56.

## Sáu đến mười kỹ thuật mở phim, xếp theo mức độ phổ biến

1. Nói thẳng câu hỏi "what if ... stopped spinning" trong 10 giây đầu: cả 6 video. Sớm nhất là Unveiled (giây 0,1), Neil (giây 2,6 đến 6,3), Short (giây 7,4 đến 10,3), Vsauce (giây 6 đến 10,6), Colossal (giây 8,6 đến 10,7), What If (giây 5,6 đến 13,8). Hợp với phim của ta, và `video-retention.md` đã yêu cầu câu đầu lặp từ khoá tiêu đề.

2. Hình Trái Đất từ vũ trụ làm khung mở hoặc khung kế: 5 trên 6 (Unveiled 0 đến 3 giây, What If giây 8, Colossal giây 4, Short giây 0, Vsauce giây 22). Quen thuộc nhưng không tạo hook riêng, nên ta chỉ dùng một lần ngắn, không mở phim bằng nó.

3. Con số tốc độ hiện to trên màn hình: 4 trên 6 (Vsauce "465 m/s" giây 29 đến 33, Unveiled "1000 miles per hour" giây 34 đến 40, Colossal "1,040 mph" giây 17 đến 23, What If trong tiêu đề video là "1,670 km/h"). Hợp rất tốt với đồng hồ câu chuyện của ta: một bộ đếm "1.670 km/h" trên đầu khung, tụt về 0 ở lúc Trái Đất dừng.

4. So sánh bằng đồ vật quen thuộc để giải thích quán tính (chiếc xe phanh, bức tường gạch, máy bay): 3 trên 6 (Neil giây 47 đến 50, Colossal giây 30 đến 38 và 17 đến 21, Vsauce giây 53 đến 59 với cú nhảy). Hợp với diorama pixel: một chiếc xe nhỏ trong sa bàn phanh gấp, người lái bay ra phía trước, cùng một hướng đông với mọi vật khác.

5. Hình ảnh quán tính hoặc gió hiện ngay trong 5 giây đầu: chỉ có What If (người nghiêng chống gió ở giây 0, xe đạp bị hất ở giây 4,5 đến 8) và Colossal (Trái Đất có đuôi lửa, "?" khổng lồ giây 4 đến 9). Đây là chỗ các video còn yếu và là chỗ phim của ta có thể mạnh hơn: vì cảnh pixel 3D dễ dựng một tiểu cảnh (người, xe, mũ, nhà, cây) trượt về phía đông.

6. Câu hỏi hoặc tweet hiện chữ trên màn hình: Neil (thanh tweet giây 0,5), What If (3 thẻ chữ hỏi giây 13 đến 28), Colossal (dấu "?" khổng lồ). Hợp: thẻ chữ ngắn "ĐIỀU GÌ XẢY RA nếu Trái Đất dừng quay?" ở giây 0 đến 2.

7. Trả lời ngay một mệnh đề hậu quả ngắn trước khi giải thích: Neil giây 6,3 ("that would be disastrous"), Vsauce giây 10,6 ("you would gain weight but that would be the least of your worries"). Hợp: câu thứ hai của lời đọc là "Mọi thứ không gắn xuống đất sẽ bay về phía đông với 1.670 km/h", rồi mới giải thích.

8. Logo, tên series hoặc thẻ tựa nằm trước phần nội dung: Unveiled (thẻ tựa giây 0 đến 3, logo giây 27,5), Colossal (giây 10 đến 14), What If (giây 30 đến 34). Mất 14 đến 34 giây trước khi vào việc. Đây là điều NÊN BỎ: bốn trên sáu video làm vậy và đó chính là lúc người xem lướt đi (theo `video-retention.md`, mất người nhiều nhất ở giây 6 đến 19). Ta không dùng logo hoặc thẻ tựa riêng.

9. Camera hoặc hình mô phỏng chuyển động quay: chỉ Vsauce (máy quay xoay quanh người dẫn giây 0 đến 10). Hợp với diorama: cho camera quay một vòng chậm quanh sa bàn rồi dừng đột ngột (và tiếng quay tắt) làm cú chuyển vào "dừng quay".

10. Kết: bốn trên sáu kết bằng lời kêu gọi comment/subscribe hoặc logo (Unveiled, Colossal, Short, Vsauce bằng chữ trên cát), chỉ Neil kết đột ngột giữa chuyện khoa học và What If kết bằng câu dẫn sang tập sau cộng cảnh Mặt Trời. `video-retention.md` đã nói 8 đến 10 giây cuối kiểu cảm ơn mất 20 đến 30 điểm giữ chân, nên ta không theo các video này: kết ở cú lộ cuối, câu cảm ơn không quá 2 giây.

## Nên dùng gì cho phim 90 giây, 9:16, pixel 3D, có đồng hồ câu chuyện

Phù hợp nhất với diorama pixel 3D có đồng hồ là các kỹ thuật 3, 4, 5, 6, 7, 9. Kỹ thuật 1 vẫn bắt buộc nhưng đặt ở vị trí thứ hai, không thứ nhất. Gợi ý trình tự 0 đến 10 giây:

- Giây 0 đến 1,5: khung 0 đã có hình hậu quả, không phải Trái Đất xoay chậm. Ví dụ: một thị trấn pixel trong sa bàn, nhà cửa, cây, xe đang trượt về phía đông với vệt bụi, đồng hồ góc khung ghi "T+0:03" và bộ đếm "1.670 km/h". Khung này cũng là ảnh bìa. Lời đọc mở bằng câu hỏi có từ khoá tiêu đề.
- Giây 1,5 đến 5: tua ngược về cảnh yên bình trước lúc dừng, camera quay chậm quanh sa bàn, rồi dừng đột ngột (kỹ thuật 9), bộ đếm tụt về 0. Một nhân vật nhỏ và một chiếc xe nhỏ làm ví dụ quán tính (kỹ thuật 4).
- Giây 5 đến 10: câu trả lời hậu quả ngắn (kỹ thuật 7), thẻ chữ hỏi ngắn nếu cần, vào nội dung chính chậm nhất giây 8 đến 10 (đúng ngưỡng Short trong `video-retention.md`).
- Đổi khung, góc hoặc chuyển động mỗi 2 đến 3 giây. Các video mẫu chỉ có 1 đến 3 cắt cứng trên 10 giây (và không video nào đổi nhanh hơn ngưỡng này), nên nhịp của ta cần nhanh hơn mẫu, không bắt chước mẫu.
- Không dùng thẻ tựa, logo, hoặc cảnh Trái Đất từ vũ trụ dài hơn 1 đến 2 giây.

Hai việc cần làm tiếp để có bằng chứng thay vì suy đoán: đo thời lượng giữ chân thật của các video này qua Analytics công khai nếu có (ta chỉ có số view), và dựng thử hai biến thể khung 0 (thị trấn đang trượt, và đồng hồ đứng im trên Trái Đất) rồi so lượt xem 3 giây đầu của hai bản.
