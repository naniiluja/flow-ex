# Task 030 — Đưa giọng Higgs vào quy trình làm phim, cập nhật tài liệu

- **Vertical slice:** vy_higgs.sh mặc định → timing → check_pauses → qc_video, cùng rules/skill
- **Depends on:** 029
- **Spec refs:** /Users/naniiluja/.claude/plans/lucky-booping-tome.md (Task 030), .claude/rules/voice-tuning.md, .claude/skills/cholinoi-video/references/voice.md
- **MCP to use:** none
- **Gate (must be GREEN before the next slice):** đoạn 40 s phim thật qua vy_higgs.sh → timing → check_pauses.py FLAGS 0 → qc_video.py; `claude plugin validate` không lỗi
- **Touches UI:** no
- **Runtime evidence:**

## Goal (one sentence)
Giọng Vy Higgs thành đường mặc định cho phim mới, tài liệu và hook khớp thực tế, bản model được khoá và sao lưu.

## Acceptance criteria (verifiable)
- [ ] vy_higgs/v1 khoá chflags -R uchg, sao lưu D:\VoiceBackup
- [ ] Cập nhật voice-tuning.md, cholinoi-video SKILL.md, references/voice.md, references/formats.md, scripts/film_status.py; regex stage_hooks.py nếu chủ kênh muốn
- [ ] Dòng ghi công Boson trong references/publish.md nếu chủ kênh chọn công khai

## Test first (write before implementing)
film_status.py trên phim thử phải báo bước giọng Higgs.

## Files to touch
- .claude/rules/voice-tuning.md
- .claude/skills/cholinoi-video/SKILL.md, references/voice.md, references/formats.md, references/publish.md, scripts/film_status.py
- ~/Developer/lemo-films/style-refs/stage_hooks.py
- ~/Developer/voices/README.md

## Notes / best-practice sources
reports/Fine tune Higgs TTS 3 giọng Vy.md
