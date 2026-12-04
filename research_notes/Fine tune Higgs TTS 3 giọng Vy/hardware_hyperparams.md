# Phần cứng, chi phí và siêu tham số để fine-tune Higgs TTS 3 (4B) cho một giọng (Vy), tháng 11/2026

## Câu 1: Bộ nhớ cần cho LoRA, QLoRA và full fine-tune. Mac mini M4 16 GB có train được bằng MLX không?

### Takeaway
LoRA bf16 cho model cỡ Higgs 3B-4B cần khoảng 16-24 GB VRAM, nên một GPU 24 GB là mức an toàn. Full fine-tune cần GPU 80 GB. Mac M4 16 GB không có đường train nào cho Higgs 3: MLX chưa có code train Higgs, và trọng số bf16 khoảng 10 GB gần như ăn hết RAM. RTX 3050 Ti 4 GB không dùng được.

### Cited Findings
- Higgs TTS 3 có backbone khoảng 4B: 36 layer, hidden 2560, GQA 32 query/8 KV head, context 8.192 token. Metadata safetensors ghi 5B tham số BF16 (tức khoảng 10 GB trọng số). Tokenizer: 8 codebook, mỗi codebook 1.026 mã, 25 khung/giây, delay pattern, giải mã ra 24 kHz. Model card không nêu VRAM để train và không có hướng dẫn fine-tune. — [HF bosonai/higgs-tts-3-4b](https://huggingface.co/bosonai/higgs-tts-3-4b)
- Boson không phát hành code fine-tune chính thức cho Higgs TTS 3. Một người Việt (tuanh123789) mở issue ngày 24/7/2026 trỏ tới fork fine-tune của mình; issue không có bình luận. — [boson-ai/higgs-audio issue #187](https://github.com/boson-ai/higgs-audio/issues/187)
- Repo cộng đồng `tuanh123789/Higgs-tts-3-finetune` hỗ trợ cả full SFT và LoRA (Accelerate/FSDP, nhiều GPU), dùng checkpoint `multimodalart/higgs-audio-v3-tts-4b-transformers`. Codec để trích mã audio: `bosonai/higgs-audio-v2-tokenizer`. Repo ghi serving cần khoảng 10-12 GB VRAM trở lên, merge LoRA cần khoảng 9 GB RAM, phần convert chạy được trên CPU. Repo không ghi VRAM lúc train và không nói GPU đã dùng. Yêu cầu PyTorch 2.9+ với CUDA (pin CUDA 12.8), transformers 5.0+, peft. — [GitHub tuanh123789/Higgs-tts-3-finetune](https://github.com/tuanh123789/Higgs-tts-3-finetune)
- Higgs Audio v2 (3B), repo cộng đồng train-higgs-audio: "16G memory is sufficient" cho LoRA; inference khuyên GPU ≥24 GB. — [GitHub JimmyMa99/train-higgs-audio](https://github.com/JimmyMa99/train-higgs-audio)
- Ước lượng của công cụ gợi ý GPU (không phải số đo): Higgs v2 3B cần khoảng 19 GB FP16, 9,4 GB INT8, 4,7 GB INT4. Số INT8/INT4 đúng bằng 1/2 và 1/4 số FP16, nên nhiều khả năng là tính theo công thức. — [Spheron GPU recommender](https://www.spheron.network/tools/gpu-recommender/bosonai/higgs-audio-v2-generation-3B-base/)
- Một lượt train lớn của Higgs v2 (khoảng 50 giờ dữ liệu) dùng tới khoảng 43 GB VRAM. Nguồn không nói rõ đó là LoRA hay full. — [boson-ai/higgs-audio issue #30 (qua kết quả tìm kiếm)](https://github.com/boson-ai/higgs-audio/issues/30)
- MLX: mlx-audio chủ yếu dùng để inference. Bài thảo luận về train trong mlx-audio (30/3/2026) nhắm Qwen3-TTS trước rồi Orpheus, Fish S2, có LoRA adapter, nhưng không đo bộ nhớ và cho rằng chip M3/M4 64-128 GB mới thực tế để fine-tune. Bài không nhắc tới Higgs. Bình luận ngày 11/6/2026 thêm Parler TTS. — [mlx-audio discussion #619](https://github.com/Blaizzy/mlx-audio/discussions/619)
- mlx-tune (tên cũ unsloth-mlx) fine-tune TTS trên Apple Silicon cho Orpheus, OuteTTS, Spark-TTS, Sesame/CSM, Qwen3-TTS; không có Higgs. — [GitHub ARahim3/mlx-tune](https://github.com/ARahim3/mlx-tune); [ai-tldr mlx-tune](https://ai-tldr.dev/tools/mlx-tune/)
- MLX hiện chỉ có bản inference của Higgs v3: bản 4-bit `Reza2kn/Higgs-Audio-v3-TTS-4bit-MLX` (tài khoản cá nhân, giấy phép phi thương mại). mlx-community chỉ có bản Higgs v2 3B (q8, q6). — [HF Reza2kn](https://huggingface.co/Reza2kn/Higgs-Audio-v3-TTS-4bit-MLX); [HF mlx-community higgs v2 q6](https://huggingface.co/mlx-community/higgs-audio-v2-3B-mlx-q6)
- Unsloth khuyên TTS dùng LoRA 16-bit (`load_in_4bit = False`) vì "usually helps the model learn the dataset better". 4-bit, 8-bit và full fine-tune đều là tuỳ chọn. — [Unsloth TTS fine-tuning docs](https://unsloth.ai/docs/basics/text-to-speech-tts-fine-tuning)

### Inferences
- Bộ nhớ khi train LoRA bf16 cho 5B tham số: khoảng 10 GB trọng số, cộng activation có gradient checkpointing, cộng adapter và optimizer (rất nhỏ). Ước 14-20 GB với batch nhỏ và câu ≤20 giây, khớp số 16 GB của repo v2. Với batch 4 × grad accum 8 như repo v3, nên dùng 40-48 GB (L40S, A6000) hoặc 80 GB.
- Full fine-tune với AdamW cần khoảng 16 byte mỗi tham số, tức khoảng 80 GB cho 5B tham số trước khi tính activation. Như vậy cần A100/H100 80 GB kèm 8-bit optim hoặc FSDP nhiều GPU, hoặc H200 141 GB.
- QLoRA 4-bit chừng 6-8 GB về lý thuyết. Nhưng repo v3 không ghi là hỗ trợ QLoRA, và Unsloth khuyên tránh 4-bit cho TTS.
- Mac M4 16 GB: macOS và các tiến trình khác chiếm vài GB, nên 10 GB trọng số bf16 cộng activation không vừa. Chỉ còn đường lượng tử 4-bit trên MLX, mà phải tự viết toàn bộ vòng train (delay pattern 8 codebook, loss trên từng codebook) vì không công cụ nào hỗ trợ. Ngoài ra repo v3 phụ thuộc CUDA. Kết luận: không train trên Mac. Mac chỉ hợp để inference bản 4-bit MLX, và chỉ sau khi đã merge LoRA rồi tự lượng tử lại. Kinh nghiệm cũ của chủ kênh với VieNeu (lỗi NaN do `non_blocking` trên MPS) cũng cho thấy train trên MPS rất mong manh.
- Laptop RTX 3050 Ti 4 GB: không vừa ngay cả bản 4-bit.

### Gaps
- Không thấy báo cáo nào đo VRAM khi train LoRA cho Higgs TTS 3 4B. Cũng chưa đọc được file config của repo tuanh123789 để biết target modules.
- Không thấy ai train Higgs bằng MLX.

## Câu 2: Thuê GPU đám mây ở đâu, giá bao nhiêu (11/2026), train 1-2 giờ dữ liệu hết bao lâu và bao nhiêu tiền?

### Takeaway
Rẻ nhất mà đủ cho LoRA là RTX 4090 24 GB ($0,34/giờ Community trên RunPod) hoặc A6000/L40S 48 GB ($0,33-1,09/giờ). Muốn thoải mái thì dùng A100 80 GB ($1,19-2,19 RunPod, $2,50 Modal). Với 1-2 giờ dữ liệu, ba epoch LoRA nhiều khả năng xong trong vài giờ GPU, nên tổng chi phí cỡ $2-15 kể cả các lần chạy thử. Full fine-tune trên H100 tốn khoảng $10-40.

### Cited Findings
- Bảng giá RunPod (đọc trực tiếp trang pricing, 11/2026), Community / Secure ($/giờ): H100 PCIe 80 GB 1,99 / 2,89; H100 SXM 2,69 / 4,39; H100 NVL 94 GB 2,59 / 3,19; H200 141 GB 3,59 / 5,29; A100 80 GB PCIe 1,19 / 2,09; A100 SXM 1,39 / 2,19; L40S 48 GB 0,79 / 1,09; RTX 4090 24 GB 0,34 / 0,89; RTX 5090 32 GB 0,69 / 1,39; RTX 6000 Ada 48 GB 0,74 / 1,09; RTX Pro 6000 96 GB 1,69 / 2,69; RTX A6000 48 GB 0,33 / 0,69. Giá Community chỉ có trong phần FAQ của trang. — [RunPod pricing](https://www.runpod.io/pricing)
- Một blog bên thứ ba (10/2026) ghi H100 SXM Secure là $3,99/giờ, khác con số $4,39 trên trang chính thức. Giá đổi thường xuyên, nên lấy trang chính thức làm chuẩn. — [Spheron blog](https://www.spheron.network/blog/runpod-h100-pricing-2026/)
- Vast.ai (chợ GPU, 11/2026): H100 SXM từ $2,20/giờ, trung vị $2,33; H100 PCIe từ $2,53, trung vị $3,16. A100 SXM4 từ $0,31 (spot), trung vị on-demand khoảng $0,84. RTX 4090 khoảng $0,32-0,52/giờ tuỳ mức xác minh của host. Nhiều trang chép lại cùng một số, nên chỉ coi là gần đúng. — [vast.ai/pricing](https://vast.ai/pricing); [Thunder Compute so sánh](https://www.thundercompute.com/blog/vast-ai-vs-thunder-compute)
- Modal (tính theo giây, đã đổi ra giờ): B200 $6,25; H200 $4,54; H100 $3,95; A100 80 GB $2,50; A100 40 GB $2,10; L40S $1,95; A10 $1,10; L4 $0,80; T4 $0,59. Gói Starter miễn phí tặng $30/tháng. — [Modal pricing](https://modal.com/pricing)
- Colab Pro (nguồn không chính thức, có chỗ tự mâu thuẫn): L4 khoảng 1,5-1,8 compute unit/giờ; A100 khoảng 6,8-8,9 unit/giờ (có chỗ ghi "tới ~15"); H100 khoảng 16-20 unit/giờ, chỉ có ở Pro+ từ 8/2026. — [fastero.com](https://fastero.com/blog/google-colab-pro)
- Mốc thời gian tham khảo: Unsloth nói vài epoch trên khoảng 3 giờ dữ liệu (Orpheus 3B, LoRA) mất 1-2 giờ trên Colab T4. — [Unsloth TTS docs](https://unsloth.ai/docs/basics/text-to-speech-tts-fine-tuning)

### Inferences
- Lượng token: 25 khung/giây, nên 2 giờ audio là 180.000 vị trí audio cộng phần text, khoảng 200-250 nghìn token mỗi epoch, rất nhỏ với model 4B. Suy từ mốc Unsloth (3 giờ data, Orpheus 3B, T4 mất 1-2 giờ), một GPU 4090/L40S/A100 chạy ba epoch trên 1-2 giờ data mất cỡ 0,3-1,5 giờ. Đây là ước lượng chưa đo, vì cách ghép 8 codebook của Higgs có thể làm chậm hơn Orpheus.
- Tính cả chuẩn bị (tải model khoảng 10 GB, trích mã codec, 2-3 lượt chạy thử siêu tham số, gen mẫu nghe ở mỗi checkpoint), tổng thời gian thuê có thể 4-8 giờ. Ở $0,34-1,39/giờ (4090, A100 Community), tổng chừng $2-12. Lấy A100 80 GB Secure làm phương án chính, $2,19 × 8 giờ ≈ $18.
- Nên chọn RunPod: pod có ổ mạng lưu checkpoint, chọn được Community hay Secure, có A100/H100. Modal hợp nếu muốn viết script Python chạy theo hàm, $30 miễn phí mỗi tháng gần đủ một lượt LoRA trên A100. Colab Pro bị ngắt phiên và giá tính bằng unit không rõ ràng, nên ít phù hợp cho một lượt train vài giờ cần lưu checkpoint.
- Repo v3 pin CUDA 12.8 và PyTorch 2.9, nên chọn image GPU Ampere trở lên (4090, A100, L40S, H100) có CUDA 12.8.

### Gaps
- Không có số đo thời gian hay throughput thật khi train Higgs 3 trên GPU cụ thể nào.
- Không lấy được trang giá chính thức của Lambda và Colab trong lượt này.

## Câu 3: Siêu tham số nên dùng (rank, alpha, target modules, LR, batch, epoch, warmup), cách phát hiện overfit, và tham số lấy mẫu khi inference

### Takeaway
Bắt đầu theo repo Higgs-3 tiếng Việt: LoRA r=16, alpha=32, LR 2e-5, batch hiệu dụng 32 (4 × 8), 3 epoch, bf16, gradient checkpointing. Bộ của Unsloth/Orpheus mạnh tay hơn (r 64, LR 2e-4), còn đội Orpheus cảnh báo nhiều epoch thì model bất ổn. Vì vậy nên lưu checkpoint mỗi nửa epoch và chọn bằng tai cùng WER. Khi inference giữ temperature 0.8, top_k 50 như Boson.

### Cited Findings
- Higgs-tts-3-finetune: LoRA r=16, alpha=32, LR 2e-5, batch 4/thiết bị × accum 8, 3 epoch, bf16, gradient checkpointing. Full fine-tune: LR 1e-5, batch 1 × accum 16, 3 epoch. Repo không ghi warmup, optimizer, scheduler. Dữ liệu là JSONL (`audio`, `text`, tuỳ chọn `ref_audio`, `ref_text`). Clone giọng khi infer bằng `--lora-path` + `--ref-audio`. — [GitHub tuanh123789/Higgs-tts-3-finetune](https://github.com/tuanh123789/Higgs-tts-3-finetune)
- anshkumar/higgs-tts (config `finetune_llm/config.yaml`): LR 5e-5 khi train từ đầu, 1e-5 khi fine-tune, batch 1-4. Chưa xác nhận repo này dành cho Higgs bản nào. — [GitHub anshkumar/higgs-tts](https://github.com/anshkumar/higgs-tts/blob/main/README.md)
- Higgs v2, train-higgs-audio: tác giả gặp trường hợp LoRA không ra giọng bình thường khi chuyển sang tiếng Việt và chưa tìm ra nguyên nhân. Với kiến thức model chưa thấy, tác giả khuyên full fine-tune (`--use_lora False`). Repo chỉ đánh giá bằng tai, không có số đo. — [GitHub JimmyMa99/train-higgs-audio](https://github.com/JimmyMa99/train-higgs-audio)
- Unsloth (Orpheus và các TTS khác): LR 2e-4, batch 1 × accum 4, warmup 5 step, weight decay 0,01, scheduler linear, adamw_8bit, ví dụ 60 step hoặc 1 epoch. Bộ mẫu Elise khoảng 1.200 câu, khoảng 3 giờ, 24 kHz. — [Unsloth TTS docs](https://unsloth.ai/docs/basics/text-to-speech-tts-fine-tuning)
- Hướng dẫn Orpheus + Unsloth dùng LoRA r=64. — [yottalabs Orpheus tutorial](https://github.com/yottalabsai/docs/blob/main/tutorials/training-and-fine-tuning/fine-tuning-orpheus_-3b-tts-with-unsloth.md)
- Đội Orpheus: thường chỉ train 1 epoch, vì nhiều epoch làm model hơi bất ổn do overfit. Có người chạy 10 epoch, loss train gần về 0, model overfit và đọc câu mới không rõ chữ. Đội khuyên khoảng 50 mẫu cho kết quả cơ bản và khoảng 300 mẫu mỗi người nói cho kết quả tốt nhất. — [Reddit AMA đội Orpheus](https://www.reddit.com/r/LocalLLaMA/comments/1jo88lg/part_of_orpheus_team_here_ama_educational_content/); [Orpheus issue #110](https://github.com/canopyai/Orpheus-TTS/issues/110); [canopyai/Orpheus-TTS](https://github.com/canopyai/Orpheus-TTS)
- Boson khuyên khi clone: temperature 0.8, top_k 50, max_new_tokens 1024 (khoảng 41 giây ở 25 khung/giây); không ghi top_p. — [HF bosonai/higgs-tts-3-4b](https://huggingface.co/bosonai/higgs-tts-3-4b)
- Giấy phép Higgs TTS 3: chỉ cho nghiên cứu và phi thương mại. "Creator Use Grant" cho phép làm nội dung kiếm tiền nếu ghi công Boson AI Higgs Audio. Cấm clone giọng khi chưa có đồng ý. — [HF bosonai/higgs-tts-3-4b](https://huggingface.co/bosonai/higgs-tts-3-4b)

### Inferences
- Bộ khởi điểm đề xuất cho 1-2 giờ giọng Vy (khoảng 600-1.500 câu): LoRA r=16-32, alpha=2r, dropout 0,05; target là toàn bộ linear của attention và MLP (q,k,v,o,gate,up,down; repo không ghi, đây là mặc định phổ biến); LR 2e-5 (thử 5e-5 nếu sau một epoch giọng chưa ăn); warmup khoảng 3-5% số step; scheduler cosine hoặc linear; batch hiệu dụng 16-32; tối đa 3 epoch. Nếu dùng mức LR 2e-4 kiểu Unsloth thì chỉ chạy 1 epoch.
- Phát hiện overfit: tách 5-10% câu làm tập eval, gồm cả câu có nội dung hoàn toàn khác tập train. Theo dõi eval loss trên từng codebook. Mỗi 0,5 epoch lưu checkpoint và gen một bộ câu cố định (câu dài, số, tên phiên âm, câu hỏi). Train loss giảm mà eval loss tăng, hoặc WER trên câu mới tăng, là dấu hiệu overfit (khớp với mô tả loss gần 0 ở issue Orpheus #110).
- Rủi ro riêng cho tiếng Việt: Higgs 3 đã xếp tiếng Việt ở nhóm "polished", WER/CER dưới 5, nên LoRA chỉ cần học âm sắc và cách đọc của Vy, không phải học ngôn ngữ. Vì vậy sự cố "LoRA không ra giọng" khi chuyển tiếng Việt ở Higgs v2 ít khả năng lặp lại. Dù vậy vẫn nên so checkpoint với bản zero-shot clone (`ref_audio`) trước, vì có thể zero-shot đã đủ tốt.

### Gaps
- Chưa có báo cáo kết quả, nghe hay đo, của ai fine-tune Higgs 3 cho một người nói.
- Repo v3 không nêu warmup, scheduler và target modules.

## Câu 4: Đánh giá bằng WER/CER (PhoWhisper), độ giống giọng (WavLM/ECAPA), kiểm tag và nghe A/B

### Takeaway
Lượt này không tìm được nguồn công bố một quy trình đánh giá cụ thể cho fine-tune TTS tiếng Việt. Phần dưới là đề xuất dựa trên các chỉ số chuẩn, chưa có trích dẫn kiểm chứng.

### Cited Findings
- Boson báo Higgs 3 có WER/CER dưới 5 cho tiếng Việt, nên đây là mốc nền để so bản LoRA. — [HF bosonai/higgs-tts-3-4b](https://huggingface.co/bosonai/higgs-tts-3-4b)
- Các repo fine-tune Higgs cộng đồng chỉ đánh giá bằng tai (mẫu trước/sau), không có số đo. — [GitHub JimmyMa99/train-higgs-audio](https://github.com/JimmyMa99/train-higgs-audio)

### Inferences
- Quy trình gợi ý: (1) một bộ 50-100 câu kiểm tra cố định, không nằm trong tập train; (2) CER/WER bằng một ASR tiếng Việt như PhoWhisper (hoặc whisper large-v3 mà dự án đang dùng), so với bản Vbee gốc và bản zero-shot; (3) độ giống giọng bằng cosine embedding người nói (WavLM-SV hoặc ECAPA-TDNN) giữa câu gen và câu thật của Vy; (4) nếu kịch bản có tag điều khiển của Higgs, đếm số tag được thực hiện đúng; (5) chủ kênh nghe A/B mù, đây là cổng cuối, đúng như quy tắc `voice-tuning.md` rằng chỉ tai người dùng chứng minh được giọng tự nhiên.

### Gaps
- Chưa kiểm chứng tên checkpoint và cách gọi PhoWhisper, WavLM-SV, ECAPA. Cần một lượt nghiên cứu riêng cho phần đánh giá.
