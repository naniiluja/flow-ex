# Open-weight TTS / voice-cloning models approaching ElevenLabs (state as of 10 Nov 2026)

Scope: non-Vietnamese-origin open models a solo YouTube creator could run on a Mac mini M4 16 GB or fine-tune. Research done 2026-11-10 with WebSearch/WebFetch plus `gh api repos/<repo>` for stars and last push. Several facts come from third-party write-ups; these are marked. Leaderboard Elo values drift daily; scores from different arenas (AA Provider Voice, AA Controlled Voice, HF TTS Arena V2) use different scales and must not be compared with each other.

## 1. Which open models rank closest to ElevenLabs on blind leaderboards / benchmarks?

### Takeaway
The open-weight frontier moved a lot in 2026: Fish Audio Drama 3 (Oct 2026, Elo ~1271) now sits close to the top closed models on Artificial Analysis' Provider Voice arena (Eleven v4 ~1321, Eleven v3 ~1174), i.e. it beats Eleven v3 and trails Eleven v4 by ~50 Elo. Behind it: Breeze TTS 2, Ant Group Ming-3.0-tts, Gradium Phonon, Fish S2 Pro, StepFun Step-Audio-EditX, Mistral Voxtral TTS. The 2025-era names the brief lists (Chatterbox, Kokoro, Zonos, VibeVoice, XTTS) are now mid/low tier. For Vietnamese specifically, Boson AI's Higgs TTS 3 (Higgs Audio V3) is the top open model.

### Cited Findings
- Artificial Analysis (AA) Provider Voice arena, open-weights view (snapshot undated, newest entries Oct 2026): 1 Fish Audio Drama 3 1271±17 (1,672 samples, Oct 2026); 2 Fish Drama 3 Preview 1239±13; 3 BreezeBlue Breeze TTS 2 1228±13 (Aug 2026); 4 Ant Group Ming-3.0-tts 1185±13 (Oct 2026); 5 Gradium Phonon 31M (English) 1114±14; 6 Fish Audio S2 Pro 1106±11 (Mar 2026); 7 StepFun Step Audio EditX 1098±12; 8 Mistral Voxtral TTS 1092±12 (Mar 2026); 9 NVIDIA Magpie-Multilingual 357M 1063±12; 10 Kokoro 82M v1.0 1062±11; 11 Maya1 1047; 12 OpenAudio S1 Mini 1043±20; 13 Higgs Audio V3 TTS 1037±12 (Jun 2026); 14 Chatterbox 1021±11; 15 Zonos-v0.1 1000 (anchor); 17 VibeVoice 1.5B 954±14; 18 XTTS v2 915±15; 19 StyleTTS 2 889 — [AA open-weights leaderboard](https://artificialanalysis.ai/text-to-speech/leaderboard/provider-voice/open-weights)
- ElevenLabs on the same AA Provider Voice arena: Eleven v4 #1 at 1321±18, Eleven v3 Conversational 1203±14, Eleven v3 1174±11 (undated tracker); on 29 Sep 2026 Eleven v4 was #1 at 1,319, Cartesia Sonic 3.6 1,276, Gemini 3.8 Flash TTS 1,267 — [search summary of AA / trackers](https://artificialanalysis.ai/text-to-speech/leaderboard); [pandanpc tracker](https://pandanpc.com/leaderboard/text-to-speech) (aggregator, treat as secondary)
- Earlier history: ~May 2026 Fish S2 Pro was the top open model at 1123 (15 open of 82 models); Aug 25 2026 AA posted Breeze TTS 2 overtook S2 Pro by 90 Elo — [AA leaderboard](https://artificialanalysis.ai/text-to-speech/leaderboard); [AA on X](https://x.com/ArtificialAnlys/status/2092399623839326550)
- AA Controlled Voice arena (all models cloned onto the same 8 voices, launched July 2026): at launch Cartesia Sonic 3.5 1,122, Eleven v3 1,088; best open S2 Pro 1,034, Voxtral 1,024, Chatterbox 930. Live page later: Eleven v3 #13 at 1076±11. On 20 Oct 2026 Ming-3.0-tts became #1 open model there (Elo 1,069) and #1 on AA Pronunciation Robustness (93.2%), "level with Fish Drama 3 Preview and ahead of Eleven v4" — [Wes Roth summarizing AA](https://x.com/WesRoth/status/2075248621797384271); [AA Controlled Voice](https://artificialanalysis.ai/text-to-speech/leaderboard/controlled-voice); [AA on X (Ming)](https://x.com/ArtificialAnlys/status/2112389514404462613)
- AA Multilingual arenas (≈Sep 2026, 9 languages incl. Vietnamese): Higgs Audio V3 TTS is the top open-weights model in 4 of 9 languages: Hindi, German, Portuguese and **Vietnamese**; Eleven v3 family is top-3 in 7 of 9 languages — [AA on X](https://x.com/ArtificialAnlys/status/2102490340678856997)
- HF TTS Arena V2: as of 10 Oct 2026 Chatterbox is the highest-ranked clearly open model, only #28 of 39 at 1481, Kokoro #29 1478 (marked retired); most newer open models are not on that arena — [yaps.ai, 10 Oct 2026](https://www.yaps.ai/blog/best-local-tts-models)
- Open models are under-represented on arenas: only 16 of 92 AA models were open-weights on 30 Sep 2026. HF launched an objective Open TTS Leaderboard (WER/CER via Qwen3-ASR, WavLM speaker SIM, RTFx on H200). Named leaders: English Kokoro-82M, Supertone supertonic-3, fishaudio/s2-pro; multilingual k2-fsa/OmniVoice, s2-pro, Fun-CosyVoice3-0.5B-2512; cloning bosonai/higgs-tts-3-4b and openbmb/VoxCPM2; streaming kyutai/pocket-tts. No naturalness/MOS metric — [HF blog, 30 Sep 2026](https://huggingface.co/blog/open-tts-leaderboard)
- Vendor benchmark (Seed-TTS eval), Fun-CosyVoice3-0.5B-2512 (Dec 2025): test-zh CER 1.21 / SIM 78.0, test-en WER 2.24 / SIM 71.8, test-hard CER 6.71; RL variant zh 0.81, en 1.68; vs CosyVoice2 1.45/2.57, F5-TTS 1.52/2.00 (SIM 74.1/64.7), closed Seed-TTS 1.12/2.25 (SIM 79.6/76.2) — [HF model card](https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512)
- VoxCPM2 vendor test: Vietnamese WER 1.56% vs 5.56% for Fish S2 Pro (developers' internal test) — [VoxCPM2 model card](https://huggingface.co/openbmb/VoxCPM2); [summary](https://localaimaster.com/blog/voxcpm2-apache-licence-voice-cloning)
- Mistral claims Voxtral TTS is preferred over ElevenLabs 68% of the time (vendor/third-party review claim) — [texttolab review](https://texttolab.com/blog/voxtral-tts-review)

### Inferences
- "Approaches ElevenLabs" in Nov 2026 realistically means Fish Drama 3, Breeze TTS 2, Ming-3.0-tts; S2 Pro / Voxtral / Step-Audio-EditX are roughly Eleven v3-minus-80 Elo. Kokoro remains an outlier: 82M params yet ~Elo 1062.
- None of the arena numbers are for Vietnamese except the AA multilingual board, where Higgs TTS 3 is the best open option; for this channel's Vietnamese narration Higgs TTS 3 and VoxCPM2 are the most relevant candidates.

### Gaps
- No November-2026-dated AA snapshot; numbers above are Sep–Oct 2026.
- Could not retrieve the AA Vietnamese-language board's actual Elo numbers or where Vbee/ElevenLabs sit in Vietnamese.
- No MOS numbers found for most new 2026 models (Drama 3, Ming, Breeze) on a common test set.

## 2. Licences: code vs weights, and which are safe for a monetized YouTube channel

### Takeaway
Clean commercial (permissive code AND weights): Ming-3.0-tts (MIT), VoxCPM2 (Apache-2.0), Fun-CosyVoice3 (Apache-2.0), Qwen3-TTS (Apache-2.0), Chatterbox (MIT), Kokoro (Apache-2.0), Dia (Apache-2.0), Higgs Audio v2 repo (Apache-2.0), Orpheus (Apache, Llama-3.2 base terms apply), Zonos, Spark-TTS, MegaTTS3 (Apache per GitHub). Conditionally OK for this channel: Fish Audio Drama 3 (Community License, free commercial under US$500k/yr revenue + "Built with Fish Audio"), Higgs TTS 3 (non-commercial BUT a Creator Use Grant explicitly allows monetized videos with credit to "Boson AI's Higgs Audio"), Kyutai Pocket TTS (CC BY 4.0, attribution). NOT safe: Breeze TTS 2 weights, Voxtral TTS (CC BY-NC), Fish S2 Pro / OpenAudio (research licence), OmniVoice weights (CC-BY-NC), F5-TTS weights (CC-BY-NC), XTTS-v2 (Coqui Public Model Licence), IndexTTS-2/2.5 (bilibili model licence).

### Cited Findings
- Fish Audio Drama 3 (released 13 Oct 2026; 35B MoE, ~3B active, int4 quant in repo): code + weights under Fish Audio Community License v1.0: free for research/non-commercial, and free commercial use if you and affiliates earn < US$500,000/yr; above that, or to offer it as a TTS/cloning API, needs a licence. Forbids cloning a real person without consent, removing watermarks, training other speech models on outputs; must show "Built with Fish Audio". HF metadata tag still said "fish-audio-research-license" (inconsistency reported 15 Oct). S2 stays under Fish Audio Research License — [MarkTechPost](https://www.marktechpost.com/2026/10/14/fish-audio-drama-3-open-weight-tts-model/); [HF fishaudio/drama-3](https://huggingface.co/fishaudio/drama-3); [Fish blog](https://fish.audio/blog/fish-audio-drama-3/)
- Fish Audio S2 Pro: Fish Audio Research License — no commercial use without separate licence — [yaps.ai](https://www.yaps.ai/blog/best-local-tts-models)
- Breeze TTS 2 (weights 2026-08-25, 3B, ~7.7 GB): code Apache-2.0, weights under BreezeBlue Research and Non-Commercial License; self-hosted outputs not commercial; open weights only en + zh (hosted multilingual model covers vi) — [HF card](https://huggingface.co/BreezeBlue/Breeze-TTS-2); [creativeaishow](http://creativeaishow.com/breeze-tts-2-the-free-1-open-weights-ai-voice-model-and-the-license-that-blocks-paid-work/); [Breeze docs](https://docs.breezeblue.ai/concepts/multilingual)
- Ming-3.0-tts-0.5B (inclusionAI / Ant Group, 20 Oct 2026, dense on Qwen2.5-0.5B; also 7.9B MoE "tiny" ~1.3B active): MIT, commercial use allowed; 44.1 kHz; languages zh, en, de, es, fr, ko, ja + Sichuanese/Cantonese (no Vietnamese) — [AA on X](https://x.com/ArtificialAnlys/status/2113380805552857591); [artrealmai](https://artrealmai.com/article/ming-3-0-tts-open-voice-design-0-5b-mit)
- Higgs TTS 3 (= Higgs Audio v3 TTS 4B, Qwen3-4B backbone, 100+ languages): Boson Research and Non-Commercial License, but Creator Use Grant (Section II-A, added 9 Jul 2026) lets creators make and monetize podcasts, videos and social posts for free if they credit "Boson AI's Higgs Audio" in audio or prominently in text; other commercial use (APIs, products) needs a licence; Vietnamese is in its top tier "WER/CER under 5 — production-quality". Older GitHub repo boson-ai/higgs-audio (v2) is Apache-2.0 but that does not cover v3 weights — [HF bosonai/higgs-tts-3-4b](https://huggingface.co/bosonai/higgs-tts-3-4b); [localaimaster](https://localaimaster.com/blog/higgs-tts-3-licence-and-vram)
- VoxCPM2 (OpenBMB, Apr 2026, 2B, 48 kHz, 30 languages incl. Vietnamese, Thai, Khmer, Lao, Burmese, Indonesian...): Apache-2.0, commercial, no attribution clause, no revenue cap; ~8 GB VRAM; 5–10 s clip cloning; quality varies by language — [HF card](https://huggingface.co/openbmb/VoxCPM2); [localaimaster](https://localaimaster.com/blog/voxcpm2-apache-licence-voice-cloning)
- Voxtral TTS (Voxtral-4B-TTS-2603, Mar 2026): weights CC BY-NC 4.0, only 20 preset voices in open release, 9 languages (en, fr, de, es, nl, pt, it, hi, ar), self-host via vLLM-Omni needs ≥16 GB GPU; Voxtral 3 TTS (20 Oct 2026) has no weights — [Mistral](https://mistral.ai/fr/news/voxtral-tts); [KDnuggets](https://www.kdnuggets.com/open-weight-text-to-speach-with-voxtral-tts)
- OmniVoice (k2-fsa / Xiaomi, arXiv 2604.00688, Apr 2026, 646 languages, 581k h): code Apache-2.0, pretrained weights CC-BY-NC (Emilia training data) — [HF k2-fsa/OmniVoice](https://huggingface.co/k2-fsa/OmniVoice); [GitHub](https://github.com/k2-fsa/OmniVoice); [arXiv](https://arxiv.org/html/2604.00688v1)
- Fun-CosyVoice3-0.5B-2512: Apache-2.0; 9 languages (zh, en, ja, ko, de, es, fr, it, ru) + 18 Chinese dialects; Vietnamese not listed — [HF card](https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512)
- Per-model licence table checked 10 Oct 2026: Kokoro Apache-2.0 (yes); Supertonic 3 code MIT, model OpenRAIL-M (yes with use restrictions); Chatterbox MIT (yes; Turbo English, Multilingual 23 langs); Qwen3-TTS Apache-2.0 (yes, 10 langs); Kyutai Pocket TTS CC BY 4.0 (yes with attribution, 6 langs); Piper engine GPL-3.0, voices vary; Orpheus Apache-2.0 on card but Llama 3.2 3B base → check Meta terms; IndexTTS-2.5 bilibili Model Use License → treat as non-commercial; Dia/Dia2 Apache-2.0; XTTS-v2 Coqui Public Model License (non-commercial); F5-TTS code MIT, weights CC BY-NC (non-commercial) — [yaps.ai, 10 Oct 2026](https://www.yaps.ai/blog/best-local-tts-models)
- VibeVoice: code MIT; Microsoft removed the long-form TTS code from the official repo on 5 Sep 2025 after misuse; 1.5B weights still on HF, 7B weights removed (community mirrors exist); community fork vibevoice-community/VibeVoice keeps code — [VibeVoice guide](https://localaimaster.com/blog/vibevoice-local-setup-guide); [HN thread](https://news.ycombinator.com/item?id=47933236)
- GitHub repo licence field (gh api, 2026-11-10): MIT — F5-TTS, Chatterbox, VibeVoice, Amphion (MaskGCT), mlx-audio; Apache-2.0 — CosyVoice, Higgs Audio (v2 repo), Orpheus, Kokoro, Dia, CSM, Zonos, Spark-TTS, MegaTTS3, Kyutai DSM, Qwen3-TTS, Step-Audio-EditX, LuxTTS; NOASSERTION (custom) — fish-speech, index-tts, LLaSA_training, neutts; MPL-2.0 — coqui TTS / idiap fork — `gh api repos/<owner>/<repo>` (run by researcher)

### Inferences
- For a small Vietnamese YouTube channel (revenue far below US$500k), Fish Drama 3 and Higgs TTS 3 are both legally usable for monetized video if their attribution conditions are met ("Built with Fish Audio" / credit Boson AI's Higgs Audio in description). VoxCPM2 is the cleanest licence that also lists Vietnamese.
- A permissive GitHub code licence says nothing about the weights (OmniVoice, F5-TTS, Breeze, Higgs v3 all show this split); always read the HF model card.
- Voice-cloning clauses (consent required) in Fish, Higgs, and most cards matter: cloning a real anime voice actor or celebrity would breach them; cloning the owner's own voice or a licensed/consented voice is fine.

### Gaps
- Did not personally read the full licence texts of MegaTTS3 weights, Spark-TTS weights, Zonos weights, LLaSA, Step-Audio-EditX, Kyutai TTS 1.6B — only GitHub repo licence fields.
- Whether Fish Drama 3's HF metadata/licence inconsistency was fixed after 15 Oct 2026 is unconfirmed.

## 3. Long-form narration (10+ min) without drift or stutter

### Takeaway
Only VibeVoice was designed for single-pass long form (up to 90 min, 4 speakers) and its official code is withdrawn. Every other model is used by sentence/paragraph chunking (often with streaming), so smooth long narration depends on the chunking/stitching pipeline more than the model. Evidence on drift/stutter over 10+ minutes for the 2026 models is thin.

### Cited Findings
- VibeVoice-TTS-1.5B synthesized up to 90 minutes, 4 speakers, in one pass using a 7.5 Hz acoustic tokenizer; ICLR 2026 oral — [localaimaster VibeVoice](https://localaimaster.com/blog/vibevoice-local-setup-guide); [repo explainer](https://repo-explainer.com/microsoft/VibeVoice)
- VibeVoice 1.5B scores only 954 Elo on AA (below Zonos anchor) — [AA open-weights](https://artificialanalysis.ai/text-to-speech/leaderboard/provider-voice/open-weights)
- CosyVoice 3 offers "Bi-Streaming" (text-in/audio-out) with latency as low as 150 ms; card says nothing about long-form — [HF card](https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512)
- HF Open TTS Leaderboard singles out kyutai/pocket-tts for streaming on GPU and CPU — [HF blog](https://huggingface.co/blog/open-tts-leaderboard)
- Fish Drama 3 supports word-level editing (re-generate single words) — [explainx](https://explainx.ai/blog/fish-audio-drama-3-open-weights-35b-a3b-word-level-editing-how-to-run-2026); Higgs TTS 3 has inline emotion/style/prosody control tokens — [HF card](https://huggingface.co/bosonai/higgs-tts-3-4b)

### Inferences
- For this project, the existing approach (one TTS pass per paragraph, whisper per paragraph, declick at joins — see `voice-tuning.md`) transfers to any local model; word-level editing (Drama 3) or step-audio-editx style editing would help fix a single misread word without regenerating a paragraph.
- Autoregressive LLM-based TTS (Higgs, Fish, Orpheus, Llasa) are known in community reports to occasionally repeat/skip words on long inputs, which is why chunking is standard — not verified with a citation here.

### Gaps
- No published, controlled 10-minute drift/stutter test found for Drama 3, Higgs TTS 3, VoxCPM2 or Ming-3.0.
- Timbre consistency across chunks with zero-shot cloning (same reference each chunk) not quantified anywhere found.

## 4. Hardware: Mac mini M4 16 GB inference, speed, fine-tuning

### Takeaway
The 16 GB M4 can run the small/medium models (Kokoro, Chatterbox, Ming-3.0 0.5B, VoxCPM2 2B, CosyVoice3 0.5B, Qwen3-TTS, Higgs TTS 3 4B quantized) via PyTorch MPS or mlx-audio, but most LLM-style cloners run slower than real time on M4 (IndexTTS-2 ~0.1x, F5 ≤0.1x, Qwen3-TTS 0.2x, Chatterbox Turbo ~1.1x). Fish Drama 3 (35B MoE) is a poor fit for 16 GB even quantized (unverified). Fine-tuning realistically needs a rented NVIDIA GPU.

### Cited Findings
- Measured on Apple M4 (yaps.ai, 10 Oct 2026; multiples of real time, >1 = faster than real time): Kokoro 13.8x (M4 GPU, needs MPS fallback flag); Supertonic 3 4.2x (CPU, ONNX); Chatterbox Turbo 1.1x (M4 GPU), Chatterbox Nano ~3x on 8 CPU cores; Qwen3-TTS Base 0.2x; Pocket TTS 8.8x on M4 CPU; Piper 33.5x; IndexTTS-2 0.1x; F5-TTS ≤0.1x — [yaps.ai](https://www.yaps.ai/blog/best-local-tts-models)
- mlx-audio (Apple Silicon MLX library; repo now Neywa-Labs/mlx-audio, 8,223 stars, pushed 2026-11-10) supports: Kokoro, Qwen3-TTS (cloning), Higgs Audio v3 (100 langs, cloning), Fish Audio Drama 3 (83 langs, cloning), OmniVoice (646+ langs), VoxCPM2 (30 langs, cloning), Ming-3.0 TTS dense + tiny, Voxtral TTS, Chatterbox (23 langs), CSM, Dia, Spark, Phonon, MOSS-TTS (31 langs), Higgs Audio v2, KittenTTS, Soprano and others; no published speed numbers — [mlx-audio GitHub](https://github.com/Blaizzy/mlx-audio); [mlx-audio Higgs v3 page](https://blaizzy.github.io/mlx-audio/models/tts/higgs_audio_v3/)
- OmniVoice has a C++/GGML port (omnivoice.cpp, MIT) running on CPU, CUDA, Metal, Vulkan — [omnivoice.cpp](https://github.com/ServeurpersoCom/omnivoice.cpp)
- VoxCPM2 needs ~8 GB VRAM — [localaimaster](https://localaimaster.com/blog/voxcpm2-apache-licence-voice-cloning); Voxtral self-host needs ≥16 GB GPU — [insiderllm](https://insiderllm.com/guides/mistral-voxtral-tts-local-voice-ai/); Breeze TTS 2 weights ~7.7 GB — [mindstudio](https://www.mindstudio.ai/blog/breeze-tts-2-open-weight-model)
- Drama 3: 35B total / ~3B active MoE with an int4 quant in the repo — [MarkTechPost](https://www.marktechpost.com/2026/10/14/fish-audio-drama-3-open-weight-tts-model/)
- HF Open TTS Leaderboard measures RTFx on an H200 GPU, i.e. reference speed numbers are datacenter GPUs — [HF blog](https://huggingface.co/blog/open-tts-leaderboard)
- F5-TTS RTF 0.0394 on an L20 GPU — [yaps.ai](https://www.yaps.ai/blog/best-local-tts-models)

### Inferences
- A 35B MoE at int4 is ~17-18 GB of weights (35e9 × 0.5 byte), above a 16 GB Mac's usable memory; Drama 3 probably needs the Fish API or a rented ≥24 GB GPU. This is arithmetic, not a measured result.
- Offline narration (not real-time) tolerates 0.1-0.5x RTF: a 10-min script at 0.2x takes ~50 min on the M4, acceptable for overnight batch but slow for A/B iteration.
- Fine-tuning a 0.5B-4B TTS (LoRA or full) on 16 GB unified memory via MPS is impractical; typical community practice is a rented 24-80 GB NVIDIA card (RTX 4090 / A100 / H100). Hours depend on data size — no authoritative figure found.

### Gaps
- No measured M4 RTF for Higgs TTS 3, VoxCPM2, Ming-3.0, Drama 3 in mlx-audio.
- No source found with concrete GPU-hour figures for fine-tuning VoxCPM2 / Higgs / CosyVoice3 on a new voice or language (e.g. Vietnamese). Should be checked in each repo's fine-tune docs.

## 5. Maintenance: GitHub stars and last push (gh api, 2026-11-10)

### Takeaway
Actively maintained (push in Oct–Nov 2026): F5-TTS, fish-speech (Drama 3), Chatterbox, VibeVoice (ASR side), idiap coqui fork, mlx-audio. Stale (no push since 2025): Zonos (Mar 2025), Spark-TTS (Apr 2025), CSM (May 2025), Kokoro (Aug 2025), Dia (Nov 2025), Orpheus (Dec 2025); original coqui-ai/TTS dead since Aug 2024.

### Cited Findings
Researcher-run `gh api repos/<owner>/<repo>` on 2026-11-10 (stars / last push / repo licence):
- microsoft/VibeVoice 56,899 / 2026-10-08 / MIT
- coqui-ai/TTS (XTTS-v2) 46,198 / 2024-08-16 / MPL-2.0; idiap/coqui-ai-TTS fork 2,351 / 2026-10-24 / MPL-2.0
- fishaudio/fish-speech 33,643 / 2026-11-02 / custom
- resemble-ai/chatterbox 27,719 / 2026-11-04 / MIT
- index-tts/index-tts 25,009 / 2026-09-29 / custom
- FunAudioLLM/CosyVoice (now redirects to QwenAudio/CosyVoice) 24,346 / 2026-05-25 / Apache-2.0
- nari-labs/dia 19,407 / 2025-11-19 / Apache-2.0
- SWivid/F5-TTS (also hosts E2-TTS) 15,548 / 2026-11-03 / MIT
- SesameAILabs/csm 14,747 / 2025-05-27 / Apache-2.0
- QwenLM/Qwen3-TTS 14,315 / 2026-03-17 / Apache-2.0
- SparkAudio/Spark-TTS 10,989 / 2025-04-09 / Apache-2.0
- open-mmlab/Amphion (MaskGCT) 10,335 / 2026-03-25 / MIT
- hexgrad/kokoro 10,017 / 2025-08-06 / Apache-2.0
- boson-ai/higgs-audio 8,381 / 2026-06-05 / Apache-2.0 (v2 code)
- Neywa-Labs/mlx-audio (was Blaizzy) 8,223 / 2026-11-10 / MIT
- Zyphra/Zonos 7,239 / 2025-03-05 / Apache-2.0
- canopyai/Orpheus-TTS 6,399 / 2025-12-05 / Apache-2.0
- neuphonic/neutts 6,340 / 2026-07-30 / custom
- bytedance/MegaTTS3 6,114 / 2026-06-15 / Apache-2.0
- ysharma3501/LuxTTS 5,549 / 2026-06-05 / Apache-2.0
- kyutai-labs/delayed-streams-modeling (Kyutai TTS) 3,051 / 2026-01-26 / Apache-2.0
- stepfun-ai/Step-Audio-EditX 998 / 2026-04-09 / Apache-2.0
- zhenye234/LLaSA_training 658 / 2026-01-21 / custom

### Inferences
- Shortlist for this channel (Vietnamese narration, monetized, Mac M4 16 GB): (1) Higgs TTS 3 4B — top open model for Vietnamese on AA, creator grant allows monetized videos with credit, mlx-audio support; (2) VoxCPM2 2B — Apache-2.0, Vietnamese listed with low vendor WER, ~8 GB; (3) Fish Drama 3 — highest overall Elo, commercial free under US$500k, but likely too big for 16 GB and Vietnamese quality unverified. Ming-3.0, CosyVoice3, Chatterbox, Kokoro, Voxtral do not list Vietnamese.
- Models listing Vietnamese among languages (found): Higgs TTS 3, VoxCPM2, OmniVoice (646 langs, weights NC), Breeze TTS 2 hosted only (not open weights). Fish Drama 3 lists 83 languages but I did not confirm vi.

### Gaps
- Repos for Ming-3.0-tts (inclusionAI/Ming-3.0-tts), VoxCPM, OmniVoice, Breeze TTS 2 GitHub were not queried for stars (budget).
- E2-TTS has no separate repo (lives in F5-TTS); MaskGCT lives in Amphion; Llasa weights licence (likely CC-BY-NC, from Emilia) not confirmed.
- Chatterbox Multilingual's 23-language list not re-verified for Vietnamese (from memory it does not include vi — unconfirmed).
- No Vietnamese listening comparison of any of these against Vbee or ElevenLabs was found; the user's own A/B by ear (per voice-tuning.md) is still the deciding test.
