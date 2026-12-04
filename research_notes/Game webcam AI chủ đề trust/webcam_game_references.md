# Game webcam AI tham khảo cho game 30-90 giây chủ đề "trust" (sự kiện nội bộ, Gen Z Việt Nam)

Ghi chú nghiên cứu ngày 2026-11-20. Tên game, tên kỹ thuật giữ tiếng Anh. Mọi số liệu đều kèm nguồn; chỗ không tìm được nguồn ghi ở mục Gaps.

## 1. Google Experiments / Google Creative Lab: game và thí nghiệm dùng camera

### Takeaway
Các thí nghiệm camera của Google (2017-2019) đều chạy hoàn toàn trong trình duyệt bằng TensorFlow.js, không cần cài, không gửi ảnh lên server, và mỗi lượt chơi ngắn (Shadow Art 20 giây mỗi con giáp, FreddieMeter 20 giây hát). Số liệu traction công khai rất ít; con số rõ nhất là Emoji Scavenger Hunt với hơn 2 triệu emoji được tìm thấy.

### Cited Findings

Bảng tóm tắt (chi tiết và nguồn ở các gạch đầu dòng bên dưới):

| Game | Năm | Camera nhận diện gì | Lượt chơi | Solo/nhiều người | Traction |
|---|---|---|---|---|---|
| Emoji Scavenger Hunt | 5/2018 | Vật thể (object recognition) | Đếm ngược, tìm đồ vật đúng emoji | Solo | >2 triệu emoji được tìm |
| Move Mirror | 7/2018 | Dáng người (PoseNet, 17 điểm) | Tự do | Solo | Không công bố |
| Semi-Conductor | 12/2018 | Chuyển động tay (PoseNet) | Một bản nhạc | Solo | Không công bố |
| Shadow Art | 2/2019 | Bóng tay (hand shape) | 20 giây mỗi con giáp | Solo | Không công bố |
| FreddieMeter | 11/2019 | Giọng hát (mic, không phải camera) | 20 giây | Solo | Không công bố |
| Thing Translator | 5/2017 | Chụp vật thể, đọc tên tiếng khác | Một lần chụp | Solo | Không công bố |
| Body Synth | 10/2018 | Chuyển động cơ thể ra âm nhạc | Tự do | Solo | Không công bố |

- **Emoji Scavenger Hunt**: do Google Brand Studio và PAIR làm, ra khoảng tháng 5/2018; dùng TensorFlow.js nhận diện vật thể ngay trong trình duyệt điện thoại, không backend — [archive.google](https://archive.google/emojiscavengerhunt/); [Google Blog](https://blog.google/innovation-and-ai/products/emojis-irl-find-them-using-machine-learning/)
- Người chơi toàn cầu đã "săn" hơn 2 triệu emoji; riêng bóng đèn 💡 khoảng 85.000 lần, quần 👖 khoảng 66.000 lần (không rõ thời điểm đo, không có số người chơi riêng) — [Google Design](https://design.google/library/fast-real-time-and-fully-interactive-emoji)
- **Move Mirror** (19/7/2018): so dáng người qua webcam với hơn 80.000 ảnh và hiện ảnh có dáng khớp nhất; do PAIR, Research, Creative Lab cùng studio Use All Five làm — [Engadget](https://www.engadget.com/2018-07-19-google-ai-compares-poses-80-000-images.html); [Google Blog](https://blog.google/innovation-and-ai/products/move-mirror-you-move-and-80000-images-move-you/)
- Move Mirror dùng PoseNet theo dõi 17 khớp cơ thể và mặt; ảnh webcam xử lý trên máy, không lưu server — [PCMag UK](https://uk.pcmag.com/software/116506/googles-new-ai-experiment-syncs-your-moves-with-images); [TensorFlow Blog](https://blog.tensorflow.org/2018/07/move-mirror-ai-experiment-with-pose-estimation-tensorflow-js.html)
- **Semi-Conductor** (12/2018, Google Creative Lab Sydney): vẫy tay trước webcam để chỉ huy dàn nhạc ảo; cử động tay đổi tempo, âm lượng, nhạc cụ; PoseNet qua TensorFlow.js — [Experiments with Google](https://experiments.withgoogle.com/semi-conductor)
- **Shadow Art** (2/2019, Google cùng Google ZOO và bit.studio, dịp Tết Nguyên đán): người chơi có **20 giây** để tạo bóng tay khớp từng con trong **12 con giáp**; bắt đầu là installation offline từ 9/2018 — [Google Blog](https://blog.google/company-news/inside-google/around-the-globe/google-asia/shadow-art/); [Experiments with Google](https://experiments.withgoogle.com/shadow-art); [bit.studio](https://bit.studio/commissions/shadow-art-with-google)
- **FreddieMeter** (11/2019; Google Research, Creative Lab, YouTube Music, Queen): hát 20 giây một bài Queen, nhận điểm 0-100 theo độ giống Freddie Mercury về cao độ, giai điệu, âm sắc; xử lý trên máy — [Experiments with Google](https://experiments.withgoogle.com/freddiemeter); [Engadget](https://www.engadget.com/2019-11-14-google-freddie-mercury-freddiemeter.html)
- **Thing Translator** (5/2017, Dan Motzenbecker + Creative Lab): chụp một vật, nghe tên nó bằng ngôn ngữ khác; dùng Cloud Vision API và Translate API — [Experiments with Google](https://experiments.withgoogle.com/thing-translator)
- **Body Synth** (10/2018, Use All Five + Creative Lab, bộ Creatability về khả năng tiếp cận): tạo nhạc bằng cử động cơ thể trước webcam, lệnh giọng nói đổi hợp âm — [Experiments with Google](https://experiments.withgoogle.com/body-synth)
- **Teachable Machine 2.0** (11/2019): công cụ trình duyệt huấn luyện model ảnh, âm thanh, dáng người không cần code; các dự án cộng đồng được liệt kê là Tiny Sorter (Arduino) và BYOTM, không thấy game chính thức — [Teachable Machine](https://dev.teachablemachine.withgoogle.com/); [Experiments tag page](https://dev.experiments.withgoogle.com/experiments?tag=Teachable+Machine)

### Inferences
- Điểm chung khiến các thí nghiệm này dễ chơi: mở link là chơi, một hành động duy nhất (giơ đồ vật, làm bóng tay, tạo dáng), luật hiểu trong 5 giây, phản hồi tức thì trên màn hình.
- Shadow Art là khuôn gần nhất cho game 60 giây: chuỗi nhiều "mục tiêu" nhỏ có đếm ngược 20 giây mỗi mục, nhận diện hình dạng tay. Emoji Scavenger Hunt cho thấy "chạy đi tìm đồ thật" tạo vận động và tiếng cười tốt ở không gian văn phòng.
- Teachable Machine hữu ích làm công cụ tạo model tuỳ biến (ví dụ dạy 3-4 tư thế riêng của công ty) hơn là nguồn cảm hứng game.

### Gaps
- Không tìm thấy số người chơi/lượt truy cập công khai của Move Mirror, Semi-Conductor, Shadow Art, FreddieMeter, Pose Animator.
- Chưa kiểm Pose Animator (Google, 2020) do giới hạn số lần tìm.
- FreddieMeter dùng micro, không phải camera; chỉ đưa vào như mẫu "thử thách 20 giây có điểm".

## 2. Game party chuyển động/camera thương mại và game webcam trình duyệt indie

### Takeaway
Camera-game thương mại thành công nhất (EyeToy, Just Dance) dựa vào luật cực đơn giản và chơi trước mặt người khác; 1-2-Switch còn cố ý bắt người chơi nhìn vào mặt nhau thay vì màn hình. Bản webcam trình duyệt của "Red Light, Green Light" (Squid Game) và các game "try not to laugh" cho thấy TensorFlow.js/face-api.js đủ để làm luật "đứng im" và "không được cười" ngay trên web.

### Cited Findings
- **EyeToy** (PS2, 2003): phần cứng camera bán 10,5 triệu chiếc đến 6/11/2008 — [Wikipedia: EyeToy](https://en.wikipedia.org/wiki/EyeToy)
- **EyeToy: Play** ra châu Âu 7/2003, vượt 1 triệu bản ở châu Âu ngày 29/10/2003, 2 triệu bản châu Âu đến 12/2003, hơn 4 triệu bản toàn cầu năm 2004 — [GamesIndustry.biz](https://www.gamesindustry.biz/sonys-eye-toy-sells-a-million); [Wikipedia: EyeToy: Play](https://en.wikipedia.org/wiki/EyeToy:_Play)
- **Just Dance**: Ubisoft nói thương hiệu đã "engaged more than 80 million players" (người chơi, không phải bản bán) — [Ubisoft](https://www.ubisoft.com/en-us/company/about-us/our-brands/just-dance); [Business Wire](https://www.businesswire.com/news/home/20261013329412/en/Just-Dance-Decades-of-Hits-Available-Now)
- Just Dance 2026 Edition (14/10/2025) có **Camera Controller**: camera điện thoại theo dõi và chấm điểm chuyển động toàn thân, thay Kinect đã ngừng; Ubisoft Paris huấn luyện bằng 9.000 động tác ghi hình (6.000 train, 3.000 test), làm từ cuối 2023 — [Xbox Wire](https://news.xbox.com/en-us/2025/10/14/just-dance-2026-camera-controller/); [Ubisoft](https://www.ubisoft.com/en-us/game/just-dance/news-updates/2UBGhF4xWMLAVVFMmTCWwn/revolutionising-motion-gaming-the-camera-controller-feature)
- **1-2-Switch** (Nintendo): producer Kouichi Kawamoto nói mục tiêu là để người chơi nhìn nhau, mặt đối mặt, thay vì nhìn màn hình; minigame Quick Draw: hai người đối mặt như cao bồi rút súng, nhìn thẳng mắt nhau — [Newsday](https://www.newsday.com/business/technology/1-2-switch-review-eye-to-eye-and-very-odd-mini-game-battles-v65699); [Shacknews](https://www.shacknews.com/article/98578/nintendo-switch-1-2-switch-quick-draw-gameplay-video)
- 1-2-Switch (gộp cả thương hiệu) được wiki cộng đồng ghi hơn 3 triệu bản đến 8/2026 (nguồn không chính thức) — [VGSales Wiki](https://vgsales.fandom.com/wiki/1-2-Switch)
- **Squid Game "Red Light, Green Light" bản webcam**: dùng TensorFlow.js ước lượng dáng và nhận diện mặt theo thời gian thực, ai cử động khi "đèn đỏ" bị loại; repo của Charlie Gerard ghi công Louis Hoebregts cho bản trình duyệt đầu tiên — [GitHub charliegerard/squid-game-tfjs](https://github.com/charliegerard/squid-game-tfjs)
- **Try not to laugh**: Vidrip có "Don't Crack Bro" (cùng xem clip hài, game bắt đúng giây ai cười) và "Don't Laugh Bro" (phòng video đối đầu, cố làm đối thủ cười), chạy trình duyệt, nhận diện nụ cười trên máy (trang của chính nhà làm) — [Vidrip 1](https://vidrip.app/try-not-to-laugh-challenge-game/); [Vidrip 2](https://vidrip.app/try-not-to-laugh-game-online/)
- Demo mã nguồn mở Smile Detection Game: face-api.js, vòng **10 giây** đếm nụ cười cho **2 người** theo làn trái/phải trên cùng một webcam, không backend — [GitHub talhasarit/smile-detection](https://github.com/talhasarit/smile-detection)
- itch.io có tag webcam + multiplayer, liệt kê KARST: Speed the Void (co-op bất đối xứng, hand tracking), FitPong, Pose Ninja (1v1 hoặc co-op party bằng computer vision) — [itch.io](https://itch.io/games/input-webcam/tag-multiplayer)

### Inferences
- Lý do dễ nhập cuộc lặp lại ở mọi game: một động từ (nhảy, đứng im, không cười, rút súng), điểm số hoặc loại trực tiếp, và người xem xung quanh cười theo người chơi. Phần "khán giả" quan trọng ngang phần chơi trong sự kiện.
- Thiết kế của 1-2-Switch (nhìn mặt nhau, không nhìn màn hình) rất hợp với chủ đề "trust": camera chỉ là trọng tài, trò chơi thật diễn ra giữa hai người.
- Bản webcam Red Light Green Light và Smile Detection chứng minh hai luật nhận diện rẻ nhất về kỹ thuật: "đo độ dịch chuyển keypoint" và "điểm happy của face expression"; cả hai chạy được trên laptop văn phòng.

### Gaps
- Không tìm được số bán chính thức của Hole in the Wall (Kinect), Kinect Party, Fitness Boxing, Wii Sports trong lượt tìm này (Wii Sports khoảng 82 triệu bản là số tôi nhớ, chưa có nguồn trong ghi chú này).
- Không có số lượt chơi của các bản Red Light Green Light webcam, Vidrip hay game trên itch.io.
- Chưa xác minh game itch.io nào theo dõi hai người trong cùng một khung camera.

## 3. Hiệu ứng AR TikTok/Instagram dạng game đi viral

### Takeaway
Hai khuôn hiệu ứng game điều khiển bằng mặt nổi tiếng nhất là "blink để bay" (Flying Face, Spark AR, kiểu Flappy Bird) và "nghiêng đầu chọn đáp án" (This or That / quiz trên TikTok Effect House). Không tìm thấy số lượt dùng cụ thể đáng tin cho hiệu ứng nào.

### Cited Findings
- **Flying Face** (Instagram, Spark AR, tác giả Mikhail Murtazin @dvoshansky): mặt người chơi gắn lên con chim, chớp mắt thay cho chạm màn hình để bay lên — [Gempak/Rojak Daily](https://gempak.com/rojakdaily/lifestyle/heres-how-unlock-flying-face-game-everyone-playing-instagram-64530); [ARCritic](https://arcritic.com/3130/flying-face-flappy-bird-instagram-filter-game/)
- Hai người trước camera có thể điều khiển hai con chim trên cùng màn hình — [YouTube demo](https://www.youtube.com/watch?v=tI54LMHk-J0)
- Các nguồn nói Flying Face có "millions of plays" và trào lưu thách điểm cao, kèm đùa về mỏi mắt vì chớp, nhưng không đưa con số cụ thể — [WowFilters](https://wowfilters.com/141/flappy-bird-like-game/); [ARCritic](https://arcritic.com/3142/ingenious-blinking-instagram-game-that-you-must-play/)
- **TikTok Effect House** có template *One Person Quiz* và *Personality Quiz*: nghiêng đầu trái/phải để chọn một trong hai đáp án ("this or that") thay vì chạm màn hình — [Effect House: One Person Quiz](https://effecthouse.tiktok.com/learn/guides/tutorials/template-tutorials/one-person-quiz); [Effect House: Personality Quiz](https://effecthouse.tiktok.com/learn/guides/tutorials/template-tutorials/personality-quiz)

### Inferences
- "Nghiêng đầu chọn A/B" là input dễ nhất cho câu hỏi trắc nghiệm: không cần học, nhận diện head pose rất ổn định, và người xem đoán theo được. Hợp cho một vòng "đoán đồng đội sẽ chọn gì".
- "Blink để bay" vui vì hành động vô thức trở thành nút bấm và tạo phản ứng hài (mỏi mắt, cố không chớp). Có thể đảo thành "không được chớp" (staring contest).

### Gaps
- Không tìm được số video/lượt dùng chính thức cho bất kỳ hiệu ứng head-tilt quiz hay Flying Face nào; TikTok không công khai số liệu hiệu ứng trong kết quả tìm.

## 4. Game camera ở sự kiện công ty, team building, booth thương hiệu (đặc biệt Việt Nam)

### Takeaway
Ở Việt Nam, booth activation dùng Kinect/camera bắt cử chỉ là định dạng quen thuộc (đá bóng ảo, chém hoa quả, gương thử đồ ảo), và agency địa phương bán gói AR face filter, body tracking, game tương tác. Nhưng không tìm thấy case study có số liệu, cũng không thấy game camera nào dành riêng cho sự kiện nội bộ công ty.

### Cited Findings
- Activation thương hiệu tại Việt Nam thường dùng Microsoft Kinect và cảm biến camera để bắt cử động không chạm màn hình: đá bóng bằng cử chỉ, chém hoa quả, gương thử đồ ảo ở Aeon (hai nguồn có đoạn văn trùng nhau) — [Gumi Solutions](https://gumisolutions.com/nhung-cong-nghe-tuong-tac-dac-biet-danh-cho-mua-su-kien-dau-nam/); [thucteao.top](https://www.thucteao.top/game-kinect-game-tuong-tac-ao-ar-cho-su-kien-va-giai-tri-thu-hut-tot-nhat-hien-nay/)
- Marvy Co. (agency) tự giới thiệu đã làm AR face filter, AR body tracking, AR stage và game tương tác cho Heineken, Lazada, PNJ, AEON Mall, Pediasure; có AR game định vị ở Aeon Mall Hà Đông (nguồn tự quảng cáo) — [Marvy Co.](https://marvyco.com/vi/trang-chu); [Marvy AR games](https://marvyco.com/vi/ar-games)
- Brands Vietnam dẫn khảo sát 73% người được hỏi muốn thử AR ở sự kiện/hội nghị (nguồn khảo sát không rõ, có thể không riêng Việt Nam) — [Brands Vietnam](https://www.brandsvietnam.com/congdong/topic/328444-10-tips-nho-ve-su-dung-thuc-te-tang-cuong-ar-trong-to-chuc-su-kien)

### Inferences
- Người dự sự kiện ở Việt Nam đã quen kiểu "đứng trước màn hình lớn, cử động là chơi"; game webcam trình duyệt là bản rẻ của booth Kinect, chạy trên laptop + máy chiếu.
- Mẫu booth thành công dựa vào hàng người xếp chờ xem nhau chơi: lượt ngắn (30-60 giây) và có khoảnh khắc buồn cười để quay lại đăng mạng.

### Gaps
- Không có case study Việt Nam nào có số người chơi, thời lượng lượt chơi hay chi phí.
- Không tìm thấy bài Advertising Vietnam về game camera AI cho team building nội bộ.

## 5. Game webcam về trust, nói dối/poker face, bắt chước đồng đội, hợp tác hai người

### Takeaway
Gần nhất với chủ đề "trust" là các game giữ mặt lạnh (Poker Face Test, 2026) và "không được cười" đối đầu; không tìm thấy game webcam nào thật sự phát hiện nói dối (và về khoa học không nên hứa điều đó). Khuôn "mirror partner" và co-op hai người cùng một camera có tồn tại ở itch.io nhưng chưa xác minh được chi tiết.

### Cited Findings
- **Poker Face Test** (ra khoảng 6/2026): game trình duyệt chấm điểm khả năng giữ mặt lạnh, giấu vi biểu cảm; ba chế độ: Image Challenge (10 ảnh khơi cảm xúc), Live Face-Off (1v1 thời gian thực), Video Challenge (hơn 175 clip TikTok/Shorts) — [Reddit r/SideProject](https://www.reddit.com/r/SideProject/comments/1u27s6b/launch_poker_face_test_can_you_hide_your_emotions/)
- Poker Face Test theo dõi 68 điểm mặt, lấy mẫu 10 lần/giây, nhận 7 cảm xúc (sợ, ngạc nhiên, vui, buồn, giận, ghê, trung tính); nói chạy hoàn toàn trong trình duyệt (tự công bố, chưa kiểm chứng độc lập) — [pokerfacetest.com](https://pokerfacetest.com/)
- Game này chấm việc lộ cảm xúc, không phải phát hiện nói dối — [pokerfacetest.com](https://pokerfacetest.com/)
- "Don't Laugh Bro" của Vidrip: hai người trong phòng video, một bên cố làm bên kia cười — [Vidrip](https://vidrip.app/try-not-to-laugh-game-online/)
- 1-2-Switch xây cả bộ minigame quanh việc nhìn mặt nhau thay vì nhìn màn hình — [Newsday](https://www.newsday.com/business/technology/1-2-switch-review-eye-to-eye-and-very-odd-mini-game-battles-v65699)
- Flying Face cho hai người cùng chơi trên một camera — [YouTube demo](https://www.youtube.com/watch?v=tI54LMHk-J0)
- KARST: Speed the Void là co-op bất đối xứng dùng webcam và hand tracking (chưa rõ chi tiết) — [itch.io](https://itch.io/games/input-webcam/tag-multiplayer)

### Inferences
- "Trust" chuyển sang luật camera được theo ba hướng an toàn và vui: (a) **poker face** khi bị đồng đội trêu/hỏi khó (bluff), (b) **mirror** đồng đội: một người tạo dáng, người kia (bịt mắt hoặc quay lưng chỉ nghe tả) phải bắt chước, camera đo độ khớp dáng như Move Mirror, (c) **trust fall kiểu số**: một người nhắm mắt, người kia dẫn bằng lời để chạm mục tiêu trên màn hình.
- Không nên gắn nhãn "máy phát hiện nói dối" thật; đóng khung là "máy đo mặt lạnh" hoặc "AI nghi ngờ bạn" mang tính hài, vì nhận diện cảm xúc từ mặt không chứng minh được nói dối.
- Hai người trên cùng camera khả thi với face detection nhiều mặt (Smile Detection 2 làn, Flying Face 2 chim); dáng toàn thân hai người cần model đa người (MoveNet MultiPose hoặc MediaPipe Pose với num_poses > 1) — chưa kiểm chứng trong lượt tìm này.

### Gaps
- Không tìm thấy game webcam nào lấy chủ đề trust/team building có số liệu.
- Chưa kiểm chứng hỗ trợ đa người của MediaPipe Pose Landmarker (`num_poses`) qua tài liệu chính thức.

## 6. Các "camera action pattern" dùng lại được và độ vui trong 60 giây

### Takeaway
Rút ra 10 pattern; vui nhất cho lượt 60 giây ở sự kiện là các pattern có **người khác tác động lên người chơi** (đồng đội trêu khi phải giữ mặt lạnh, đứng im khi bị "nhìn", bắt chước đồng đội), vì khán giả cười cùng và luật hiểu ngay.

### Cited Findings
Mỗi pattern kèm game tham chiếu đã có nguồn ở trên:

1. **Freeze when watched (đứng im khi bị nhìn)** — đo dịch chuyển keypoint khi "đèn đỏ"; tham chiếu Red Light Green Light webcam — [GitHub](https://github.com/charliegerard/squid-game-tfjs)
2. **Mimic pose / match shape (bắt chước dáng, khớp hình)** — tham chiếu Move Mirror (khớp dáng 80.000 ảnh), Shadow Art (20 giây mỗi hình bóng tay), Just Dance Camera Controller — [Engadget](https://www.engadget.com/2018-07-19-google-ai-compares-poses-80-000-images.html); [Experiments with Google](https://experiments.withgoogle.com/shadow-art); [Xbox Wire](https://news.xbox.com/en-us/2025/10/14/just-dance-2026-camera-controller/)
3. **Hold poker face (giữ mặt lạnh)** — tham chiếu Poker Face Test — [pokerfacetest.com](https://pokerfacetest.com/)
4. **Don't laugh / make them laugh (không được cười)** — tham chiếu Vidrip, Smile Detection 10 giây 2 người — [Vidrip](https://vidrip.app/try-not-to-laugh-challenge-game/); [GitHub](https://github.com/talhasarit/smile-detection)
5. **Head-tilt choice (nghiêng đầu chọn A/B)** — tham chiếu TikTok Effect House quiz — [Effect House](https://effecthouse.tiktok.com/learn/guides/tutorials/template-tutorials/one-person-quiz)
6. **Blink as button / don't blink (chớp mắt làm nút)** — tham chiếu Flying Face — [ARCritic](https://arcritic.com/3130/flying-face-flappy-bird-instagram-filter-game/)
7. **Show the object (giơ đồ vật đúng)** — tham chiếu Emoji Scavenger Hunt, Thing Translator — [archive.google](https://archive.google/emojiscavengerhunt/); [Experiments with Google](https://experiments.withgoogle.com/thing-translator)
8. **Body as instrument / conductor (cơ thể điều khiển liên tục)** — tham chiếu Semi-Conductor, Body Synth — [Semi-Conductor](https://experiments.withgoogle.com/semi-conductor); [Body Synth](https://experiments.withgoogle.com/body-synth)
9. **Face-off reaction duel (đấu phản xạ mặt đối mặt)** — tham chiếu 1-2-Switch Quick Draw — [Shacknews](https://www.shacknews.com/article/98578/nintendo-switch-1-2-switch-quick-draw-gameplay-video)
10. **Two players, one camera (hai người một khung hình)** — tham chiếu Flying Face 2 người, Smile Detection 2 làn — [YouTube](https://www.youtube.com/watch?v=tI54LMHk-J0); [GitHub](https://github.com/talhasarit/smile-detection)

### Inferences
Xếp hạng theo độ hợp với game 30-90 giây, Gen Z, giọng hài, chủ đề trust (đánh giá của người nghiên cứu, không phải số đo):

- **Rất hợp**
  - *Poker face khi bị đồng đội "tra hỏi"* (3 + 10): người chơi trả lời câu hỏi kiểu "bạn có từng nói xấu sếp không", đồng đội được phép trêu; AI hiện "chỉ số đáng tin" dao động theo biểu cảm. Trust + bluff + khán giả cười. Lượt 30-45 giây.
  - *Mirror đồng đội* (2 + 10): A tạo dáng, B bắt chước (hoặc B chỉ được nghe A tả bằng lời), điểm = độ khớp dáng; tên kiểu "Có hiểu nhau không?". Lượt 3 dáng × 15-20 giây theo khuôn Shadow Art.
  - *Đứng im khi "sếp nhìn"* (1): biến Red Light Green Light thành "sếp quay lại thì làm việc nghiêm túc"; quen thuộc với Gen Z, dễ quay clip.
- **Hợp**
  - *Head-tilt "đoán đồng đội chọn gì"* (5): hai người cùng nghiêng đầu chọn A/B, trùng nhau thì cộng điểm "ăn ý". Kỹ thuật dễ nhất.
  - *Không được cười khi đồng đội chọc* (4): 10-30 giây, vui nhưng chủ đề trust mờ hơn.
- **Ít hợp cho 60 giây**: Show the object (cần đồ vật, chạy quanh văn phòng), Body as instrument (không có thắng thua rõ), Blink as button (mỏi mắt, khó với đông người xem).
- Yếu tố chung của mọi pattern dễ nhập cuộc: một hành động, luật nói được trong một câu, phản hồi trên màn hình dưới 1 giây, kết thúc bằng điểm hoặc một "danh hiệu" hài có thể chụp lại.

### Gaps
- Chưa có dữ liệu thực nghiệm nào so sánh độ vui giữa các pattern; xếp hạng trên là suy luận từ thiết kế của các game tham chiếu.
- Độ chính xác của nhận diện biểu cảm/đa người trong điều kiện ánh sáng hội trường chưa được kiểm; nên thử thật một lần trên laptop và máy chiếu của sự kiện.
