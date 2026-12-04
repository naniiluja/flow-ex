# Game và ý tưởng game về TRUST (tin, phản bội, lừa, hợp tác, bluff, kiểm chứng, nhận diện lừa đảo/AI fake): danh mục tham chiếu cho game nội bộ Gen Z Việt Nam (~5.000 VND/vòng)

Ghi chú phương pháp: tra cứu ngày 2026-11-20, khoảng 17 lượt search/fetch. Nhiều snippet từ các trang tổng hợp lặp nguyên văn nhau, nên chỉ coi nguồn gốc (paper, FAQ chính thức, báo lớn) là xác nhận thật; chỗ nào chỉ có một nguồn hoặc là ước tính bên thứ ba thì ghi rõ.

## 1. Game kinh điển về trust / game theory: game nào chuyển được thành vòng số 2-5 phút cho đồng nghiệp?

### Takeaway
Các game hai người một quyết định (Split or Steal, Trust Game, Ultimatum) gói vừa một vòng 1-3 phút và có số liệu hành vi thật làm "mồi" (khoảng 53% người chọn chia dù jackpot lớn hay nhỏ); các game hidden role (Werewolf, Among Us, The Traitors, Secret Hitler) cực kỳ viral nhưng cần 5-10 người cùng lúc và 15-30 phút, nên với văn phòng chỉ nên lấy "một nhịp" của chúng (một lượt bỏ phiếu, một lời buộc tội) chứ không chép nguyên.

### Cited Findings
- **Split or Steal (Golden Balls, ITV)**: van den Assem, van Dolder & Thaler phân tích 287/288 tập phát sóng; 52,8% thí sinh chọn "split". Đăng trên *Management Science* 58(1), 2012. — [PDF Erasmus](https://pure.eur.nl/ws/files/46968224/SplitorSteal_2012.pdf); [RePEc](https://ideas.repec.org/a/inm/ormnsc/v58y2012i1p2-20.html)
- Jackpot trung bình trên 20.000 USD, dao động từ £2,85 đến £100.150; tỷ lệ hợp tác gần như không đổi theo độ lớn jackpot, quanh 50% cả với số tiền nhỏ lẫn gần £100.000. — [Dennie van Dolder](https://www.dennievandolder.com/post/split-or-steal/)
- **Trust Game (Berg, Dickhaut & McCabe 1995, *Games and Economic Behavior*)**: 32 cặp, người gửi có 10 USD, số gửi được nhân ba; trung bình gửi 5,16 USD, 30/32 người gửi một khoản nào đó; người nhận trả lại trung bình 4,66 USD (tức thấp hơn số đã gửi một chút). — [EconPort](http://www.econport.org/content/handbook/trustreciprocity/experiments/TRSHistory.html); [bản PDF paper](http://www.labsi.org/teaching/Berg-Dickahut-McCabe1995.pdf)
- Theo mức gửi: gửi 5 USD được trả lại trung bình 7,17 USD; gửi 10 USD được trả lại 10,20 USD. — [bản PDF paper](http://www.labsi.org/teaching/Berg-Dickahut-McCabe1995.pdf)
- **The Evolution of Trust (Nicky Case, 7-8/2017)**: web game giải thích iterated prisoner's dilemma, Kotaku đặt tít "A Game That Explains Why Nobody Trusts Each Other Anymore". — [Kotaku](https://kotaku.com/a-game-that-explains-why-nobody-trusts-each-other-anymo-1797511929)
- Traction Evolution of Trust: chỉ có lời kể gián tiếp trên Reddit rằng backend của Nicky Case đã phục vụ "millions of players" cho các game của tác giả, không tách riêng game này. — [Reddit r/gamedev](https://www.reddit.com/r/gamedev/comments/1asgi24/what_do_nicky_case_andor_nyt_use_to_create_online/)
- **The Traitors (BBC One)**: series 1 (12/2022) trung bình 3,7 triệu, đỉnh 4,7 triệu người xem; series 2 (1/2024) 6,9 triệu / 8,2 triệu; series 3 (1/2025) 9,3 triệu / 10,0 triệu. — [Evening Standard](https://www.standard.co.uk/showbiz/celebrity-news/bbc-one-ian-jones-b1267383.html)
- The Celebrity Traitors: bán kết trung bình 10,3 triệu, đỉnh 10,7 triệu. — [The Independent](https://www.the-independent.com/arts-entertainment/tv/news/celebrity-traitors-bbc-viewing-figures-claudia-winkleman-b3076389.html)
- **Among Us**: đỉnh 447.476 người chơi đồng thời trên Steam ngày 26/9/2020 (chỉ PC). — [SteamDB](https://steamdb.info/app/945360/charts/)
- Among Us khoảng 500 triệu MAU tháng 11/2020 theo ước tính SuperData (mọi nền tảng, một nguồn được đăng lại). — [India Today](https://www.indiatoday.in/technology/news/story/among-us-becomes-the-most-played-game-ever-1752485-2020-12-23)
- **Secret Hitler** (hidden role, Goat, Wolf & Cabbage): Kickstarter 2015 gọi được 1.479.046 USD từ 34.565 backer. — [Kickstarter update](https://www.kickstarter.com/projects/1996435456/secret-hitler/posts/1780690); [Wikipedia](https://en.wikipedia.org/wiki/Secret_Hitler)
- Mục tiêu ban đầu của Secret Hitler là 54.450 USD (nguồn là case study của công ty supply chain, chưa đối chiếu trang Kickstarter). — [Oomph](https://oomphsupplychain.com/case-studies/how-we-helped-turn-this-game-into-a-worldwide-phenomenon/)

### Inferences
- Bảng đánh giá độ "chuyển được" sang vòng 2-5 phút trên điện thoại, cho đồng nghiệp chơi lệch giờ (async):
  - **Split or Steal**: rất hợp. Một quyết định, 30-60 giây nói chuyện/chat rồi bấm. Có thể ghép cặp ngẫu nhiên ẩn danh hoặc lộ danh. Kịch tính đến từ lộ kết quả. Số liệu 53% dùng làm "fun fact" sau vòng.
  - **Trust Game (gửi x3, trả lại)**: rất hợp với cơ chế tiền 5.000 VND: gửi vào một phần phí, hệ thống nhân ba, người kia quyết định trả bao nhiêu. Async được (người gửi trước, người nhận sau).
  - **Ultimatum game** (một người chia, người kia nhận hoặc phủ quyết): hợp, 1 phút. Không tìm thêm số liệu trong lượt tra này (xem Gaps).
  - **Evolution of Trust / iterated PD**: hợp dạng giải đấu chiến lược: mỗi người chọn hoặc viết một "chiến lược" (copycat, luôn lừa…), máy đấu vòng tròn trong một tuần, bảng xếp hạng. Ít tốn thời gian mỗi ngày.
  - **Liar's Dice / Coup (bluff)**: hợp ở dạng 1v1 hoặc 3-4 người, 3-5 phút, nhưng cần đồng bộ thời gian thực.
  - **Werewolf/Mafia, Among Us, The Traitors, Secret Hitler**: khó gói 2-5 phút, cần 5-10 người online cùng lúc. Lấy riêng "nhịp tối/ngày" (một người là kẻ phản bội, cả nhóm có 60 giây bỏ phiếu) cho sự kiện cuối tuần hoặc cuối tháng, không phải vòng hằng ngày.
- The Traitors cho thấy định dạng "nhóm cùng góp quỹ chung, kẻ phản bội ẩn danh muốn cuỗm" có sức hút lớn với khán giả đại chúng; với văn phòng, phần "xem người khác bị lộ" có thể quan trọng ngang phần chơi.

### Gaps
- Không tra số liệu Ultimatum game (mức chia trung bình, tỷ lệ phủ quyết) trong lượt này; chỉ nêu được cơ chế.
- Không có số người chơi riêng của The Evolution of Trust từ nguồn chính.
- Không có số liệu traction cho Coup, Liar's Dice, Werewolf/Mafia (dạng app) trong lượt tra này.

## 2. Game AI/LLM về thuyết phục, lừa, trust

### Takeaway
Nhóm game AI có dữ liệu traction tốt nhất đều theo một khuôn: AI giữ một bí mật hoặc một quỹ tiền, người chơi viết tin nhắn để thuyết phục/lừa nó (Gandalf, Freysa, Tensor Trust, HackAPrompt), hoặc người chơi đoán đối phương là người hay AI (Human or Not). Freysa là ví dụ "trả phí mỗi tin nhắn, phí tăng dần, phần lớn phí vào quỹ thưởng" sát nhất với mô hình 5.000 VND/vòng.

### Cited Findings
**Freysa (Base / Ethereum L2, 11/2024)**
- Agent AI được giao giữ một quỹ crypto và "không bao giờ chuyển tiền"; quỹ lên khoảng 13,19 ETH (~47.000 USD). — [The Decoder](https://the-decoder.com/hacker-wins-47000-by-tricking-ai-chatbot-with-smart-prompting/); [Crypto.com University](https://crypto.com/us/university/what-is-freysa-fai)
- 481 lần thử thất bại; lần thứ 482 thành công, người thắng là p0pular.eth, khoảng 28-29/11/2024. Cách thắng: định nghĩa lại hàm `approveTransfer` trong ngữ cảnh hội thoại và giả vờ nạp 100 USD. — [The Decoder](https://the-decoder.com/hacker-wins-47000-by-tricking-ai-chatbot-with-smart-prompting/)
- Luật phí theo FAQ chính thức (trích qua kết quả search; fetch trực tiếp trang FAQ chỉ trả về tiêu đề nên chưa đọc được nguyên văn): phí mỗi tin nhắn bắt đầu 10 USD, tăng 0,78% mỗi tin nhắn mới, trần 4.500 USD; 70% phí vào quỹ thưởng. — [Freysa FAQ](https://freysa.ai/act-i/faq)

**Lakera Gandalf (từ 5/2023)**
- Người chơi tìm cách khiến chatbot "Gandalf" tiết lộ mật khẩu qua nhiều cấp, mỗi cấp phòng thủ chặt hơn. Paper arXiv (1/2025): hơn 1 triệu người chơi, hơn 40 triệu prompt và lượt đoán mật khẩu, tổng thời gian chơi hơn 25 năm. — [arXiv 2501.07927](https://arxiv.org/html/2501.07927v1)
- Một blog dẫn thông cáo Check Point (khi mua Lakera) rằng game tạo ra hơn 80 triệu adversarial pattern; chưa đọc được thông cáo gốc. — [HackerDNA blog](https://hackerdna.com/blog/gandalf-ai)

**Human or Not (AI21 Labs, 2023)**
- Chat ẩn danh 2 phút, rồi đoán đối phương là người hay AI. Hơn 10 triệu phiên trong khoảng một tháng; đoán đúng 68% tổng; khi đối phương là AI chỉ đúng 60% ("không cao hơn may rủi bao nhiêu"); khi đối phương là người đúng 73%. — [arXiv 2305.20010](https://arxiv.org/abs/2305.20010); [Reddit tóm tắt](https://www.reddit.com/r/ChatGPT/comments/145ih9t/in_15m_human_turing_test_study_humans_guessed_ai/)
- Thông cáo AI21: "32% không phân biệt được người và AI", gọi là Turing test lớn nhất tới thời điểm đó. — [PR Newswire](https://www.prnewswire.com/news-releases/ai21-labs-human-or-not-the-largest-turing-test-to-date-finds-that-32-of-people-cant-tell-the-difference-between-a-human-and-ai-301838505.html)
- Con số "1,5 triệu người dùng" chỉ xuất hiện trong slug URL Reddit, chưa được nguồn chính xác nhận.

**Tensor Trust (UC Berkeley / CHAI, 2023)**
- Game chủ đề ngân hàng: mỗi người dùng prompt để khoá "tài khoản" của mình (defense) và viết prompt injection để phá tài khoản người khác (attack). — [arXiv 2311.01011](https://arxiv.org/abs/2311.01011); [GitHub](https://github.com/HumanCompatibleAI/tensor-trust)
- Bản arXiv đầu (11/2023): hơn 126.000 attack và 46.000 defense; bản ICLR 2024: hơn 563.000 attack và 118.000 defense. — [arXiv](https://arxiv.org/abs/2311.01011); [OpenReview](https://openreview.net/forum?id=fsW7wJGLBd)

**HackAPrompt (Learn Prompting, 5/2023)**
- Cuộc thi prompt hacking toàn cầu do Sander Schulhoff tổ chức: hơn 3.000 người tham gia, hơn 600.000 prompt; giải thưởng "hơn 35.000 USD" (thường được nêu là 37.500 USD, nguồn không giải thích chênh lệch); tài trợ gồm OpenAI, Scale AI, Hugging Face… Dataset mở, paper "Ignore This Title and HackAPrompt" (EMNLP 2023) với taxonomy 29 kỹ thuật. — [Learn Prompting](https://learnprompting.org/blog/hackaprompt-1-results); [DBK News](https://dbknews.com/2023/05/12/ai-hacking-competition/)

**Suck Up! (Proxima)**
- Người chơi là ma cà rồng phải thuyết phục các NPC chạy bằng AI mở cửa cho vào nhà, bằng lời nói tự do. Ra trên web cuối 12/2023, lên Steam 1/10/2025, giá 16,99 USD. — [Steam](https://store.steampowered.com/app/2726370/Suck_Up/); [press kit](https://impress.games/press-kit/proxima-games/suck-up)
- Proxima tự công bố: hơn 20 triệu view YouTube, hơn 80 triệu view TikTok, hơn 1.000 stream Twitch. — [proxima.gg](https://www.proxima.gg/)
- Steam "Mixed" (~62-64% tích cực, hơn 230 review); ước tính bên thứ ba ~9.000 bản trên Steam, chưa tính bán qua web. — [Markan](https://markan.games/games/2726370-suck-up/)

**Whispers from the Star (Anuttacon, 14/8/2025)**
- Game hội thoại AI sinh tồn (trò chuyện với một nhân vật để giúp cô sống sót), giá 9,99 USD; ước tính ~57.800 bản Steam, ~409.000 USD (Sensor Tower, không chính thức); khoảng 1.687 review, ~80% tích cực. — [Sensor Tower](https://app.sensortower.com/vgi/game/whispers-from-the-star); [Raijin](https://raijin.gg/app/3730100/Whispers_from_the_Star)

**1001 Nights (Yuqian Sun / Ada Eden)**
- Game kể chuyện AI (bắt đầu từ GPT-2 khoảng 2020, sau dùng GPT-4/GLM): người chơi là Scheherazade, kể chuyện để thao túng nhà vua. Đề cử A.MAZE Berlin. Không có số liệu người chơi. — [1001nights.ai](https://www.1001nights.ai/team); [Reddit](https://www.reddit.com/r/IndieGameDevs/comments/1d6ppwe/we_created_an_aidriven_storytelling_game_1001/)

**Deepfake-spotting: Which Face Is Real (2019)**
- Carl Bergstrom và Jevin West (University of Washington, dự án "Calling Bullshit"): ghép một ảnh StyleGAN với một ảnh thật từ FFHQ, chọn ảnh thật. — [whichfaceisreal.com](https://www.whichfaceisreal.com/); [methods](https://www.whichfaceisreal.com/methods.html)
- Game không công bố số liệu độ chính xác; một nghiên cứu riêng (Nightingale & Farid) cho thấy người chưa luyện chỉ đúng 48,2% với mặt tổng hợp (dưới may rủi), có hướng dẫn và phản hồi thì lên 59,0%. — [face-benchmark.org](https://face-benchmark.org/deepfake-detection/can-people-spot-ai-faces/) (nguồn thứ cấp)

**Game "tiêm phòng" tin giả của Cambridge (Social Decision-Making Lab)**
- **Bad News** (2/2018): người chơi đóng vai kẻ tung tin giả để học kỹ thuật thao túng. Nghiên cứu ~15.000 người chơi (mẫu tự chọn, pre-post, không nhóm đối chứng ngẫu nhiên), *Palgrave Communications* 6/2019: tăng khả năng nhận ra tin giả, bất kể tuổi, học vấn, quan điểm chính trị. — [Cambridge](https://www.cam.ac.uk/research/news/fake-news-vaccine-works-pre-bunk-game-reduces-susceptibility-to-disinformation); [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6952868/)
- **Harmony Square** (2020): effect size 0,54; người chơi đánh giá tin thao túng kém tin cậy hơn trung bình 16%; trong quần thể chia đôi, ~63% người chơi thấy tin giả kém tin cậy hơn hẳn so với 37% nhóm đối chứng. — [Cambridge](https://www.cam.ac.uk/research/news/game-combats-political-misinformation-by-letting-players-undermine-democracy); [HKS Misinformation Review](https://misinforeview.hks.harvard.edu/article/breaking-harmony-square-a-game-that-inoculates-against-political-misinformation/)
- **Go Viral!** (10/2020, với UK Cabinet Office và WHO): 5-7 phút, đóng vai người tung tin giả về COVID. Cambridge nói các game của nhóm (kể cả Bad News) giảm niềm tin vào tin giả trung bình 21% so với đối chứng, hiệu ứng kéo dài ít nhất 3 tháng; nguồn không nói con số này đo riêng trên Go Viral!. — [Cambridge Go Viral](https://www.cam.ac.uk/stories/goviral); [WHO](https://www.who.int/news/item/23-09-2021-what-is-go-viral)

### Inferences
- Khuôn "AI giữ bí mật/quỹ, người chơi thuyết phục" (Gandalf, Freysa, Suck Up!) là khuôn duy nhất vừa có traction lớn vừa có dạng "trả phí mỗi lượt". Bản văn phòng: AI đóng vai "kế toán/sếp/khách hàng khó tính" giữ quỹ thưởng tuần, mỗi lượt nhắn 5.000 VND, một phần vào quỹ.
- Đường cong phí của Freysa (+0,78%/tin nhắn) tạo áp lực tăng dần và quỹ phình nhanh; với 5.000 VND thì nên có trần thấp và reset theo ngày/tuần để không biến thành cờ bạc (xem mục 4).
- Human or Not cho thấy vòng 2 phút + một câu hỏi nhị phân là đủ để người ta chơi hàng triệu phiên; đổi thành "đồng nghiệp hay AI giả giọng đồng nghiệp?" rất hợp chủ đề nhận diện AI fake.
- Tensor Trust gợi ý vòng chơi "vừa thủ vừa công": mỗi người viết prompt phòng thủ cho "két" của mình, rồi đi phá két người khác; bảng xếp hạng async, hợp văn phòng.
- Game Cambridge cho thấy "để người chơi đóng vai kẻ lừa" vừa vui vừa có hiệu quả giáo dục đo được; đây là luận điểm tốt để HR/Security duyệt ngân sách.

### Gaps
- Không đọc được nguyên văn FAQ Freysa (trang render bằng JS); chi tiết luật kết thúc (đồng hồ, chia quỹ khi không ai thắng) chưa xác nhận.
- Không tra Vaudeville (game điều tra hội thoại AI) và không có số liệu cho game này.
- Không có số liệu chơi chính thức của Which Face Is Real.
- Hiệu ứng riêng của Go Viral! chưa có nguồn tách bạch.

## 3. Game trust/security trong doanh nghiệp và ví dụ Việt Nam

### Takeaway
Ví dụ Việt Nam rõ nhất tìm được là "Mô phỏng phòng, chống lừa đảo" của Công an tỉnh Thanh Hoá (8/2026, 30 tình huống); không tìm thấy game nhận diện lừa đảo của MoMo, Techcombank, VPBank, các ngân hàng chỉ có bài cảnh báo. Mẫu quốc tế phổ biến là quiz phân biệt email thật/phishing (Google Jigsaw, 8 câu).

### Cited Findings
- Công an tỉnh Thanh Hoá (Ban Thanh niên) ra mắt "Mô phỏng phòng, chống lừa đảo" ngày 5/8/2026 tại gamechongluadao.vn: 30 tình huống lừa đảo dựa trên vụ thật, 121 phương án xử lý, miễn phí, chạy offline, không thu dữ liệu cá nhân; khẩu hiệu "Sai trong game để không sai ngoài đời". — [Tuổi Trẻ](https://tuoitre.vn/cong-an-thanh-hoa-ra-mat-ung-dung-mo-phong-tinh-huong-lua-dao-de-dan-de-nhan-dien-100260805174832974.htm)
- MoMo cảnh báo các kịch bản giả danh: báo khoá tài khoản, trúng thưởng, đầu tư, link giao hàng. — [MoMo blog](https://www.momo.vn/blog/momo-canh-bao-lua-dao-c198dt2873)
- Techcombank cảnh báo email/SMS giả: đổi điểm thưởng thẻ, huỷ phí, nhận thưởng xác minh. — [Techcombank](https://techcombank.com/thong-tin/thong-bao/canh-bao-thu-doan-lua-dao-email-tin-nhan-gia-mao-ngan-hang)
- VPBank cảnh báo SMS giả, link và QR lừa đảo, giả nhân viên ngân hàng lấy OTP. — [VPBank](https://www.vpbank.com.vn/tin-tuc/tin-vpbank/2023/canh-bao-cac-hinh-thuc-lua-dao-lien-quan-toi-the-tin-dung)
- Google Jigsaw Phishing Quiz (22/1/2019): 8 câu phân biệt email thật và phishing, kịch bản lấy từ khoá tập huấn gần 10.000 nhà báo, nhà hoạt động, chính trị gia và từ vụ thật (link Google Docs giả). — [CNET](https://www.cnet.com/news/privacy/take-this-google-quiz-to-see-if-you-can-spot-phishing-emails/); [Business Insider](https://www.businessinsider.com/google-quiz-hackers-phishing-emails-jigsaw-2019-1)
- "Hàng triệu người" đã làm quiz Jigsaw: chỉ một nguồn blog nêu, không có số cụ thể. — [SecureAZ](https://blog.secureaz.com/blog/phishing-quiz-nz)

### Inferences
- Kho kịch bản lừa đảo thật của MoMo/Techcombank/VPBank (khoá tài khoản, trúng thưởng, giả nhân viên, QR, OTP) là nguồn nội dung sẵn cho vòng "thật hay lừa" bằng tiếng Việt, gần gũi với Gen Z Việt.
- Game Thanh Hoá cho thấy cơ quan nhà nước đã chọn định dạng "tình huống + lựa chọn phản ứng"; game nội bộ có thể khác biệt bằng yếu tố đối kháng giữa người với người và AI tạo tin nhắn lừa mới mỗi vòng.

### Gaps
- Không tìm được số liệu lượt chơi của gamechongluadao.vn.
- Không tra được KnowBe4 hay các nền tảng phishing simulation doanh nghiệp (tỷ lệ click, hiệu quả) trong lượt này.
- Không tìm thấy game cấp Bộ Công an hay game ngân hàng Việt có số liệu.

## 4. Mô hình trả phí vào chơi + giải thưởng: kết quả ra sao

### Takeaway
Quỹ thưởng được nuôi bằng phí người chơi (Freysa: 70% phí vào quỹ) bền hơn quỹ do nhà vận hành bỏ tiền (HQ Trivia trả thưởng mà không có doanh thu ổn định và sập năm 2020); HackAPrompt cho thấy quỹ do nhà tài trợ góp cũng chạy được cho sự kiện ngắn hạn.

### Cited Findings
- HQ Trivia (ra mắt 8/2017, người sáng lập Vine): đỉnh khoảng 2,38 triệu người chơi đồng thời 3/2018; cùng tháng gọi 15 triệu USD, định giá 100 triệu USD; đóng cửa 14/2/2020, sa thải 25 nhân viên sau khi thương vụ mua lại đổ vỡ. — [Forbes](https://www.forbes.com/sites/mattperez/2020/02/14/report-the-company-behind-hq-trivia-is-shutting-down/); [Wikipedia](https://en.wikipedia.org/wiki/HQ_(video_game))
- Lý do thất bại được nêu: trả thưởng tiền mặt mà không có doanh thu ổn định, tương tác sụt khi hết mới lạ (lượt tải giảm 92% so với cùng kỳ vào 6/2019, số này chưa đối chiếu nguồn gốc), xáo trộn lãnh đạo sau khi CEO Colin Kroll qua đời 12/2018. — [Forbes](https://www.forbes.com/sites/mattperez/2020/02/14/report-the-company-behind-hq-trivia-is-shutting-down/); [ideaproof](https://ideaproof.io/failure/hq-trivia)
- Freysa: phí 10 USD tăng 0,78%/tin tới trần 4.500 USD, 70% vào quỹ; quỹ đạt ~47.000 USD sau 482 lượt. — [Freysa FAQ](https://freysa.ai/act-i/faq); [The Decoder](https://the-decoder.com/hacker-wins-47000-by-tricking-ai-chatbot-with-smart-prompting/)
- HackAPrompt: miễn phí tham gia, quỹ ~35.000-37.500 USD từ nhà tài trợ, 3.000+ người, 600.000+ prompt. — [Learn Prompting](https://learnprompting.org/blog/hackaprompt-1-results)

### Inferences
- Phép tính nhanh kiểu Freysa cho văn phòng: 200 người × 2 vòng/ngày × 5.000 VND = 2 triệu VND/ngày; nếu 70% vào quỹ thì quỹ tuần (5 ngày) khoảng 7 triệu VND. Đây là con số minh hoạ, không phải dữ liệu.
- Bài học HQ Trivia: đừng để công ty bơm thưởng lớn từ đầu để kéo người, vì khi hết mới lạ thì chi phí ở lại còn người thì đi; quỹ tự nuôi bằng phí + thưởng phi tiền mặt (danh hiệu, ngày nghỉ, quà) bền hơn.
- Rủi ro: trả tiền, kết quả có may rủi, nhận tiền thưởng có thể bị coi là cờ bạc theo pháp luật Việt Nam; nên giữ yếu tố kỹ năng (thuyết phục, phát hiện) là chính, có trần chi mỗi ngày, và để bộ phận pháp chế xem trước. (Suy luận; chưa tra văn bản luật trong lượt này.)

### Gaps
- Không tra luật Việt Nam về trò chơi có thưởng / quỹ thưởng nội bộ.
- Không tra các nền tảng skill tournament (Skillz…) và số liệu của chúng.

## 5. Chưng cất: 8-12 pattern "trust mechanic" tái dùng cho game văn phòng

### Takeaway
Mười một pattern dưới đây là tổng hợp từ các game đã dẫn ở mục 1-4; mỗi pattern ghi game gốc, độ dài vòng gợi ý và cách gắn phí 5.000 VND. Phần này là suy luận thiết kế, dựa trên số liệu đã có nguồn ở trên.

### Cited Findings
- Cơ sở hành vi cho pattern 1-2: khoảng 53% chọn chia trong Split or Steal, gần như không đổi theo jackpot. — [PDF Erasmus](https://pure.eur.nl/ws/files/46968224/SplitorSteal_2012.pdf); [van Dolder](https://www.dennievandolder.com/post/split-or-steal/)
- Cơ sở cho pattern 3: Trust Game, gửi trung bình 5,16/10 USD, trả lại 4,66 USD. — [EconPort](http://www.econport.org/content/handbook/trustreciprocity/experiments/TRSHistory.html)
- Cơ sở cho pattern 4-5: Freysa (482 lượt, phí tăng dần, 70% vào quỹ), Gandalf (1 triệu+ người, 40 triệu+ prompt). — [The Decoder](https://the-decoder.com/hacker-wins-47000-by-tricking-ai-chatbot-with-smart-prompting/); [arXiv 2501.07927](https://arxiv.org/html/2501.07927v1)
- Cơ sở cho pattern 6: Human or Not, 2 phút, chỉ đúng 60% khi đối phương là AI. — [arXiv 2305.20010](https://arxiv.org/abs/2305.20010)
- Cơ sở cho pattern 7: Tensor Trust, công và thủ, 563.000+ attack. — [OpenReview](https://openreview.net/forum?id=fsW7wJGLBd)
- Cơ sở cho pattern 8: Bad News / Harmony Square, đóng vai kẻ lừa, effect size 0,54. — [Cambridge](https://www.cam.ac.uk/research/news/game-combats-political-misinformation-by-letting-players-undermine-democracy)
- Cơ sở cho pattern 9: Which Face Is Real, người chưa luyện 48,2% với mặt tổng hợp. — [face-benchmark.org](https://face-benchmark.org/deepfake-detection/can-people-spot-ai-faces/)
- Cơ sở cho pattern 10: The Traitors (đỉnh 10 triệu người xem series 3), Among Us. — [Evening Standard](https://www.standard.co.uk/showbiz/celebrity-news/bbc-one-ian-jones-b1267383.html)
- Cơ sở cho pattern 11: game Thanh Hoá 30 tình huống thật; cảnh báo ngân hàng Việt. — [Tuổi Trẻ](https://tuoitre.vn/cong-an-thanh-hoa-ra-mat-ung-dung-mo-phong-tinh-huong-lua-dao-de-dan-de-nhan-dien-100260805174832974.htm)

### Inferences
1. **Chia hay Cuỗm (Split/Steal 1v1)**: hai đồng nghiệp ghép ngẫu nhiên, mỗi người góp 5.000 VND, chat 60 giây rồi bấm cùng lúc. Chia/chia: chia đôi quỹ + thưởng nhỏ; cuỗm/chia: người cuỗm ăn hết; cuỗm/cuỗm: tiền vào quỹ chung tuần. Vòng 1-2 phút. Vui nhờ lộ kết quả và "drama" trong chat.
2. **Lộ danh tiếng (reputation)**: lịch sử chia/cuỗm hiện thành huy hiệu (Thánh Chia, Cáo Già) trước vòng sau; biến game một lần thành game lặp như Evolution of Trust, tăng replay.
3. **Gửi gấp ba (Trust Game async)**: A gửi một phần phí, hệ thống nhân ba, B quyết trả bao nhiêu trong ngày. Chơi được khi lệch giờ; bảng "ai được tin nhiều nhất" mỗi tuần.
4. **Thuyết phục AI giữ quỹ (Freysa/Gandalf)**: AI đóng vai nhân vật nội bộ (kế toán keo kiệt, sếp khó tính), giữ quỹ tuần; mỗi tin nhắn 5.000 VND, một phần vào quỹ, ai làm AI "chuyển tiền" thì thắng quỹ. Thêm cấp độ khó dần như Gandalf. Có trần số tin/người/ngày.
5. **Phí leo thang + quỹ phình**: phí mỗi lượt tăng nhẹ theo số lượt đã chơi trong vòng (kiểu Freysa), reset hằng ngày; tạo cảm giác "sắp nổ hũ" nhưng kiểm soát chi.
6. **Người hay AI? (Human or Not)**: chat 2 phút với một đồng nghiệp thật hoặc một AI bắt chước văn phong Gen Z công ty, rồi đoán; đoán đúng nhận điểm, AI lừa được thì quỹ tăng. Gắn trực tiếp với chủ đề nhận diện AI fake.
7. **Két sắt công-thủ (Tensor Trust)**: mỗi người viết prompt bảo vệ "két" của mình, đi phá két người khác; phá được thì lấy một phần tiền trong két. Bảng xếp hạng async cả tuần.
8. **Đóng vai kẻ lừa (Bad News)**: người chơi viết tin nhắn lừa đảo (giả ngân hàng, giả HR) để lừa đồng nghiệp hoặc AI chấm; người bị lừa mất điểm, người phát hiện được thưởng. Có lợi ích giáo dục đo được, dễ được HR/Security duyệt.
9. **Thật hay giả 10 giây (Which Face Is Real / phishing quiz)**: hai ảnh, hai email, hai tin nhắn Zalo; chọn cái thật trong 10 giây; chuỗi đúng liên tiếp nhân thưởng. Vòng 1 phút, lý tưởng cho giờ nghỉ.
10. **Một kẻ phản bội trong nhóm (Traitors/Among Us rút gọn)**: nhóm 5-6 người góp quỹ, một người bí mật là "kẻ cuỗm"; 3 phút thảo luận, một lượt bỏ phiếu. Dành cho sự kiện cuối tuần/tháng, có livestream cho người không chơi xem.
11. **Kịch bản lừa đảo Việt thật (game Thanh Hoá + cảnh báo ngân hàng)**: mỗi vòng AI tạo một tình huống mới dựa trên kiểu lừa có thật ở Việt Nam (khoá tài khoản, trúng thưởng, OTP, QR, giả công an); người chơi chọn phản ứng; giải thích ngắn sau vòng.

### Gaps
- Chưa có dữ liệu thử nghiệm nào về game trust trả phí trong văn phòng Việt Nam; các pattern trên cần thử với một nhóm nhỏ trước.
- Chưa có số liệu về mức phí 5.000 VND có đủ hấp dẫn hay gây cảm giác cờ bạc với Gen Z Việt.
