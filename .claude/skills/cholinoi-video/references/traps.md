# Bẫy kỹ thuật đã gặp

- PATH phải có `~/Developer/lemo-films/.ffbin` (ffmpeg/ffprobe). Python có thư viện chạy bằng
  `uv run -q --with numpy --with pillow python ...`, không dùng Python hệ thống.
- Whisper: `~/Developer/projects/flow-ex/be/.whisper-cache/main -m .../ggml-medium.bin -l vi|ja -f x.wav`. Whisper gán sai
  mốc quanh khoảng lặng dài và hay bỏ chữ khi cửa sổ < 2,5 s.
- zsh: mẫu glob trong tham số (`--include=*.md`) phải để trong ngoặc kép.
- ffmpeg: `apad` + `-shortest` trong filter_complex treo vô hạn (dùng `apad=whole_dur` + `-t`); ffmpeg trong vòng
  `while read` cần `-nostdin`; ffmpeg 4.x của npm cần `aformat=sample_fmts=fltp:channel_layouts=stereo` sau `aresample`;
  loudnorm hai lượt, đừng dùng `core/render/mux.sh` của lemo.
- `silencedetect` có thể không thấy gì ở clip anime có nhạc nền: đo RMS mỗi 50 ms bằng numpy rồi chọn khoảng < -40 dB.
- f-string nhiều dòng sửa bằng script dễ để lại dòng `f"` cụt: chạy lại ngay để bắt SyntaxError.
- `ls -t` trên máy này là eza: dùng `/bin/ls -t`. Lệnh `cd` trong shell agent để lại tiến trình eza treo.
- Thư mục `~/Developer/lemo-films` từng bị xoá sạch file không phải video (2026-11-12): công cụ quan trọng có bản trong
  skill này và trong `~/Developer/voices`; kiểm đường dẫn còn tồn tại trước khi dùng.
- Agent dựng phim có thể chết im sau khi nén ngữ cảnh và để lại vòng khoanh giữ chỗ: kiểm đồng hồ trong transcript, grep
  placeholder trước khi tin kết quả.
- Gửi file cho chủ kênh: công cụ gửi file giới hạn ~30 MB; gửi bản 720p crf 23-24.
- Claude in Chrome `file_upload` giới hạn 10 MB: video luôn đăng qua API.
- ffmpeg 4 của npm (`.ffbin`) không giải mã AV1 (yt-dlp hay tải AV1): đọc hình bằng `/opt/homebrew/bin/ffmpeg` (bản 9, có
  libdav1d nhưng không có drawtext; chữ vẽ bằng PIL như `vsheet.py`).
- zsh không tách từ trong biến: `for r in "9.6 2.2"` rồi `$r` thành MỘT tham số; dùng `s:d` và `${r%%:*}`, hoặc hàm shell.
- Seek tới sát cuối file nguồn (clip kết thúc đúng cuối video) trả 0 khung: render.py lùi 1,5 s và giữ khung cuối.
- `split_check.py` báo hàng chục cờ giả khi whisper nghe sai tên riêng/số ở cuối câu; chỉ sửa cờ ≥ 0,18 s nằm giữa cụm từ
  thật (rút còn 0,1 s), ghi lại cờ giả trong báo cáo.
- Script soát `listen_check.py` coi chữ Việt đầu câu ("Quay", "Nghe", "Xong") là tên riêng: cờ giả, cần sửa công cụ.

- `check_pauses.py` và `pauses.py` bỏ qua chữ cuối câu dính ngoặc kép đóng (`ngươi.”`), nên khoảng nghỉ sau lời thoại
  trong ngoặc không được soát (phim Erina Over Heaven: chỉ 0,29 s). Đo tay bằng `LC_ALL=C ffmpeg … silencedetect`
  (locale dấu phẩy làm awk đọc sai số) rồi chèn bằng `insert_pause.py`.
- Bìa Short tải qua file input ẩn có lúc không ăn dù đã Lưu (Studio giữ khung tự động): luôn tải lại trang xem ô
  "Hình thu nhỏ", sai thì tải lại bìa và Lưu lần nữa.
- Thông báo "completed" của lệnh nền bọc nhiều bước (`nohup … &`, vòng `until` chờ) có thể tới khi tiến trình con còn chạy: xem log tìm dấu cuối (CHAIN_DONE) và `pgrep` render/ffmpeg rồi mới coi là xong.
- zsh: `rm -f build/cov/q_*.png` báo "no matches found" khi không có file (dùng `find … -delete`); `U="uv run …"` rồi `$U` không tách từ (viết lệnh đầy đủ hoặc tệp script); `for a in "95 41"` thành một tham số (dùng `${=a}`).
- macOS (BSD) `sed -i` đòi hậu tố: dùng `sed -i '' 's/a/b/' file`; viết `sed -i 's/…/' file` thì tên tệp bị coi là hậu tố và lệnh dừng với "undefined label".
