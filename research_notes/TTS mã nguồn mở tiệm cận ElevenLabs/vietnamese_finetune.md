# Vietnamese open TTS: existing fine-tunes and fine-tuning foreign models (as of 2026-11-10)

GitHub numbers below were pulled with `gh api repos/<repo>` on 2026-11-10 (stars / last push / licence SPDX of the CODE repo):

| Repo | Stars | Last push | Code licence |
|---|---|---|---|
| pnnbao97/VieNeu-TTS | 3,176 | 2026-11-09 | Apache-2.0 |
| pnnbao97/Kani-TTS-Vie | 67 | 2026-01-15 (archived 2026-03-21) | Apache-2.0 |
| pnnbao97/sea-g2p (VieNeu phonemizer) | 118 | 2026-09-23 | Apache-2.0 |
| k2-fsa/OmniVoice | 16,440 | 2026-11-09 | Apache-2.0 |
| SWivid/F5-TTS | 15,548 | 2026-11-03 | MIT |
| nguyenthienhy/F5-TTS-Vietnamese | 175 | 2025-04-23 | MIT |
| lucasnewman/f5-tts-mlx (Apple Silicon) | 650 | 2025-03-19 | MIT |
| fishaudio/fish-speech | 33,643 | 2026-11-02 | NOASSERTION (custom) |
| index-tts/index-tts | 25,009 | 2026-09-29 | NOASSERTION (custom) |
| iamdinhthuan/index-tts-finetune-vietnamese | 46 | 2025-11-19 | none |
| QwenAudio/CosyVoice (formerly FunAudioLLM) | 24,346 | 2026-05-25 | Apache-2.0 |
| microsoft/VibeVoice | 56,899 | 2026-10-08 | MIT |
| vibevoice-community/VibeVoice | 1,666 | 2026-08-29 | MIT |
| canopyai/Orpheus-TTS | 6,399 | 2025-12-05 | Apache-2.0 |
| resemble-ai/chatterbox | 27,719 | 2026-11-04 | MIT |
| idiap/coqui-ai-TTS (XTTS maintained fork) | 2,351 | 2026-10-24 | MPL-2.0 |
| dangvansam/viet-tts | 89 | 2025-12-23 | Apache-2.0 |
| v-nhandt21/Vinorm (VN text normalizer) | 67 | 2025-01-01 | NOASSERTION |

Source for the whole table: `gh api` output (GitHub REST), e.g. https://github.com/pnnbao97/VieNeu-TTS. Note: code licence ≠ weights licence; weights are covered per model below.

## 1. Existing Vietnamese models/fine-tunes: quality and licences (code AND weights), Southern voices

### Takeaway
The only mature, actively maintained Vietnamese open model whose code, weights AND preset voices are explicitly cleared for commercial/monetized use is **VieNeu-TTS v3 Turbo** (Apache-2.0, 48 kHz, preset Southern voices, LoRA fine-tune from 10-30 min). Most other Vietnamese fine-tunes (F5-TTS-ViVoice, viXTTS, OmniVoice-based, Fish S2) are blocked for commercial use either by their own licence or by the base weights / training data (Emilia, viVoice, CC-BY-NC). ZeroTTS (Aug 2026) has the best published benchmark but withholds the voice encoder (cloning only via paid API).

### Cited Findings
**VieNeu-TTS (pnnbao97 / Phạm Nguyễn Ngọc Bảo)**
- v3 Turbo is the latest open-source version; v4 is proprietary and only via VieNeu API / vieneu.io. v3 Turbo: 48 kHz, 25 preset voices (README) / 23 (HF card), cloning from a 3-8 s clip, experimental emotion tags, batch up to 32, OpenAI-compatible streaming, LoRA fine-tuning; runs on PyTorch GPU or ONNX CPU; codec MOSS-Audio-Tokenizer-Nano, phonemizer sea-g2p. v3 Nano (preview) is 48M params flow-matching, 24 kHz, weaker on English/code-switch. v1/v2 deprecated — [GitHub README](https://github.com/pnnbao97/VieNeu-TTS)
- v3 Turbo weights: Apache-2.0; "The built-in preset voices are distributed under the same Apache-2.0 licence… audio generated with them may be used in commercial and monetized content (voice-over, videos…)". ~0.1B params (one tracker: 131M, released 2026-06-05), trained from scratch on ~10,000 h English–Vietnamese speech, 12-layer Qwen3-style backbone; GGUF (bf16 292 MB, q8_0 ~188 MB) and ONNX files; voices cover Northern, Central and Southern accents — [HF model card](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo); [AlphaSignal news](https://alphasignal.ai/news/open-source-vieneu-tts-v3-turbo-runs-48-khz-vietnamese-speech-on-cpus)
- Southern preset voices in v3 Turbo: Adam, Thái Sơn, Thục Đoan, Minh Triết, Mỹ Duyên, Đức Trí, Kim Thanh, Thùy Dung — [GitHub README](https://github.com/pnnbao97/VieNeu-TTS)
- News (2026-10-03): 23 preset voices, 16 concurrent real-time streams on one RTX 3060 — [Hermes-AI news](https://hermes-ai.net/news/open-source-vieneu-tts-v3-turbo-runs-48-khz-vietnamese-speech-on-cpus/)
- Older VieNeu-TTS (v1, 0.5B) was fine-tuned from NeuTTS Air (Qwen 0.5B backbone), 24 kHz; Southern voices Nguyên, Đoan; trained on VieNeu-TTS-1000h — [HF pnnbao-ump/VieNeu-TTS](https://huggingface.co/pnnbao-ump/VieNeu-TTS)
- Training data of v3 Turbo is not itemized ("10,000+ hours of bilingual training"); README does not name datasets — [GitHub README](https://github.com/pnnbao97/VieNeu-TTS)
- Known issues: int8 ONNX on CPU without VNNI gives garbled audio; Nano weaker for English; GPU Docker container does not serve fine-tuned models; CPU/ONNX path does not yet support fine-tuned models; long `infer()` auto-chunks — [GitHub README](https://github.com/pnnbao97/VieNeu-TTS); [finetune README](https://github.com/pnnbao97/VieNeu-TTS/blob/main/finetune/README.md)
- macOS: install via `uv sync`; Apple Silicon/MPS not mentioned — [GitHub README](https://github.com/pnnbao97/VieNeu-TTS)

**ZeroTTS (ZeroWeight AI, released 2026-08-19)**
- 202M-param zero-shot Vietnamese TTS, ~70 ms first audio on CPU; voice encoder deliberately withheld (cloning from your own clip needs their hosted API); code and released weights "open… including commercial use" per repo terms (licence name not stated on the blog); training includes 12,000 h English for code-switching; avoids a G2P step (helps "31/12/2025") — [ZeroWeight blog](https://zeroweight.ai/blog/zero-tts)
- ZeroBench-TTS (137 items, monolingual / code-switching / cross-lingual / adversarial orthography), raw-text condition: WER ZeroTTS 1.03% vs OmniVoice 4.13% vs XTTS-v2-vi 16.42% vs viXTTS 18.40%; UTMOSv2 2.91 / 2.76 / 2.43 / 2.35; speaker sim 0.936 / 0.950 / 0.940 / 0.935; dead air per clip 0.029 s / 0.340 s / 0.532 s / 0.233 s. VieNeu and F5-Vietnamese were NOT compared — [ZeroWeight blog](https://zeroweight.ai/blog/zero-tts); [ZeroBench-TTS dataset](https://huggingface.co/datasets/zeroweight-ai/ZeroBench-TTS)

**F5-TTS Vietnamese fine-tunes**
- hynt/F5-TTS-Vietnamese-ViVoice: licence CC-BY-NC-SA-4.0, "solely for research, experimentation, and technology development"; base F5-TTS_Base; ~1000 h from viVoice + VLSP 2021/2022/2023; Demucs music removal, clips 1-30 s, transcripts filtered with Zalo-AI Chunk-Former, lowercase text with punctuation; RTX 3090, batch 3200 frames, ~1.5 months training — [HF card](https://huggingface.co/hynt/F5-TTS-Vietnamese-ViVoice)
- Base F5-TTS pretrained weights are CC-BY-NC-4.0 (trained on Emilia) — [HF SWivid/F5-TTS](https://huggingface.co/SWivid/F5-TTS)
- namprice227 compared a model pretrained on 1000 h PhoAudiobook vs fine-tuned from F5 Base on 200 h: the fine-tune favours text adherence but loses some native accent quality — [HF namprice227](https://huggingface.co/namprice227/F5-TTS-Vietnamese1000h-Pretrain)

**viXTTS (capleaf / thinhlpg)**
- Fine-tuned from XTTS-v2.0.3 with tokenizer expanded to Vietnamese, trained on viVoice; licence Coqui Public Model License (non-commercial); "Subpar performance for input sentences under 10 words" with odd trailing sounds; ~6 s reference — [HF capleaf/viXTTS](https://huggingface.co/capleaf/viXTTS)
- Independent benchmark: viXTTS WER 18.40%, UTMOSv2 2.35 (worst of four) — [ZeroWeight blog](https://zeroweight.ai/blog/zero-tts)
- GitHub repo thinhlpg/viXTTS returned 404 on 2026-11-10 (gh api) — repo appears removed/renamed.

**Kani-TTS-Vie (pnnbao97)**
- Built on Kani 370M, fine-tuned on "500+ giờ dữ liệu đa vùng miền" (data sources/licence undisclosed); Vietnamese voices Khoa (Northern male), Hùng (Southern male), Trinh (Southern female); input < 250 chars; LoRA notebooks in `finetune/`; repo ARCHIVED 2026-03-21; weights licence not stated in README — [GitHub](https://github.com/pnnbao97/Kani-TTS-Vie)

**OmniVoice (k2-fsa) and Vietnamese fine-tunes**
- OmniVoice: zero-shot TTS for 600+ languages; code Apache-2.0 but pretrained weights CC-BY-NC "due to constraints from its training data (e.g., Emilia)"; maintainer confirmed weights cannot be used commercially — [HF discussion #37](https://huggingface.co/k2-fsa/OmniVoice/discussions/37); [GitHub](https://github.com/k2-fsa/OmniVoice); [arXiv 2604.00688](https://arxiv.org/html/2604.00688v1)
- kjanh/KhanhTTS-OmniVoice: tagged Apache-2.0, 0.6B, fine-tuned from k2-fsa/OmniVoice on ~1,500 h Vietnamese+English (sources not named), ~500k steps; no accent info or metrics — [HF card](https://huggingface.co/kjanh/KhanhTTS-OmniVoice)
- splendor1811/omnivoice-vietnamese: model tagged Apache-2.0 but trained on dolly-audio-1000h-vietnamese which is CC-BY-NC-SA-4.0, research only — [HF card](https://huggingface.co/splendor1811/omnivoice-vietnamese)
- vuhai2002/vietnamese-tts-studio: offline GUI/CLI on OmniVoice/KhanhTTS, NVIDIA GPU 4 GB — [GitHub](https://github.com/vuhai2002/vietnamese-tts-studio)

**Other**
- VietTTS (dangvansam): code Apache-2.0, pretrained models and samples CC BY-NC — [HF dangvansam/viet-tts](https://huggingface.co/dangvansam/viet-tts)
- IndexTTS-2 Vietnamese: dinhthuan/index-tts-2-vietnamese (checkpoint + preprocessing recipe; base gpt_old.pth, AdamW LR 1e-5, wd 0.01, cosine, loss text 0.2 / mel 0.8) — [HF card](https://huggingface.co/dinhthuan/index-tts-2-vietnamese); trainer claims to add a language without destroying EN/ZH — [GitHub iamdinhthuan](https://github.com/iamdinhthuan/index-tts-finetune-vietnamese)
- Viterbox (dolly-vn): Vietnamese community fine-tune with expanded tokenization, listed in TTS-Audio-Suite (base engine not clearly named) — [TTS-Audio-Suite](https://github.com/diodiogod/TTS-Audio-Suite)
- Fish Audio S2 Pro: supports Vietnamese (80+ languages, 4B slow AR + 400M fast AR, >10M h data), weights under Fish Audio Research Licence (non-commercial; commercial needs paid licence), ≥24 GB VRAM recommended; aipedia's "MIT" claim contradicted by Fish Audio's own pages — [Fish Audio S2](https://fish.audio/s2/); [Fish blog on "open source"](https://fish.audio/blog/what-we-mean-by-open-source-for-s2/)
- Xiaomi MiMo-V2-TTS (2026-03-18) is proprietary, no weights — search summary of [Wikipedia: Xiaomi MiMo](https://en.wikipedia.org/wiki/Xiaomi_MiMo)

### Inferences
- For a monetized channel with a Southern female voice, VieNeu v3 Turbo preset voices (e.g. Thục Đoan, Mỹ Duyên, Kim Thanh, Thùy Dung) are the only zero-cost, licence-clean starting point found; a LoRA on the owner's own recorded/licensed voice is the clean path to a custom voice.
- Apache-labelled fine-tunes of NC base weights (KhanhTTS-OmniVoice, splendor1811) are legally doubtful: a derivative of CC-BY-NC weights likely inherits the NC restriction regardless of the card tag.
- Quality ranking on published numbers: ZeroTTS > OmniVoice >> XTTS-v2-vi ≈ viXTTS. No published head-to-head between VieNeu v3 Turbo and ZeroTTS/OmniVoice exists, so VieNeu's relative quality must be judged by ear (A/B), consistent with the channel's voice-tuning rule.
- A Vbee-quality comparison for Southern voices is not available anywhere; only a listening test would answer it.

### Gaps
- No found Zalo, VinAI or Viettel open-weight Vietnamese TTS release (Zalo only appears as Chunk-Former ASR used for filtering). Not exhaustively verified.
- ZeroTTS exact licence name and repo URL not confirmed (`zeroweight-ai/zero-tts` 404 via gh).
- Weights licence of Kani-TTS-Vie and of the IndexTTS-2 Vietnamese fine-tune not verified; IndexTTS base licence (custom, NOASSERTION on GitHub) not read — check before commercial use.
- No Vietnamese Orpheus or CosyVoice3 fine-tune found; CosyVoice3 listed languages (TTS-Audio-Suite) are EN/ZH/JA/KO only.
- No MOS/listening-test comparison including VieNeu v3 Turbo.

## 2. Vietnamese datasets and licences (commercial use of a model trained on them)

### Takeaway
Almost every large Vietnamese TTS corpus is non-commercial/research-only (viVoice, VieNeu-1000h, PhoAudiobook, VIVOS, VLSP). Only Common Voice vi (CC0) and FLEURS vi (CC-BY-4.0) are clearly commercial-safe, and they are small/noisy and not TTS-grade. For commercial work the realistic route is: use a base model already licensed for commercial use (VieNeu v3 Turbo) + your own recorded/licensed single-speaker data.

### Cited Findings
- viVoice (capleaf): CC-BY-NC-SA-4.0, 1,016.97 h, 887,772 samples, from 186 YouTube channels, ~61% male, gated (institutional email), "intended for research purposes only" — [HF dataset](https://huggingface.co/datasets/capleaf/viVoice)
- VieNeu-TTS-1000h: CC BY-NC 4.0, 443,641 samples ≈ 1,000 h, 24 kHz, ~150 speakers, sources not stated, gated to institutions; individuals pointed to a public 140 h version; commercial use requires contacting author — [HF dataset](https://huggingface.co/datasets/pnnbao-ump/VieNeu-TTS-1000h)
- PhoAudiobook (ACL 2025, "Zero-Shot TTS for Vietnamese"): 941 h long-form (augmented to 1,494 h), curated from 23K h / 2,697 audiobooks / 735 speakers; research/education only, no redistribution; a copy reportedly ships an Apache-2.0 file creating a licence conflict — [HF thivux/phoaudiobook](https://huggingface.co/datasets/thivux/phoaudiobook); [arXiv 2506.01322](https://arxiv.org/pdf/2506.01322); [awesome-vietnamese-speech-datasets](https://github.com/lienlt10/awesome-vietnamese-speech-datasets)
- VIVOS 15 h, 65 speakers, CC-BY-NC-SA-4.0 (no commercial); InfoRe licence unknown; Common Voice vi CC0-1.0 (commercial OK, variable quality); FLEURS vi CC-BY-4.0 (commercial OK); ViMD multi-dialect ~100 h licence unknown; VLSP 2020/2021/2023/2025 research-only with registration; ntt123 viet-tts-dataset 35.9 h is Google-TTS-synthesized, not for commercial use — [awesome-vietnamese-speech-datasets](https://github.com/lienlt10/awesome-vietnamese-speech-datasets)
- dolly-audio-1000h-vietnamese: CC-BY-NC-SA-4.0, research only — [HF splendor1811 card](https://huggingface.co/splendor1811/omnivoice-vietnamese)
- Emilia (used by F5-TTS, OmniVoice): partly CC-BY-4.0, partly CC BY-NC 4.0, which is why those weights are NC — [OmniVoice discussion #37](https://huggingface.co/k2-fsa/OmniVoice/discussions/37)

### Inferences
- Any model trained on viVoice / VLSP / PhoAudiobook (hynt F5, viXTTS, most community fine-tunes) should be treated as non-commercial.
- VieNeu v3 Turbo's commercial clearance rests on the author's licence statement; its training data is not itemized, so residual data-provenance risk cannot be assessed from public info.
- A Southern-accent dataset with a commercial licence was not found; a creator wanting a custom Southern voice should record (or license) 10-30 min of their own speaker.

### Gaps
- Accent/region breakdown of viVoice, VieNeu-1000h, PhoAudiobook not published.
- InfoRe and ViMD licences unknown.
- Common Voice vi hour count not checked.

## 3. Fine-tuning recipe for a single target speaker (data, prep, GPU, cost, Apple Silicon)

### Takeaway
Two regimes: (a) model already speaks Vietnamese → single-voice LoRA needs ~10-30 min (VieNeu) to ~15-60 min (general F5 guidance) of clean audio, 3-15 s clips, exact transcripts, ~6 GB VRAM; (b) teaching a foreign model Vietnamese from scratch needs ~100 h for a decent single-voice model and ~1,000 h for good cloning (weeks on one 3090). Training is CUDA-only in the repos checked; Apple Silicon is only usable for inference (ONNX/GGUF, or MLX for F5).

### Cited Findings
- VieNeu v3 Turbo LoRA: one speaker per LoRA; clips 3-15 s; 10-30 min clean audio ≈ 100-300 different sentences ("variety matters more than total duration"); low reverb, no music; `metadata.csv` `file_name|text`, text must match audio incl. punctuation; `prepare_dataset.py` (CPU) phonemizes via sea-g2p, encodes MOSS codec, extracts 192-d speaker embedding; defaults LoRA r16 / alpha 32 / LR 2e-4 / 3 epochs / effective batch 16 / bf16; `--r 32` for hard voices; ~6 GB VRAM; CUDA GPU required; stop when eval loss stops falling; watch `acc_cb0` (starts 0.2-0.4); merge then `make_voice.py` with a 3-8 s clip; fine-tuned model not yet usable on CPU/ONNX path; training time not stated — [finetune README](https://github.com/pnnbao97/VieNeu-TTS/blob/main/finetune/README.md)
- F5-TTS teaching Vietnamese: "100 hours of data is generally sufficient… for specific voices", more for multi-voice; author's ~1000 h gave excellent cloning; accurate transcripts reduce WER and hallucination — [nguyenthienhy/F5-TTS-Vietnamese](https://github.com/nguyenthienhy/F5-TTS-Vietnamese)
- F5 community: single voice 10-15 h, multi-speaker ~50 h to start; "good" ≥100 h, "perfect" ≥300 h; a 4 h / 41k-step Vietnamese model shows choppiness and flat intonation — [F5-TTS discussion #143](https://github.com/SWivid/F5-TTS/discussions/143); [toandev Space](https://toandev-f5-tts-vietnamese.hf.space/)
- hynt 150 h run stopped at 500k steps; 1000 h run ~1.5 months on one RTX 3090 — [HF hynt/F5-TTS-Vietnamese-100h](https://huggingface.co/hynt/F5-TTS-Vietnamese-100h); [HF ViVoice card](https://huggingface.co/hynt/F5-TTS-Vietnamese-ViVoice)
- Voice adaptation in a supported language: 15-60 min clean single-speaker is the sweet spot; 20 min studio > 2 h noisy (self-described pre-benchmark guide) — [instavar F5 guide](https://instavar.com/blog/ai-production-stack/F5_TTS_Fine_Tuning_Voice_Cloning_Guide)
- Data prep used by strong Vietnamese repos: Demucs to strip music, drop clips <1 s / >30 s, filter bad transcripts with an ASR (Zalo Chunk-Former), keep punctuation, lowercase — [HF hynt card](https://huggingface.co/hynt/F5-TTS-Vietnamese-ViVoice)
- IndexTTS-2 Vietnamese recipe: base gpt_old.pth, AdamW LR 1e-5, wd 0.01, cosine; VRAM ~14 GB at inference (community benchmark) — [HF dinhthuan](https://huggingface.co/dinhthuan/index-tts-2-vietnamese); [TTS-Audio-Suite](https://github.com/diodiogod/TTS-Audio-Suite)
- VibeVoice fine-tuning (community fork) "very experimental and not well tested"; Microsoft pulled original inference code 2025-09-05, weights research-only; no Vietnamese checkpoint found — [vibevoice-community](https://github.com/vibevoice-community/VibeVoice)
- Fish S2 Pro self-host needs ≥24 GB VRAM, Linux/WSL — [Fish Audio S2](https://fish.audio/s2/)
- GPU rental (third-party, check live): RunPod RTX 4090 ~$0.34/h Community, $0.69-0.89/h Secure; A100 80GB ~$1.19-1.39/h Community, ~$1.79/h Secure; per-second billing — [Layer3Labs](https://www.layer3labs.io/guides/is-runpod-worth-it); [Spheron](https://www.spheron.network/blog/runpod-vs-vastai-2026/); [Thunder Compute](https://www.thundercompute.com/blog/runpod-pricing-vs-thunder-compute)
- Apple Silicon: F5-TTS has an MLX port (lucasnewman/f5-tts-mlx, 650 stars, last push 2025-03) — gh api; VieNeu runs on macOS via `uv sync` and CPU ONNX/GGUF, MPS not mentioned — [VieNeu README](https://github.com/pnnbao97/VieNeu-TTS)

### Inferences
- A VieNeu LoRA (10-30 min, ~6 GB VRAM) should fit in roughly an hour or two on a rented 4090, i.e. a few dollars; this is an estimate — the repo states no training time.
- Teaching F5/IndexTTS Vietnamese from scratch is 100-1000 h of data plus weeks of GPU and, in practice, only possible with NC datasets — not viable for a commercial solo creator.
- On the Mac mini M4 16 GB: run VieNeu v3 Turbo inference (ONNX/GGUF CPU) locally; do LoRA training on a rented CUDA GPU.

### Gaps
- No measured training time for VieNeu LoRA or for Vietnamese LoRA on IndexTTS-2.
- No source confirming MPS training works for any Vietnamese recipe.
- Whisper-based transcript workflow for Vietnamese LoRA not documented by these repos (VieNeu expects user-supplied exact transcripts).

## 4. Vietnamese-specific problems and how the best repos handle them

### Takeaway
Main documented failure modes: short inputs (<10 words) on XTTS-family, dead air / pauses, English and number reading, choppy intonation on low-data models, long-form drift. Repos handle them via a dedicated G2P/normalizer (VieNeu sea-g2p), bilingual training (VieNeu 10k h EN-VI, ZeroTTS +12k h EN), auto-chunking for long text, and clean transcripts.

### Cited Findings
- viXTTS: short sentences <10 words give inconsistent output and odd trailing sounds — [HF viXTTS](https://huggingface.co/capleaf/viXTTS)
- Dead air per clip: viXTTS 0.233 s, XTTS-v2-vi 0.532 s, OmniVoice 0.340 s, ZeroTTS 0.029 s; WER (proxy for mispronounced/tone errors) 18.4% / 16.4% / 4.1% / 1.0% — [ZeroWeight blog](https://zeroweight.ai/blog/zero-tts)
- ZeroTTS avoids G2P to handle tokens like "ZeroTTS" and "31/12/2025"; benchmark includes code-switching and adversarial orthography subsets — [ZeroWeight blog](https://zeroweight.ai/blog/zero-tts)
- VieNeu: normalization + phonemization via sea-g2p; v3 Turbo bilingual; Nano reads English with a Vietnamese accent; long `infer()` auto-batches its own chunks — [VieNeu README](https://github.com/pnnbao97/VieNeu-TTS)
- Kani-TTS-Vie caps input at 250 characters — [GitHub](https://github.com/pnnbao97/Kani-TTS-Vie)
- Low-data F5 (4 h) → choppiness, unnatural intonation; F5 fine-tuned from foreign base loses some native accent vs. Vietnamese-pretrained — [toandev Space](https://toandev-f5-tts-vietnamese.hf.space/); [HF namprice227](https://huggingface.co/namprice227/F5-TTS-Vietnamese1000h-Pretrain)
- Transcript accuracy reduces hallucination — [nguyenthienhy/F5-TTS-Vietnamese](https://github.com/nguyenthienhy/F5-TTS-Vietnamese)
- Rule-based normalizer exists: Vinorm (v-nhandt21/Vinorm, 67 stars, last push 2025-01) — gh api

### Inferences
- For the channel's existing pipeline (numbers written as words, phonetic English names, NFC), the same pre-normalization used for Vbee transfers directly and sidesteps most number/loanword failures in any open model.
- Expect to keep the existing post-processing (pause insertion, whisper checks) because no open model documents sentence-boundary pause control comparable to Vbee's `clientPause`.

### Gaps
- No source quantifies tone-mark error rates separately from WER.
- No documented long-form (10+ min) drift test for any Vietnamese open model.
- NFC/NFD handling not explicitly documented by VieNeu or ZeroTTS.
