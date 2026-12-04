# AI chạy trên trình duyệt với webcam (cuối 2026): thư viện, khả năng nhận diện, giới hạn, quyền riêng tư

Ghi chú để làm một game webcam đơn giản cho sự kiện nội bộ công ty (văn phòng Việt Nam, đông người, ánh sáng không đều). Phiên bản thư viện lấy từ npm registry và GitHub API ngày 2026-11-20.

## 1. Google MediaPipe Tasks for web (`@mediapipe/tasks-vision`): mỗi task nhận diện được gì, phiên bản, tốc độ

### Takeaway
MediaPipe Tasks là lựa chọn chính: một gói npm duy nhất (bản 1.2.3, phát hành 11/11/2026) cung cấp nhận diện cử chỉ tay (8 nhãn có sẵn), 21 điểm mốc tay, 33 điểm mốc thân người, 478 điểm mốc mặt kèm 52 blendshape và ma trận tư thế đầu. Tài liệu chính thức chỉ công bố độ trễ cho Gesture Recognizer, đo trên Pixel 6 (khoảng 17-21 ms). Con số FPS trên trình duyệt laptop không có nguồn tốt, nên đội làm game phải tự đo trên máy dùng ở sự kiện.

### Cited Findings
- **Phiên bản**: `@mediapipe/tasks-vision` mới nhất là 1.2.3, đăng ngày 2026-11-11 — [npm registry](https://registry.npmjs.org/@mediapipe/tasks-vision). MediaPipe lên 1.0.0 ngày 28/7, sau loạt 0.10.x. Bản v1.2.2 bỏ bản build WebAssembly không SIMD khỏi Tasks Web SDK; v1.1.0 đưa điểm presence của từng landmark ra Web Tasks API — [MediaPipe releases](https://github.com/google-ai-edge/mediapipe/releases). Repo `google-ai-edge/mediapipe` có khoảng 37,7 nghìn sao và vẫn được cập nhật — [GitHub API](https://api.github.com/repos/google-ai-edge/mediapipe).
- **Gesture Recognizer**: có đúng 8 nhãn dựng sẵn: `None` (thấy tay nhưng không nhận ra cử chỉ), `Closed_Fist`, `Open_Palm`, `Pointing_Up`, `Thumb_Down`, `Thumb_Up`, `Victory`, `ILoveYou`. Gói mô hình gồm phần tìm lòng bàn tay, phần đặt 21 điểm mốc tay và bộ phân loại cử chỉ (embedding cộng một classifier nhẹ). Có thể thêm cử chỉ riêng bằng cách đóng gói classifier của mình. `numHands` mặc định là 1. Trên Pixel 6, cả chuỗi xử lý mất trung bình 16,76 ms trên CPU và 20,87 ms trên GPU. Bản web chạy ở chế độ IMAGE và VIDEO (ví dụ chính thức dùng VIDEO cùng `requestAnimationFrame`) — [Google: Gesture Recognizer](https://developers.google.com/edge/mediapipe/solutions/vision/gesture_recognizer).
- **Pose Landmarker**: có ba bản lite, full và heavy, đều float16. Ảnh vào là 224x224 cho bộ dò người và 256x256 cho bộ đặt điểm mốc. Mỗi người có 33 điểm mốc, cho cả toạ độ ảnh chuẩn hoá và toạ độ thế giới (mét, gốc ở giữa hông), kèm điểm visibility và presence. `numPoses` mặc định là 1. Trang này không ghi dung lượng file hay độ trễ của từng bản — [Google: Pose Landmarker](https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker).
- **Face Landmarker**: trả 478 điểm mốc 3D, 52 hệ số blendshape (0,0-1,0, mặc định tắt, bật bằng `outputFaceBlendshapes`) và ma trận biến đổi 4x4 của khuôn mặt (bật bằng `outputFacialTransformationMatrixes`). Gói mô hình gồm BlazeFace short-range (128x128), FaceLandmarker-V2 (256x256) và một mô hình blendshape. Ví dụ tên blendshape có `browDownLeft`, `browDownRight`, `browInnerUp`, `jawOpen`, `eyeBlinkRight`. Các blendshape `*Left`/`*Right` tính theo mặt người được quay, nên ảnh bị lật gương sẽ đảo trái phải. `numFaces` mặc định là 1, và làm mượt theo thời gian chỉ chạy khi `numFaces` = 1. Trang không có số đo độ trễ — [Google: Face Landmarker](https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker).
- **Holistic Landmarker**: release notes chỉ nhắc C API, Python (v0.10.33), sửa lỗi crash khi không thấy mặt (v1.1.0) và iOS (v1.2.3). Không release note nào nói riêng về Holistic cho Web SDK — [MediaPipe releases](https://github.com/google-ai-edge/mediapipe/releases).
- **FPS trên trình duyệt**: con số duy nhất tìm được là "khoảng 30 FPS trên laptop và điện thoại thông thường", từ một bài Medium và một repo demo. Hai nguồn này không ghi phần cứng, trình duyệt, bản mô hình hay delegate — [Medium](https://medium.com/@p4prince2/mediapipe-real-time-computer-vision-reimagined-d22bcb173143), [sumitsahoo/mediapipe-pose-estimation](https://github.com/sumitsahoo/mediapipe-pose-estimation) (3 sao).
- **GPU delegate trên iOS Safari**: issue #6142 (tháng 11/2025) báo `ImageSegmenter` dùng GPU delegate trên iOS Safari trả sai nhãn vùng (thân, tóc, da mặt). Cùng cấu hình chạy CPU thì đúng — [issue #6142](https://github.com/google-ai-edge/mediapipe/issues/6142). Issue #4835 báo `delegate: "GPU"` ném lỗi `t.alpha` trên một số trình duyệt di động — [issue #4835](https://github.com/google/mediapipe/issues/4835). Issue #4680 báo task treo khi khởi tạo trong Web Worker trên iOS (bản 0.10.3) — [issue #4680](https://github.com/google-ai-edge/mediapipe/issues/4680).

### Inferences
- Với game "poker face"/"máy phát hiện nói dối", blendshape là đủ dùng: cười (`mouthSmile*`), chớp mắt (`eyeBlink*`), nhíu hoặc nhướn mày (`brow*`), há miệng (`jawOpen`). Mỗi hệ số là một số 0-1, chỉ cần đặt ngưỡng. Lưu ý blendshape đo cử động cơ mặt, không đo được việc nói dối. Game nên gọi đây là "giữ mặt lạnh", không quảng cáo là "phát hiện nói dối" thật.
- Danh sách 52 tên blendshape theo chuẩn ARKit chỉ suy ra từ các ví dụ ở trên. Trang tài liệu không liệt kê đủ, nên đội làm game cần in mảng `categories` ra để có tên chính xác.
- Nên chạy trên iPhone với `delegate: "CPU"` để tránh các lỗi GPU kể trên. Trên laptop Chrome, thử GPU trước, rồi đo FPS.

### Gaps
- Chưa tìm được số đo FPS hay độ trễ chính thức của Pose/Face Landmarker trên trình duyệt laptop, cũng như so sánh lite/full/heavy.
- Chưa xác nhận Holistic Landmarker có trong bản web 1.2.3 hay không.
- Chưa có thông tin về Object Detector, Image Segmenter, Face Detector: các trang này chưa được tải trong lượt nghiên cứu.

## 2. Các lựa chọn thay thế: TensorFlow.js (MoveNet, BlazePose), ml5.js, Teachable Machine, ONNX Runtime Web, Transformers.js, face-api.js

### Takeaway
ml5.js (1.4.0, tháng 8/2026) là lớp bọc dễ nhất cho người mới, và Teachable Machine train được cử chỉ/tư thế riêng ngay trên webcam rồi xuất ra TF.js. Nhánh TensorFlow.js gốc thì gần như đứng yên: `@tensorflow/tfjs` 4.22.0 từ 10/2024, `pose-detection` 2.1.3 từ 8/2023. face-api.js đã bỏ dở (bản cuối 2020), bản fork của vladmandic cũng đã archive.

### Cited Findings
- **TensorFlow.js**: `@tensorflow/tfjs` mới nhất 4.22.0 (21/10/2024); `@tensorflow-models/pose-detection` 2.1.3 (29/8/2023) — [npm tfjs](https://registry.npmjs.org/@tensorflow/tfjs), [npm pose-detection](https://registry.npmjs.org/@tensorflow-models/pose-detection). Repo `tensorflow/tfjs-models` có khoảng 14,8 nghìn sao, lần đẩy code gần nhất 23/6/2026 — [GitHub API](https://api.github.com/repos/tensorflow/tfjs-models).
- **MoveNet** (số đo của blog TensorFlow 2021), FPS Lightning | Thunder: MacBook Pro 15" 2019 WebGL 104 | 77, WASM 42 | 21; iPhone 12 WebGL 51 | 43; Pixel 5 WebGL 34 | 12; desktop i9 + GTX 1070 WebGL 87 | 82. Lúc ra mắt chỉ theo dõi một người. Lightning nhận ảnh 192x192, Thunder 256x256 — [TensorFlow Blog: MoveNet](https://blog.tensorflow.org/2021/05/next-generation-pose-detection-with-movenet-and-tensorflowjs.html).
- **ml5.js**: bản 1.4.0 phát hành 7/8/2026, "xây trên TensorFlow.js" — [npm ml5](https://registry.npmjs.org/ml5), [ml5-next-gen](https://github.com/ml5js/ml5-next-gen). Thư mục `src` có các module BodyPose, BodySegmentation, DepthEstimation, FaceMesh, FeatureExtractor, HandPose, ImageClassifier, NeuralNetwork, ObjectDetection, Sentiment, SoundClassifier, SpeechToText. HandPose bọc `@tensorflow-models/hand-pose-detection` với runtime `mediapipe` hoặc `tfjs`; BodyPose dùng MoveNet, có tuỳ chọn `MULTIPOSE_LIGHTNING` — [ml5-next-gen src](https://github.com/ml5js/ml5-next-gen/tree/main/src). Repo được cập nhật ngày 19/11/2026 — [GitHub API](https://api.github.com/repos/ml5js/ml5-next-gen).
- **Teachable Machine**: công cụ web không cần code, train nhận ảnh, âm thanh và tư thế. Pose Project lấy mẫu bằng webcam ngay trên trình duyệt, xuất ra TensorFlow.js (cùng TF Lite và TF) kèm URL chia sẻ và đoạn mã HTML/JS — [Teachable Machine](https://teachablemachine.withgoogle.com/), [bài tổng hợp trên GitHub](https://github.com/christianversloot/machine-learning-articles/blob/main/using-teachable-machine-for-creating-tensorflow-models.md?plain=1). Chỉ một nguồn nói train "mất vài phút" — [gopenai blog](https://blog.gopenai.com/teachable-machine-a-simple-way-to-create-your-own-machine-learning-models-45eb490957b7). Repo `teachablemachine-community` có khoảng 1,75 nghìn sao, đẩy code gần nhất 19/6/2026 — [GitHub API](https://api.github.com/repos/googlecreativelab/teachablemachine-community).
- **ONNX Runtime Web**: bản 1.31.1 (26/10/2026) — [npm](https://registry.npmjs.org/onnxruntime-web). **Transformers.js** (`@huggingface/transformers`): bản 4.3.2 (27/10/2026) — [npm](https://registry.npmjs.org/@huggingface/transformers).
- **face-api.js** (nhận diện cảm xúc): bản npm cuối 0.22.2 từ 22/3/2020; repo có khoảng 18 nghìn sao, lần đẩy code gần nhất 1/2024 — [npm](https://registry.npmjs.org/face-api.js), [GitHub API](https://api.github.com/repos/justadudewhohacks/face-api.js). Bản fork `@vladmandic/face-api` 1.7.15 (2/2025) và repo đã **archived** — [GitHub API](https://api.github.com/repos/vladmandic/face-api). Thư viện kế nhiệm của cùng tác giả, `@vladmandic/human`, có bản 3.3.6 (8/2025), repo khoảng 3,4 nghìn sao, đẩy code gần nhất 12/2025 — [npm](https://registry.npmjs.org/@vladmandic/human), [GitHub API](https://api.github.com/repos/vladmandic/human).

### Inferences
- Số FPS của MoveNet là phép đo năm 2021 trên phần cứng năm 2019-2020. Laptop văn phòng năm 2026 có lẽ đạt ít nhất mức đó, nhưng đây chỉ là suy đoán.
- Đội nhỏ cần xong trong vài ngày thì nên chọn MediaPipe Tasks trực tiếp (được bảo trì, nhiều tính năng), hoặc ml5.js nếu thành viên quen p5.js. Không nên bắt đầu dự án mới bằng face-api.js. Muốn có "cảm xúc", hãy tự suy từ blendshape (cười, nhíu mày) thay vì dùng mô hình emotion cũ.
- Teachable Machine hợp với cử chỉ tuỳ biến (ví dụ "tư thế chụp ảnh", "khoanh tay"). Cần lấy mẫu từ nhiều người và nhiều kiểu ánh sáng để mô hình không chỉ đúng với người train.

### Gaps
- Chưa có số đo vision của Transformers.js/ONNX Runtime Web cho webcam thời gian thực.
- Không xác nhận được Teachable Machine Pose dùng mô hình tư thế nền nào (PoseNet là phiên bản đã biết từ trước, nhưng lượt nghiên cứu này không tìm được nguồn).

## 3. OCR trên trình duyệt cho chữ tiếng Việt giơ trước webcam

### Takeaway
OCR không hợp với một game cần nhanh. Tesseract.js (7.0.0) tự nhận không hỗ trợ chữ viết tay, còn chữ in qua webcam hay mất dấu tiếng Việt. Có thể chạy PaddleOCR qua ONNX trên trình duyệt, nhưng các dự án mẫu rất nhỏ và chưa có số đo cho tiếng Việt.

### Cited Findings
- `tesseract.js` mới nhất là 7.0.0 (15/12/2025); repo khoảng 38,8 nghìn sao — [npm](https://registry.npmjs.org/tesseract.js), [GitHub API](https://api.github.com/repos/naptha/tesseract.js).
- FAQ chính thức: "Is handwritten text supported? No." Mô hình Tesseract dựa trên giả định chỉ đúng với chữ in, nên không tuỳ chọn nào cải thiện đáng kể kết quả với chữ viết tay — [tesseract.js FAQ](https://github.com/naptha/tesseract.js/blob/master/docs/faq.md).
- Tesseract.js không sửa mô hình nhận dạng của Tesseract để tăng độ chính xác — [tesseract.js README](https://github.com/naptha/tesseract.js). Lỗi về dấu tiếng Việt vì vậy đến từ Tesseract gốc và dữ liệu `vie` — [issue #869](https://github.com/naptha/tesseract.js/issues/869).
- Tesseract tiếng Việt có thể vượt 97% trên bản scan sạch 200-400 DPI. Lỗi hay gặp là mất dấu, nhầm chữ giống nhau, sai hoa thường ("hOa", "nhắC") — [VietUnicode: Tesseract](https://vietunicode.sourceforge.net/howto/tesseract-ocr.html).
- PaddleOCR (repo khoảng 92,9 nghìn sao) có thể đổi sang ONNX bằng `paddle2onnx` rồi chạy bằng `onnxruntime-web` — [PaddleOCR: obtaining ONNX models](http://www.paddleocr.ai/main/en/version3.x/inference_deployment/others/obtaining_onnx_models.html), [GitHub API](https://api.github.com/repos/PaddlePaddle/PaddleOCR). Ví dụ chạy trên trình duyệt: `siva-sub/client-ocr`, chỉ 18 sao, cập nhật gần nhất 7/2025 — [client-ocr](https://github.com/siva-sub/client-ocr).
- Với tiếng Việt, cộng đồng còn dùng VietOCR làm phần nhận dạng (sau bước dò chữ của PaddleOCR), nhưng không nguồn nào cho thấy nó chạy được trên trình duyệt — [DeepDoc + VietOCR](https://medium.com/@nguyenvohoaivan/deepdoc-vietocr-fast-and-cost-effective-ocr-tool-for-vietnamese-a1c88001f510).

### Inferences
- Nếu game buộc phải có chữ (ví dụ giơ bảng đáp án), nên thay OCR bằng thẻ in sẵn có QR/ArUco, màu hoặc ký hiệu lớn (A/B/C/D) mà mô hình phân loại ảnh (Teachable Machine) học được. Cách này nhanh và chắc hơn đọc chữ viết tay có dấu.
- Gọi Cloud Vision API thì đọc chữ tốt hơn, nhưng ảnh khuôn mặt sẽ rời khỏi máy, nên mất lợi thế về quyền riêng tư ở mục 6.

### Gaps
- Không có số đo độ chính xác hay độ trễ của Tesseract.js `vie` trên khung hình webcam, cũng như của PaddleOCR-ONNX cho tiếng Việt trên trình duyệt.

## 4. Tư thế đầu, hướng nhìn và nhận diện hành động đơn giản bằng landmark + luật

### Takeaway
Làm được bằng heuristic. Tư thế đầu lấy từ ma trận 4x4 của Face Landmarker (tính ra yaw/pitch/roll) để biết người chơi có quay đi không. Vẫy tay, giơ tay, nhảy, cầm điện thoại thì suy từ điểm mốc tay/thân qua nhiều khung hình. Không nguồn nào đưa ngưỡng chuẩn, đội làm game phải tự chỉnh.

### Cited Findings
- Ma trận biến đổi 4x4 của Face Landmarker mô tả tư thế 3D của khuôn mặt (biến đổi từ mặt chuẩn sang mặt quan sát được) — [Google: Face Landmarker](https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker). Có thể tách yaw/pitch/roll từ phần quay của ma trận; bản JS không có hàm đổi sẵn sang góc Euler — [Levelup: head pose estimator with MediaPipe + React](https://levelup.gitconnected.com/building-a-real-time-head-pose-estimator-in-the-browser-with-mediapipe-react-d7c1f0e9ea86).
- Cách khác là đưa landmark vào `solvePnP` + `Rodrigues` của OpenCV.js — [Medium: Head pose with MediaPipe and OpenCV in JS](https://medium.com/@susanne.thierfelder/head-pose-estimation-with-mediapipe-and-opencv-in-javascript-c87980df3acb).
- Face Landmarker có 478 điểm (468 điểm lưới mặt cộng 10 điểm mống mắt) — [modelnova](https://modelnova.ai/models/details/mediapipe-face-landmarker).
- Pose Landmarker cho toạ độ thế giới tính bằng mét và điểm visibility của từng điểm — [Google: Pose Landmarker](https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker). Gesture Recognizer cho 21 điểm mốc tay và nhãn cử chỉ — [Google: Gesture Recognizer](https://developers.google.com/edge/mediapipe/solutions/vision/gesture_recognizer).

### Inferences
- "Nhìn màn hình hay quay đi": dùng |yaw| và |pitch| vượt ngưỡng (khoảng 25-30°, cần tự đo) trong N khung liền nhau. Muốn biết mắt liếc thì so điểm mống mắt với khoé mắt, hoặc dùng các blendshape `eyeLook*`. Đây là suy luận, chưa có nguồn kiểm chứng ngưỡng.
- Vẫy tay: cổ tay (pose hoặc hand) cao hơn vai và toạ độ x dao động đổi chiều ≥2-3 lần trong khoảng 1 giây. Nhảy hoặc nhún: hông đi lên đi xuống theo chu kỳ. "Cầm điện thoại" hay "tư thế gõ phím" khó định nghĩa bằng luật, nên dùng Teachable Machine (ảnh hoặc pose), hoặc Object Detector của MediaPipe nếu nhãn COCO có "cell phone". Điểm cuối chưa được kiểm chứng trong lượt nghiên cứu này.
- Nên làm mượt bằng trung bình trượt và bắt điều kiện giữ vài trăm ms để tránh nhận nhầm khi landmark rung.

### Gaps
- Không tìm được repo mẫu được nhiều người tin dùng cho "looking away" hay nhận diện hành động trên web, cũng không có số đo độ chính xác.

## 5. Nhiều người trong một khung, ánh sáng và nền, quyền camera và HTTPS

### Takeaway
Mọi task đều có tham số số người/tay/mặt tối đa (`numPoses`, `numHands`, `numFaces`), mặc định 1, và làm mượt mặt chỉ chạy khi `numFaces` = 1. Camera bắt buộc chạy trong secure context (HTTPS hoặc localhost) và phải có người dùng cấp quyền. Trên iOS nên dùng CPU delegate và đặt `playsinline` cho thẻ video.

### Cited Findings
- `numPoses`, `numHands`, `numFaces` đều là số nguyên >0, mặc định 1 — [Pose](https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker), [Gesture](https://developers.google.com/edge/mediapipe/solutions/vision/gesture_recognizer), [Face](https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker). Face Landmarker chỉ làm mượt theo thời gian khi `numFaces` = 1 — [Face](https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker).
- MoveNet ban đầu chỉ cho một người — [TensorFlow Blog](https://blog.tensorflow.org/2021/05/next-generation-pose-detection-with-movenet-and-tensorflowjs.html). ml5 BodyPose có tuỳ chọn `MULTIPOSE_LIGHTNING` — [ml5 BodyPose source](https://github.com/ml5js/ml5-next-gen/tree/main/src/BodyPose).
- Bộ dò mặt trong gói Face Landmarker là BlazeFace **short-range** — [Face](https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker). Bản v0.10.33 thêm test cho mô hình dò mặt full-range — [releases](https://github.com/google-ai-edge/mediapipe/releases).
- `getUserMedia()` chỉ chạy trong secure context (HTTPS, `localhost`, `file:///`). Ngoài đó `navigator.mediaDevices` là `undefined`. Người dùng luôn phải cấp quyền ít nhất lần đầu, và promise có thể không bao giờ kết thúc nếu họ không bấm. Các lỗi cần bắt: `NotAllowedError`, `NotFoundError`, `NotReadableError` (camera đang bị app khác dùng), `OverconstrainedError`. iframe phải có `allow="camera"` — [MDN getUserMedia](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getUserMedia).
- Lỗi GPU delegate trên iOS Safari và cách tránh bằng CPU: xem mục 1 — [issue #6142](https://github.com/google-ai-edge/mediapipe/issues/6142).

### Inferences
- Đông người đứng trước một laptop: đặt `numFaces`/`numPoses` 2-4 rồi chọn người gần nhất (bounding box lớn nhất). Bộ dò mặt short-range cho thấy người đứng xa camera (khoảng quá 2 m) có thể không được nhận ra; điều này cần kiểm thử thật. Thiết kế game một người chơi trước camera mỗi lượt sẽ chắc hơn.
- Ánh sáng: không tìm được số đo về độ bền với ánh sáng. Thực tế nên chuẩn bị đèn chiếu mặt, tránh ngồi ngược sáng cửa sổ, và có bước "hiệu chỉnh" lấy mức nền của từng người (ví dụ đo `mouthSmile` lúc mặt bình thường) trước khi chơi.
- Triển khai qua HTTPS (GitHub Pages, Vercel, Netlify), hoặc chạy `localhost` trên máy trình chiếu. Mở bằng IP LAN qua `http://` sẽ không lấy được camera.
- Thẻ `<video autoplay muted playsinline>` cho iOS là kinh nghiệm chung; MDN không xác nhận điều này.

### Gaps
- Không có số đo khoảng cách tối đa, số người tối đa thực tế, hay độ chính xác dưới ánh sáng yếu cho các task MediaPipe trên web.

## 6. Quyền riêng tư: xử lý trên thiết bị và Luật Bảo vệ dữ liệu cá nhân 2025

### Takeaway
Xử lý hoàn toàn trong trình duyệt nghĩa là không gửi khung hình đi đâu, điều này giảm rủi ro nhiều. Dù vậy, dữ liệu sinh trắc học được Nghị định 356/2025 liệt vào dữ liệu cá nhân nhạy cảm. Từ 1/1/2026 (Luật 91/2025/QH15), công ty vẫn nên thông báo rõ và xin đồng ý, và không lưu ảnh hay landmark khuôn mặt.

### Cited Findings
- Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 được Quốc hội thông qua ngày 26/6/2025, có hiệu lực từ 1/1/2026 — [Bộ Công an](https://www.bocongan.gov.vn/bai-viet/luat-bao-ve-du-lieu-ca-nhan-chinh-thuc-co-hieu-luc-thi-hanh-tu-ngay-01-01-2026-1767186124), [LuatVietnam](https://luatvietnam.vn/dan-su/luat-bao-ve-du-lieu-ca-nhan-2025-so-91-2025-qh15-405135-d1.html).
- Luật chia dữ liệu cá nhân thành dữ liệu cơ bản và dữ liệu nhạy cảm — [Thư viện Pháp luật](https://m.thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Luat-Bao-ve-du-lieu-ca-nhan-2025-so-91-2025-QH15-625628.aspx).
- Nghị định 356/2025/NĐ-CP (ban hành 31/12/2025, hiệu lực 1/1/2026, thay Nghị định 13/2023) hướng dẫn Luật — [Cổng văn bản Chính phủ](https://vanban.chinhphu.vn/?pageid=27160&docid=216387), [EY Legal Alert 3/2026](https://www.ey.com/content/dam/ey-unified-site/ey-com/vi-vn/technical/tax/documents/ey-vietnam-legal-alert-march-2026-decree-no356-2025-nd-cp-providing-detailed-guidance-for-implementation-of-personal-data-protection-law-viet.pdf). Theo Lao Động, khoản 1 Điều 4 Nghị định 356 liệt kê dữ liệu sinh trắc học là dữ liệu cá nhân nhạy cảm — [Lao Động](https://laodong.vn/tu-van-phap-luat/du-lieu-ca-nhan-nhay-cam-gom-nhung-gi-1760934.ldo). Đây là nguồn thứ cấp duy nhất, chưa đối chiếu nguyên văn.
- Dữ liệu sinh trắc học được định nghĩa là dữ liệu về đặc điểm thể chất, sinh học riêng và ổn định của một người, dùng để xác định người đó. Bên xử lý loại dữ liệu này phải bảo vệ vật lý thiết bị lưu trữ và truyền, giới hạn quyền truy cập, và có hệ thống giám sát vi phạm — [Bộ Công an](https://bocongan.gov.vn/chinh-sach-phap-luat/bai-viet/bao-ve-du-lieu-ca-nhan-trong-mot-so-hoat-dong-1754989261).
- MediaPipe Tasks chạy WASM/WebGL phía client — [gipity docs](https://docs.gipity.ai/skills/web-vision-mediapipe.html). Riêng file mô hình `.task` và WASM vẫn được tải từ CDN về (suy ra từ cách SDK được phân phối).

### Inferences
- Landmark mặt chỉ để đo nét mặt (không dùng nhận ra *ai*) có thể chưa phải "dữ liệu sinh trắc học dùng để xác định" theo định nghĩa trên. Tuy vậy, cách diễn giải này chưa được kiểm chứng, nên làm theo hướng thận trọng: màn hình thông báo và đồng ý trước khi bật camera; không lưu, không gửi khung hình hay landmark; chỉ giữ điểm số và tên người chơi tự nhập; tự host file mô hình/WASM để không phụ thuộc CDN bên ngoài; có lựa chọn chơi không cần camera. Không chụp ảnh "khoảnh khắc" người chơi nếu chưa có đồng ý riêng.
- Không nên gọi Cloud Vision/OCR với ảnh khuôn mặt: ảnh khi đó sẽ ra khỏi thiết bị, và có thể bị coi là chuyển dữ liệu cho bên thứ ba.

### Gaps
- Chưa đọc nguyên văn điều khoản về dữ liệu nhạy cảm và về sự đồng ý trong Luật 91/2025 và Nghị định 356/2025. Trang Thư viện Pháp luật trả 403. Nên nhờ bộ phận pháp chế xác nhận.

## 7. Template, demo và repo khởi đầu

### Takeaway
Điểm khởi đầu đáng tin nhất là repo mẫu chính thức `google-ai-edge/mediapipe-samples` (khoảng 2,9 nghìn sao, cập nhật 20/11/2026). Repo game webcam của cộng đồng đều nhỏ (dưới 250 sao), nên chỉ dùng để tham khảo ý tưởng.

### Cited Findings
- `google-ai-edge/mediapipe-samples`: khoảng 2.891 sao, đẩy code ngày 20/11/2026 — [GitHub API](https://api.github.com/repos/google-ai-edge/mediapipe-samples).
- `tensorflow/tfjs-models`: khoảng 14,8 nghìn sao (MoveNet, BlazePose, hand pose) — [GitHub](https://github.com/tensorflow/tfjs-models).
- Tìm trên GitHub "webcam game mediapipe", sắp theo sao — [GitHub search](https://api.github.com/search/repositories?q=webcam+game+mediapipe&sort=stars):
  - `abouchedidxcode/open-source-hands`, 218 sao, cập nhật 3/11/2026: "Make webcam hand games in the browser…".
  - `Jamesun921/cam-run`, 199 sao: game chạy vô tận điều khiển bằng webcam.
  - `iakashkanaujiya/car_driving`, 9 sao, 8/11/2026: game lái xe trên trình duyệt điều khiển bằng tay.
- Game oẳn tù tì bằng TF.js / Teachable Machine: nhiều repo nhưng đều 0-2 sao, ví dụ `drprajapati/Rock-Paper-Scissor-Tensorflow.js` — [GitHub search](https://api.github.com/search/repositories?q=gesture+game+tensorflow.js+webcam&sort=stars).
- Ví dụ chính thức của ml5.js nằm trong thư mục `examples` của repo — [ml5-next-gen](https://github.com/ml5js/ml5-next-gen/tree/main/examples).

### Inferences
- Cách làm nhanh nhất: lấy demo web Gesture Recognizer hoặc Face Landmarker trong `mediapipe-samples`, giữ vòng lặp `requestAnimationFrame` + `detectForVideo`, rồi gắn luật game (ngưỡng blendshape, nhãn cử chỉ) và bảng điểm. Với nhóm quen p5.js, dùng ví dụ handPose/faceMesh của ml5.

### Gaps
- Chưa xem nội dung và giấy phép của từng repo cộng đồng. Chưa tìm được bộ template "party game" webcam được nhiều người dùng.
