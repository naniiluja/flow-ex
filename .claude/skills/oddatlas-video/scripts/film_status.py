#!/usr/bin/env python3
"""film_status.py <film-dir>: which Odd Atlas gates a film has passed and what comes next (file-based, read-only)."""
import os, sys

film = os.path.abspath(sys.argv[1]); name = os.path.basename(film)
p = lambda *a: os.path.join(film, *a)
GATES = [
    ("1-2 pitch + FACTS", lambda: os.path.exists(p("FACTS.md")), "write FACTS.md: one line per claim with a source (Wikipedia + the paper), units in miles/feet and metres"),
    ("3 story.md", lambda: os.path.exists(p("story.md")), "Rem writes story.md in spoken English (<=130 words, hook in 8 s, question again before the payoff)"),
    ("4 script gate", lambda: os.path.exists(p("LISTEN.md")) or os.path.exists(p("GATE.md")), "run listen_check.py --short and read the script aloud"),
    ("6 voice", lambda: os.path.exists(p("build", "voice.wav")) and os.path.exists(p("build", "words.json")), "tools/voice_en.py (Higgs female voice, unchanged)"),
    ("7 real photos", lambda: os.path.exists(p("real", "SOURCES.txt")) and os.path.exists(p("shots.json")), "tools/commons.py then fetch_real.py, then shots.json"),
    ("8 render + QC", lambda: os.path.exists(p("QC.pass")), "tools/build_all.sh <film> <music>, then qc_video.py <mp4> --short --visual-ok"),
    ("9 owner approved", lambda: os.path.exists(p("USER_APPROVED")), "send the 720p preview + contact sheet; write USER_APPROVED only after the owner says yes in chat"),
    ("SEO", lambda: os.path.exists(p("seo.json")), "scripts/keywords.sh, then write seo.json and run scripts/build_desc.py"),
    ("10 uploaded", lambda: os.path.exists(p("UPLOADED.txt")), "references/publish.md"),
]
nxt = None
print(f"film: {name}")
for label, ok, hint in GATES:
    done = ok()
    print(f"  [{'x' if done else ' '}] {label}")
    if not done and nxt is None: nxt = (label, hint)
print("next:", f"{nxt[0]} -> {nxt[1]}" if nxt else "all gates passed; run /ccf:updatespec if not done yet")
