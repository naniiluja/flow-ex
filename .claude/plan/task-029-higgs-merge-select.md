# Task 029 — Gộp LoRA, chạy trên Mac, chọn checkpoint

- **Vertical slice:** checkpoint → merge → mlx-audio local → bench → nghe mù
- **Depends on:** 028
- **Spec refs:** /Users/naniiluja/.claude/plans/lucky-booping-tome.md (Task 029)
- **MCP to use:** none
- **Gate (must be GREEN before the next slice):** `bench.py --model ~/Developer/voices/vy_higgs/v1/merged` ghi RESULTS.json; chủ kênh chọn bản bằng tai
- **Touches UI:** no
- **Runtime evidence:**

## Goal (one sentence)
Chọn checkpoint tốt nhất bằng số (CER, câu rác, thẻ trúng) rồi bằng tai chủ kênh, so với zero-shot và ElevenLabs.

## Acceptance criteria (verifiable)
- [ ] Bản gộp nạp được bằng mlx-audio, gen một câu CER < 0,1
- [ ] File nghe mù A/B/C/D gồm 2 checkpoint đứng đầu, zero-shot, ElevenLabs

## Test first (write before implementing)
Nạp bản gộp sai (trọng số thiếu) phải fail ở bước CER.

## Files to touch
- ~/Developer/voices/vy_higgs/merge.py — gộp LoRA
- ~/Developer/voices/bench-higgs/bench.py — chạy cho từng checkpoint

## Notes / best-practice sources
Lượng tử hoá thì chừa codec (license_pitfalls.md).
