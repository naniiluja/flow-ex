# Expressive multilingual open-source TTS models and Vietnamese support (as of November 2026)

Research budget: about 15 tool calls. Many search snippets were word-for-word identical across sites, which suggests aggregator summaries; where possible the primary page (GitHub README, HF model card, official docs) was fetched and is cited instead. Candidates not reached by a primary source are listed under Gaps rather than guessed.

## 1. Which candidates really support Vietnamese?

### Takeaway
Only a handful of open-weight multilingual models list Vietnamese officially: VoxCPM2 (30 languages), Higgs TTS 3 / Higgs Audio v3 (Vietnamese in the "<5 WER/CER" polished tier), MOSS-TTS v1.5 (Vietnamese added by continued training), and Fish Audio S2 (claimed, not in official blog). Qwen3-TTS, Fun-CosyVoice 3.0, IndexTTS2/2.5, Fish/OpenAudio S1, Kokoro, Spark, Dia, CSM do not support Vietnamese officially; Chatterbox Multilingual V3 lists it but the vendor itself reports 75% CER. Vietnamese-native options are VieNeu-TTS v3 Turbo and community fine-tunes (Qwen3-TTS-Vi, VibeVoice-Vietnamese-LoRA, IndexTTS2-Vietnamese, F5-TTS-Vietnamese).

### Cited Findings
- **VoxCPM2 (OpenBMB, 2B params)**: 30 supported languages including Vietnamese (grouped with Burmese, Indonesian, Khmer, Lao, Malay, Tagalog, Thai); trained on 2.36M hours total = ~1.8M h Chinese/English + 560k h multilingual; no per-language breakdown, no Vietnamese WER published — [VoxCPM2 docs](https://voxcpm.readthedocs.io/en/latest/models/voxcpm2.html); [OpenBMB guide](https://openbmb.cn/docs/en/guides/voxcpm/voxcpm-2)
- VoxCPM2 README benchmarks (vendor-reported): Minimax-MLS-test WER 3.307 (Minimax 0.88, ElevenLabs 73.415, FishAudio S2 7.410); internal 30-language ASR benchmark CER/WER 1.56% vs Fish S2-Pro 5.56%. No Vietnamese-only figure. Release listed 2026.04; tech report arXiv 2606.06928 — [GitHub OpenBMB/VoxCPM](https://github.com/OpenBMB/VoxCPM); [arXiv 2606.06928](https://arxiv.org/html/2606.06928v1)
- **Higgs TTS 3 (Boson AI, "Higgs Audio v3", ~4-5B)**: Boson docs say it supports 102 languages with single-digit WER/CER; Vietnamese (`vie`) is in the "WER/CER under 5" tier described as polished, production quality; no exact Vietnamese number given — [Boson docs, languages](https://docs.boson.ai/models/higgs-tts/languages)
- HF card: 100+ languages, Vietnamese among the 85 "polished" languages; multilingual voice-clone WER/CER Higgs-Multilingual 3.61 (vs CV3 4.41, MiniMax-Multilingual 2.74); EmergentTTS overall win-rate 53.65% (highest listed) — [HF bosonai/higgs-tts-3-4b](https://huggingface.co/bosonai/higgs-tts-3-4b)
- **Higgs Audio v2** (2025): mlx-audio lists its languages as EN, ZH, KO, DE, ES only; Vietnamese not confirmed for v2 — [mlx-audio README](https://github.com/Blaizzy/mlx-audio)
- **MOSS-TTS v1.5 (OpenMOSS)**: 31 languages = 20 from v1.0 + 11 added by continued multilingual training, including Vietnamese — [HF OpenMOSS-Team/MOSS-TTS-v1.5](https://huggingface.co/OpenMOSS-Team/MOSS-TTS-v1.5). MOSS-TTS-Nano covers 20 languages (Vietnamese not stated) — [mlx-audio README](https://github.com/Blaizzy/mlx-audio)
- **Fish Audio S2** (March 2026): trained on 10M+ hours in "roughly 50 to 80 languages"; the Vietnamese claim comes only from a YouTube video and a Fish platform voice page, not the official blog — [Fish blog, open-sourcing S2](https://fish.audio/blog/fish-audio-open-sources-s2/); [YouTube](https://www.youtube.com/watch?v=sKFUuCST9F8); [Fish Vietnamese voice page](https://fish.audio/m/18da693372d04d5784f5f3aab4c71a10/)
- **Fish/OpenAudio S1**: 13 core languages (EN, ZH, JA, DE, FR, ES, KO, AR, RU, NL, IT, PL, PT) — no Vietnamese — [Fish blog, introducing S1](https://fish.audio/blog/introducing-s1/)
- mlx-audio also lists "Fish Audio Drama 3" with 83 languages (Vietnamese not named) — [mlx-audio README](https://github.com/Blaizzy/mlx-audio)
- **Qwen3-TTS**: official 10 languages (ZH, EN, DE, IT, PT, ES, JA, KO, FR, RU), Vietnamese not included — [Qwen blog](https://qwen.ai/blog?id=qwen3-tts-1128)
- Community fine-tune **beyoru/Qwen3-TTS-12Hz-1.7B-Vi** (Apache-2.0): CER (Whisper-large-v3-turbo) drops from 0.253 (base) to 0.065; speaker cosine 0.9797 → 0.9737; tested on only 24 sentences from two Northern-accent training voices; dataset hours not stated; known mispronunciation ("Misa" → /miza/) — [HF beyoru/Qwen3-TTS-12Hz-1.7B-Vi](https://huggingface.co/beyoru/Qwen3-TTS-12Hz-1.7B-Vi). Another Vietnamese Qwen3-TTS variant: Gwen-TTS (not fetched) — [GitHub ggroup-ai-lab/gwen-tts](https://github.com/ggroup-ai-lab/gwen-tts)
- **Fun-CosyVoice 3.0** (0.5B, Dec 2025): official 9 languages (ZH, EN, JA, KO, DE, ES, FR, IT, RU) + 18 Chinese dialects; a "vi" token exists in the tokenizer, which does not prove training — [GitHub CosyVoice](https://github.com/QwenAudio/CosyVoice); [HF Space tokenizer.py](https://huggingface.co/spaces/FunAudioLLM/Fun-CosyVoice3-0.5B/blob/72d9a827b14b7986eca24cd004f9f66082d20275/cosyvoice/tokenizer/tokenizer.py)
- **Fun-CosyVoice 3.5** (March 2026) reportedly adds Vietnamese; source is a third-party blog with an inconsistent language count (says 13, names 11) — unverified — [gaga.art blog](https://gaga.art/blog/fun-cosyvoice3-5-and-fun-audiogen-vd/)
- **Chatterbox Multilingual (Resemble AI)**: V3 release (June 10, 2026, 25 languages) states Vietnamese and Korean are not production quality; Vietnamese CER 75.21%; Resemble advises against commercial Vietnamese use — [Resemble AI V3 notes](https://www.resemble.ai/resources/chatterbox-multilingual-v3-tts-with-embedded-watermarking-for-25-languages)
- **IndexTTS 2.5** tech report lists multilingual languages as ZH, EN, JA, ES, AR — no Vietnamese — [arXiv 2601.03888](https://arxiv.org/html/2601.03888v5). Community fine-tune exists: [HF dinhthuan/index-tts-2-vietnamese](https://huggingface.co/dinhthuan/index-tts-2-vietnamese) (not inspected; its listed date looked inconsistent)
- **VibeVoice**: community Vietnamese LoRA on VibeVoice-1.5B, trained on ~650k samples of PhoAudioBook, long-form up to ~3 min, published Aug 26, 2025 — [HF nmcuong/VibeVoice-Vietnamese-LoRA](https://huggingface.co/nmcuong/VibeVoice-Vietnamese-LoRA)
- **Kokoro**: EN, JA, ZH, FR, ES, IT, PT, HI. **Spark-TTS**: EN, ZH. **Dia, Sesame CSM**: EN only — [mlx-audio README](https://github.com/Blaizzy/mlx-audio)
- **Vietnamese-native: VieNeu-TTS v3 Turbo** (Phạm Nguyễn Ngọc Bảo): trained from scratch, codec MOSS-Audio-Tokenizer-Nano, phonemizer sea-g2p, 48 kHz, "10,000+ hours of bilingual training" (not broken down per version); v4 is proprietary API-only; no WER published — [GitHub pnnbao97/VieNeu-TTS](https://github.com/pnnbao97/VieNeu-TTS)
- **F5-TTS-Vietnamese-ViVoice**: ~1,000 h (Vi-Voice, VLSP 2021-2023), CC-BY-NC-SA-4.0 (non-commercial) — [ModelScope](https://www.modelscope.cn/models/AI-ModelScope/F5-TTS-Vietnamese-ViVoice)

### Inferences
- The strongest officially multilingual Vietnamese candidates for this channel are Higgs TTS 3 (best evidenced Vietnamese quality tier + richest tags) and VoxCPM2 (Apache-2.0, Mac support, but no Vietnamese-specific numbers and no non-verbal tags).
- "Vietnamese supported" in 30+ language models usually comes from a small multilingual slice (VoxCPM2: 560k h shared across ~28 non-ZH/EN languages), so Southern-accent quality is unknown and must be tested by ear.

### Gaps
- No primary source fetched for: Orpheus multilingual, Dia2, MOSS-TTSD, Kyutai TTS, Step-Audio, Llasa, Zonos (mlx-audio lists "ZONOS3-Mini"), MiniMax open releases, OmniVoice ("646+ languages" per mlx-audio, Vietnamese not checked). Assumed English/Chinese-centric but not verified.
- No independent (non-vendor) Vietnamese WER/MOS comparison found for any multilingual model.
- No source states per-language Vietnamese training hours for any multilingual model.
- No source on Southern vs Northern Vietnamese accent for VoxCPM2, Higgs TTS 3 or MOSS-TTS.

## 2. Expressive control (tags, instructions, emotion reference)

### Takeaway
Higgs TTS 3 is the closest to ElevenLabs v3/v4-style tags (21 emotion tags, style tags incl. whispering/shouting, SFX like laughter/sigh/cough). Fish S2 has free-form bracket tags (`[laugh]`, `[whispers]`) but a non-commercial license. VoxCPM2 has natural-language voice design/style prefixes but no documented non-verbal tags. VieNeu v3 Turbo has three experimental Vietnamese tags.

### Cited Findings
- Higgs TTS 3 uses inline `<|category:value|>` tags: 21 emotion tags (e.g. `<|emotion:amusement|>`), style (singing, shouting, whispering), SFX (cough, laughter, sigh, sneeze...) paired with onomatopoeia (`<|sfx:laughter|>Haha`), prosody (speed, pitch, pauses, delivery level) — [HF bosonai/higgs-tts-3-4b](https://huggingface.co/bosonai/higgs-tts-3-4b)
- VoxCPM2: voice design by parenthesised description before the text, e.g. `"(A young woman, gentle and sweet voice)Hello..."`; style control with cloning, e.g. `"(slightly faster, cheerful tone)..."`; no non-verbal tags documented — [GitHub OpenBMB/VoxCPM](https://github.com/OpenBMB/VoxCPM); [VoxCPM2 docs](https://voxcpm.readthedocs.io/en/latest/models/voxcpm2.html)
- Fish S2: free-form bracket instructions at word/phrase level, examples `[laugh]`, `[whispers]`, `[whisper in small voice]`, `[professional broadcast tone]`, `[pitch up]`; no fixed list — [Fish S2 word-level control blog](https://fish.audio/blog/fish-audio-s2-fine-grained-ai-voice-control-at-the-word-level/)
- Fish/OpenAudio S1: parenthesis markers — emotion `(angry) (sad) (excited) (surprised) (sarcastic) (joyful)`, tone `(whispering) (shouting) (soft tone)`, events `(laughing) (sighing) (sobbing)` — [OpenAudio S1 blog](https://openaudio.com/blogs/s1)
- VieNeu-TTS v3 Turbo: experimental inline tags `[cười]` (chuckle), `[thở dài]` (sigh), `[hắng giọng]` (clear throat) — [GitHub pnnbao97/VieNeu-TTS](https://github.com/pnnbao97/VieNeu-TTS)
- Qwen3-TTS Vietnamese fine-tune card does not say whether instruction/emotion control survives fine-tuning — [HF beyoru/Qwen3-TTS-12Hz-1.7B-Vi](https://huggingface.co/beyoru/Qwen3-TTS-12Hz-1.7B-Vi)

### Inferences
- Tag sets are trained mostly on English/Chinese data; whether `<|sfx:laughter|>` or `[laugh]` renders naturally inside Vietnamese text is untested in every source. A short A/B per tag in Vietnamese is required before relying on it.
- For a cloned narrator (owner's Vy voice), Higgs TTS 3's zero-shot cloning + tags, or VoxCPM2's cloning + style prefix, are the two paths that combine identity with emotion.

### Gaps
- No source on emotion-reference-audio control (IndexTTS2-style) for Vietnamese.
- No evidence on whether tags work on Vietnamese for Higgs TTS 3 or Fish S2.

## 3. Code-switching (English names in Vietnamese sentences)

### Takeaway
Little hard evidence. VieNeu v3 Turbo is described as bilingual (Nano is weaker, Vietnamese-accented English); Qwen3-TTS-Vi keeps English intact in isolation but mixed sentences are not evaluated. Multilingual models (VoxCPM2, Higgs TTS 3) say text needs no language tags, but no mixed Vi-En test is published.

### Cited Findings
- VieNeu v3 Turbo listed as bilingual; v3 Nano weaker on English and En-Vi code-switched text, English words get a Vietnamese accent — [GitHub pnnbao97/VieNeu-TTS](https://github.com/pnnbao97/VieNeu-TTS)
- VoxCPM2: text can be entered directly without language tags — [OpenBMB guide](https://openbmb.cn/docs/en/guides/voxcpm/voxcpm-2)
- Qwen3-TTS-Vi: English CER 0.000 on both paths; no mixed Vietnamese-English evaluation — [HF beyoru/Qwen3-TTS-12Hz-1.7B-Vi](https://huggingface.co/beyoru/Qwen3-TTS-12Hz-1.7B-Vi)
- Higgs TTS 3: accent selection works through the reference audio — [Boson docs](https://docs.boson.ai/models/higgs-tts/languages)

### Inferences
- Multilingual LLM-based models trained on both languages are the most likely to read "Steel Ball Run" in English inside a Vietnamese line, but the channel's existing phonetic-spelling rule (voice-tuning.md) may still be needed.

### Gaps
- No published code-switching benchmark for any candidate in Vietnamese.

## 4. Fine-tuning / LoRA with 1-2 h of single-speaker data

### Takeaway
VoxCPM2 (official LoRA + full SFT scripts, WebUI, "5-10 minutes" minimum) and VieNeu v3 Turbo (official LoRA, 10-30 min, ~6 GB GPU) have the clearest official paths. Higgs TTS 3 has no official fine-tuning docs (18 community finetunes exist). Fish S2 ships fine-tuning code but under a non-commercial license.

### Cited Findings
- VoxCPM2: `scripts/train_voxcpm_finetune.py`, configs `conf/voxcpm_v2/voxcpm_finetune_lora.yaml` and `voxcpm_finetune_all.yaml`, WebUI `lora_ft_webui.py`; "as little as 5–10 minutes" of audio; training GPU not stated; inference ~8 GB VRAM; CUDA ≥12.0 listed — [GitHub OpenBMB/VoxCPM](https://github.com/OpenBMB/VoxCPM)
- VieNeu v3 Turbo: `finetune/prepare_dataset.py`, `finetune/train_lora.py`, `finetune/make_voice.py`; 10-30 min clean single-speaker audio; ~6 GB GPU; only a few million params trained — [GitHub pnnbao97/VieNeu-TTS](https://github.com/pnnbao97/VieNeu-TTS)
- Higgs TTS 3: no official fine-tuning section; 18 community finetunes listed; license restricts fine-tuning for resale — [HF bosonai/higgs-tts-3-4b](https://huggingface.co/bosonai/higgs-tts-3-4b)
- Fish S2: weights, fine-tuning code and streaming engine released under Fish Audio Research License — [Fish blog](https://fish.audio/blog/fish-audio-open-sources-s2/)
- VibeVoice Vietnamese LoRA recipe: LoRA on LLM backbone + full fine-tune of diffusion head — [HF nmcuong/VibeVoice-Vietnamese-LoRA](https://huggingface.co/nmcuong/VibeVoice-Vietnamese-LoRA)

### Inferences
- 1-2 h of owner audio is well above the stated minimums for VoxCPM2 and VieNeu; training would likely run on the owner's Windows laptop GPU (previous Vy/Jian LoRAs were trained there), with inference on the Mac.

### Gaps
- No stated training VRAM for VoxCPM2 LoRA or Higgs TTS 3.
- No evidence whether LoRA fine-tuning preserves VoxCPM2 style control or Higgs tags.

## 5. Apple Silicon (M4 16 GB) inference

### Takeaway
VoxCPM2 is the best-supported on Mac (MPS in official code, mlx-audio bf16/8-bit/4-bit, llama.cpp-omni GGUF with Metal, ANE port) but a measured RTF of ~1.76 on M4 Pro via llama.cpp Q8_0 means slower than real time. Higgs Audio v2 and v3 are in mlx-audio; Qwen3-TTS, MOSS-TTS, Chatterbox, Fish Drama 3 too. CosyVoice, IndexTTS, Orpheus, Llasa, VibeVoice TTS are not in mlx-audio.

### Cited Findings
- VoxCPM2: `--device auto` uses MPS; official llama.cpp-omni GGUF (CPU/Metal/CUDA/Vulkan); community VoxCPM.cpp, VoxCPM-ONNX, VoxCPMANE (Apple Neural Engine), voxcpm_rs; RTF ~0.30 PyTorch / ~0.13 Nano-vLLM on RTX 4090; **~1.76 via llama.cpp-omni Q8_0 on Apple M4 Pro/Metal** — [GitHub OpenBMB/VoxCPM](https://github.com/OpenBMB/VoxCPM)
- mlx-audio TTS list includes VoxCPM2 (bf16/8-bit/4-bit), Higgs Audio v2 (q8, q6), Higgs Audio v3, Qwen3-TTS (8-bit example), MOSS-TTS, MOSS-TTS-Nano, Fish Audio Drama 3 (4-bit), Chatterbox, Kokoro, Spark, Dia, CSM, OmniVoice; not CosyVoice, Orpheus, IndexTTS, Llasa; VibeVoice only as ASR — [mlx-audio README](https://github.com/Blaizzy/mlx-audio)
- VieNeu v3 Turbo: no MPS mention; macOS via torch-free CPU install; CPU RTF 0.55-0.62 fp32 / 0.35-0.37 int8 on an i5 12th gen (not Mac) — [GitHub pnnbao97/VieNeu-TTS](https://github.com/pnnbao97/VieNeu-TTS)
- Higgs TTS 3 card: 5B params BF16, no VRAM or Apple Silicon notes; throughput tested on 1× H100 — [HF bosonai/higgs-tts-3-4b](https://huggingface.co/bosonai/higgs-tts-3-4b)

### Inferences
- A 4-5B model (Higgs TTS 3) in BF16 needs ~10 GB for weights alone; on a 16 GB M4 it likely needs a quantized MLX build. Offline batch narration does not need real time, so RTF >1 is acceptable for YouTube production.

### Gaps
- No measured RTF on base M4 16 GB for any candidate; no confirmation that Higgs Audio v3 in mlx-audio is the 4B TTS 3 checkpoint or which quantizations exist.

## 6. License for monetised YouTube use

### Takeaway
Commercially clean: VoxCPM2 (Apache-2.0 code + weights), MOSS-TTS family (Apache-2.0), Qwen3-TTS-Vi fine-tune (Apache-2.0), Chatterbox (MIT, but Vietnamese unusable). Higgs TTS 3 is non-commercial except an explicit Creator Use Grant that allows monetised videos with attribution to Boson AI. Fish S2/S1 and F5-TTS-Vietnamese are non-commercial. VieNeu code is Apache-2.0 but weight license was not stated on the README.

### Cited Findings
- VoxCPM: code and weights Apache-2.0, "free for commercial use" — [GitHub OpenBMB/VoxCPM](https://github.com/OpenBMB/VoxCPM)
- Higgs TTS 3: Boson Higgs TTS 3 Research and Non-Commercial License; Creator Use Grant lets creators "make and monetize podcasts, videos, and social posts for free", covering ad-supported, sponsored and subscription channels; requires credit to Boson AI's Higgs Audio in the audio or prominently in the description; product/API embedding needs a commercial license — [HF bosonai/higgs-tts-3-4b](https://huggingface.co/bosonai/higgs-tts-3-4b)
- MOSS-TTS family: Apache-2.0 — [GitHub OpenMOSS/MOSS-TTS](https://github.com/OpenMOSS/MOSS-TTS)
- Fish S2: Fish Audio Research License, commercial use needs a separate license — [Fish: what we mean by open source](https://fish.audio/blog/what-we-mean-by-open-source-for-s2/)
- Chatterbox: MIT — [Chatterbox-TTS-Server issue #77](https://github.com/devnen/Chatterbox-TTS-Server/issues/77)
- Qwen3-TTS-12Hz-1.7B-Vi: Apache-2.0 inherited from base — [HF card](https://huggingface.co/beyoru/Qwen3-TTS-12Hz-1.7B-Vi)
- F5-TTS-Vietnamese-ViVoice: CC-BY-NC-SA-4.0 — [ModelScope](https://www.modelscope.cn/models/AI-ModelScope/F5-TTS-Vietnamese-ViVoice)
- VieNeu: code Apache-2.0; weight license not stated on README — [GitHub pnnbao97/VieNeu-TTS](https://github.com/pnnbao97/VieNeu-TTS)

### Inferences
- Shortlist for the owner's Vietnamese narrator, ranked by evidence: (1) Higgs TTS 3 for expressiveness + documented Vietnamese quality tier, usable on a monetised channel under the Creator Use Grant with a description credit; (2) VoxCPM2 for an Apache-2.0, Mac-friendly, LoRA-able base with instruction-style control but no laugh/sigh tags; (3) MOSS-TTS v1.5 as an Apache-2.0 alternative needing evaluation; (4) VieNeu v3 Turbo (already related to the owner's current Vy LoRA pipeline) for native Vietnamese with three experimental tags. None is proven to match ElevenLabs-level expressiveness in Vietnamese; all need an ear test.

### Gaps
- VieNeu v3 Turbo weight license (check HF model card).
- Exact text of the Higgs Creator Use Grant beyond the card summary (e.g. whether channels that also sell products count).
- Licenses for MOSS-TTS individual checkpoints, Fun-CosyVoice 3.5, Dia2, OmniVoice not checked.
