# Pipeline một người làm hoạt hình 3D kiểu Yarnhub trên Mac mini M4 16 GB (nghiên cứu 2026-11-09)

Phạm vi: chỉ WebSearch/WebFetch, không cài gì. Không lặp lại `research_notes/blender-toon-pipeline.md` (toon shader, nhân vật CC0, mặt 2D, bpy cơ bản đã có ở đó). Mục "Inferences" là suy luận của người nghiên cứu, không có nguồn. Số đo render duy nhất đáng tin là số người dùng tự đo: ~2,2-2,7 s/khung ở 1080p, 24 samples, EEVEE headless (đề bài). Nhiều trang tôi chỉ đọc được bản tóm tắt tìm kiếm (không đọc nguyên văn); chỗ đó ghi "(tóm tắt tìm kiếm)".

## 1. Blender (EEVEE/Cycles) vs Unreal Engine 5 vs three.js vs Godot: cái nào ra look Yarnhub nhanh nhất cho một người làm bằng script?

### Takeaway
Yarnhub thật sự làm bằng Unreal Engine (Sequencer, xe/máy bay/tàu), đã bỏ Blender cho phần cinematic chính. Nhưng UE5 trên Mac 16 GB nằm đúng ở mức RAM tối thiểu, nhiều tính năng đẹp (Lumen phần cứng, Nanite) còn thử nghiệm/beta, và tôi không xác nhận được Movie Render Queue chạy command-line ổn trên macOS. Blender 5.2 LTS EEVEE (đã chạy headless được ở 2,2-2,7 s/khung) là đường nhanh nhất để ra look "game cinematic" cho một người, với giá là mất độ "thật" của UE (Lumen/Nanite/Niagara).

### Cited Findings
- Yarnhub tuyển animator Unreal Engine: tạo cinematic trong Sequencer, hoạt hình xe/máy bay/xe tăng/tàu; sản phẩm là phim ngắn về nhân vật lịch sử trong các sự kiện lớn. — [Hollylist job post](https://www.hollylist.com/job/3d-animator-unreal-engine-8myfCnDPS8kyebrR2)
- Yarnhub dùng Unreal Engine làm pipeline cinematic, từng dùng Blender ở các dự án trước; từ 3/2025 mở rộng sang game (Brass Rain, UE5) để dùng chung tài sản giữa phim và game. — [Gamespress](https://www.gamespress.com/Yarnhub-Animation-Studios-Expands-into-Gaming-with-Community-Powered-I), [PocketGamer.biz](https://www.pocketgamer.biz/yarnhub-animation-raises-21m-to-develop-wwii-title/) (tóm tắt tìm kiếm; thread Reddit r/YarnHub về "behind the scenes" bị chặn, không đọc được)
- Một video YouTube được báo là cho thấy Yarnhub dùng Character Creator + iClone cho nhân vật/chuyển động, đưa vào pipeline Unreal. — [YouTube SLBuZd79iCo](https://www.youtube.com/watch?v=SLBuZd79iCo) (tóm tắt tìm kiếm, chưa kiểm)
- Mỗi phim Yarnhub tốn khoảng 40.000 USD (một video YouTube phỏng vấn). — [YouTube Yp_18gaeaOM](https://www.youtube.com/watch?v=Yp_18gaeaOM) (tóm tắt tìm kiếm, nguồn thứ cấp)
- Yêu cầu macOS của UE (trang chính thức Epic): RAM khuyến nghị 32 GB trở lên, TỐI THIỂU 16 GB; chip khuyến nghị M3, tối thiểu M1/M2 tuỳ tính năng; UE 5.7 cần macOS Sonoma 14.0+, Xcode 15.2+. Lumen phần mềm chạy trên M1+; Lumen ray tracing phần cứng + MegaLights chỉ M2+ và ở mức thử nghiệm; Nanite + Virtual Shadow Maps M2+ ở mức beta. — [Epic: macOS requirements](https://dev.epicgames.com/documentation/unreal-engine/macos-development-requirements-for-unreal-engine?lang=en-US)
- Movie Render Queue qua dòng lệnh có 3 chế độ (một Level Sequence + config; cả queue asset; Python executor tuỳ biến). Mọi ví dụ trong tài liệu là `UnrealEditor-Cmd.exe ... -game -windowed -resx -resy ...` (kiểu Windows, cửa sổ thật); trang KHÔNG nói về headless/không GPU và không nêu hạn chế riêng cho macOS. Tham số cũ đã bị cắt gọn, mở rộng phải qua Python executor. — [Epic: MRQ command line](https://dev.epicgames.com/documentation/unreal-engine/using-command-line-rendering-with-move-render-queue-in-unreal-engine?lang=en-US)
- Độ ổn định UE trên Mac còn đáng ngại: báo cáo 29/6/2026 về UE 5.7.4 trên M1 Max 64 GB crash liên tục ngay cả cảnh đơn giản; UE 5.5 và 5.8.3 vẫn có thành phần Intel-only cần Rosetta (crashpad_handler, libimobiledevice). — [Reddit r/unrealengine](https://www.reddit.com/r/unrealengine/comments/1uiow6q/ue_574_on_mac_m1_max_64gb_constant_crashes_even/), [Epic forum: UE5.5 on macOS](https://forums.unrealengine.com/t/ue5-5-crashed-on-macos-27/2815346), [Epic forum listing](https://forums.unrealengine.com/c/general/issues-and-bug-reporting-unreal-engine/243?page=6) (đều qua tóm tắt tìm kiếm, tôi chưa đọc nguyên trang)
- Blender 5.2 LTS (14/7/2026, hỗ trợ tới 7/2028): EEVEE đã đại tu screen-space raytracing (tuỳ chọn Backface giảm lọt sáng), Fast GI nhanh và ít nhiễu hơn, cảnh nhiều instance nhanh gấp ~2, sửa DOF bokeh và motion blur, bỏ giới hạn 8 attribute mỗi vật liệu, thêm shadow pool 1,5/2 GB. Phần volumetric chỉ có một sửa lỗi biên dịch shader; ghi chú phát hành KHÔNG nêu gì về Metal/Apple Silicon. — [Blender 5.2 release notes](https://www.blender.org/download/releases/5-2/), [Phoronix](https://www.phoronix.com/news/Blender-5.2-Released) (Phoronix trả 403, chỉ có tóm tắt)
- Godot trên Mac: Movie Maker (`--write-movie`) không dùng được với `--headless` (renderer giả), phải chạy renderer thật. — [DEV.to](https://dev.to/nefayran/godot-movie-maker-and-screenshots-on-macos-without-headless-26pi), [Godot docs](https://docs.godotengine.org/en/latest/tutorials/animation/creating_movies.html) (từ ghi chú trước, không kiểm lại lần này)
- three.js headless: chạy được qua Chrome (đã dùng ở dự án), nhưng không có rig/IK/motion blur thật, theo ghi chú trước. — [html5-animation-video-renderer](https://github.com/andreybo/html5-animation-video-renderer)

### Inferences
- Yarnhub thật làm bằng UE5 + nhân vật Character Creator/iClone; cái "look" nhận diện của họ (mặt đơn giản, ánh sáng game, máy bay WWII, lửa, mây) đến từ thư viện tài sản + ánh sáng game engine, không phải từ chỗ Blender kém. Với một người, tài sản và kịch bản chiếm nhiều công hơn engine.
- UE5 trên Mac mini M4 16 GB: đúng mức tối thiểu RAM, tính năng "wow" (Nanite, hardware Lumen) vẫn beta/thử nghiệm, MRQ headless không xác nhận được, báo cáo crash còn có. Với agent lái bằng Python, rủi ro cao hơn lợi ích. Chỉ nên cân nhắc nếu sau này có máy Windows/NVIDIA hoặc thuê render.
- three.js/Godot loại cho mục tiêu này (thiếu motion blur/DOF/volumetric đẹp, Godot không headless trên Mac).
- Blender 5.2 LTS EEVEE là lựa chọn đầu tiên: LTS ổn định hai năm, đã có script headless chạy ở 2,2-2,7 s/khung, bpy điều khiển được toàn bộ. Cycles/Metal chỉ dùng cho khung hình tĩnh hoặc ảnh bìa (xem mục 4).

### Gaps
- Không đọc được thread Reddit r/YarnHub về quy trình thật; chưa xác nhận được Yarnhub dựng MỘT khung bằng cái gì ở bước ánh sáng/render (MRQ, Lumen, hay post-process riêng).
- Không tìm được nguồn nào xác nhận hoặc bác bỏ Movie Render Queue chạy command-line trên macOS Apple Silicon (UE 5.7/5.8). Cần thử trực tiếp nếu muốn chắc; chưa có nguồn nên không nên cam kết.
- Không có số đo EEVEE trên Mac mini M4 từ nguồn công khai (xem mục 4).
- Giấy phép Character Creator/iClone và chúng có chạy trên Mac không: không kiểm.

## 2. Look "game cinematic" trong Blender: ánh sáng, mây khối, lửa/khói, motion blur, DOF, chỉnh màu

### Takeaway
EEVEE render mây/khói khối nhanh hơn nhiều so với Cycles và đủ cho 1080x1920 nếu giữ độ phân giải volume vừa phải; lửa/khói rẻ nhất là flipbook CC0 (card billboard có alpha) hoặc VDB CC0 đã bake sẵn, KHÔNG tự mô phỏng Mantaflow trên 16 GB. Ánh sáng (một Sun + HDRI/gradient trời + vài đèn điểm màu nóng), DOF nông và motion blur vừa phải là phần tạo ra cảm giác "game cinematic".

### Cited Findings
- EEVEE render mây/khói khối nhanh và xem trước trực tiếp, nhanh hơn Cycles; có thể có nhấp nháy nhẹ ở volume thời gian thực. — [YouTube lPAYX8z9i8M](https://www.youtube.com/watch?v=lPAYX8z9i8M), [Blender Artists: flying through clouds](https://blenderartists.org/t/vegeta-flying-through-clouds-vfx-shot-video/1276134) (tóm tắt tìm kiếm)
- Volumetric tile size là cần gạt chất lượng/thời gian: giảm xuống 2 px thêm chi tiết mịn và bớt "khối" nhưng tăng mạnh thời gian render; 16 px cho mây vuông, chất lượng thấp. Tăng samples/steps làm mây và bóng mây mượt hơn, đổi lấy thời gian. — [Blender Artists: blocky clouds](https://blenderartists.org/t/blocky-clouds-using-evee-volume/1264139), [Blender SE: volumetrics tile size](https://blender.stackexchange.com/questions/203610/eevee-volumetrics-tile-size), [blender.community](https://blender.community/c/rightclickselect/myK9/) (tóm tắt tìm kiếm). Trang manual EEVEE Volumes 5.2 tôi tải bị cắt trước phần nội dung nên KHÔNG đọc được số khuyến nghị chính thức.
- Mantaflow bake trên CPU; trên máy 16 GB, bake smoke/fire domain ở resolution từ ~128 trở lên trong 250 khung có thể crash/hết RAM và có thể không resume được; resolution rất cao có thể lên hơn 60 GB RAM. — [Blender SE #214921](https://blender.stackexchange.com/questions/214921/mantaflow-bake-always-crashes-cannot-be-resumed), [Reddit r/blender](https://www.reddit.com/r/blender/comments/1e505pp/id_like_to_see_a_fluid_simsmokefire_simulation/), [80.lv](https://80.lv/articles/create-gpu-based-smoke-fire-simulations-directly-in-blender-with-this-extension) (tóm tắt tìm kiếm)
- CC0 flipbook lửa/khói: CGHEVEN (25 pack, 6x6 và 8x8, có alpha, "FREE CC0 no sign-up", gồm Flamethrower, Large Campfire, Ground Fire; không nêu pixel cụ thể) — [CGHEVEN](https://cgheven.com/blog/top-free-smoke-fire-vfx-assets-for-real-time-rendered-use). Unity Labs: chuỗi ảnh CC0 cho Explosion00-02, FireBall01-04, Flame02/03, CandleSmoke, WispySmoke, Cloud01-04, ở dạng flipbook, EXR HDR hoặc TGA — [Unity blog](https://unity.com/blog/engine-platform/free-vfx-image-sequences-flipbooks).
- VDB CC0 từ JangaFX (15 file, định dạng VDB): Fire Plume 5,5 GB/250 khung, Small Camp Fire 59 MB/200 khung, Ground Explosion 661 MB/200 khung, Aerial Explosion 6,6 GB/120 khung, Mid-Air Explosion 1,14 GB/126 khung, Gasoline Explosion 751 MB/131 khung, Building Implosion 994 MB/116 khung, Cloud Pack 104 MB/10 biến thể, khói ống khói 1,2 GB, v.v. Giấy phép "CC0 (Public Domain)". — [JangaFX free VDB](https://jangafx.com/software/embergen/download/free-vdb-animations)
- Blender Studio có bộ tạo lửa/khói/nổ miễn phí (CC BY 4.0, cần ghi nguồn). — [YouTube ytWw1LlgF7o](https://www.youtube.com/watch?v=ytWw1LlgF7o) (tóm tắt tìm kiếm)
- EmberGen: bản gốc Windows; native Apple Silicon theo trang JangaFX chỉ có từ Version 1.2 (14/10/2026), base M1/M2/M3 không hỗ trợ, tối thiểu M1/M2 Pro. Giá Indie theo nguồn thứ ba khoảng 300 USD năm đầu (+180 USD/năm bảo trì), chưa đối chiếu với trang giá chính thức. — [JangaFX pricing](https://jangafx.com/software/pricing), [JangaFX EmberGen download](https://jangafx.com/software/embergen/download), [rfp.wiki](https://www.rfp.wiki/design-multimedia/media-entertainment/3d-animation-vfx-software/embergen/blender) (tất cả qua tóm tắt tìm kiếm; hai trang JangaFX trả đúng cùng một đoạn chữ, có thể không độc lập)
- Blender 5.2 EEVEE có sẵn: sửa DOF bokeh, sửa motion blur, Fast GI nhanh hơn/ít nhiễu hơn, bỏ giới hạn 8 attribute vật liệu (tiện cho flipbook/shader nhiều thuộc tính); compositor tương tác chạy nhanh hơn, có tài sản chỉnh màu "filmic/watercolor/oil painting". — [Blender 5.2 release notes](https://www.blender.org/download/releases/5-2/)
- Blender Studio và các hướng dẫn đều nói: motion blur EEVEE chỉ có khi final render; đừng chồng DOF mạnh với motion blur mạnh. — ghi chú trước `blender-toon-pipeline.md` (nguồn gachoki, manual EEVEE 3.2 cũ); chưa đọc manual 5.2 về Motion Blur.

### Inferences
- Look Yarnhub (máy bay, lửa, mây) ở độ dài 45-60 giây dọc: dùng card billboard flipbook cho lửa/khói (shader Emission + Alpha, đổi khung bằng Mapping node hoặc Image Texture có "Image Sequence" frame offset), VDB CC0 cho 1-2 cú nổ lớn (import `.vdb` bằng Volume object, chỉ import đoạn khung cần, vì file nặng GB), và mây bằng volume cube + Noise Texture hoặc mây VDB (Cloud Pack 104 MB). Không mô phỏng Mantaflow trên máy này.
- VDB nhiều GB trên 16 GB RAM: chỉ nạp một phần khung và giảm kích thước (resample) trước; chưa có nguồn đo, cần thử một khung.
- Chọn Filmic/AgX và Look "Medium/High contrast" cho cảnh thật (khác ghi chú toon dùng Standard) cộng bloom/glare nhẹ ở compositor và LUT/curves cho tông cam-lam; đây là suy luận từ thực hành chung, chưa có nguồn riêng cho EEVEE 5.2.
- EmberGen không đáng mua: bản Mac mới ra (10/2026), yêu cầu Pro trở lên (máy là M4 thường), và bộ VDB/flipbook CC0 đã đủ cho 5-10 cảnh nổ/cháy.

### Gaps
- Không tìm được số thời gian render thật của volume EEVEE trên Apple Silicon.
- Không đọc được manual 5.2 phần Volumes (bị cắt) và Motion Blur/Bloom của EEVEE hiện hành; mọi số tile size/steps ở trên chỉ là ví dụ trong diễn đàn, không phải giá trị khuyến nghị.
- Chưa kiểm bản dựng cụ thể: Blender 5.2 import VDB nhiều GB trên 16 GB RAM, cũng như độ phân giải pixel thật của các flipbook CGHEVEN/Unity (trang không nêu).
- Chưa tìm được gói mô hình máy bay WWII CC0; không thuộc phạm vi truy vấn này (nên nhờ researcher khác).

## 3. Tự động hoá camera và dựng: sinh shot từ shot list bằng Python, cắt mỗi 3-4 giây, khung dọc

### Takeaway
Blender cho phép tạo mỗi shot là một camera và đổi camera theo khung bằng timeline marker gắn camera, tất cả qua bpy, nên shot list JSON thành cảnh được. Tôi không tìm được nguồn cụ thể xác nhận từng chi tiết API trong phiên bản 5.2 (trang API bị cắt), nên mục này nhiều suy luận và cần một lần chạy thử.

### Cited Findings
- Blender có đối tượng `TimelineMarker` trong `bpy.types` (để gắn camera vào marker và đổi camera theo khung); tôi tải trang API nhưng nội dung bị cắt trước phần thuộc tính nên KHÔNG xác nhận trích dẫn thuộc tính `camera`. — [Blender Python API: TimelineMarker](https://docs.blender.org/api/current/bpy.types.TimelineMarker.html)
- Phương pháp camera điện ảnh trong Blender (Track To, camera trên đường cong với Follow Path, handle Auto Clamped, whip pan bằng xoay nhanh) đã có trong ghi chú trước: [gachoki](https://gachoki.com/blender-camera-techniques/), [cgiacademyhub](https://cgiacademyhub.com/blog/animacion-camara-cinematografica).
- Blender 5.0+ bỏ `action.fcurves`; nên dùng `keyframe_insert()`. — [blender-animation skill (qua ghi chú trước)](https://www.skills.sh/el4cteo/blender-skills/blender-animation)
- Blender 5.2: thêm lựa chọn tắt lưu output, ghi EXR half nhanh hơn, compositor chạy lười/ít lần hơn (ích khi render nhiều shot). — [Blender 5.2 release notes](https://www.blender.org/download/releases/5-2/)

### Inferences
- Cấu trúc đề xuất: `shots.json` (id, dài giây, camera kiểu `push_in|orbit|whip_pan|static|crane`, vị trí/độ lens, mục tiêu, hành động nhân vật, hiệu ứng) -> script `build_shots.py` tạo mỗi shot một camera + empty mục tiêu + keyframe; gắn marker theo khung bắt đầu mỗi shot và đặt `marker.camera` (ý tưởng này đến từ API TimelineMarker, chưa kiểm thuộc tính cụ thể ở 5.2) để một lần render ra cả 60 giây có cắt cảnh; hoặc (an toàn hơn cho RAM 16 GB) render từng shot một file riêng, rồi nối bằng ffmpeg. Phương án thứ hai cũng cho phép render lại chỉ shot hỏng.
- Shot 3-4 s ở 24 fps = 72-96 khung mỗi shot, 60 s = 15-20 shot. Loại shot lặp lại (cận mặt, máy bay chéo, cabin) làm template camera, cùng chỉ cần thay tham số.
- Khung dọc 1080x1920: đặt `render.resolution_x/y` rồi chỉnh `sensor_fit = 'VERTICAL'` cho lens theo chiều dọc, để tiêu cự trông đúng khi quen với 16:9; giữ chủ thể ở dải giữa, chừa đáy ~15% cho phụ đề (khớp quy tắc dự án ở các video khác). Đây là suy luận, chưa có nguồn riêng.
- Đã có sẵn tooling bpy headless: `renezander030/blender-cli`, `hotspoons/blender-agent`, `ahujasid/blender-mcp` (live, không headless) trong ghi chú trước; không cần thêm.

### Gaps
- Không xác nhận API `TimelineMarker.camera` trong 5.2 (trang bị cắt). Cần chạy `python -c` kiểm trước khi dựa vào.
- Không tìm được nguồn về ví dụ "shot list -> Blender" cụ thể cho Python; phần thiết kế là suy luận.
- Không nghiên cứu: nối audio/phụ đề/nhạc (thuộc phần khác).

## 4. Ngân sách render cho clip 60 giây (1.440-1.800 khung) trên M4 và mẹo giảm

### Takeaway
Với số người dùng tự đo (2,2-2,7 s/khung), cảnh toon nhẹ cho 1.440-1.800 khung mất khoảng 53-81 phút. Cảnh "game cinematic" có volume, DOF, motion blur, bloom nhiều khả năng chậm gấp 2-4 lần (suy luận), tức khoảng 2-5 giờ cho 60 giây, vẫn làm được qua đêm; SheepIt miễn phí đã bật lại GPU Apple nhưng đang ở chế độ thử, không nên làm phụ thuộc.

### Cited Findings
- Số đo công khai EEVEE trên Mac mini M4 1080p: KHÔNG tìm được (cả Reddit lẫn YouTube chỉ nói chung chung). Số công khai tìm được chỉ về Cycles: RTX 4090 ~10 s/khung nặng so với hơn 1 phút trên M4 Max 40 nhân. — [Reddit r/blender: Mac mini M4](https://www.reddit.com/r/blender/comments/1hqc6i7/mac_mini_m4_and_blender_performance/), [YouTube K0ZtAtsz-QU](https://www.youtube.com/watch?v=K0ZtAtsz-QU), [BlenderNation: M4 chips](https://www.blendernation.com/2024/11/13/how-good-are-the-apple-m4-chips-when-rendering-in-blender/) (đều qua tóm tắt tìm kiếm)
- Ghi chú trước đã tìm thấy một bảng thứ ba báo ~12 s cho cảnh "Fox Splash" EEVEE trên MacBook Air M4 (không rõ độ phân giải, có khả năng cảnh nặng). — [macbookneoguide](https://macbookneoguide.com/guides/macbook-neo-blender-3d/)
- Blender 5.2: cảnh nhiều instance nhanh gấp ~2; Fast GI nhanh/ít nhiễu hơn; Cycles có Texture Cache giảm bộ nhớ khi nhiều texture (tốn thêm đĩa). — [Blender 5.2 release notes](https://www.blender.org/download/releases/5-2/)
- Tile size volume và số samples/steps là hai núm chính ảnh hưởng thời gian của mây EEVEE. — [Blender Artists](https://blenderartists.org/t/blocky-clouds-using-evee-volume/1264139), [Blender SE](https://blender.stackexchange.com/questions/203610/eevee-volumetrics-tile-size)
- SheepIt (farm miễn phí, đổi điểm): "AMD and Apple GPU rendering are officially back on SheepIt", vì Blender mới cho kết quả nhất quán giữa NVIDIA/AMD/Apple; nhưng đây là thử nghiệm và có thể tắt lại "by the end of the year"; client mới cần máy chạy được Blender 5.1; Blender 5.0 bỏ Intel Mac. — [SheepIt news 1786381217](https://www.sheepit-renderfarm.com/news/1786381217), [SheepIt news 1773774867](https://www.sheepit-renderfarm.com/news/1773774867), [SheepIt news 1763541323](https://www.sheepit-renderfarm.com/news/1763541323)
- SheepIt hỗ trợ cả Cycles và EEVEE (so sánh của bên thứ ba, không đề cập Blender 5/Apple). — [render.st](https://render.st/renderstreet-vs-sheepit/)
- EEVEE nền (`-b`) trên Mac: từng có treo/tăng RAM ở Blender 4.2.0 (đã sửa ở 4.3 theo tóm tắt), chưa có báo cáo cho 5.2 — [Blender #125333](https://projects.blender.org/blender/blender/issues/125333) (ghi chú trước).

### Inferences
- Phép tính từ số tự đo: 1.440 khung x 2,2-2,7 s = 53-65 phút; 1.800 khung = 66-81 phút (nền nhẹ). Nếu cảnh có volume + DOF + motion blur nhân 2-4 lần: khoảng 1,8-4,3 giờ (1.440 khung) và 2,2-5,4 giờ (1.800 khung). Hệ số 2-4 là SUY LUẬN, phải đo bằng một khung thử cho mỗi loại shot trước.
- Chạy 24 fps thay vì 30 fps giảm 20% số khung; Shorts chấp nhận 24-30. Vì shot cắt mỗi 3-4 s, có thể giảm samples hơn nữa (8-16 với denoise) cho shot chuyển động nhanh vì motion blur che nhiễu.
- Mẹo giảm thời gian (thực hành chung, không phải kết luận từ nguồn ở đây): (1) giảm samples + bật denoise; (2) tắt GI/SSR ở shot không cần, giữ Fast GI; (3) tile size volume lớn hơn (8 px) cho mây xa, nhỏ hơn cho mây cận; (4) render một lần mỗi shot, cache shot chưa đổi (dựng theo shot); (5) giảm độ phân giải xuống 720x1280 để xem thử, 1080x1920 cho bản cuối; (6) dùng card billboard thay volume cho khói xa; (7) chỉ render khung chính cần motion blur.
- Quy tắc dự án "một lượt render một lúc" áp dụng (3 Chrome render song song đã làm sập máy 16 GB, theo ghi nhớ); Blender cũng chia RAM với volume/VDB.
- SheepIt nên dùng như phương án dự phòng cho shot nặng, không phải lõi pipeline: thử nghiệm Apple GPU "có thể tắt cuối năm", phải nộp file cảnh (không hợp với tài sản có giấy phép riêng), và EEVEE trên farm chưa xác nhận cho Blender 5.2 + Apple.

### Gaps
- Không có số đo EEVEE nào đáng tin cho M4 base trong nguồn công khai; mọi thời gian của cảnh "game" phải đo thật (khung 1, khung giữa shot, và 60-100 khung liên tiếp theo dõi RAM).
- Không kiểm SheepIt xử lý EEVEE trên Blender 5.2 với Apple GPU; tài liệu client/yêu cầu EEVEE không đọc được.
- Không xác nhận chi tiết mức dùng RAM của volume/VDB EEVEE trên 16 GB.

---

## Khuyến nghị tóm tắt (cho người viết báo cáo)

1. Engine: Blender 5.2 LTS EEVEE, dựng bằng bpy headless (đã có sẵn). UE5 là cái Yarnhub dùng, nhưng trên Mac mini M4 16 GB: tối thiểu RAM, tính năng chính beta/thử nghiệm, MRQ dòng lệnh không xác nhận được cho macOS, có báo cáo crash. three.js/Godot loại.
2. VFX: CC0 flipbook (CGHEVEN, Unity Labs) + VDB CC0 JangaFX cho cú nổ/cháy lớn; không Mantaflow, không mua EmberGen.
3. Dựng shot: shot list JSON -> mỗi shot một camera, render từng shot ra thư mục riêng (PNG sequence), ffmpeg nối; 15-20 shot cho 60 s.
4. Thời gian: đo thật bằng khung thử; ước tính (suy luận) 1-1,5 giờ nền nhẹ, 2-5 giờ cảnh cinematic cho 60 s; SheepIt chỉ dự phòng.
5. Việc phải kiểm trước khi cam kết: một khung EEVEE có volume + DOF + motion blur ở 1080x1920 (thời gian + RAM); import VDB trên 16 GB; API TimelineMarker.camera; manual 5.2 phần Volumes và Motion Blur; thread Reddit r/YarnHub (cần đọc bằng trình duyệt).
