# Task 026 — Đường Higgs zero-shot đầu cuối, kèm bộ đo

- **Vertical slice:** văn bản → Higgs (mlx-audio) → wav 48 kHz → whisper soát → words.json → check_pauses
- **Depends on:** —
- **Spec refs:** .claude/rules/voice-tuning.md (Vy local), /Users/naniiluja/.claude/plans/lucky-booping-tome.md (Task 026)
- **MCP to use:** none
- **Gate (must be GREEN before the next slice):** `~/Developer/tools/higgs3/.venv-mlx/bin/python ~/Developer/voices/bench-higgs/bench.py --model base` ghi đủ RESULTS.json; `--model silent` báo FAIL; check_pauses.py chạy được trên words.json đầu ra
- **Touches UI:** no
- **Runtime evidence:**

## Goal (one sentence)
Một lệnh `vy_higgs.sh story.txt out.wav` trên Mac sinh lời đọc giọng Vy bằng Higgs zero-shot, khớp hợp đồng phim, kèm bộ đo dùng chung cho mọi checkpoint sau này.

## Acceptance criteria (verifiable)
- [ ] higgs_say.py gen từng câu, bỏ thẻ trước khi chấm whisper và đếm âm tiết, resample 24k→48k, file tạm trong .takes, chặn câu dài bất thường, mỗi lần gọi < 750 ký tự, temperature 0.8, top_k 50
- [ ] bench.py trên 30 câu cố định (tên tiếng Anh, từ đệm, 6 câu có thẻ) ghi CER, thời lượng, số câu rác, file nghe A/B
- [ ] Model giả trả im lặng cho CER = 1 và FAIL

## Test first (write before implementing)
bench.py --model silent phải FAIL trước khi có đường Higgs thật.

## Files to touch
- ~/Developer/voices/tools/higgs_say.py — runner mới (mô phỏng vy_say.py)
- ~/Developer/voices/tools/vy_higgs.sh — lệnh đầu cuối (mô phỏng vy_voice.sh)
- ~/Developer/voices/bench-higgs/bench.py — bộ đo
- ~/Developer/voices/bench-higgs/sentences.json — 30 câu cố định

## Notes / best-practice sources
research_notes/Fine tune Higgs TTS 3 giọng Vy/license_pitfalls.md (thông số suy luận, lỗi chạy rác)
