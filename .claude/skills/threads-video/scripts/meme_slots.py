# meme_slots.py <show|check|skip> <film-folder>   (2026-12-01, owner: "flow phân tích, báo cần 3 meme, người dùng up hình, rồi mới gen")
# The meme gate between writing a film (film_template.py) and generating its voice (run_film.sh).
# <film>/memes/slots.json is written by Claude after reading cards.json:
#   {"skip": false, "slots": [{"id": 1, "after_card": 2, "dur": 1.3, "sfx": "record-scratch", "why": "...", "hint": "..."}]}
# The owner drops one still image per slot as <film>/memes/<id>.jpg|png|webp. build3.py reads the same file via load_memes().
#   show  : print the request for the owner (slot position, the comment it follows, SFX, what kind of meme).
#   check : exit 0 = nothing to wait for (no slots.json, skip, or every image present); exit 3 = images missing (run_film.sh stops).
#   skip  : the owner declined memes for this film.
import glob, json, os, sys

_LOCAL_SFX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sfx")   # the laptop web ships its own copy next to the script
SFX_DIR = os.environ.get("SFX_DIR") or (_LOCAL_SFX if os.path.isdir(_LOCAL_SFX) else os.path.expanduser("~/Developer/lemo-films/style-refs/sfx"))
EXTS = ("jpg", "jpeg", "png", "webp")

def _slots_path(film): return f"{film}/memes/slots.json"

def _image_for(film, sid):
    for e in EXTS:
        p = f"{film}/memes/{sid}.{e}"
        if os.path.exists(p): return p
    return None

def load_memes(film):
    """Slots that will be inserted: [{after_card, dur, sfx_path|None, image}] sorted by card. Empty when absent or skipped."""
    p = _slots_path(film)
    if not os.path.exists(p): return []
    cfg = json.load(open(p))
    if cfg.get("skip"): return []
    out = []
    for s in sorted(cfg["slots"], key=lambda s: s["after_card"]):
        img = _image_for(film, s["id"])
        if not img: raise SystemExit(f"meme slot {s['id']}: missing image {film}/memes/{s['id']}.jpg|png|webp")
        sfx = f"{SFX_DIR}/{s['sfx']}.wav" if s.get("sfx") else None
        if sfx and not os.path.exists(sfx): raise SystemExit(f"meme slot {s['id']}: unknown sfx {s['sfx']} (see {SFX_DIR})")
        out.append({"after_card": s["after_card"], "dur": float(s.get("dur", 1.3)), "sfx": sfx, "image": img})
    return out

def _card_text(film, k):
    cards = json.load(open(f"{film}/cards.json"))["cards"]
    return " / ".join(p["text"] for p in cards[k]["posts"])[:110]

def main():
    cmd, film = sys.argv[1], os.path.abspath(sys.argv[2]).rstrip("/")
    p = _slots_path(film)
    if cmd == "skip":
        cfg = json.load(open(p)) if os.path.exists(p) else {"slots": []}
        cfg["skip"] = True; os.makedirs(f"{film}/memes", exist_ok=True); json.dump(cfg, open(p, "w"), ensure_ascii=False, indent=1)
        print("meme gate: skipped for", os.path.basename(film)); return
    if not os.path.exists(p): print("meme gate: no slots.json (film runs without memes)"); return
    cfg = json.load(open(p))
    if cfg.get("skip"): print("meme gate: owner skipped"); return
    missing = [s for s in cfg["slots"] if not _image_for(film, s["id"])]
    if cmd == "show":
        print(f"Phim {os.path.basename(film)} cần {len(cfg['slots'])} meme (ảnh tĩnh, mỗi ảnh hiện ~{cfg['slots'][0].get('dur', 1.3)} s kèm SFX):")
        for s in cfg["slots"]:
            state = "đã có" if _image_for(film, s["id"]) else "CHƯA CÓ"
            print(f" {s['id']}. sau thẻ {s['after_card']} \"{_card_text(film, s['after_card'])}\"\n    SFX {s.get('sfx') or 'không'} | cần: {s.get('hint', '')} | {s.get('why', '')} [{state}]")
        print(f"Gửi ảnh vào {film}/memes/<số>.jpg (hoặc png, webp), hoặc nói 'bỏ meme'.")
    elif cmd == "check":
        if missing:
            print("MEME-WAIT thiếu ảnh cho slot", [s["id"] for s in missing]); sys.exit(3)
        print("meme gate: ok,", len(cfg["slots"]), "slots")

if __name__ == "__main__": main()
