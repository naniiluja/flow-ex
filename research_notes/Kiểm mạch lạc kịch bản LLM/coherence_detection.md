# Automatic detection of discourse-coherence and logic errors in long LLM-written text (no large generative LLM judge)

Scope: ~4,000-word Vietnamese spoken-narration script. Error types: (a) dangling/forward references, (b) circular statements, (c) cross-paragraph contradictions / inconsistent entity attributes, (d) mismatched metaphors, (e) unintroduced entities / pronouns with no antecedent.

Convention used below: **[LLM]** = needs a large generative LLM; **[LOCAL]** = runs with small local models, classical NLP or rules only; **[MY DESIGN]** = my own proposal built from cited pieces, not itself validated in any source. Everything in "Cited Findings" has a URL; everything in "Inferences" is my synthesis and may be wrong.

---

## Q1. What does the academic literature offer for coherence detection (entity grid, centering, discourse parsing, sentence-order discriminators, topic segmentation, coherence metrics), and which run locally and cheaply?

### Takeaway
Classical entity-based and centering-based models (entity grid, DiscoScore) are cheap and local but were built to rank/score whole texts, not to point at a specific broken sentence, and their reported gains are mostly at system level and English-only. Synthetic sentence-order discriminators do not predict real-world coherence quality. The strongest "scorers" (G-Eval, UniEval) are LLM- or large-model-based, and the fine-grained span-level coherence-error detectors that exist were trained on English narrative summaries. No off-the-shelf tool gives a trustworthy per-sentence "this reference is dangling" flag for Vietnamese.

### Cited Findings
- Entity grid (Barzilay & Lapata) represents a text as a grid of entities by sentence and models how entity mentions are distributed/transition across sentences, based on the intuition that there is a canonical order of how entities occur. It is the foundational local-coherence model; original code is a Lisp file. — [Barzilay & Lapata 2008 (Cambridge teaching copy)](https://www.cl.cam.ac.uk/teaching/1617/R216/entitycoherence.pdf); [paper code page](https://groups.csail.mit.edu/rbg/code/entity_grid.html); [N15-1115 description of the intuition](https://aclanthology.org/N15-1115.pdf)
- Neural entity-grid variants exist (CNN over the entity grid for sentence ordering and summary coherence rating; neural entity grid for asynchronous conversations; graph-based neural local coherence model). — [Nguyen & Joty 2017](https://aclanthology.org/P17-1121); [Mesgar & Strube 2021, graph-based](https://aclanthology.org/2021.findings-emnlp.199.pdf); [Neural entity grid for conversations](https://aclanthology.org/P18-1052.pdf)
- Lin, Ng & Kan (ACL 2011) is the classic PDTB-style discourse-relation approach to coherence (discourse-relation transitions as features). Only the title/venue was verified; the abstract fetch returned no body text. — [Lin, Ng, Kan 2011](https://aclanthology.org/P11-1100)
- DiscoScore (EACL 2023) uses BERT plus Centering theory ("readers' focus"). Variants: DS-Focus (compares shared foci embeddings; encoder Conpono) and DS-Sent (sentence-connectivity graph; BERT-NLI encoder). It is reference-based (needs a human reference), English-only, constrained by BERT's 512-token limit, and its advantage is reported at system level, not at summary/document level. SummEval system-level Kendall on coherence: DS-Focus(NN) 75.76 vs BARTScore(max) 78.79; BERTScore 30.30. — [DiscoScore (arXiv HTML)](https://arxiv.org/html/2201.11176v4); [code (AIPHES/DiscoScore)](https://github.com/AIPHES/DiscoScore)
- "Rethinking Coherence Modeling" (EACL 2021): five models (EGrid, NeuralEGrid, LexNeuEGrid, TransModel, UnifiedModel). Global sentence-order discrimination accuracy: EGrid 81.60, UnifiedModel 93.19; TransModel >90 yet poor on downstream tasks. Conclusion: weak correlation between synthetic-task and downstream performance ("higher accuracies on synthetic tasks do not translate into better performance on downstream tasks"). — [arXiv 2004.14626 HTML](https://arxiv.org/html/2004.14626v2)
- SummEval coherence correlations (summary level, Spearman): ROUGE-1 0.167, BERTScore 0.284, BARTScore 0.448, UniEval 0.575, G-Eval-3.5 0.440, G-Eval-4 0.582. G-Eval-4 systematically scored GPT-3.5 summaries above human-written ones even when humans preferred the human ones (bias toward LLM-generated text). — [G-Eval paper](https://arxiv.org/html/2303.16634)
- CoheSentia (EMNLP 2023): 500 generated paragraphs, each annotated both holistically (one score) and incrementally (sentence by sentence with a reason). Incremental annotation gives higher agreement (Krippendorff alpha 0.86 vs 0.66). Fine-tuned detectors (BERT, DeBERTa, Flan-T5, GPT-3) perform "relatively low"; zero-shot GPT-3.5 paragraph-level coherence scoring P/R/F1 is 24/24/24 (holistic) and 23/23/23 (incremental), while sentence-level reasoning is much better (coherence 75/70/72; cohesion 72/72/72; consistency 60/68/62; relevance 56/75/59). — [CoheSentia arXiv HTML](https://arxiv.org/html/2310.16329); [ACL Anthology abstract](https://aclanthology.org/2023.emnlp-main.324/)
- SNaC (EMNLP 2022): span-level coherence-error annotation for 6.6k sentences across 150 book/movie summaries, with a taxonomy of coherence errors; authors say they train "a strong classifier for automatically localizing coherence errors". The abstract page gave no metrics and did not list the error categories (the body PDF could not be parsed by my fetch tool). — [SNaC abstract](https://aclanthology.org/2022.emnlp-main.29/)
- Topic segmentation: TextTiling (sliding windows, cosine similarity, local minima) is the classic unsupervised method; DeepTiling replaces bag-of-words with neural sentence encoders; a 2023 study finds good topic segmentation does not always depend on good cohesion modelling. — [Hearst 1997](https://aclanthology.org/J97-1003.pdf); [DeepTiling repo](https://github.com/Ighina/DeepTiling); [Comparing neural sentence encoders for topic segmentation](https://pmc.ncbi.nlm.nih.gov/articles/PMC10702997); [Segmentation survey 2024](https://aclanthology.org/2024.findings-emnlp.174.pdf)
- RST discourse parsing: DMRST (multilingual joint segmentation + parsing, 2021) and UniRST (Oct 2025; 18 treebanks, 11 languages, XLM-R-large backbone; end-to-end F1 Span 64.8 / Nuclearity 52.1 / Relation 43.4 / Full 42.5; code released). The 11 languages are Czech, German, English, Basque, Persian, French, Dutch, Brazilian Portuguese, Russian, Spanish, Chinese. Vietnamese is NOT among them. — [UniRST arXiv](https://arxiv.org/html/2510.06427); [DMRST](https://aclanthology.org/2021.codi-main.15)
- UniSumEval and others use UniEval/G-Eval coherence scores as baselines for LLM-era evaluation (confirms they are the usual reference metrics, not local rule-based tools). — [UniSumEval](https://aclanthology.org/2024.findings-emnlp.227.pdf)
- A 2025 NAACL paper proposes a unified coherence model claiming SOTA on individual coherence tasks and on scoring natural and generated text; I could not read its body (PDF unreadable via my tool), so model size/availability are unverified. — [NAACL 2025 unified coherence model](https://aclanthology.org/2025.naacl-long.277.pdf)

### Inferences
- **Runnable locally and cheaply [LOCAL]:** entity grid (needs a coreference/NP extractor, see Q2), DiscoScore-style focus overlap (needs BERT-class encoder; reference-based, so only usable against a reference text, which a fresh script lacks), TextTiling/DeepTiling topic segmentation with a multilingual or Vietnamese sentence encoder, UniRST-style RST parsing (XLM-R-large, ~560M params; Vietnamese is zero-shot, unvalidated), small fine-tuned NLI models (Q3).
- **Needs an LLM or a large fine-tuned scorer [LLM]:** G-Eval; UniEval (T5-based, English-trained, I did not verify its size); CoheSentia-style reason generation; ConStory-style contradiction extraction (Q4).
- Because these models output a document-level score or a ranking, they are better for **A/B comparing two drafts** (does the rewritten script score higher?) than for pinpointing a given defect. Use them as a regression alarm, not as an error locator.
- A discourse-structure feature that IS cheap and locatable: topic-segmentation boundary shifts. A segment boundary where a sentence's embedding is far from all prior sentences flags "topic jumps", which loosely proxies relevance (CoheSentia's "relevance" category) but not references or logic.

### Gaps
- I found no published precision/recall for entity-grid or DiscoScore on spoken-style, long (4,000-word), non-English text.
- SNaC detector metrics and error taxonomy were not retrievable (only the abstract); UniEval size and exact coherence numbers were not independently verified here.
- No source found that evaluates RST/PDTB parsers on Vietnamese.

---

## Q2. Which rule-based / NLP-library approaches can flag (a) dangling or forward references, (e) unintroduced entities / pronouns with no antecedent, (b) circular claims? Concrete algorithms.

### Takeaway
No cited source validates a rule or library pipeline for these exact error types; the cited literature shows (1) unintroduced-entity errors are the most common coherence error humans mark in generated text ("cohesion"), (2) neural coref and LLM mention resolution are far from perfect, especially on pronouns and "none-of-the-above" cases, and (3) circular reasoning is a logic-fallacy class where even trained models do poorly. Concrete algorithms below are **[MY DESIGN]**, buildable with regex plus a Vietnamese tokenizer/NER plus an embedding model, and should be treated as high-recall *flaggers* for human review, not judges.

### Cited Findings
- In CoheSentia the incoherence "reason" categories were Cohesion (formal links between sentences, e.g. "the new sentence discusses an entity which has not been introduced yet", unclear discourse relations), Consistency (conflicts with earlier content or world knowledge), and Relevance. Cohesion errors were the most common; annotators agreed best on cohesion (per-sentence kappa 0.87 vs 0.69 for relevance). Fine-tuned models showed relatively good precision but low recall on cohesion. — [CoheSentia arXiv HTML](https://arxiv.org/html/2310.16329)
- IdentifyMe (mention resolution in ~1,700-2,000-word literary passages): GPT-4o 81.9%, Gemini-1.5-Flash 73.9%, GPT-4o-mini 63.3%, Llama-3.1-8B 53.3%, Mistral-7B 51.5% (random 18.0%); humans 92-94% on a 50-question subset where GPT-4o scored 70%. Pronouns are harder than nominals (GPT-4o 78.7% vs 85.2%); "None of the Above" cases are especially hard (open models drop >50%; models pick an entity when none applies); ~40% of nested-mention errors choose an overlapping mention's entity. — [IdentifyMe](https://arxiv.org/html/2411.07466v2)
- Coreference tools: fastcoref (MIT, English models; F-COREF paper), Maverick (≈500M parameters, ~170x faster inference than prior SOTA, CoNLL-2012 SOTA; multilingual support not mentioned on the abstract page). — [fastcoref](https://github.com/shon-otmazgin/fastcoref); [Maverick abstract](https://aclanthology.org/2024.acl-long.722)
- CRAC 2025 multilingual coreference shared task (CorefUD 1.3, 17 languages; Vietnamese NOT included): best system was a non-LLM ensemble (CorPipeEnsemble, macro CoNLL F1 75.84); best LLM-track system 62.96, almost 13 points lower. A 2026 CRAC paper claims a single CRF-based multilingual coreference model for 20 languages without LLMs or pretrained encoders. — [CRAC 2025 findings](https://arxiv.org/html/2509.17796v2); [Lightweight multilingual coref without LLMs](https://aclanthology.org/2026.codi-1.26.pdf)
- Logical-fallacy detection (Jin et al., EMNLP Findings 2022): pretrained LMs "perform poorly"; a structure-aware classifier beats the best LM by 5.46% F1 on the Logic dataset and 4.51% on LogicClimate. Whether circular reasoning is a labelled class was not verifiable from the abstract page. Dataset is English; repo and a Hugging Face copy exist. — [Logical Fallacy Detection](https://aclanthology.org/2022.findings-emnlp.532); [arXiv 2202.13758](https://arxiv.org/abs/2202.13758); [repo](https://github.com/causalNLP/logical-fallacy); [HF dataset](https://huggingface.co/datasets/tasksource/logical-fallacy)
- Later fallacy work: MAFALDA (benchmark and comprehensive study), LLM prompting with counterarguments/explanations, autoformalization into first-order logic, and "Flee the Flaw" template/slot-filling annotation of fallacy logic (400 fallacious arguments). Details not read. — [MAFALDA](https://aclanthology.org/2024.naacl-long.270.pdf); [Flee the Flaw](https://aclanthology.org/2024.emnlp-main.1142.pdf)

### Inferences
Concrete algorithms **[MY DESIGN]** (all [LOCAL] unless stated):

1. **Forward-reference phrase detector (a).** Regex over normalized, diacritic-aware lowercase text for cataphoric/deictic markers: "ở phần sau", "lát nữa", "lúc sau", "xếp hạng (thứ )?N", "hạng (nhất|hai|ba|N)", "tập (này|trước|sau)", "phần (này|trước|sau|tiếp)", "như đã nói", "như mình vừa kể", "mình sẽ (kể|nói)... ở", "(video|tập|phần) này". For each hit record sentence index i, then resolve the target:
   - *Ordinal/rank targets:* maintain a map `introduced[ordinal] = first sentence index where "hạng N" / "thứ N" / heading appears as a section header`. Flag any "ở hạng N" mention at sentence i < introduced[N] (true forward ref) and any N never introduced (dangling).
   - *"As I said earlier" targets (anaphoric to discourse):* require the quoted concept (noun phrase, via underthesea/VnCoreNLP chunking) to have a prior mention with tf-idf/embedding cosine ≥ τ in sentences < i; else flag "no prior statement".
   - *Deictic "this episode/video/chapter":* flag when no entity of the matching type (episode name, title) has been seen in the previous k sentences or in the script header metadata.
2. **First-mention tracker (e).** Run NER + noun-phrase chunking per sentence (underthesea `ner`/`chunk`, or VnCoreNLP / PhoNLP). Build `first_seen[entity_surface_normalized]`. Flag (i) definite/deictic NPs ("cậu ấy", "gã đó", "bộ phim này", "ông già") whose head noun type has zero prior mentions in the last k sentences, (ii) capitalised or NER-tagged names appearing for the first time without an introducing construction (apposition, "tên là", "một ... tên ...", "gọi là"). Heuristic: in Vietnamese, a bare proper noun used for the first time as a subject with no classifier/role word is suspect. Produces many false positives for well-known names, so whitelist a project glossary (the repo already keeps FACTS.md / phien-am.md per film).
3. **Pronoun-antecedent check (e).** Vietnamese kinship/role terms double as pronouns ("ông", "bà", "cậu", "hắn", "nó", "anh ta"). Algorithm: for each such pronoun at sentence i, collect candidate antecedents = person/animate NER/NPs in sentences i-2..i with compatible gender/animacy markers; flag if 0 candidates (dangling) or ≥2 same-gender candidates (ambiguous), mirroring the repo's own rule "two same-gender characters → repeat the name". Optionally rank candidates with a Vietnamese-capable coref model if one is available (see Q5; none validated).
4. **Entity-grid features [LOCAL].** Build the grid from the first-mention tracker above (entity x sentence, roles S/O/X/–). Features: entities that jump from absent to subject role with no prior row entry; entities that appear exactly once (singletons) in the final third (possible dangling payoffs); long gaps (>N sentences) between mentions of a main entity (reader loses referent, matters for listening-only audiences). Use as flags rather than the trained ranking model.
5. **Circular-claim detector (b), cheap proxy.** For each claim sentence S of the form `X vì/nên/do/bởi Y` or `Y, nên X`, split into premise P and conclusion C (cue words: "vì", "do đó", "nên", "cho nên", "bởi vậy", "tại vì"). Compute embedding cosine(P, C) with a multilingual sentence encoder (e.g. an LaBSE/bge-m3-class model; Vietnamese support of any particular model must be checked) and lexical overlap of content-word lemmas (after dropping stopwords). Flag when cosine > ~0.85 or when ≥70% of conclusion content words already appear in the premise. Add an antonym/negation check via the NLI model in Q3: if NLI(P→C) = entailment with high confidence AND P and C share a head predicate, it's "restating". This catches "he lost because he was dumb"-style tautologies only when premise and conclusion are lexically/semantically near-duplicates; it will NOT catch longer-range circular chains (A because B, B because A paragraphs later). For chains, build a directed "because" graph over claims (nodes = normalized claim embeddings clustered at cosine > τ) and look for cycles.
6. **Calibration.** Because none of these were validated in published work, tune on a small hand-labelled set: take 3-5 existing finished scripts the owner approved plus the same scripts with 10-20 injected defects (swap two paragraphs to create forward references; delete an intro sentence; duplicate a conclusion as its premise), and measure recall of the flaggers. CoheSentia-style incremental annotation (sentence-by-sentence with a reason) is the best-supported way to build such a set because it gave the highest annotator agreement (alpha 0.86).
- Realistic expectation: the regex/deictic detector (item 1) and first-mention tracker (item 2) should have high recall for the narrow pattern types, low precision overall; they cannot validate that the *target* of "như đã nói" is semantically the right earlier statement.

### Gaps
- No source reports precision/recall of regex or NER-based first-mention detection for dangling references, in any language.
- No source evaluates circular-reasoning detection specifically (Jin et al. class list not verified).
- No source reports behaviour on Vietnamese pronouns/kinship terms as anaphors beyond the narrative-coreference paper in Q5.

---

## Q3. Cross-paragraph contradictions and inconsistent entity attributes (c): what runs locally?

### Takeaway
Small NLI models and chunked NLI (SCALE-style) can run locally and approach GPT-4-level macro-F1 on long-document factual inconsistency against a *source*, but self-contradiction inside one document (no source) is hard even for GPT-4, with near-random binary judgment. An attribute-extraction-then-compare approach is the practical local route for entity attributes (names, numbers, dates, ranks).

### Cited Findings
- ContraDoc (self-contradictions in single documents; 449 contradictory + 442 clean docs, 100-2,200 tokens; English): zero-shot binary judgment is near random. GPT-4 accuracy 53.8% (precision 97.0%, recall 8.0%, F1 15.6%); GPT-3.5 F1 0.4%; PaLM2 F1 22.0%; Llama-2-70B-chat F1 43.7% (precision 51.0%). Locating the evidence works better when told a contradiction exists (GPT-4 top-5 evidence hit 70.2%; judge-then-find 92.7% but only 35.6% correct on positives). Hardest types: emotion/mood (50.0%), causal (55.6%), perspective/opinion (61.4%); easiest: numeric (87.7%) and negation (85.1%). Models mostly answer "No" (low recall). — [ContraDoc](https://arxiv.org/html/2311.09182v2)
- SCALE (EMNLP 2023): chunks the source into large pieces (512-token chunks), scores each sentence by max entailment probability over chunks using Flan-T5 backbones (base/large/XL/XXL), binary-search for explanation. On ScreenEval (52 dialogues, 624 summary sentences, ~6,073 tokens per doc) macro F1: GPT-4 77.95, SCALE-XL 73.86, SCALE-large 68.74, ChatGPT 56.5; ROC-AUC SCALE-large 76.1 vs 73.5 for QAFactEval. SCALE-base takes ~1.1 s per score vs ChatGPT ~2,544 s total vs GPT-4 7,255 s total and ~$102 for GPT-4. Needs a *source* document to compare against. — [SCALE](https://arxiv.org/html/2310.13189v2)
- PrefixNLI (ACL 2026): detects factual inconsistencies "as soon as they arise" with NLI; details not read. — [PrefixNLI](https://aclanthology.org/2026.acl-long.63)
- ConStory-Checker / "Lost in Stories" (arXiv Mar 2026, 8,000-10,000-word LLM stories): taxonomy of 5 categories / 19 subtypes (Timeline & Plot Logic; Characterization; World-building & Setting; Factual & Detail Consistency incl. appearance, nomenclature, quantitative mismatches; Narrative & Style). Detector is **LLM-based (o4-mini judge)**: extract facts by category, pairwise contradiction classification, evidence chains. Validation on 200 stories with 1,000 injected errors: precision 0.884, recall 0.550, F1 0.678 (human experts P 0.660, R 0.139; the paper text and table disagree on human recall). Factual/detail and timeline errors dominate; best model GPT-5-Reasoning 0.113 errors/10K words. — [Lost in Stories](https://arxiv.org/html/2603.05890v1)
- Multilingual NLI model mDeBERTa-v3-base-xnli-multilingual-nli-2mil7 (0.3B params, MIT): Vietnamese XNLI test accuracy 0.793; trained partly on machine-translated NLI data ("reduces the quality of the data"); no FP16 support. — [HF model card](https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7)
- Vietnamese NLI resources: ViNLI (>30,000 human-annotated pairs from >800 news articles, 13 topics; best system 14.20 accuracy points below humans) and ViANLI (adversarial). PhoBERT-based models are used there. — [ViNLI](https://aclanthology.org/2022.coling-1.339); [ViANLI](https://arxiv.org/html/2406.17716v3)

### Inferences
**[MY DESIGN, LOCAL]:**
- **Attribute-ledger approach.** Per entity, extract (entity, attribute, value, sentence) tuples with rules: numbers+units ("năm 1989", "20 tuổi", "hạng 3", "15 m"), dates, rank ordinals, locations (NER LOC), kinship/role. Store in a dict keyed by normalized entity; flag when the same (entity, attribute) gets two different values in different paragraphs. This directly targets ContraDoc's easiest classes (numeric, negation) and ConStory's "quantitative mismatch/nomenclature" subtypes, and costs nothing. Add normalization for Vietnamese number words ("hai mươi" vs "20") since the script keeps narration in words.
- **Pairwise NLI over candidate pairs.** Instead of comparing all O(n²) sentence pairs in 4,000 words (~300 sentences → ~45k pairs; mDeBERTa-base at 512 tokens is feasible on CPU/Apple silicon but slow), prefilter pairs that mention the same entity or have embedding cosine above a threshold, then run NLI; flag only contradiction-prob > 0.9. Expect strong false positives on narration that deliberately changes state over time ("trước đây hắn khoẻ, giờ hắn yếu") because NLI ignores temporal qualifiers; ContraDoc's finding that subjective contradictions are hardest suggests it will also miss tone/opinion shifts.
- Self-contradiction without a source is where even GPT-4 fails zero-shot (F1 15.6%), so a local NLI pipeline should not be expected to beat that; its value is surfacing *candidates* cheaply for the owner to eyeball (the repo's own rule: owner decides doubtful facts, no agent review).

### Gaps
- No evaluation of NLI-based self-contradiction detection on 4,000-word Vietnamese spoken-style text was found.
- Reported ConStory/ContraDoc numbers are English; no Vietnamese equivalent found.
- PrefixNLI contents not read.

---

## Q4. Mismatched metaphors / similes (d): anything usable?

### Takeaway
Metaphor *identification* models exist (MelBERT etc.) but are English-centric, and published analyses show they exploit dataset artifacts; I found no literature on detecting *mixed or mismatched* metaphors across a passage. This error type is realistically only detectable by a human or an LLM judge.

### Cited Findings
- Metaphor identification work: MelBERT (late interaction over BERT using metaphor identification theories), relation-level metaphor identification with contextual modulation, analyses of LMs for metaphor recognition, ContrastWSD, a multi-task hyperbole+metaphor framework, and a 2024 paper arguing that merely judging "metaphor or not" is not enough ("reasonable metaphor detection"). — [MelBERT](https://aclanthology.org/2021.naacl-main.141.pdf); [Contextual Modulation](https://aclanthology.org/2020.findings-emnlp.36.pdf); [LM analysis for metaphor recognition](https://aclanthology.org/2020.coling-main.332.pdf); [ContrastWSD](https://aclanthology.org/2024.lrec-main.346.pdf); [Hyperbole+metaphor](https://aclanthology.org/2023.findings-acl.26.pdf); [Reasonable Metaphor Detection](https://aclanthology.org/2024.findings-emnlp.336.pdf)
- "Construction Artifacts in Metaphor Identification Datasets" shows scores on several datasets drop sharply when models are forced to rely on the definition/phrase alone (for example TroFi 75.78 → 56.67 with a PME-style input, -25.2%), i.e. benchmark scores partly reflect annotation artifacts. — [Construction Artifacts](https://aclanthology.org/2023.emnlp-main.406.pdf)
- A survey of computational metaphor processing covers identification, interpretation, generation. — [Survey, AI Review 2023](https://link.springer.com/article/10.1007/s10462-023-10564-7)

### Inferences
- A mixed-metaphor flagger would need (1) metaphor identification per clause and (2) a source-domain label per metaphor (e.g. "fire", "journey", "war") and (3) a rule that two incompatible source domains in one clause/sentence is suspect. Steps 2-3 have no cited off-the-shelf implementation; step 1 is English-only. **[MY DESIGN, weak]:** lexicon of source-domain verbs/nouns for the Vietnamese narrator's idiom, flag sentences containing ≥2 domains from a small curated set (e.g. {nước/biển/chìm} + {lửa/cháy}). High false-positive risk; recommend human or LLM review instead.
- Repo's own rule ("một ẩn dụ đã nói ra phải có hình hoặc lời dựng trước đó") is a *grounding* check that could be approximated with the first-mention tracker: a metaphor vehicle noun with no prior mention.

### Gaps
- No paper found on automatic detection of mixed/mismatched metaphors; no Vietnamese metaphor identification resource found.

---

## Q5. What exists for Vietnamese specifically, and how mature is it?

### Takeaway
Vietnamese has mature *low-level* tools (word segmentation, POS, NER, dependency parsing via VnCoreNLP/PhoNLP/underthesea; PhoBERT encoders; ViNLI) but essentially nothing mature for coreference, discourse parsing or coherence scoring. The only Vietnamese coreference work I found is a 2024/25 narrative-text dataset evaluated with GPT-3.5/GPT-4 few-shot, with no reported trained local model or released data.

### Cited Findings
- Coreference for Vietnamese narrative texts (PACLIC 2024; arXiv Apr 2025): 266 VnExpress narrative texts (263 for evaluation), average 55.1 mentions and 9.4 entities per text, **only human entities annotated**; GPT-3.5-Turbo and GPT-4 few-shot (3 documents in prompt): CoNLL F1 0.478 / 0.735, MUC F1 0.640 / 0.858, B-Cubed 0.474 / 0.723, CEAFφ 0.321 / 0.625. No inter-annotator agreement reported; dataset/code release not stated on the page; PhoBERT/XLM-R not evaluated. — [arXiv 2504.19606](https://arxiv.org/html/2504.19606v1); [ACL Anthology](https://aclanthology.org/2024.paclic-1.139)
- An older rule/feature-based Vietnamese coreference system exists for electronic medical records (domain-specific). — [VNU JCSCE 2018](https://jcsce.vnu.edu.vn/index.php/jcsce/article/download/210/91)
- Vietnamese is absent from the CorefUD-based multilingual coreference shared tasks (CRAC 2025: 17 languages, no Vietnamese). — [CRAC 2025](https://arxiv.org/html/2509.17796v2)
- Vietnamese is absent from UniRST's 11 languages for RST parsing. — [UniRST](https://arxiv.org/html/2510.06427)
- **VnCoreNLP** (NAACL 2018 demo): Java toolkit, word segmentation + POS + NER + dependency parsing; Java 1.8+; Python wrapper `py_vncorenlp`; 679 GitHub stars; license file present but type not shown on the page I read; activity dates not shown. — [GitHub](https://github.com/vncorenlp/VnCoreNLP); [paper](https://aclanthology.org/N18-5012.pdf)
- **PhoNLP** (NAACL 2021 demo): joint POS/NER/dependency parsing built on PhoBERT; I could not read its numbers or license (PDF unreadable). — [PhoNLP paper](https://aclanthology.org/2021.naacl-demos.1.pdf)
- **PhoBERT**: base 135M, large 370M parameters, MIT; max length 256 tokens; input must be word-segmented (VnCoreNLP RDRSegmenter via `py_vncorenlp`); a PhoBERT-v2 (135M, trained also on 120GB OSCAR-2301) is licensed AGPL-3.0. 811 GitHub stars. — [PhoBERT repo](https://github.com/VinAIResearch/PhoBERT)
- **underthesea**: Apache-2.0, 1.8k stars, Python 3.10-3.14, provides sentence segmentation, word segmentation, POS, chunking, NER, dependency parsing, classification, sentiment; since v9.3.0 it is also positioned as an "Agentic AI Toolkit". Its NER offers a CRF default and a transformer model (`vietnamese-ner-v1.4.0a2`, extra `[deep]` install), recognizing PER/LOC/ORG; the docs I read give no F1 and mention no coreference or discourse functionality. — [GitHub](https://github.com/undertheseanlp/underthesea); [NER doc](https://undertheseanlp.github.io/underthesea/docs/technical-reports/ner)
- Vietnamese NLI: ViNLI (>30k pairs, best model 14.20 accuracy points below humans); ViANLI adversarial; a separate dataset paper reports a fine-tuned BERT "viNLI" at 94.79% vs 64.04% for viXNLI (this paper's numbers refer to its own in-domain test set). Multilingual mDeBERTa NLI: 79.3% on Vietnamese XNLI. — [ViNLI](https://aclanthology.org/2022.coling-1.339); [PMC article](https://pmc.ncbi.nlm.nih.gov/articles/PMC9311348); [mDeBERTa card](https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7)
- My searches for "ViCoref" and for Vietnamese discourse-parsing/coherence corpora returned no resource by those names; results were the narrative coreference paper above, a Vietnamese dependency-parsing shared task (VLSP 2020), and non-Vietnamese coherence corpora (Chinese essays, Czech). — [VLSP 2020 UD parsing](https://aclanthology.org/2020.vlsp-1.15.pdf)

### Inferences
- Practical local Vietnamese stack **[LOCAL]:** underthesea or py_vncorenlp for tokenization/NER/chunking; PhoBERT (needs word segmentation) or a multilingual encoder for embeddings; mDeBERTa-xnli or ViNLI-fine-tuned PhoBERT/XLM-R for NLI. Note licence differences (PhoBERT-v2 AGPL; PhoBERT v1 MIT; underthesea Apache-2.0; VnCoreNLP licence unverified); the repo is a public MIT-like project so check before vendoring.
- A Vietnamese coreference resolver is not available as a maintained, validated local tool; the 0.735 CoNLL F1 for GPT-4 few-shot on *human entities only* in short news narratives is the only quoted number, and it is for an LLM. For spoken narration with heavy kinship-term pronouns, expect lower. Hence pronoun-antecedent checking should use the heuristic in Q2 item 3, not a coref model.
- Maturity ranking (my judgment): VnCoreNLP/PhoNLP/underthesea/PhoBERT mature (years of use, thousands of stars); ViNLI/ViANLI moderate; Vietnamese coreference experimental; Vietnamese discourse/coherence essentially nonexistent.

### Gaps
- VnCoreNLP licence type, latest commit date and accuracy figures; PhoNLP accuracy/licence; underthesea dependency/NER F1; whether the Vietnamese coreference dataset is public: all not confirmed.
- Whether any Vietnamese-capable open coref model exists after 2025 (e.g. via XLM-R fine-tuning on a Vietnamese corpus) was not found.

---

## Q6. How reliable are these detectors, and what can't they detect? Which need an LLM?

### Takeaway
Reported reliability for the whole class is low: coherence discriminators don't transfer to real tasks, paragraph-level coherence scorers sit around 23-24% F1 even with GPT-3.5, self-contradiction detection is near random zero-shot, and even the best LLM-based long-story checker misses ~45% of injected errors. Cheap local detectors can reliably catch only *surface-checkable* patterns (numeric/ordinal mismatches, regex-visible forward references, first-mention gaps). Semantic logic errors (circularity, causal and opinion contradictions, mixed metaphors) remain beyond them.

### Cited Findings
- Coherence discriminators trained on synthetic sentence-order tasks transfer poorly to downstream tasks (global discrimination >90% for some models but MT/summarization agreement weak). — [Rethinking Coherence Modeling](https://arxiv.org/html/2004.14626v2)
- Paragraph-level coherence scoring by GPT-3.5 zero-shot: F1 23-24%; fine-tuned detectors "unsatisfactory"; sentence-level reason labelling is far better (62-72 F1). — [CoheSentia](https://arxiv.org/html/2310.16329)
- ContraDoc: zero-shot self-contradiction detection near random (accuracy 50.1-53.8%), models conservative (recall 0.2-13% except Llama-2-70B at 38.3%). — [ContraDoc](https://arxiv.org/html/2311.09182v2)
- ConStory-Checker (LLM, o4-mini): precision 0.884, recall 0.550 on injected errors in 8k-10k-word stories; humans reached recall only ~0.14 on the same task. — [Lost in Stories](https://arxiv.org/html/2603.05890v1)
- SCALE (T5-based NLI) is cheap and competitive with ChatGPT (SCALE-XL 73.86 vs ChatGPT 56.5 macro F1) but trails GPT-4 (77.95), and requires a source text. — [SCALE](https://arxiv.org/html/2310.13189v2)
- LLM-as-judge bias: G-Eval-4 favoured LLM-written summaries over human-written ones even against human preference; human agreement on high-quality summaries was very low (Krippendorff alpha 0.07). Warning that an LLM judge may not penalise LLM-written script flaws. — [G-Eval](https://arxiv.org/html/2303.16634)
- Coreference: LLM-based submissions did not beat the best non-LLM system at CRAC 2025 (62.96 vs 75.84 macro CoNLL F1). — [CRAC 2025](https://arxiv.org/html/2509.17796v2)
- DiscoScore: gains are system-level, not summary/document-level; English-only; 512-token limit. — [DiscoScore](https://arxiv.org/html/2201.11176v4)

### Inferences
Method-by-error-type matrix (my synthesis; reliability column reflects cited evidence where it exists, otherwise "unvalidated"):

| Error type | Local method [LOCAL] | Evidence/expected reliability | Needs LLM? |
|---|---|---|---|
| (a) Forward/dangling reference to ordinal or named section | Regex + ordinal ledger (Q2 #1) | Unvalidated; should be high recall for fixed phrases, cannot judge semantic target | No for detection; LLM only to judge "is target semantically right" |
| (a) Deictic "this episode/video" with no antecedent | Header-metadata check + prior-mention window | Unvalidated; cheap | No |
| (e) Unintroduced entity | NER/NP first-mention tracker + glossary (Q2 #2), entity grid features | CoheSentia says this is the most common cohesion error and annotators agree on it (kappa 0.87), but no local detector P/R found | No (LLM improves precision) |
| (e) Pronoun without antecedent / ambiguous | Candidate-window heuristic (Q2 #3) | Unvalidated; LLM mention resolution is itself only 51-82% (IdentifyMe) and pronouns are harder | Optional |
| (b) Circular statement, near-duplicate premise/conclusion | Embedding + lexical overlap on because-clauses (Q2 #5) | Unvalidated; no cited circularity detector; fallacy classifiers are weak (Jin et al.) | Yes for long-range/semantic circularity |
| (c) Numeric/date/rank/name attribute conflict | Attribute ledger + normalizer (Q3) | Numeric/negation are the easiest contradiction classes for GPT-4 (87.7%/85.1% evidence hit) | No |
| (c) Narrative contradiction (opinion, emotion, causal) | NLI candidate pairs (mDeBERTa/ViNLI-tuned) | Hardest class for GPT-4 (50-61%); local NLI likely weaker; temporal change gives false positives | Yes (and still weak) |
| (d) Mixed/mismatched metaphor | Domain-lexicon flag (weak) | No literature; metaphor ID models English-only and artifact-prone | Yes, or human |
| Whole-script A/B quality drift | DiscoScore-style, topic segmentation, entity-grid scores, perplexity-like encoder scores | System-level only, English, reference-based | G-Eval/UniEval class need LLM/large model |

- **What none of these can detect:** whether an explanation is *actually* logically valid; whether a joke or metaphor lands; spoken-rhythm problems; whether a payoff truly answers the hook (the repo's review item 4); causal-chain gaps that never repeat vocabulary; contradictions that depend on world knowledge.
- Spoken narration reduces the usefulness of text-trained coherence models: all cited coherence models were trained on news/summaries/essays; I found no evidence on spoken-style scripts.
- Recommended pipeline given the repo's rule that agents do not review scripts (owner decision 2026-11-07): run local flaggers only as a **checklist printer** (like `check_script.py`), output suspect sentence indices with the matched rule, and leave judgment to the author/owner. A fully automatic pass/fail gate from these tools would be unsupported by the evidence.

### Gaps
- No source gives precision/recall for any of the proposed local flaggers; the design above needs its own small labelled validation set.
- No evidence on how coherence tools behave on spoken-style, listener-oriented Vietnamese scripts.
- Time-sensitivity: much of the 2025-2026 literature (ConStory, PrefixNLI, UniRST, CRAC 2026) is new; results may be revised.

---

## Source-quality notes
- Several ACL Anthology PDFs (SNaC, CoheSentia PDF, TEXT-CAKE, PhoNLP, NAACL-2025 unified coherence model) could not be parsed by the fetch tool; for those I used the Anthology abstract page, an arXiv HTML copy, or only titles. Nothing from those unreadable bodies is cited as a finding.
- One discrepancy flagged by the source itself: the ConStory paper's text and table give different human-recall figures (17.1% vs 13.9%).
- The ConStory, UniRST, and PrefixNLI items are recent (2025-2026) and may not be peer-reviewed in the same way as the 2021-2023 ACL papers.
- Vendor/blog pages (G-Eval explainers) were not used as evidence.
