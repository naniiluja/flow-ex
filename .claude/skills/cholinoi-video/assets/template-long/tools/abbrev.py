#!/usr/bin/env python3
"""abbrev.py: the period of an abbreviation ("Dr.") is not a sentence end. Run after holes.py: words.json gets "Dr" (check_pauses.py and the
subtitle cutter then stop treating it as a pause point); render.py prints "Dr." again on screen."""
import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
d = json.load(open("build/words.json")); n = 0
for w in d["words"]:
    if w["w"] == "Dr.": w["w"] = "Dr"; n += 1
json.dump(d, open("build/words.json", "w"), ensure_ascii=False); print("Dr. ->", n)
