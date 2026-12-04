# AI hỗ trợ làm hoạt hình 3D lịch sử kiểu Yarnhub so với Blender thuần (tính đến 2026-11-09)

Ghi chú phương pháp: công cụ tìm kiếm trả về bản tóm tắt chứ không phải trang gốc, trừ các trang tôi đã fetch trực tiếp (Meta about.fb.com, creators.facebook.com, 404 Media). Chỗ nào chỉ dựa trên tóm tắt tìm kiếm tôi ghi rõ. Giá thay đổi nhanh; mọi con số cần xác nhận lại trên trang giá trước khi chi tiền.

## 1. Quy trình 3D-guide / video-to-video (Blender greybox -> AI restyle): công cụ, nhất quán nhân vật, chi phí cho 60 giây

### Takeaway
Quy trình "dựng thô trong Blender, xuất depth/pose/canny, để mô hình video phủ phong cách" là quy trình đã có thật và được cộng đồng ComfyUI dùng, nhưng mô hình mở mạnh (Wan 2.2 VACE/Fun Control) không chạy thực tế trên Mac mini M4 16GB. Cách khả thi cho người làm là dịch vụ trả tiền (Runway Aleph/Gen-4, Veo qua Flow, Kling, Luma Modify). Giữ nhất quán nhân vật bằng ảnh tham chiếu giảm trôi hình nhưng không loại bỏ.

### Cited Findings
- Workflow phổ biến: quay "greybox" trong Blender (bố cục, camera, chuyển động nhân vật), xuất depth pass cộng canny/outline, đưa vào ComfyUI làm control video cho Wan 2.1 VACE hoặc Wan 2.2 Fun Control; depth map giữ bố cục, độ sâu và góc máy, mô hình phủ phong cách theo prompt hoặc ảnh tham chiếu; kết hợp depth với pose/canny bằng cách trộn các control video hoặc nối nhiều control unit dùng chung ảnh tham chiếu. (Đây là tóm tắt của kết quả tìm kiếm, không phải đọc trang đầy đủ.) — [Reddit r/StableDiffusion](https://www.reddit.com/r/StableDiffusion/comments/1oih20a/question_wan_22_fun_control_combined_with_blender/), [RunComfy Blender-to-ComfyUI](https://www.runcomfy.com/comfyui-workflows/blender-to-comfyui-ai-renderer-2-0-workflow-cinematic-video-output), [ThinkDiffusion Wan 2.1 depth control](https://learn.thinkdiffusion.com/depth-in-every-frame-how-wan-2-1-elevates-video-generation-using-control-loras/), [VACE issue #102](https://github.com/ali-vilab/VACE/issues/102)
- Chạy Wan 2.2 trên Mac 16GB M4/M4 Pro: nhiều thread báo là cực chậm hoặc không thực tế; 16GB bộ nhớ thống nhất thường không đủ cho model lớn, MPS hay chậm hoặc lỗi; hướng dẫn khuyến nghị tối thiểu 16GB VRAM/unified cộng 32-64GB RAM hệ thống ngay cả với GGUF. Bản 5B có thể là ứng viên duy nhất nhưng các nguồn không đưa số đo cụ thể; không nguồn nào nói về VACE trên Mac. — [Reddit: Wan 2.2 trên M4 Pro 16GB](https://www.reddit.com/r/comfyui/comments/1qxg8qy/can_wan_22_work_smoothly_on_mac_m4_pro_16gb_ram/), [Reddit: Wan2.2 on Apple Silicon](https://www.reddit.com/r/comfyui/comments/1o7iyap/wan22_on_apple_silicon/), [Reddit: M4 Air 16GB](https://www.reddit.com/r/comfyui/comments/1og7wab/can_wan22_run_on_mac_m4_air_16gb_ram/), [wan27.org guide](https://wan27.org/blog/wan-2-2-comfyui-workflow-guide)
- Veo 3.1 trong Flow: có chế độ khung đầu và khung cuối (nội suy chuyển động giữa hai khung) và "Ingredients to Video" nhận tối đa 3 ảnh tham chiếu (cảnh, nhân vật, vật, phong cách) để giảm trôi hình giữa các shot. — [Google Cloud: Veo 3.1 prompting guide](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1), [flowveo3.com first/last frame](https://flowveo3.com/posts/veo-3-1-first-last-frame-guide), [Skywork Veo 3.1 Flow guide](https://skywork.ai/blog/ai-video/veo-3-1-flow-ultimate-guide)
- Giá Veo 3.1 trong Flow theo trang trợ giúp chính thức (tóm tắt tìm kiếm): Lite 10 credit (5 cho Ultra), Fast 20 credit (10 cho Ultra), Quality 100 credit, mỗi clip 4/6/8 giây (Quality 8 giây). Gói Google AI Pro $19,99/tháng được 1.000 credit/tháng, Plus $4,99 được 200, cộng 50 credit/ngày (số 50/ngày chỉ có ở nguồn bên thứ ba). — [Flow Help](https://support.google.com/flow/answer/16526234?hl=en&co=GENIE.Platform%3DAndroid), [camclo3d Veo pricing](https://camclo3d.com/blog/veo-3-pricing), [framesurfer](https://framesurfer.com/blogs/veo-3-pricing), [veo3ai.io](https://www.veo3ai.io/blog/is-google-flow-free)
- Giá API Gemini cho Veo 3.1 từ $0,05/giây (Lite) tới $0,60/giây (mức cao). — [camclo3d](https://camclo3d.com/blog/veo-3-pricing)
- Runway: Act-Two (performance capture) 5 credit/giây, tối thiểu 3 giây. Aleph (video-to-video, restyle) 28 credit/giây (140 credit/5 giây) theo trang Academy và pricing, nhưng cùng trang có chỗ ghi 15 credit/giây ở "biến thể khác" (chưa giải thích được chênh lệch). Gen-4.5 12 credit/giây. Gói: Standard $15/tháng 625 credit; Pro $35/tháng 2.250 credit; Max $95/tháng 9.500 credit. — [Runway Help: Act-Two](https://help.runwayml.com/hc/en-us/articles/42311337895827-Performance-Capture-with-Act-Two), [Runway Academy models & pricing](https://academy.runwayml.com/models-pricing), [Runway pricing](https://runway.com/pricing), [camclo3d Runway](https://camclo3d.com/blog/runway-pricing)
- Gen-4/Gen-4.5 dùng ảnh tham chiếu để giữ nhân vật, vật, bối cảnh nhất quán giữa các lần gen và cảnh nhiều shot, không cần fine-tune. — [invideo](https://invideo.io/blog/runway-gen-4-ai-video-generator/), [thedaycurrent](https://thedaycurrent.com/ai/kling-vs-runway-vs-luma)
- Kling O1 và Luma Modify (Ray3 Modify) cùng loại sửa/phong cách hoá video có sẵn; với Luma, chỉnh mạnh hơn thì bám chuyển động camera gốc kém đi. Không nguồn nào cho giá theo giây của hai công cụ này; Luma trả phí $30-$300/tháng. — [dualview.ai](https://www.dualview.ai/blog/ai-tools/ai-video-editing-models.html), [Reddit r/generativeAI](https://www.reddit.com/r/generativeAI/comments/1wz2kr8/runway_vs_kling_vs_minimax_vs_luma_what_matters/), [kenerateai](https://kenerateai.com/blogs/kling-vs-runway-vs-luma-2026)

### Inferences
- Chi phí 60 giây (tính tay từ các số trên, chưa tính gen lại): Runway Aleph 28 credit/giây x 60 = 1.680 credit; với giá gói Pro ($35/2.250 credit, khoảng $0,0156/credit) là khoảng $26, với Standard ($15/625, khoảng $0,024/credit) khoảng $40. Gen-4.5 12 x 60 = 720 credit, khoảng $11-17. Veo 3.1 Fast qua Flow, 60 giây = 7,5 clip 8 giây x 20 credit = 150 credit (gói Pro khoảng $3 nếu mỗi clip đạt ngay lần đầu). Thực tế phải nhân với số lần gen lại; với tiêu chuẩn "không méo tay, không đổi mặt" của người dùng, nhân 3-5 lần là hợp lý nhưng đây là ước tính của tôi, không có nguồn.
- Số credit người dùng đang trả ở Flow (7-15 credit cho clip 4-10 giây, Omni 1.1 Flash 720p) thấp hơn bảng Veo 3.1 ở trên vì là mô hình khác; không so trực tiếp được.
- Với bộ ba Mac 16GB, Wan VACE cục bộ không phải lựa chọn thực tế; chỉ chạy được bằng thuê GPU đám mây (không có nguồn giá trong ghi chú này).
- Về nhất quán: ảnh tham chiếu và khung đầu/cuối là công cụ ở mức "giảm trôi", không phải đảm bảo; khớp với phương pháp người dùng đã duyệt (dựng dáng 3D rồi Flow vẽ lại) vì dáng và cỡ do Blender khoá, AI chỉ vẽ nét.

### Gaps
- Không tìm thấy benchmark độc lập về độ nhất quán nhân vật qua nhiều clip (Veo 3.1 vs Runway vs Kling) hay tỉ lệ clip phải gen lại.
- Không có giá theo giây của Kling O1, Luma Modify; không xác nhận được con số Aleph 28 hay 15 credit/giây là đúng cho bản hiện hành.
- Không có số đo Wan 2.2 5B/VACE trên M4 16GB (thời gian, độ phân giải).
- Không xác nhận được giá thuê GPU đám mây cho Wan VACE.

## 2. Image-to-3D / text-to-3D để tạo asset nhanh: chất lượng, giấy phép thương mại, chạy trên Mac M4

### Takeaway
Meshy, Tripo, Rodin, Hunyuan3D đều dựng được mesh từ ảnh; Meshy được mô tả là ổn định nhất cho sản xuất, Tripo nhanh nhất, Rodin và Hunyuan chi tiết hình học tốt nhưng cần dọn. Quyền thương mại của dịch vụ đám mây gắn với gói trả phí; Hunyuan3D mở trọng số có ràng buộc lãnh thổ (loại trừ EU, Anh, Hàn Quốc). Hunyuan3D 2.1 có bản port chạy trên Apple Silicon (MPS/MLX) nhưng là cộng đồng làm.

### Cited Findings
- Xếp hạng (từ bài so sánh, một nguồn là trang của chính Meshy nên có thể thiên vị): Meshy 7.1 ổn định nhất cho sản xuất, PBR và xuất cho engine; Tripo 3.1/P2 nhanh, hợp tạo mẫu; Rodin Gen-2.5 và Hunyuan3D chi tiết hình học cao, Rodin cần thợ dọn, Hunyuan thường xem là giai đoạn concept hoặc tự host. — [marcellinusprevailer.com](https://marcellinusprevailer.com/meshy-vs-tripo-rodin-hunyuan-3d-generator-2077dd4d4533), [Scenario comparison](https://help.scenario.com/articles/1263568892-comparing-generative-3d-models)
- Thông số: Hunyuan3D 3.1 Pro 10B tham số, voxel 1536, nhận ảnh đơn hoặc tới 8 góc nhìn, tới 1,5 triệu mặt; Meshy 7.1 nhận ảnh đơn hoặc 4 góc, hình học tiêu chuẩn/2K/4K, PBR 2K-8K; Tripo 3.1/P2 diffusion 3D gốc, có quad mesh, tối đa 50.000 mặt. — [Scenario comparison](https://help.scenario.com/articles/1263568892-comparing-generative-3d-models)
- Giấy phép: Meshy, Tripo, Rodin giới hạn quyền thương mại đầy đủ ở gói trả phí; bản miễn phí có hạn chế (Meshy mặc định CC BY 4.0). — [Meshy blog](https://www.meshy.ai/blog/best-ai-tools-for-3d-printing)
- Hunyuan3D 2.1 theo "Tencent Hunyuan 3D 2.1 Community License": cho phép thương mại (ví dụ ứng dụng tới 1 triệu người dùng hàng tháng) nhưng loại trừ lãnh thổ EU, Anh, Hàn Quốc. Ngưỡng và điều khoản chính xác cần đối chiếu văn bản gốc, tôi chưa đọc. — [HF: hunyuan3d-2.1-mlx](https://huggingface.co/AgenticVibes/hunyuan3d-2.1-mlx), [cpu3d.com](https://cpu3d.com/en/ai3d/hunyuan3d-mac/), [Meshy vs Hunyuan3D](https://www.meshy.ai/compare/meshy-vs-hunyuan3d)
- Chạy trên Mac: có các bản port cộng đồng cho Apple Silicon bằng MPS hoặc MLX (ví dụ dgrauet/Hunyuan3D-2.1-mlx) cho cả tạo hình và PBR texture. Bản mở gốc yêu cầu GPU NVIDIA 10-29GB theo trang Meshy. — [dgrauet/Hunyuan3D-2.1-mlx](https://github.com/dgrauet/Hunyuan3D-2.1-mlx), [cpu3d.com](https://cpu3d.com/en/ai3d/hunyuan3d-mac/), [Meshy vs Hunyuan3D](https://www.meshy.ai/compare/meshy-vs-hunyuan3d)
- Không tìm thấy thông tin về TRELLIS trong lượt tìm này.

### Inferences
- Với nhân vật hoạt hình kiểu Yarnhub (hình khối đơn giản, đầu to), asset từ ảnh nhân vật gốc do chính người dùng thiết kế rồi qua Meshy/Tripo trả phí là hướng ít rủi ro giấy phép nhất; Hunyuan3D cục bộ cần kiểm tra vị trí cư trú/đối tượng người xem do điều khoản lãnh thổ (người dùng ở Việt Nam, không thuộc danh sách loại trừ, nhưng khán giả EU/Anh có thể liên quan; cần đọc văn bản giấy phép).
- Mesh AI thường cần retopo và dọn trước khi rig; rủi ro "tay méo, đổi dáng" chuyển từ khung hình sang mô hình 3D, nhưng một khi mô hình 3D đã duyệt thì nó cố định qua mọi cảnh, đây là lợi thế nhất quán so với gen video.

### Gaps
- Không có thử nghiệm độc lập về chất lượng mesh cho nhân vật cách điệu; không có số liệu tốc độ Hunyuan3D 2.1 trên M4 16GB.
- Chưa đọc văn bản giấy phép Tencent đầy đủ và điều khoản thương mại hiện hành của Meshy/Tripo/Rodin.
- Không có thông tin về TRELLIS.

## 3. Tự động rig, tạo chuyển động, lip-sync

### Takeaway
Rig tự động miễn phí (AccuRIG 2) và dịch vụ rig của Meshy có sẵn; text-to-motion mã nguồn mở đã có (Tencent HY-Motion 1.0, 30/12/2025). Phần tìm kiếm về Mixamo, MotionGPT và lip-sync cho kết quả mỏng, nhiều chỗ còn là khoảng trống.

### Cited Findings
- AccuRIG 2 của Reallusion là công cụ auto-rig miễn phí, có preset xuất cho Blender, Unreal, Cinema 4D; bài của Reallusion nói dùng không phí bản quyền cho indie, game, studio (nguồn của chính hãng nên thiên vị; chưa đọc điều khoản giấy phép). — [Reallusion Magazine: AccuRIG 2 vs Mixamo](https://magazine.reallusion.com/2025/07/30/accurig-2-vs-mixamo-smarter-auto-rigging-for-3d-animators/)
- Meshy có auto-rig ngay trên trình duyệt, thư viện hơn 600 animation preset, tích hợp Unity, Unreal, Blender, Maya, Godot, Roblox; Tripo cũng có rig và retopo trước khi xuất. — [Meshy vs Hunyuan3D](https://www.meshy.ai/compare/meshy-vs-hunyuan3d), [YouTube dlDdaVNCtZo (chỉ có tóm tắt)](https://www.youtube.com/watch?v=dlDdaVNCtZo)
- Tencent HY-Motion 1.0 phát hành 30/12/2025, mã nguồn mở, text-to-motion 3D người dựa trên DiT với flow matching; có hai bản 1,0B và 0,46B (Lite), huấn luyện trên hơn 3.000 giờ dữ liệu chuyển động; cộng đồng có add-on đưa animation vào Blender (chưa rõ chất lượng). — [Hugging Face: tencent/HY-Motion-1.0](https://huggingface.co/tencent/HY-Motion-1.0), [hymotion.app](https://hymotion.app/), [GitHub topic hy-motion](https://github.com/topics/hy-motion)

### Inferences
- Pipeline lai khả dĩ: ảnh nhân vật gốc -> mesh (Meshy/Tripo) -> rig (AccuRIG 2 hoặc Meshy) -> animation từ thư viện/HY-Motion -> render Blender. Cách này giữ ngoại hình nhân vật cố định, hợp với nguyên tắc người dùng đã đặt "không để AI tự nghĩ chuyển động" (`ai-art-quality.md`).
- Hoạt hình kiểu Yarnhub chủ yếu là dáng và cử chỉ đơn giản nên thư viện chuyển động đã có là đủ; text-to-motion chỉ nên là phương án bổ sung và phải soát từng clip.

### Gaps
- Không có kết quả về điều khoản thương mại của Mixamo (chưa kiểm tra), MotionGPT, hay công cụ lip-sync (3D viseme hay AI). Chưa có đánh giá chất lượng HY-Motion cho chuyển động nhân vật cách điệu hay yêu cầu phần cứng (Mac chưa rõ).
- Chưa xác nhận giấy phép của HY-Motion (nguồn chỉ nói "mã nguồn mở").

## 4. Kênh làm video lịch sử/WWII kiểu 3D bằng AI: phản ứng và tình trạng kiếm tiền (YouTube, Meta)

### Takeaway
Có làn sóng kênh lịch sử/WWII do AI làm hàng loạt, bắt chước phong cách tài liệu 3D, bị cộng đồng gọi là "AI slop"; Yarnhub (làm tay) còn bị bình luận nhầm là AI. YouTube đã siết chính sách "inauthentic content" từ 15/7/2025. Meta (cập nhật 13/3/2026) phạt nội dung không gốc bằng giảm phân phối và mất kiếm tiền; chính sách không cấm AI nhưng loại nội dung hàng loạt không thêm giá trị. Cần lưu ý: tôi KHÔNG tìm được số liệu view/doanh thu của các kênh AI này.

### Cited Findings
- Các kênh "boring history" bằng AI (Sleepless Historian, Boring History Bites, History Before Sleep, v.v.) làm video 3+ giờ; một video 2 giờ đạt 2,3 triệu view; giới sáng tạo (Pete Kelly, kênh History Time) nói việc từng mất sáu tháng giờ làm trong một ngày, nội dung và hình hay sai; YouTube nói tháng 7/2025 sẽ giảm kiếm tiền video "mass produced", nhưng tới tháng 9/2025 gợi ý vẫn đầy kênh loại này (bài báo không đo được hiệu quả). — [404 Media](https://www.404media.co/ai-generated-boring-history-videos-are-flooding-youtube-and-drowning-out-real-history/)
- Cập nhật YouTube Partner Program 15/7/2025: đổi "repetitious content" thành "inauthentic content", nhắm nội dung hàng loạt, lặp khuôn mẫu, gồm AI tự động và giọng tổng hợp không có bình luận có ý nghĩa; đại diện YouTube (Rene Ritchie) nói nội dung hàng loạt vốn đã không đủ điều kiện kiếm tiền từ nhiều năm, bản cập nhật chỉ làm rõ; kênh không lộ mặt không tự động bị phạt nếu có kể chuyện/sáng tạo gốc. — [Mashable](https://mashable.com/article/youtube-monetization-ai-slop-mass-produced-videos), [YouTube Help](https://support.google.com/youtube/answer/1311392?hl=en), [async.com](https://async.com/blog/youtube-monetization-update/), [subsub.io](https://www.subsub.io/blog/youtube-inauthentic-content-policy-2025)
- Phản ứng cộng đồng: các tóm tắt tìm kiếm trích kênh TJ3 History (video tháng 7 và 10/2026, "How AI Slop is Altering World War II History") nói kênh AI bóp méo lịch sử WWII, và diễn đàn ww2aircraft.net có chủ đề "dramatic uptick" về video AI slop WWII; các kênh này được mô tả là dùng kịch bản tự động, giọng tổng hợp, hình nhân tạo, mô phỏng phong cách tài liệu 3D. Tôi không đọc được nội dung video (trang chỉ trả tiêu đề) nên đây là mô tả của tóm tắt tìm kiếm. — [YouTube: How AI Slop is Altering WWII History](https://www.youtube.com/watch?v=iUfP6amE7UA), [Reddit r/WorldWar2](https://www.reddit.com/r/WorldWar2/comments/1ncu10g/anyone_know_how_accurate_youtube_channel_ww2/), [ww2aircraft.net](https://ww2aircraft.net/forum/threads/dramatic-uptick-in-wwii-aviation-related-ai-slop-videos-on-youtube.66384/)
- Yarnhub bị nhầm là AI: các tóm tắt báo cáo bình luận gọi video 3D của Yarnhub là AI, kể cả video đăng từ trước làn sóng AI. — [Reddit r/YarnHub](https://www.reddit.com/r/YarnHub/comments/1voohxt/dumb_guy_comments_on_newest_video/), [YouTube iIm3f1qTvp8](https://www.youtube.com/watch?v=iIm3f1qTvp8)
- Một blog hướng dẫn (có lợi ích thương mại, chưa kiểm chứng) nói kênh hoạt hình 3D như Zack D Films đạt 24 triệu sub và 53 tỉ view trong bốn năm và thành công này kích thích định dạng lịch sử ngắn tự động bằng AI. — [longstories.ai](https://longstories.ai/blog/complete-guide-ai-3d-animation-youtube)
- Meta, trang chính thức 13/3/2026: nội dung do người sáng tạo tự quay/sản xuất là gốc; Reels dùng tư liệu bên thứ ba chỉ được coi là gốc khi thêm thông tin, phân tích hoặc cải thiện cốt truyện đáng kể; nội dung trùng lặp hoặc sửa nhẹ, thêm viền/chú thích/đổi tốc độ là không gốc; nếu tiếp tục đăng chủ yếu nội dung không gốc, tài khoản có thể bị xem là "non-recommendable" và bị tắt kiếm tiền; có thể kháng nghị. Trang này KHÔNG nhắc tới nội dung AI hay nhãn AI. — [Meta: Rewarding original creators](https://about.fb.com/news/2026/03/rewarding-original-creators-on-facebook/)
- Meta, bài 14/7/2025: lặp lại việc tái sử dụng nội dung người khác dẫn tới mất tạm thời quyền vào chương trình kiếm tiền và giảm phân phối toàn tài khoản; bản sao trùng lặp bị giảm phân phối; Meta đã xử lý khoảng 500.000 tài khoản spam/giả mạo nửa đầu 2025 và gỡ khoảng 10 triệu hồ sơ mạo danh. Bài cũng không nhắc AI. — [Meta Creators](https://creators.facebook.com/blog/combating-unoriginal-content/)
- Về nội dung AI trên Meta, các nguồn thứ cấp (không phải Meta) nói Meta không cấm AI nếu người làm thêm giá trị gốc, nhưng sản phẩm AI thô hoặc đăng hàng loạt không đủ điều kiện kiếm tiền. — [relevantaudience.com](https://www.relevantaudience.com/general-topics/metas-new-rules-for-original-content/), [cinerads.com](https://www.cinerads.com/blog/facebook-ai-content-monetization-policy)
- Nhãn AI: Meta công bố ngày 6/2/2024 sẽ gắn "AI info" lên video/ảnh/âm thanh trên Facebook, Instagram, Threads; phát hiện bằng metadata C2PA/IPTC và bộ phân loại riêng; một nguồn thứ cấp nói nội dung AI bị gắn cờ/lừa dối có thể mất tới khoảng 80% tiếp cận (nặc danh, chưa kiểm chứng); Inc. nói một phát ngôn viên Meta xác nhận tháng 9/2026 rằng tài khoản không tuân thủ quy tắc nhãn AI có thể không còn được gợi ý trên Reels/Explore của Instagram (tóm tắt tìm kiếm, chưa đọc bài). Một nguồn khác nói nhãn "Made with AI" cho bài đăng tự nhiên bắt đầu tháng 5/2026, mâu thuẫn mốc thời gian 2024, nên dòng thời gian không rõ. — [Meta 2024](https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content-and-manipulated-media/), [CBC](https://www.cbc.ca/news/business/meta-labelling-ai-generated-images-from-open-ai-google-1.7106050), [auditsocials](https://www.auditsocials.com/blog/meta-ai-generated-content-label-policy-2026), [Inc.](https://www.inc.com/victoria-salves/meta-new-instagram-rule-follows-3-rivals-wont-apply-to-facebook-threads-yet/91399253), [coinis.com](https://coinis.com/blog/meta-ai-content-labeling-facebook-instagram-ads-2026)

### Inferences
- Rủi ro nền tảng lớn nhất không phải "AI bị cấm" mà là (a) bị gộp vào cụm "kênh AI hàng loạt" nên bị giảm phân phối/kiếm tiền, và (b) khán giả gắn mác "AI slop" vì phong cách giống nhau (Yarnhub làm tay còn bị nhầm). Pipeline Blender thuần có lợi thế bảo vệ được: dựng ra được file nguồn, metadata không có dấu hiệu AI, kể được quy trình.
- Phương án lai có nội dung AI sinh video (Veo/Runway) sẽ mang C2PA/SynthID (người dùng đã có quy tắc `ai-art-quality.md` ghi hình Flow luôn mang SynthID) nên dễ bị nhãn tự động; phương án AI chỉ dùng ở khâu asset (mesh, texture, hậu cảnh) rồi render Blender ra pixel mới thì ít bị dấu vết hơn, nhưng đừng giả định được: chưa có nguồn nói Meta phát hiện thế nào với video render từ asset AI.
- Với tiêu chuẩn Meta "thêm giá trị gốc", kênh có kịch bản do người viết, nhân vật gốc và nghiên cứu riêng (như quy trình hiện tại của người dùng) khó bị coi là hàng loạt; chu kỳ đăng thưa, chất lượng cao củng cố điều này (khớp quan sát đã ghi trong `ai-art-quality.md`).

### Gaps
- Không tìm được số view, số sub, doanh thu hay tình trạng kiếm tiền của bất kỳ kênh AI WWII/lịch sử 3D ngắn cụ thể nào; 404 Media chỉ có một con số (2,3 triệu view, video "boring history").
- Không tìm được nguồn xác nhận kênh nào bị gỡ kiếm tiền sau cập nhật YouTube 7/2025.
- Không xác nhận được văn bản chính sách Meta về AI-generated content ở 2026 (trang Meta 3/2026 và 7/2025 không nhắc AI; thông tin AI đến từ nguồn thứ cấp). Mâu thuẫn dòng thời gian nhãn AI chưa giải quyết được.
- Không đọc được nội dung các video của TJ3 History nên chưa biết họ nêu kênh cụ thể nào.
- Chưa có đánh giá về ảnh hưởng nhãn AI lên tiếp cận của video đã khai báo đúng.

## Khuyến nghị (tổng hợp, dựa trên các phần trên)

Đây là phần suy luận của tôi, không phải trích nguồn.

1. Khung chính: giữ Blender thuần cho nhân vật, dáng và camera. Không chuyển sang gen video toàn phần cho 60 giây Short: chi phí rẻ nếu chỉ tính credit lần đầu (khoảng $3 cho Veo Fast qua Flow Pro, khoảng $11-40 cho Runway) nhưng nhân với số lần gen lại và vẫn rơi vào các lỗi người dùng không chấp nhận (tay, đổi mặt, giật), cộng rủi ro nhãn AI/mác "slop" như mục 4.
2. Dùng AI ở khâu asset và tiền kỳ, nơi lỗi có thể soát một lần rồi khoá: Flow/Nano Banana vẽ concept và texture; Meshy hoặc Tripo (gói trả phí) tạo mesh từ ảnh nhân vật gốc, rồi dọn và rig bằng AccuRIG 2; thư viện chuyển động có sẵn, HY-Motion chỉ để thử.
3. Dùng gen video (Veo khung đầu/cuối, hoặc Runway Aleph) có chọn lọc cho một vài cảnh khó dựng (đám đông, khói, hiệu ứng), từ khung đầu/cuối do Blender render ra, đúng phương pháp "dáng 3D rồi Flow vẽ lại" đã duyệt; mỗi lần gen thử một mẫu rồi duyệt trước khi chi credit.
4. Không đầu tư Wan VACE cục bộ trên Mac mini M4 16GB.
5. Việc cần kiểm trước khi quyết: giá Aleph thật hiện hành; giấy phép Meshy/Tripo gói trả phí và Tencent 3D; cách Meta xử lý video render từ asset AI; thử một clip Veo 8 giây từ khung Blender để đo tỉ lệ đạt.
