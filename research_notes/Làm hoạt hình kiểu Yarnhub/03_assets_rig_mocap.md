# Asset, rig, mocap và VFX miễn phí cho hoạt hình Blender kiểu Yarnhub (WWII / lịch sử Mỹ), kiếm tiền trên YouTube + Facebook

Ngày tra cứu: 2026-11-09. Công cụ: WebSearch/WebFetch. Tôi chỉ ghi "đã xác minh" khi mở được trang gốc; điều gì chỉ có từ snippet tìm kiếm hoặc trang thứ ba thì ghi rõ. Giấy phép đọc từ trang nguồn có thể đã đổi, nên mỗi asset cần lưu bằng chứng (ảnh chụp trang giấy phép + ngày tải).

## 1. Asset WWII (máy bay, xe tăng, tàu, lính, nội thất, vũ khí): nguồn và giấy phép

### Takeaway
Không có nguồn nào cho sẵn "bộ WWII chất lượng cao, CC0, đủ B-17/P-51/Lancaster/Zero". Hướng khả thi nhất là gom từng mô hình lẻ có giấy phép rõ (Sketchfab CC-BY/CC0, Poly Pizza, BlenderKit, Fab) và ghi nguồn đủ cho CC-BY. Hãy tránh mô hình gắn "Editorial Use Only" (TurboSquid) và mọi mô hình CC-NC. Có một thay đổi lớn cần biết ngay: Quaternius đã công bố giấy phép riêng QAL v1.0 (hiệu lực 28/08/2026), không còn là CC0 cho tài sản mới tải.

### Cited Findings
- **Quaternius giờ có giấy phép riêng "Quaternius Asset License (QAL) v1.0", cập nhật 8/28/2026.** Cho phép dùng cá nhân, giáo dục, thương mại, vĩnh viễn, không cần ghi công, gồm cả đưa vào sản phẩm bạn bán. Cấm bán lại hoặc phân phối lại chính asset (đơn lẻ hay gói), cấm nhận mình là tác giả. Phim, video thuộc "Product" nên hợp lệ. Thu hồi chỉ khi vi phạm mục 3 mà không sửa trong 30 ngày sau thông báo bằng văn bản. — [Quaternius license](https://quaternius.com/license.html)
- Trang giấy phép nói thay đổi (mục 7) không áp dụng hồi tố cho asset đã tải, và giấy phép có hiệu lực tại thời điểm bạn lấy asset là giấy phép áp dụng cho bạn. Trang không nói gì về các pack CC0 cũ. — [Quaternius license](https://quaternius.com/license.html)
- Một tài liệu GitHub của bên thứ ba cũng ghi nhận chuyển từ CC0 sang QAL, các trang pack cũ vẫn hiển thị "License CC0", và khuyên giữ bằng chứng CC0 cho từng lần tải. — [bultodepapas/OpenRCsimulator](https://github.com/bultodepapas/OpenRCsimulator/blob/main/docs/research/scenery-investigations/01-prop-asset-sources.md) (nguồn thứ ba, không chính thức)
- Tính đến lúc tra, trang pack Animated Tanks Pack (4 xe tăng, FBX/OBJ/Blend, tháng 6/2019) và Universal Base Characters vẫn ghi CC0, không nhắc QAL. — [Animated Tanks Pack](https://quaternius.com/packs/animatedtanks.html), [Universal Base Characters](https://quaternius.com/packs/universalbasecharacters.html)
- Trang chủ Quaternius liệt kê Animated Tanks Pack, Ultimate Guns Pack, Animated Men/Women, Ultimate Modular Men/Women, Universal Base Characters, Universal Animation Library 1 và 2; không có pack WWII hay lính cụ thể. Tank của Quaternius là tank hoạt hình chung, không phải Sherman/Tiger. — [Quaternius](https://quaternius.com/)
- **Kenney**: mọi asset trên trang là CC0, dùng thương mại được, không cần ghi công, chỉ xin đừng dùng logo Kenney. — [Kenney support](https://kenney.nl/support)
- **Poly Haven**: tất cả asset CC0, dùng cho "bất kỳ mục đích nào, kể cả thương mại", không cần ghi công. Phù hợp HDRI, texture, ít mô hình lịch sử. — [Poly Haven license](https://polyhaven.com/license)
- **Poly Pizza**: giấy phép theo từng mô hình. Upload của Quaternius, Kay Lousberg, iPoly3D ghi CC0; các mô hình "Poly by Google" ghi CC-BY 3.0 (cần ghi công). Trang chủ Poly Pizza không nêu giấy phép chung. — [OpenRCsimulator notes](https://github.com/bultodepapas/OpenRCsimulator/blob/main/docs/research/scenery-investigations/01-prop-asset-sources.md) (thứ ba), [Poly Pizza](https://poly.pizza/)
- **Sketchfab**: dùng giấy phép Creative Commons, CC BY mặc định, tác giả có thể thêm NC. CC BY cho phép thương mại nếu ghi công; hướng dẫn tải API nói "Most models allow commercial use" và yêu cầu ghi tên tác giả + nguồn (Sketchfab), kèm giấy phép, "must follow the asset everywhere it is used". — [Sketchfab download API guidelines](https://sketchfab.com/developers/download-api/guidelines), [Sketchfab CC intro](https://sketchfab.com/blogs/community/an-introduction-to-creative-commons-licenses/)
- Có nhiều mô hình B-17 và Sherman trên Sketchfab, nhưng chỉ xác nhận được một B-17 "Minecraft B-17" (648 tam giác) là CC Attribution, tải được. Các mô hình chi tiết hơn, giấy phép chưa xác minh. — [Sketchfab B-17 tag](https://sketchfab.com/tags/b-17), [Minecraft B-17](https://sketchfab.com/3d-models/minecraft-b-17-7b24c909f0bb46e097b538ed32e90029), [Sherman tag](https://sketchfab.com/tags/sherman)
- **Sketchfab đã đổi chủ**: cửa hàng Sketchfab đóng và chuyển sang Fab từ tháng 10/2024; nội dung tải miễn phí còn được giữ trên Sketchfab. — [Sketchfab blog](https://sketchfab.com/blogs/community/sketchfab-update-what-you-need-to-know-now-that-fabs-live/). Một nguồn nói KitBash mua Sketchfab và ArtStation từ Epic (tháng 8/2026), Fab ở lại Epic; bài viết không nói gì về giấy phép CC hay tải miễn phí. — [ProjProd](https://www.projprod.com/post/sketchfab-acquired-by-kitbash)
- **YouTube** cho kiếm tiền với nội dung CC nếu giấy phép cho phép thương mại; phải ghi tựa, tác giả, URL nguồn và giấy phép; có thể dùng chữ trên hình, lời đọc hoặc phần mô tả. — [YouTube Help](https://support.google.com/youtube/answer/2797468?hl=en)
- **BlenderKit**: hai giấy phép Royalty-Free và CC0; dùng thương mại được trên cả gói free lẫn trả phí; không cần ghi công; cấm bán lại asset dưới cùng dạng; bán render, animation, video làm từ asset thì được ("Yes, you can"). Khoảng một nửa thư viện miễn phí. Trang FAQ không nói về huấn luyện AI và không phân biệt điều khoản giữa gói Free và Full. — [BlenderKit licensing FAQ](https://www.blendkit.com/docs/licenses/licensing-faq/), [BlenderKit licenses](https://www.blendkit.com/docs/licenses/)
- **Fab (Epic)**: giấy phép Standard chia Personal (doanh thu thương mại 12 tháng gần nhất ≤ 100.000 USD) và Professional (> 100.000 USD). Fab liệt kê "Creative Commons Attribution" là loại giấy phép miễn phí. Thẻ NoAI chỉ cho phép với Standard. Trang tài liệu chính không nói rõ về dùng ngoài Unreal hay video render. — [Fab licenses and pricing](https://dev.epicgames.com/documentation/fab/licenses-and-pricing-in-fab)
- Diễn đàn Epic và Reddit nói giấy phép Standard cho dùng ở công cụ/engine khác (Blender), trừ asset giấy phép cũ (legacy) hoặc "Reference Only". — [Epic forum](https://forums.unrealengine.com/t/ability-to-use-purchased-items-outside-of-unreal-engine/2370367) (ý kiến cộng đồng, không phải văn bản giấy phép)
- **TurboSquid**: mặc định Royalty-Free (kể cả mô hình miễn phí), dùng nhiều dự án. Mô hình "Editorial Uses Only" (thương hiệu, logo, thiết kế sản phẩm của bên khác) chỉ dùng cho tin tức và học thuật; người dùng tự chịu trách nhiệm xin phép nếu dùng ngoài phạm vi. — [TurboSquid licensing](https://www.turbosquid.com/licensing), [TurboSquid FAQ](https://www.turbosquid.com/help/en/articles/9937423-royalty-free-license-faq) (qua snippet; trang gốc trả 403)
- Free3D và CGTrader có nhiều mô hình WWII (Tiger I `.blend`, Sherman, máy bay, lính); giấy phép từng mô hình chưa xác minh. — [Free3D](https://free3d.com/3d-models/lowpoly-wwii), [CGTrader](https://www.cgtrader.com/3d-models/wwii) (chỉ snippet)
- Meshy.ai quảng cáo mô hình WWII "CC0" nhưng đó là mô hình sinh bằng AI, chưa kiểm điều khoản. — [Meshy tag](https://www.meshy.ai/tags/ww2) (snippet, độ tin cậy thấp)

### Inferences
- Với video kiếm tiền, danh sách an toàn theo thứ tự: CC0 (Kenney, Poly Haven, Poly Pizza upload CC0) > BlenderKit Royalty-Free/CC0 > Sketchfab CC-BY (nhớ ghi công trong mô tả) > Fab free CC-BY. Tránh mọi mô hình CC-BY-NC, CC-BY-NC-ND hay "Editorial" khi bật kiếm tiền.
- Phong cách Yarnhub là nhân vật đơn giản, nên mô hình low-poly (kể cả "Minecraft B-17") hợp phong cách hơn mô hình thực tế chi tiết, và giảm rủi ro khác biệt phong cách giữa các asset. Có thể phải tự dựng/tuỳ biến máy bay (P-51, Zero, Lancaster) bằng cách lấy asset CC-BY/CC0 làm gốc rồi tạo kiểu thống nhất.
- Hiện không thể xác nhận được "UAL và các pack Quaternius đã tải trước 28/08/2026 vẫn là CC0". Lý do: giấy phép QAL nói giấy phép hiệu lực lúc tải là giấy phép áp dụng, còn các trang pack vẫn ghi CC0. Nếu tải sau ngày đó, nên coi như áp QAL (vẫn thoải mái cho video, chỉ cấm bán lại raw asset). Với video thì rủi ro thực tế thấp cả hai trường hợp.
- Nội thất thời đó và vũ khí cầm tay chưa thấy nguồn cụ thể nào được xác minh; khả năng cao phải lọc Sketchfab/BlenderKit/Poly Pizza theo từ khoá (M1 Garand, Thompson, Nissen hut, bunker…).

### Gaps
- Chưa xác minh giấy phép của bất kỳ mô hình WWII chi tiết cụ thể nào (B-17 chi tiết, P-51, Lancaster, Zero, Sherman, tàu, nội thất). Cần mở từng trang model và đọc trường giấy phép.
- Không xác nhận được văn bản giấy phép gốc của Fab về dùng ngoài Unreal và về video render (chỉ có diễn đàn cộng đồng).
- Chưa xác minh trang gốc của TurboSquid (trả 403, chỉ có snippet).
- Chưa rõ Sketchfab sẽ giữ tải miễn phí CC ra sao sau khi KitBash tiếp quản; bài báo không đề cập.
- Chưa kiểm Poly Pizza Terms of Service (`/docs/tos`).

## 2. Nhân vật cách điệu (mặt đơn giản, tuỳ biến đồng phục/mũ sắt)

### Takeaway
Hai đường rõ nhất: Quaternius Universal Base Characters / Modular Men (rig humanoid, lập trình cho retarget, giấy phép thân thiện) hoặc MPFB (MakeHuman cho Blender, lõi CC0, tuỳ biến mạnh). Human Generator là add-on trả phí nhưng giấy phép nhân vật trong video YouTube/Vimeo công khai khá thoáng. Đồng phục, mũ sắt WWII phải tự làm hoặc lấy từ asset mô hình lẻ.

### Cited Findings
- **Quaternius Universal Base Characters**: 6 nhân vật gốc (siêu anh hùng, bình thường, thiếu niên, nam/nữ), trung bình khoảng 13k tam giác, rig Humanoid "compatible with retargeting in any engine", 20 kiểu tóc. Bản Standard một phần miễn phí (60-70%); bản Source (.blend có rig) trả phí, Patreon từ 10 USD/tháng. Trang ghi CC0, không nhắc QAL, và không mô tả blend shape mặt, chỉ tuỳ biến mắt/da trong bản Source. — [Quaternius Universal Base Characters](https://quaternius.com/packs/universalbasecharacters.html)
- **Quaternius Ultimate Modular Men**: 11 nhân vật, mỗi người chia 4 phần có thể hoán đổi, 24 animation; FBX/OBJ/glTF/Blend, CC0. — [Quaternius modular](https://quaternius.com/packs/ultimatemodularcharacters.html) (qua snippet)
- **MPFB / MakeHuman**: "All core assets (the base mesh, targets, skins…) are shared under CC0"; có thể bán mô hình tạo ra. Tài sản dưới giấy phép khác (quần áo, tóc cộng đồng) thì bạn tự chịu nghĩa vụ giấy phép đó. — [MPFB: can I sell models](https://static.makehumancommunity.org/mpfb/faq/can_i_sell_models.html)
- MPFB tích hợp Rigify và hỗ trợ animation Mixamo; menu có asset pack "Visemes 01/02" và "Faceunits 01" (chưa có chi tiết). — [MPFB why use](https://static.makehumancommunity.org/mpfb/faq/why_use.html)
- **Human Generator** là add-on trả phí: mã Python GPL, còn asset (mô hình, texture, quần áo, tóc) theo "Human Generator Digital Asset License" có hai bậc Personal/Commercial. Cần Commercial để bán tác phẩm, dùng trong game; riêng video YouTube/Vimeo công khai thì cả hai bậc đều được. Cấm chia sẻ/bán file trích xuất. Không có bản miễn phí. — [Human Generator license FAQ](https://humgen3d.com/docs/faq/license-faq), [asset license](https://help.humgen3d.com/FAQ/Human+Generator+Asset+License) (qua snippet)
- **Mixamo** có hơn nữa các nhân vật miễn phí (Fuse nhân vật cũ); FAQ chính thức: nhân vật và animation miễn phí, royalty-free, cho dự án cá nhân/thương mại/phi lợi nhuận; không được phân phối lại file thô nhân vật/animation; không dùng huấn luyện mô hình học máy; ghi công là tuỳ chọn. — [Adobe Mixamo FAQ](https://community.adobe.com/questions-696/mixamo-faq-licensing-royalties-ownership-eula-and-tos-589400) (bài đăng 29/09/2022, nói dịch vụ "currently in technology preview"), [Adobe Help FAQ](https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html) (qua snippet, trang gốc trả 403)

### Inferences
- Mặt đơn giản kiểu Yarnhub (hai chấm mắt, miệng cách điệu) dễ làm trên nhân vật Quaternius/MPFB bằng cách xoá mắt, miệng và gắn các mảng mặt hoặc shape key tự làm; hai nguồn này đều có rig tương thích animation Mixamo/UAL.
- Mixamo ở đây là mô hình "chắc chắn chạy được" cho nhân vật bình thường, nhưng chất liệu mang phong cách realistic/game, cần chỉnh ngoại hình để khớp phong cách đơn giản.
- Đồng phục Mỹ WWII (mũ M1 pot, áo field jacket) khả năng cao phải tự mô hình hoá đơn giản (dễ với low-poly) rồi gắn lên xương đầu/ngực.

### Gaps
- Chưa xác minh trực tiếp giấy phép MPFB cho phần mã (GPL/AGPL) và quần áo/tóc đi kèm; trang FAQ chỉ nói về core assets CC0.
- Không xác nhận được Mixamo còn "technology preview" hay đã ra chính thức; không có thông báo chính thức mới. Trang helpx gốc không mở được trong phiên này.
- Chưa tra Character Creator (Reallusion), VRoid hay các lựa chọn khác trong yêu cầu "Character Creator alternatives".

## 3. Animation và mocap (Mixamo, UAL, thư viện mocap, AI video-to-mocap)

### Takeaway
Mixamo vẫn chạy (trạng thái "bảo trì", từng sập 16/06/2025) và cho dùng thương mại miễn phí; UAL (CC0 trên itch.io) có 45 animation miễn phí ở bản Standard; CMU mocap dùng thương mại được; Bandai Namco KHÔNG dùng thương mại được; DeepMotion gói free KHÔNG thương mại; Rokoko Vision free có 30 giây/tháng; FreeMoCap là AGPL (đầu ra là dữ liệu của bạn).

### Cited Findings
- **Mixamo còn hoạt động năm 2026** nhưng không có cập nhật đáng kể từ khi Adobe mua (2015), thỉnh thoảng sập; sự cố 16/06/2025 (đăng nhập, tải lên/xuống hỏng). Chưa thấy thông báo chính thức đóng cửa. — [Meshy blog](https://www.meshy.ai/blog/mixamo-alternative), [3dxdev](https://3dxdev.com/is-mixamo-still-the-best-free-animation-source-in-2026/), [Adobe community thread](https://community.adobe.com/questions-696/mixamo-is-not-end-of-life-it-s-broken-and-fixable-589870) (thứ ba/cộng đồng)
- Mixamo cần Adobe ID miễn phí, không cho tài khoản Enterprise/Federated hoặc đăng ký mã nước Trung Quốc. Điều khoản dùng như mục 2. — [Adobe Help FAQ](https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html) (qua snippet)
- **Quaternius Universal Animation Library (UAL)** trên itch.io ghi "CC0 ... Free to use in personal, educational and commercial projects", không nhắc QAL. Rig humanoid chung, tương thích Unreal/Godot/Unity, cũng tương thích rig khác như Mixamo. Phiên bản 2.0 (23/01/2026), 2.1 (04/02/2026), 3.0 (16/06/2026: root motion cho di chuyển). Bản Standard (15 MB) miễn phí có 45 animation; Pro (120+ animation) từ 9,99 USD; Source (có .blend) từ 14,99 USD. Bản Unreal là GLB. — [UAL itch.io](https://quaternius.itch.io/universal-animation-library)
- Một bản UAL 2 chép trong repo bên thứ ba có License.txt chuyển từ CC0 sang QAL v1.0, phù hợp thông tin QAL ở mục 1. — kết quả tìm kiếm: [Utah repo](https://eae-git.eng.utah.edu/u1475663/games-4900-010-engine-fundmamentals/-/blob/main/Assets/Universal%20Animation%20Library%202%5BStandard%5D/Universal%20Animation%20Library%202%5BStandard%5D/License.txt) (chưa mở, chỉ snippet)
- **CMU Graphics Lab Motion Capture Database**: khoảng 2.500+ chuỗi, 144 đối tượng; theo mô tả từ các nguồn thứ ba, được sao chép/sửa/phân phối cho nghiên cứu và thương mại, chỉ cấm bán lại dữ liệu thô. Có bản BVH cộng đồng của Bruce Hahne (thân thiện MotionBuilder/Blender). — [HuggingFace gbionics/cmu-fbx](https://huggingface.co/datasets/gbionics/cmu-fbx), [una-dinosauria README](https://github.com/una-dinosauria/cmu-mocap/blob/master/READMEFIRST.txt), [cgspeed](https://sites.google.com/a/cgspeed.com/cgspeed/motion-capture/the-motionbuilder-friendly-bvh-conversion-release-of-cmus-motion-capture-database) (snippet; trang gốc mocap.cs.cmu.edu lỗi chứng chỉ SSL nên không đọc được)
- **Bandai Namco Research Motion Dataset**: GitHub chính thức ghi CC BY-NC 4.0 (không thương mại), BVH, Dataset-1 36.673 khung, Dataset-2 384.931 khung; script Blender MIT. — [GitHub BandaiNamcoResearchInc](https://github.com/BandaiNamcoResearchInc/Bandai-Namco-Research-Motiondataset). Một bài báo ghi CC BY-NC-ND 4.0; mâu thuẫn nhỏ, nhưng cả hai đều NC nên KHÔNG dùng cho video kiếm tiền. — [Automaton](https://automaton-media.com/en/news/20220430-12213/)
- **Rokoko Vision**: gói Starter miễn phí "free forever": 30 giây xử lý video AI/tháng, xuất FBX (BVH cần gói Basic 10-12 USD/tháng), text-to-motion không giới hạn. Trang sản phẩm không nói rõ có dùng thương mại hay không (có liên kết tới điều khoản). — [Rokoko Vision](https://www.rokoko.com/products/vision). Snippet từ trang giá nói có thể dùng dữ liệu mocap trong dự án thương mại "across ecosystem plans" nhưng chưa xác nhận cho gói free. — [Rokoko pricing](https://www.rokoko.com/pricing) (snippet)
- Plugin retarget Rokoko cho Blender miễn phí, ánh xạ rig nguồn (Mixamo) sang rig đích; cần tư thế nghỉ khớp (T-pose/A-pose) và hướng xương đúng. Auto-Rig Pro (khoảng 40 USD) là lựa chọn trả phí. — [Rokoko retarget guide](https://support.rokoko.com/hc/en-us/articles/4410463481489-Retarget-an-animation-in-Blender), [garagefarm](https://garagefarm.net/blog/refining-motion-capture-with-mixamo-and-blender-auto-rig-pro) (snippet)
- **FreeMoCap**: AGPLv3; nhóm phát triển sẵn lòng cấp giấy phép khác cho tích hợp thương mại. Quan điểm chung về AGPL là giấy phép áp dụng cho phần mềm chứ không cho file đầu ra (CSV, FBX, Blender). — [FreeMoCap FAQ](https://docs.freemocap.org/about/faq/); phần "đầu ra" là nhận định chung từ [choosealicense AGPL](https://choosealicense.com/licenses/agpl-3.0/), không phải lời cam kết riêng của FreeMoCap
- **DeepMotion Animate 3D**: gói Free chỉ dùng cá nhân/phi thương mại; cần gói trả phí để có giấy phép thương mại. Credit kiếm thêm bằng nhiệm vụ không đổi quyền thương mại. — [DeepMotion pricing](https://www.deepmotion.com/pricing-animate3d), [mrtechking](https://www.mrtechking.com/deepmotion/) (snippet)
- **Move.ai Move One**: gói free có 30 credit không hết hạn, quay tối đa 30 giây; Plus 225 USD/tháng (180 khi trả theo năm), Advanced 490 USD/tháng. Chưa xác định điều khoản thương mại. — [Move.ai pricing](https://docs.move.ai/knowledge/move-one-pricing) (snippet)

### Inferences
- Combo thực tế, rẻ và hợp lệ cho thương mại: UAL (CC0 trên itch.io, bản Standard miễn phí; nếu cần thêm animation thì Pro chỉ từ 9,99 USD) cho di chuyển cơ bản + Mixamo cho animation khác + CMU (BVH) cho cảnh cần dáng đặc biệt (chiến đấu, ngã) + animation tự keyframe cho cử chỉ đặc trưng của Yarnhub (nhún vai, chỉ trỏ).
- Rokoko Vision và Move.ai free có ít giây, chủ yếu dùng thử; DeepMotion free bị cấm thương mại nên bỏ qua cho video kiếm tiền (trừ khi trả phí). FreeMoCap cần webcam/camera nhiều góc và chất lượng thấp hơn, nhưng miễn phí hoàn toàn nếu chấp nhận phần AGPL.
- Dataset Bandai Namco không dùng được cho kênh kiếm tiền dù có BVH chất lượng cao.
- Kiểu Yarnhub dùng ít chuyển động và nhiều cảnh tĩnh/cử chỉ đơn giản, nên thư viện UAL+Mixamo thường đủ, không cần mocap riêng.

### Gaps
- Điều khoản thương mại của Rokoko Vision gói free, Move.ai (free và trả phí) chưa xác minh; cần đọc "Terms of Use" của từng dịch vụ.
- Không đọc được trang CMU gốc (lỗi chứng chỉ SSL); điều khoản thương mại của CMU chỉ dựa trên nguồn thứ ba.
- Chưa so sánh chất lượng thực tế giữa các công cụ AI video-to-mocap; chưa tìm benchmark.
- Chưa xác minh phiên bản UAL nào (trước/sau 28/08/2026) áp giấy phép nào; itch.io vẫn ghi CC0.

## 4. Biểu cảm mặt và lip sync cho mặt đơn giản

### Takeaway
Rhubarb Lip Sync (MIT) cho ra 6-9 hình miệng từ file âm thanh, kết hợp shape key trong Blender qua add-on cộng đồng (Rhubarb Lipsync NG, add-on của Scaredyfish). Mặt đơn giản kiểu Yarnhub hợp với hình miệng dạng "hoạt hình 2D" hơn là lip sync chi tiết.

### Cited Findings
- Rhubarb Lip Sync theo giấy phép MIT (chủ bản quyền Daniel Wolf), cho phép đóng gói và dùng thương mại, kể cả trong add-on Blender. — [Rhubarb LICENSE](https://github.com/DanielSWolf/rhubarb-lip-sync/blob/master/LICENSE.md), [issue #81](https://github.com/DanielSWolf/rhubarb-lip-sync/issues/81) (snippet)
- Rhubarb dùng 6 đến 9 hình miệng; sáu hình đầu (A-F) dựa trên bảng Hanna-Barbera cổ điển; từng dùng cho game Thimbleweed Park. — [Rhubarb GitHub](https://github.com/danielswolf/rhubarb-lip-sync) (snippet)
- Add-on Blender "Rhubarb Lipsync NG" (Premysl Srubar, MIT) và add-on Rhubarb của Scaredyfish ánh xạ đầu ra sang shape key hoặc action armature. — [Superhive docs](https://superhivemarket.com/products/rhubarb-lipsync-ng/docs), [Blender Artists](https://blenderartists.org/t/blender-rhubarb-lipsync-trying-to-run-on-4-1/1522646) (snippet)
- Workflow thường gặp: mỗi hình miệng Rhubarb là một shape key (0 đến 1), chỉnh lại trong NLA. — [3dwithus](https://3dwithus.com/automated-lip-sync-animation-3d-model-blender-rhubarb) (snippet)
- MPFB có asset pack Visemes và Faceunits; chưa có chi tiết số shape key hay chuẩn (ví dụ ARKit). — [MPFB why use](https://static.makehumancommunity.org/mpfb/faq/why_use.html)
- Pack Universal Base Characters không mô tả blend shape mặt trên trang. — [Quaternius](https://quaternius.com/packs/universalbasecharacters.html)

### Inferences
- Với mặt giống Yarnhub, cách rẻ nhất: thân 3D + đầu có mặt phẳng, 6-9 mảng miệng làm shape key (hoặc đổi texture) khớp bộ hình Rhubarb A-H/X, chạy Rhubarb trên file thoại để tự sinh keyframe.
- Giọng đọc có thể được tạo từ Vbee (dự án đã có); Rhubarb cần file âm thanh WAV/OGG và tuỳ chọn transcript để khớp tốt hơn.

### Gaps
- Chưa tự kiểm phiên bản Rhubarb tương thích Blender 4.x/5.x (một bài trên Blender Artists hỏi chạy trên 4.1; chưa đọc câu trả lời).
- Chưa xác minh chất lượng với tiếng Việt hay tiếng Anh theo ngữ cảnh kênh; Rhubarb chính thức hỗ trợ tiếng Anh (và dùng được cho ngôn ngữ khác với độ chính xác thấp hơn) — chưa tìm nguồn trực tiếp.
- Chưa tra FaceBuilder, Faceit hay Auto-Rig Pro face (không có trong phạm vi snippet).

## 5. VFX miễn phí (lửa, khói, nổ, đạn tracer, mây)

### Takeaway
Có vài nguồn CC0 đáng dùng: Unity Labs Paris (flipbook Houdini), CGHEVEN (1.000+ asset CC0, 25 flipbook khói/lửa), SpritePilot (pixel art). Poly Haven cho HDRI/texture bầu trời CC0. Chưa tìm thấy nguồn CC0 riêng cho đạn tracer hay mây dạng flipbook.

### Cited Findings
- **Unity Labs Paris**: bộ chuỗi ảnh/flipbook VFX tạo bằng Houdini, CC0, phát hành 28/11/2016; có chuỗi khung thô (EXR/TGA) và sheet flipbook ghép sẵn. — [Unity blog](https://unity.com/blog/engine-platform/free-vfx-image-sequences-flipbooks), [Toolfarm](https://www.toolfarm.com/news/freebie_free_vfx_image_sequences_flipbooks_from_unity_labs/)
- **CGHEVEN**: 1.000+ asset CC0 (bài 08/08/2025), gồm 25 flipbook khói/lửa lưới 6x6 và 8x8, dùng được trong Unreal, Blender, Godot, không đăng ký. — [CGHEVEN](https://cgheven.com/blog/top-free-smoke-fire-vfx-assets-for-real-time-rendered-use)
- **SpritePilot**: hiệu ứng pixel art CC0 (nổ, khói, lửa, nước, tia lửa) 16 và 32 px; hợp phong cách pixel, không hợp 3D. — [SpritePilot](https://spritepilot.com/free-game-assets/effects)
- **Poly Haven** (CC0) có HDRI/texture dùng làm bầu trời, mây nền. — [Poly Haven license](https://polyhaven.com/license)
- **Kenney** có các pack hiệu ứng/particle CC0 (Kenney ghi mọi asset trên trang là CC0). — [Kenney support](https://kenney.nl/support) (không kiểm tên pack cụ thể)

### Inferences
- Với cảnh nổ/khói/lửa, flipbook dạng ảnh phẳng (billboard có hình dán) chạy tốt trong EEVEE và hợp thẩm mỹ "đơn giản" hơn mô phỏng thật. Mantaflow (tích hợp sẵn Blender) là phương án không cần asset ngoài.
- Tracer đạn, đường đạn: có thể tự tạo bằng mesh dẹt phát sáng (emission) và keyframe, nhanh hơn tìm asset.
- Mây có thể dùng sprite phẳng cách điệu hoặc volume đơn giản.

### Gaps
- Chưa kiểm giấy phép từng file trong CGHEVEN (chỉ đọc snippet bài blog), Unity Labs (bài 2016), SpritePilot.
- Chưa tìm được nguồn CC0 cụ thể cho: đạn tracer, tia lửa súng (muzzle flash), mây dạng flipbook, hiệu ứng khói động cơ máy bay.
- Chưa tra Fab/BlenderKit cho gói VFX miễn phí.

## Đề xuất workflow (tổng hợp cho người viết báo cáo)

### Takeaway
Quy trình gọn nhất cho solo creator: nhân vật cách điệu (Quaternius hoặc MPFB) + rig humanoid chung + animation UAL/Mixamo + mặt shape key + Rhubarb + VFX flipbook CC0 + mô hình phương tiện lẻ ghi công CC-BY.

### Cited Findings
- Mọi mục trên có trích dẫn riêng; các điểm quyết định: QAL v1.0 của Quaternius ([license](https://quaternius.com/license.html)), Mixamo thương mại được ([Adobe FAQ](https://community.adobe.com/questions-696/mixamo-faq-licensing-royalties-ownership-eula-and-tos-589400)), YouTube yêu cầu ghi công khi dùng CC ([YouTube Help](https://support.google.com/youtube/answer/2797468?hl=en)), BlenderKit cho bán video render ([FAQ](https://www.blendkit.com/docs/licenses/licensing-faq/)).

### Inferences
- Giữ một file `CREDITS.md` và một thư mục `evidence/` (ảnh chụp trang giấy phép, ngày tải, URL) cho mọi asset; dán credit CC-BY vào mô tả video YouTube và Facebook (chỉ cần tên, tác giả, nguồn, giấy phép).
- Tách mô hình có giấy phép khác nhau trong cùng file Blender bằng collection đặt tên theo giấy phép để lọc khi đăng.
- Facebook không có trang chính sách tương đương đã xác minh: nên coi ghi công trong mô tả là đủ cho CC-BY.
- Đừng phân phối lại file .blend có asset nguồn (QAL, Mixamo, Royalty-Free BlenderKit đều cấm bán/phân phối lại file thô); chỉ phát hành video đã render.

### Gaps
- Chưa đọc chính sách Facebook về nội dung CC/giấy phép bên thứ ba và cơ chế Content ID/Rights Manager với asset âm thanh/hình.
- Chưa kiểm chi phí và hạn chế của gói Quaternius Patreon (nguồn .blend của Universal Base Characters).
