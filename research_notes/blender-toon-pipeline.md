# Blender toon/phẳng + các hướng 3D không AI: pipeline cho agent (nghiên cứu 2026-11-01)

Phạm vi: chỉ đọc web, không cài gì. Mục nào là suy luận của người nghiên cứu (không có nguồn) thì ghi "(suy luận)". Mục nào chưa kiểm chứng thì ghi "(chưa kiểm)". Số đo render trên M4 KHÔNG tìm được nguồn tin cậy: phải đo thật bằng một khung thử.

## 0. Tóm tắt một đoạn

Blender 5.2 LTS + EEVEE + mô hình CC0 (Quaternius/Kenney) + khuôn mặt 2D vẽ bằng code, dựng hoàn toàn bằng script bpy, là hướng đáng thử nhất. Nó cho ánh sáng, bóng, DOF, motion blur, rig/IK thật, thứ three.js tự dựng khó bằng. Điểm rủi ro lớn nhất là EEVEE chạy nền (`blender -b`) trên Mac: có lỗi treo ở 4.2 đã sửa từ 4.3 theo tracker, nhưng chưa có số đo cho M4 trên 5.2; phải chạy thử một khung và một đoạn 60 khung trước khi cam kết. "Giống 2D vector" đạt được ở mức "toon phẳng đẹp", không phải vector thật; nên dùng flat 2-3 mức bóng, tắt/giảm GI, view transform Standard.

---

## 1. Đổ bóng NPR/toon trong EEVEE

**Công thức nền** (nhiều nguồn trùng nhau):
- Diffuse BSDF -> Shader to RGB -> Color Ramp (interpolation = Constant) -> Material Output. Hai stop = hai tông; ba stop = có tông giữa. Mỗi stop là một dải cứng. Nguồn: [salivity.github.io](https://salivity.github.io/blender/article/custom-toon-shader-in-blender-eevee-using-shader-to-rgb), [artisticrender](https://artisticrender.com/cel-shading-in-blender/), [Blender manual Shader to RGB](https://docs.blender.org/manual/en/latest/render/shader_nodes/color/shader_to_rgb.html).
- Màu từng dải: nhân (Multiply) kết quả ramp lên màu nền; Map Range giữa Shader to RGB và Color Ramp để chỉnh chỗ cắt bóng. Nguồn như trên.
- Số mức: 2 mức (sáng/tối) cho kiểu tối giản phẳng, 3 mức nếu cần tông giữa. Đây là thực hành phổ biến trong các hướng dẫn trên, không có "quy tắc" chính thức.
- Rim light: Fresnel (hoặc Layer Weight) -> Color Ramp -> cộng/nhân vào kết quả chính. Nguồn: tóm tắt từ [strayspark](https://www.strayspark.studio/blog/how-to-get-anime-toon-look-blender) và các hướng dẫn trên.
- Specular toon: BSDF Glossy -> Shader to RGB -> Color Ramp thứ hai, cộng bằng Mix Add (cùng nguồn salivity).
- Chỉ chạy ở EEVEE, không chạy ở Cycles (Cycles dùng Toon BSDF). Một hướng dẫn nói chạy ở "EEVEE Next, Blender 4.2+".
- **Giới hạn do manual nêu (qua tóm tắt tìm kiếm, tôi chưa đọc được trang gốc vì bị cắt):** Shader to RGB phá PBR; kết quả khó đoán với AO, contact shadows, soft shadows, SSR/SSS; render pass cho kết quả lạ. Nên chốt lại bằng cách mở manual 5.2 tại mục đó.
- **Color management:** đặt View Transform = **Standard** (không AgX/Filmic) để màu rực và phẳng, đúng với hex; AgX/Filmic làm bạc màu. Nguồn: [strayspark](https://www.strayspark.studio/blog/how-to-get-anime-toon-look-blender), [Hi-Voltage](https://blog.aunyks.com/2020/12/toon-shading-in-blender). Với màu phẳng thì Look = None.

**Đường viền: 3 cách (so sánh theo diễn đàn Blender Artists, không phải benchmark):**

| Cách | Ưu | Nhược | Nguồn |
|---|---|---|---|
| Inverted hull (Solidify, flip normals, vật liệu đen) | Rẻ, nhanh, ổn định theo khung, không nhấp nháy | Nét đều, khó chỉnh; nhân đôi mesh | [Blender Artists](https://blenderartists.org/t/grease-pencil-v-freestyle/1568908), [thảo luận outline](https://bazaar.blendernation.com/listing/10-outline-techniques-i-wish-i-knew-sooner/) |
| Grease Pencil Line Art modifier | Nhanh hơn Freestyle khoảng 10 lần (một người dùng báo), linh hoạt | Nét mảnh có thể rung/nhấp nháy khi camera di chuyển, đôi khi lỗi cập nhật | [Blender Artists](https://blenderartists.org/t/grease-pencil-v-freestyle/1568908), [Line Art tutorial](https://github.com/TehMerow/Tutorials/wiki/Line-Art-with-Blender) |
| Freestyle | Nét sạch, ổn định, nhiều tuỳ biến | Chậm, tốn RAM; có người nói không còn được bảo trì | [Is Freestyle still useful?](https://blenderartists.org/t/is-freestyle-still-useful/1362510) |

Khuyến nghị cho agent (suy luận): reel kiểu vector tối giản thường **không có viền** hoặc chỉ viền mảnh trên vài vật. Bắt đầu KHÔNG viền; nếu cần, inverted hull cho mặt/tay (có thể tô trọng số độ dày theo vertex group).

**Bóng đổ:** shadow cứng (light kiểu Sun, bật Soft Shadows tắt/radius = 0) hay mềm tuỳ ý; vì Shader to RGB kém tương thích soft shadow nên chọn bóng cứng 1 mức cho nhất quán (suy luận). Cách "không bóng đổ lên vật" (flat) = dùng Emission hoàn toàn: phẳng tuyệt đối nhưng có thể trông như phát sáng; kết hợp View Transform Standard để màu khớp hex. Nguồn: [Blender Artists: flat shading](https://blenderartists.org/t/how-to-make-flat-shading-in-blender-basicaly-like-a-2d-animation/1486900), [katsbits shadeless](https://www.katsbits.com/codex/shadeless-materials/).

**Có ra giống 2D vector không?** Một chủ đề Blender Artists nói không có một shader nào cho 2D thật; gợi ý bake rồi ép phẳng theo trục camera, hoặc dùng Goo Engine (fork). Add-on tham khảo (không cài): [NPR EEVEE (Gumroad, miễn phí)](https://knty.gumroad.com/l/npr-eevee), [ParaNormal Toon Shader](https://superhivemarket.com/products/paranormal-toon-shader/docs). Dự án cụ thể giống 2D nhất mà tôi xác nhận được: **Wing It! của Blender Studio**, mục tiêu "khám phá NPR, đồ hoạ cách điệu, đẩy 2D/3D animation", dựng trong EEVEE, có bài "Cartoony Posing" mô tả cảm giác 2D cổ điển ([trang dự án](https://studio.blender.org/projects/wing-it/), [premiere](https://studio.blender.org/blog/wing-it-premiere/)). Sprite Fright có shader tóc dị hướng giả trong EEVEE ([Blender Studio](https://studio.blender.org/projects/sprite-fright/rendering/?asset=4560)). Một số bài ở Blender Studio có thể cần đăng ký (chưa kiểm). Phim làm bằng Blender nổi tiếng: [danh sách](https://learn-blender.org/films), trong đó có Flow (không xác nhận kỹ thuật shader).

---

## 2. Nhân vật

**Nguồn mô hình đã rig, giấy phép:**
- **Quaternius Universal Base Characters**: CC0, dùng cá nhân/giáo dục/thương mại; 6 mô hình cơ sở (siêu anh hùng, thường, teen; nam/nữ), rig humanoid, 20 kiểu tóc, ~13k tam giác, tương thích Universal Animation Library; bản Source có `.blend` rig sẵn và shader chỉnh màu mắt/da. Trang không nói gì về shape keys/outfit. [Trang gói](https://quaternius.com/packs/universalbasecharacters.html), [itch](https://quaternius.itch.io/universal-base-characters). Lưu ý: một phân tích giấy phép ([cinevva](https://app.cinevva.com/guides/free-rigged-3d-character-models)) báo có "Quaternius Asset License" mới (28/8/2026) hạn chế phân phối lại tài sản đứng riêng; tôi chưa đọc văn bản gốc, nên kiểm lại trang gói lúc tải. Dùng trong video công khai không phải là phân phối lại mô hình, nhưng KHÔNG commit file mô hình vào repo công khai `auto-video` (repo đang public).
- **Kenney Animated Characters**: CC0-1.0, không cần ghi nguồn ([cinevva](https://app.cinevva.com/guides/free-rigged-3d-character-models)). Kenney Car Kit: CC0, 45+ xe, 8 mẫu bánh riêng ([OpenGameArt](https://opengameart.org/content/car-kit)). Quaternius Cars Bundle: 8 xe CC0 ([Poly Pizza](https://poly.pizza/bundle/Cars-Bundle-FE5IWe6OMk)).
- **Mixamo**: Adobe FAQ cho dùng nhân vật và animation miễn phí bản quyền cho dự án cá nhân/thương mại/phi lợi nhuận, cần Adobe ID; không dùng để huấn luyện ML; một nguồn thứ ba nói không được bán/phân phối riêng lẻ. Chỉ cho dáng người hai chân. [Mixamo FAQ](https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html), [license guide thứ ba](https://www.licenseorg.com/guide/3d-assets/mixamo). Nhập vào Blender: FBX; Blender 5.0 đặt importer C++ làm mặc định, bản Python cũ đổi tên "Legacy"; retarget cần Rokoko/Auto-Rig Pro hoặc Mixaify cho Rigify ([cinevva: Mixamo to Blender 2026](https://app.cinevva.com/guides/mixamo-to-blender-2026)). Phải đăng nhập Adobe nên agent không tự tải được (suy luận); người dùng tải tay rồi đặt vào thư mục.
- **VRoid Studio** (anime, miễn phí): theo hướng dẫn của VRoid, cá nhân hay công ty đều được dùng thương mại mô hình xuất ra, kể cả sửa ở phần mềm khác; cấm làm ứng dụng sinh mô hình từ mesh VRoid; mô hình mẫu có điều kiện riêng. Nhập vào Blender cần add-on "VRM Add-on for Blender" ([VRoid guidelines](https://vroid.com/en/studio/guidelines), [add-on](https://vrm-addon-for-blender.info)). VRoid là app GUI nên không tự động hoá được tạo nhân vật; chỉ dùng để người dùng làm MỘT nhân vật rồi xuất VRM (suy luận). Nhân vật của kênh (Jolie) là chibi gốc của người dùng, hợp hơn mô hình VRoid mẫu.
- **Ready Player Me**: đã đóng ngày 31/01/2026 sau khi Netflix mua ([Genies](https://genies.com/blog/ready-player-me-discontinued-alternatives), [Avatar SDK](https://avatarsdk.com/blog/2026/07/07/ready-player-me-migration-guide/)). Loại.
- **MetaHuman (UE)**: bài 2026 nói đã có trên macOS từ UE 5.7 (một nguồn phụ, chưa kiểm); phong cách người thật, không hợp reel phẳng. Loại.
- **Poly Pizza / Sketchfab**: Poly Pizza chủ yếu CC-BY, có tập CC0; Quaternius/Kenney trên đó là CC0. Phải đọc giấy phép TỪNG mô hình ([Poly Pizza](https://poly.pizza/bundles), [cinevva](https://app.cinevva.com/guides/free-3d-model-sites)). Sketchfab lọc CC0 được nhưng chất lượng thay đổi (chưa kiểm).

**Chỉnh tóc/kính/áo:** đổi màu vật liệu bằng script (Principled/toon node inputs); tóc Quaternius là mesh riêng nên ẩn/hiện bằng `hide_render`; kính và áo phải tự làm (blockout nhanh trong bpy bằng primitive, hoặc kính là hai torus + tay vịn) (suy luận).

**Mặt kiểu 2D trên đầu 3D (mặt tròn, mảng màu đặc):** có ba cách, theo [mvartz](https://mvartz.com/create-an-easy-2d-face-rig-for-characters-in-blender/) và [CoderNunk](https://codernunk.com/tutorials/complete-3d-character-guide/):
1. **Mesh phẳng riêng cho mắt/miệng**, mỗi hình một mesh, hiện/ẩn bằng driver từ một custom property (biểu thức 1 nếu property == số hình). Mesh chỉ là đa giác tô màu phẳng => rất hợp ngôn ngữ vector, không cần texture. Khuyến nghị cho agent vì bpy tạo mesh từ danh sách điểm dễ và xác định.
2. **Sprite sheet trên một mặt phẳng/UV**, đổi khung bằng Mapping node (location) lái bằng driver hoặc keyframe `constant` (chưa tìm nguồn trực tiếp cho cách này; tôi suy luận từ cách làm của mvartz và các rig bán sẵn như [Flexible Cartoon 2D Face Rig](https://superhivemarket.com/products/flexible-cartoon-anime-2d-face-rig-on-a-3d-head-blender-4), trả phí, không dùng).
3. **Chiếu texture mặt phẳng bằng front-projection UV** ([itch devlog](https://itch.io/devlog/1106516/how-to-project-a-flat-face-texture-onto-a-3d-head-mesh-in-blender.amp)).
Chớp mắt/liếc/nhếch miệng = đổi hình bằng keyframe với interpolation CONSTANT trên property. Shape keys dùng cho biến dạng liên tục (má phồng, miệng cười). Ghi chú: mvartz cảnh báo phương án UV/texture hoạt hình có nhược điểm về phản hồi viewport và tốc độ; không quan trọng với render nền.

---

## 3. Vì sao chuyển động trông mượt và đẹp (với bpy)

Nguyên tắc (anticipation, ease in/out, overlap, follow-through, secondary motion) là kiến thức hoạt hình chung; Blender Studio có bài về tạo cảm giác 2D cổ điển ([Wing It! Cartoony Posing](https://studio.blender.org/projects/wing-it/)). Hiện thực bằng bpy:
- **Ease/overshoot:** `Keyframe.interpolation` nhận CONSTANT, LINEAR, BEZIER, BACK...; `back` chỉnh độ overshoot; `easing` AUTO/EASE_IN/EASE_OUT/EASE_IN_OUT; `amplitude` cho ELASTIC ([bpy.types.Keyframe](https://docs.blender.org/api/master/bpy.types.Keyframe.html)). Quy trình blocking CONSTANT -> breakdown -> BEZIER auto-clamped (tránh overshoot ngoài ý muốn) ([blender-animation skill](https://www.skills.sh/el4cteo/blender-skills/blender-animation)).
- **Animate on 2s vs 1s:** có hai cách: Stepped modifier trên F-curve (frame_step 2; ít kiểm soát vì Blender tự chọn khung giữ) hoặc đặt khoá cách khung rồi interpolation constant ([Blender Artists](https://blenderartists.org/t/i-want-to-truly-animate-on-2s-anyone-know-how/1287638)). Gợi ý (suy luận): với kiểu "vector mượt" của reel, giữ on 1s cho camera và xe, chỉ dùng on 2s cho mặt/tóc nếu muốn nét hoạt hình tay.
- **Blender 5.x đổi API:** `action.fcurves` không còn; F-curve nằm trong slots/channelbags. `keyframe_insert()` vẫn là đường đơn giản nhất ([nguồn trên](https://www.skills.sh/el4cteo/blender-skills/blender-animation)). Agent nên chỉ dùng `keyframe_insert` rồi chỉnh qua API mới sau khi kiểm thật.
- **Constraint:** Child Of / Copy Location cho tay bám vô lăng, IK cho chân trên bàn đạp, Track To cho camera (có trong [gachoki](https://gachoki.com/blender-camera-techniques/)); Noise F-modifier cho rung xe/camera (từ kiến thức Blender, `fcurve.modifiers.new('NOISE')`; chưa tìm nguồn riêng).
- **NLA:** dùng cho animation thư viện tái sử dụng (Universal Animation Library) lên rig Quaternius; chưa kiểm cụ thể.

---

## 4. Camera điện ảnh

- DOF: bật trên camera data, hạ f-stop để mờ nền, focus object = xe hoặc mặt; đừng chồng DOF mạnh với motion blur mạnh ([gachoki](https://gachoki.com/blender-camera-techniques/)).
- Motion blur EEVEE: chỉ có khi final render; Shutter (khung) quyết định mức mờ; có vector blur hậu kỳ + accumulation ([manual EEVEE 3.2, cũ](https://docs.blender.org/manual/en/3.2/render/eevee/render_settings/motion_blur.html); EEVEE Next đổi cài đặt, phải đọc manual 5.2 trước khi đặt).
- Rig: Track To (-Z, Up Y) trỏ vào Empty; dolly/crane/tracking bằng camera trên Bezier curve + Follow Path; Auto Clamped handles làm êm ([cgiacademyhub](https://cgiacademyhub.com/blog/animacion-camara-cinematografica), [filmora](https://filmora.wondershare.com/video-editor-review/blender-camera-movement.html)).
- Whip pan = xoay camera cực nhanh (vài khung) với motion blur lớn; làm bằng keyframe BEZIER ease-in-out gấp (suy luận).
- **Top-down có vệt đèn:** motion blur shutter chỉ đủ cho quãng ngắn; vệt dài dùng spline phát sáng (emission) bám đường hoặc compositor trộn nhiều khung ([Creative Shrimp](https://www.creativeshrimp.com/how-to-create-light-trails-in-blender-traffic.html), [Blender Artists](https://blenderartists.org/t/light-trails/669594), [Gleb Alexandrov](https://download.blender.org/archive/gallery/gleb-alexandrov/light-trails/)). Với kiểu phẳng: vệt = hai dải mesh emission mảnh, đuôi vuốt (scale theo tốc độ), thêm Glare/Bloom ở compositor nếu muốn (EEVEE Next đổi cách làm bloom; xem manual).
- Màu: Standard cho màu phẳng, đã nêu ở mục 1.

---

## 5. Hiệu năng và chạy nền trên Mac mini M4 16 GB

- Từ Blender 5.0, chỉ hỗ trợ Apple Silicon (4.5 LTS là bản cuối cho Intel) ([blender.org 5.1](https://www.blender.org/releases/5-1/), tóm tắt tìm kiếm).
- EEVEE dùng Metal từ 3.5; `blender -b` chạy được trên Mac; có lỗi lệnh dòng lệnh treo, bộ nhớ tăng liên tục ở 4.2.0 trên M1/M2 ([#125333](https://projects.blender.org/blender/blender/issues/125333)); bản sửa "Trigger render step between rendering of samples" (#126781) nằm trong 4.3 và 4.2.4 theo tóm tắt tìm kiếm (tôi không đọc được trang tracker, bị 403, nên chưa kiểm trực tiếp). Báo cáo khác: EEVEE Next nặng hơn EEVEE cũ, có lúc làm macOS đơ khi render ([#127033](https://projects.blender.org/blender/blender/issues/127033)). Cho 5.2: **chưa tìm được báo cáo** (cần thử).
- Cờ hữu ích: `--gpu-backend metal`, `--debug-gpu` khi lỗi; với Cycles, `-- --cycles-device METAL` vì đặt qua script có lúc rơi về CPU ([#114326](https://projects.blender.org/blender/blender/issues/114326), [manual dòng lệnh 5.0](https://docs.blender.org/manual/es/5.0/advanced/command_line/arguments.html)).
- **Thời gian mỗi khung: không có số M4 đáng tin.** Một bảng thứ ba báo ~12 giây cho cảnh "Fox Splash" EEVEE trên MacBook Air M4 (không rõ độ phân giải, nhiều khả năng cảnh nặng) ([macbookneoguide](https://macbookneoguide.com/guides/macbook-neo-blender-3d/)). Cảnh toon phẳng ít đối tượng, 64 samples hoặc ít hơn, 1080p: tôi ước 1-4 s/khung (suy luận, KHÔNG nguồn). 12 s x 30 fps = 360 khung => khoảng 6-25 phút. Quy tắc dự án "mỗi lần một lượt render" áp dụng (bộ nhớ chung 16 GB).
- Cycles thay thế: chậm hơn nhiều với EEVEE cho cảnh phẳng và không có Shader to RGB; chỉ dùng nếu EEVEE nền không ổn, với Toon BSDF.
- Khuyến nghị: kiểm tra ngay `blender -b --python-expr "..." -f 1` trên cảnh thử, ghi thời gian khung 1, khung 50, và theo dõi RAM qua 100 khung.

## 6. Cài đặt

- `brew install --cask blender` có; cask hiện ở **5.2.3** (Apple Silicon), PR bump ngày 22/10/2026 ([formulae.brew.sh](https://formulae.brew.sh/cask/blender), [PR #296229](https://github.com/Homebrew/homebrew-cask/pull/296229)). Có cask `blender@lts` riêng (số phiên bản trong kết quả không nhất quán, kiểm lại).
- Từng có lỗi tải HTTP 403 từ download.blender.org ([issue #275321](https://github.com/Homebrew/homebrew-cask/issues/275321)), có thể đã hết (chưa kiểm).
- Dung lượng tải: macOS arm64 khoảng 320-330 MB (5.1: 320 MB; 5.2 ~330 MB theo trang thứ ba [ArchiVinci](https://www.archivinci.com/blogs/blender-system-requirements)); cài xong lớn hơn (chưa có số).
- Blender 5.2 LTS phát hành 14/07/2026; 5.3 beta, dự kiến tháng 11/2026 ([blender.org releases](https://www.blender.org/releases/)). Dùng 5.2 LTS (ổn định) thay vì 5.3.
- Sau khi người dùng đồng ý, thêm vào `~/Brewfile` (máy dùng Brewfile theo CLAUDE.md toàn cục).

---

## 7. So sánh mở rộng: các cách dựng 3D không dùng ảnh AI

| Hướng | Chất lượng hình đạt được | Mượt | Tự động hoá headless trên M4 16 GB | Học/dựng | Giấy phép tài sản |
|---|---|---|---|---|---|
| **Blender EEVEE (bpy)** | Cao: ánh sáng, DOF, motion blur, IK, rig sẵn; toon/phẳng làm được (Wing It!) | Rất tốt (F-curve, constraint, motion blur) | Có, `blender -b -P`; rủi ro EEVEE nền trên Mac (xem mục 5); có công cụ bpy headless cho agent: [renezander030/blender-cli](https://github.com/renezander030/blender-cli), [hotspoons/blender-agent](https://github.com/hotspoons/blender-agent), [blender-llm-animator](https://github.com/applejuice093/blender-llm-animator), [ahujasid/blender-mcp ~29k sao](https://blendermcp.org/) (live, không headless; không cần cho dự án này) | Trung bình-cao; agent phải viết bpy chính xác, API 5.x mới đổi | CC0/Mixamo/VRoid như mục 2 |
| **three.js (hiện có)** | Trung bình-cao nếu đầu tư: toon (`MeshToonMaterial`), `OutlineEffect` (WebGLRenderer) / `ToonOutlinePassNode` (WebGPU), post-processing Sobel ([three.js toon example](https://threejs.org/examples/webgpu_materials_toon.html), [OutlineEffect](https://threejs.org/docs/pages/OutlineEffect.html), [Codrops Sketchy Pencil](https://tympanus.net/codrops/2022/11/29/sketchy-pencil-effect-with-three-js-post-processing/)) | Tốt nếu tự lái bằng số khung (tất định) | Có: headless Chrome/Puppeteer, `seekToFrame(n)` + chụp từng khung + ffmpeg ([html5-animation-video-renderer](https://github.com/andreybo/html5-animation-video-renderer)); dự án đã có Remotion/Chrome. WebGL headless trên Mac chạy được qua Chrome thật (đã dùng cho p5) | Thấp (đã có nền) | CC0 glTF; không có rig/IK sẵn; không motion blur thật (phải tự accumulate) |
| **Godot 4** | Trung bình; toon shader tự viết | Tốt (Movie Maker `--write-movie`) | **Không dùng `--headless` được trên Mac** (renderer giả); phải chạy renderer thật, cửa sổ ngoài màn hình ([DEV: Godot Movie Maker trên macOS](https://dev.to/nefayran/godot-movie-maker-and-screenshots-on-macos-without-headless-26pi), [docs Creating movies](https://docs.godotengine.org/en/latest/tutorials/animation/creating_movies.html)); app nhảy lên mặt trước khi chạy | Trung bình | Quaternius có bản Godot trong gói Source |
| **Unreal Engine 5** | Rất cao, nhưng nặng | Rất tốt | Kém: Movie Render Queue headless trên macOS không xác nhận được; hỗ trợ Mac của UE còn nhiều hạn chế ([UE 5.2 Apple Silicon](https://www.unrealengine.com/en-US/tech-blog/unreal-engine-5-2-brings-native-support-for-apple-silicon-and-other-developments-for-macos)); cel-shading phải post-process material | Rất cao; 16 GB là thiếu cho UE | MetaHuman: giấy phép chưa kiểm |
| **Unity URP toon** | Cao | Tốt | Không tìm được nguồn về render headless Mac (chưa kiểm) | Cao | Tuỳ asset |
| **Grease Pencil (2D trong 3D)** | Rất hợp phong cách vẽ tay; có thể dùng cho mặt; GPv3 đã vào EEVEE ([issue #118216](https://projects.blender.org/blender/blender/issues/118216), [Fighting (with) Grease Pencil](https://studio.blender.org/blog/fighting-grease-pencil/)) | Tốt | Chạy trong cùng pipeline bpy; vẽ nét bằng script khó hơn mesh phẳng | Cao nếu vẽ tay, vì agent không "vẽ" tự nhiên | Của người dùng |
| **Spline / Live2D / Spine cho mặt** | Mặt 2D rất đẹp | Tốt | Là app GUI/runtime riêng; không tìm được nguồn về headless; chưa kiểm | Cao | Giấy phép bản quyền riêng (chưa kiểm) |

Quy trình tạo mô hình tự làm (blockout -> sculpt -> retopo) cho low-poly stylized: bắt buộc thao tác tay trong GUI; agent không làm được ổn (suy luận). Vì vậy dùng CC0 + chỉnh bằng bpy.

---

## 8. Pipeline cụ thể cho agent: clip 10-12 s lái xe bằng bpy

Mục tiêu: cận chân đạp ga -> đồng hồ km/h tăng -> tay siết vô lăng -> mặt biểu cảm -> bánh xe -> top-down xe lao vút.

**Tài sản CC0 cần tải (người dùng/agent tải, đặt ngoài repo công khai, ví dụ `~/Developer/lemo-films/blender-assets/`):**
1. [Quaternius Universal Base Characters](https://quaternius.com/packs/universalbasecharacters.html) (bản Source `.blend`) cho người, và [Universal Animation Library](https://quaternius.com/) (tìm trên trang Quaternius) cho cử động nền.
2. [Kenney Car Kit](https://opengameart.org/content/car-kit) hoặc [Quaternius Cars Bundle](https://poly.pizza/bundle/Cars-Bundle-FE5IWe6OMk) cho xe và bánh.
3. Nội thất xe/vô lăng/đồng hồ: không tìm được gói CC0 cụ thể; tự làm từ primitive bằng bpy (vô lăng = torus + 3 thanh; đồng hồ = đĩa phẳng + kim; chữ km/h = Text object, đổi số bằng driver hoặc keyframe với hàm cập nhật mỗi khung bằng handler). Đây là phần agent phải tự làm.
4. Không cần HDRI nếu dùng đèn Sun + màu nền phẳng.

**Các bước (mỗi bước một script, chạy `blender -b scene.blend -P stepN.py`; kiểm bằng khung xem thử):**
0. Môi trường: `brew install --cask blender`; kiểm `blender --version`; `blender -b --python-expr "import bpy; print(bpy.app.version_string)"`.
1. `01_setup.py`: tạo cảnh trống; render engine EEVEE; độ phân giải 1080x1920 hoặc 1920x1080; fps 30; View Transform = Standard, Look = None; world màu phẳng; đặt `frame_end = 360`.
2. `02_materials.py`: tạo hàm `toon_mat(base_rgb, shade_rgb, bands=2)` bằng node (Diffuse -> Shader to RGB -> Color Ramp Constant -> Multiply với màu) và `flat_mat(rgb)` bằng Emission. Một bảng màu cố định (hex) cho cả clip.
3. `03_import_assets.py`: import `.blend`/glTF của nhân vật và xe (`bpy.ops.wm.append` hoặc `bpy.ops.import_scene.gltf`); gán toon_mat; ẩn tóc không dùng; đổi màu áo/tóc.
4. `04_face.py`: mặt bằng mesh phẳng (mắt, miệng 4-6 hình), gắn vào xương đầu bằng Child Of/parent; custom property `mouth`, `eyes` + driver ẩn/hiện; keyframe constant cho biểu cảm theo kịch bản thời gian.
5. `05_rig_pose.py`: tư thế theo khoá bằng `pose.bones[...]` + `keyframe_insert`, IK cho chân đạp pedal, Child Of cho tay bám vô lăng, anticipation/overshoot bằng interpolation BACK/EASE.
6. `06_dashboard.py`: kim đồng hồ xoay theo F-curve (ease-in, giá trị km/h dùng driver Python hoặc Text object được cập nhật bằng `bpy.app.handlers.frame_change_pre`; xử lý handler phải lưu trong script chạy lúc render vì `blender -b` không giữ).
7. `07_camera.py`: 5-6 camera (marker `camera_bind` để chuyển cắt theo khung): cận chân (35-50 mm, DOF nông), cận đồng hồ, cận tay, cận mặt (85 mm), bánh xe (Track To), top-down (camera trên cao, ortho hoặc 24 mm) bám xe bằng Follow Path; Noise modifier cho rung.
8. `08_trails.py`: vệt đèn = hai mesh dải emission, scale theo vận tốc; thêm Glare ở compositor (nếu 5.2 cho phép trong EEVEE, chưa kiểm).
9. `09_render.py`: `bpy.ops.render.render(animation=True)` ra PNG sequence (không ra thẳng MP4), 16 khung thử trước, sau đó cả clip; sau đó `ffmpeg -framerate 30 -i %04d.png -c:v libx264 -pix_fmt yuv420p out.mp4`. Mỗi lượt chỉ MỘT render (16 GB).
10. QA: cắt một khung mỗi shot từ mp4, xem; đo thời gian khung; kiểm viền sáng/ngôi sao... (quy tắc `ai-art-quality.md` về soát bằng mắt vẫn áp dụng).

Chi phí công sức (suy luận): 2-4 phiên làm việc để có bộ script chạy được lần đầu; sau đó clip mới chỉ đổi file kịch bản (keyframe, màu). Rủi ro chính: tên xương Quaternius khác trong script, API F-curve 5.x, và EEVEE nền trên Mac.

---

## 9. So sánh thẳng thắn với cách hiện tại (three.js tự dựng khối + sprite 2D từ Flow)

- Hình đẹp: Blender thắng khi cần ánh sáng đồng nhất, DOF, motion blur, tay bám vô lăng, chân đạp ga, camera trên đường cong. three.js tự dựng khối + sprite phẳng khó đạt chiều sâu và chuyển động nhân vật liền mạch; sprite Flow đã bị ghi trong `ai-art-quality.md` là có rủi ro đổi dáng/rung. Kiểu "vector tối giản, mảng màu đặc" lại là điểm mạnh của đồ hoạ code (three.js hoặc SVG) vì phẳng thật 100%, không cần ép shader.
- Mượt: Blender (motion blur thật, easing, IK) hơn; three.js tất định theo khung nhưng phải tự viết easing, blur.
- Công sức: three.js rẻ nhất vì đã có nền; Blender tốn nhất ban đầu rồi chia sẻ được cho cả series.
- Giấy phép: cả hai hướng không AI dùng được CC0; hướng sprite Flow vướng SynthID/định vị AI (xem `ai-art-quality.md`); người dùng đã nói không muốn AI gen cho hướng này.
- Rủi ro kỹ thuật: Blender EEVEE nền trên Mac chưa kiểm cho 5.2; three.js đã chạy được trên máy này.

## 10. Xếp hạng khả thi cho clip lái xe 10-12 s và cả series

1. **Blender 5.2 LTS + EEVEE + CC0 (Quaternius/Kenney) + mặt mesh phẳng, toàn bộ bằng bpy.** Điều kiện tiên quyết: chạy thử `-b` với EEVEE trên M4 (một khung + 60 khung, theo dõi RAM). Nếu treo/chậm: chuyển sang Cycles Toon BSDF (kém linh hoạt) hoặc hướng 2.
2. **three.js nâng cấp (toon + outline/ post-processing, mô hình glTF CC0, tất định theo khung qua Chrome headless + ffmpeg)**: chi phí thấp nhất, giữ được nền hiện có, hợp "vector tối giản". Thiếu rig/IK/motion blur thật; bù bằng easing tay và accumulate nhiều mẫu thời gian.
3. **Lai: Blender cho cảnh nhiều chiều sâu (cận chân, tay, top-down), three.js/Remotion cho chữ, đồng hồ UI phẳng** (suy luận): gộp bằng ffmpeg/Remotion. Godot và UE5 loại vì headless trên Mac không đáng tin; Spline/Live2D/Spine chưa có đường headless.

## 11. Việc cần kiểm trước khi cam kết

- Chạy thử `blender -b` EEVEE trên 5.2.3 (khung đơn + 60 khung).
- Đọc manual 5.2 mục Shader to RGB (trang bị cắt khi tôi tải) và mục Motion Blur, Bloom/Glare của EEVEE hiện hành.
- Đọc lại giấy phép Quaternius hiện hành lúc tải.
- Khẳng định xương/animation của Universal Animation Library khớp rig của Universal Base Characters (trang gói nói tương thích).
