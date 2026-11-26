# Task 027 — Bộ dữ liệu dạy Higgs cho giọng Vy

- **Vertical slice:** văn bản gắn thẻ → ElevenLabs v4 → cắt/lọc → mã hoá Higgs tokenizer → JSONL đã kiểm
- **Depends on:** 026
- **Spec refs:** /Users/naniiluja/.claude/plans/lucky-booping-tome.md (Task 027), research_notes/Fine tune Higgs TTS 3 giọng Vy/code_and_data.md
- **MCP to use:** none
- **Gate (must be GREEN before the next slice):** `verify_ds.py ~/Developer/voices/vy_higgs/data/train.jsonl` báo 0 lỗi, tổng 1,5-2 giờ; verify_ds bắt đủ 4 lỗi trên mẫu hỏng
- **Touches UI:** no
- **Runtime evidence:**

## Goal (one sentence)
Dựng 1,5-2 giờ dữ liệu giọng Vy có nhấn nhá và thẻ đúng chỗ, đúng định dạng chuỗi dạy của Higgs v3.

## Acceptance criteria (verifiable)
- [ ] ~60-70 phút ElevenLabs (Jolie Vy, tên tiếng Anh, thẻ đổi sang thẻ Higgs), 20-30 phút Vy v8 chép ra, 300-500 clip rehearsal có thẻ do Higgs gốc sinh
- [ ] Clip ≤ 480 khung, tham chiếu ≤ 6 s từ câu khác cùng nguồn, 3% eval
- [ ] Không ghi vào thư mục khoá ~/Developer/voices/vy

## Test first (write before implementing)
verify_ds.py phải báo lỗi với: clip > 480 khung, thiếu tham chiếu, thẻ ngoài 43 thẻ, thiếu EOC.

## Files to touch
- ~/Developer/voices/vy_higgs/data/* — script dựng (bản sao align/build/filter), verify_ds.py, train.jsonl, eval.jsonl
- ~/Developer/voices/vy_eleven/* — văn bản gắn thẻ và audio gen

## Notes / best-practice sources
ehabnegm/higgs-tts-3-4b-egy-phon training/v3/code/data_build.py
