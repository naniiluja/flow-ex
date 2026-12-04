# Popular scriptwriting / long-form writing skills and pipelines: how they prevent incoherent or invented content

Snapshot date: 2026-11-28. Star counts were read from each GitHub repo page on that date by WebFetch (a small model summarising the page). Most repo pages did NOT show a last-commit date, so "last update" is mostly unknown (noted per item). Coverage limits: I did not read the SKILL.md bodies of most repos (only README-level pages), so statements about "script vs LLM" are flagged where inferred.

## 1. Which repos/skills are most popular for screenwriting/video scripts, storytelling, fact-grounded explainers, anti-slop, and translation/adaptation?

### Takeaway
Popularity is concentrated in ANTI-SLOP style skills (humanizer 74.4k stars, stop-slop 19.3k), not in screenwriting. Screenwriting/video-script skills are small (jtydhr88/screenwriting-skills 2.2k is the biggest found; the YouTube/video-script ones had no visible star counts). The most substantive consistency tooling sits in a few small fiction repos (story-skills 460, Trama ~0, novel-suite 5) plus one mid-size one (inkos ~11.5k). Fact-grounding for explainers is covered by research/papers (STORM 32.0k) and practitioner blogs, not by popular writing skills.

### Cited Findings

Anti-slop / humanizer
- blader/humanizer: 74.4k stars, 5.9k forks, MIT, 130 commits, no commit date shown on page; runs as `/humanizer` in Claude Code/Codex etc. — [GitHub](https://github.com/blader/humanizer)
- An earlier review called it a "50K-Star" skill (Sept 21, 2026), so the star count grew quickly or the review rounded; treat the exact figure as volatile — [andrew.ooo review](https://andrew.ooo/posts/humanizer-claude-code-skill-remove-ai-writing-patterns-review); current page figure from [GitHub](https://github.com/blader/humanizer)
- hardikpandya/stop-slop: 19.3k stars, 1.4k forks, MIT, 12 commits, files `SKILL.md`, `README.md`, `CHANGELOG.md`, `references/{phrases,structures,examples}.md` — [GitHub](https://github.com/hardikpandya/stop-slop). Conflicting numbers exist in third-party mirrors (19,073 stars at [hysenlabs](https://hysenlabs.com/projects/hardikpandya-stop-slop) vs "9.8k" at [SkillsLLM](https://skillsllm.com/skill/stop-slop), likely an older snapshot); the repo page figure is used.
- Aboudjem/humanizer-skill: 333 stars, 45 forks, MIT, 77 commits, last update date not shown — [GitHub](https://github.com/Aboudjem/humanizer-skill)
- Other derivatives found but not read: kimhons/humanize (skill + scorer + agent + hook + always-on rule, 38 patterns) — [GitHub](https://github.com/kimhons/humanize)

Screenwriting / video script
- jtydhr88/screenwriting-skills: 2.2k stars, 234 forks, MIT (quoted source material excluded), 27 skills, 31 commits, last commit date not shown — [GitHub](https://github.com/jtydhr88/screenwriting-skills)
- e06084/claude-screenwriting: 10 stars, MIT, 9 commits, Obsidian-vault based — [GitHub](https://github.com/e06084/claude-screenwriting)
- Deupaxx/EveryDay-Writer `script-writing` skill (screenplay, YouTube/video essay, short-form modes); star count not captured — [SKILL.md](https://github.com/Deupaxx/EveryDay-Writer/blob/main/skills/script-writing/SKILL.md)
- Found in search but NOT read (stars/mechanisms unknown): xnomad-dev `video-script-writer` ([fetch returned 503](https://github.com/xnomad-dev/claude-skills/blob/main/video-script-writer/SKILL.md)), inbharatai `video-script` ([link](https://github.com/inbharatai/claude-skills/blob/main/skills/video-script/SKILL.md)), mohitagw15856 `youtube-script` ([link](https://github.com/mohitagw15856/pm-claude-skills/blob/main/plugins/pm-creator/skills/youtube-script/SKILL.md)), salomonMuriel `scriptwriting` ([link](https://github.com/salomonMuriel/media-production-skills/blob/main/skills/scriptwriting/SKILL.md))
- Anthropic's own writing-adjacent skill: `doc-coauthoring` in anthropics/skills (3 stages: context gathering, section-by-section refinement, reader testing) — [SKILL.md](https://github.com/anthropics/skills/blob/main/skills/doc-coauthoring/SKILL.md); stars not captured.

Fiction pipelines with consistency tooling
- Narcooo/inkos: about 11.5k stars, 2.1k forks, AGPL-3.0, 1,648 commits — [GitHub](https://github.com/Narcooo/inkos)
- danjdewhurst/story-skills: 460 stars, 73 forks, MIT, 24 skills, 1,235 commits; README discloses it promotes a paid web app (Plothold) by the same maintainer — [GitHub](https://github.com/danjdewhurst/story-skills)
- ChrisPiz/Trama: 0 stars at snapshot, MIT, 27 commits — [GitHub](https://github.com/ChrisPiz/Trama)
- alonegg/novel-suite: 5 stars, MIT, v0.1.0, 1 commit — [GitHub](https://github.com/alonegg/novel-suite)
- Also listed in search but not read: penta2himajin/noveletary (constraint-maintained narrative KB + MCP server for consistency checking) [GitHub](https://github.com/penta2himajin/noveletary); zenstory-ai/oh-story-claudecode (web-novel pack with foreshadowing tracking, anti-AI) [GitHub](https://github.com/zenstory-ai/oh-story-claudecode); ThomasHoussin/Claude-Book [GitHub](https://github.com/ThomasHoussin/Claude-Book)

Research systems
- stanford-oval/storm: 32.0k stars, 3.0k forks, MIT, 238 commits; latest dated news item 2025/01 (v1.1.0) — [GitHub](https://github.com/stanford-oval/storm)
- google-deepmind/dramatron: about 1.1-1.2k stars, Apache 2.0 code (other materials CC-BY 4.0), 91 commits; Colab is "unplugged" (you supply the LLM `sample` function) — [GitHub](https://github.com/google-deepmind/dramatron)
- Re3 code: yangkevin2/emnlp22-re3-story-generation (stars not captured) — [GitHub](https://github.com/yangkevin2/emnlp22-re3-story-generation)

Translation/adaptation of foreign transcripts
- Found only subtitle/dubbing tools, none with significant visible star counts and none read in depth. Candidates: starinzlob/translate-video-subtitles ("terminology-aware... measurable QA") [GitHub](https://github.com/starinzlob/translate-video-subtitles); omerfarukdemiral/video-subtitles ("Scripts do the mechanical work. The model does the two things a script cannot: translate well and look at the result") [GitHub](https://github.com/omerfarukdemiral/video-subtitles); nkovalcin/video-script-translator (translate and reformat YouTube transcripts into scripts) [GitHub](https://github.com/nkovalcin/video-script-translator).

### Inferences
- The ecosystem has strong demand for "remove AI tells" and little for "keep a script logically grounded". Whatever flow-ex builds for coherence will mostly be original, composed from the fiction-tooling repos and research papers below.
- No popular skill I found targets video scripts adapted from a foreign transcript with source-fidelity checks.

### Gaps
- Last-commit dates were not visible for nearly every repo (the fetch tool summarises the page and GitHub shows dates only in hover text); not resolved.
- I did not run `gh api` to get exact stars/pushed_at (WebFetch only). If exact numbers matter, run `gh api repos/<owner>/<repo> --jq '.stargazers_count,.pushed_at'`.
- No data on star counts for the YouTube/video-script skills.
- No source found for popular "video script GPTs" (GPT Store) or Cursor/Windsurf rule sets for scripts; not searched beyond Claude-skill repos.

## 2. Workflows and checks of the top ones: script or LLM pass?

### Takeaway
Anti-slop skills (humanizer, stop-slop) are phrase/pattern lists plus LLM self-review; they do not check logic or facts. Screenwriting skills are Markdown checklists with a "story bible" file and advisory (non-blocking) gates. The only repos with DETERMINISTIC consistency checks are story-skills (a compiler-style CLI), inkos (Zod-validated state), novel-suite (4 statistical Python checks + CJK 2-gram foreshadowing matcher), and Aboudjem/humanizer-skill (arithmetic score and number-preservation check).

### Cited Findings

humanizer (blader)
- Workflow per README: mark tells by strength, draft a rewrite, then check the draft against the patterns and original claims before final output. The fetch tool could not confirm whether any script exists (a `scripts` folder is listed); the check reads as LLM self-review (inferred) — [GitHub](https://github.com/blader/humanizer)
- Pattern 17 "Borrowed authority": "Name a real source and what it said, or remove the claim or list." Pattern 14 "Vague connection": "Name the relationship if you know it." — [GitHub](https://github.com/blader/humanizer)
- Where text is generic it "adds a specific detail it knows to be true"; no verification step described for that detail, which is itself an invention risk — [GitHub](https://github.com/blader/humanizer)
- It states it does not try to evade AI detectors and detectors still flag most output — [GitHub](https://github.com/blader/humanizer)

stop-slop
- Rules: banned phrases (throat-clearing openers, vague declaratives), structural clichés (false agency), rhythm. Scoring: rate 1-10 on Directness, Rhythm, Trust, Authenticity, Density; total /50; "Below 35/50: revise." No script; it is LLM self-scoring (inferred from wording) — [GitHub](https://github.com/hardikpandya/stop-slop)
- It has no rule about unsupported claims (not mentioned on the page) — [GitHub](https://github.com/hardikpandya/stop-slop)
- Third-party summary of workflow: draft, Quick Checks, phrase/structure tables, before/after, 5-dimension score — [txtmix](https://txtmix.com/posts/tech/stop-slop-remove-ai-tells-from-prose)

Aboudjem/humanizer-skill (the only anti-slop one with deterministic code found)
- CLI score is "plain arithmetic, so the same file always gets the same number": lexical 0.40, burstiness 0.28, diversity 0.18, repetition 0.14 — [GitHub](https://github.com/Aboudjem/humanizer-skill)
- Fact check fails a rewrite that lost a "number, date, version, URL or acronym"; the page says it "compares tokens, not meaning" and "misses two swapped numbers and a changed claim with no number in it." — [GitHub](https://github.com/Aboudjem/humanizer-skill)
- Rewrite rule: "It never adds a fact the source did not have" (enforced only by model compliance; no check for ADDED claims described — inferred) — [GitHub](https://github.com/Aboudjem/humanizer-skill)

jtydhr88/screenwriting-skills
- `sw-workflow` maps premise -> structure -> character -> scenes -> draft -> revision -> submission, each stage naming a skill and deliverables; exit checks described as advisory. Keeps "project state in one file across sessions" (`story-bible.md`). `sw-character-bio` has "a checklist for reconciling bios with an existing draft". No mention of setups/payoffs or dedicated continuity rules; skills are Markdown with checklists, no described scripts — [GitHub](https://github.com/jtydhr88/screenwriting-skills)

EveryDay-Writer `script-writing`
- Order: identify mode, read anti-AI rules + voice profile, scene-structure, draft, run post-generation review, clear pre-draft checklist. Gates: voice profile must have `Completed: Yes` else stop; "Can this be filmed?"; "Does this line help the viewer understand why they clicked…"; "If two consecutive scenes convey roughly the same emotional information, one of them goes."; "Fix every failure before presenting the output." Nothing on fact-grounding, claims or continuity — [SKILL.md](https://github.com/Deupaxx/EveryDay-Writer/blob/main/skills/script-writing/SKILL.md)

Anthropic doc-coauthoring
- Reader Testing stage: "Test the document with a fresh Claude (no context bleed) to verify it works for readers." Near completion: re-read the entire doc and check "Flow and consistency across sections", "Redundancy or contradictions", "Anything that feels like 'slop' or generic filler". Sub-agent used for "ambiguity, false assumptions, contradictions" — [SKILL.md (raw via fetch)](https://github.com/anthropics/skills/blob/main/skills/doc-coauthoring/SKILL.md) (URL as published at [anthropics/skills](https://github.com/anthropics/skills/blob/main/skills/doc-coauthoring/SKILL.md)). This is an LLM second pass, which flow-ex's rule bans.

story-skills (deterministic)
- README core claim: "Language models are weak at long-range consistency, and prompting does not fix that. Story Skills makes it deterministic." Checker `story continuity` is a deterministic CLI that "reports contradictions the way a compiler reports type errors"; CI asserts its output — [GitHub](https://github.com/danjdewhurst/story-skills)
- It flags: a dead character appearing later (allowed via a chapter's `mentions` field); a payoff before its setup; a question resolved before it is introduced; state referencing a missing chapter; POV character missing from cast (warning); a promise with no payoff several chapters later (warning); object status conflicting with an artifact file (warning). Findings in `continuity/exemptions.md` are reported as dismissed — [GitHub](https://github.com/danjdewhurst/story-skills)
- State files: `story.md` (bible), `style-sheet.md` (voice, spellings, watch words), `characters/_index.md`, `plot/timeline.md`, `glossary/`, `continuity/state.md`, `continuity/promises/`, `continuity/questions/`, `continuity/clues/`, `chapters/_index.md`, `progress.md` — [GitHub](https://github.com/danjdewhurst/story-skills)

inkos
- Authoritative state is `story/state/*.json` validated with Zod (e.g. hook `status` limited to open/progressing/deferred/resolved; `lastAdvancedChapter` must be an integer); human-readable `.md` files (`current_state.md`, `pending_hooks.md`, `chapter_summaries.md`, `character_matrix.md`) are projections, not the source of truth. A "settler" outputs an incremental delta that is applied immutably and checked by `validateRuntimeState` before writing; bad data is rejected — [GitHub](https://github.com/Narcooo/inkos)
- Pipeline plan, compose, write, review, commit; review produces observations not pass/fail; revise is a separate versioned action. Qualitative review is LLM-based; structural checks are code. Example error the auditor targets: a character "remembers" something they never witnessed or uses a weapon lost two chapters earlier — [GitHub](https://github.com/Narcooo/inkos)

novel-suite
- 37-dim audit = 4 statistical dimensions run as Python (paragraph-length CV, stock-phrase density, formulaic-transition density, list-like structure) + 33 LLM-evaluated (OOC, timeline errors, setting conflicts, "ledger-style" recap). Foreshadowing check uses CJK 2-gram keyword echo matching with a hard floor of one reveal per plant. Eight memory banks incl. `continuity-facts`, `entity-state`, `decision-log`. Outline gate: "A chapter outline must be confirmed by the user before any prose is written" — [GitHub](https://github.com/alonegg/novel-suite)

Trama
- Attribute audit for age, eyes, hair, height, profession, relationships, attributed to the correct character (flashbacks excluded); timeline cross-check; rule "Verbatim citations only — chapter, line, exact text."; safeguards "If Claude can't find something, it tells you (no inventing)" and "Never inflates certainty." Admits it does not resolve unclear pronouns and has false positives on temporal markers. Script/LLM split not documented on the README page (generates TSV files for entities, timeline, threads) — [GitHub](https://github.com/ChrisPiz/Trama)

### Inferences
- A "check" that is only a rubric inside a SKILL.md (stop-slop, humanizer, screenwriting-skills) is an LLM self-grade and shares the writer's blind spots; this matches the flow-ex complaint that checks "passed" while the script was still incoherent.
- story-skills and inkos show the winning pattern: persist structured state as data, then run code over it. Their checks are purely structural (order of setup/payoff, dead-character reappearance, schema validity), so they catch "established before use" errors but not "this joke does not fit".

### Gaps
- I did not open `SKILL.md` or script sources of Trama, inkos or story-skills, so exact check logic beyond the README summary is unverified.
- Whether blader/humanizer's `scripts/` folder holds anything is unknown.

## 3. Mechanisms for (a) unestablished references, (b) circular/tautological lines, (c) invented details, (d) jokes/similes that do not fit

### Takeaway
(a) is well covered by deterministic tooling (setup-before-payoff checks, entity registries, glossary). (c) is covered by research practice (claim table, source tiers, sourcesheet) and by the "verbatim citation only" style, not by popular writing skills. (b) and (d) have essentially NO dedicated mechanism in any popular skill found; the closest are generic "vague declarative", "false agency", "Name the relationship" and "Can this be filmed?"-type rules.

### Cited Findings

(a) Reference to something not yet established
- story-skills checks "A payoff that lands before its setup", "A question resolved before it is introduced", "state that references a missing chapter" — [GitHub](https://github.com/danjdewhurst/story-skills)
- Dramatron's own authors' evidence of the failure: a professional said "From the scene beats, it has no idea of what the previous dialogue contained." and another "There is a bit of confusion in the logic, gaps in logic" — [ar5iv](https://ar5iv.labs.arxiv.org/html/2209.14958)
- Re3 Edit module: extracts per-character facts, forms attribute keys, answers with UnifiedQA, keeps a fact only if at least 2 of 3 outputs agree, flags contradictions with BART-large-MNLI against per-character attribute dictionaries seeded from the plan; BUT detection ROC-AUC was 0.684 (structured), 0.610 and 0.528 for entailment baselines, which the paper calls low, and the ablation says the Edit module "contributes little" to coherence/relevance metrics — [arXiv Re3](https://arxiv.org/html/2210.06774)
- DOC keeps a character inventory whose descriptions are updated with newly inferred facts so later items see current info, yet the authors still report "Long-range factual consistency also remains a problem" and "inconsistent names or genders" — [arXiv DOC](https://arxiv.org/html/2212.10077v3)
- humanizer: reference-vague text rule "Name the relationship if you know it." — [GitHub](https://github.com/blader/humanizer)

(b) Circular / tautological lines
- No rule found in any popular skill. Nearest: EveryDay-Writer's "Two-scene test" (redundant scenes go) and "Does this line help the viewer understand why they clicked…" — [SKILL.md](https://github.com/Deupaxx/EveryDay-Writer/blob/main/skills/script-writing/SKILL.md); stop-slop's Density question "anything cuttable?" — [GitHub](https://github.com/hardikpandya/stop-slop); novel-suite statistical checks on stock-phrase and formulaic-transition density — [GitHub](https://github.com/alonegg/novel-suite). Re3/DOC dedupe passages via repetition filters (word overlap + entailment model in DOC's outliner) — [arXiv DOC](https://arxiv.org/html/2212.10077v3)

(c) Invented details not in source
- Aboudjem rule: "It never adds a fact the source did not have." plus a deterministic check that numbers/dates/versions/URLs/acronyms from the source survive; explicit weakness: misses swapped numbers and claims without numbers — [GitHub](https://github.com/Aboudjem/humanizer-skill)
- humanizer: "Name a real source and what it said, or remove the claim or list." — [GitHub](https://github.com/blader/humanizer)
- Trama: "If Claude can't find something, it tells you (no inventing)." and every finding must cite chapter, line, exact text — [GitHub](https://github.com/ChrisPiz/Trama)
- StickTale fact-check workflow for AI-drafted video scripts: (1) split script into single statements (names, dates, numbers, places, quotes, causes, "first"/"only"); (2) claim table with draft line, claim type, verdict, fix; (3) three source tiers (Tier 1 original record can settle a claim alone; Tier 2 needs two independent sources or a trace to Tier 1; Tier 3 AI answers/Wikipedia/blogs are leads only); (4) verify highest risk first, open every AI-supplied citation; (5) check numbers incl. units, dates and base for percentages; (6) unverifiable claim: cut it, shrink it to what the source supports, or attribute it ("according to the museum"); (7) red flags: "studies show" with no study, unattributed quotes, unqualified superlatives, exact figures for ancient events; "Don't ask the AI to check its own work"; estimate 150 wpm, one claim per 10-15 words, 3-5 min per claim. Example: wrong line "All 150 people aboard drowned" corrected to "About 30 people died" — [StickTale](https://sticktale.com/blog/fact-check-ai-scripts). Note this is a commercial blog, not a peer-reviewed or industry-standard source.
- Kurzgesagt (professional practice): videos start with a deep dive reading books and primary sources; experts are consulted; "The last step is preparing a sourcesheet for each video to prove our claims and make our process transparent." — [kurzgesagt.org](https://kurzgesagt.org/what-we-do). Forbes snippet: after a rough script, experts are consulted and "a lengthy fact-checking and simplification process" follows; for complex topics multiple experts are contacted — [Forbes](https://www.forbes.com/sites/danidiplacido/2024/10/24/kurzgesagt-in-a-nutshell-creator-talks-youtube-tiktok-and-optimistic-nihilism) (snippet from search results only; page itself returned 403). The detailed Medium post ["How research and factchecking work at Kurzgesagt"](https://medium.com/@Kurzgesagt/how-research-and-factchecking-work-at-kurzgesagt-f5b239188255) returned 403, so its detailed steps are NOT captured here.
- STORM: pre-writing stage "discovers different perspectives by surveying existing articles", "simulates a conversation between a Wikipedia writer and a topic expert grounded in Internet sources", builds a hierarchical outline, then writes "using the outline and references... with citations"; the project itself says it "cannot produce publication-ready articles that often require a significant number of edits" — [GitHub](https://github.com/stanford-oval/storm)
- Dramatron's authors state it was only used with human writers and that output may reproduce training data (mitigation: search outputs for matching substrings); the paper does not measure factual accuracy or continuity errors and "relies on the human co-writer to fix errors" (as summarised by the fetch tool) — [GitHub](https://github.com/google-deepmind/dramatron); [ar5iv](https://ar5iv.labs.arxiv.org/html/2209.14958)

(d) Jokes / similes that do not fit
- No mechanism found in any popular skill. Closest: humanizer/stop-slop ban "false agency"/figurative clichés as patterns (list only, no fit test); Dramatron participants judged tropes ("classic tropes that keep the audience interested" vs "so tight and prescriptive") — [ar5iv](https://ar5iv.labs.arxiv.org/html/2209.14958). Human judgement is the gate everywhere.

### Inferences
- "Established before use" and "no invented numbers" are the two checks that scripts can do reliably; "fits", "funny", "circular" are not mechanically checkable beyond proxies (repetition/overlap, n-gram echo, a forbidden-pattern list).
- Re3's results suggest that a model-based contradiction detector is weak even in controlled settings; deterministic registry-vs-text matching (inkos/story-skills style) is more reliable but narrower.
- Source-tier rules (StickTale) and Kurzgesagt's sourcesheet translate directly to a per-sentence `source` field in the script JSON.

### Gaps
- No quotable rule for tautology/circular lines or joke fit from any popular skill; treated as an open problem.
- Kurzgesagt's detailed Medium article was not readable (403); line-by-line source annotation practice is therefore only supported at the sourcesheet level.
- Nothing found from other major educational channels (Vox, Wendover, etc.); the search returned mostly Kurzgesagt and SEO blogs.

## 4. Dramatron, Re3, DOC, story-bible techniques, and professional YouTube/Hollywood fact-checking

### Takeaway
Dramatron gets "coherence" structurally (log line -> characters -> plot beats -> locations -> dialogue, each conditioned on the previous), but its authors concede it does not measure continuity or fact errors and relies on a human editor. Re3 and DOC add retrieval, rerankers and entity inventories and still report factual-consistency failures. Practitioner fact-checking for explainers is claim extraction + tiered sources + a sourcesheet, done by humans.

### Cited Findings

Dramatron (Mirowski, Mathewson, Pittman, Evans; CHI 2023)
- Abstract: LMs lack long-range semantic coherence; Dramatron "applies language models hierarchically" to generate titles, characters, story beats, location descriptions and dialogue by "building structural context via prompt chaining"; study with 15 theatre/film professionals — [arXiv 2209.14958](https://arxiv.org/abs/2209.14958)
- Chain details: "Characters generated are used as prompts to generate a sequence of scene summaries in the plot." "Dramatron generates dialogue satisfying previously generated scene specifications." Dialogue is generated per scene from beats, which is why a writer said it "has no idea of what the previous dialogue contained." — [ar5iv](https://ar5iv.labs.arxiv.org/html/2209.14958)
- "Coherent" in the paper means "forming a unified whole", not common-sense or logical consistency; participants edited heavily, tending to "delete longer location descriptions and parts of dialogue (especially loops)" — [ar5iv](https://ar5iv.labs.arxiv.org/html/2209.14958)
- Playwrights said they "wouldn't use [Dramatron] to write a full play" and found output "formulaic"; more useful for world-building and alternatives — [GitHub](https://github.com/google-deepmind/dramatron)
- Prompts are in the paper appendix (E.4 plot outline, E.5 location, E.6 scene dialogue prefixes) — [ACM](https://dl.acm.org/doi/10.1145/3544548.3581225)

Re3 (Yang, Tian, Peng, Klein; EMNLP 2022)
- Plan (setting, up to three characters, numbered outline) -> Draft (each prompt rebuilt from DPR-retrieved relevant context, previous-section outlines, recent summary, current outline item, preceding passage) -> Rewrite (rerank continuations with coherence and relevance Longformer rerankers + heuristic filters) -> Edit (contradiction detection and correction) — [arXiv](https://arxiv.org/html/2210.06774)
- Ablations: without Plan, Coherent 46.7 vs 63.3 for full; without Rewrite, Coherent 42.3 vs 56.0; without Edit, "the Edit module contributes little to these metrics" — [arXiv](https://arxiv.org/html/2210.06774)

DOC (Yang, Klein, Peng, Tian; ACL 2023)
- Detailed outliner: tree outline, depth 3, 2-5 children per node, filters for form/length/repetition, ordering model; each outline item gets a setting and characters from an inventory whose descriptions accumulate inferred facts. Detailed controller: FUDGE-style reranker (OPT-350m) steering generation toward the current outline item, stronger for event descriptions than for settings/characters — [arXiv](https://arxiv.org/html/2212.10077v3)
- Human eval: DOC vs Re3 Coherent 67.6 vs 45.1, Relevant 65.3 vs 37.1, Interesting 60.1 vs 39.4; the controller improved leaf-level outline relevance 58.5% vs 37.8% without — [arXiv](https://arxiv.org/html/2212.10077v3)

Professional-style story-bible practice (as implemented in skills)
- Bible + registries + threads: story-skills (`story.md`, `continuity/state.md`, `promises/`, `questions/`, `clues/`, `glossary/`, `style-sheet.md` with "watch words") — [GitHub](https://github.com/danjdewhurst/story-skills); novel-suite's eight memory banks and hook ledger — [GitHub](https://github.com/alonegg/novel-suite); inkos authoritative JSON + markdown projections — [GitHub](https://github.com/Narcooo/inkos); screenwriting-skills `story-bible.md` — [GitHub](https://github.com/jtydhr88/screenwriting-skills)
- I did not find a primary source from working AI-assisted professional writers (e.g. Sudowrite, NovelCrafter "Codex") during this session; NovelCrafter/Sudowrite/Simon Willison/Eugene Yan were not searched.

Hollywood / YouTube professional fact-check practice
- Kurzgesagt: primary-source research, expert consultation, per-video sourcesheet — [kurzgesagt.org](https://kurzgesagt.org/what-we-do)
- Practitioner blog workflow (claim table, source tiers, claim budget per minute) — [StickTale](https://sticktale.com/blog/fact-check-ai-scripts)
- Hollywood "script research/annotation" practice (e.g. annotated scripts for E&O insurance): not researched, no source.

### Inferences
- Dramatron is a weak model for flow-ex's problem: its coherence is "structure", and its authors explicitly leave continuity and fact errors to a human. The useful part is the hierarchy (logline -> characters -> beats -> text) with each level passed forward as fixed context.
- For a single-writer workflow, the DOC/Re3 machinery (trained rerankers) is not portable, but the DATA structures (entity inventory with accumulated facts, per-item outline, ledger of facts) are.

### Gaps
- Dramatron paper pages beyond the first 100k characters (ar5iv) and the Re3/DOC pages beyond 100k characters were not read; appendix prompt text not captured.
- Sudowrite, NovelCrafter, WriteHERE, and Simon Willison / Eugene Yan evaluations of LLM writing not researched (tool-call budget); no data.
- No source for "popular video-script GPTs".

## 5. Transferable mechanisms for a single-writer workflow with local scripts and no second LLM reviewer

### Takeaway
Eight mechanisms can be implemented as deterministic scripts over structured files, matching the user's rule (no agent review). They target "unestablished reference", "invented numbers/facts", and "repetition/circularity"; humour fit and similes stay with the human.

### Cited Findings (each mechanism with its origin)
1. **Entity/glossary registry + first-mention check.** Keep `entities.json` (names, roles, first-introduced scene); script flags any entity or pronoun target used in scene N that is introduced in scene > N or never. Origin: story-skills' payoff-before-setup, question-before-introduction and missing-reference checks, and entity inventory in DOC — [story-skills](https://github.com/danjdewhurst/story-skills), [DOC](https://arxiv.org/html/2212.10077v3)
2. **Fact/state ledger as structured data, validated by schema.** `facts.json` rows `{id, statement, source, tier}`; each scene lists the fact ids it uses; a schema (zod) rejects a scene citing an unknown id or a fact with no source. Origin: inkos' Zod-validated authoritative state with markdown only as projection — [inkos](https://github.com/Narcooo/inkos)
3. **Claim table with source tiers and cut/shrink/attribute rule.** Every checkable statement (names, dates, numbers, quotes, "first"/"only") gets a row; unverifiable claims are cut, shrunk, or attributed. Origin: StickTale workflow; Kurzgesagt sourcesheet — [StickTale](https://sticktale.com/blog/fact-check-ai-scripts), [kurzgesagt.org](https://kurzgesagt.org/what-we-do)
4. **Token-preservation diff between source and script.** Script extracts numbers, dates, proper nouns, acronyms from the source notes and from the script; fails if script contains a number/name absent from the ledger, and warns on source items dropped. Origin: Aboudjem's number/date/acronym check (adding the reverse direction to cover invention, which the original omits) — [Aboudjem](https://github.com/Aboudjem/humanizer-skill)
5. **Verbatim-evidence rule for every flagged problem.** Any lint finding must print the exact sentence, scene id and the ledger id it conflicts with; no finding without a quote. Origin: Trama's "Verbatim citations only" — [Trama](https://github.com/ChrisPiz/Trama)
6. **Setup/payoff and hook ledger with exemptions file.** Track hooks/questions opened in the hook and require resolution in the payoff; script warns on opened-but-never-closed; dismissed findings listed in an exemptions file so the gate can reach 0 flags honestly. Origin: story-skills' promises/questions and `exemptions.md`; novel-suite's one-reveal-per-plant floor — [story-skills](https://github.com/danjdewhurst/story-skills), [novel-suite](https://github.com/alonegg/novel-suite)
7. **Repetition/echo and stock-phrase statistics.** Script computes n-gram overlap between adjacent sentences (circular "A, meaning A"), sentence-length CV, forbidden-phrase hits, and read-aloud syllable counts; threshold gates. Origin: novel-suite's 4 statistical Python checks; Aboudjem's deterministic score; DOC's word-overlap repetition filter — [novel-suite](https://github.com/alonegg/novel-suite), [Aboudjem](https://github.com/Aboudjem/humanizer-skill), [DOC](https://arxiv.org/html/2212.10077v3)
8. **Hierarchical write order with each level frozen before the next.** Logline -> cast -> beat sheet -> prose, user approves the outline before prose ("outline gate"), prose may only use entities/facts present in the approved levels. Origin: Dramatron's hierarchy and novel-suite's outline gate — [Dramatron](https://arxiv.org/abs/2209.14958), [novel-suite](https://github.com/alonegg/novel-suite)

### Inferences
- Mechanisms 1, 2, 4, 6, 7 are fully scriptable and need no LLM; 3 and 5 are discipline plus a script that enforces the table's completeness; 8 is process.
- Limits to state honestly: token matching "misses two swapped numbers and a changed claim with no number in it" ([Aboudjem](https://github.com/Aboudjem/humanizer-skill)); Trama admits false positives on temporal markers, hence the need for an exemptions mechanism; none of these catch a joke that does not fit.
- Vietnamese-specific: n-gram and entity matching need NFC normalization and diacritic-folded keys (flow-ex already does this for captions); proper-noun detection in Vietnamese is not covered by any repo above (no source).

### Gaps
- None of the mechanisms was tested in this research; they are proposals derived from the cited repos' documented behavior.
- No evidence found of measured effectiveness (precision/recall) for story-skills' or inkos' checkers.
