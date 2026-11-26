# Task 028 — Dạy LoRA Higgs trên RunPod

- **Vertical slice:** JSONL → pod GPU → train → checkpoint về Mac → pod tắt
- **Depends on:** 027
- **Spec refs:** /Users/naniiluja/.claude/plans/lucky-booping-tome.md (Task 028), research_notes/Fine tune Higgs TTS 3 giọng Vy/hardware_hyperparams.md
- **MCP to use:** none
- **Gate (must be GREEN before the next slice):** dry run 20 bước loss giảm; ≥ 6 checkpoint + log eval_loss; pod đã tắt (xác nhận qua API)
- **Touches UI:** no
- **Runtime evidence:**

## Goal (one sentence)
Dạy LoRA r32/α64 trên 7 phép chiếu, đóng băng audio_embedding/audio_head, lr 3e-5, batch 1×16, 3 epoch, lưu mỗi nửa epoch.

## Acceptance criteria (verifiable)
- [ ] runpod.sh tạo pod, đẩy dữ liệu + code ehabnegm ghim commit, chạy, kéo checkpoint, tắt pod kể cả khi lỗi (trap EXIT)
- [ ] Không dùng --lora-modules-to-save audio_embedding,audio_head

## Test first (write before implementing)
Dry run 20 bước trên 16 mẫu phải cho loss giảm; script cố ý lỗi phải vẫn tắt pod.

## Files to touch
- ~/Developer/voices/vy_higgs/train/runpod.sh — tạo pod, dạy, kéo về, tắt pod
- ~/Developer/voices/vy_higgs/train/config.yaml — siêu tham số

## Notes / best-practice sources
Cần RUNPOD_API_KEY trong ~/Developer/voices/.env (chủ kênh tự tạo tài khoản, tự nạp tiền).

## Đổi hướng (2026-11-15): dạy QLoRA trên laptop, không thuê RunPod

Chủ kênh không thuê GPU ("full local cũng đc", "cứ render ở laptop với công suất cao nhất"). Nghiên cứu:
`research_notes/Higgs QLoRA local giọng Vy/qlora_4gb_feasibility.md`. Mục tiêu giọng đổi sang ElevenLabs "Jolie Vy"
(chủ kênh chọn cấu hình C, tham chiếu ElevenLabs 20 giây).

- Máy: laptop Helios 300, RTX 3050 Ti 4 GB, `ssh sould@192.168.1.20`, venv `D:\higgs\.venv` (torch 2.8 cu126,
  transformers 5.23, peft 0.21.3, bitsandbytes 0.50.2), model ở `D:\higgs\models\`.
- Code: `train.py` của ehabnegm ghim commit `365fef64` không sửa, bọc bằng `vy_higgs/train/run_qlora.py` +
  `qlora_load.py` (NF4 double quant, embedding chữ ở RAM CPU, `is_loaded_in_4bit`, không gọi
  `prepare_model_for_kbit_training`, DataLoader 0 worker).
- Số đo thật (`qlora_probe.py 16 480 150`): nạp 1,94 GB; chuỗi 809 vị trí đỉnh 3,08 GB, reserved 3,76 GB/3,98 GB;
  3,4 s/mẫu. LoRA r16/α32 (r32 không đủ chỗ).
- Gate mới: ≥6 checkpoint + `eval_loss` trong log, không còn tiến trình python trên laptop khi xong.
