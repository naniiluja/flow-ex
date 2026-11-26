# Kế hoạch triển khai — flow-ex (auto-video)

> **Quy tắc thực thi: TUẦN TỰ NGHIÊM NGẶT + LÁT CẮT DỌC.** Làm đúng một task một lần, theo thứ tự.
> Mỗi task là một lát cắt mỏng xuyên qua mọi tầng nó chạm tới (DB + service + UI), KHÔNG chia theo tầng ("làm hết DB rồi mới tới API"), để lộ vấn đề tích hợp sớm.
> Không bắt đầu task N+1 khi gate của task N chưa GREEN (đã cài đặt + đã test + đã qua `/ccf:check`).
> Trạng thái `in-progress`/`in-review` được hook session-start đọc để nạp lại ngữ cảnh sau khi compact, luôn cập nhật trạng thái.

> **Ngoại lệ đã được chủ dự án phê duyệt cho iteration này (2026-09-17):** 7 task dưới đây chạy SONG SONG qua 7 agent trong worktree riêng, không theo hàng đợi tuần tự, vì đây là dự án cá nhân. Merge + commit dồn về một lần duy nhất ở cuối. Xem chi tiết ở `/Users/naniiluja/.claude/plans/t-i-mu-n-s-a-l-i-moonlit-giraffe.md`.

## Milestones

Iteration 3 (mở 2026-11-15): giọng Vy chạy trên Higgs TTS 3, chi tiết ở `/Users/naniiluja/.claude/plans/lucky-booping-tome.md`. Việc làm video hằng ngày vẫn đi qua skill.

> **Chỉ giữ iteration ĐANG chạy ở file này.** Khi mọi task của một iteration đều `done`, `/ccf:updatespec` chuyển nguyên phần đó sang `.claude/plan/ARCHIVE.md` và `git mv` các `task-NNN-*.md` vào `.claude/plan/archive/`. Một dòng đã đóng còn nằm ở đây vẫn bị hook session-start/Stop tính là việc đang mở, trong khi XÓA lịch sử sẽ mất bản ghi thật về những gì đã hoàn thành và vì sao. Vậy nên lưu trữ, không xóa.

<!-- Giữ phần hướng dẫn trạng thái TRÊN dòng này, không dưới "## Origin": việc lưu trữ nhóm nội dung từ một heading "## Origin" tới heading kế tiếp, chỉ phần văn bản TRƯỚC heading đầu tiên không bị cắt vào ARCHIVE.md. -->

## Origin: Iteration 3 — giọng Vy trên Higgs TTS 3 (fine-tune LoRA)

## Task backlog

| Task | Tên | Trạng thái | Predecessor |
|---|---|---|---|
| 026 | Đường Higgs zero-shot đầu cuối, kèm bộ đo | in-review | — |
| 027 | Bộ dữ liệu dạy Higgs cho giọng Vy | todo | 026 |
| 028 | Dạy LoRA Higgs trên RunPod | todo | 027 |
| 029 | Gộp LoRA, chạy trên Mac, chọn checkpoint | todo | 028 |
| 030 | Đưa giọng Higgs vào quy trình làm phim, cập nhật tài liệu | todo | 029 |
