#!/usr/bin/env python3
"""build_desc.py <film-dir> [--more id:Title ...]: assemble the YouTube description from <film>/seo.json and the photo credits.

seo.json: {"title", "opening", "question", "sources": ["..."], "music": "...", "hashtags": ["#a","#b","#shorts"], "tags": ["..."]}
Prints the title, description and tags, and checks the title length, hashtag count, em-dashes and the 5000 character limit."""
import json, os, subprocess, sys

film = os.path.abspath(sys.argv[1])
seo = json.load(open(os.path.join(film, "seo.json")))
more = [a.split(":", 1) for a in sys.argv[2:] if ":" in a and not a.startswith("--")]
credits = subprocess.run([sys.executable, os.path.expanduser("~/Developer/lemo-films/odd-atlas/tools/credits.py"), film],
                         capture_output=True, text=True, check=True).stdout.strip()
parts = [seo["opening"], seo["question"]]
if more:
    parts.append("More Odd Atlas mysteries:\n" + "\n".join(f"▶ {t}: https://youtube.com/shorts/{i}" for i, t in more) +
                 "\n▶ Subscribe for a new geography mystery every week: https://www.youtube.com/@oddatlas-k6z?sub_confirmation=1")
parts.append("Odd Atlas explains the strangest places on Earth in under a minute, with real photos and sources.")
parts.append("Sources:\n" + "\n".join(f"- {s}" for s in seo["sources"]))
parts.append(credits + "\nImages are cropped and edited by Odd Atlas. Narration is a synthetic voice.\n" + seo["music"])
parts.append(" ".join(seo["hashtags"]))
desc = "\n\n".join(parts)
problems = []
if len(seo["title"]) >= 60: problems.append(f"title is {len(seo['title'])} chars (limit 59)")
if len(seo["hashtags"]) != 3: problems.append("use exactly 3 hashtags")
if "—" in desc or "—" in seo["title"]: problems.append("em-dash found")
if len(desc) > 5000: problems.append(f"description is {len(desc)} chars (limit 5000)")
print("TITLE:", seo["title"], "\n\nDESC:\n" + desc, "\n\nTAGS:", ",".join(seo["tags"]))
print("\nCHECK:", "ok" if not problems else "; ".join(problems))
