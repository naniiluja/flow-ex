# Faithfulness / hallucination checking of a generated narration script against a source fact sheet (local-first)

Scope: verify that every claim in a Vietnamese narration script is supported by a hand-written FACTS table plus wiki / translated source text, and flag invented details (e.g. "a branch in his hand", "a sniper behind him") or contradictions. Mac M-series 16 GB, small local non-generative models preferred. Research date 2026-11-28. Tags: **[LLM needed]**, **[local small model]**, **[rules only]**.

Important caveat about sourcing: most numbers below come from abstracts, model cards and READMEs fetched in this session. Two full PDFs (TRUE body, multilingual-NLI scaling paper) could not be parsed, so failure-mode claims about numbers/negation rest on abstracts/titles and are flagged as thin.

---

## 1. State of the art and practical methods (what exists, what each needs)

### Takeaway
Methods split into four families: (a) sentence-pair NLI / entailment classifiers (SummaC, AlignScore, MiniCheck, HHEM, mDeBERTa-NLI, TrueTeacher) that are small and local; (b) QA-based metrics (QAFactEval, QuestEval) that need question-generation + QA models; (c) claim-decomposition pipelines (FActScore, SAFE, VeriScore, RAGAS faithfulness) whose decomposition step normally needs an LLM; (d) attribution/citation evaluation (ALCE) which reuses (a) as its judge. For a closed fact sheet (no web retrieval), family (a) applied per sentence, with an LLM only as optional claim splitter/second-opinion judge, is the practical fit.

### Cited Findings
- **SummaC**: NLI models did poorly at inconsistency detection because NLI data is sentence-level while detection is document-level; SummaC-Conv splits the source into sentence units, scores sentence pairs with NLI and aggregates, reaching 74.4% balanced accuracy on a six-dataset benchmark (~5 points over prior work). **[local small model]** — [SummaC, TACL 2022](https://aclanthology.org/2022.tacl-1.10/)
- **AlignScore**: 355M-parameter metric (RoBERTa-large; also a 125M RoBERTa-base checkpoint), trained on ~4.7M examples from 7 tasks (NLI, QA, paraphrase, fact verification, IR, STS, summarization); evaluated on 22 datasets (19 unseen); claims to match/beat ChatGPT/GPT-4-based metrics. MIT license, ~179 GitHub stars. Chunks the context into ~350-token pieces, splits the claim into sentences, takes max alignment per sentence over chunks, averages. Needs spaCy `en_core_web_sm` for splitting (English). **[local small model]** — [AlignScore paper](https://arxiv.org/abs/2305.16739), [repo](https://github.com/yuh-zha/AlignScore)
- **MiniCheck** (EMNLP 2024): fact-checkers trained on GPT-4-synthesized data to verify each fact and combine info across sentences; best model MiniCheck-FT5 (Flan-T5-large, 770M) reaches GPT-4-level accuracy at ~400x lower cost. Released models: roberta-large, deberta-v3-large, flan-t5-large (770M), and Bespoke-MiniCheck-7B. Repo Apache-2.0, ~235 stars. Input format: (document, claim) with claim = ONE sentence ("multi-sentence claims must be split first"). **[local small model]** for the 0.4–0.8B ones — [paper](https://arxiv.org/abs/2404.10774), [repo](https://github.com/Liyan06/MiniCheck)
- **Bespoke-MiniCheck-7B**: 8B params BF16, fine-tuned from internlm2_5-7b-chat on 35K examples (21K ANLI + 14K synthetic from Llama-3.1-405B), license **CC BY-NC 4.0** (non-commercial; commercial needs a license), English only per card, 32K context, outputs support 1/0. Ollama build `bespoke-minicheck` is 4.7 GB, prompt "Document: … Claim: …", answers Yes/No. **[local, but 7B — LLM-sized]** — [HF card](https://huggingface.co/bespokelabs/Bespoke-MiniCheck-7B), [Ollama](https://ollama.com/library/bespoke-minicheck)
- **LLM-AggreFact leaderboard** (aggregates 11 grounded-factuality datasets): averages — Bespoke-MiniCheck-7B 77.4, Claude-3.5 Sonnet 77.2, GPT-4o (2024-05-13) 75.9, MiniCheck-Flan-T5-L (0.8B) 75.0, Llama-3.3-70B 74.5, Llama-3.1-405B 74.4. (Page does not say metric explicitly; MiniCheck paper uses balanced accuracy.) — [leaderboard](https://llm-aggrefact.github.io/). Implication: a 0.8B local model is within ~2 points of frontier LLM judges on English grounded checking.
- **HHEM-2.1-Open (Vectara)**: flan-t5-base fine-tune, ~0.1B params, Apache-2.0, **English only** (cross-lingual is in commercial HHEM-2.3), unlimited context, <600 MB RAM, ~1.5 s for a 2k-token input on x86 CPU; BAcc 76.55% AggreFact-SOTA vs 73.78% GPT-4, RAGTruth-QA 74.28%, RAGTruth-Summ 64.42%. Known asymmetry: "I visited Iowa" is hallucinated given "I visited the US" but the reverse is fine. **[local small model]** — [HF card](https://huggingface.co/vectara/hallucination_evaluation_model)
- **TRUE benchmark** (11 datasets): large-scale NLI-based and QG-QA-based metrics performed best, with "strong and complementary results." — [TRUE](https://arxiv.org/abs/2204.04991)
- **QAFactEval**: optimized QA-based metric; question generation and answerability classification are the critical components; +14% avg over earlier QA metrics on SummaC; beats the best entailment metric, and combining QA + entailment gives a further boost. Needs QG + QA + answerability models (heavier pipeline, English-trained). **[local models, multi-stage]** — [QAFactEval](https://arxiv.org/abs/2112.08542)
- **TrueTeacher**: synthetic labels from an LLM teacher over model-generated summaries; student beats teacher and prior SOTA on TRUE; authors report it also works multilingually; released 1.4M-example dataset + a checkpoint. Student size not stated on the abstract page. — [TrueTeacher](https://arxiv.org/abs/2305.11171)
- **FActScore / SAFE / VeriScore** decompose text into atomic claims and verify each against a knowledge source (Wikipedia / search). VeriScore restricts to *verifiable* claims, because FActScore/SAFE assume every claim is verifiable; works with closed or fine-tuned open-weight models for claim extraction/verification. Claim extraction normally uses an LLM. **[LLM needed for extraction]** — [VeriScore](https://aclanthology.org/2024.findings-emnlp.552), [FActScore repo](https://github.com/shmsw25/FActScore)
- **Claim decomposition is not always a win**: "Decomposition Dilemmas" (NAACL 2025) studies whether decomposition helps or hurts fact-checking; "Optimizing Decomposition for Optimal Claim Verification" (ACL 2025) also examines it — titles/abstract-level only here, details not verified. — [NAACL 2025](https://aclanthology.org/2025.naacl-long.320.pdf), [ACL 2025](https://aclanthology.org/2025.acl-long.254.pdf)
- **RAGAS faithfulness**: split answer into claims, check each is inferable from retrieved context, score = supported / total. Examples use an LLM (gpt-4o-mini); a variant `FaithfulnesswithHHEM` swaps the verification step to HHEM-2.1-Open (free, small, CPU), but the claim-splitting step still takes an LLM argument. **[LLM needed for splitting; HHEM for verification]** — [RAGAS docs](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/faithfulness/)
- **ALCE**: benchmark for LLM answers with citations (fluency, correctness, citation quality); even the best models fail to fully support claims with citations about half the time on ELI5. Citation-quality metric internals (NLI judge) not confirmed from the abstract. — [ALCE](https://arxiv.org/abs/2305.14627)

### Inferences
- For a closed fact sheet, SummaC/AlignScore/MiniCheck's "sentence vs chunks of source, max over chunks" design is exactly the needed shape; FActScore/SAFE's retrieval step is replaced by retrieval over the fact table itself.
- RAGAS/TruLens-style scores are aggregate metrics; for flagging individual sentences they are only useful as the verification sub-step, not as a drop-in.
- AlignScore/MiniCheck/HHEM were trained and benchmarked in English; none of the numbers above transfer automatically to Vietnamese (see Q2).

### Gaps
- TruLens groundedness, AttributionBench, QuestEval, FactCC were not researched in detail (budget); no verified numbers for them.
- Could not read the TRUE paper body (PDF unparseable) — no verified statement on length effects.

---

## 2. What runs locally on a Mac M-series 16 GB; multilingual / Vietnamese support

### Takeaway
All the NLI-class checkers (0.1–0.8B) fit easily in 16 GB and run on CPU/MPS; the 7B Bespoke-MiniCheck is feasible (4.7 GB Ollama build) but English-only and non-commercial. For Vietnamese the only well-documented local NLI option found is **mDeBERTa-v3-base multilingual NLI (0.3B, MIT, Vietnamese in fine-tuning set, XNLI-vi 79.3%)**; no English-grounding-trained checker (MiniCheck/AlignScore/HHEM) has documented Vietnamese support. Best pragmatic route: use a multilingual NLI model on Vietnamese, or translate/also keep an English FACTS column and use MiniCheck, and validate on your own labeled sentences.

### Cited Findings
- **MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7**: ~0.3B params, MIT, fine-tuned on multilingual-nli-26lang-2mil7 + XNLI validation (~3.29M pairs, 27 languages incl. Vietnamese), base mDeBERTa pretrained on CC100 (100 langs). **Vietnamese XNLI test accuracy 0.793.** Training data is machine-translated (lower quality for NLI); no FP16 support; card gives no max length (use truncation; DeBERTa-v3 typically 512). **[local small model]** — [HF card](https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7). Also MoritzLaurer/mDeBERTa-v3-base-mnli-xnli (older, popular, 319 likes) — [HF](https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-mnli-xnli); base model microsoft/mdeberta-v3-base MIT, 16+ languages listed — [HF](https://huggingface.co/microsoft/mdeberta-v3-base)
- **Vietnamese NLI data/models**: ViNLI (COLING 2022) is an open-domain Vietnamese NLI corpus evaluated with BERT, XLM-R, PhoBERT — [ViNLI](https://aclanthology.org/2022.coling-1.339); VLUE benchmark includes Vietnamese NLI — [VLUE](https://aclanthology.org/2024.findings-naacl.15.pdf); an adversarial Vietnamese NLI benchmark exists (2025) — [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S095741742503725X). The only ready-made Vietnamese NLI checkpoint surfaced was a 0-like community model `lizNguyen235/phoBert-vietnamese-nli` (AGPL-3.0, no evidence of quality) — [HF](https://huggingface.co/lizNguyen235/phoBert-vietnamese-nli). Treat as unvetted.
- **MiniCheck**: model list/README mention no multilingual support. **AlignScore**: English (spaCy `en_core_web_sm` splitter). **HHEM-2.1-Open**: English only. **Bespoke-MiniCheck-7B**: English per card. — sources as above.
- **BGE-M3** (retrieval to match a sentence to the best FACTS row): MIT, >100 languages, up to 8192 tokens, dense + sparse + multi-vector outputs, 1024-dim; usable via sentence-transformers or FlagEmbedding — [HF](https://huggingface.co/BAAI/bge-m3). It is also evaluated in the Vietnamese embedding benchmark VN-MTEB — [VN-MTEB](https://arxiv.org/html/2507.21500v1). Vietnamese-tuned embedding `AITeamVN/Vietnamese_Embedding` and reranker ViRanker (BGE-M3 based) exist — [HF](https://huggingface.co/AITeamVN/Vietnamese_Embedding), [ViRanker](https://link.springer.com/chapter/10.1007/978-3-032-18316-3_34).
- **Hardware figures**: MiniCheck 7B throughput (>500 docs/min) was measured on an A6000 GPU with vLLM (Linux-only); no Mac/CPU numbers published. HHEM: ~1.5 s per 2k-token input on x86 CPU, <600 MB RAM. — [MiniCheck repo](https://github.com/Liyan06/MiniCheck), [HHEM](https://huggingface.co/vectara/hallucination_evaluation_model)
- **Multilingual hallucination detection** is an active, immature area: benchmarks such as Poly-FEVER (EMNLP Findings 2026), PsiloQA (span-level, multilingual), MultiHal — [Poly-FEVER](https://aclanthology.org/2026.findings-emnlp.540.pdf), [PsiloQA](https://aclanthology.org/2025.findings-emnlp.626.pdf). Not verified whether Vietnamese is covered in each.

### Inferences
- A tiny Mac-friendly stack: BGE-M3 (retrieval) + mDeBERTa-v3 NLI (verification) + rules (numbers/names). All MIT, ~0.3B + ~0.57B, comfortably under 16 GB on CPU/MPS. (BGE-M3 param count not on the fetched card; commonly cited ~568M — unverified here.)
- XNLI-vi 79.3% is on short, clean sentence pairs; real accuracy on a long wiki premise + colloquial Vietnamese narration with fan slang will be lower. Expect to need a threshold calibrated on ~50–100 hand-labeled narration sentences.
- If FACTS rows are written/translated in Vietnamese while the wiki source is English, premise/hypothesis language mismatch (cross-lingual NLI) is possible with mDeBERTa (trained on 27 languages) but is weaker than same-language; simplest fix: keep the FACTS table (the authoritative layer) in Vietnamese and check against it, using the wiki text only to *author* the FACTS.
- MiniCheck-class models could be tried on Vietnamese via machine translation of narration to English; unverified whether the translation error cost is acceptable.
- Bespoke-MiniCheck-7B's non-commercial license matters only if the channel is monetized; a monetized YouTube channel is arguably commercial use — flag to the owner (inference, not legal advice).

### Gaps
- No found published evaluation of MiniCheck/AlignScore/HHEM on Vietnamese. No found Vietnamese-specific grounding/faithfulness checker.
- Could not confirm the "multilingual NLI dataset and model scaling analysis" (EMNLP Findings 2025) language list/negation findings (PDF unparseable): [paper](https://aclanthology.org/2025.findings-emnlp.1391.pdf). Its figure names suggest a negation-sensitivity analysis whose headline result in the extracted snippet was that best results came only from the biggest models — meaning small models may be weak on negation (single search-snippet evidence, treat as tentative).
- Apple-silicon (MPS/MLX) throughput for mDeBERTa not measured here.

---

## 3. Applying sentence-by-sentence against a fact table; separating factual claims from opinion/jokes

### Takeaway
Run NLI per *atomic factual sentence* against the best-retrieved FACTS rows (not the whole table). Jokes, similes and first-person commentary should be filtered out before verification with a cheap gate, otherwise they get "neutral/unsupported" and flood the report. No cheap, reliable, off-the-shelf Vietnamese opinion-vs-claim classifier was found; the realistic approach is rules + a hand-tagged narration convention + (optional) a one-shot LLM tagger, and treating "neutral" differently from "contradiction".

### Cited Findings
- Sentence-level granularity is the key to NLI working at all on long sources; document-level NLI underperforms — [SummaC](https://aclanthology.org/2022.tacl-1.10/). MiniCheck/Bespoke explicitly require single-sentence claims — [MiniCheck repo](https://github.com/Liyan06/MiniCheck).
- AlignScore's reference algorithm: claim → sentences; context → ~350-token chunks; per-sentence max over chunks; mean. Same pattern works with a retrieved top-k of fact rows instead of raw chunks. — [AlignScore repo](https://github.com/yuh-zha/AlignScore)
- HHEM scores are asymmetric (hypothesis more specific than premise = unsupported; the reverse = supported): exactly the behavior needed to catch added details like "a branch in his hand". — [HHEM card](https://huggingface.co/vectara/hallucination_evaluation_model)
- **Check-worthiness / claim detection** is an established subtask: MultiCW (16 languages, 123,722 samples, 2026) — [MultiCW](https://aclanthology.org/2026.findings-eacl.194.pdf); a survey of monolingual/multilingual/cross-lingual claim detection — [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S2949719124000141); LLMs follow check-worthiness annotation guidelines imperfectly — [FEVER 2024](https://aclanthology.org/2024.fever-1.27). VeriScore's whole design is to extract only *verifiable* claims and skip unverifiable content. — [VeriScore](https://aclanthology.org/2024.findings-emnlp.552)
- Factcheck-Bench reports ChatGPT check-worthiness detection with macro-F1 0.66 (task 1) and 0.32 (task 2) vs ~0.47/0.33 for an always-check-worthy baseline — i.e. automatic check-worthiness is weak. — [Factcheck-Bench](https://aclanthology.org/2024.findings-emnlp.830.pdf) (read from a search snippet table; column interpretation not verified).

### Inferences (design, not sourced facts)
- Cheap gate, in order: (1) rule-based skip for first-person/opinion markers already common in the user's own style rules (e.g. "mình", "tôi dám cá", "phải công nhận", questions, exclamations, quotes of the narrator's feelings, similes with "như/y hệt/cứ như"); (2) a content-word test: a sentence with no proper noun, number, or concrete object/action noun is probably commentary; (3) optionally a one-shot LLM (local Qwen-class or Claude) tagging each sentence `FACT | OPINION | JOKE | HYPOTHETICAL` with a short reason — **[LLM needed]**, but only one cheap pass.
- Better than classifying afterwards: make the *script writer* tag sentences (e.g., a `FACTS_REF` id per scene or a prefix marker for opinion). The project already requires per-claim sources in `FACTS.md`; a per-sentence `refs: [F12, F13]` field turns verification into "does row F12 entail this sentence", far easier than blind retrieval.
- Decision policy: `entailment` → pass; `contradiction` → hard flag; `neutral` on a FACT sentence → flag as "unsupported/invented detail"; `neutral` on OPINION/JOKE → ignore. Hypothetical what-if narration ("nếu Caesar sống tới 1989") needs the premise declared in FACTS as `HYPOTHESIS` rows, otherwise every counterfactual sentence is neutral.
- Invented visual/scene details ("a branch in his hand") are the *hardest* for the opinion/fact gate because they read as plain narration. Specific tactic: extract concrete nouns/verbs (objects, body parts, weapons, locations, numbers, names) from each narration sentence and require each to appear (lemmatized/alias-expanded) in the matched FACTS rows — a **[rules only]** lexical-coverage check that is cheaper and, for this failure type, probably more reliable than NLI. Combine: NLI neutral AND uncovered entity → high-confidence flag.

### Gaps
- No Vietnamese-specific subjectivity/opinion classifier was found in the sources searched; whether MultiCW's 16 languages include Vietnamese is unverified.
- No reported accuracy for NLI-based checkers on jokes/similes specifically.

---

## 4. Reported accuracy and known failure modes

### Takeaway
Best small checkers reach ~75–77% balanced accuracy on mixed English grounded-checking benchmarks — useful as a triage filter, not a verdict (roughly 1 in 4 decisions wrong at the margin). Failure modes with some support: asymmetry/specificity, long inputs, multi-sentence aggregation, negation, and low-resource-language / translated data. For Vietnamese there is no measured number.

### Cited Findings
- Balanced accuracy: MiniCheck-Flan-T5-L (0.8B) 75.0 avg on LLM-AggreFact; Bespoke-MiniCheck-7B 77.4; GPT-4o 75.9; Claude-3.5 Sonnet 77.2 — [leaderboard](https://llm-aggrefact.github.io/). HHEM-2.1-Open: 76.55 AggreFact-SOTA, 74.28 RAGTruth-QA, 64.42 RAGTruth-Summ (the latter shows big variance across datasets); margin over GPT-4 on RAGTruth-QA only 0.17 points. — [HHEM card](https://huggingface.co/vectara/hallucination_evaluation_model)
- SummaC-Conv 74.4% BAcc on SummaC benchmark. — [SummaC](https://aclanthology.org/2022.tacl-1.10/)
- Translated training data lowers NLI quality for complex tasks (mDeBERTa card caveat); performance on languages seen only in pre-training is likely lower than on fine-tuning languages; Vietnamese is in the fine-tuning set. — [mDeBERTa card](https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7)
- HHEM direction asymmetry (specific hypothesis not supported by general premise). — [HHEM card](https://huggingface.co/vectara/hallucination_evaluation_model)
- Tooling caveat: AlignScore chunks by ~350 tokens and relies on an English sentence splitter; MiniCheck needs claim split into sentences first (multi-sentence claims degrade). — [AlignScore repo](https://github.com/yuh-zha/AlignScore), [MiniCheck repo](https://github.com/Liyan06/MiniCheck)
- ALCE shows even strong LLMs fail to fully support claims with citations ~half the time on ELI5 — a reminder that the *generator* needs checking, and that attribution is hard even for LLMs. — [ALCE](https://arxiv.org/abs/2305.14627)
- Complementarity: QA-based and NLI-based metrics give complementary signals (TRUE, QAFactEval); combining helps. — [TRUE](https://arxiv.org/abs/2204.04991), [QAFactEval](https://arxiv.org/abs/2112.08542)
- A 2026 paper "Logic Matters in Lightweight Hallucination Classification for RAG" (multi-hop / long-context scenarios) and "PrefixNLI" exist, suggesting lightweight classifiers struggle at multi-hop and long context (only snippet-level evidence seen). — [Logic Matters](https://aclanthology.org/2026.acl-long.73.pdf), [PrefixNLI](https://aclanthology.org/2026.acl-long.63.pdf)

### Inferences
- Numbers (dates, ages, counts) and entity swaps are classically weak spots of NLI-based checkers; I did not obtain a verified source with measured rates in this session, so treat as a hypothesis and add a deterministic **[rules only]** numeric/entity check (extract numerals incl. Vietnamese number words → compare with FACTS) as a separate layer.
- Because the source is a *translated* wiki, errors can come from the translation, not the narration; keep FACTS (human-reviewed) as the single premise and use raw wiki text only for human lookups.
- With ~75% BAcc, expect false positives; the output should be a ranked review list for the human, matching the project rule "nghi sai dữ kiện thì đưa người dùng quyết từng câu" (no autonomous rewriting of approved text).

### Gaps
- No measured numeric/negation error rates for mDeBERTa-NLI or MiniCheck found; no Vietnamese-specific accuracy for any checker.
- Long-context behavior numbers (TRUE length analysis) not retrieved.

---

## 5. Concrete pipeline recommendation and effort

### Takeaway
Three layers, cheapest first: (A) deterministic rules on numbers/names/concrete nouns, (B) retrieval + multilingual NLI for entailment/contradiction, (C) optional LLM judge only on sentences left ambiguous. A first working version is roughly 1–2 days; calibrating thresholds on labeled data adds another day.

### Pipeline (inferred design built from the cited components)
1. **Prepare FACTS**: one atomic row per fact, stable id (F1…), Vietnamese text, aliases (names, Stand names raw, number forms), plus `HYPOTHESIS`/`CANON`/`FAN-GUESS` type column (fits the project's existing FACTS.md discipline). **[rules only]**
2. **Split narration** into sentences (the project already splits on dấu chấm; keep scene index). Optionally split compound sentences at "và/rồi/nhưng" into atomic claims — rule-based first; LLM decomposition only if needed (FActScore/VeriScore-style; note decomposition can hurt as well as help per [Decomposition Dilemmas](https://aclanthology.org/2025.naacl-long.320.pdf)).
3. **Gate**: tag each sentence FACT / OPINION / JOKE / HYPOTHETICAL (rules; optional one-shot LLM; or writer-supplied refs). Skip non-FACT. **[rules only / LLM optional]**
4. **Retrieve**: embed rows and sentences with BGE-M3 (dense, optionally sparse+dense hybrid for exact names), take top-3 rows per sentence (or the writer's declared refs). **[local small model]** — [bge-m3](https://huggingface.co/BAAI/bge-m3)
5. **Entail**: concatenate top rows as premise (short, so no chunking), sentence as hypothesis; run mDeBERTa-v3 multilingual NLI → P(entail), P(neutral), P(contradict). Per AlignScore-style aggregation take the best premise (max entailment) and the worst contradiction. **[local small model]** — [mDeBERTa NLI](https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7)
6. **Lexical-coverage layer** (catches "branch", "sniper"): every number, proper noun and concrete noun/verb in the sentence must be covered by the retrieved rows (with alias list); otherwise flag `UNSUPPORTED_DETAIL: <token>`. **[rules only]**
7. **Optional LLM second opinion** only for flagged-or-ambiguous sentences (entail 0.3–0.7): prompt with fact rows + sentence, ask "is every detail supported? list unsupported details", output JSON; or run Bespoke-MiniCheck-7B (Ollama, 4.7 GB) on an English translation — **[LLM needed]**, English-only, non-commercial license. A Claude/other API call over only the flagged few sentences is also cheap.
8. **Report**: per scene → sentence, verdict (PASS / UNSUPPORTED_DETAIL / CONTRADICTION / NEEDS_HUMAN), matched fact ids, offending tokens. No auto-rewrite.
9. **Calibrate**: hand-label ~100 sentences from existing approved scripts (including known-invented ones such as the branch/sniper cases) and set thresholds per class; re-measure precision/recall. Without this, the 79.3% XNLI-vi figure should not be trusted for this domain.

### Effort estimate (inference)
- Layers A+B in Python via `uv run --with sentence-transformers --with transformers`, matching the repo rule that Python libs stay in skill scripts (see `tech-stack.md`): ~1–2 days including FACTS schema + sentence/atom splitting.
- Threshold calibration with labeled data: ~0.5–1 day.
- Optional LLM judge wiring: ~0.5 day.

### Cited Findings (supporting design choices)
- Retrieval over source then NLI is the structure of the AlignScore/SummaC family; RAGAS faithfulness = supported claims / total claims and can use HHEM for the verifier — [AlignScore](https://github.com/yuh-zha/AlignScore), [RAGAS](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/faithfulness/).
- MiniCheck authors recommend sentence-level claims, documents only need chunking beyond 32K tokens (7B). — [Bespoke HF](https://huggingface.co/bespokelabs/Bespoke-MiniCheck-7B)

### Gaps
- No end-to-end open-source tool found that does Vietnamese FACTS-table verification out of the box; this must be assembled.
- Effort numbers are estimates, not from sources. MLX/MPS speed for mDeBERTa and BGE-M3 on M4 not measured.
- GitHub last-commit dates/maintenance status for MiniCheck, AlignScore were not visible on the fetched pages (MiniCheck's latest dated update on page: Sept 2024); AlignScore maintenance activity unknown.
