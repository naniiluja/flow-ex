# tag.py <film>: story.tagged.txt = story.txt with <|prosody:speed_fast|> opening every sentence ("giọng eleven" recipe, voice-tuning.md);
# prints sentences under 4 words because Higgs mangles one/two-word sentences (see project notes).
import re, sys
F = sys.argv[1]
out, short = [], []
for p in [p for p in open(f"{F}/story.txt").read().split("\n\n") if p.strip()]:
    ss = [s.strip() for s in re.findall(r"[^.?!…]+[.?!…]+[\"”’')]*|[^.?!…]+$", p.replace("\n", " ")) if s.strip()]
    short += [s for s in ss if len(s.split()) < 4]
    out.append(" ".join("<|prosody:speed_fast|>" + s for s in ss))
open(f"{F}/story.tagged.txt", "w").write("\n\n".join(out) + "\n")
print(F.rstrip("/").split("/")[-1], "sentences", sum(len(re.findall(r"speed_fast", p)) for p in out), "SHORT:", short)
