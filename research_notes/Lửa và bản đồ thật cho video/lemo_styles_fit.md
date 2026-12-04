# Chọn 5 phong cách lemo-opuscar cho Reel dọc 65 s về Leon Vance (lửa, khói, nổ, bản đồ)

Ghi chú chung về nguồn: mọi nguồn là file cục bộ (chỉ đọc, không sửa gì). Có HAI bản thư viện:
`/Users/naniiluja/lemo-opuscar` (git `143f387`, 2026-11-08, bản mới hơn, KHÔNG có thư mục `demo/` nào) và
`/Users/naniiluja/Developer/lemo-opuscar` (git `bebbbe1`, 2026-11-01, có `demo/` + `poster.jpg` cho 10 style:
archive-lighttable, caption-news, cel-anime-80s, hd-2d, kino-montage, scifi-toon, silent-film, visual-investigation,
watercolor, whiteboard). STYLE.md trích dẫn bên dưới lấy từ bản mới (`~/lemo-opuscar`). Style nào chưa có demo thì
lấy bằng `setup.sh demo <slug>` — [core/README.md](file:///Users/naniiluja/lemo-opuscar/core/README.md).

Đã có sẵn một bản dựng kiểu Historigraph cho chính câu chuyện này:
`/Users/naniiluja/Developer/lemo-films/vance-historigraph/render.py` (pycairo, 1080x1920, 30 fps, 580 dòng) có
`draw_map()` từ `assets/land.geojson` (Natural Earth), `b24()` có tham số `fire` cho 4 động cơ, `smoke_trail()`,
`flak()`, cảnh nổ (`explosion`), bản đồ Bắc Đại Tây Dương (Iceland, Newfoundland) —
[render.py](file:///Users/naniiluja/Developer/lemo-films/vance-historigraph/render.py). Ảnh lưu trữ đã có:
`assets/vance.jpg`, `vance_ltcol.jpg`, `b24.jpg`, `moh_card.jpg` (có `CREDITS.md`).

## Câu 1. Xếp hạng 5 phong cách hợp nhất cho câu chuyện này

### Takeaway
Thứ tự đề xuất: (1) Satellite Briefing cho bản đồ, (2) 1920s Newsreel ở biến thể "1940s wartime newsreel" cho
footage B-24 và lửa thật, (3) Constructivist Montage (kino-montage, chủ kênh từng khen), (4) Woodcut, phong cách
duy nhất mà STYLE.md dành màu cho "the thing that burns" và chữ không nằm trong hộp, (5) Archive Light Table cho
ảnh lưu trữ và thẻ huân chương. Không phong cách nào làm đủ cả bốn nhu cầu (máy bay, lửa, bản đồ, ảnh lưu trữ),
và cả năm đều xung đột với ít nhất một quy tắc của chủ kênh hoặc của khung dọc. Chi tiết ở dưới.

### Cited Findings

**Danh mục và bối cảnh chung**
- Thư viện có 66 style chia 11 nhóm; nhóm hợp chủ đề lịch sử/chứng cứ: "Edit & Documentary" (newsreel,
  visual-investigation, kino-montage, telestrator, news-package, caption-news...) và "Evidence Films"
  (satellite-briefing, briefing-board, archive-lighttable...) — [styles/README.md](file:///Users/naniiluja/lemo-opuscar/styles/README.md)
- Chủ kênh đã bỏ Visual Investigation: "Ảnh tĩnh + khung chữ (Visual Investigation) bị chê 'AI slop', không dùng
  lại" — [lemo-long-video.md](file:///Users/naniiluja/Developer/projects/flow-ex/.claude/rules/lemo-long-video.md).
  Thêm nữa, VI tự cấm cảnh cháy: "fire only inside evidence frames" và "No slow motion of fire or impact, no
  full-screen flames" — [visual-investigation/STYLE.md](file:///Users/naniiluja/lemo-opuscar/styles/visual-investigation/STYLE.md) dòng 12, 102.
- Kino Montage dọc đã được chủ kênh khen "ngon" (erina-coffin-short, 2026-10-30) — [lemo-long-video.md](file:///Users/naniiluja/Developer/projects/flow-ex/.claude/rules/lemo-long-video.md).

**#1 Satellite Briefing** — [satellite-briefing/STYLE.md](file:///Users/naniiluja/lemo-opuscar/styles/satellite-briefing/STYLE.md)
- Không khí: "Real satellite imagery of a real place, graded down to an analyst's grey, with thin white
  measurement lines"; một cú zoom liền từ quỹ đạo xuống mặt đất ("Scale is the camera").
- Bản đồ là thế mạnh: phép "range line" ("Mark the destination, grow a ticked line from A to B... land on the
  number") hợp đường Wimereux → bờ Anh; "The dive and the climb" và kết "the climb back to orbit" hợp cảnh C-54
  biến mất trên Đại Tây Dương. Nguồn ảnh nền hợp lệ: "USGS Landsat... NASA Blue Marble, MODIS, VIIRS"; đường bờ
  từ Natural Earth.
- Máy bay và ảnh lưu trữ: không phải ngữ pháp gốc. "Nothing on the ground is drawn, stylised or generated"; nét
  đánh dấu là "hairlines 1.2–2.6 px with a dark halo". Máy bay chỉ có thể vào như một dấu (mark) trên lớp overlay.
- Màu: "Neutral ground: grey... White means measured", một màu nhấn (ví dụ amber `#FFBE55`), "No false-colour ramps".
- Phụ đề: "a transcript strip at the bottom left: a 2 px white rule, a dark plate fading right" — đây là chữ trên
  nền tối, chủ kênh không thích.

**#2 1920s Newsreel (biến thể 1940s)** — [newsreel/STYLE.md](file:///Users/naniiluja/lemo-opuscar/styles/newsreel/STYLE.md)
- Biến thể có ghi sẵn: "1940s wartime newsreel (deeper voice, maps with arrows, march music)" (§11 Era). Nhưng §11
  Tone cũng cảnh báo giọng vui "not for disasters and deaths, where the jaunty grammar is wrong" (chuyện có phi công
  chết và Vance mất tích: phải dùng nhánh "straight reportage").
- Máy bay, lửa: đây là style dựng từ footage thật ("An edit style... cut from real archive material"), nguồn gợi
  ý "U.S. National Archives (films...): federal works are public domain", nên lửa/khói/flak là footage thật chứ
  không vẽ.
- Bản đồ: "The map spread. A projected outline (Natural Earth, Albers...), dotted arcs from the source city drawn
  on the beat with telegraph clicks, star pulses on arrival".
- Ảnh/tài liệu: "Document underline", "Grease-pencil freeze", "spinning paper" (tờ báo có thể đưa tin Medal of Honor).
- Xung đột: khung "Gate: 1480 × 1080 inside 1920 × 1080 (1.37:1)... Nothing is ever drawn outside the gate";
  place card là "dark box with an inset 2 px cream frame"; phụ đề nằm trên "a dark strip across the bottom of the
  gate (180 px... ≈ 93–96 % #0a0908)". Cả hai là chữ trong hộp tối.
- Màu: "Monochrome warm silver... No colour accents, no sepia wash..., no colourised archive" → lửa sẽ là xám bạc.

**#3 Constructivist Montage (kino-montage)** — [kino-montage/STYLE.md](file:///Users/naniiluja/lemo-opuscar/styles/kino-montage/STYLE.md)
- Không khí: "Real archive footage, photographs and documents, printed as one ink-and-paper poster with a single
  red, and cut on a machine beat". Màu: Red `#D52B1E`, Ink `#141210`, Paper `#EDE4D0`; "Everything photographic is
  ink-on-paper; nothing else has colour".
- Bản đồ: format "Map + iris: a document map pushes in, a red circle is drawn round the place, the circle opens onto
  the site" (hợp: khoanh Wimereux rồi mở ra footage flak).
- Số đếm: "Count the many: a counter driven by the cuts" (3/4 động cơ, 3½ tuổi). Tài liệu: "the actual sentence on
  the scan gets a red bar" (trích văn bản Medal of Honor citation).
- Xung đột: "The collective over the individual... a single face is never the protagonist" (truyện xoay quanh một
  người là Vance). Footage không đúng sự kiện phải gắn tag: "If the footage is not of the subject itself, the tag
  says what it really is". Phụ đề "bottom left, ink bar at 90 %, a 10 px red tick" = chữ trên thanh tối.

**#4 Woodcut** — [woodcut/STYLE.md](file:///Users/naniiluja/lemo-opuscar/styles/woodcut/STYLE.md)
- Không khí bi tráng, hợp chuyện có người chết: tham chiếu "Frans Masereel... Lynd Ward... Käthe Kollwitz".
  Câu mở: "One colour at most, and only for the thing that burns."
- Lửa: "The colour is reserved for the one thing that matters (a flame, molten metal...)"; "Examples of a plate: a
  burnt copper-orange for heat"; "camera, particles, fire and light on ones (24 fps)... only fire and liquids
  re-cut every 2 frames, as deliberate boil"; "Light is carved. A burst of radial cuts from a point"; dao "Stab...
  snow, sparks"; bẫy: "Steam or smoke on top of the subject reads as flames → draw it behind".
- Ảnh lưu trữ: "Filter a sculpt or a frame into form-following cuts. Fits content like: a portrait of a real person
  drawn from a photo; a machine part; an archive image re-cut" (hàm `woodcutFilter`).
- Bản đồ: chỉ có "Track with the knife tip... a route drawn on a map" và "a disease receding on a map"; không có
  trình vẽ bản đồ địa lý.
- Chữ: "Captions are letterpress in the paper margin, below the plate... They never cover the image" — KHÔNG có
  hộp tối, hợp sở thích chủ kênh.

**#5 Archive Light Table** — [archive-lighttable/STYLE.md](file:///Users/naniiluja/lemo-opuscar/styles/archive-lighttable/STYLE.md)
- Không khí: "Clean, modern and quiet, with no vintage filter"; "Real archive objects (glass negatives, slides,
  letters, telegrams, clippings...) lie on a cool, backlit light table. A loupe comes down on one of them".
- Ảnh lưu trữ và thẻ huân chương là thế mạnh: "Into the photograph... gains layered depth and a subject drifts";
  "Two records, held side by side"; "The table becomes the index" (kết). Nguồn: "the Library of Congress...,
  Smithsonian Open Access (CC0)..., NARA".
- Bản đồ, máy bay, lửa: không có ngữ pháp riêng; một bản đồ chỉ có thể là một vật (tờ bản đồ in) nằm trên bàn.
  "No film damage, no sepia, no halftone."
- Xung đột: số đọc "sits in a dark caption plate"; phụ đề "on a dark plate with a 3 px signal-coloured edge"
  (`rgba(14,15,17,0.74)`).

**Ứng viên bị loại hoặc dự bị**
- Copperplate Engraving: có use case "Map / site plan: place → insets → legend" và "Hand colouring... a flag on a
  historical map"; "Tone is made of lines, never of fills"; không có lửa — [engraving/STYLE.md](file:///Users/naniiluja/lemo-opuscar/styles/engraving/STYLE.md).
- Engineering Briefing Board: ảnh cắt rời thật trên bảng trắng, "Ride the dimension line" để đo quãng đường;
  "No licensable photo of a real thing → draw it in marker as a sketch"; không có bản đồ địa lý, không có lửa;
  phụ đề "a frosted acrylic strip" — [briefing-board/STYLE.md](file:///Users/naniiluja/lemo-opuscar/styles/briefing-board/STYLE.md).
- Halftone Dossier: giọng hài/pop-art, nhân vật hoạt hình, "caption bar: a dark-ink rounded pill" — lệch tông chuyện
  tử nạn — [halftone-dossier/STYLE.md](file:///Users/naniiluja/lemo-opuscar/styles/halftone-dossier/STYLE.md).
- Blueprint: "3D rendering never", "people appear only as a hand shadow"; có thể vẽ B-24 dạng bản vẽ kỹ thuật;
  một màu tem đỏ duy nhất — [blueprint/STYLE.md](file:///Users/naniiluja/lemo-opuscar/styles/blueprint/STYLE.md).
- Broadcast News Package: quy trình ảnh ưu tiên "Generated illustrative plates" có tag "AI 生成画面", cấu trúc rundown
  nhiều tin — không hợp — [news-package/STYLE.md](file:///Users/naniiluja/lemo-opuscar/styles/news-package/STYLE.md).
- Sports Telestrator: khung bắt buộc là bóng đá (score bar, "HOME n – n AWAY") — [telestrator/STYLE.md](file:///Users/naniiluja/lemo-opuscar/styles/telestrator/STYLE.md).
- 60s Spy Titles: "Flat, opaque inks... Abstraction down to silhouettes"; có thể vẽ máy bay cắt giấy, nhưng là
  ngữ pháp title sequence, không có bản đồ — [spy-titles/STYLE.md](file:///Users/naniiluja/lemo-opuscar/styles/spy-titles/STYLE.md).

### Inferences
- Mỗi style chỉ giỏi một hoặc hai nhu cầu. Cách khả thi nhất: chọn MỘT style làm khung, rồi chọn style mà nhu cầu
  khó nhất (lửa động cơ + flak) nằm trong ngữ pháp gốc. Newsreel và kino-montage giải lửa bằng footage NARA thật;
  woodcut giải bằng lửa khắc; satellite và lighttable không có lửa.
- Không có footage của chính chuyến bay Vance (suy luận, chưa kiểm). Footage B-24 trúng flak khác chỉ là cảnh
  minh hoạ; kino-montage bắt buộc gắn tag nói rõ, newsreel thì không, nên dùng newsreel cũng phải tự ghi nguồn
  trung thực.
- Mọi lớp phụ đề "dark plate/strip" của satellite, newsreel, kino, lighttable xung đột với ghi nhớ "No boxed text"
  của chủ kênh. AGENTS.md cấm sửa STYLE.md, nên muốn bỏ hộp tối thì phải làm "style của mình" theo MY-STYLES.md
  (ghi thay đổi vào `CHANGES.md`). Woodcut là style duy nhất trong top 5 không cần đổi điểm này.
- Khung dọc: newsreel có gate 1.37:1 cố định; ở 1080x1920 gate sẽ chỉ chiếm khoảng 1080x788 ở giữa, phần trên dưới
  đen, trái với quy tắc retention "Hình chiếm trọn bề ngang và cao ≥ 1.250 px" — [video-retention.md](file:///Users/naniiluja/Developer/projects/flow-ex/.claude/rules/video-retention.md).
  Đây cũng là một điểm phải đổi qua MY-STYLES.

### Gaps
- Chưa xem poster/demo của satellite-briefing, newsreel, woodcut (không có trong cả hai bản thư viện cục bộ); thẩm
  định "đẹp hơn" chỉ dựa trên STYLE.md và thư viện gallery chưa mở.
- Chưa kiểm có footage NARA public domain nào cho B-24 của 489th Bomb Group hay riêng chuyến 5/6/1944.

## Câu 2. Engine, file renderer, lửa/khói/nổ và bản đồ sẵn có của từng style; quy tắc STYLE.md

### Takeaway
Satellite (WebGL2 shader) và Archive Light Table (WebGL shader) mạnh về camera và ảnh thật nhưng không có lửa. Newsreel
và kino-montage là Canvas 2D dựng footage, lửa đến từ footage. Woodcut là canvas mặt nạ + WebGL2 compositor, có lửa
khắc và boil nhưng không có bản đồ. Không style nào có trình vẽ bản đồ địa lý sẵn trừ satellite (ảnh vệ tinh) và
newsreel (Natural Earth outline, Albers). Code `b24()`/`smoke_trail()`/`flak()` của bản Historigraph cũ có thể
chuyển ý tưởng nhưng phải vẽ lại theo ngữ pháp từng style.

### Cited Findings

| Style | Engine | File renderer (theo STYLE.md §Engine) | Lửa/khói/nổ sẵn có | Bản đồ sẵn có |
|---|---|---|---|---|
| Satellite Briefing | WebGL2 plate shader + overlay 2D | `demo/engine.js` (`makeCamera`, `project()/unproject()`, nested plates, time scans, analyst grade, printed-map layer, whip blur), `demo/overlay.js` (hairlines, brackets, `readout`, `subtitle`), `demo/tools/` (`fetch_landsat.py`, `plates.py`, `vectors.py`, `mapfield.py`, `growth.py`) | Không; khói chỉ xuất hiện như bẫy: "Plumes and haze cross water as bright diagonal bands: swap the scene" | Có: quả cầu ray–sphere, ảnh vệ tinh lồng nhau, lớp bản đồ in |
| 1920s Newsreel | Canvas 2D, footage chuỗi JPEG | `tools/prep.py` (`grade()`), `filmLook()`, `sceneLogo()` (`sunburst()`, `beams()`, `globe()`, `decoTitle()`), `pencil()` + `ring()`, `subBand()`, `demo/tools/footage.py`, `audio/mix.py` (`period_voice()`), `tools/subcheck.mjs`, `tools/final_asr.py` | Không vẽ; dùng footage thật | Có: "map spread" Natural Earth Albers, cung chấm, sao |
| Kino-montage | Canvas 2D, một trang, `render(t)` stateless | `demo/index.html` (`txt()`, `reg()`, `slam()`, `flash()`, `flicker()`, `shake()`, `slant()`, `cover()`, `clipImg()`, `mapXf()`, `mapToScreen()`), `demo/tools/prep.py`, `fonts.py`, `cues.mjs`, `demo/audio/mix.py`, `rhythm_report.py` | Không vẽ; dùng footage thật | Có một phần: bản đồ là ảnh scan tài liệu + vòng đỏ + iris (`mapXf`), không phải bản đồ vector |
| Woodcut | Canvas mặt nạ (đen = chưa khắc) + màu plate, WebGL2 compositor in ấn | `demo/engine/index.js` (`shape`, `cutAlong`, `hatch`, `flecks`, `rays`, `drawStrokes`, `plate`, `woodcutFilter`, `makePrinter(W,H).render`), `demo/trans.js` (paper peel), `demo/hands.js` | Có ngữ pháp: lửa ở color plate, re-cut mỗi 2 khung, `rays` (ánh sáng khắc), `flecks` (tia lửa) | Không; chỉ `cutAlong` để khắc đường đi |
| Archive Light Table | WebGL shader + canvas 2D cho nét | `demo/film.js` (`IT`, `toW()/toT()`, `CAM`, `w2s()`, `dive()`, `shot(t)`, `int2s()`, shader `lightTable`/`paper`/`negative`/`parallax`, overlay `annot`/`measure`/`compare`/`indexPanel`), `demo/tools/prep.py` | Không | Không |

Nguồn từng hàng: [satellite-briefing/STYLE.md §10](file:///Users/naniiluja/lemo-opuscar/styles/satellite-briefing/STYLE.md),
[newsreel/STYLE.md §2, §8](file:///Users/naniiluja/lemo-opuscar/styles/newsreel/STYLE.md),
[kino-montage/STYLE.md §6, §11](file:///Users/naniiluja/lemo-opuscar/styles/kino-montage/STYLE.md),
[woodcut/STYLE.md §5, §10](file:///Users/naniiluja/lemo-opuscar/styles/woodcut/STYLE.md),
[archive-lighttable/STYLE.md §10](file:///Users/naniiluja/lemo-opuscar/styles/archive-lighttable/STYLE.md).

- Kiểm trong demo cục bộ: grep "smoke|flame|explos|burn" trong `kino-montage/demo/index.html` chỉ trúng chú thích
  phụ đề "burned in"; trong `visual-investigation/demo/index.html` chỉ trúng chữ trích dẫn ("first open flame") —
  không có hàm lửa — [kino-montage/demo/index.html](file:///Users/naniiluja/Developer/lemo-opuscar/styles/kino-montage/demo/index.html).
  Bản đồ kino là ảnh scan brochure: `const MAP = { sx: 151, sy: 1080, ... }`, `function mapXf(t)` (dòng 175-179).
- Style KHÁC có hiệu ứng lửa/khói/hạt dựng sẵn (có thể học kỹ thuật, không mượn cho style khác): hd-2d
  ("fire is a pixel atlas stepping at ~10 fps", `demo/fx.js` "particles, rain"; `kit.js` "pixel fire"), lowpoly-island
  ("smoke puffs"), brick-toy ("fire, smoke... built from plates"), shadow-puppet ("flame tongues with a fat base",
  "Smoke with lighter is invisible on bright cloth → dark wisps"), memphis-diorama ("particles (rain, snow, petals,
  smoke)") — [hd-2d/STYLE.md](file:///Users/naniiluja/lemo-opuscar/styles/hd-2d/STYLE.md),
  [shadow-puppet/STYLE.md](file:///Users/naniiluja/lemo-opuscar/styles/shadow-puppet/STYLE.md),
  [lowpoly-island/STYLE.md](file:///Users/naniiluja/lemo-opuscar/styles/lowpoly-island/STYLE.md).

**Trích quy tắc STYLE.md theo từng style (bảng màu / chữ / chuyển động / điều cấm)**
- Satellite: màu "ground #070B0E → #A1A7A9, marks #F2F5F6, reading #FFBE55"; chữ "a light condensed grotesk for the
  reading (96–130 px, e.g. Barlow Condensed); a monospace for instruments... IBM Plex Mono"; "Nothing below 20 px";
  chuyển động "The camera never stops... No frozen frame longer than a second"; cấm "No crossfades between unrelated
  places, no hard cuts inside a zoom", cấm ảnh "Google Earth/Maps, Bing, Esri..., AI-generated imagery".
- Newsreel: chữ Limelight cho ident, Oswald 600 cho "PLACE · DATE"; cắt "1–2.5 s" cho footage, "never a static frame
  longer than ~1 s"; chuyển cảnh "iris close/open, diagonal hard wipe..., clock wipe..., spinning paper" mỗi cái một
  lần; cấm "No cross-dissolves between stories, no modern whip pans, no zoom blur"; "Archive film upscaling: at most
  ~2.5×"; nhạc "190–220 BPM" (biến thể 1940s đổi thành march).
- Kino: "120 BPM: beat 0.5 s, bar 2 s"; "Shot length: 0.5–2 s for footage"; chữ Oswald 600–700 cho số "230–440 px";
  "Type is structure... Never floating captions"; cấm "no centred headline with bullets, no slide transitions";
  "Red is never laid on red"; "archive film ≤ 2.5× its source pixels".
- Woodcut: "Characters on twos (12 fps); camera, particles, fire and light on ones (24 fps)"; chữ "IM Fell English,
  OFL... around 40–44 px"; "Nothing fades in"; chuyển cảnh "hard cut (new impression) or the peel; never a dissolve";
  "Black is the wood, white is what the knife removed"; không là "a black-and-white photo run through a threshold
  filter (the cuts must follow the form)".
- Archive Light Table: "table #F7F9FB, ink #15171A, signal #FF5A1F"; mono "IBM Plex Mono, 17–34 px; readings 74–120
  px"; "24 fps on ones"; "loupe lands with a fast ease-out (≈ 0.4 s)"; chuyển cảnh chỉ bằng kính lúp, "no cuts,
  fades to black or page turns between objects"; cấm "Vintage creep: no sepia, no halftone".

### Inferences
- Lửa động cơ cho từng style (đề xuất, chưa dựng thử):
  - Satellite: máy bay là một dấu hairline trên lớp overlay, khói là vệt nét đứt (STYLE.md: "dashes for history and
    claims"), chỗ trúng flak là một reading màu amber. Muốn lửa thật thì phải thêm lớp hạt, trái với "marks are thin,
    white, sparse".
  - Newsreel/kino: lửa, khói, flak lấy từ footage NARA chấm điểm cùng một grade; cảnh "3 trong 4 động cơ tắt" là
    freeze + vòng bút chì (newsreel) hoặc freeze + vòng đỏ + counter (kino). Phải thêm: script tìm và cắt footage,
    và (khung dọc) bố cục cửa sổ dọc.
  - Woodcut: thêm một module khắc B-24 (sculpt height field hoặc `woodcutFilter` trên ảnh `b24.jpg`), lửa ở color
    plate cam đồng, khói vẽ phía sau máy bay theo bẫy §9, flak bằng `rays` + `flecks`. Phải thêm: trình chiếu bản
    đồ Natural Earth thành đường khắc `cutAlong`.
  - Lighttable: lửa chỉ xuất hiện bên trong ảnh lưu trữ (photograph space). Phải thêm: một tờ bản đồ in làm vật
    trên bàn; máy bay chỉ là ảnh.
- Hàm `flak()`, `smoke_trail()`, `b24(fire=...)` trong `vance-historigraph/render.py` là tài sản tái dùng về THỜI
  ĐIỂM (neo vào từ `at('flak')`, `at('explosion')`), không tái dùng được về hình (pycairo phẳng, sai ngữ pháp mọi style).

### Gaps
- Không đọc mã nguồn engine của satellite-briefing, newsreel, woodcut (demo chưa tải); tên hàm chỉ lấy từ STYLE.md.
- Không biết engine WebGL của satellite có chạy ổn ở 1080x1920 không (camera và quả cầu được thiết kế cho 16:9).

## Câu 3. Quy trình dựng và render một phim lemo-opuscar; thời gian render; độ nghiêm của STYLE.md

### Takeaway
Quy trình: brief một lần → TREATMENT.md (ba cấu trúc) trước khi mở demo → style frame bằng code thật → (storyboard
nếu được yêu cầu) → giọng → kiểm ASR → nhạc → hình → mix → `video.mjs` → `mux.sh` → tự soát. STYLE.md là bất biến
("fixed... Keep all of it"); muốn đổi phải tạo style riêng ngoài thư viện. Render các demo mất từ khoảng 15 s đến vài
phút cho ~1.400 khung; Reel 65 s dọc ở 24-30 fps là 1.560-1.950 khung.

### Cited Findings
- "STYLE.md is fixed: the style's invariants (look, colour, type, motion, camera grammar, sound palette, native moves,
  pitfalls). Keep all of it." và "Everything else is yours to direct" — [AGENTS.md](file:///Users/naniiluja/lemo-opuscar/AGENTS.md).
- "Treatment first, demo later. Write your own TREATMENT.md, with three candidate structures..., before you open
  DEMO.md"; ngoại lệ cho style Edit & Documentary: được dùng công cụ tìm footage (`footage.py`) trước — [AGENTS.md](file:///Users/naniiluja/lemo-opuscar/AGENTS.md).
- "Never build inside styles/: copy what you need into the film's project folder"; "don't edit core/ or styles/ for
  a user's film" — [AGENTS.md](file:///Users/naniiluja/lemo-opuscar/AGENTS.md).
- Workflow 6 bước: Brief → Treatment → Look → Storyboard (chỉ khi được yêu cầu) → "Produce. Voice → check → score
  (can run in parallel) → animation → mix → render" → "Self-check and deliver" — [AGENTS.md](file:///Users/naniiluja/lemo-opuscar/AGENTS.md).
- Mặc định "1920×1080 at 24 fps... other sizes (vertical 1080×1920, for example) with --size WxH on the render tools";
  "Not the demo again... At least four of the six must differ" — [DIRECTOR.md](file:///Users/naniiluja/lemo-opuscar/DIRECTOR.md).
- Bản đồ (DIRECTOR §13): "No borders unless the film is about them. Draw coastlines, terrain, imagery or streets,
  without national or provincial borders. Prefer a regional view to a world map"; "CREDITS names the map data, its
  source and its view" — [DIRECTOR.md](file:///Users/naniiluja/lemo-opuscar/DIRECTOR.md).
- Hợp đồng trang: `window.READY`, `window.render(t)` "deterministic", `window.DUR`, `window.EV`, `window.TEXTS(t)`;
  lệnh `node core/render/video.mjs <demo> [--fps 24] [--workers 3]` ("up to 6 workers"), `still.mjs`, `events.mjs`,
  `readcheck.mjs`, `sheet.py`, `srt.py`, `sh core/render/mux.sh video.mp4 mix.wav out.mp4 [fps=24] [grain=2]` (loudnorm
  hai lượt −14 LUFS, true peak ≤ −1 dBTP); TTS `core/tts/tts.py` (Kokoro), `asr_check.py` — [core/README.md](file:///Users/naniiluja/lemo-opuscar/core/README.md).
  Thư mục `core/render/`: `browser.mjs events.mjs mux.sh page.mjs readcheck.mjs serve.mjs sheet.py slot.mjs srt.py
  still.mjs video.mjs`.
- "Draw for the frame you render... pass --size WxH (e.g. 1080x1920) to every render tool and lay the page out from
  innerWidth × innerHeight" — [TECHNIQUE.md](file:///Users/naniiluja/lemo-opuscar/TECHNIQUE.md).
- Thời gian render đo trong DEMO.md: woodcut "4 workers ≈ 45 s for 1404 frames" ([woodcut/DEMO.md](file:///Users/naniiluja/lemo-opuscar/styles/woodcut/DEMO.md));
  halftone "900 frames ≈ 0.24 s/frame/worker" ([halftone-dossier/DEMO.md](file:///Users/naniiluja/lemo-opuscar/styles/halftone-dossier/DEMO.md));
  risograph "960 frames, ~2–4 min with 3 workers"; scifi-toon "1380 frames ≈ 15 s with 4 workers"; memphis "≈ 2.5 min
  on an M-series Mac, 4 workers" (60 fps); kino-montage: chuẩn bị footage "~2 min", render 1.440 khung, nguồn tải
  "~95 MB" ([kino-montage/DEMO.md](file:///Users/naniiluja/lemo-opuscar/styles/kino-montage/DEMO.md)); newsreel tải
  nguồn "~500 MB, first run only" ([newsreel/DEMO.md](file:///Users/naniiluja/lemo-opuscar/styles/newsreel/DEMO.md));
  satellite: "allow 3–4 GB for cached scenes" ([satellite-briefing/STYLE.md](file:///Users/naniiluja/lemo-opuscar/styles/satellite-briefing/STYLE.md)).
- Kinh nghiệm cục bộ của dự án: "Render 1080p30 tốn khoảng 2 s mỗi 1 s phim (video.mjs --workers 5)" (hd-2d); "Không
  dùng core/render/mux.sh với ffmpeg 4.4 của @ffmpeg-installer: look-ahead 3 s của loudnorm làm nó báo nhầm 'truncated
  audio'" — [lemo-hd2d-video.md](file:///Users/naniiluja/Developer/projects/flow-ex/.claude/rules/lemo-hd2d-video.md).
  Ghi nhớ "One render at a time... 3 parallel Chrome renders crashed the 16 GB Mac" (MEMORY.md của dự án).
- Đổi style thành của riêng: "Confirmed styles live in ~/lemo-my-styles/"; mỗi quyết định ghi vào `CHANGES.md`
  ("section, base, now, why"); "Never write into styles/" — [MY-STYLES.md](file:///Users/naniiluja/lemo-opuscar/MY-STYLES.md).
  Thư mục `~/lemo-my-styles` hiện CHƯA tồn tại.

### Inferences
- Reel 65 s ở 30 fps = 1.950 khung; theo tốc độ các demo Canvas 2D (woodcut ~0,13 s/khung với 4 worker) thì vài phút;
  style WebGL nặng (satellite) có thể lâu hơn, chưa đo.
- Muốn bỏ hộp chữ tối và đổi gate sang dọc mà vẫn đúng quy trình thì nên làm 1-2 "my style" (ví dụ newsreel-1944-doc)
  theo MY-STYLES.md, thay vì lặng lẽ phá STYLE.md.

### Gaps
- Không có số đo render nào ở khung 1080x1920 cho năm style được chọn.

## Câu 4. Hiệu ứng dùng chung trong core (fx, hạt, nhiễu)

### Takeaway
`core/` KHÔNG có thư mục `fx`, không có hệ hạt, lửa hay khói dùng chung. Chỉ có tiện ích nhiễu/easing (`core/lib.js`),
hậu kỳ three.js (`core/three/post.js`), pass CRT (`core/post/crt.js`), font, HDRI. Lửa/khói phải tự viết trong thư
mục phim (hoặc học từ demo hd-2d/shadow-puppet/woodcut).

### Cited Findings
- `core/` gồm `assets/polyhaven`, `audio/` (`sampler.py`, `pluck.py`, `sfx.py`), `fonts/`, `post/crt.js`, `render/`,
  `three/post.js`, `tts/`, `lib.js` (liệt kê thư mục `/Users/naniiluja/lemo-opuscar/core`).
- `core/lib.js` (44 dòng): "seeded random mulberry, hash, vnoise, clamp, lerp, seg..., easing on 0–1 (ss, eio, eo,
  ei, back, spring), monotone/track interpolation, envelope env"; `core/three/post.js`: "physical depth of field,
  GTAO, bloom, colour grade, 2× supersampling"; `core/post/crt.js`: "WebGL2 CRT / VHS pass over a 2D canvas" —
  [core/README.md](file:///Users/naniiluja/lemo-opuscar/core/README.md), [core/lib.js](file:///Users/naniiluja/lemo-opuscar/core/lib.js).
- Âm thanh dùng chung có: `core/audio/sfx.py` "procedural foley...: filters, envelopes, click, whoosh, thump, ding...,
  compress, limit" (có thể dựng tiếng nổ/flak) — [core/README.md](file:///Users/naniiluja/lemo-opuscar/core/README.md).

### Inferences
- `vnoise` + `mulberry` đủ để viết một hệ hạt khói/lửa xác định (deterministic theo `t`), đúng hợp đồng
  `render(t)`. Hệ hạt phải là hàm thuần của `t` (không trạng thái tích luỹ), nếu không render nhiều worker sẽ lệch khung.

### Gaps
- Không có tài liệu nào trong thư viện về hiệu ứng nổ dùng chung; cách làm cụ thể phải lấy từ demo hd-2d (`fx.js`,
  `kit.js`), có sẵn ở `/Users/naniiluja/Developer/lemo-opuscar/styles/hd-2d/demo/`, chưa đọc.
