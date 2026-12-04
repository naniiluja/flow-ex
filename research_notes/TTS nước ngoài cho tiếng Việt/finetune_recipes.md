# Fine-tune mô hình TTS nước ngoài sang tiếng Việt và sang một giọng riêng (tình hình tháng 11/2026)

Ghi chú nghiên cứu cho người viết báo cáo. Mục tiêu: một giọng nữ trẻ miền Nam đọc dài cho YouTube, dựng từ một mô hình gốc nước ngoài; so sánh với VieNeu-TTS LoRA (báo cáo trước đã chọn làm điểm xuất phát sạch). Không dùng tài liệu của Vbee.

## Câu 1: Mô hình nước ngoài nào đã có bản fine-tune tiếng Việt công khai

### Takeaway
Bản Việt hoá có thật cho F5-TTS (nhiều bản, mạnh nhất), XTTS-v2 (viXTTS), Spark-TTS, Kokoro, IndexTTS2, VoxCPM 1.5/2 và Dia; KHÔNG tìm thấy bản Việt cho Orpheus, Higgs Audio hay CosyVoice3. Gần như mọi bản Việt chất lượng cao đều mang giấy phép phi thương mại, vì dữ liệu (viVoice, VLSP, PhoAudiobook) hoặc chính trọng số gốc (F5-TTS, XTTS, Spark) là phi thương mại. Các nhánh có giấy phép thương mại sạch: Kokoro-Vietnamese (Apache-2.0), VoxCPM2 (Apache-2.0, đã có tiếng Việt sẵn), CosyVoice2/3 (Apache-2.0 nhưng chưa có tiếng Việt).

### Cited Findings
**F5-TTS (flow matching, ~336M tham số)**
- hynt/F5-TTS-Vietnamese-ViVoice: fine-tune từ F5-TTS_Base trên 1.000 giờ (viVoice + VLSP 2021/2022/2023); tách nhạc bằng Demucs, bỏ clip <1 s hoặc >30 s, lọc transcript bằng ASR của Zalo-AI; train trên MỘT RTX 3090, batch 3.200 frame, khoảng 1,5 tháng; văn bản viết thường, giữ dấu câu; giấy phép CC-BY-NC-SA-4.0, không báo WER/MOS — [HF hynt/F5-TTS-Vietnamese-ViVoice](https://huggingface.co/hynt/F5-TTS-Vietnamese-ViVoice)
- hynt/F5-TTS-Vietnamese-100h: thực chất 150 giờ, một RTX 3090, batch 3.200 frame, dừng ở 500.000 bước — [HF hynt/F5-TTS-Vietnamese-100h](https://huggingface.co/hynt/F5-TTS-Vietnamese-100h)
- Repo pipeline nguyenthienhy/F5-TTS-Vietnamese (MIT): bước mở rộng vocab (`check_vocab_pretrained.py`, `extend_embedding_pretrained.py` thêm ký tự tiếng Việt còn thiếu rồi nới embedding), trích feature, `fine_tuning.sh`; tác giả nói ~100 giờ thường đủ cho một số giọng cụ thể, ~1.000 giờ để clone tốt nhiều giọng; dữ liệu nhiều giờ với transcript chính xác giảm WER và "hallucination"; ref clip <10 s; không có số GPU/thời gian; hàm `chunk_text` gộp mảnh <4 từ, nhóm ~20 từ mỗi đoạn — [GitHub nguyenthienhy/F5-TTS-Vietnamese](https://github.com/nguyenthienhy/F5-TTS-Vietnamese)
- erax-ai/EraX-Smile-Female-F5-V1.0: >800.000 mẫu gồm dữ liệu công khai + 500 giờ dữ liệu riêng; ~420.000 bước sau "gần một tuần"; chuẩn hoá bằng Vinorm `TTSnorm`; lỗi đã biết: khoảng nghỉ trong ref audio bị chép sang output; giấy phép CC-BY-NC-4.0 và base F5 train trên Emilia (BY-NC) — [HF EraX-Smile-Female-F5](https://huggingface.co/erax-ai/EraX-Smile-Female-F5-V1.0)
- Các bản khác: danhtran2mind/Vi-F5-TTS (MIT cho code, train trên vin100h-preprocessed-v2), coutMinh/f5tts-vietnamese-finetuned, ticchien (71.000 bước, 24 kHz, 100 mel) — [GitHub danhtran2mind/Vi-F5-TTS](https://github.com/danhtran2mind/Vi-F5-TTS); [HF coutMinh](https://huggingface.co/coutMinh/f5tts-vietnamese-finetuned); [HF ticchien](https://huggingface.co/ticchien/F5-TTS-Vietnamese-Test)
- Trọng số gốc F5-TTS (F5TTS_v1_Base, F5TTS_Base, E2TTS_Base) là CC-BY-NC vì dữ liệu Emilia; OpenF5-TTS-Base là bản Apache-2.0 train trên dữ liệu giấy phép mở nhưng kém hơn và còn alpha — [GitHub SWivid/F5-TTS](https://github.com/swivid/f5-tts); [HF OpenF5-TTS-Base](https://huggingface.co/mrfakename/OpenF5-TTS-Base)

**XTTS-v2 (Coqui)**
- capleaf/viXTTS: fine-tune XTTS-v2.0.3, mở rộng tokenizer, train trên viVoice; clone từ 6 s; hạn chế: kém với câu <10 từ (âm cuối lạ); giấy phép Coqui Public Model License (phi thương mại) — [HF capleaf/viXTTS](https://huggingface.co/capleaf/viXTTS)
- Bài "Zero-Shot TTS for Vietnamese" (ACL 2025, arXiv 2506.01322): XTTS-v2 fine-tune trên PhoAudiobook (1 A100-40GB, lr 5e-6, batch 4, 18 epoch) đạt WER 4,16 (PAB-S) / 4,31 (PAB-U) / 8,32 (viVoice) so với viXTTS 4,23 / 5,17 / 12,54; cả hai WER 37,81 trên VIVOS (câu ngắn); VALL-E (8 A100) WER 12,90-24,96, VoiceCraft (4 A100, 16 epoch) 7,53-21,70; audio thật 0,83-5,14. Mô hình kiểu XTTS "thường sinh lời thừa, lan man ở cuối" với câu ngắn, tác giả cho là do kiến trúc — [arXiv 2506.01322](https://arxiv.org/html/2506.01322v1)
- Bản XTTS chuẩn không có tiền xử lý `vi`; bản fork VietXTTS viết thường, gộp khoảng trắng rồi mã hoá với `[vi]` — [ebook2audiobook PR #2088](https://github.com/DrewThomasson/ebook2audiobook/pull/2088)

**Spark-TTS (0.5B, LLM + BiCodec)**
- DragonLineageAI/Vi-SparkTTS-0.5B: train trên viVoice, không báo số giờ/compute/metric; giấy phép CC-BY-NC-ND-4.0; repo finetune tuanh123789/Spark-TTS-finetune — [HF Vi-SparkTTS-0.5B](https://huggingface.co/DragonLineageAI/Vi-SparkTTS-0.5B)
- Trọng số Spark-TTS-0.5B gốc là CC-BY-NC-SA-4.0 (code Apache-2.0) — nguồn bên thứ ba, chưa đối chiếu card gốc: [yaps.ai](https://www.yaps.ai/blog/best-local-tts-models); [cartesia.ai](https://www.cartesia.ai/learn/open-source-tts)

**Kokoro (82M, StyleTTS2)**
- contextboxai/Kokoro-Vietnamese: Apache-2.0, có checkpoint PyTorch + ONNX + nhiều voicepack (vd `diem_trinh`), G2P bằng `vig2p`; card không nêu dữ liệu, giờ, compute, metric — [HF contextboxai/Kokoro-Vietnamese](https://huggingface.co/contextboxai/Kokoro-Vietnamese)
- Một người đóng góp báo WER 1,03%, RTFx 52,68 trên tách tiếng Việt của minimax_eval; nói voicepack lấy từ tập LarVoice; KHÔNG phải kết quả chính thức của leaderboard — [open-tts-leaderboard issue #31](https://github.com/huggingface/open-tts-leaderboard/issues/31)
- Repo gốc hexgrad không có tiếng Việt ("chưa có dữ liệu tiếng Việt") — [hexgrad/kokoro issue #153](https://github.com/hexgrad/kokoro/issues/153)

**IndexTTS2**
- iamdinhthuan/index-tts-finetune-vietnamese + HF dinhthuan/index-tts-2-vietnamese: pipeline đầy đủ (manifest JSONL, train/mở rộng tokenizer SentencePiece, trích feature semantic/acoustic/emotion, fine-tune GPT `train_gpt_v2.py`) — [GitHub](https://github.com/iamdinhthuan/index-tts-finetune-vietnamese); [HF](https://huggingface.co/dinhthuan/index-tts-2-vietnamese)
- Repo instavar so sánh: IndexTTS2 full SFT "production-ready (step 14000)" cho một giọng; CosyVoice3 LoRA trên GPU 24 GB "chưa khớp chất lượng đọc dài" — [GitHub instavar/cosyvoice3-lora-finetuning](https://github.com/instavar/cosyvoice3-lora-finetuning)

**VoxCPM / CosyVoice / Orpheus / Higgs / Dia**
- VoxCPM2 (2B, 48 kHz, Apache-2.0, "free for commercial use"): tiếng Việt nằm trong 30 ngôn ngữ có sẵn; LoRA hoặc full SFT với 5-10 phút audio; ~8 GB VRAM; card không báo WER tiếng Việt và nói chất lượng khác nhau theo ngôn ngữ, đầu vào rất dài có thể bất ổn — [HF openbmb/VoxCPM2](https://huggingface.co/openbmb/VoxCPM2); [GitHub OpenBMB/VoxCPM](https://github.com/OpenBMB/VoxCPM)
- Mặc định LoRA của VoxCPM: r=32, alpha=32, 1.000 bước, lr 1e-4 — [GitHub timoncool/VoxCPM2_portable](https://github.com/timoncool/VoxCPM2_portable)
- JayLL13/VoxCPM-1.5-VN (fine-tune VoxCPM1.5); FrankLiuDundun LoRA r5 cho th/vi/id/ms/tl chỉ dùng 1,4 giờ tiếng Việt Common Voice 22, chính tác giả ghi "trượt kiểm thử", khuyên dùng bản r2 — [HF JayLL13/VoxCPM-1.5-VN](https://huggingface.co/JayLL13/VoxCPM-1.5-VN); [HF FrankLiuDundun/voxcpm-finetune-lora-r5](https://huggingface.co/FrankLiuDundun/voxcpm-finetune-lora-r5)
- CosyVoice2/3 Apache-2.0; CosyVoice3 hỗ trợ chính thức 9 ngôn ngữ, không có tiếng Việt — [GitHub FunAudioLLM/CosyVoice](https://github.com/QwenAudio/CosyVoice)
- Dia 1.6B có bản Việt cosrigel/dia-finetuning-vnese (gated, 44,1 kHz) — [GitHub TuananhCR/Dia-Finetuning-Vietnamese](https://github.com/TuananhCR/Dia-Finetuning-Vietnamese)
- Orpheus 3B (Llama, Apache-2.0) hỗ trợ LoRA/full FT qua Unsloth, dữ liệu một giọng chỉ cần cột text + audio — [Unsloth TTS guide](https://unsloth.ai/docs/basics/text-to-speech-tts-fine-tuning). Không tìm thấy bản Việt.
- Bài học từ tiếng Efik (thanh điệu): Orpheus fine-tune 50 epoch, lr 2e-5, batch 8 dễ hiểu hơn VITS/SpeechT5 nhưng giữ giọng "ngoại" kiểu nam châu Âu, hay mất thanh điệu, và nhiều mô hình nói vô nghĩa sau 20-30 s — [arXiv 2607.04515](https://arxiv.org/pdf/2607.04515)

**Mốc so sánh VieNeu-TTS**
- Tác giả nói v3 Turbo "train từ đầu", 10.000+ giờ song ngữ; repo Apache-2.0 (v4 đóng); LoRA một giọng cần 10-30 phút audio sạch, ~6 GB GPU; RTF 0,10 một câu trên GPU; chuẩn hoá + phiên âm bằng sea-g2p; không báo MOS/WER — [GitHub pnnbao97/VieNeu-TTS](https://github.com/pnnbao97/VieNeu-TTS)

### Inferences
- Với mục đích kênh YouTube có kiếm tiền, nhánh F5-TTS/XTTS/Spark Việt hoá công khai đều vướng NC; nếu chỉ dùng thử nội bộ thì hynt F5 1.000 giờ là bản Việt nước ngoài mạnh và được dùng nhiều nhất.
- Hai ứng viên nước ngoài sạch giấy phép nhất để so với VieNeu: VoxCPM2 (đã biết tiếng Việt, LoRA 5-10 phút, 8 GB) và Kokoro-Vietnamese (Apache, có G2P riêng). Cả hai chưa có số WER/MOS tiếng Việt độc lập.
- Số liệu WER duy nhất đáng tin để so là bảng PhoAudiobook (XTTS-v2 ~4,2-4,3% trên văn sách dài); dùng làm thước đo khi tự chấm bằng whisper.

### Gaps
- Không thấy WER/CER/MOS tiếng Việt cho hynt F5, Spark-Vi, VoxCPM-VN, IndexTTS2-VN, Kokoro-VN (ngoài một số báo từ cộng đồng).
- Không tìm thấy bản Việt cho Orpheus, Higgs Audio v2, CosyVoice3, Qwen3-TTS.
- Chưa xác minh giấy phép trọng số Spark-TTS trên card gốc SparkAudio; dữ liệu Kokoro-VN (LarVoice) chưa rõ nguồn và giấy phép.

## Câu 2: Lộ trình hai bước (dạy ngôn ngữ, rồi chỉnh một giọng) cần bao nhiêu giờ; LoRA hay full fine-tune

### Takeaway
Bước 1 (dạy tiếng Việt cho mô hình chưa biết tiếng Việt) trên thực tế cần ~100-1.000 giờ đa người đọc và vài tuần GPU; bước 2 (một giọng) cần từ 5-10 phút (VoxCPM2, VieNeu) tới 15-60 phút (F5) và lên tới vài giờ khi muốn chất lượng thu âm phòng thu. Nếu base đã biết tiếng Việt (VoxCPM2, hoặc checkpoint Việt hoá có sẵn), bỏ hẳn bước 1 và chỉ LoRA bước 2.

### Cited Findings
- Bước 1, số thật: hynt F5 dùng 150 giờ (500k bước) và 1.000 giờ (~1,5 tháng trên một RTX 3090) — [HF hynt 100h](https://huggingface.co/hynt/F5-TTS-Vietnamese-100h); [HF hynt ViVoice](https://huggingface.co/hynt/F5-TTS-Vietnamese-ViVoice)
- PhoAudiobook: 941 giờ, 735 người đọc, nâng lên 1.494 giờ bằng cách thêm clip ngắn; XTTS-v2 fine-tune trên 1 A100-40GB, 18 epoch — [arXiv 2506.01322](https://arxiv.org/html/2506.01322v1)
- Tác giả F5-Việt: ~100 giờ đủ cho giọng cụ thể; muốn clone nhiều giọng cần ~1.000 giờ — [GitHub nguyenthienhy](https://github.com/nguyenthienhy/F5-TTS-Vietnamese)
- Bước 1 bắt buộc mở rộng tokenizer/vocab cho ký tự có dấu (F5: extend embedding; XTTS: mở rộng tokenizer; IndexTTS2: train/mở rộng SentencePiece) — [GitHub nguyenthienhy](https://github.com/nguyenthienhy/F5-TTS-Vietnamese); [HF capleaf/viXTTS](https://huggingface.co/capleaf/viXTTS); [HF dinhthuan/index-tts-2-vietnamese](https://huggingface.co/dinhthuan/index-tts-2-vietnamese)
- Bước 2, số do nhà phát triển nêu: VoxCPM2 5-10 phút (LoRA khuyên dùng) — [HF VoxCPM2](https://huggingface.co/openbmb/VoxCPM2); VieNeu 10-30 phút — [GitHub VieNeu-TTS](https://github.com/pnnbao97/VieNeu-TTS); F5 "15-60 phút" là điểm ngọt (hướng dẫn bên thứ ba) — theo kết quả tìm kiếm về [instavar F5 guide](https://instavar.com/blog/ai-production-stack/F5_TTS_Fine_Tuning_Voice_Cloning_Guide); trong khi đó chính trang này khi đọc trực tiếp chỉ ghi run thật dùng 10.850 dòng, 1 epoch (~1.250 update, 100 warmup), LoRA r16/alpha16, lr 1e-4, trên RTX 3090 Ti 24 GB, adapter ~12 MB, và nói không có thí nghiệm quét lượng dữ liệu — [instavar F5 guide](https://instavar.com/blog/ai-production-stack/F5_TTS_Fine_Tuning_Voice_Cloning_Guide) (hai đọc mâu thuẫn; coi "15-60 phút" là chưa chắc)
- Hướng dẫn tổng quát: 1-5 giờ đủ clone cơ bản trên base mạnh, 5-20 giờ là mức tối thiểu cho fine-tune "tử tế" — [Universal TTS Guide](https://actepukc.github.io/Universal-TTS-Guide/); mâu thuẫn với con số phút của VoxCPM/VieNeu (đó là con số cho LoRA trên base đã biết ngôn ngữ).
- Baseten thử Qwen3-TTS: fine-tune 1,5 giờ không hơn rõ zero-shot về độ giống/MOS; lr >1e-5 làm hỏng giọng trên tập nhỏ — theo tóm tắt kết quả tìm kiếm của [Baseten blog](https://www.baseten.co/blog/fine-tuning-qwen3-tts-for-high-quality-voice-cloning) (fetch trực tiếp thất bại, chưa đọc nguyên văn)
- Quá train làm giọng đều đều trong khi loss vẫn giảm: so checkpoint trung gian trên cùng kịch bản giữ lại — [instavar F5 guide](https://instavar.com/blog/ai-production-stack/F5_TTS_Fine_Tuning_Voice_Cloning_Guide)
- LoRA vs full: Unsloth cho Orpheus 16-bit LoRA hoặc FFT — [Unsloth](https://unsloth.ai/docs/basics/text-to-speech-tts-fine-tuning); VoxCPM hỗ trợ cả hai, khuyên LoRA — [HF VoxCPM2](https://huggingface.co/openbmb/VoxCPM2); instavar báo CosyVoice3 LoRA chưa đạt đọc dài trong khi IndexTTS2 full SFT đạt "production-ready" ở bước 14.000 — [GitHub instavar](https://github.com/instavar/cosyvoice3-lora-finetuning)
- Cảnh báo kỹ thuật VoxCPM: trọng số LoRA và file config phải nạp cùng nhau, nếu không im lặng rơi về r=8 — [HF FrankLiuDundun r5](https://huggingface.co/FrankLiuDundun/voxcpm-finetune-lora-r5)

### Inferences
- Bước 1 do mình tự làm là việc tốn nhất và dễ hỏng nhất (vài trăm giờ dữ liệu sạch giấy phép không tồn tại cho tiếng Việt, xem Câu 3); thực tế một người làm nên chọn base đã biết tiếng Việt và chỉ làm bước 2.
- Thứ tự thử hợp lý: VoxCPM2 LoRA trên 10-30 phút giọng thuê, đo cùng bộ kịch bản với VieNeu LoRA cùng dữ liệu; chỉ khi cả hai chưa đạt mới thu thêm lên 1-3 giờ hoặc thử full SFT.
- Với đọc dài, LoRA nhỏ có thể không đủ (bằng chứng CosyVoice3); full SFT trên vài giờ là phương án dự phòng.

### Gaps
- Không có nghiên cứu nào đo đường cong chất lượng theo số phút dữ liệu một giọng cho tiếng Việt.
- Không tìm thấy thời gian train bước 2 (phút/giờ GPU) được công bố cho VoxCPM2, VieNeu hay F5 LoRA.

## Câu 3: Kho dữ liệu tiếng Việt và giấy phép (dùng thương mại được không)

### Takeaway
Hầu như mọi kho lớn đều phi thương mại hoặc chỉ cho nghiên cứu (viVoice, VIVOS, PhoAudiobook, VLSP, bộ ntt123 tổng hợp, có thể cả Bud500 và InfoRe). Rõ ràng dùng thương mại được chỉ có Common Voice tiếng Việt (CC0, quá nhỏ: ~5-17 giờ), VietBibleVox (CC-BY-SA, một giọng nam đọc Kinh Thánh) và VietMed-L (CC-BY-4.0, giọng y khoa). Vì vậy bước 1 "sạch giấy phép" gần như không làm được; giọng thuê thu âm có hợp đồng là dữ liệu sạch duy nhất cho bước 2.

### Cited Findings
- viVoice: >1.000 giờ, 887.772 mẫu từ 186 kênh YouTube; CC-BY-NC-SA-4.0, "chỉ cho nghiên cứu", gated — [HF capleaf/viVoice](https://huggingface.co/datasets/capleaf/viVoice)
- PhoAudiobook: 941 giờ/735 người đọc (1.494 giờ sau tăng cường); điều khoản riêng: chỉ nghiên cứu/giáo dục, cấm phân phối lại, phải trích bài ACL 2025 — [HF thivux/phoaudiobook](https://huggingface.co/datasets/thivux/phoaudiobook)
- PhoAudiobook có chuẩn hoá transcript (viết thường, thêm dấu câu, đọc số thành chữ bằng mbart-large-50 fine-tune), còn viVoice không chuẩn hoá — [arXiv 2506.01322](https://arxiv.org/pdf/2506.01322)
- VIVOS: 15 giờ, CC-BY-NC-SA-4.0, "chỉ cho mục đích học thuật" — [HF vivos](https://huggingface.co/datasets/Martha-987/vivos); [Kaggle VIVOS](https://www.kaggle.com/datasets/kynthesis/vivos-vietnamese-speech-corpus-for-asr)
- Bud500: repo VietAI ghi Apache-2.0, nhưng bài arXiv 2603.14779 ghi CC-BY-NC-SA-4.0; nhãn là pseudo-label; danh sách awesome ghi "disputed" — [GitHub Bud500](https://github.com/apluka34/Bud500); [arXiv 2603.14779](https://arxiv.org/html/2603.14779v1); [awesome-vietnamese-speech-datasets](https://github.com/lienlt10/awesome-vietnamese-speech-datasets)
- Common Voice vi: CC0, thương mại được rõ ràng, nhưng v14 <5 giờ validated, nguồn khác ~17 giờ — [awesome-vietnamese-speech-datasets](https://github.com/lienlt10/awesome-vietnamese-speech-datasets); [arXiv 2603.14779](https://arxiv.org/pdf/2603.14779)
- VLSP 2020 giấy phép riêng; VietMed-L CC-BY-4.0 — [awesome-vietnamese-speech-datasets](https://github.com/lienlt10/awesome-vietnamese-speech-datasets)
- ntt123/viet-tts-dataset (VietTTS-v1.1): 35,9 giờ, 22.884 clip, audio do Google TTS offline trên Android sinh ra, "KHÔNG cho thương mại", CC-BY-NC-4.0 — [HF ntt123/viet-tts-dataset](https://huggingface.co/datasets/ntt123/viet-tts-dataset)
- ntt123/VietBibleVox: CC-BY-SA-4.0, 29.185 cặp câu-audio từ open.bible, một giọng nam — [HF VietBibleVox](https://huggingface.co/datasets/ntt123/VietBibleVox)
- InfoRe: hai kho do InfoRe Technology tặng, dùng trong vietTTS; một dự án GitHub xếp InfoRe vào nhóm "chỉ nghiên cứu, không phân phối lại" — [GitHub NTT123/vietTTS](https://github.com/NTT123/vietTTS); [GitHub hoangledoan/vietnamese-voice-assistant](https://github.com/hoangledoan/vietnamese-voice-assistant)
- Trọng số gốc cũng mang hạn chế riêng: F5-TTS CC-BY-NC (Emilia), XTTS CPML phi thương mại, Spark CC-BY-NC-SA; CosyVoice2/3, VoxCPM2, Kokoro, Orpheus là Apache-2.0 — [GitHub SWivid/F5-TTS](https://github.com/swivid/f5-tts); [HF capleaf/viXTTS](https://huggingface.co/capleaf/viXTTS); [HF VoxCPM2](https://huggingface.co/openbmb/VoxCPM2); [cartesia.ai](https://www.cartesia.ai/learn/open-source-tts)

### Inferences
- Mô hình fine-tune từ trọng số NC hoặc dữ liệu NC thì không sạch để kiếm tiền, dù code là MIT; điều này loại cả F5-Việt của hynt, viXTTS, Vi-Spark khỏi kênh có bật kiếm tiền.
- Đường duy nhất sạch: base Apache đã biết tiếng Việt (VoxCPM2, VieNeu repo Apache) + dữ liệu thu âm thuê có hợp đồng chuyển quyền.
- Dữ liệu tổng hợp của ntt123 là audio Google TTS: ngoài NC còn có rủi ro "học lại máy" (giọng nghe như TTS).

### Gaps
- Không đọc được văn bản giấy phép VLSP 2021-2023 cụ thể (đăng ký qua VLSP).
- Giấy phép thật của Bud500 và InfoRe còn mâu thuẫn; cần đọc file LICENSE gốc.
- Chưa thấy ý kiến pháp lý về việc mô hình train trên dữ liệu NC có bị ràng buộc NC hay không; các nguồn trên mặc định là có.

## Câu 4: Bẫy riêng của ngôn ngữ có thanh điệu

### Takeaway
Lỗi chính đến từ (a) chuẩn hoá văn bản (số, viết tắt, tên nước ngoài) sai làm sai dấu, (b) mô hình gốc nước ngoài chưa từng thấy ký tự có dấu nên phải mở rộng vocab, (c) đầu ra lan man/lặp ở câu ngắn và đọc dài. Cách sửa trong các repo: viết thường + chuẩn hoá trước (Vinorm, VietNormalizer, sea-g2p, mbart), dùng G2P (vig2p) với mô hình nhỏ, cắt văn bản thành đoạn ~20 từ, gộp mảnh <4 từ.

### Cited Findings
- Tiếng Việt có sáu thanh biểu thị hoàn toàn bằng dấu; chép sai thanh trong bước chuẩn hoá trực tiếp gây đọc sai; VietNormalizer (2026) là thư viện Python rule-based, không phụ thuộc ngoài, xử lý 7 loại từ không chuẩn gồm số, văn bản trộn ngôn ngữ, từ mượn — [arXiv 2603.04145](https://arxiv.org/html/2603.04145)
- Phát hiện và chuẩn hoá từ không chuẩn: sai câu 6,67% (BERT-BiGRU-CRF) tới 8,15% (CRF) — [arXiv 2209.02971](https://arxiv.org/pdf/2209.02971)
- Bộ kiểm thử độ bền văn bản phức tạp cho TTS đa ngữ có tiếng Việt: số và ngày, tên riêng, câu dài, chêm ngoại ngữ, dấu câu — [arXiv 2609.11545](https://arxiv.org/pdf/2609.11545)
- Đầu vào kiểu ký tự: hynt F5 và viXTTS đều viết thường; EraX dùng Vinorm cho cả văn bản đọc lẫn transcript ref — [HF hynt ViVoice](https://huggingface.co/hynt/F5-TTS-Vietnamese-ViVoice); [HF EraX](https://huggingface.co/erax-ai/EraX-Smile-Female-F5-V1.0)
- Đầu vào kiểu âm vị: Kokoro-VN dùng `vig2p`; VieNeu dùng sea-g2p — [HF Kokoro-Vietnamese](https://huggingface.co/contextboxai/Kokoro-Vietnamese); [GitHub VieNeu-TTS](https://github.com/pnnbao97/VieNeu-TTS)
- viXTTS kém ở câu <10 từ; XTTS-v2 tạo lời thừa ở cuối với câu ngắn (WER 37,81 trên VIVOS) — [HF viXTTS](https://huggingface.co/capleaf/viXTTS); [arXiv 2506.01322](https://arxiv.org/html/2506.01322v1)
- Cắt đoạn cho F5-Việt: theo ranh câu, gộp mảnh <4 từ, nhóm ~20 từ — [GitHub nguyenthienhy](https://github.com/nguyenthienhy/F5-TTS-Vietnamese)
- Khoảng nghỉ trong ref audio bị chép sang đầu ra (EraX) — [HF EraX](https://huggingface.co/erax-ai/EraX-Smile-Female-F5-V1.0)
- Lỗi "lặp hoặc dừng giữa chừng" và giảm chất lượng đọc dài với F5 LoRA; cách gỡ: hạ độ ngẫu nhiên sampling, so checkpoint, soát transcript và dấu câu — [instavar F5 guide](https://instavar.com/blog/ai-production-stack/F5_TTS_Fine_Tuning_Voice_Cloning_Guide)
- VoxCPM2: đầu vào rất dài hoặc rất cảm xúc thỉnh thoảng bất ổn; khuyên sinh 1-3 lần chọn — [HF VoxCPM2](https://huggingface.co/openbmb/VoxCPM2)
- Ngôn ngữ thanh điệu khác (Efik): Orpheus gốc tiếng Anh giữ giọng ngoại, mất thanh, nói vô nghĩa sau 20-30 s — [arXiv 2607.04515](https://arxiv.org/pdf/2607.04515)
- Lời khuyên dùng whisper-large-v3-turbo làm ASR mặc định cho ref có thể nhận sai tiếng Việt và làm hỏng output; nên tự đưa transcript ref — [GitHub nguyenthienhy](https://github.com/nguyenthienhy/F5-TTS-Vietnamese)

### Inferences
- Với video dài, cách chuẩn là sinh theo đoạn ngắn (một-hai câu) rồi nối; mỗi đoạn kiểm bằng whisper so với kịch bản, đoạn WER cao thì sinh lại. Quy trình `pauses.py`/`insert_pause.py` hiện có của dự án vẫn áp được.
- Tên nước ngoài: giữ chiến lược phiên âm chữ thường tách âm tiết như bảng `phien-am.md` đang dùng; mô hình viết-thường-theo-ký-tự sẽ đọc theo đúng chính tả Việt đó.
- Mô hình base kiểu Llama gốc tiếng Anh (Orpheus) là lựa chọn rủi ro nhất cho thanh điệu.

### Gaps
- Không tìm thấy bài đo riêng tỉ lệ lỗi thanh điệu (tone error rate) của các mô hình fine-tune tiếng Việt.
- Không tìm thấy so sánh trực tiếp ký tự vs âm vị cho tiếng Việt trên cùng kiến trúc.
- Không có bằng chứng về giọng miền Nam riêng: viVoice/PhoAudiobook không nêu tỉ lệ vùng miền.

## Câu 5: Phần cứng: Mac M4 16 GB có train được không, GPU thuê giá bao nhiêu

### Takeaway
Mac M4 16 GB: được cho LoRA nhỏ qua MLX (mlx-tune hỗ trợ Spark-TTS 0.5B, OuteTTS 1B, Orpheus 3B, CSM, Qwen3-TTS) và F5 qua PyTorch MPS (còn thử nghiệm); không thực tế cho bước 1 (dạy ngôn ngữ). Bước 2 chạy tốt trên một RTX 4090/3090 thuê (~$0,3-0,9/giờ); một lần LoRA vài giờ chỉ tốn vài USD. Bước 1 cỡ hynt (1,5 tháng 3090) quy ra vài trăm USD tiền thuê.

### Cited Findings
- mlx-tune: fine-tune TTS bằng MLX cho Orpheus-3B, OuteTTS-1B, Spark-TTS-0.5B, Sesame/CSM-1B, Qwen3-TTS; LoRA `r=16, lora_alpha=16`; yêu cầu chung 8 GB+, khuyên 16 GB+; không có số thời gian trên Mac — [GitHub ARahim3/mlx-tune](https://github.com/ARahim3/mlx-tune)
- F5-TTS bản MLX (lucasnewman/f5-tts-mlx) chỉ suy luận; fine-tune F5 trên Mac đi qua PyTorch MPS, issue #150 nói chạy được với 24 GB và 12 GB nhưng "vẫn thử nghiệm", chưa hết lỗi bộ nhớ — [GitHub lucasnewman/f5-tts-mlx](https://github.com/lucasnewman/f5-tts-mlx); [F5-TTS issue #150](https://github.com/SWivid/F5-TTS/issues/150)
- Cảnh báo: nạp trọng số F5 v0 vào bản MLX v1 không báo lỗi nhưng ra tiếng ú ớ sai ngôn ngữ — [HF yogenghodke/indic-f5-mlx](https://huggingface.co/yogenghodke/indic-f5-mlx)
- PyTorch trên Apple Silicon vẫn thiếu một số tối ưu cho training so với CUDA — [arXiv 2501.14925](https://arxiv.org/pdf/2501.14925)
- VRAM: VoxCPM2 ~8 GB — [HF VoxCPM2](https://huggingface.co/openbmb/VoxCPM2); VieNeu LoRA ~6 GB — [GitHub VieNeu-TTS](https://github.com/pnnbao97/VieNeu-TTS); F5 LoRA kiểm trên 24 GB, 16 GB "để thử", 12 GB có thể, 8 GB thử nghiệm — [instavar F5 guide](https://instavar.com/blog/ai-production-stack/F5_TTS_Fine_Tuning_Voice_Cloning_Guide); CosyVoice3 LoRA nhắm GPU 24 GB — [GitHub instavar](https://github.com/instavar/cosyvoice3-lora-finetuning)
- Thời gian thật: hynt F5 1.000 giờ ~1,5 tháng trên 1 RTX 3090 — [HF hynt ViVoice](https://huggingface.co/hynt/F5-TTS-Vietnamese-ViVoice); EraX ~420k bước "gần một tuần" (không nêu GPU) — [HF EraX](https://huggingface.co/erax-ai/EraX-Smile-Female-F5-V1.0); bài PhoAudiobook dùng 1 A100-40GB (XTTS), 4 A100 (VoiceCraft), 8 A100 (VALL-E) — [arXiv 2506.01322](https://arxiv.org/html/2506.01322v1)
- Giá RunPod: RTX 4090 $0,34/giờ Community, Secure $0,69-0,89 (nguồn lệch nhau); A100 80GB Community $1,19 (PCIe)/$1,39 (SXM), Secure ~$1,79; H100 PCIe $1,99 Community/$2,89 Secure; serverless 4090 ~$1,10/giờ; tính theo giây; lưu trữ ~$0,05-0,07/GB/tháng — [Spheron](https://www.spheron.network/blog/runpod-vs-vastai-2026/); [Thunder Compute](https://www.thundercompute.com/blog/runpod-pricing-vs-thunder-compute); [Layer3Labs](https://www.layer3labs.io/guides/is-runpod-worth-it); [Hivenet](https://www.hivenet.com/post/runpod-pricing-complete-guide-to-gpu-cloud-costs)
- Vast.ai (ảnh chụp 21/10/2026): RTX 4090 thấp $0,15 / trung vị $0,55 / cao $2,67 trên 64 offer; A100 SXM4 80GB $0,44 / $0,80 / $1,41 — [joulemath](https://joulemath.com/blog/gpu-rental-prices-h100-h200-a100-rtx-4090-october-2026/)
- Lambda (10/2026): không có RTX 4090 hay 1× A100 80GB; 8× A100 SXM $2,79/GPU-giờ; A100 40GB đơn $1,99; Modal không có 4090, H100 ~$3,95/giờ serverless — [joulemath](https://joulemath.com/blog/gpu-rental-prices-h100-h200-a100-rtx-4090-october-2026/); [altstreet](https://altstreet.investments/tools/gpu/gpu-price-comparison)

### Inferences
- Ước tính (tự tính, không phải số công bố): bước 1 kiểu hynt ≈ 1,5 tháng × 24 giờ ≈ 1.080 giờ GPU lớp 3090/4090 ≈ $370 (RunPod Community $0,34) tới ~$600 (Vast trung vị $0,55); 4090 nhanh hơn 3090 nên thực tế có thể ít giờ hơn.
- Bước 2 LoRA (1.000-3.000 bước, 10-60 phút dữ liệu) trên 4090 có lẽ trong vài giờ, tức dưới ~$5; nên chạy vài lần quét lr/checkpoint, ngân sách $10-30.
- Trên M4 16 GB: thử được Spark/OuteTTS/Qwen3-TTS LoRA qua mlx-tune để làm quen pipeline, nhưng các mô hình mục tiêu chính (VoxCPM2, VieNeu, F5) chạy chắc chắn hơn trên GPU CUDA thuê. Không train song song với render (Mac 16 GB từng sập khi chạy 3 render).

### Gaps
- Không có số giờ training thực tế cho LoRA một giọng (VoxCPM2, VieNeu, F5) trên 4090.
- Không có benchmark mlx-tune TTS trên M4 16 GB; không xác nhận VoxCPM2 train được trên MPS.
- Giá Modal A100 và Lambda 4090 không tìm thấy.

## Câu 6: Quy cách thu âm cho giọng đọc thuê

### Takeaway
Thu 48 kHz/24-bit WAV mono trong phòng xử lý âm (sàn ồn < -60 dB RMS, SNR ≥ 32 dB), cùng micro/khoảng cách/phòng cho mọi buổi, clip 5-10 s (tối đa ~20 s); transcript chuẩn hoá đúng như lúc suy luận. Lượng: 30-60 phút sạch là đủ cho LoRA trên base đã biết tiếng Việt (10-30 phút là tối thiểu theo VieNeu/VoxCPM); 2-5 giờ nếu muốn full SFT và độ ổn định đọc dài.

### Cited Findings
- Hi-Fi TTS: ≥44,1 kHz, SNR nguồn ≥32 dB, ≥17 giờ mỗi người (mức train từ đầu) — [arXiv 2104.01497](https://arxiv.org/pdf/2104.01497)
- Nhà cung cấp dữ liệu đọc dài: mặc định giao 48 kHz/24-bit WAV; theo chuẩn ACX: độ to -23 tới -18 dB RMS, sàn ồn dưới -60 dB RMS — [Flaunt Audio](https://flauntaudio.com/use-cases/long-form-narration-data/)
- HUI German: clip trung bình 5-10 s, văn bản và độ to được chuẩn hoá, giữ dấu câu ảnh hưởng phát âm; ≥20 giờ mỗi người (train đầy đủ) — [arXiv 2106.06309](https://arxiv.org/pdf/2106.06309)
- F5 fine-tune muốn WAV 24 kHz 16-bit mono; lọc bỏ clip SNR <20 dB — [instavar F5 guide](https://instavar.com/blog/ai-production-stack/F5_TTS_Fine_Tuning_Voice_Cloning_Guide)
- Ưu tiên bản thu sạch, ít vang, không nhạc, không chồng tiếng; điều kiện thu đồng nhất giúp nhiều — [Universal TTS Guide](https://actepukc.github.io/Universal-TTS-Guide/)
- Mô hình chép lại khoảng nghỉ có trong audio tham chiếu (EraX), nên nhịp nghỉ của người đọc chính là nhịp nghỉ của giọng máy — [HF EraX](https://huggingface.co/erax-ai/EraX-Smile-Female-F5-V1.0)
- PhoAudiobook dùng clip 10-20 s và thêm clip ngắn để chữa lỗi câu ngắn — [arXiv 2506.01322](https://arxiv.org/html/2506.01322v1)
- hynt lọc clip <1 s và >30 s — [HF hynt ViVoice](https://huggingface.co/hynt/F5-TTS-Vietnamese-ViVoice)

### Inferences
- Kịch bản thu nên bao đủ 6 thanh trên nhiều vần, các phụ âm cuối, số đã viết thành chữ, tên nước ngoài đã phiên âm theo `phien-am.md`, câu hỏi/câu cảm, và trộn câu ngắn (3-6 từ) với câu dài (để chữa lỗi câu ngắn đã thấy ở XTTS); phần lớn nên là chính văn phong kênh (giọng fan bình luận) để LoRA học đúng nhịp kể.
- Thu thêm vài đoạn đọc liền 2-3 phút để làm tập kiểm đọc dài (không đưa vào train).
- Hợp đồng với người đọc phải ghi rõ quyền dùng giọng để train và dùng thương mại mô hình; đây là điều kiện để giọng sạch giấy phép.

### Gaps
- Không tìm thấy nguồn độc lập về kịch bản cân bằng thanh điệu (tone-balanced prompt set) cho thu âm TTS tiếng Việt.
- Không có nghiên cứu tiếng Việt đo chất lượng theo số phút giọng thuê; con số 30-60 phút ở trên là suy ra từ khuyến nghị của nhà phát triển (VoxCPM 5-10 phút, VieNeu 10-30 phút, F5 15-60 phút).
