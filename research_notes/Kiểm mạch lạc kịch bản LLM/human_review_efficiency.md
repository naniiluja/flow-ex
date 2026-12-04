# Human review efficiency for long machine-generated text (single approver, ~4,000-word VI narration script, also listens to audio)

Scope note: numbers marked "(computed)" in Inferences are my own arithmetic (binomial / hypergeometric), not from a source. The script is assumed to be about 300 sentences (4,000 words at about 13 words per sentence); this is an assumption, not a measured value.

## 1. Evidence-based review strategies: risk-based flagging, confidence highlighting, sampling, checklists, two-pass, reading vs listening, post-editing practice

### Takeaway
Automatic highlighting does make humans fix more planted errors, but it can also (a) make reviewers rely on the highlights and miss unhighlighted errors, and (b) add effort when the highlights are false positives; granularity and precision of the flags matter more than their mere presence. Reading aloud beats silent reading for proofreading local errors, but the evidence is for surface/grammar errors, not for invented facts or logic gaps. Random sampling cannot find rare errors; it can only bound the rate.

### Cited Findings

**Highlighting and flagging (MT post-editing is the closest mature literature)**
- QE4PE (42 professional post-editors, EN-IT and EN-NL): 13 critical errors were planted by hand (negations, polarity flips). Highlighted modalities led to 16-20% more critical errors being edited than no highlight. The unsupervised highlighter flagged all planted critical errors in both directions. Translators judged highlights "moderately accurate but generally not useful", some found them distracting; effects on speed depended on language and domain (on biomedical text about two thirds of editors were up to twice as slow with highlights; on social-media text about two thirds were up to 3x faster). Better highlight accuracy alone did not make them more useful. — [QE4PE, arXiv 2503.03044 (TACL)](https://arxiv.org/html/2503.03044)
- Smaller 2026 study (8 professional EN-NL translators, 8 texts of ~200 words, 2 planted critical errors per text): fix rates were 62.5% with no highlights versus 84-91% with highlight conditions. Time and final quality did not differ significantly. 5 of 8 translators felt highlights made no difference to their error detection, despite the gap in measured fix rates. Only 2 of 8 said they worked faster; 3 said slower because they had to dismiss wrong highlights. The paper is internally inconsistent on the 90.6% vs "3 of 128 missed" figure, and it does not report whether highlights caused misses in unhighlighted spans. Also: the automatic detectors themselves missed 5-6 of 16 planted critical errors (xCOMET flagged 11/16, xTower 10/16). — [Smarter edits? arXiv 2605.21135](https://arxiv.org/html/2605.21135)
- Older MT study (AMTA 2012, rule-based MT, Portuguese-English): without highlights translators correctly identified 90-95.6% of errors; with highlights 95.2-100%. Authors note translators missing errors in non-highlighted sentences may have "got used to having errors highlighted" (hypothesis, not tested). In 68% of cases highlights were rated "very useful". — [Valotkaite & Asadullah, AMTA 2012](https://aclanthology.org/www.mt-archive.info/10/AMTA-2012-Valotkaite.pdf)
- LLM-output factuality highlighting (148 participants, biography tasks, journalist role): highlighting low-factuality content ("transparent") had the LOWEST appropriate-compliance score (0.66) versus baseline 0.78, attention-highlighting 0.78, opaque (removing low-factuality content) 0.86, ambiguity (hedging low-factuality content) 0.90. Transparent highlighting raised over-compliance (accepting incorrect statements) versus the ambiguity condition. Factuality labels were assumed accurate. — [Hide or Highlight, arXiv 2508.07095](https://arxiv.org/html/2508.07095)
- Uncertainty-granularity study (N=192, medical QA, LLM answers): token-level uncertainty increased agreement with the AI (0.730 vs 0.674 baseline); relation-level cues cut link-clicking from 0.557 to 0.318 and web searches, with no accuracy gain; accuracy did not differ significantly across conditions (0.617-0.657). Verification dropped when the AI was correct. Authors: choose granularity to match the behavior you want to change. (The paper compares token / relation / output levels, not sentence vs response level.) — [Not All Uncertainty Is Equal, arXiv 2605.28571](https://arxiv.org/html/2605.28571)
- U-Lens (long-form LLM response; 18 participants, within-subjects, vs a sentence-level confidence-cue baseline, 5-check verification budget): task time 22.3 vs 28.8 min; false-positive checks per participant 0.13 vs 1.75; inspection precision 92.4% vs 50.2%; correctness-judgment accuracy 72.5% vs 62.5% (NOT significant); mental demand 3.94 vs 5.56 (NASA-TLX). Participants worried that focused targets "leave unmarked content unchecked". Same paper notes errors in long-form generation are spread across many atomic facts, so response-level scores are not enough. — [U-Lens, arXiv 2607.10604](https://arxiv.org/html/2607.10604)
- Explanation-assisted fact-checking (NAACL 2024): on hard claims, human accuracy was 59-61% unaided, 73% with retrieved passages, 74% with LLM explanations (explanations were faster: 1.01 vs 2.53 min per claim). When the LLM explanation was wrong, human accuracy fell to 35% (below the 49% baseline and 54% with retrieval); contrastive explanations raised it to 56%. — [Si et al., NAACL 2024](https://aclanthology.org/2024.naacl-long.81.pdf)
- A 2025 HCI-for-work paper tested UX interventions (colored highlights/symbols reflecting coherence, etc.) for reading LLM outputs; I could only read the listing, not the results. — [Hallucination-Hunting Season](https://dl.acm.org/doi/10.1145/3805029.3818292)

**Sampling / acceptance**
- ASTM E2334 and standard acceptance-sampling references define the zero-failure upper confidence bound ("rule of three": if 0 defects in n independent items, the ~95% upper bound on the defect rate is about 3/n). — [ASTM E2334](https://store.astm.org/e2334-08.html); [Rule of three explainer](https://insightful-data-lab.com/2025/04/12/rule-of-three/)
- Docket's audit-sampling guide states acceptance sampling answers "is the evidence strong enough to accept under a pre-agreed rule", and it "does not prove the batch's exact error rate". — [Docket](https://docket.capital/articles/target-audit-sampling-worksheet)

**Fatigue / pacing (code-review data; the only large field dataset I found)**
- SmartBear/Cisco (2,500 reviews, ~3.2M LOC, ~50 developers): reviewers "wear out" after about 60 minutes; defect density falls as review size and speed rise (faster than ~450 LOC/hour was below-average in 87% of cases); recommended 100-300 LOC and 30-60 minutes per sitting, never over 90 minutes. "Author preparation" (the author annotating the change before review) was associated with far fewer defects found, which the authors attribute to forced self-review (their presumption, not tested separately). This is code, 2006-era; use as an analogy only. — [Cisco case study chapter](https://static1.smartbear.co/support/media/resources/cc/book/code-review-cisco-case-study.pdf)

**Reading aloud / listening**
- Cushing & Bodner (2022, JARMAC): proofreading aloud improved detection of both contextual and non-contextual errors relative to silent reading; a disfluent font ("Sans Forgetica") did not help. Participants rated silent and aloud as equally effective, i.e. they could not tell which worked better. Passages had 1-5 errors; I could not retrieve exact percentages or N. — [APA PsycNet](https://psycnet.apa.org/doi/10.1037/mac0000011); [Learning Scientists summary](https://www.learningscientists.org/blog/2022/10/20-1)
- Eckstein et al. (2025, TESL-EJ, 60 ESL students): reading aloud reduced surface errors by about 3 per paragraph versus about 7 for teacher feedback; both reduced mechanics errors; teacher feedback was significantly better for nouns, punctuation, sentence structure, agreement, word form and word choice. Effect sizes small; one short task. — [TESL-EJ](https://tesl-ej.org/wordpress/issues/volume28/ej112/ej112a5)
- Screen vs paper proofreading: a Cambridge Assessment review of 12 articles (26 experiments) exists, and a 2019 ergonomic study recommends a break after 15 minutes of on-screen proofreading. — [Cambridge Assessment review](https://www.cambridgeassessment.org.uk/Images/666540-what-impacts-success-in-proofreading-a-literature-review-of-proofreading-on-screen-vs-on-paper.-.pdf); [Applied Ergonomics 2019](https://www.sciencedirect.com/science/article/abs/pii/S0003687019300298)

**Atomic-claim splitting as the unit of review**
- FActScore splits long-form text into atomic facts because outputs mix supported and unsupported pieces; its automated estimator reaches under 2% error versus humans. SAFE (LLM + search) agrees with 72.0% of crowdsourced human annotations on 16,011 facts, and in disagreement cases was reported to be right more often than the humans. — [FActScore](https://arxiv.org/html/2305.14251); [Long-form factuality / SAFE](https://arxiv.org/html/2403.18802v3)

### Inferences
- Flagging helps most when it is precise (U-Lens: 92% vs 50% inspection precision) and when the approver is told that unflagged text was still covered by some other check. Without that, "unmarked = safe" bias (raised by U-Lens participants and hypothesized in the AMTA study) is the main risk of a risk-based design. A design that always includes a random audit of unflagged sentences addresses this.
- Hallucination highlighting alone is not a safe lever: the 148-person study found the plain "highlight the dubious part" interface did worse on appropriate compliance than baseline. Pairing each flag with a concrete reason and a specific evidence row (FACTS) is the version supported by the explanation-assisted fact-checking results, with the caveat that a wrong explanation drags accuracy down (35%).
- Sampling arithmetic (computed): to claim "residual rate at or below p" with 95% confidence after finding zero defects in an independent random sample, n = 299 (p=1%), 149 (2%), 99 (3%), 59 (5%), 29 (10%) sentences (90% confidence: 230, 114, 76, 45, 22). For a ~300-sentence script, a 1% bound means reading essentially everything. Hypergeometric, N=300 with 6 truly bad sentences: reading 60 random sentences misses all six with probability 0.26; 100 sentences, 0.086; 150, 0.015. With 3 bad sentences: 60 sentences, 0.51; 100, 0.30. Conclusion: random sampling is a poor way to find a handful of bad sentences in a short document; it is useful only to audit the detector's miss rate (sample from the UNFLAGGED set).
- Fatigue guidance transfers loosely: split the approver's reading into sittings of about 30-60 minutes (Cisco) or less for screen proofreading (15-minute break suggestion), and put the highest-risk sections first. The ~17-minute audio fits one sitting; reading 4,000 words silently is about 15-20 minutes at normal speed, but careful claim-by-claim checking takes much longer.
- Reading aloud (production effect) helps the person doing the reading; listening to TTS is a different process and I found no controlled study of TTS-listening proofreading (see Gaps). Practical combination: listening catches prosodic/awkward-phrasing and "does this sound like nonsense" problems, while the claim ledger covers factual invention, which neither listening nor reading reliably catches.

### Gaps
- No controlled study found that measures error-detection recall for listening to TTS audio versus reading the same text (the "listen-test" claims in blog posts such as readloudly.com and queststudio.io are marketing, not evidence, and are not cited).
- No Vietnamese-specific human-proofreading recall data found.
- Exact percentages and sample size for Cushing & Bodner (2022) could not be retrieved (paywalled).
- No evidence found on the effect of an AQL/ISO 2859 plan applied to sentence-level text errors; ISO 2859 itself was not fetched. The sampling numbers above are generic binomial/hypergeometric math.

## 2. Published error-detection recall of human proofreaders vs length/fatigue, and how automatic highlighting changes it

### Takeaway
Classic proofreading experiments find roughly 80% of non-word typos but only about two thirds of real-word/meaning-level errors, and recall drops with text difficulty; semantic errors (the kind an LLM invents) are the weak spot. Planted-error studies show automatic highlighting raising recall of critical errors from about 60% to 85-90% in small samples.

### Cited Findings
- Panko's review of proofreading experiments: weighted mean 81% of non-word errors caught, 66% of real-word errors caught (Daneman & Stainton 1993: 89% vs 76% when proofreading another person's text; own text: 81% and 59%). On difficult material, non-word detection fell from 84-86% to 47-58% (Riefer 1991). Professional proofreaders averaged about 87% on spelling+grammar errors in the author's own data. The page reports no data on document length, fatigue or multiple proofreaders. Note: sources are 1980s-1990s and typographic errors, outside the preferred 2018-2026 window. — [Panko, Errors in Proofreading](https://panko.com/HumanErr/Proofreading.html)
- Self-proofreading is markedly worse than proofreading someone else's text for word-level errors (59% vs 76% at 20 minutes). — [Panko](https://panko.com/HumanErr/Proofreading.html)
- Planted critical errors: 62.5% fixed without highlights vs 84-91% with (8 translators, small study). — [arXiv 2605.21135](https://arxiv.org/html/2605.21135)
- QE4PE: highlight modalities produced 16-20% more critical errors edited; the best automatic modality highlighted all planted errors, while translators rated the highlights "generally not useful". — [QE4PE](https://arxiv.org/html/2503.03044)
- With wrong LLM explanation, human fact-verification accuracy 35% (below chance on binary claims); with correct explanation 87%; unaided about 49-61% depending on subset. — [NAACL 2024](https://aclanthology.org/2024.naacl-long.81.pdf)
- Fatigue and speed (code review): defect detection falls past about 60 minutes and above about 400-450 LOC/hour. — [Cisco case study](https://static1.smartbear.co/support/media/resources/cc/book/code-review-cisco-case-study.pdf)
- Elevated per-step error compounds across steps. — [Panko](https://panko.com/HumanErr/Proofreading.html)

### Inferences
- Realistic per-error recall for a single careful human reading prose for meaning errors (invented facts, non-sequiturs) is probably in the 50-80% range, not 95%+. This is an extrapolation from the 66% real-word figure and the 59-61% unaided fact-check accuracy; no study measures exactly this task.
- Residual escapes (computed, assuming independent equal per-error recall r): if the draft contains D bad sentences and the reviewer has recall r, expected escapes are D(1-r). For r=0.7: D=3 gives 0.9, D=6 gives 1.8, D=10 gives 3.0. Probability of zero escapes = r^D: for r=0.7, D=6: 0.12; for r=0.9, D=6: 0.53. So the only way to a low residual rate is to reduce D before the human sees the text (generation-time grounding, machine checks) and to stack independent checks.
- Stacking independent checks multiplies miss rates only if errors are independent; a reader and a listener share the same approver's blind spots, so the gain is smaller than the naive (1-r1)(1-r2).

### Gaps
- No study found of proofreading recall as a function of document length for semantic (not typographic) errors; Panko's page has none.
- No recall numbers for narrated-audio review.

## 3. Lightweight artefacts a writer can hand to the approver: claim ledger, risky-sentence list, per-section one-line summaries; evidence that outline-level review catches logic errors

### Takeaway
There is solid support for atomic-claim decomposition with evidence attached (FActScore/SAFE) and for author-prepared annotations reducing reviewer effort/defects (Cisco), but I found no controlled study showing that reviewing a one-page outline catches logic errors in a long generated text. The outline artefact rests on writing-pedagogy practice plus one small experiment on cohesion gaps.

### Cited Findings
- FActScore decomposes long text into atomic facts with a support label per fact; the metric is the percentage supported. — [FActScore](https://arxiv.org/html/2305.14251)
- SAFE splits a response into individual facts, rewrites each to be self-contained, checks each with search, and labels it supported/not; 72.0% agreement with human labels on 16,011 facts. — [SAFE README](https://github.com/google-deepmind/long-form-factuality/blob/main/eval/safe/README.md); [paper](https://arxiv.org/html/2403.18802v3)
- Cisco: author-prepared annotations before review associated with fewer defects found in review, and recommended review of small units. — [Cisco case study](https://static1.smartbear.co/support/media/resources/cc/book/code-review-cisco-case-study.pdf)
- U-Lens users wanted prioritized, layered, adjustable support and a "handoff note"; with the tool handoff-note quality scored 3.59 vs 2.75 (0-5). — [U-Lens](https://arxiv.org/html/2607.10604)
- Reverse outlining: a standard writing-center technique, "take away all the supporting writing and be left with the main points" to test whether paragraphs relate to each other, order is logical, and thesis is reflected. — [UW-Madison Writing Center](https://writing.wisc.edu/handbook/processandstructure/reverseoutlines); [Purdue OWL](https://owl.purdue.edu/owl/general_writing/the_writing_process/reverse_outlining.html); [Oregon State](https://writingcenter.oregonstate.edu/reverse-outlining); [Cornell Knight Institute](https://knight.as.cornell.edu/reverse-outlining)
- Experimental evidence (Lachner & Schurer 2018, J. Writing Research): university students reviewing a fictitious peer's draft with cohesion gaps noticed more gaps when given a SPECIFIC concept map than a specific outline; general (vague) representations performed worst; specific concept maps reduced perceived cognitive load; representations did not improve the quality of the final revision. Findings concern cohesion gaps, not global logic. — [Pinakes/WAC](http://pinakes.wacclearinghouse.org/article/137478)
- Fact-checking organizations decompose work into: deciding what to check (claim prioritization / "checkworthy" selection), evidence retrieval, and verification; Full Fact's tools surface candidate claims from large volumes of text. — [Full Fact AI blog](https://fullfact.ai/blog/how-does-automated-fact-checking-work); [Observations on fact-checking work, arXiv 2305.02224](https://arxiv.org/html/2305.02224v4)

### Inferences
- The three proposed artefacts map to evidence like this: (1) claim ledger = FActScore/SAFE atomic claims with evidence pointer, strongest support; (2) risky-sentence list = detector-driven flagging, supported if precise, with the unmarked-text-is-safe risk; (3) per-section summaries = reverse-outline practice, weakest empirical support, but it is cheap and it targets a different error class (sequence, forward references, repeated or contradictory beats) that ledger-style checks do not see.
- A specific outline (each line names the concrete claim and its link to the previous section) is better than a vague one, per Lachner & Schurer: "section 3: costs rose" is a vague line; "section 3: the 1890 rail strike raises ticket prices, because section 2 said coal doubled" is a specific one that lets a gap show.
- Because the writer is the same LLM that made the text, a writer-supplied summary can paraphrase what the draft was meant to say rather than what it says; generating the outline by a separate pass from the final text (not from the plan) is the "reverse" part and is what makes mismatches visible. This is a design inference, not a cited result.
- Author-prepared annotations in Cisco were presumed to help by forcing self-review. Analogy for the script: making the generator produce the ledger forces a mechanical pass that can itself fail, so an automatic check that every ledger row actually exists in FACTS is worth more than the ledger alone.

### Gaps
- No controlled study found on one-page-outline review detecting logic errors (non-sequiturs, forward references, contradictions) in long machine text.
- No study of "per-sentence evidence ledger with unsupported rows colored" as a review UI; the closest are U-Lens and the highlight studies above.

## 4. Related practice: subtitle/translation QA, broadcast scripts, newsroom fact-checking, reverse outline

### Takeaway
Mature practices share the same shape: decompose into units, prioritize by risk, tier the review (machine first, human on the flagged residue), and keep the human's task narrow (verify one claim against one source). I found good citations for MT post-editing and fact-checking organizations, and little for broadcast-script or subtitle QA specifically.

### Cited Findings
- MT post-editing research uses planted critical errors to measure reviewer thoroughness (QE4PE inserted 13 by negation and polarity inversion; another 2026 study 2 per text). — [QE4PE](https://arxiv.org/html/2503.03044); [arXiv 2605.21135](https://arxiv.org/html/2605.21135)
- In QE4PE, final quality ratings showed large gains from post-editing regardless of highlight modality, and editor speed did not trade off against quality. — [QE4PE](https://arxiv.org/html/2503.03044)
- Professional NMT post-editing study (MQM annotation) examines error recognition by post-editors; the page was not retrievable (403) so no numbers are cited. — [MDPI Informatics 2019](https://www.mdpi.com/2227-9709/6/3/41)
- Full Fact: workflow is (1) choose what to check each day, (2) evidence retrieval, (3) verification, with claim detection that reads and listens across media; Full Fact AI says it was used by 25 Arabic-speaking fact-checking organizations in monitoring. — [Full Fact AI](https://fullfact.ai/blog/how-does-automated-fact-checking-work); [Full Fact AI product](https://fullfact.ai/product); [fullfact.org/ai](https://fullfact.org/ai)
- Newsroom observation study: claims are selected and prioritized at the start of each day by a human decision. — [arXiv 2305.02224](https://arxiv.org/html/2305.02224v4)
- Reverse outlining is taught by many university writing centers (links under section 3).

### Inferences
- Borrowable for a one-person channel: (a) plant 3-5 known-bad sentences ("canaries") in the draft before the approver reads, and use how many are caught as a live recall estimate for that sitting (QE4PE-style; my adaptation, not published for this use); (b) a stop rule when canary recall is low; (c) put claims into a "check today" list ordered by risk like a newsroom desk.
- MQM-style severity weighting (minor/major/critical) is natural for a script: invented fact or non-sequitur = critical, awkward phrase = minor. I did not retrieve an MQM primary source in this pass.

### Gaps
- No retrievable primary sources for subtitle QA, broadcast-script desk review, or newsroom checklists (Poynter/IFCN/BBC style); none cited.
- MQM framework paper and TER/HTER time-per-segment data were not fetched.

## 5. Honest statement: realistic residual error rate with a probabilistic generator and a sane acceptance process

### Takeaway
No published figure gives a residual error rate for "LLM text + one human approver". What the evidence supports is: single-pass human recall on meaning-level errors is mediocre (about 60-75%), automated flags raise it, wrong machine advice lowers it, and there is no way to certify near-zero by sampling a ~300-sentence document. The sane goal is to cut the number of bad sentences before review and make the remaining ones detectable by construction, then accept a stated, non-zero risk.

### Cited Findings
- Human recall: real-word errors 66%, difficult text 47-58% for non-words, planted critical errors 62.5% unaided. — [Panko](https://panko.com/HumanErr/Proofreading.html); [arXiv 2605.21135](https://arxiv.org/html/2605.21135)
- Machine flags are imperfect: xCOMET and xTower missed 5-6 of 16 planted critical errors; SAFE agrees with human labels on 72% of facts. — [arXiv 2605.21135](https://arxiv.org/html/2605.21135); [SAFE paper](https://arxiv.org/html/2403.18802v3)
- Wrong AI explanation cuts human verification accuracy to 35%. — [NAACL 2024](https://aclanthology.org/2024.naacl-long.81.pdf)
- Users with token-level uncertainty cues accepted more AI answers; confidence signals can raise reliance. — [arXiv 2605.28571](https://arxiv.org/html/2605.28571)
- Acceptance sampling gives a decision rule under a stated confidence, not a proof of the exact error rate. — [Docket](https://docket.capital/articles/target-audit-sampling-worksheet)
- Fatigue limits (about 60 minutes) and size limits (100-300 units) from the code-review field data. — [Cisco case study](https://static1.smartbear.co/support/media/resources/cc/book/code-review-cisco-case-study.pdf)

### Inferences
- A proposed acceptance process (my synthesis, built on the cited pieces; not a published protocol):
  1. Machine pass, before the human: split into atomic claims; each claim must map to a FACTS row or be labeled "no source / narrative bridge"; flag new named entities not in FACTS, numbers not in FACTS, forward references ("as we will see" with no later payoff), and sentences whose neighbors lack a connective. Machine checks are cheap; their misses are the dominant risk, so also run a second, differently-prompted check.
  2. Hard gate: zero unsupported claims reach the approver unflagged. Unsupported ones are removed or rewritten by the writer, not left for the approver to decide.
  3. Human pass 1 (about 10 minutes): read the one-page reverse outline and the "risky sentences" list; check logic order, forward references, new entities. Include 3-5 planted canaries; if fewer than all are caught, extend review.
  4. Human pass 2 (about 20-30 minutes, separate sitting): read the full script with flagged sentences colored, and listen to the audio at least at the flagged sections; a "nonsense" sentence often sounds wrong when spoken, but treat this as a plausible aid, not measured recall.
  5. Audit the detector: random sample of about 30-60 UNFLAGGED sentences read carefully. Finding any unsupported sentence there means the detector missed some, so re-run the machine pass. Computed: 30 clean unflagged sentences bound the miss rate among unflagged sentences to at most 10% at 95% confidence; 60 clean to at most 5%; this bounds the detector, not the final script.
  6. Accept with an explicit, small non-zero risk; keep a cheap correction path after publication (pinned correction, edit, replace the video) as the real backstop.
- Realistic expectations (judgment, not a measurement): even with all of the above, expect on the order of a few percent of meaning-level problems to survive human review at worst, and fewer when the machine pass is strong and the generator was grounded on FACTS in the first place. With the recall arithmetic above, a draft with 6 bad sentences and a 70% single-reader recall leaves about 1.8 on average; a draft with 1-2 bad sentences leaves well under one. The leverage is in reducing D (generation-time grounding, constrained facts, shorter novel-claim surface), not in reading harder.
- Do not present sampling as certification: bounding the rate to 1% would need about 300 clean samples, i.e. the whole script.

### Gaps
- No empirical residual-error figure for any LLM-text-plus-single-reviewer pipeline was found.
- Independence assumptions in the computed numbers (equal, independent per-error recall) are idealizations; real recall varies by error type and by reviewer state.
- No evidence on Vietnamese-language specific review behavior.
