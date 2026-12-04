# Fine-tuning a local TTS voice for expressive tags and Vietnamese-English code-switching (as of Nov 2026)

## How do open models learn non-verbal tags, and can new tags be added with 1-2 h of single-speaker data?

### Takeaway
Every open model that follows inline tags learned them the same way: tags placed in the transcript exactly where the sound occurs in the audio, at scale (CosyVoice 2: ~1,500 h of instructed data). On a small single-speaker set, the documented recipe is to annotate your own transcripts with tags where they really occur, so the model ties each tag to that audio pattern. Unsloth's Elise example (3 h, 336 "laughs", 156 "sighs") is the public reference. No source gives controlled numbers on how many examples a brand-new tag needs. VieNeu-TTS, the Vietnamese base already in use locally, ships three experimental Vietnamese tags out of the box.

### Cited Findings
- Orpheus TTS (Canopy Labs, 3B, Llama-based) has built-in tags `<laugh>`, `<chuckle>`, `<sigh>`, `<cough>`, `<sniffle>`, `<groan>`, `<yawn>`, `<gasp>` — [Orpheus-TTS GitHub](https://github.com/canopyai/Orpheus-TTS)
- Unsloth's TTS guide fine-tunes Orpheus on the Elise dataset: single-speaker English, ~3 h, ~1,200 samples. The tagged version (`MrDragonFox/Elise`) has 336 "laughs" and 156 "sighs" tags. An untagged version (`Jinsaryko/Elise`) also exists — [Unsloth TTS fine-tuning docs](https://unsloth.ai/docs/basics/text-to-speech-tts-fine-tuning)
- Unsloth says angle-bracket tags "are treated as special tokens by Orpheus's tokenizer". It says you can annotate transcripts where expressions occur and the model "will learn to associate these tags with the corresponding audio patterns". It shows no test on tags outside Orpheus's list and reports no quantitative results — [Unsloth TTS docs](https://unsloth.ai/docs/basics/text-to-speech-tts-fine-tuning)
- Tag spelling differs between sources: Unsloth's examples use `<laughs>` while the official repo lists `<laugh>`. Match whatever the base tokenizer and model expect — [Unsloth](https://unsloth.ai/docs/basics/text-to-speech-tts-fine-tuning); [Orpheus repo](https://github.com/canopyai/Orpheus-TTS)
- On Orpheus fine-tuning for a new language, a Canopy collaborator said the base tokenizer usually doesn't need changing. The condition is that your text round-trips identically through the Llama tokenizer. For ~6,500 samples he recommended full-parameter training, or two stages (extended data first, then the specific voice), and warned against driving the loss to zero — [Orpheus issue #110](https://github.com/canopyai/Orpheus-TTS/issues/110)
- CosyVoice 2 was trained with fine-grained markers between text tokens: `[laughter]`, `[breath]`, `<strong>`. These work alongside natural-language instructions (emotion, rate, role-play, dialect). A secondary site states the instructed data was 1,500 h — [CosyVoice 2 paper](https://arxiv.org/html/2412.10117v2); [cosyvoice.org (may be unofficial)](https://cosyvoice.org/cosyvoice-2)
- The CosyVoice 2 paper's fine-tuning guidance covers multi-speaker SFT with a speaker prefix (`"Speaker A<|endofprompt|>"`) to avoid catastrophic forgetting. Nothing found says whether a single-speaker SFT keeps tag following — [CosyVoice 2 paper v3](https://arxiv.org/html/2412.10117v3)
- Dia (Nari Labs) recognizes 21 parenthesized non-verbals: (laughs), (sighs), (gasps), (clears throat), (inhales), (exhales), (mumbles), (humming), and others. It warns "overusing or using unlisted non-verbals may cause weird artifacts". It is English-only and its README documents no fine-tuning — [Dia GitHub](https://github.com/nari-labs/dia)
- Higgs Audio v2 (Boson AI): 3B, pretrained on >10M hours of audio, and expressive without post-training — [HF Transformers docs](https://huggingface.co/docs/transformers/en/model_doc/higgs_audio_v2). LoRA fine-tuning exists in a community repo (`--use_lora`), not an official one — [train-higgs-audio](https://github.com/JimmyMa99/train-higgs-audio)
- IndexTTS2 separates emotion from timbre. Emotion comes from an audio prompt, an 8-dimensional emotion vector, or a text instruction mapped by a fine-tuned Qwen3 (~0.6B) "soft instruction" module. No user fine-tuning recipe was found — [IndexTTS2 paper](https://arxiv.org/html/2506.21619v1)
- NonverbalTTS (NVTTS) is a 17 h open English corpus with 10 non-verbal types (breathing, laughter, sighing, coughing, throat clearing, groaning, grunting, sniffing...) and 8 emotions. The authors report that fine-tuning open TTS on it reached parity with CosyVoice2 on human evaluation and on speaker-similarity and non-verbal-fidelity metrics. The abstract names no models and gives no numbers — [arXiv 2507.13155](https://arxiv.org/abs/2507.13155)
- NVTTS annotation pipeline: BEATs detects the non-verbal events, emotion2vec+ labels emotion, and Canary transcribes. Then 3 human annotators review each sample and a fusion algorithm merges their versions — [NonverbalTTS dataset card](https://huggingface.co/datasets/deepvk/NonverbalTTS/blob/main/README.md)
- VieNeu-TTS (Vietnamese, Apache-2.0, v3 Turbo, 48 kHz, MOSS-Audio-Tokenizer-Nano codec) supports experimental inline tags `[cười]` (chuckle), `[thở dài]` (sigh) and `[hắng giọng]` (clear throat) — [VieNeu-TTS GitHub](https://github.com/pnnbao97/VieNeu-TTS)
- VoxCPM's official guide sizes LoRA data by goal: single-speaker cloning takes 5–50 clips (~5–10 min) at r=32, and domain or style adaptation takes 50–500 clips at r=32–64. Clips of 3–30 s work best; clips under 1 s are unstable — [VoxCPM finetune docs](https://voxcpm.readthedocs.io/en/latest/finetuning/finetune.html)

### Inferences
- A practical 1-2 h recipe: transcribe with whisper, then hand-insert tags only where the sound is actually audible, at the exact position. Aim for dozens to hundreds of instances per tag (Elise had 156 sighs in 3 h). If a tag is rare in the data, the model will likely ignore or garble it. This last point is an inference; no source quantifies it.
- Reusing tag strings the base model already knows (VieNeu's `[cười]`, `[thở dài]`) is safer than inventing new strings. The base embeddings already map them to audio, so the LoRA only adapts them to the new voice. A brand-new tag such as `[curious]` must be learned from scratch out of your data alone.
- Emotion "style" tags (e.g. `[curious]`, `[angry]`) are harder than event tags (laugh, sigh). They change prosody over a whole span rather than inserting a discrete sound, and they need many examples of the same speaker in each emotion. The IndexTTS2 and CosyVoice approaches use separate control channels (emotion vectors, instruction text) rather than inline tags.
- Fine-tuning on transcripts that contain no tags probably erodes tag following the base model had. That would explain why tags fade after a plain-voice LoRA. It is an inference from the CosyVoice forgetting discussion, not a measured result.

### Gaps
- No controlled study found on the minimum count of examples per new tag for a LoRA on one speaker.
- No public result for adding tags to a Vietnamese model by fine-tuning.
- The NVTTS abstract does not give the tag text format, the models fine-tuned, or metric numbers (the HTML version was not read).
- VieNeu's README gives no data on how reliable its experimental tags are.

## Dataset preparation: tagged transcripts, fillers, English words, G2P, alignment and filtering

### Takeaway
Keep the transcript verbatim: fillers (ừm, à), repetitions and tags at their true positions, since the model reproduces what the text marks. For English inside Vietnamese, the local stack (VieNeu + sea-g2p) phonemizes English spans with an English IPA phonemizer and Vietnamese with digit tones. sea-g2p's normalizer wraps English spans in `<en>…</en>`, but how it detects English automatically is undocumented. Grapheme-based models (F5-TTS-Vietnamese, Orpheus on raw text) must learn English pronunciation from the audio itself, so they need many examples of each English word. Filter with clip length bounds, SNR and ASR agreement.

### Cited Findings
- sea-g2p is the G2P engine behind VieNeu-TTS (`pip install sea-g2p`; version 0.7.6 on PyPI) — [sea-g2p GitHub](https://github.com/pnnbao97/sea-g2p); [PyPI](https://pypi.org/project/sea-g2p/0.7.6/)
- How sea-g2p handles mixed text: you set `SEAPipeline(lang="vi")`, and the normalizer wraps English spans in `<en>...</en>`, which go to an English phonemizer that outputs IPA (e.g. `ɛɡzˈæmpəl`). Vietnamese tones are written as digits. An English frequency wordlist settles ambiguous splits. Acronyms are spelled letter by letter inside `<en>` tags, and numbers and currency are verbalized in Vietnamese. The README documents no espeak fallback and no English accuracy figures — [sea-g2p README](https://github.com/pnnbao97/sea-g2p)
- The VieNeu model card says mixed sentences are handled "naturally" without marking language boundaries. This is the author's own claim, not an independent test — [VieNeu-TTS-v2-Turbo-GGUF](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v2-Turbo-GGUF)
- The VieNeu README says Turbo is bilingual. On the Nano preview, it warns "English words come out with a Vietnamese accent and are less stable" — [VieNeu-TTS GitHub](https://github.com/pnnbao97/VieNeu-TTS)
- VieNeu LoRA needs ~10–30 min of clean single-speaker audio, one LoRA per voice. Workflow: `finetune/prepare_dataset.py` writes `train.parquet`, then `train_lora.py --merge` and `make_voice.py` — [VieNeu-TTS GitHub](https://github.com/pnnbao97/VieNeu-TTS)
- PhoAudiobook (941 h of Vietnamese long-form) was released in a zero-shot Vietnamese TTS paper. The authors explicitly leave code-switching evaluation to future work — [arXiv 2506.01322](https://arxiv.org/html/2506.01322v1)
- CS-LLM builds code-switched training data by splicing words from separate monolingual corpora. It reports better naturalness and speaker consistency with only monolingual data. The language pair is not Vietnamese (not confirmed from the abstract) — [arXiv 2409.10969](https://arxiv.org/html/2409.10969v2)
- The Orpheus tokenizer round-trip check (text → tokens → identical text) decides whether a new script needs tokenizer changes — [Orpheus issue #110](https://github.com/canopyai/Orpheus-TTS/issues/110)
- Unsloth warns its preprocessing example is "a simplification". Audio must be encoded into Orpheus audio tokens (e.g. the repo's `encode_audio`). Raise `max_new_tokens` for longer clips: ~125 tokens ≈ 10 s — [Unsloth TTS docs](https://unsloth.ai/docs/basics/text-to-speech-tts-fine-tuning)
- Clip length guidance: 3–30 s best, <1 s unstable (VoxCPM) — [VoxCPM docs](https://voxcpm.readthedocs.io/en/latest/finetuning/finetune.html). Dia's README notes inputs under ~5 s sound unnatural and over ~20 s get unnaturally fast — [Dia GitHub](https://github.com/nari-labs/dia)
- Filtering by data quality (from a synthetic-data study): performance drops as SNR falls, especially below 30 dB, and reverberation degrades results. Text diversity matters: at 100% text reuse, phoneme coverage fell from 69 to 39 phonemes — [arXiv 2512.17356](https://arxiv.org/html/2512.17356v1)
- PhoWhisper-large is used as a reference ASR to filter data or judge intelligibility via normalized WER. The source is vague on the exact protocol — [PhoASR, EACL 2026 Findings](https://aclanthology.org/2026.findings-eacl.345.pdf)

### Inferences
- With a phoneme-input model (VieNeu + sea-g2p), English pronunciation quality is capped by the English phonemizer plus how many English phones the voice data covers. Recording or collecting a few hundred mixed sentences with common English words (YouTube, OK, team, deadline, anime terms) gives the LoRA examples of those phones in this speaker's voice.
- Before training, check what sea-g2p actually emits for each English loanword in the transcripts. Words Vietnamese speakers say Vietnamese-style ("xì tai", "o kê") may need Vietnamese spelling in the transcript rather than `<en>` English IPA. This matches the channel's existing phonetic-spelling practice for Vbee.
- Fillers: keep "ừm", "à", "ờ" as written words in the transcript. If whisper drops them (it often normalizes disfluencies), the model learns to produce random hesitations with no text cue. Hand-correct transcripts or use a disfluency-preserving ASR pass.
- A simple quality loop: transcribe each clip with PhoWhisper or whisper, compute CER against the corrected transcript, and drop clips above a threshold. Also drop clips <1 s or >30 s and clips with low SNR.

### Gaps
- No published Vietnamese-English code-switching TTS dataset or benchmark was found. PhoAudiobook's authors list this as future work.
- sea-g2p's automatic English detection and English phonemizer backend are undocumented. viphoneme and espeak-ng behaviour on mixed text was not researched (no source fetched).
- No source compares grapheme- and phoneme-input models on Vietnamese-English mixing.

## Distillation from a commercial TTS (synthetic training data)

### Takeaway
Training a student on synthetic speech works for intelligibility. In one controlled study, an XTTS-v2-generated set beat real LibriSpeech on WER. But speaker similarity stays well below the teacher, conversational-style teacher data hurt WER, and quality depends heavily on the teacher. ElevenLabs' usage policy explicitly prohibits using its output to train or fine-tune models without express permission.

### Cited Findings
- Matcha-TTS students trained on 100 h of synthetic speech, scored as WER / SIM / UTMOS on LibriSpeech test-clean — [arXiv 2512.17356](https://arxiv.org/html/2512.17356v1):

  | Training data | WER | SIM | UTMOS |
  |---|---|---|---|
  | Real data | 4.43 | 0.389 | 3.74 |
  | XTTS-v2 synthetic | 3.49 | 0.404 | 3.75 |
  | CosyVoice2 synthetic | 4.99 | 0.383 | 3.83 |
  | ChatTTS (conversational) synthetic | 9.01 | 0.276 | 3.18 |
  | Teacher XTTS-v2 itself (SIM for comparison) | — | 0.544 | — |
- Same study: oral (conversational) style data hurt WER, which the authors attribute to contractions and irregular pronunciation. Reading style gave the best WER and SIM. Gains need text diversity and clean audio. The study covers one architecture and one data scale, and does not analyse prosody diversity or overfitting — [arXiv 2512.17356](https://arxiv.org/html/2512.17356v1)
- Community claim: Kokoro (~80M) was trained partly on ElevenLabs-style synthetic outputs. These are informal LocalLLaMA user claims, unverified by Kokoro's developer — [r/LocalLLaMA thread](https://www.reddit.com/r/LocalLLaMA/comments/1kfdbdi/is_elevenlabs_still_unbeatable_for_tts_or_good/)
- ElevenLabs' Prohibited Use Policy (updated by Oct 9, 2026) bars using its services or output to "develop, train, fine-tune, or improve any AI model", or including output in such a dataset, unless expressly permitted. It also bars developing competing products — [ElevenLabs use policy](https://elevenlabs.io/use-policy)

### Inferences
- Distilling expressiveness (laughs, sighs) carries over the teacher's rendering of those sounds, artefacts included. The student cannot exceed the teacher's variety. A single-teacher dataset also tends toward the teacher's prosodic habits, a monotony risk the cited paper does not measure.
- The SIM gap (student 0.40 vs teacher 0.54) suggests synthetic data is better suited to a style or tag-following stage than to voice identity. A two-stage plan fits Orpheus issue #110's advice: synthetic or extended data first, then the target speaker's real recordings.
- For this project specifically: the Vy voice is the owner's own voice, which already justifies cloning. Using Vbee output as training data falls under Vbee's own terms, which were not researched here. Check them neutrally.

### Gaps
- No quantitative study found on distilling non-verbal tags or emotion from a commercial TTS.
- Vbee's terms on training with its output were not checked.
- No measured report on artefact inheritance or prosodic monotony.

## Hardware and time: fine-tuning on a consumer NVIDIA GPU; inference on Apple Silicon

### Takeaway
LoRA on small Vietnamese or English TTS bases fits on 6–24 GB consumer GPUs. VieNeu says ~6 GB is enough, and Orpheus 3B LoRA on 3 h runs on a Colab T4 in ~1–2 h. Training a Vietnamese base from scratch is far heavier: F5-TTS-Vietnamese took ~1.5 months on one RTX 3090 for ~1,000 h. On Apple Silicon, MLX runs Orpheus and CSM in 4- and 8-bit, but no reliable speed benchmarks were found. VieNeu GPU inference is CUDA-only, and macOS uses a CPU/ONNX path.

### Cited Findings
- Orpheus 3B with Unsloth: a few epochs on 3 h of data on a Colab T4 "may take 1-2 hours". The default demo config is `max_steps=60`, batch size 1, gradient accumulation 4, with 16-bit LoRA recommended over 4-bit. Full fine-tuning "may provide higher quality" but needs more VRAM — [Unsloth TTS docs](https://unsloth.ai/docs/basics/text-to-speech-tts-fine-tuning)
- VieNeu LoRA: a GPU with ~6 GB VRAM is enough (a few million trained parameters). Training time is not stated — [VieNeu-TTS GitHub](https://github.com/pnnbao97/VieNeu-TTS)
- F5-TTS-Vietnamese-ViVoice: ~1,000 h (Vi-Voice and VLSP 2021–2023), one RTX 3090, ~1.5 months — [HF model card](https://huggingface.co/hynt/F5-TTS-Vietnamese-ViVoice); [Kaggle mirror](https://www.kaggle.com/refs/hf-model/hynt/F5-TTS-Vietnamese-ViVoice). A separate 150 h variant also ran on one RTX 3090 for 500k steps — [ModelScope](https://modelscope.cn/models/AI-ModelScope/F5-TTS-Vietnamese-100h)
- VoxCPM: adding a new language needs 500+ h and full fine-tuning, per the official guide — [VoxCPM FAQ](https://voxcpm.readthedocs.io/en/latest/finetuning/faq.html). But a June 2026 study adapted VoxCPM2 to Khmer and Korean with one LoRA on ~26 h — [arXiv 2606.26618](https://arxiv.org/html/2606.26618v1)
- Dia inference on an RTX 4090 uses ~4.4 GB VRAM in bf16, at 1.5–2.1x real time — [Dia GitHub](https://github.com/nari-labs/dia)
- mlx-audio runs Orpheus and CSM natively on Apple Silicon (MLX/Metal), with 4- and 8-bit community weights — [mlx-community Orpheus 4bit](https://huggingface.co/mlx-community/orpheus-3b-0.1-ft-4bit); [mlx-audio PyPI](https://pypi.org/project/mlx-audio/0.2.5/). No official end-to-end speed numbers were found — [mlx-lm issue 1450](https://github.com/ml-explore/mlx-lm/issues/1450)
- VieNeu: GPU inference is CUDA-only, and macOS uses the torch-free CPU path via ONNX Runtime — [VieNeu-TTS GitHub](https://github.com/pnnbao97/VieNeu-TTS)

### Inferences
- The project already runs a VieNeu LoRA (v8, merged) on the Mac (per `voice-tuning.md`), with MPS-specific traps (`non_blocking` gives NaN, `batch_size=1`). A tag-aware retrain of the same LoRA on the owner's laptop GPU (the memory notes say it trains a LoRA in ~15 min) is the cheapest experiment. It needs no new base model.
- Switching to Orpheus or CosyVoice for tags means giving up Vietnamese phoneme support: these bases are English- or Chinese-centric. That would require a Vietnamese continued-pretraining stage of tens to hundreds of hours, per the VoxCPM and Orpheus guidance.

### Gaps
- No tokens/sec or real-time-factor benchmarks for MLX TTS inference on an M4.
- No VieNeu LoRA training-time figures.

## Evaluation: expressiveness and pronunciation

### Takeaway
Standard practice is WER/CER from a strong ASR (PhoWhisper-large for Vietnamese) for pronunciation, emotion2vec embedding similarity or a classifier for emotion, speaker-similarity embeddings, UTMOS for predicted naturalness, and a human MOS or A/B listening test as the final judge. emotion2vec similarity has documented weaknesses: content and speaker identity can dominate it.

### Cited Findings
- PhoWhisper (VinAI): Whisper fine-tuned on 844 h of multi-accent Vietnamese. PhoWhisper-large WER: Common Voice Vi 8.14%, VIVOS 4.67%, VLSP2020 Task-1 13.75%, Task-2 26.68% — [PhoWhisper GitHub](https://github.com/VinAIResearch/PhoWhisper); [paper](https://openreview.net/pdf?id=x3c3MkJfpG)
- PhoWhisper-large serves as the reference ASR for normalized-WER intelligibility and data filtering in later Vietnamese work — [PhoASR, EACL 2026 Findings](https://aclanthology.org/2026.findings-eacl.345.pdf)
- Emotion similarity: cosine similarity between emotion2vec embeddings of generated and reference speech ("EMO SIM"). emotion2vec also drives emotion classification accuracy or recall — [arXiv 2504.12867](https://arxiv.org/html/2504.12867v4); [emotion2vec](https://arxiv.org/abs/2312.15185)
- The EmoCtrl-TTS evaluation benchmark compares emotion frame by frame or chunk by chunk to track emotion changes over time — [EmoCtrlTTS-Eval](https://github.com/hbwu-ntu/EmoCtrlTTS-Eval)
- "The False Resonance" (NTU/USC, 2026) shows through adversarial tests that linguistic content and speaker identity can outweigh emotion in emotion2vec space, so scores may disagree with humans — [arXiv 2604.26347](https://arxiv.org/html/2604.26347v2)
- NVTTS evaluated non-verbal fidelity and speaker similarity alongside human evaluation. Its annotation stack (BEATs event detection, emotion2vec+) can double as an automatic check that a requested `<laugh>` actually produced a laugh — [arXiv 2507.13155](https://arxiv.org/abs/2507.13155); [dataset card](https://huggingface.co/datasets/deepvk/NonverbalTTS/blob/main/README.md)
- A synthetic-data study reported WER, speaker SIM, UTMOS and DNSMOS together as its standard objective set — [arXiv 2512.17356](https://arxiv.org/html/2512.17356v1)

### Inferences
- A practical local test bench:
  - **Pronunciation:** CER/WER with PhoWhisper-large on a fixed list of ~50 sentences, including ~20 code-switched ones.
  - **English words:** for English spans, a separate check by an English ASR or by human listening. Vietnamese ASR will "correct" accented English, and whisper cannot judge self-made phonetic names (per `voice-tuning.md`).
  - **Tags:** an event detector (BEATs/AudioSet laughter, sigh classes) checks each tagged position.
  - **Overall:** blind A/B by the owner, the project's established final judge.
- Report the tag hit rate (a laugh is present where `<laugh>` was requested and absent elsewhere) instead of emotion2vec similarity alone, given the False Resonance criticism.

### Gaps
- No Vietnamese emotion classifier or Vietnamese expressive-TTS benchmark was found.
- No standard metric exists for code-switching quality (English-word accent nativeness) in Vietnamese TTS.
