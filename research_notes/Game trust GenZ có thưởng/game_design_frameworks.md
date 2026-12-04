# Framework thiết kế game và cơ chế giữ chân người chơi, áp cho game nội bộ "lòng tin" (vòng vài phút, ~5.000 VND/vòng, có thưởng)

Ghi chú nghiên cứu ngày 2026-11-20. Mỗi dòng ở phần "Cited Findings" có nguồn đã mở hoặc đã thấy trong kết quả tìm kiếm của phiên này. Những gì người viết biết từ trước nhưng KHÔNG kiểm chứng được trong phiên được để ở "Gaps" hoặc ghi rõ "chưa kiểm chứng".

## 1. Framework của trường đại học và studio lớn (MDA, Schell, Fullerton, Octalysis, Hooked, SDT/PENS, flow, Koster)

### Takeaway
Bộ khung nền tảng để thiết kế là MDA (thiết kế từ cảm xúc mong muốn ngược về luật chơi) kết hợp SDT/PENS (game hay khi thoả competence, autonomy, relatedness). Octalysis và Hooked hữu ích để phân tích động lực lặp lại, nhưng cả hai đều có "nửa tối" (Black Hat drives, variable reward) cần kiểm soát khi người chơi là nhân viên và có tiền thật.

### Cited Findings
- **MDA (Mechanics, Dynamics, Aesthetics)**, Robin Hunicke, Marc LeBlanc, Robert Zubek (2004). Được dạy trong Game Design and Tuning Workshop ở GDC San Jose 2001-2004; mục tiêu là nối thiết kế, phê bình và nghiên cứu kỹ thuật game, hỗ trợ phân tích lặp. — [MDA.pdf, Northwestern](https://users.cs.northwestern.edu/~hunicke/pubs/MDA.pdf)
- Định nghĩa trong MDA: Mechanics = thành phần game ở mức dữ liệu và thuật toán; Dynamics = hành vi của mechanics lúc chạy, phản ứng với input người chơi và với nhau theo thời gian; Aesthetics = phản ứng cảm xúc game muốn gợi ra ở người chơi. — [simgrammar summary of Hunicke 2004](https://simgrammar.com/source/src-hunicke-2004-mda/)
- **Self-Determination Theory áp cho game**, Ryan, Rigby & Przybylski (2006), "The Motivational Pull of Video Games", Motivation and Emotion 30(4):347-363. Bốn nghiên cứu: cảm nhận autonomy và competence trong game liên hệ trực tiếp với độ thích game, sở thích, và thay đổi well-being trước/sau khi chơi; liên hệ với điều khiển trực quan và cảm giác hiện diện. Nghiên cứu 4 (cộng đồng game nhiều người): autonomy, competence, relatedness đều độc lập dự báo độ thích và ý định chơi tiếp. — [Ewha publication page](https://pure.ewha.ac.kr/en/publications/the-motivational-pull-of-video-games-a-self-determination-theory-/)
- **PENS (Player Experience of Need Satisfaction)** là công cụ đo mức thoả nhu cầu tâm lý trong game do nhóm này phát triển và kiểm định. — [selfdeterminationtheory.org](https://selfdeterminationtheory.org/player-experience-of-needs-satisfaction-pens/)
- **Sailer et al. (2017)**, thí nghiệm theo SDT: badges, leaderboards, performance graphs tăng competence và cảm nhận ý nghĩa nhiệm vụ; badges và leaderboards KHÔNG tạo relatedness, còn avatar, câu chuyện có ý nghĩa và đồng đội thì có; các cấu hình thử không làm tăng autonomy. Kết luận: gamification không phải một khối chung, mỗi yếu tố có tác động tâm lý riêng. — [ResearchGate](https://www.researchgate.net/publication/311879391_How_gamification_motivates_An_experimental_study_of_the_effects_of_specific_game_design_elements_on_psychological_need_satisfaction)
- **Octalysis**, Yu-kai Chou: 8 Core Drives xếp hình bát giác. White Hat (trên): Epic Meaning & Calling (1), Development & Accomplishment (2), Empowerment of Creativity & Feedback (3), làm người dùng thấy làm chủ, thành công. Black Hat (dưới) gồm Scarcity & Impatience (6), Loss & Avoidance (8), tạo cảm giác gấp, ám ảnh, lo âu; cho chuyển đổi nhanh nhưng dùng quá thì gây cảm giác tiêu cực và hối tiếc. — [Octalysis Group](https://octalysisgroup.com/octalysis-framework/); [yukaichou.com, White Hat design](https://yukaichou.com/gamification-study/white-hat-gamification-design/); [yukaichou.com, chuyển White/Black Hat](https://yukaichou.com/gamification-study/careful-transitioning-white-hat-black-hat-gamification/)
- **Hooked model**, Nir Eyal (2014): vòng 4 pha Trigger (ngoài: thông báo; trong: cảm xúc như chán, căng thẳng) → Action (hành động đơn giản nhất mong đợi phần thưởng) → Variable Reward (phần thưởng bất định giữ người dùng quay lại) → Investment (người dùng bỏ thời gian, dữ liệu, công sức, vốn xã hội để lưu giá trị và quay lại vòng sau). — [nirandfar.com](https://www.nirandfar.com/how-to-manufacture-desire/); [Amplitude overview](https://amplitude.com/blog/the-hook-model); [nealcabage.com](https://nealcabage.com/hooked-method/)

### Inferences
- Áp MDA cho game "lòng tin": chốt Aesthetics trước (ví dụ: căng thẳng khi phải đặt cược niềm tin vào đồng nghiệp, vui khi được tin đúng, "fellowship" giữa đồng nghiệp), rồi chọn Dynamics (đàm phán, hợp tác/phản bội kiểu trust game), cuối cùng mới tới Mechanics (điểm, thời gian, phần thưởng).
- Theo Sailer 2017, leaderboard chỉ nuôi competence; muốn game "lòng tin" tạo gắn kết (relatedness) thì cần đồng đội, câu chuyện, cặp đôi chơi chung, không chỉ bảng xếp hạng.
- Octalysis cho một danh sách kiểm: ưu tiên drive 1-3 (và drive xã hội), hạn chế drive 6 và 8 (khan hiếm, sợ mất) vì người chơi trả tiền thật và là nhân viên của chính công ty.
- Hooked: với game nội bộ, "Investment" lành mạnh là xây hồ sơ uy tín (reputation) trong game hoặc thành tích nhóm; tránh trigger nội tại kiểu "chán việc thì vào chơi" trong giờ làm.

### Gaps
- Không mở được trong phiên này nguồn gốc của: Jesse Schell "The Art of Game Design: A Book of Lenses" (CMU ETC; các "lens" là bộ câu hỏi soi game từ nhiều góc), Tracy Fullerton "Game Design Workshop" (USC; quy trình playcentric, prototype giấy và playtest sớm), Raph Koster "A Theory of Fun for Game Design" (vui = học/làm chủ pattern; hết pattern để học thì chán), Csikszentmihalyi về flow (thử thách cân với kỹ năng, mục tiêu rõ, phản hồi tức thì). Mô tả trong ngoặc là kiến thức nền của người viết, CHƯA kiểm chứng bằng nguồn trong phiên; report writer nên ghi đúng mức độ đó.
- Tên Core Drive 4, 5, 7 của Octalysis không xuất hiện trong kết quả (theo kiến thức nền: Ownership & Possession, Social Influence & Relatedness, Unpredictability & Curiosity; chưa kiểm chứng).
- Không có số liệu effect size cho Ryan et al. 2006 và Sailer 2017.

## 2. Studio lớn công bố gì về core loop, session, retention (số liệu benchmark)

### Takeaway
Benchmark retention mobile thấp và đang giảm: median D1 khoảng 20-22%, D7 khoảng 3-4%, top 25% D1 khoảng 26-28%. Session đầu ngắn (trung bình ~9 phút) nhưng session đầu dài hơn đi kèm D1 cao hơn. Studio casual (King) giữ người chơi bằng level design và tiến trình, không chỉ bằng phần thưởng.

### Cited Findings
- GameAnalytics, dữ liệu năm 2025 (báo cáo 2026): median mobile D1 khoảng 22%, D7 dưới 4%, D30 khoảng 0,7-0,8%. — [GameAnalytics 2026 benchmarks](https://www.gameanalytics.com/reports/2026-mobile-pc-gaming-benchmarks)
- GameAnalytics báo cáo 2025 (dữ liệu 2024): 75% dự án không đạt 3% ở D28. — [GameAnalytics 2025 benchmarks](https://www.gameanalytics.com/reports/2025-mobile-gaming-benchmarks)
- Cùng báo cáo, theo bản tóm tắt thứ cấp: top 25% D1 khoảng 26,5-27,7% (giảm từ ~28-29% năm 2023); median D7 khoảng 3,4-3,9%, top 25% D7 khoảng 7-8%. — [gamedevreports substack](https://gamedevreports.substack.com/p/gameanalytics-mobile-gaming-benchmarks) (nguồn thứ cấp)
- Thể loại casual (dữ liệu 1/2024, nguồn thứ cấp): median D1 ~20,5%, D7 ~3,3%, D28 ~0,7%. — [hyperstone.ai](https://hyperstone.ai/blog/increase-d7-retention/) (nguồn thứ cấp, nên kiểm lại)
- deltaDNA: 90% game F2P mobile có median session đầu dưới 20 phút; session đầu trung bình 9 phút; game có session đầu dài hơn 9 phút đạt trung bình 31% D1, dưới 9 phút đạt 20%. — [Game Developer](https://www.gamedeveloper.com/business/how-first-session-length-impacts-game-performance)
- King, GDC Europe 2016 (Jeremy Kang, "Level Design Saga: Creating Levels for Casual Games"): level design là đòn bẩy chính giữ người chơi casual qua hàng trăm level, tập trung vào gameplay từng lượt. — [GDC Vault](https://gdcvault.com/play/1023799/Level-Design-Saga-Creating-Levels); [Game Developer](https://www.gamedeveloper.com/design/video-king-s-guide-to-level-design-for-casual-games)
- Supercell, GDC 2018 (Touko Tahkokallio, "Design in Depth at Supercell: Why Great Ideas Aren't Enough"), ví dụ Boom Beach, Hay Day. — [YouTube GDC](https://www.youtube.com/watch?v=IiDPa50bgNg) (chưa xem nội dung chi tiết)
- Baseline hyper-casual tiếp tục co lại, đẩy dev sang meta-layer và live-ops (hybrid-casual); không có số cụ thể. — [Innovecs Games](https://www.innovecsgames.com/blog/mobile-game-retention-benchmarks/)

### Inferences
- Benchmark mobile đại chúng không áp thẳng cho game nội bộ (tập người chơi nhỏ, đã quen nhau, có lý do quay lại vì đồng nghiệp). Nên đặt KPI riêng: tỉ lệ nhân viên chơi ít nhất một vòng, tỉ lệ quay lại tuần sau, số vòng/người/tuần, và chỉ số cảm nhận (khảo sát fairness, vui).
- Vòng vài phút phù hợp với dữ liệu session ngắn, nhưng nên có một "meta-layer" nhẹ (mùa giải, huy hiệu nhóm, câu chuyện) theo xu hướng hybrid-casual để có lý do quay lại mà không cần cơ chế cờ bạc.
- Bài học King: nội dung thay đổi (tình huống "lòng tin" mới mỗi tuần) giữ chân tốt hơn tăng phần thưởng.

### Gaps
- Không tìm được trong phiên tài liệu chính thức của Riot, Valve, Voodoo, Unity, Google Play Academy về core loop/session; cũng không có số D1/D7 riêng cho hyper-casual từ nguồn sơ cấp.
- Chưa xem nội dung talk Supercell; không trích được bài học cụ thể.

## 3. Cơ chế thúc đẩy chơi lại trong vòng ngắn có trả tiền/cạnh tranh (variable reward, near-miss, jackpot, leaderboard, streak, daily challenge, so sánh xã hội, tournament)

### Takeaway
Variable reward và near-miss có bằng chứng mạnh về tác động lên động lực chơi tiếp, nhưng chính bằng chứng đó đến từ nghiên cứu cờ bạc. Leaderboard có bằng chứng tăng competence nhưng không tạo gắn kết. Khi có tiền thật mỗi vòng (5.000 VND), các cơ chế này đưa game lại gần cờ bạc.

### Cited Findings
- Near-miss (Clark et al., 2009, Neuron, fMRI 15 người): near-miss bị đánh giá KHÓ CHỊU hơn thua hẳn nhưng làm tăng đáng kể mong muốn chơi tiếp, chỉ khi người chơi có cảm giác tự kiểm soát; near-miss kích hoạt striatum và insula như khi thắng tiền thật; hoạt động insula tương quan với xu hướng cờ bạc. — [PubMed 19217383](https://pubmed.ncbi.nlm.nih.gov/19217383/)
- Variable reward là pha trung tâm của Hooked: phần thưởng bất định giữ người dùng lặp lại vòng. — [Amplitude](https://amplitude.com/blog/the-hook-model)
- Leaderboard và badges tăng competence và cảm nhận ý nghĩa, nhưng không tăng relatedness (Sailer et al. 2017). — [ResearchGate](https://www.researchgate.net/publication/311879391_How_gamification_motivates_An_experimental_study_of_the_effects_of_specific_game_design_elements_on_psychological_need_satisfaction)
- Octalysis xếp khan hiếm/thiếu kiên nhẫn (thường gắn với giới hạn thời gian, sự kiện giới hạn) và sợ mất (streak bị đứt) vào Black Hat: chuyển đổi nhanh nhưng gây hối tiếc khi lạm dụng. — [yukaichou.com](https://yukaichou.com/gamification-study/white-hat-gamification-design/)
- "Playing by appointment" (phải quay lại đúng giờ, như daily challenge có hạn) được Zagal, Björk & Lewis (2013) xếp vào temporal dark patterns. — [FDG 2013 paper](http://www.fdg2013.org/program/papers/paper06_zagal_etal.pdf); [arXiv 2412.05039](https://arxiv.org/html/2412.05039v1)

### Inferences
- Trong game nội bộ, dùng tính bất định ở NỘI DUNG (tình huống, đối tác ngẫu nhiên, lựa chọn của đồng nghiệp khó đoán) thay vì bất định ở PHẦN THƯỞNG TIỀN. Bất định trong trust game tự nhiên đến từ hành vi người khác, đúng chủ đề.
- Tránh near-miss nhân tạo (hiện "suýt trúng jackpot") và jackpot cộng dồn từ tiền vé: với 5.000 VND/vòng, đây là cấu trúc xổ số/cờ bạc.
- Leaderboard nên theo nhóm/phòng ban hoặc theo "mức tin cậy được đánh giá" thay vì xếp hạng cá nhân toàn công ty; có thể chia giải theo tier để người dưới không bị nản.
- Streak và daily challenge: dùng dạng mềm (không phạt khi lỡ, có "ngày nghỉ"), không gắn tiền.

### Gaps
- Không thu được nghiên cứu cụ thể về growing jackpot, sharing loop, tournament trong vòng ngắn; không có số liệu tăng retention do streak từ nguồn sơ cấp (ví dụ dữ liệu Duolingo) trong phiên này.

## 4. Gamification nơi làm việc: bằng chứng và rủi ro

### Takeaway
Gamification nhìn chung có hiệu ứng tích cực nhưng phụ thuộc mạnh vào bối cảnh và người dùng (Hamari 2014). Tại nơi làm việc, yếu tố quyết định là sự đồng thuận: game tự nguyện, hiểu luật, thấy công bằng thì tăng cảm xúc tích cực; game bị áp đặt ("mandatory fun") làm giảm cảm xúc, thái độ và hơi giảm hiệu suất (Mollick & Rothbard 2014).

### Cited Findings
- Hamari, Koivisto & Sarsa (2014), "Does Gamification Work? A Literature Review of Empirical Studies on Gamification" (HICSS): tổng quan các nghiên cứu thực nghiệm có bình duyệt, phân tích theo motivational affordances, kết quả tâm lý/hành vi và bối cảnh. Kết luận: gamification nhìn chung có tác động tích cực, nhưng phụ thuộc mạnh vào bối cảnh và đặc điểm người dùng. — [PDF, creativegames.org.uk](http://creativegames.org.uk/modules/Gamification/Hamari_etal_Does_gamification_work-2014.pdf)
- Mollick & Rothbard (Wharton), "Mandatory Fun: Consent, Gamification and the Impact of Games at Work": thí nghiệm thực địa với vài trăm nhân viên bán hàng, game "Slam-Dunk" chủ đề bóng rổ hiển thị cuộc gọi, lead, hợp đồng trên màn hình lớn và leaderboard. Consent đo bằng mức theo dõi game, hiểu luật, thấy game công bằng. Người đồng thuận: cảm xúc tích cực và thái độ với công ty tăng mạnh. Người không đồng thuận: cảm xúc tích cực giảm, thái độ với công việc tiêu cực, hiệu suất giảm nhẹ. Thí nghiệm phòng lab sau đó: individual agency và tính chính danh (legitimation) là nguồn chính của sự đồng thuận. — [Knowledge at Wharton](https://knowledge.wharton.upenn.edu/article/people-love-games-but-does-gamification-work/); [ResearchGate](https://www.researchgate.net/publication/254073049_Mandatory_Fun_Consent_Gamification_and_the_Impact_of_Games_at_Work); [Wharton Leadership Center](https://leadershipcenter.wharton.upenn.edu/strategy/make-gamification-work-office/)
- Đào tạo nhận thức an ninh/phishing: Hillman, Harel & Toch (2023), đánh giá đào tạo phishing trên khoảng 5.000 nhân viên một tổ chức tài chính Israel: email phishing cá nhân hoá làm tăng tỉ lệ click; mức dễ bị lừa khác nhau đáng kể giữa các đơn vị. (Không phải nghiên cứu về gamification.) — [Tel Aviv University CRIS](https://cris.tau.ac.il/en/publications/evaluating-organizational-phishing-awareness-training-on-an-enter/)
- Con số "61% nhân viên đã học đào tạo tuân thủ vẫn dính phishing giả lập" (Ponemon 2023) chỉ thấy qua blog thứ cấp, chưa kiểm chứng. — [workflowotg.com](https://workflowotg.com/leveraging-the-human-shield-embedding-cybersecurity-awareness-into-workflows/)

### Inferences
- Thiết kế cho game "lòng tin" phải đảm bảo ba điều kiện consent của Mollick & Rothbard: tự nguyện thật (không KPI, không sếp nhắc), luật rõ, cảm nhận công bằng (minh bạch cách tính thưởng, không lợi thế cho ai).
- Không gắn kết quả game với đánh giá nhân sự; không chiếu leaderboard cá nhân công khai kiểu Slam-Dunk nếu chưa có đồng thuận.
- Chủ đề "lòng tin" khớp tự nhiên với nhận thức an ninh (social engineering, phishing): tình huống "có nên tin tin nhắn này không" có thể là một loại vòng chơi, nhưng bằng chứng về hiệu quả của gamified phishing training chưa thu được.

### Gaps
- Không mở được nội dung chi tiết Hamari 2014 (PDF không đọc được trong phiên): số nghiên cứu (theo kiến thức nền: 24), tỉ lệ kết quả tích cực/hỗn hợp, novelty effect. Report writer nên ghi là chưa kiểm chứng.
- Không tìm được báo cáo Deloitte/Gartner về gamification (dự báo Gartner 2012 rằng ~80% ứng dụng gamified sẽ thất bại vì thiết kế kém là kiến thức nền, chưa kiểm chứng).
- Không có RCT về gamified phishing training trong phiên; cũng chưa có nghiên cứu về game team-bonding cho Gen Z Việt Nam.

## 5. Dark patterns và giới hạn đạo đức; cơ chế công ty nên tránh với nhân viên

### Takeaway
Zagal, Björk & Lewis (2013) chia dark pattern trong game thành ba nhóm: thời gian, tiền, vốn xã hội. Nghiên cứu loot box cho thấy chi tiêu cho cơ chế ngẫu nhiên trả tiền gắn với mức độ cờ bạc có vấn đề (Zendle & Cairns 2018; Spicer et al. 2022, r ≈ 0,27). Một game nội bộ thu tiền mỗi vòng và trả thưởng phải tránh mọi cơ chế "trả tiền để nhận kết quả ngẫu nhiên".

### Cited Findings
- Zagal, Björk & Lewis (2013, Foundations of Digital Games): dark pattern chia ba nhóm theo thứ người chơi bị lừa để bỏ ra: temporal (thời gian: grinding, playing by appointment), monetary (tiền: lừa hoặc cản trở để người chơi chi tiêu), social capital-based (lừa về vốn xã hội, quan hệ, tương tác trong và ngoài game). — [FDG 2013 paper](http://www.fdg2013.org/program/papers/paper06_zagal_etal.pdf); [arXiv 2412.05039](https://arxiv.org/html/2412.05039v1)
- King & Delfabbro (2018), "Predatory monetization schemes in video games (e.g. 'loot boxes') and internet gaming disorder": định nghĩa predatory monetization là hệ thống mua che giấu hoặc giữ lại chi phí dài hạn cho tới khi người chơi đã cam kết về tài chính và tâm lý; làm game giống cờ bạc hơn, tăng rủi ro tổn hại tài chính. — [PubMed 29952052](https://pubmed.ncbi.nlm.nih.gov/29952052/); [ResearchGate](https://www.researchgate.net/publication/325479259_Predatory_monetization_schemes_in_video_games_eg_'loot_boxes'_and_internet_gaming_disorder)
- Zendle & Cairns (2018), khảo sát 7.422 người chơi: chi tiêu loot box liên hệ dương với mức cờ bạc có vấn đề (η² = 0,054), mạnh hơn nhiều so với mua vật phẩm không ngẫu nhiên (η² = 0,004). — [PubMed 30462669](https://pubmed.ncbi.nlm.nih.gov/30462669/)
- Spicer et al. (2022, online 2021), tổng quan hệ thống và meta-synthesis: hiệu ứng trung bình vừa (r = 0,27) giữa mua loot box và cờ bạc có vấn đề, ở 12/13 công bố. — [PDF bản thứ cấp](https://institutoprimordial.com/wp-content/uploads/2026/07/Episodio-3-Loot-box-e-apostas-revisao-sistemetica-e-metanalise.pdf) (bản lưu thứ cấp, nên trích bản tạp chí)
- Near-miss tuyển dụng mạch thưởng một cách bất thường và thúc đẩy cờ bạc tiếp diễn. — [PubMed 19217383](https://pubmed.ncbi.nlm.nih.gov/19217383/)

### Inferences
- Danh sách nên tránh với nhân viên: (1) trả 5.000 VND để nhận phần thưởng ngẫu nhiên (bản chất loot box/xổ số); (2) jackpot cộng dồn từ tiền vé; (3) near-miss giả; (4) streak phạt khi lỡ ngày, daily challenge "playing by appointment" chen giờ làm; (5) leaderboard cá nhân công khai mang tính bêu xấu; (6) áp lực xã hội kiểu "đồng nghiệp đang chờ bạn" (social capital dark pattern); (7) giấu tổng chi tiêu, không có trần chi.
- Cơ chế an toàn hơn: phí vòng đi vào quỹ thưởng/quỹ từ thiện minh bạch; phần thưởng dựa trên kỹ năng hoặc hợp tác (không phải may rủi thuần); trần số vòng/ngày và trần chi/tháng; hiển thị tổng đã chi; game chỉ mở ngoài giờ làm hoặc giờ nghỉ.
- Rủi ro pháp lý: thu tiền và trả thưởng dựa vào may rủi có thể bị coi là trò chơi có thưởng/đánh bạc theo pháp luật Việt Nam; cần ý kiến pháp chế (chưa nghiên cứu trong phiên).

### Gaps
- Không mở được toàn văn Zagal et al. 2013 (chứng chỉ SSL trang hết hạn) nên chưa liệt kê đủ từng pattern trong nhóm monetary và social.
- Chưa thu hướng dẫn chính thức về loot box (ví dụ UK DCMS 2023, Bỉ, Hà Lan) và quy định Việt Nam về trò chơi có thưởng, khuyến mại có yếu tố may rủi (Nghị định về kinh doanh trò chơi điện tử có thưởng, Luật Thương mại về khuyến mại). Cần một researcher pháp lý riêng.
