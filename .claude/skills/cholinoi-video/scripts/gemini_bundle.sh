#!/bin/zsh
# Gom tệp tải lên Gemini cho một kịch bản dài (quy trình từ 28/11/2026: Gemini viết, Claude chỉ kiểm dữ kiện).
# Dùng: gemini_bundle.sh <film-dir> <out-dir>
# Ra: 01 bộ quy tắc, 02 bản mẫu Jian, 03 FACTS.md, 04.. mọi ref/*.txt (nguồn). Tệp 07/08 (bản cần sửa, lỗi dữ kiện) tạo tay khi sửa.
set -eu
FILM=${1:?film-dir}; OUT=${2:?out-dir}
P=~/Developer/projects/flow-ex/.claude; L=~/Developer/lemo-films/style-refs; K=$P/skills/cholinoi-video
mkdir -p "$OUT"
{
  echo "# BỘ QUY TẮC VIẾT LỜI ĐỌC KÊNH CHÔ LI (nguyên văn, đọc hết và tuân thủ từng điều)"; echo
  cat "$K/assets/gemini-antislop.txt"
  for f in "$P/rules/script-writing.md" "$P/rules/script-review.md" "$P/rules/script-fan-voice.md" \
           "$K/references/script.md" "$P/skills/write-video-script/references/vi-writing-guide.md" "$L/HUONG-DAN-VAN-PHONG-v2.md"; do
    echo; echo "=================================================="; echo "## TỆP: ${f:t}"; echo "=================================================="
    cat "$f"
  done
} > "$OUT/01-bo-quy-tac-viet-loi-doc.txt"
cp "$L/caesar-what-if.md" "$OUT/02-ban-mau-Jian-Caesar-what-if.txt"
cp "$FILM/FACTS.md" "$OUT/03-FACTS.txt"
n=4; for f in "$FILM"/ref/*.txt; do [ -f "$f" ] && { cp "$f" "$OUT/$(printf %02d $n)-nguon-${f:t}"; n=$((n+1)); }; done
ls -la "$OUT"
