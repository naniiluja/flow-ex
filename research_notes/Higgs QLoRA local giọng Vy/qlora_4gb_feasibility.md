# QLoRA Higgs TTS 3 (4B) trên RTX 3050 Ti 4 GB: có khả thi không

Ngày tra: 2026-11-15. Phạm vi: chỉ nghiên cứu, không chạy gì. Mọi con số có ghi nguồn; chỗ ghi "ƯỚC TÍNH" là phép tính của Rem từ thông số kiến trúc, chưa đo; "không tìm thấy" là đã tìm mà không có nguồn kiểm được.

## Bottom line

1. **Vừa 4 GB, nhưng sát mép và chỉ khi giữ đủ bốn điều kiện**: (a) đưa 7 loại Linear của 36 lớp sang NF4 + double quant (~1,87 GB), (b) để text embedding 151936x2560 (778 MB) ở CPU, chỉ tra bảng trên CPU rồi chuyển hidden state lên GPU, (c) LoRA r16 (r32 chỉ vừa khi dùng AdamW 8-bit), (d) chuỗi tối đa khoảng 1.000-1.200 vị trí, batch 1 + gradient accumulation, gradient checkpointing. ƯỚC TÍNH đỉnh khoảng 3,2-3,6 GB. Nếu giữ embedding trên GPU thì khoảng 4,0 GB trở lên: không vừa.
2. Con số chính thức gần nhất: Unsloth ghi QLoRA 4-bit cho model 3B tối thiểu **3,5 GB**, LoRA 16-bit **8 GB** ("absolute minimums"). Không có dòng 4B; Higgs có thêm 778 MB embedding và đầu audio, nên 4 GB không có dư.
3. **Unsloth không giúp được trực tiếp**: Unsloth chạy native trên Windows, nhưng chỉ cho model nạp qua đường transformers của nó; Higgs v3 theo công thức ehabnegm là một `nn.Module` tự viết bọc `Qwen3Model`. Mẹo bộ nhớ của Unsloth (offload activation sang RAM) tái tạo được bằng PyTorch thuần (`torch.autograd.graph.save_on_cpu` / `saved_tensors_hooks`).
4. **Cách lượng tử hoá đúng cho module tự viết**: `bnb.nn.Linear4bit(..., quant_type="nf4", compute_dtype=torch.bfloat16, compress_statistics=True)`, nạp trọng số bf16 vào rồi `.to("cuda")` (bước lượng tử hoá xảy ra ở đây, theo tài liệu bitsandbytes). Hoặc `transformers.integrations.bitsandbytes.replace_with_bnb_linear` (hàm nội bộ, chỉ thay đúng kiểu `nn.Linear`). **Không gọi `prepare_model_for_kbit_training`**: hàm này ép mọi tham số bf16 không phải `Params4bit` lên fp32, tức embedding 778 MB thành 1,56 GB. **Phải gán `model.is_loaded_in_4bit = True`** trước `get_peft_model`, nếu không PEFT không bọc lớp Linear4bit bằng lớp LoRA 4-bit.
5. bitsandbytes có hỗ trợ Windows chính thức từ **0.43.0 (3/2024)**; wheel Windows hiện tại build cho CUDA 11.8-12.6 và có **sm86** (3050 Ti). Bản 0.50.2 với torch cu126 là cặp được hỗ trợ.
6. Chất lượng: bài QLoRA nói NF4 + DQ "matches 16-bit full finetuning and 16-bit LoRA" trên benchmark văn bản. **Với TTS thì không tìm thấy số đo nào** (speaker similarity, WER) so QLoRA với LoRA. Unsloth khuyên dùng LoRA 16-bit cho TTS. Rủi ro mất độ giống giọng là có thật nhưng chưa được đo.
7. Tốc độ (ƯỚC TÍNH): 1.500 clip x 3 epoch x ~800 vị trí = 3,6 triệu vị trí, khoảng 8e16 FLOP. Ở 1,5-5 TFLOPS hiệu dụng thì mất **khoảng 5-15 giờ**, dễ nhất là 8-12 giờ, chưa tính máy laptop hạ xung vì nóng. Không có benchmark đo thật cho 3050/3060 laptop.
8. Phương án thay: (i) thuê GPU 24 GB chạy LoRA bf16 đúng công thức gốc (~10 GB), là đường chuẩn chất lượng; (ii) Mac M4 16 GB: mlx-audio đã có bản suy luận MLX của Higgs Audio v3 và `mlx_lm.tuner` có lớp LoRA dùng được cho module MLX bất kỳ, nhưng **chưa có đường huấn luyện sẵn**, phải tự viết vòng lặp; (iii) DeepSpeed trên Windows có CPU offload nhưng không có NVMe/AIO, thừa với 4 GB.

## 1. Số VRAM đo được hoặc được công bố cho QLoRA 3-4B

| Nguồn | Model | Cấu hình | VRAM |
|---|---|---|---|
| [Unsloth requirements](https://unsloth.ai/docs/get-started/fine-tuning-for-beginners/unsloth-requirements) | 3B bất kỳ | QLoRA 4-bit / LoRA 16-bit, "absolute minimums", OOM thì hạ batch | 3,5 GB / 8 GB |
| cùng trang | 7B / 8B | QLoRA | 5 GB / 6 GB |
| [Unsloth Qwen3.5 fine-tune](https://unsloth.ai/docs/models/qwen3.5/fine-tune) | Qwen3.5-4B | LoRA bf16 | 10 GB (không có số QLoRA; trang này khuyên KHÔNG dùng QLoRA cho Qwen3.5 vì "higher than normal quantization differences") |
| [Unsloth Qwen3 page](https://unsloth.ai/docs/models/qwen3-how-to-run-and-fine-tune) | Qwen3-14B / 30B-A3B | QLoRA, seq 2048 | vừa T4 16 GB / 17,5 GB; không có số cho 4B |
| [ehabnegm model card](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon) | Higgs TTS 3 4B | LoRA r32/α64 trên q,k,v,o,gate,up,down, batch 2 x accum 8 (polish B: batch 1 x 16), mục tiêu ≤480 frame, ref 150 frame | Model card KHÔNG ghi VRAM; con số ~10 GB batch 1 lấy từ đề bài (code train.py), Rem chưa kiểm |
| [Unsloth TTS docs](https://unsloth.ai/docs/basics/text-to-speech-tts-fine-tuning) | Orpheus 3B, CSM 1B, Llasa 1B, Spark 0,5B, Oute 1B | notebook đặt `load_in_4bit = False` | không ghi số GB |
| [arXiv 2509.12229](https://arxiv.org/abs/2509.12229) | Qwen2.5-1.5B, RTX 4060 8 GB | LoRA/QLoRA, seq tới 2048 vừa 8 GB | không có số GB cụ thể trong abstract |

Llama-3.2-3B, Qwen2.5-3B, Llasa-3B, CSM: **không tìm thấy** số đo `max_memory_allocated` đáng tin ở seq/batch cụ thể (kết quả tìm kiếm chỉ là bài tổng hợp chép lại nhau). Thread [r/unsloth](https://www.reddit.com/r/unsloth/comments/1kecgm2/are_there_any_models_that_i_could_fine_tune_on_an/) về RTX 3050 4 GB: người dùng khuyên lên Colab.

### Ngân sách VRAM ƯỚC TÍNH cho Higgs v3 (từ kiến trúc trong đề bài)

Tham số Linear mỗi lớp: q 2560x4096 = 10,5M; k, v 2560x1024 = 2,6M mỗi cái; o 10,5M; gate/up/down 2560x9728 = 24,9M mỗi cái. Tổng 100,9M/lớp x 36 = **3,63 tỷ**.

| Thành phần | Cách tính | GB |
|---|---|---|
| Linear NF4 + double quant | 3,63e9 x (4 + 0,127 bit) / 8 (0,127 bit/tham số overhead theo bài QLoRA) | 1,87 (không DQ: 2,04) |
| Text embedding bf16 | đề bài | 0,78 (0 nếu để ở CPU) |
| Audio embedding/head 8x1026x2560 bf16 | 21M x 2 B | 0,04 |
| LoRA r32, 7 module, 36 lớp | 1,835M/lớp x 36 = 66M tham số | |
| ↳ fp32 weight + grad + AdamW fp32 | 66M x (4+4+8) B | 1,06 |
| ↳ fp32 weight + grad + AdamW 8-bit | 66M x (4+4+2) B | 0,66 |
| LoRA r16 + AdamW 8-bit | 33M x 10 B | 0,33 |
| LoRA r8 + AdamW 8-bit | 16,5M x 10 B | 0,17 |
| Activation checkpoint, L=1.000 | đầu vào mỗi lớp 1000x2560x2 B x 36 = 0,18; tính lại một lớp (MLP 1000x9728 bf16 vài bản) + buffer giải lượng tử một ma trận 9728x2560 bf16 (50 MB) + logits audio 8x1026xL_target fp32 | ~0,35-0,45 |
| CUDA context + phân mảnh allocator (Windows) | không tìm thấy số chính thức | ~0,4-0,7 |

Tổng: embedding ở CPU + r16 + AdamW 8-bit + L=1.000 ≈ **3,2-3,5 GB**; r32 8-bit ≈ 3,5-3,8 GB; giữ embedding trên GPU thì cộng 0,78, vượt 4 GB. Activation tăng gần tuyến tính theo L, nên L=1.500 thêm khoảng 0,2 GB: chỉ vừa với r8-r16.

Bẫy riêng: nếu forward lỡ tính logits **văn bản** (vocab 151936) thì 1000x151936 fp32 = 0,6 GB, chỉ riêng cái đó đã làm OOM. Loss chỉ được đi qua đầu audio 8x1026.

Bẫy Windows: driver NVIDIA từ 536.40 có "CUDA Sysmem Fallback", tràn VRAM thì lặng lẽ dùng RAM hệ thống và chậm hẳn thay vì báo OOM. Đặt "Prefer No Sysmem Fallback" trong NVIDIA Control Panel để thấy OOM thật ([videocardz](https://videocardz.com/newz/nvidia-introduces-system-memory-fallback-feature-for-stable-diffusion), [PyTorch forum](https://discuss.pytorch.org/t/documented-fix-slow-execution-pytorch-using-gpu-shared-memory/218909)). Hai nguồn lệch nhau về phiên bản driver có nút tắt (536.40 hay 546.01).

## 2. Unsloth trên Windows và với model tự viết

- Windows: Unsloth Studio/Desktop chạy native Windows 10/11, Python 3.11 tới dưới 3.14; Unsloth Core cài được bằng `pip install unsloth` sau khi có torch CUDA; vLLM/GRPO thì cần WSL ([requirements](https://unsloth.ai/docs/get-started/fine-tuning-for-beginners/unsloth-requirements), [Windows install](https://unsloth.ai/docs/get-started/install/windows-installation)). Yêu cầu tối thiểu CUDA capability 7.0; 3050 Ti là 8.6.
- Model tự viết: trang TTS ghi "Unsloth supports any `transformers` compatible TTS model" ([TTS docs](https://unsloth.ai/docs/basics/text-to-speech-tts-fine-tuning)). Higgs v3 bản ehabnegm là `nn.Module` riêng, không phải lớp transformers chuẩn (transformers mới có Higgs Audio **V2**: [docs](https://huggingface.co/docs/transformers/en/model_doc/higgs_audio_v2)). Trong [issue #644](https://github.com/unslothai/unsloth/issues/644), maintainer khuyên không ép bản vá của Unsloth lên module ngoài đường đã hỗ trợ. Kết luận: không dùng `FastModel` được nếu không viết lại Higgs v3 thành model transformers. Rem chưa đọc nguyên văn issue, chỉ qua tóm tắt tìm kiếm.
- Mẹo của Unsloth, tái tạo được bằng PyTorch thuần:
  - "Offloaded gradient checkpointing": chuyển activation đã checkpoint sang RAM bằng copy `non_blocking`, viết bằng khoảng 20 dòng PyTorch, chậm thêm khoảng 1,9% ([blog long-context](https://unsloth.ai/blog/long-context): trang trả 403 khi Rem mở trực tiếp, số lấy qua tóm tắt tìm kiếm, chưa kiểm nguyên văn). Bản tương đương có sẵn trong PyTorch: `torch.autograd.graph.save_on_cpu(pin_memory=True)` hoặc tự viết `saved_tensors_hooks` ([PyTorch autograd docs](https://docs.pytorch.org/docs/2.15/autograd.html)). Ở L=1.000 phần này chỉ tiết kiệm khoảng 0,18 GB, nên chỉ đáng dùng khi muốn L=1.500.
  - Chỉ checkpoint đầu vào mỗi lớp decoder (`use_reentrant=False`, đúng như công thức gốc).
  - Không tính logits toàn vocab (Unsloth làm "fused CE"; ở đây chỉ cần đừng đi qua đầu text).

## 3. Lượng tử hoá NF4 cho module tự viết (không qua from_pretrained)

Cách được tài liệu hoá:
- [bitsandbytes Linear4bit](https://huggingface.co/docs/bitsandbytes/main/en/reference/nn/linear4bit): chữ ký `Linear4bit(in, out, bias=True, compute_dtype=None, compress_statistics=True, quant_type='fp4', quant_storage=torch.uint8, device=None)`. Tài liệu: "first load the original fp16 / bf16 weights into the Linear4bit module, then call `quantized_module.to("cuda")`" (lượng tử hoá xảy ra ở bước `.to`). **Mặc định là `fp4`**, phải truyền `quant_type="nf4"`; `compress_statistics=True` chính là double quant; truyền `compute_dtype=torch.bfloat16` (3050 Ti hỗ trợ bf16).
- [transformers integrations/bitsandbytes.py](https://github.com/huggingface/transformers/blob/main/src/transformers/integrations/bitsandbytes.py): `replace_with_bnb_linear(model, modules_to_not_convert=None, quantization_config=None, pre_quantized=False)` dựng skeleton `Linear4bit` trên thiết bị `meta`, lấy `compute_dtype`/`compress_statistics`/`quant_type`/`quant_storage` từ `BitsAndBytesConfig`, **chỉ thay module có kiểu đúng bằng `nn.Linear`** (lớp con bị bỏ qua). Trọng số thật phải tự nạp sau: tạo `bnb.nn.Params4bit(w_bf16, requires_grad=False, quant_type="nf4", ...)` rồi `.to("cuda")`, như `Bnb4bitQuantize.convert` làm. Đây là hàm nội bộ, chữ ký có thể đổi giữa các bản.
- Quy trình đề xuất (suy ra từ hai nguồn trên): dựng model trên `meta`, thay Linear trong 36 lớp (`modules_to_not_convert` gồm embedding, đầu audio, norm), mở safetensors bằng `safe_open` (mmap) và nạp từng tensor, mỗi Linear4bit `.to("cuda")` ngay nên GPU không bao giờ giữ bản bf16 đầy đủ (8,5 GB). RAM 16 GB đủ. Có thể lưu bản đã lượng tử hoá (`Params4bit.from_prequantized` / quant_state) để lần sau nạp nhanh.

Các bẫy đã kiểm trên mã nguồn PEFT (nhánh main, 2026-11-15; 0.21.3 có thể khác chút):
- `prepare_model_for_kbit_training` ([other.py](https://github.com/huggingface/peft/blob/main/src/peft/utils/other.py)): đặt mọi tham số `requires_grad=False`, rồi **ép mọi tham số fp16/bf16 không phải `Params4bit` lên fp32** (dòng 236-237). Với Higgs: embedding 0,78 thành 1,56 GB, audio embedding cũng gấp đôi, nên không gọi hàm này. Làm tay: freeze toàn bộ, chỉ ép norm lên fp32 nếu thật cần (chúng rất nhỏ). `enable_input_require_grads` chỉ cần khi `use_reentrant=True`; công thức gốc dùng `use_reentrant=False` nên bỏ qua được.
- PEFT nhận ra base 4-bit qua `getattr(self.model, "is_loaded_in_4bit", False)` ([lora/model.py](https://github.com/huggingface/peft/blob/main/src/peft/tuners/lora/model.py) dòng 320) rồi `dispatch_bnb_4bit` kiểm `isinstance(..., bnb.nn.Linear4bit)` ([lora/bnb.py](https://github.com/huggingface/peft/blob/main/src/peft/tuners/lora/bnb.py)). Module tự viết không có thuộc tính này, nên phải gán `model.is_loaded_in_4bit = True`. Nếu quên: `Linear4bit` là lớp con của `nn.Linear` nên (theo Rem suy luận, chưa thử) có thể rơi vào lớp LoRA thường; forward vẫn chạy, nhưng merge sẽ sai.
- LoRA trên Linear4bit: khi không bật autocast, PEFT ép `x` sang dtype của `lora_A` rồi ép kết quả về dtype của base. LoRA fp32 trên base bf16 vì vậy vẫn chạy, như công thức gốc.
- Optimizer: `bnb.optim.PagedAdamW8bit` / `AdamW8bit` giảm trạng thái từ 8 xuống 2 byte mỗi tham số. Bài QLoRA giới thiệu paged optimizer để "manage memory spikes" ([arXiv 2305.14314](https://arxiv.org/abs/2305.14314)). Theo [arXiv 2509.12229](https://arxiv.org/abs/2509.12229), PagedAdamW còn tăng throughput tới 25% trên RTX 4060.
- Attention: bản PyTorch Windows không có kernel FlashAttention cho SDPA, nên SDPA tự lùi về backend memory-efficient ([issue CompVis #850](https://github.com/CompVis/stable-diffusion/issues/850)). Vẫn ổn về bộ nhớ, chỉ đừng ép `attn_implementation="flash_attention_2"`.

## 4. bitsandbytes trên Windows, CUDA 12.6

- Hỗ trợ Windows chính thức từ **0.43.0** (khoảng 7-8/3/2024), DLL nằm sẵn trong wheel ([PyPI 0.43.0](https://pypi.org/project/bitsandbytes/0.43.0/), [docs v0.43.2](https://huggingface.co/docs/bitsandbytes/v0.43.2/installation)).
- CUDA 12.6 cần ≥ 0.45.0 ([issue #1514](https://github.com/bitsandbytes-foundation/bitsandbytes/issues/1514)).
- [Bảng cài đặt hiện tại](https://huggingface.co/docs/bitsandbytes/main/en/installation): Windows x86-64, CUDA 11.8-12.6, MSVC 19.43+, target sm50/60/75/80/**86**/89/90. NF4 cần CC 6.0+; LLM.int8 cần 7.5+. Yêu cầu PyTorch ≥ 2.4, Python ≥ 3.10. Torch 2.8 cu126 + bnb 0.50.2 khớp.
- Lỗi đã biết: các issue cũ "Could not find the bitsandbytes CUDA binary" trên Windows khi bản CUDA chưa có wheel ([#822](https://github.com/bitsandbytes-foundation/bitsandbytes/issues/822), [#1264](https://github.com/bitsandbytes-foundation/bitsandbytes/issues/1264)). Không tìm thấy issue mở nào riêng cho 4-bit training trên Windows ở bản 0.50.x.

## 5. Chất lượng QLoRA so với LoRA bf16

- Bài QLoRA ([HTML](https://arxiv.org/html/2305.14314)): "4-bit QLoRA with NF4 data type matches 16-bit full finetuning and 16-bit LoRA finetuning performance" trên GLUE, Super-NaturalInstructions, MMLU; "NF4 with double quantization fully recovers the 16-bit LoRA MMLU performance"; phải đặt LoRA trên **mọi** Linear của khối transformer mới bằng full finetune (công thức ehabnegm đã làm vậy). DQ tiết kiệm khoảng 0,37 bit mỗi tham số.
- Với TTS/speech: **không tìm thấy** nghiên cứu nào so speaker similarity hay WER giữa base NF4 và bf16. [LoRP-TTS (arXiv 2502.07562)](https://arxiv.org/html/2502.07562v1) chỉ đo LoRA, không đo lượng tử hoá.
- Tín hiệu gián tiếp: Unsloth tắt QLoRA trong mọi notebook TTS vì LoRA 16-bit "can usually learn your dataset better and have higher accuracy" ([TTS docs](https://unsloth.ai/docs/basics/text-to-speech-tts-fine-tuning)). Với Qwen3.5 (khác Qwen3), Unsloth cũng khuyên không dùng QLoRA ([Qwen3.5](https://unsloth.ai/docs/models/qwen3.5/fine-tune)).
- Lưu ý suy luận (không có nguồn kiểm được): adapter học trên base NF4 nên đã quen bù sai số NF4. Khi đánh giá, phải so trên cùng base NF4 + adapter chưa merge với bản merge vào bf16, bằng chính bộ đo ở task 029 (speaker similarity, CER whisper), trước khi chọn bản dùng thật.

## 6. Tốc độ

- Không tìm thấy benchmark s/it hay tok/s cho QLoRA 3-4B trên RTX 3050/3060 laptop.
- Điểm tham chiếu: Qwen2.5-1.5B trên RTX 4060 desktop đạt 500-628 tok/s ([arXiv 2509.12229](https://arxiv.org/abs/2509.12229)). Orpheus 3B LoRA 16-bit trên T4: "a few epochs on 3h of data may take 1-2 hours" ([Unsloth TTS](https://unsloth.ai/docs/basics/text-to-speech-tts-fine-tuning)).
- Thông số 3050 Ti laptop: 2.560 CUDA core, 80 tensor core thế hệ 3, 4 GB GDDR6 128-bit, 192-224 GB/s, TGP 35-80 W, boost 1.035-1.695 MHz ([gpu101](https://gpu101.com/nvidia-rtx-3050-ti-laptop-gpu-review/), [windowscentral](https://www.windowscentral.com/nvidia-rtx-3050-ti-gpu-specs-what-you-need-know)).
- ƯỚC TÍNH đỉnh tensor bf16 (accumulate fp32): theo whitepaper GA102 (RTX 3090 = 82 SM, khoảng 71 TFLOPS dense; Rem nhớ con số này, chưa mở lại whitepaper trong phiên này), mỗi SM mỗi xung ≈ 511 FLOP, nên 20 SM x 1,4-1,7 GHz ≈ 14-17 TFLOPS. Laptop TGP thấp sẽ dưới mức này.
- ƯỚC TÍNH công việc: FLOP mỗi vị trí ≈ 2N (forward) + 2N (tính lại forward khi checkpoint) + 2N (backward chỉ tính gradient đầu vào, base đông cứng) ≈ 6 x 3,6e9 ≈ 2,2e10, cộng khoảng 5% cho attention ở L≈1.000. Dữ liệu 1.500 x 3 x 800 = 3,6e6 vị trí, tổng ≈ 8e16 FLOP. Ở 5 / 3 / 1,5 TFLOPS hiệu dụng (MFU 10-30%, bnb phải giải lượng tử mỗi lần dùng một Linear) lần lượt mất **4,5 / 7,5 / 15 giờ**. Đối chiếu với T4: T4 khoảng 65 TFLOPS fp16, gấp chừng 4 lần 3050 Ti, cộng chi phí QLoRA, ra khoảng 5-10 giờ cho lượng dữ liệu cùng cỡ. Hai cách tính khớp nhau.

## 7. Phương án nếu 4 GB không đủ

- **Giảm trong máy hiện có**: r8 (0,17 GB), L ≤ 800 (cắt bớt ref, ví dụ ref 100 frame), offload activation bằng `save_on_cpu`, giữ cả trạng thái optimizer ở CPU (LoRA nhỏ nên tự viết bước AdamW trên CPU cũng được; PCIe laptop chuyển 33M tham số mỗi bước vẫn ổn). LoRA chỉ trên q,k,v,o tiết kiệm thêm nhưng bài QLoRA cho thấy chất lượng giảm.
- **DeepSpeed trên Windows**: native từ 0.14.5 (8/2024), có single-GPU, LoRA, CPU offload; không có AIO/GDS nên không offload NVMe ([blog DeepSpeed Windows](https://github.com/deepspeedai/DeepSpeed/blob/master/blogs/windows/08-2024/README.md), [PyPI](https://pypi.org/project/deepspeed/)). Với LoRA nhỏ thì ZeRO-offload gần như vô ích, vì phần nặng là trọng số base đông cứng, mà ZeRO không lượng tử hoá base.
- **Mac M4 16 GB**:
  - mlx-audio đã có bản MLX của Higgs Audio v3 4B (chỉ suy luận; [docs](https://blaizzy.github.io/mlx-audio/models/tts/higgs_audio_v3/), [repo](https://github.com/Blaizzy/mlx-audio)); README không nhắc huấn luyện TTS.
  - `mlx_lm.tuner.linear_to_lora_layers` + `nn.value_and_grad` + `optim.AdamW` cho phép tự viết vòng LoRA trên module MLX bất kỳ ([gist awni](https://gist.github.com/awni/773e2a12079da40a1cbc566686c84c8f)). MLX có QLoRA 4/6/8-bit (mlx-lm-lora).
  - mlx-tune có LoRA TTS cho Orpheus, OuteTTS, Spark, CSM, Qwen3-TTS, không có Higgs ([mlx-tune](https://github.com/ARahim3/mlx-tune)).
  - Kết luận: khả thi về bộ nhớ (base 4-bit khoảng 2,3 GB, hoặc base bf16 8 GB trong 16 GB unified, khá chật), nhưng phải tự port loss đa codebook và bộ dữ liệu sang MLX: không có đường dựng sẵn. Kinh nghiệm cũ với PyTorch MPS ở dự án này (`voice-tuning.md`: bẫy `non_blocking` ra NaN, `batch_size=1`) cho thấy đường MPS cũng đi được nhưng tốn công gỡ lỗi.
- **GPU thuê 24 GB** (task 028): chạy công thức gốc LoRA bf16 khoảng 10 GB, không phải đổi gì, chất lượng làm chuẩn để so với bản QLoRA chạy local.
