# Generation-side prevention of logic and grounding errors in long, source-grounded narration scripts

Scope: a ~4,000-word narration retold from a foreign-language source (auto-caption transcript, possible ASR errors) using a 20-entry fact table, casual narrator voice with jokes, ONE writer agent with no second LLM reviewer. Most papers below are evaluated on English biographies, QA or short stories (2,000-2,500 words), not on translated narration, so transfer is an inference, flagged as such.

## Q1. Which generation workflows reduce coherence and hallucination errors, with what measured gain, and does each need a second LLM pass?

### Takeaway
Plan-first writing (outline or "blueprint" before prose) and serial writing with earlier text in context have the clearest measured gains for coherence/relevance; attribution-first planning has measured gains for support; CoVe-style verification helps but never removes errors and needs extra model calls. The strongest single-writer techniques are (a) a plan fixed before writing, (b) serial section writing with state, (c) a closed fact set so the model is never forced past its knowledge ("facts exhaustion").

### Cited Findings
- **Plan-then-write (Re3, EMNLP 2022):** Plan (setting, characters, 3-point outline) then Draft with a dynamically built prompt (premise, summaries of earlier sections, current outline point, preceding passage), then Rewrite (rerank) and Edit. Human eval vs a "rolling" baseline: coherent 60.0 vs 45.7, relevant 64.0 vs 44.0 (about +14 and +20 points absolute). Stories were only 2,000-2,500 words. — [Re3 arXiv](https://arxiv.org/html/2210.06774)
- Re3 ablations: removing **Plan** drops coherent 63.3 to 46.7 and relevant 63.7 to 50.7; removing **Rewrite** (reranking/filtering candidates) drops coherent 56.0 to 42.3; removing the **Edit** step (contradiction detection and fix) made essentially no difference. The Edit contradiction detector reached only 0.684 ROC-AUC, and Edit covered only character attributes, not setting or other continuity. — [Re3 arXiv](https://arxiv.org/html/2210.06774)
- **DOC (ACL 2023)** adds a detailed outline plus a controller keeping each passage aligned to its outline item; abstract reports it substantially outperforms Re3-style baselines in human evaluation of several-thousand-word stories (I did not retrieve exact percentages). — [DOC ACL Anthology](https://aclanthology.org/2023.acl-long.190)
- **AgentWrite / LongWriter (ICLR 2025):** Stage I plan = per-paragraph main point + word target; Stage II writes one paragraph at a time with the instruction, the plan and ALL previously written paragraphs in the prompt. Parallel paragraph generation reduced coherence by about 6%, so they kept it serial. Length score for 4k-20k-word outputs rose from 5.6 to 86.8 (GPT-4o judge); quality roughly flat (Breadth/Depth about +5%, Coherence/Clarity about -2%). Known flaw: repetition and frequent recaps. Judge was GPT-4o itself (self-preference caveat). — [LongWriter arXiv](https://arxiv.org/html/2408.07055)
- **STORM (NAACL 2024)** targets the pre-writing stage (perspective-guided question asking, retrieval, outline) and, versus an outline-driven RAG baseline, more articles were rated organized (+25% absolute) and broad in coverage (+10%). It is about Wikipedia-style articles from web retrieval, not translation. — [STORM ACL Anthology](https://aclanthology.org/2024.naacl-long.347)
- **WriteHERE (EMNLP 2025):** recursive decomposition mixing retrieval, reasoning, composition tasks; authors claim it beats prior methods on fiction and technical reports, but the abstract page gives no numbers, so I cannot quantify the gain. — [WriteHERE arXiv](https://arxiv.org/abs/2503.08275)
- **Chain-of-Verification (Meta, ACL Findings 2024), Llama 65B:** FactScore on long-form biographies 55.9 (baseline) to 60.8 (joint) to 63.7 (factored) to 71.4 (factor+revise); Wikidata list precision 0.17 to 0.29-0.36; MultiSpanQA F1 0.39 to 0.48. Four steps: baseline draft, plan verification questions, answer them (factored = each in its own prompt WITHOUT seeing the draft), write final. Authors state it does not remove hallucination, only handles directly stated facts (not reasoning or opinions), is capped by the model's own knowledge, and costs extra tokens/calls. Retrieval-based systems still beat it on rare facts. — [CoVe arXiv](https://arxiv.org/html/2309.11495)
- **Attribution-first / plan with citations (Fierro et al., ACL 2024):** the plan is a sequence of questions (one per output sentence) tied to source passages; generation conditioned on the plan with inline citations. AutoAIS 72.64 (no plan) to 74.35 (extractive blueprint); human "fully supported" sentences 46.91% to 58.28%; zero-shot out-of-domain 88.11% fully supported vs 76.51% ChatGPT vanilla on ALCE. Fine-tuned encoder-decoder models, not prompting alone; authors state misinformation can still occur. — [Learning to Plan and Generate Text with Citations](https://arxiv.org/html/2404.03381v3)
- **ALCE (EMNLP 2023):** even the best systems left roughly half of ELI5 generations not fully supported by their citations; inline citation generation beat post-hoc citation matching (post-hoc ClosedBook+PostCite recall 26.7 vs Vanilla 73.6 on ASQA). — [ALCE arXiv](https://arxiv.org/html/2305.14627)
- **Why long text degrades:** a controlled study found factual precision falls with length (biography precision 94.5% at 100 words, 92.2% at 200, 90.5% at 500) and attributes it mainly to **facts exhaustion** (the model runs out of reliable knowledge and pads with speculation), NOT to error propagation or long context. Letting the model switch topics rather than expand one topic raised precision by 2.25-2.86 points. — [How Does Response Length Affect Long-Form Factuality (ACL Findings 2025)](https://aclanthology.org/2025.findings-acl.161.pdf)
- **Tail-end hallucination in long outputs:** in long-document summaries, faithfulness is lowest in the last portion; Llama3.1-8B final-bin faithfulness 0.75 vs ~0.80 earlier (human eval: 0.70 vs 0.84-0.90); a chunk-summarize-merge pipeline (BooookScore) removed the gap (sensitivity 10.3 to 0.0, overall faithfulness 90.33% to 94.33%). — [Hallucinate at the Last](https://arxiv.org/html/2505.15291v3)
- Needs a second LLM pass? Re3 Rewrite/Edit use auxiliary models; CoVe uses extra calls of the same model (or it can be done as self-questioning by one agent); AgentWrite, plan-first, blueprint conditioning and chunked writing need no second reviewer (they are prompt structure). — derived from the papers above

### Inferences
- Single-writer-compatible (no second LLM): outline/plan frozen before prose; one section at a time with the plan and prior text in view; closed fact set; per-sentence source IDs; chunk-and-merge for the final stretch. These are workflow discipline, not extra models.
- The finding that exhaustion, not context length, drives errors maps directly onto this task: a 4,000-word script from only 20 facts forces ~200 words per fact. Expect the invented filler to appear exactly where a fact has been "used up". Mitigation: budget words per fact in the plan, add more source material (more transcript detail) or shorten, and allow topic switches/interleaving instead of padding.
- Re3's Edit step (post-hoc contradiction detection) was weakest; this supports preventing contradictions with a ledger at write time rather than detecting them afterward. (Inference; Re3 tested one detector.)
- CoVe-factored can be imitated manually by one agent: write the draft, then answer "what does the fact table say about X?" from the table alone without looking at the draft. This is a discipline, but self-verification quality is bounded by the writer's own blind spots (CoVe's own caveat), so it should target mechanical checks (does every number/name appear in the table?) rather than judgment.

### Gaps
- Exact human-eval percentages for DOC and any STORM factuality numbers were not retrieved.
- No source found measuring these workflows on translation/retelling of transcripts or on 4,000-word narration scripts; all numbers are from English stories/biographies/QA.
- Self-consistency and Suri (instruction-following long outputs) were not researched in this pass (tool budget); I make no claim about them.
- No source quantified "residual error rate after plan+ledger discipline"; see Q5.

## Q2. Translation/adaptation of foreign-language transcripts (ASR errors): documented best practices

### Takeaway
The best-supported recipe is document-level translation (whole text in context) with an explicit term dictionary, then light segment-level polishing; LLM post-editing mostly improves fluency/style/terminology, NOT adequacy, and long-document translation tends to drop content, so omissions need an explicit coverage check against the source claims. ASR errors are a separate upstream risk with weak evidence for automatic LLM repair.

### Cited Findings
- **WMT25 Terminology task:** providing the proper terminology dictionary consistently improved both overall quality and term accuracy; random terminology gave smaller gains; document-level finance translation still fell short, and the title says terminology helps "especially for good MTs". — [WMT25 Terminology findings](https://aclanthology.org/2025.wmt-1.30.pdf)
- **Document-level literary translation study (ACL 2026):** best recipe = document-level MT followed by segment-level refinement; document-level refinement makes fewer edits and smaller gains; a simple generic refinement prompt matched or beat error-specific and evaluate-then-refine prompts; human evaluation shows gains mostly in fluency, style, terminology, only limited and inconsistent in adequacy; refiners push output toward the refiner's own distribution rather than targeted error repair. — [What Does LLM Refinement Actually Improve?](https://aclanthology.org/2026.acl-long.268.pdf)
- The same paper cites Kocmi et al. (2025) that contemporary LLMs, including strong proprietary ones, show significant content omission when translating very long documents. — [What Does LLM Refinement Actually Improve?](https://aclanthology.org/2026.acl-long.268.pdf)
- **MQM typology** (use for self-audit categories): Accuracy (addition, mistranslation, omission, untranslated), Fluency, Terminology (inappropriate, inconsistent use), Style, etc.; the cited paper's annotation prompt lists exactly these and says omissions must also be annotated as errors. — [MQM typology](https://www.themqm.org/mqm-pillars/typology); prompt text in [ACL 2026 refinement paper](https://aclanthology.org/2026.acl-long.268.pdf)
- **ASR noise:** an older NMT study measured a 26% relative BLEU drop on noisy speech transcripts versus clean ones (not due only to punctuation). — [IWSLT 2019 robust NMT](https://aclanthology.org/2019.iwslt-1.32.pdf). A 2026 AMTA paper found LLM post-correction of atypical-speech ASR gave at most 1.4% relative WER improvement for dysarthric speech (a different setting from auto-captions, so only a weak signal that LLM "fix the ASR" is unreliable). — [AMTA 2026](https://aclanthology.org/2026.amta-research.3.pdf)
- Cloud MT vendors treat a glossary as a locked custom dictionary applied for consistent domain terms (feature description, not an accuracy measurement). — [Google Cloud glossary docs](https://docs.cloud.google.com/translate/docs/advanced/glossary)

### Inferences
- Source-claim extraction BEFORE rewriting is the cheapest anti-omission/anti-addition device: the fact table already is this. Add to each row: source timestamp/line, a confidence flag for ASR-doubtful items (names, numbers, homophones), and the exact target-language rendering for every proper noun/term (glossary lock) so the same entity is never spelled two ways.
- Because refinement improves fluency not adequacy, treat the writing pass as the place where adequacy is decided; do not plan on a polish pass to repair accuracy.
- Back-translation checks (translate target sentence back to source language and compare to the fact row) are standard in translation QA, but I found no source measuring them for LLM narration, so treat as an untested but low-cost self-check; if done by the same writer it shares blind spots.
- For ASR doubt: mark `?` in the table and either corroborate from a second part of the transcript or write the claim with a hedge ("nghe nói", "theo lời kể") instead of asserting. (Design choice, no source.)

### Gaps
- No source found quantifying LLM translation of auto-generated YouTube captions specifically (error rates, effect of ASR WER on LLM translation adequacy).
- No evidence found on back-translation as an LLM-era quality check; glossary-locking gains were found only for finance/IT, EN-DE/RU/ES/ZH, not for any Vietnamese pair.
- No data on casual-register adaptation (colloquial narrator voice) vs faithfulness.

## Q3. Humor, similes, nicknames without factual or reference errors; creative additions vs faithfulness

### Takeaway
I found no study that measures the faithfulness cost of jokes/similes in narration; what exists is general: planning/blueprints and attribution improve support, and a narrator-voice layer is an addition beyond the source, so it has to be constrained by rule rather than by evidence. Treat this as an engineering design question, not a settled literature result.

### Cited Findings
- Comedy writers report LLMs are useful for quick first-draft structure but outputs need significant human editing (qualitative interviews). — [A Robot Walks into a Bar](https://arxiv.org/html/2405.20956v2)
- A study on joke generation concluded ChatGPT is not reliably funny (limited joke diversity/humor). — [ChatGPT is fun, but it is not funny](https://aclanthology.org/2023.wassa-1.29.pdf)
- Related faithfulness literature: evaluation of long-form output counts any claim not supported by the source as an error ("atomic fact" precision), so a literal-sounding simile that implies a fact not in the source would be scored an unsupported claim. — [How Does Response Length Affect Long-Form Factuality](https://aclanthology.org/2025.findings-acl.161.pdf), method description
- Blueprint-conditioned generation raised the share of fully supported sentences (46.91% to 58.28% human-judged) because every sentence is tied to a planned item, i.e. constraining what may be said helps support. — [Learning to Plan and Generate Text with Citations](https://arxiv.org/html/2404.03381v3)

### Inferences
- Make the humor a separate, typed slot in the plan: each joke/simile/nickname is a planned row with (anchor fact ID, type = literal-simile | nickname | aside | callback, text). The writer inserts only planned jokes. This turns "creative addition" into a controlled variable and lets you count them (e.g. one per ~15 s as the project's own rule requires).
- Rule: a simile is allowed only if every property it asserts about the object is true in the fact table (literal match); otherwise it asserts a new fact. Test: "if the listener took the simile at face value, would they learn something false?" Same test for nicknames: a nickname must be introduced once, immediately after the real name, and must not imply a trait absent from the source.
- A joke must not be the first mention of an entity, and must not carry the only copy of a fact (the listener cannot re-read; and jokes shift attention). Put the plain fact in its own clause first, the joke after, in the same sentence (consistent with the project's existing "joke inside the sentence" rule).
- Humor lines get no fact ID; strip-test: delete every sentence with no ID and check that the script still states all 20 facts and still reads continuously. If a joke sentence is needed for the logic, it is carrying a fact and needs an ID.

### Gaps
- No empirical paper found on "controlled humor" vs hallucination rate, or on the faithfulness-creativity tradeoff in narration/translation specifically.
- No data on how often figurative language triggers factual drift in LLM retellings.

## Q4. Concrete single-writer templates: claim table, IDs inline, rolling state, forward-reference ledger

### Takeaway
All of these are my synthesis, built on the cited mechanisms (plan with per-sentence source links, serial writing with prior-text state, summaries of earlier sections, atomic claim checking). No paper tests this exact manual protocol; each step below is a cheap discipline whose cited analogue showed gains.

### Cited Findings
- Re3's drafting prompt includes summaries of earlier sections, the current outline point and the preceding passage; its ablation shows planning and candidate filtering matter most. — [Re3](https://arxiv.org/html/2210.06774)
- AgentWrite writes each part with the full plan and all previously written parts visible; parallel writing lost about 6% coherence. — [LongWriter](https://arxiv.org/html/2408.07055)
- The attribution-first plan = one source-tied question per output sentence, then generate with inline citations. — [Learning to Plan and Generate Text with Citations](https://arxiv.org/html/2404.03381v3)
- Citation recall in ALCE is defined per statement (supported only if cited passages entail it), i.e. the check unit is a sentence with its sources. — [ALCE](https://arxiv.org/html/2305.14627)
- CoVe: verification works best when each question is answered without seeing the draft (factored), to avoid repeating the draft's own hallucinations. — [CoVe](https://arxiv.org/html/2309.11495)

### Inferences (templates)
1. **Fact table (frozen before writing)**
   `ID | claim in plain target language | source quote or timestamp | ASR-risk (ok/?/guess) | locked name/term | may NOT be said (what the source does not support)`
   Add a "may NOT claim" column; most invented glue is an inference beyond the row (cause, motive, date, number).
2. **Beat plan (the outline, DOC/AgentWrite style)**
   `Beat # | fact IDs used | new entity introduced here | words budget | transition hook from previous beat | joke slot (type, anchor ID) or none`
   Budget words per fact; flag any beat with < 1 fact per ~120 words as an exhaustion risk, and cut or merge instead of padding.
3. **Draft with inline IDs** (attribution-first): write each sentence as `text [F07] [F08]` or `[J: simile on F07]` or `[B: bridge]`. A bridge ([B]) may only connect, never assert (words like "vì", "nên", "sau đó" count as assertions of causal/temporal facts, so they need an ID or must be in the source).
4. **Forward-reference ledger (update after every beat, before writing the next)**
   `Entity | first introduced in beat # | how introduced (role/one-line identity) | the ONE name used afterwards | nicknames (introduced where) | facts the listener already knows`
   Rule: an entity may appear in a beat only if its ledger row exists; a pronoun may refer only to the most recent same-gender entity in the ledger; episodes/events referenced earlier ("như đã kể") must have a ledger row pointing to a beat. Also keep a "promised, not yet delivered" list (hooks, questions) and close each before the end.
5. **Rolling state** carried to each new section (Re3-style): 3-5 line "what has been said so far", the open threads, and the last two sentences verbatim.
6. **Factored self-check after drafting** (CoVe analogue, manual): (a) for every ID, re-open the table row without looking at the sentence and confirm each number/name/cause matches; (b) list sentences with no ID: each must be [J] or [B]; (c) strip all IDs mechanically; (d) read the stripped text front to back against the ledger for first-mention and pronoun problems.
7. **Local rule-based tooling** (no LLM): a script that (i) checks every ID in the draft exists in the table and every table row is used at least once, (ii) flags numbers/capitalized names not in the table or glossary, (iii) flags first occurrence of any ledger entity before its introduction beat, (iv) counts sentences without IDs and word-per-fact ratio per beat, (v) strips IDs. These checks are deterministic; they catch omissions and unsourced names, not wrong reasoning.
8. **Avoid the tail-end drift:** write and check the last third as its own chunk with the ledger and the table re-read at the start of it (supported by "hallucinate at the last" and chunk-and-merge results).

### Gaps
- None of the templates has published effect sizes as a manual single-writer protocol; the cited papers test model-conditioning variants, often with fine-tuned models.
- No source found on measuring "forward-reference" (entity-before-introduction) errors; Re3's detector covered character attributes only.

## Q5. Honest limits and residual error rates

### Takeaway
Even the best published structured pipelines leave a substantial fraction of unsupported or incoherent output, and no method here is validated for translated narration. The prevention methods reduce error classes that are structural (contradiction, omission, unsourced glue) better than errors rooted in the writer's own knowledge or in bad input (ASR).

### Cited Findings
- ALCE: about 50% of ChatGPT/GPT-4 ELI5 generations were not fully supported by their cited passages, and retrieval quality and synthesis across documents remain bottlenecks. — [ALCE](https://arxiv.org/html/2305.14627)
- Attribution-first planning still left about 41.7% of extractive-plan sentences not judged fully supported (100 - 58.28%) in the in-domain human eval; the strongest zero-shot out-of-domain result had 11.9% not fully supported (100 - 88.11%). — [Learning to Plan and Generate Text with Citations](https://arxiv.org/html/2404.03381v3) (percentages derived from their reported fully-supported rates)
- CoVe: best variant reached FactScore 71.4 on biographies (i.e. roughly 29% of atomic facts still unsupported for a 65B model), and the authors state hallucination is not eliminated. — [CoVe](https://arxiv.org/html/2309.11495)
- Re3: Fleiss' kappa between annotators was low, edit/contradiction detection weak (0.684 ROC-AUC); stories remained confusing or contradictory in places; 2,000-2,500 words only; non-English performance expected to drop. — [Re3](https://arxiv.org/html/2210.06774)
- AgentWrite: repetition/recaps; quality judged by GPT-4o, possible self-bias. — [LongWriter](https://arxiv.org/html/2408.07055)
- LLM refinement does not reliably fix adequacy; long-document translation omits content. — [ACL 2026 refinement study](https://aclanthology.org/2026.acl-long.268.pdf)
- Facts exhaustion and end-of-text drift mean error rates rise with length and in the final stretch (see Q1 numbers: ~4 points of factual precision from 100 to 500 words; ~5-16 points faithfulness drop in the last bin depending on measure). — [Length study](https://aclanthology.org/2025.findings-acl.161.pdf); [Hallucinate at the Last](https://arxiv.org/html/2505.15291v3)

### Inferences
- Do NOT quote a single residual error rate for the planned workflow; none of the studies matches the task (closed 20-fact table, translated source, one writer). The studies above are models answering open-domain questions from memory or retrieval, where the closed fact table and source quotes should help; the real rate is unknown.
- Expected remaining failure classes for this setup: (1) glue claims (causes, motives, sequence words) not in any row; (2) ASR-originated wrong names/numbers that the fact table inherited; (3) figurative language that implies a false fact; (4) ledger slips (name variants, pronoun reference); (5) omission of a table fact in the middle of a long draft; (6) drift in the last third. Items (1), (4), (5) are well covered by the local ID/ledger scripts; (2) and (3) need judgment; (6) is mitigated by chunked writing.
- Because the project forbids a second LLM reviewer, the remaining guard against shared blind spots is: mechanical script checks, the "may NOT claim" column, and escalating doubtful facts to the human owner (consistent with the project's existing rule to ask the user per doubtful sentence).

### Gaps
- No published residual error rate for plan-and-ledger single-agent writing of translated narration.
- WriteHERE, STORM, DOC gains on faithfulness (as opposed to coherence/coverage) were not found in the retrieved text; STORM's own error analysis was not read.
