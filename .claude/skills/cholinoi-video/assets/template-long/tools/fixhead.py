#!/usr/bin/env python3
"""fixhead.py: whisper often drops the first sentences of build/voice.wav (timing_vbee leaves them out of words.json). Re-run whisper on the
first HEAD seconds (0.5 s of silence padded in front), align the missing leading script words to what it heard (difflib on folded text;
words it did not hear share the gap by letter count) and put them back at the front of words.json. Usage: python fixhead.py"""
import difflib, json, os, re, subprocess, unicodedata
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WH = os.path.expanduser("~/Developer/projects/flow-ex/be/.whisper-cache")
d = json.load(open("build/words.json")); W = d["words"]
toks = open("build/story-vy-plain.txt", encoding="utf-8").read().split(); miss = len(toks) - len(W)
if miss <= 0: raise SystemExit("nothing missing")
head = toks[:miss]; assert toks[miss:miss + 3] == [w["w"] for w in W[:3]], "missing words are not all at the front"
t_end = W[0]["s"]
subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", "build/voice16.wav", "-t", str(t_end - .1), "-af", "adelay=500|500", "build/_head.wav"], check=True)
subprocess.run([f"{WH}/main", "-m", f"{WH}/ggml-medium.bin", "-l", "vi", "-ml", "1", "-sow", "-oj", "-of", "build/_head", "-f", "build/_head.wav"], capture_output=True, check=True)
nz = lambda s: re.sub(r"[^\w]", "", unicodedata.normalize("NFC", s.lower()))
H = [(nz(t["text"]), max(.05, t["offsets"]["from"] / 1000 - .5), min(t_end - .1, max(.1, t["offsets"]["to"] / 1000 - .5))) for t in json.load(open("build/_head.json"))["transcription"] if nz(t["text"])]
A = [nz(x) for x in head]; B = [h[0] for h in H]; res = [None] * len(head)
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
    if tag == "equal":
        for k in range(i2 - i1): res[i1 + k] = (H[j1 + k][1], H[j1 + k][2])
i = 0
while i < len(head):                                        # unheard words share the gap between their heard neighbours
    if res[i] is None:
        j = i
        while j < len(head) and res[j] is None: j += 1
        t0 = res[i - 1][1] if i else .05; t1 = res[j][0] if j < len(head) else t_end - .1
        wt = [max(1, len(nz(w))) for w in head[i:j]]; acc = 0
        for k, g in enumerate(wt): res[i + k] = (t0 + (t1 - t0) * acc / sum(wt), t0 + (t1 - t0) * (acc + g) / sum(wt)); acc += g
        i = j
    else: i += 1
for k in range(1, len(res)): res[k] = (max(res[k][0], res[k - 1][0] + .01), res[k][1])
new = [{"w": w, "s": round(a, 3), "e": round(max(b, a + .05), 3)} for w, (a, b) in zip(head, res)]
d["words"] = new + W; json.dump(d, open("build/words.json", "w"), ensure_ascii=False)
print("restored", miss, "words; heard", sum(1 for t in zip(A, B) if 0), len(H), "tokens; head ends", new[-1]["e"], "next starts", W[0]["s"])
