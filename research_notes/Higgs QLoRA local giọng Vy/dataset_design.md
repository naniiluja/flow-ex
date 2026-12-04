# Thiết kế bộ dữ liệu fine-tune Higgs TTS 3 cho một giọng Vy có biểu cảm

Tra cứu ngày 15/11/2026, chỉ đọc. Bổ sung cho `research_notes/Fine tune Higgs TTS 3 giọng Vy/` (code_and_data.md,
hardware_hyperparams.md, license_pitfalls.md); không lặp lại công thức train ở đó trừ chỗ cần cho dữ liệu. Mỗi khẳng
định đều có URL. Phần "Suy luận" là thiết kế của mình, chưa ai công bố đã thử. "Not found" nghĩa là đã tìm mà không
thấy nguồn kiểm chứng được.

## Bottom line

1. **Cả ba nguồn đều là audio tổng hợp.** "Vy gốc" là giọng TTS thương mại của Vbee, nguồn (a) là ElevenLabs, nguồn (c) là
   chính Higgs. Đội Orpheus khuyên không train bằng dữ liệu tổng hợp vì giọng tổng hợp ít đa dạng và "map to the same set
   of tokens" (dùng codebook kém) ([Orpheus README](https://github.com/canopyai/Orpheus-TTS)). Nghiên cứu "Synthetic
   Erosion" đo được: càng nhiều dữ liệu tổng hợp thì WER càng giảm, nhưng độ đa dạng prosody sụp sau khoảng 50%
   ([arXiv 2605.27383](https://arxiv.org/html/2605.27383v1)). Với Vy không có lối thoát này, nên phải bù bằng độ đa
   dạng câu chữ và bộ lọc chặt.
2. **Chặn pháp lý trước kỹ thuật.** Chính sách ElevenLabs (cập nhật 09/10/2026), mục 12, cấm "Using our Services or
   Output to develop, train, fine-tune, or improve any AI model" và cấm đưa Output vào dataset dùng cho việc đó, "except
   as expressly permitted under the applicable terms" ([ElevenLabs use policy](https://elevenlabs.io/use-policy)).
   Muốn dùng nguồn (a) phải có văn bản cho phép riêng từ ElevenLabs. Điều khoản của Vbee về việc train trên output: not
   verified.
3. **Lượng dữ liệu đủ dùng.** Orpheus: "~50 examples" đã ra kết quả, "300 examples/speaker" là tốt nhất
   ([README](https://github.com/canopyai/Orpheus-TTS)). Qwen3-TTS LoRA: thực tế 10-30 phút, tối thiểu 5 phút, sau
   khoảng 3 giờ thì gần như hết cải thiện ([instavar](https://instavar.com/research/tts/qwen3-tts-lora-fine-tuning)).
   Amazon làm được giọng biểu cảm từ 15 phút dữ liệu biểu cảm của người đích khi có thêm dữ liệu tăng cường
   ([arXiv 2011.05707](https://arxiv.org/abs/2011.05707)). Khoảng 2,4 giờ (65 phút EL + 77 phút Vbee) là quá đủ; nút
   thắt là chất lượng, không phải số phút.
4. **Không trộn hai nguồn mà không gắn nhãn.** Natiq đã gặp lỗi "conflated dialect with speaker identity"
   ([Natiq](https://natiq.studio/articles/natiq-v1-algerian-ai-speech-model-en/)). Higgs có sẵn hai token
   `<|prosody:expressive_high|>` và `<|prosody:expressive_low|>`
   ([tokenizer.json](https://huggingface.co/bosonai/higgs-tts-3-4b/resolve/main/tokenizer.json)). Bản fine-tune tiếng
   Telugu một giọng ghi `serve_tags: ["<|prosody:expressive_high|>"]` cùng danh sách ba nguồn người nói
   ([tags_spec.json](https://huggingface.co/BNarayanaReddy/higgs-telugu-e5-lora-epoch_9/resolve/main/tags_spec.json)).
   Đề xuất: mọi câu nguồn EL mở đầu bằng `expressive_high`, mọi câu nguồn Vbee bằng `expressive_low` (hoặc để trống).
   **Đo trước** cosine người nói giữa EL và Vbee. Nếu EL lệch âm sắc, giữ reference group riêng cho từng nguồn và đừng
   ghép chéo, nếu không model sẽ học kéo âm sắc về phía EL.
5. **Giữ tag điều khiển.** Chưa ai công bố số liệu giữ tag sau khi fine-tune Higgs (not found). Bằng chứng gần nhất:
   ehabnegm trộn 2.000 clip "rehearsal" vào 7.952 dòng (khoảng 25%) để "keep general quality", với LR 3e-5 và 700 step
   ([model card](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon)). Đề xuất: đổi tag ElevenLabs sang tag Higgs
   ngay trong transcript (`[laughs]` thành `<|sfx:laughter|>Haha`, `[whispers]` thành `<|style:whispering|>` ở đầu câu),
   đặt đúng chỗ theo [PROMPTING.md](https://huggingface.co/bosonai/higgs-tts-3-4b/blob/main/PROMPTING.md). Giữ
   rehearsal (c) khoảng 10-20%, chỉ giữ clip qua được bộ lọc giống giọng Vy, vì (c) mang âm sắc zero-shot mà chủ kênh
   đã chê.
6. **Độ dài clip.** Target 2-20 giây. Higgs cộng đồng dùng tối đa 480 frame (19,2 s); câu nào quá dài thì **bỏ chứ không
   cắt**, vì cắt dạy model "rush and skip"
   ([train.py](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon/blob/main/training/v3/code/train.py)).
   Reference 3-6 giây, **luôn là một câu khác** của cùng người nói
   ([HiFiTTS-2](https://arxiv.org/html/2506.04152v1), [ehabnegm train.py](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon/blob/main/training/v3/code/train.py)).
   Giới hạn 12 giây sẽ bỏ phí mọi câu ghép dài; nên giữ một phần clip 12-19 giây gồm hai, ba câu để model học nhịp liên câu.
7. **QC tối thiểu.**
   - Định dạng: 24 kHz mono, -20 dBFS ±3 dB ([Emilia](https://arxiv.org/html/2407.05361v3)).
   - Chất lượng: DNSMOS OVRL > 3,0 ([Emilia](https://arxiv.org/html/2407.05361v3)), CER ≤ 3% ([HiFiTTS-2](https://arxiv.org/html/2506.04152v1)).
   - Giống giọng: cosine ≥ 0,6 so với context, TitaNet-Small ([HiFiTTS-2](https://arxiv.org/html/2506.04152v1)).
   - Tốc độ đọc: số giây trên mỗi ký tự nằm trong 0,6-1,35 lần trung vị ([ehabnegm](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon/blob/main/training/README.md)).
8. **Đánh giá.**
   - SIM: cosine embedding WavLM-large fine-tune cho speaker verification, như seed-tts-eval ([repo](https://github.com/BytedanceSpeech/seed-tts-eval)).
   - CER: whisper-large-v3 hoặc PhoWhisper.
   - Tag: đếm tỉ lệ sự kiện xuất hiện (Jaccard như NVTTS, [arXiv 2507.13155](https://arxiv.org/html/2507.13155)).
   - Không tin emotion2vec-similarity, vì nó gần mức may rủi ([arXiv 2604.26347](https://arxiv.org/html/2604.26347v2)).
   - Cổng cuối là tai chủ kênh qua A/B mù.

---

## 1. Cần bao nhiêu phút dữ liệu, bao nhiêu epoch/step, dấu hiệu overfit

### Takeaway
Các nguồn chính thức chỉ đưa con số ở dạng "số mẫu", không đưa số phút. Orpheus nói 50 đến 300 mẫu mỗi người nói, còn
Unsloth dùng bộ Elise khoảng 3 giờ làm ví dụ. Chưa có bản fine-tune Higgs v3 một giọng nào công bố số phút. Overfit ở
LLM-TTS thường lộ ra theo ba kiểu: loss train về gần 0 và câu mới đọc không rõ chữ, mất EOS nên nói mãi không dừng, và
giọng phẳng mất cảm xúc.

### Cited Findings
- Orpheus: "You should start to see high quality results after ~50 examples but for best results, aim for 300
  examples/speaker." — [Orpheus README](https://github.com/canopyai/Orpheus-TTS)
- Orpheus issue #110: tác giả có khoảng 6.500 mẫu (khoảng 8 giờ) và viết "10 epochs will drive the loss significantly
  down, very close to zero". Thành viên đội Orpheus (amuvarma13) khuyên với khoảng 6 nghìn mẫu thì để "epochs to 1" và
  train full. — [Orpheus issue #110](https://github.com/canopyai/Orpheus-TTS/issues/110)
- Unsloth (áp cho Sesame-CSM, Orpheus, Spark-TTS, Llasa, Oute) dùng Elise, "~3 hour single-speaker", khoảng 1.200 mẫu,
  24 kHz. Notebook mặc định `max_steps = 60`, "you can set `num_train_epochs=1` for a full run". Unsloth chọn LoRA
  16-bit vì "the model can usually learn your dataset better". Trang này không có hướng dẫn về overfit. —
  [Unsloth TTS docs](https://unsloth.ai/docs/basics/text-to-speech-tts-fine-tuning)
- Qwen3-TTS LoRA (bài cộng đồng): "10 to 30 minutes of clean single-speaker audio", 5 phút là "minimum viable", sau
  khoảng 3 giờ thì "plateau significantly". Bài liệt kê các triệu chứng: lỗi EOS khiến model nói vô hạn (do LR cao),
  "Speaker lost after fine-tuning", và "Monotone output, emotion loss". LR mặc định 2e-5 bị coi là quá cao với bản 1.7B;
  cộng đồng dùng 2e-6, chạy 3-5 epoch. — [instavar](https://instavar.com/research/tts/qwen3-tts-lora-fine-tuning)
- Higgs v3, ehabnegm (tiếng Ai Cập): lượt polish dùng 7.952 dòng, trong đó 2.000 là rehearsal, chạy 700 step với LR
  3e-5. Dev loss đi ngang từ step 400. — [model card](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon)
- Higgs v3, tuanh123789: ví dụ LoRA r16/α32, LR 2e-5, 3 epoch, batch 4×8. — [README](https://github.com/tuanh123789/Higgs-tts-3-finetune)
- Higgs v3 Telugu (BNarayanaReddy): đặt tên repo theo epoch (`e5-lora-epoch_6`, `epoch_9`, `e4-lora-avg`), tức là họ lưu
  nhiều checkpoint rồi chọn hoặc lấy trung bình. Card không ghi số phút dữ liệu hay chỉ số. —
  [HF repo](https://huggingface.co/BNarayanaReddy/higgs-telugu-e5-lora-epoch_9)
- Amazon: dựng giọng biểu cảm "with as little as 15 minutes of such recordings" của người đích, nhờ thêm dữ liệu voice
  conversion. — [arXiv 2011.05707](https://arxiv.org/abs/2011.05707)
- Llasa: README phần finetune chỉ nói có hai cách online và offline, phù hợp "single or multi-speaker, emotion" và không
  ghi số phút. Số phút: not found. — [LLaSA_training/finetune](https://github.com/zhenye234/LLaSA_training/blob/main/finetune/README.md)
- Spark-TTS: README còn để việc chưa làm "Release the training code". Hướng dẫn chính thức về số phút: not found. —
  [Spark-TTS README](https://github.com/SparkAudio/Spark-TTS)
- CosyVoice: tài liệu Aliyun chỉ nói SFT dành cho "multiple recordings or hours of audio" của một người, và dữ liệu nhiều
  người trộn lẫn làm giảm độ giống. Không có con số tối thiểu (not found). —
  [Aliyun Model Studio](https://help.aliyun.com/en/model-studio/fine-tune-speech-synthesis-model-by-api)
- NVTTS fine-tune CosyVoice-300M (chỉ phần LM) với LR hằng 1e-5, 25 epoch, trên khoảng 3.642 mẫu. —
  [arXiv 2507.13155](https://arxiv.org/html/2507.13155)

### Suy luận
- Với 2,4 giờ (khoảng 1.000-1.500 câu), một epoch ở batch hiệu dụng 16 là khoảng 60-90 step. Cấu hình kiểu ehabnegm
  (LR 3e-5, 500-1.000 step) tương đương 6-12 epoch, nhiều hơn mức "1 epoch" mà đội Orpheus khuyên. Nên lưu checkpoint
  mỗi 100 step rồi chọn bằng SIM, CER và tai, giống cách repo Telugu lưu theo epoch.
- Dấu hiệu dừng: dev loss đi ngang hoặc tăng; CER trên câu ngoài tập train tăng; xuất hiện câu nói không dừng; khoảng
  cách F0 std giữa câu `expressive_high` và `expressive_low` co lại (model đang trung bình hoá).

## 2. Trộn hai nguồn "cùng người nói" khác phong cách/âm sắc

### Takeaway
Trộn hai nguồn mà không gắn nhãn thì model học trung bình của cả hai, hoặc gắn nhầm phong cách vào danh tính người nói.
Các bộ dữ liệu nhiều phong cách đều gắn nhãn phong cách rời rạc cho từng câu: Expresso có 8 kiểu đọc và 26 kiểu
ứng khẩu, EmoV-DB có 5 cảm xúc. Higgs có sẵn token phong cách, nên dùng chúng làm nhãn là hợp lý. Đặt reference group
thế nào thì phải dựa vào số đo âm sắc.

### Cited Findings
- Natiq: "Single-speaker training overfit… failed voice cloning because the model conflated dialect with speaker
  identity". — [Natiq article](https://natiq.studio/articles/natiq-v1-algerian-ai-speech-model-en/)
- CosyVoice SFT: dữ liệu phải của một người nói, trộn nhiều người làm giảm độ giống giọng. —
  [Aliyun](https://help.aliyun.com/en/model-studio/fine-tune-speech-synthesis-model-by-api)
- Higgs: reference lấy từ MỘT clip KHÁC trong cùng `ref_group`. Comment trong code cảnh báo rằng gộp nhiều giọng vào một
  group phẳng "would… train the model to ignore the reference entirely". —
  [ehabnegm train.py](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon/blob/main/training/v3/code/train.py)
- Higgs có các token `<|prosody:expressive_high|>`, `<|prosody:expressive_low|>` và nhóm emotion, style, sfx.
  `expressive_*` thuộc loại "sentence-level", đặt ở đầu câu. —
  [tokenizer.json](https://huggingface.co/bosonai/higgs-tts-3-4b/resolve/main/tokenizer.json),
  [PROMPTING.md](https://huggingface.co/bosonai/higgs-tts-3-4b/blob/main/PROMPTING.md)
- Fine-tune Telugu "single-speaker" ghi `{"speakers": ["pavani","ekta","kurzgesagt"], "serve_tags":
  ["<|prosody:expressive_high|>"]}` và có file `speaker_embedding.pt`. Bản e4 chỉ có `["pavani"]`, cùng serve tag. Card
  không giải thích cách họ gắn tag lúc train. —
  [e5 tags_spec](https://huggingface.co/BNarayanaReddy/higgs-telugu-e5-lora-epoch_9/resolve/main/tags_spec.json),
  [e4 tags_spec](https://huggingface.co/BNarayanaReddy/higgs-telugu-e4-lora-final/resolve/main/tags_spec.json)
- Expresso: 4 người nói. 8 kiểu đọc (default, confused, enunciated, happy, laughing, narration, sad, whisper) và 26 kiểu
  ứng khẩu (có non_verbal, sarcastic, sleepy…). Tổng khoảng 40-46 giờ. Mỗi kiểu là một nhãn phân loại. —
  [Expresso page](https://speechbot.github.io/expresso/), [arXiv 2308.05725](https://arxiv.org/abs/2308.05725)
- EmoV-DB: 4 người nói, 5 kiểu (Neutral, Sleepy, Angry, Disgusted, Amused). Âm không lời trong câu không có nhãn riêng,
  chỉ tách được bằng MFA (`sil`/`spn`). — [OpenSLR 115](https://www.openslr.org/115/), [numediart/emov-db](https://github.com/numediart/emov-db)
- Amazon chuyển dữ liệu biểu cảm của người khác sang giọng đích bằng VC, train chung với dữ liệu đích, rồi fine-tune
  trên dữ liệu đích. — [arXiv 2011.05707](https://arxiv.org/abs/2011.05707); nhóm này có bài chuyển phong cách liên
  người nói, giả định có dữ liệu trung tính của người đích cộng dữ liệu biểu cảm của người khác:
  [arXiv 2202.05083](https://arxiv.org/pdf/2202.05083)
- IndexTTS2 tách cảm xúc khỏi âm sắc bằng GRL kèm bộ phân loại người nói. Mình chỉ đọc qua tóm tắt, chưa đọc bài gốc. —
  [arXiv 2506.21619](https://arxiv.org/abs/2506.21619)

### Suy luận (thiết kế cho Vy)
- **Bước 0, đo trước:** tính cosine WavLM-SV/ECAPA cho ba loại cặp: EL với EL, Vbee với Vbee, và EL với Vbee.
  - Nếu EL-Vbee gần bằng Vbee-Vbee (chênh dưới khoảng 0,05), coi là một người: dùng chung một `ref_group` và phân biệt
    phong cách bằng tag `expressive_high` (EL) và `expressive_low` (Vbee).
  - Nếu EL lệch rõ, có hai cách:
    - (i) Hai `ref_group` riêng, không ghép chéo. Lúc dùng: reference là Vbee, thêm tag `expressive_high`. Rủi ro: model
      học rằng ref Vbee luôn đi với giọng phẳng, nên tag có thể yếu.
    - (ii) Đưa EL về âm sắc Vy bằng VC trước khi train, theo cách của Amazon. Theo `voice-tuning.md`, Seed-VC v1 giữ
      nguyên giọng Bắc và v2 làm nát tiếng Việt, nên phải thử A/B trước.
- **Đừng** ghép ref Vbee với target EL khi hai bên lệch âm sắc: làm vậy là dạy model "nghe ref Vy thì nói bằng âm sắc EL".
- Dùng tag có sẵn trong vocab, không thêm token mới. Như vậy tag đã có embedding sẵn và LoRA chỉ phải học phần nghĩa mới
  của nó với giọng Vy.

## 3. Train TTS bằng output của một TTS khác (chưng cất)

### Takeaway
Các rủi ro đã được ghi nhận: prosody bị nén lại (Synthetic Erosion), độ giống giọng giảm nhẹ, codebook bị dùng kém,
nhiễu và tạp âm của mô hình gốc được học theo. Lợi ích đã được ghi nhận là phát âm ổn định hơn. Tỉ lệ tối ưu tuỳ bộ dữ
liệu; một nghiên cứu cho đỉnh ở khoảng 50% dữ liệu tổng hợp.

### Cited Findings
- Orpheus: "I recommend not using synthetic data for training as it produces worse results when you try to finetune
  specific voices, probably because synthetic voices lack diversity and map to the same set of tokens… (i.e. lead to
  poor codebook utilisation)". — [Orpheus README](https://github.com/canopyai/Orpheus-TTS)
- arXiv 2605.27383, tiếng Thái, giữ 300 h dữ liệu thật và tăng dần phần tổng hợp:
  - Tỉ lệ tổng hợp 50%: WER 47,0%, Hp 10,506, NMOS 4,51.
  - Tỉ lệ 80%: WER 38,9%, NMOS 3,61, tỉ lệ lặp 6,51%.
  - Tỉ lệ 100%: WER 36,2%, NMOS 3,08, tỉ lệ lặp 9,83%.
  - Bài gọi là "Synthetic Erosion" và chọn khoảng 50% là cân bằng nhất. Mẫu có Hp cao có F0 std 42,6 Hz, mẫu Hp thấp
    35,8 Hz.
  - Nguồn: [arXiv 2605.27383](https://arxiv.org/html/2605.27383v1)
- arXiv 2512.17356 (Matcha-TTS) train 100% bằng XTTS-v2:
  - WER tốt hơn dữ liệu thật (3,49 so với 4,43).
  - SIM ngoài miền giảm nhẹ (0,338 so với 0,342), thấp hơn hẳn chính XTTS-v2 (0,404 so với 0,544).
  - SNR dưới 30 dB làm giảm chất lượng rõ; dữ liệu nhiễu chỉ vô hại khi chiếm ≤0,1%.
  - Văn phong đọc chuẩn hoá cho WER và SIM tốt nhất.
  - Nguồn: [arXiv 2512.17356](https://arxiv.org/html/2512.17356v1)
- Shumailov et al., Nature 2024: train lặp trên dữ liệu tổng hợp làm mất phần "đuôi" phân phối. — [PubMed 39048682](https://pubmed.ncbi.nlm.nih.gov/39048682/)
- Amazon dùng dữ liệu tổng hợp (VC) để tăng cường, rồi fine-tune lại trên dữ liệu đích. — [arXiv 2011.05707](https://arxiv.org/abs/2011.05707)
- Pháp lý: ElevenLabs cấm dùng Output để train. — [use policy](https://elevenlabs.io/use-policy)

### Suy luận
- Ở đây không có "dữ liệu thật" để neo, vì Vbee cũng là TTS. Có ba cách giảm rủi ro.
  - (a) Đa dạng văn bản tối đa: không lặp câu, phủ đủ thanh điệu và vần; bài 2512.17356 cho thấy dùng lại nhiều câu làm
    giảm độ phủ âm vị.
  - (b) Với EL, giữ nhiều mẫu ở nhiều mức stability/temperature, để không phải lần nào cũng là cùng một kiểu đọc.
  - (c) Tỉ lệ khởi điểm: EL biểu cảm 45-50%, Vbee 35-40%, rehearsal Higgs 10-20%.
- Không nên polish lần cuối chỉ bằng Vbee như bước "fine-tune trên dữ liệu đích" của Amazon, vì Vbee phẳng và sẽ xoá
  biểu cảm.

## 4. Giữ tag điều khiển và âm không lời sau fine-tune

### Takeaway
Chưa có số liệu công khai nào về tỉ lệ rehearsal giữ được tag của Higgs. Có ba thực hành tương tự:
- Gắn tag thẳng vào transcript đúng chỗ âm xảy ra (Orpheus/Unsloth, NVTTS).
- Trộn khoảng 25% dữ liệu rehearsal (ehabnegm).
- Fine-tune có chọn lọc để giảm quên (CSP-FT).

### Cited Findings
- Unsloth/Orpheus: tag nằm trong ngoặc nhọn, được coi là special token, đặt đúng chỗ trong câu, ví dụ "I missed you
  <laugh> so much!". Nếu dữ liệu chưa có tag thì "manually annotate the transcripts where the audio contains those
  expressions". — [Unsloth](https://unsloth.ai/docs/basics/text-to-speech-tts-fine-tuning)
- Orpheus hỗ trợ `<laugh> <chuckle> <sigh> <cough> <sniffle> <groan> <yawn> <gasp>`. — [README](https://github.com/canopyai/Orpheus-TTS)
- Dia có `(laughs) (sighs) (coughs) (clears throat) (gasps) (mumbles)`. Cách gắn nhãn dữ liệu train của Dia: not found. —
  [Dia-1.6B card](https://huggingface.co/nari-labs/Dia-1.6B)
- Sesame CSM: các bộ fine-tune cộng đồng không đề cập tag không lời (not found). — [knottwill/sesame-finetune](https://github.com/knottwill/sesame-finetune)
- NVTTS (17 h): quy trình gắn nhãn gồm các bước sau.
  - BEATs phát hiện 10 loại âm không lời, ngưỡng 0,1, để hạn chế bỏ sót.
  - MFA căn transcript với audio, rồi đặt tag theo mốc thời gian.
  - Ba người gắn nhãn sửa trên Argilla; token nào có trong ít nhất 2/3 bản thì được giữ.
  - Bài không đo độ chính xác vị trí tag.
  - Kết quả fine-tune CosyVoice-300M: Laugh J 0,23 so với 0,15 của CosyVoice2; SIM 0,89 so với 0,85.
  - Nguồn: [arXiv 2507.13155](https://arxiv.org/html/2507.13155)
- Higgs: emotion, style, speed, pitch, expressive "at the start of the sentence". sfx và pause đặt trong câu. sfx phải
  viết `<|sfx:laughter|>Haha,` (theo sau là từ tượng thanh, không có dấu cách). "Only the tags below are recognized —
  anything else degrades output or gets read literally". —
  [PROMPTING.md](https://huggingface.co/bosonai/higgs-tts-3-4b/blob/main/PROMPTING.md)
- Higgs base: thiếu từ tượng thanh sau tag sfx thì tag không có tác dụng ([HF #11](https://huggingface.co/bosonai/higgs-tts-3-4b/discussions/11)).
  Emotion tag làm lệch âm sắc khi clone, ví dụ `anger` cho "+7.62 semitones, timbre drift ≈ 21.3%"
  ([HF #20](https://huggingface.co/bosonai/higgs-tts-3-4b/discussions/20)).
- Rehearsal: 2.000/7.952 (khoảng 25%) để "keep general quality". — [ehabnegm](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon)
- CSP-FT (arXiv 2501.14273): fine-tune toàn bộ trên ít dữ liệu gây quên và làm giảm độ chính xác phát âm. Chỉ tune hai
  layer (khoảng 8% tham số) thì đạt bằng hoặc hơn full FT và "significantly" giảm quên; abstract không có con số. —
  [arXiv 2501.14273](https://arxiv.org/abs/2501.14273)
- Qwen3-TTS LoRA: một triệu chứng phổ biến là "Monotone output, emotion loss". — [instavar](https://instavar.com/research/tts/qwen3-tts-lora-fine-tuning)

### Suy luận
- **Bảng đổi tag EL sang Higgs:**
  - `[laughs]` thành `<|sfx:laughter|>Haha`, đặt đúng chỗ.
  - `[sighs]` thành `<|sfx:sigh|>` kèm từ tượng thanh ("Haizz").
  - `[whispers]` thành `<|style:whispering|>`, đặt ở đầu câu.
  - `[excited]` thành `<|emotion:enthusiasm|>` hoặc `<|emotion:elation|>`.
  - Tag EL nào không có tag Higgs tương ứng thì bỏ tag nhưng giữ audio. Có thể tách câu nếu vùng có tag chỉ là một phần
    của câu.
- **Kiểm EL có thật sự cười hay thở dài không:** EL đôi khi bỏ qua tag. Dùng một bộ phát hiện sự kiện như BEATs/CLAP
  hoặc nghe tay; câu có tag mà không có sự kiện thì xoá tag, để model không học tag rỗng.
- Rehearsal (c): sinh bằng Higgs base với ref Vy, phủ đủ 45 tag mỗi tag vài câu. Chỉ giữ câu có SIM với Vy ≥ ngưỡng của
  chính tập Vbee và có sự kiện đúng tag. Mục đích là giữ cách hiểu tag; vì âm sắc của (c) là âm sắc zero-shot bị chê, giữ
  ở 10-20%.
- Đánh giá tag (giữ tag hay mất tag): với 45 tag, mỗi tag 5 câu, chạy trên model base và model fine-tune, đếm tỉ lệ thực
  hiện đúng.

## 5. Độ dài clip

### Takeaway
Target 2-20 giây là vùng mà các bộ dữ liệu lớn và các bản fine-tune Higgs đều dùng. Câu dài hơn giới hạn thì bỏ, không
cắt cụt. Reference ngắn (5-6 s) và là câu khác của cùng người nói. Chưa có thí nghiệm có kiểm soát nào so trực tiếp giới
hạn 12 s với 19 s (not found).

### Cited Findings
- Higgs ehabnegm: `--tgt_max_frames 480` (19,2 s), `--ref_max_frames 150` (6 s), `--max_seq 1500`. Nếu chuỗi quá dài thì
  bỏ ref; vẫn quá dài thì bỏ mẫu, vì cắt cụt "teaches the model to rush and skip near the end". Không bao giờ dùng chính
  clip làm ref của nó, vì model sẽ "simply copy it". —
  [train.py](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon/blob/main/training/v3/code/train.py)
- ehabnegm khuyên lúc inference: tách câu dài hơn khoảng 28 từ. — [model card](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon)
- Higgs base: context 8.192 token, 25 frame/s. — [HF card](https://huggingface.co/bosonai/higgs-tts-3-4b)
- HiFiTTS-2: câu tối đa 20 s, context 5 s, "context and target audio are distinct utterances from the same speaker". —
  [arXiv 2506.04152](https://arxiv.org/html/2506.04152v1)
- Emilia: gộp đoạn VAD thành câu 3-30 s. — [arXiv 2407.05361v3](https://arxiv.org/html/2407.05361v3)
- Natiq: reference lúc inference 2-20 s, kèm transcript. — [Natiq card](https://huggingface.co/Natiq-Studio/Natiq-dz-ARG)
- Model train trên câu đơn thì yếu khi đọc dài, vì không có ngữ cảnh rộng hơn câu và không có tín hiệu chỗ ngừng. Mình
  chỉ thấy qua tóm tắt tìm kiếm, chưa đọc bài gốc. — [Interspeech 2024 lai24b](https://www.isca-archive.org/interspeech_2024/lai24b_interspeech.pdf)

### Suy luận
- Clip Vbee hiện dài 2,4-15 s là ổn. Với EL, đừng cắt hết về một câu: giữ khoảng 20-30% clip 12-19 s gồm hai, ba câu nối
  nhau có khoảng nghỉ thật, để model học nhịp nghỉ liên câu (chủ kênh quen nghỉ 0,25 s sau dấu chấm). Bỏ clip dài hơn
  19,2 s chứ không cắt.
- Ngưỡng dưới khoảng 1,5-2 s; câu một chữ hay dễ bị nuốt (`voice-tuning.md` ghi Vbee nuốt câu ≤4 từ).
- Reference 3-6 s, lấy ngẫu nhiên từ clip khác trong cùng group, đổi mỗi epoch. Nên có ref trung tính (Vbee) cho cả target
  EL nếu âm sắc khớp; xem mục 2.

## 6. QC dữ liệu

### Cited Findings
- Emilia:
  - 24 kHz, mono, 16-bit, chuẩn về -20 dBFS với mức chỉnh giới hạn trong ±3 dB.
  - DNSMOS P.835 OVRL "higher than 3.0".
  - Whisper LID ≥80%.
  - Bỏ câu có thời lượng mỗi ký tự nằm ngoài 1,5×IQR.
  - Nguồn: [arXiv 2407.05361v3](https://arxiv.org/html/2407.05361v3)
- HiFiTTS-2: bỏ triplet có CER target >3%, hoặc cosine context-target <0,6 (TitaNet-Small). — [arXiv 2506.04152](https://arxiv.org/html/2506.04152v1)
- ehabnegm `synth_qc_trust.py`: bỏ câu có tỉ lệ giây/ký tự "> 1.35x or < 0.6x the set's median". —
  [training/README.md](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon/blob/main/training/README.md)
- arXiv 2512.17356: SNR <30 dB làm giảm chất lượng; dữ liệu nhiễu ≤0,1% thì vô hại; reverb cũng làm giảm. —
  [arXiv 2512.17356](https://arxiv.org/html/2512.17356v1)
- WavLM-base-plus-sv: ví dụ dùng ngưỡng cosine 0,86 cho "same speaker", kèm lưu ý "the optimal threshold is
  dataset-dependent"; input 16 kHz. — [HF card](https://huggingface.co/microsoft/wavlm-base-plus-sv)
- SpeechBrain ECAPA: EER 0,80% trên VoxCeleb1-test; card không nêu ngưỡng. — [HF card](https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb)
- Codec Higgs (higgs-audio-v2-tokenizer) chạy ở 24 kHz. — [ehabnegm README](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon/blob/main/training/README.md)
- Unsloth/Orpheus cũng yêu cầu 24 kHz. — [Unsloth](https://unsloth.ai/docs/basics/text-to-speech-tts-fine-tuning)
- Ngưỡng cắt khoảng lặng đầu/cuối của các recipe lớn: not found.

### Suy luận (quy trình cho Vy)
1. Resample về 24 kHz mono, chuẩn loudness (-20 dBFS ±3 hoặc theo LUFS), cắt khoảng lặng đầu/cuối còn khoảng 0,1-0,2 s
   (ngưỡng tự chọn, không có nguồn).
2. Whisper-large-v3 hoặc PhoWhisper so với transcript gốc: giữ CER ≤3%. Câu có tag Higgs thì bỏ tag và từ tượng thanh
   trước khi tính.
3. Lấy tâm embedding (WavLM-SV/ECAPA) của tập Vbee; bỏ clip EL hay rehearsal có cosine tới tâm thấp hơn phân vị 5% của
   chính Vbee. Không dùng ngưỡng tuyệt đối 0,6 hay 0,86 vì ngưỡng phụ thuộc model.
4. DNSMOS OVRL >3,0 (audio TTS sạch thường vượt dễ; mục đích là bắt clip lỗi).
5. Tỉ lệ giây/ký tự trong 0,6-1,35 lần trung vị của từng nguồn, để bắt câu bị nuốt chữ hay kéo dài.
6. Lưu số đo của từng clip trong manifest (`source`, `ref_group`, `style_tag`, `cer`, `sim`, `dnsmos`) như HiFiTTS-2.

## 7. Đánh giá

### Cited Findings
- seed-tts-eval: SIM bằng "WavLM-large fine-tuned on the speaker verification task" (`wavlm_large_finetune.pth`); WER
  tiếng Anh bằng Whisper-large-v3, tiếng Trung bằng Paraformer-zh. — [seed-tts-eval](https://github.com/BytedanceSpeech/seed-tts-eval)
- HiFiTTS-2 dùng TitaNet-Small cho SIM. — [arXiv 2506.04152](https://arxiv.org/html/2506.04152v1)
- PhoWhisper: ASR tiếng Việt của VinAI. — [HF vinai/PhoWhisper-large](https://huggingface.co/vinai/PhoWhisper-large)
- NVTTS đo âm không lời bằng chỉ số Jaccard theo loại (Breath, Laugh, Cough), kèm SIM-o, WER và người nghe chọn. Bài gọi
  là "Jaccard distance" nhưng bảng ghi "↑", nên ký hiệu hơi mập mờ. — [arXiv 2507.13155](https://arxiv.org/html/2507.13155)
- emotion2vec-similarity không đáng tin: kiểm tra triplet thường rơi ≤50%, khớp người nghe 52-65%, điểm thô dồn trong
  0,92-0,98. Bài vẫn coi người nghe là "gold standard". — [arXiv 2604.26347](https://arxiv.org/html/2604.26347v2)
- F0 std có thể dùng làm số đo phụ cho độ biểu cảm (42,6 Hz so với 35,8 Hz giữa hai nhóm mẫu). — [arXiv 2605.27383](https://arxiv.org/html/2605.27383v1)
- Chỉ số prosody truyền thống (F0-RMSE, tương quan pitch) cần câu tham chiếu và tương quan kém với cảm nhận của người. —
  [arXiv 2509.20485](https://arxiv.org/html/2509.20485v2)

### Suy luận (bộ đánh giá cho Vy)
- **Âm sắc:** dùng 50 câu ngoài tập train.
  - SIM-o là cosine giữa câu gen và câu Vbee thật cùng nội dung, bằng WavLM-large-SV. Báo kèm ECAPA để có hai model.
  - Mốc trần: cosine Vbee-Vbee giữa hai câu khác nhau.
  - Mốc sàn: zero-shot hiện tại.
  - Vì chủ kênh nghe ra lệch "contour", nên đo thêm khoảng cách đường F0 đã chuẩn hoá theo âm tiết (DTW trên log-F0)
    giữa câu gen và câu Vbee cùng nội dung. Chỉ số này tự đề xuất, không có nguồn.
- **Biểu cảm:** so cùng một câu với tag `expressive_high` và `expressive_low`. Đo F0 std, dải F0 (P95-P5), độ lệch năng
  lượng, tốc độ âm tiết; khoảng cách giữa hai tag phải giữ hoặc tăng so với model base. Tỉ lệ tag sfx/style thực hiện
  đúng đo bằng BEATs hoặc nghe tay.
- **Chữ:** CER bằng PhoWhisper hoặc whisper-large-v3; đếm câu nói không dừng hay lặp.
- **Cổng cuối:** chủ kênh nghe A/B mù gồm EL, zero-shot và các checkpoint (theo `voice-tuning.md`).

## Gaps
- Chưa có bản fine-tune Higgs v3 nào công bố tỉ lệ giữ tag, SIM, hay số phút dữ liệu tối thiểu cho một giọng.
- Chưa có thí nghiệm so giới hạn 12 s với 19 s.
- Chưa có ngưỡng cosine chuẩn cho WavLM-large-SV dùng để lọc dữ liệu; phải tự hiệu chỉnh theo phân phối Vbee-Vbee.
- Điều khoản Vbee về việc dùng output để train: chưa kiểm.
- Số phút tối thiểu chính thức cho Llasa, CosyVoice, Spark-TTS: not found.
