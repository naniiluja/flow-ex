# Vietnamese-native open TTS / voice-cloning models (as of 2026-11-15)

Scope: every Vietnamese-focused open model found, compared on architecture, data, accents, metrics, code-switching, expressiveness, fine-tuning, Apple Silicon and licence, for a monetised YouTube channel already using VieNeu-TTS v3 Turbo + a LoRA of a Southern female voice ("Vy").

Overall method caveat: almost every number below comes from the authors' own README/model card (marketing). I found NO independent benchmark comparing these Vietnamese models against each other in 2026. The only peer-reviewed Vietnamese zero-shot TTS paper found (ACL 2025, PhoAudiobook) compares VALL-E, VoiceCraft and XTTS-v2, not the community fine-tunes.

## 1. Which Vietnamese-specific models exist, and their architecture / data / accents / metrics

### Takeaway
VieNeu-TTS v3 Turbo is the only actively maintained, commercially licensed (Apache-2.0), Vietnamese-first model with Southern preset voices, a LoRA recipe and a torch-free CPU path; every other candidate is either non-commercial (F5 fine-tunes by hynt/EraX, viXTTS, Vi-SparkTTS, viet-tts, valtec-tts), small-data (ZaloPay F5, 200 h), or undocumented (VietVoice-TTS, CosyVoice2/Orpheus community fine-tunes). No model publishes WER/CER/MOS/SIM numbers.

### Cited Findings

**VieNeu-TTS family (Phạm Nguyễn Ngọc Bảo, pnnbao97 / pnnbao-ump)**
- v3 Turbo is "designed and trained from scratch" (not a fine-tune), ~0.1B params, codec MOSS-Audio-Tokenizer-Nano at 48 kHz, phonemizer sea-g2p; formats PyTorch/ONNX/GGUF; ~10,000 h English-Vietnamese training (no per-language split) — [HF model card](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo); [GitHub](https://github.com/pnnbao97/VieNeu-TTS)
- Version table: v1 (Vietnamese only, deprecated), v2 / v2-CPU / v2-Turbo (bilingual, deprecated; v1/v2 used the neucodec codec), v3 Turbo (current open-source, default in SDK), v3 Nano (preview, 48M-param flow-matching, ONNX, 24 kHz), v3 full "coming soon", v4 proprietary API only (vieneu.io) — [GitHub](https://github.com/pnnbao97/VieNeu-TTS)
- Earlier VieNeu-TTS (v1 era) was described as fine-tuned from NeuTTS Air, 24 kHz, with Southern reference voices (Nguyên, Sơn, Vĩnh, Đoan) — [HF older README](https://huggingface.co/pnnbao-ump/VieNeu-TTS/resolve/403c54c36a6f9eea062a638cb9980f5e713e5110/README.md?download=true) (older info)
- A VieNeu-TTS-0.3B variant (trained on a 1,000 h dataset, edge/CPU) is listed on ModelScope, dated around June 2026 — [ModelScope](https://www.modelscope.cn/models/AI-ModelScope/VieNeu-TTS-0.3B)
- v3 Turbo presets: GitHub README lists 25 voices — Northern 8, Central 2, Southern 8 (Adam, Thái Sơn, Thục Đoan, Minh Triết, Mỹ Duyên, Đức Trí, Kim Thanh, Thùy Dung) plus editors' picks — [GitHub](https://github.com/pnnbao97/VieNeu-TTS); the HF card lists 23 (13 N, 8 S, 2 C), default "Minh Quân"; roster differs across SDK versions (3.3.0 had 20, default "Adam") — [HF card](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo). Sources conflict on count; pin the SDK version.
- Metrics: speed only. GPU RTX 3060: RTF 0.011–0.02 batched, 0.10 single sentence, TTFA ~115 ms; CPU (i5 12th gen) Turbo fp32 RTF 0.55–0.62, int8 0.35–0.37; Nano 0.11–0.22. No WER/CER/MOS/SIM published; HF card has only a five-star "Quality" rating with no method — [GitHub](https://github.com/pnnbao97/VieNeu-TTS); [HF card](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo)
- ~2.19 million downloads in the last month (popularity signal, not quality) — [HF card](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo)

**F5-TTS Vietnamese fine-tunes**
- hynt/F5-TTS-Vietnamese-ViVoice: F5-TTS (flow-matching DiT) fine-tuned on ~1,000 h (viVoice + VLSP 2021/2022/2023); weights CC-BY-NC-SA-4.0; a "100h" variant also exists (demo Space) — [HF](https://huggingface.co/hynt/F5-TTS-Vietnamese-ViVoice); [Space](https://huggingface.co/spaces/hynt/F5-TTS-Vietnamese-100h)
- Code repo nguyenthienhy/F5-TTS-Vietnamese is MIT (code only), 176 stars; author's view: ~100 h is enough for specific voices, ~1,000 h for broad cloning; no metrics, accents not mentioned — [GitHub](https://github.com/nguyenthienhy/F5-TTS-Vietnamese)
- EraX-Smile (Female-F5-V1.0, UnixSex-F5): F5-TTS fine-tuned on "over 2,700,000 Vietnamese-only samples" incl. a 1,000 h private set; ~12 epochs, ~1 week training; licence cc-by-nc-4.0 (base pretrained on Emilia, BY-NC); a separate commercial model "trained from scratch" is available by contacting EraX; gated repo; no metrics, no accent info — [HF EraX-Smile-UnixSex-F5](https://huggingface.co/erax-ai/EraX-Smile-UnixSex-F5); [HF Female](https://huggingface.co/erax-ai/EraX-Smile-Female-F5-V1.0)
- zalopay/vietnamese-tts: F5-TTS fine-tune (dim 1024, depth 22, Vocos vocoder, 32 NFE), >200 h public data + YouTube, CC-BY-4.0, model card itself says "Limited support for different accents or dialects", may struggle with uncommon words/names, "duplicated voice may occur" — [HF](https://huggingface.co/zalopay/vietnamese-tts)

**XTTS-v2 Vietnamese**
- capleaf/viXTTS: XTTS-v2.0.3 with tokenizer extended to Vietnamese, trained on viVoice (~1,017 h, 887,772 clips from 186 YouTube channels); 24 kHz, 6 s reference; graduation thesis (Thinh Le, FPT University HCMC); poor on sentences under 10 words ("odd trailing sounds"); incompatible with stock Coqui TTS library; licence Coqui Public Model License — [HF model](https://huggingface.co/capleaf/viXTTS); [viVoice dataset](https://huggingface.co/datasets/capleaf/viVoice)

**Fine-tunes of other open families**
- DragonLineageAI/Vi-SparkTTS-0.5B: Spark-TTS trained on viVoice, voice cloning from prompt audio, CUDA example, cc-by-nc-nd-4.0, no metrics, ~110 downloads/month — [HF](https://huggingface.co/DragonLineageAI/Vi-SparkTTS-0.5B)
- Orpheus: toandev/Orpheus-3B-TTS-Vietnamese and tranhuyHoang/orpheus-tts-finetune-vietnamese exist (details not shown in search) — [HF toandev](https://huggingface.co/toandev/Orpheus-3B-TTS-Vietnamese); [HF tranhuyHoang](https://huggingface.co/tranhuyHoang/orpheus-tts-finetune-vietnamese/tree/main)
- CosyVoice 2: o6Dool/CosyVoice2-VN-Finetune and o6Dool/CossyVoice2_vietnamese_fintune (community, ~May 2025) — [HF 1](https://huggingface.co/o6Dool/CosyVoice2-VN-Finetune); [HF 2](https://huggingface.co/o6Dool/CossyVoice2_vietnamese_fintune)
- dangvansam/viet-tts: borrows CosyVoice code, 24 built-in voices (some named after celebrities/characters e.g. "son-tung-mtp", "doremon"), trained on an "in-the-wild dataset"; code Apache-2.0 but weights CC BY-NC; Linux/CUDA only, macOS "coming soon"; collection updated Sep 2025 — [HF](https://huggingface.co/dangvansam/viet-tts)

**Other 2026 Vietnamese releases**
- valtec-tts (tronghieuit, README updated April 2026): non-autoregressive pipeline — speaker encoder (512-d), style encoder (128-d), Vietnamese phonemizer, prosody predictor (F0/energy), FiLM vocoder; 74.8M params zero-shot; 5 built-in voices (3 Northern, 2 Southern: SF, SM); CPU RTF 0.24–0.48; training data not disclosed; no quality metrics; CC BY-NC 4.0 — [GitHub](https://github.com/tronghieuit/valtec-tts)
- VietVoice-TTS (nguyenvulebinh): ONNX-based library; controls for gender, area (northern/southern/central), style group (story/news/audiobook/interview/review) and 7 emotions; code MIT, model/data licence not stated, architecture and data not described, 4 commits — [GitHub](https://github.com/nguyenvulebinh/VietVoice-TTS)

**Big Vietnamese companies**
- VinAI: no open TTS weights found (released PhoWhisper ASR, VinAI Translate) — [PhoWhisper](https://github.com/VinAIResearch/PhoWhisper)
- Viettel: only a commercial TTS service found — [Viettel AI](https://viettelai.vn/en/chuyen-giong-noi)
- VinAI-affiliated research: PhoAudiobook, 941 h curated Vietnamese audiobook data, ACL 2025, compares VALL-E, VoiceCraft, XTTS-v2; paper text licensed CC BY-NC-ND 4.0; dataset licence not shown on abstract page — [arXiv 2506.01322](https://arxiv.org/abs/2506.01322)
- FPT: only the student thesis viXTTS found (above); no corporate open release found.

### Inferences
- For a channel already on VieNeu v3 Turbo, no Vietnamese-native open model is a clear quality upgrade on paper; the alternatives are mostly older (2024–2025) F5/XTTS fine-tunes trained on the same ~1,000 h viVoice/VLSP pool.
- F5-based Vietnamese models (hynt, EraX, ZaloPay) share an architecture that needs a reference transcript and ~10–12 s reference audio; they are zero-shot cloners, not expressive engines.
- Southern coverage: only VieNeu (8 Southern presets), valtec-tts (2), VietVoice-TTS (an "area" flag) explicitly claim it; F5 fine-tunes inherit whatever accent the reference clip has.

### Gaps
- No WER/CER/MOS/SIM for any of these models from authors or third parties; no head-to-head listening test found.
- Training hours for VieNeu v3 Turbo's Vietnamese share, valtec-tts, VietVoice-TTS, Vi-SparkTTS, Orpheus/CosyVoice fine-tunes unknown.
- Could not open GitHub issues for VieNeu to find user-reported failures (search returned none).
- Release dates: v3 Turbo exact date not stated (README references September 2026 benchmarks; SDK v3.7.1 current).

## 2. Code-switching: English words inside Vietnamese, read the Vietnamese way

### Takeaway
Only VieNeu (v2 and v3 Turbo) claims bilingual En-Vi code-switching, and only as a marketing line with no examples or metrics; v3 Nano is explicitly worse at it. No other Vietnamese model documents code-switching. Whether English words come out "as Vietnamese people say them" vs native English is not documented anywhere.

### Cited Findings
- v3 Turbo card: "seamless bilingual (En–Vi) code-switching", but no examples or metrics on the page — [HF card](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo)
- v3 Nano has "noticeably lower quality" on English and En-Vi text; English words come out Vietnamese-accented and less stable — [GitHub](https://github.com/pnnbao97/VieNeu-TTS)
- v2 was positioned for "Podcast, En-Vi CS" — [GitHub](https://github.com/pnnbao97/VieNeu-TTS)
- Third-party app pages repeat the code-switching claim without testing it — [VieNeuTTSApp](https://github.com/NguyenSiTrung/VieNeuTTSApp); [ai-tldr](https://ai-tldr.dev/tools/vieneu-tts/)
- hynt F5, ZaloPay F5, viXTTS, Vi-SparkTTS, viet-tts, valtec-tts, VietVoice-TTS: code-switching not mentioned on their cards — [hynt](https://github.com/nguyenthienhy/F5-TTS-Vietnamese); [ZaloPay](https://huggingface.co/zalopay/vietnamese-tts); [viXTTS](https://huggingface.co/capleaf/viXTTS); [Vi-SparkTTS](https://huggingface.co/DragonLineageAI/Vi-SparkTTS-0.5B); [valtec](https://github.com/tronghieuit/valtec-tts)
- ZaloPay card warns of trouble with "uncommon words or names" — [HF](https://huggingface.co/zalopay/vietnamese-tts)
- viXTTS keeps XTTS-v2's 18-language tokenizer (English included) but was fine-tuned only on Vietnamese; other-language quality "untested" — [HF](https://huggingface.co/capleaf/viXTTS)

### Inferences
- VieNeu v3 Turbo uses a phonemizer (sea-g2p) and 10k h bilingual data, so English words are likely phonemized as English; a LoRA trained on 100% Vietnamese Vy data may shift English words toward Vietnamese accent. This is a hypothesis, to be verified by an A/B listen with the owner.
- The existing workflow of phonetic respelling ("sờ tiu bo răn") remains the only documented-safe path for character/Stand names on every model.

### Gaps
- No demo, issue or paper found measuring En-Vi code-switching quality for any Vietnamese model.

## 3. Expressiveness: emotion control, non-verbal tags, fillers, prosody vs ElevenLabs

### Takeaway
Expressive control is thin: VieNeu v3 Turbo has three experimental Vietnamese-named tags ([cười], [thở dài], [hắng giọng]) and temperature as the only expressiveness knob; VietVoice-TTS claims 7 emotion labels (undocumented model); F5/XTTS/valtec models only copy emotion from the reference clip. Nothing found compares any of them to ElevenLabs.

### Cited Findings
- VieNeu v3 Turbo tags `[cười]` (chuckle), `[thở dài]` (sigh), `[hắng giọng]` (clear throat), marked experimental; Nano also supports them; `style` argument deprecated and ignored — [GitHub](https://github.com/pnnbao97/VieNeu-TTS); [HF card](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo)
- Temperature ~0.8 most stable; higher adds expressiveness but reduces stability — [HF card](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo)
- VietVoice-TTS `--emotion`: neutral, serious, monotone, sad, surprised, happy, angry; plus style groups story/news/audiobook/interview/review — [GitHub](https://github.com/nguyenvulebinh/VietVoice-TTS)
- valtec-tts transfers "intonation, rhythm, emotion from reference voice", but advises against references with "extreme emotion/shouting" — [GitHub](https://github.com/tronghieuit/valtec-tts)
- EraX, hynt F5, ZaloPay, Vi-SparkTTS: emotion not mentioned — [EraX](https://huggingface.co/erax-ai/EraX-Smile-UnixSex-F5); [ZaloPay](https://huggingface.co/zalopay/vietnamese-tts); [Vi-SparkTTS](https://huggingface.co/DragonLineageAI/Vi-SparkTTS-0.5B)
- Emotional Vietnamese TTS data is starting to appear: quangdung/emotion-tts-vietnamese (~135k text rows) — [HF dataset](https://huggingface.co/datasets/quangdung/emotion-tts-vietnamese)

### Inferences
- For a fine-tuned Vy LoRA, emotion will mostly come from (a) the emotional range present in the training clips and (b) choosing an emotional reference clip for zero-shot F5-type models. This matches the project's own finding that post-hoc Praat pitch work sounds fake (voice-tuning.md).
- No Vietnamese open model supports fillers (ừm, à) as tags; they can only be written as text and depend on the model reading them naturally.

### Gaps
- No independent MOS/prosody comparison with ElevenLabs for any Vietnamese model.
- Whether [cười]/[thở dài] still work after a LoRA merge is undocumented.

## 4. Fine-tuning on 1-2 hours of one speaker

### Takeaway
VieNeu v3 Turbo has the clearest single-speaker LoRA recipe (10–30 min clean audio, ~6 GB CUDA GPU, rank 16, 3 epochs); 1-2 h is more than its recommended minimum. F5 Vietnamese has a full fine-tune script (author says ~100 h for a specific voice — far above 1-2 h). Nothing documents fine-tuning on Apple Silicon; all recipes assume CUDA.

### Cited Findings
- VieNeu LoRA: one speaker, 10–30 min clean audio (100–300 different sentences), clips 3–15 s with exact transcripts; default rank 16/alpha 32, lr 2e-4, 3 epochs, effective batch 16, bf16; ~6 GB VRAM; `--grad-checkpoint` to save VRAM; rank 32 or `--target all` (adds LoRA to acoustic decoder, needs more data) for harder voices; watch `acc_cb0` (should start 0.2–0.4 and rise); stop when eval loss stops falling (overfit risk) — [finetune README](https://github.com/pnnbao97/VieNeu-TTS/blob/main/finetune/README.md)
- VieNeu training requires a CUDA GPU; MPS not mentioned; training time not given — [finetune README](https://github.com/pnnbao97/VieNeu-TTS/blob/main/finetune/README.md)
- Only v3 Turbo is covered by the LoRA recipe (SDK v3.7+) — [finetune README](https://github.com/pnnbao97/VieNeu-TTS/blob/main/finetune/README.md); [HF card](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo)
- F5-TTS-Vietnamese: steps = prepare transcripts, add missing vocab, expand embedding, extract features, `bash fine_tuning.sh`; PyTorch 2.4 + CUDA 12.4 example; no VRAM figure; author: ~100 h for a specific voice — [GitHub](https://github.com/nguyenthienhy/F5-TTS-Vietnamese)
- EraX fine-tune took about a week (multi-speaker, 2.7M samples) — [HF](https://huggingface.co/erax-ai/EraX-Smile-UnixSex-F5)
- Vi-SparkTTS links a training repo; no recipe details on card — [HF](https://huggingface.co/DragonLineageAI/Vi-SparkTTS-0.5B)
- valtec-tts: no fine-tuning; zero-shot only, speaker embeddings can be blended — [GitHub](https://github.com/tronghieuit/valtec-tts)

### Inferences
- With 1-2 h of Vy, the owner already exceeds VieNeu's LoRA minimum; gains would come from more varied/expressive sentences rather than more hours. Training must run on the Windows laptop (CUDA) or a cloud GPU, not the M4.
- An F5 Vietnamese single-speaker fine-tune on 1-2 h is possible technically but the author's own guidance (100 h) suggests weak results, and the hynt/EraX bases are non-commercial anyway.

### Gaps
- No published training time or quality-vs-hours curve for VieNeu LoRA.

## 5. Apple Silicon (M4, 16 GB) inference

### Takeaway
VieNeu v3 Turbo/Nano have the only documented Mac path: torch-free ONNX Runtime on CPU, which the authors say is faster than MPS/PyTorch on Apple Silicon; no published M-series speed numbers. Other models are CUDA-first or Linux-only; none documents MLX.

### Cited Findings
- VieNeu: macOS via `uv sync` (torch-free ONNX); card says this path is faster than the MPS/PyTorch build on Apple Silicon; dedicated Mac installer "coming in an upcoming release" — [HF card](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo); [GitHub](https://github.com/pnnbao97/VieNeu-TTS)
- VieNeu int8 requires VNNI (x86 AVX-VNNI/AVX-512 VNNI); on CPUs without it int8 can produce garbled audio — [GitHub](https://github.com/pnnbao97/VieNeu-TTS)
- Published CPU numbers are for Intel i5 12th gen (fp32 RTF 0.55–0.62), not Apple Silicon — [GitHub](https://github.com/pnnbao97/VieNeu-TTS)
- Nano: ~282 MB download, ONNX, torch-free — [GitHub](https://github.com/pnnbao97/VieNeu-TTS)
- valtec-tts: CPU zero-shot RTF 0.24–0.48 (CPU model unstated), Docker works on macOS, Linux recommended for phonemization quality — [GitHub](https://github.com/tronghieuit/valtec-tts)
- VietVoice-TTS: ONNX Runtime CPU extra exists; Mac not mentioned — [GitHub](https://github.com/nguyenvulebinh/VietVoice-TTS)
- viet-tts: Linux-only installer, macOS "coming soon" — [HF](https://huggingface.co/dangvansam/viet-tts)
- F5-TTS-Vietnamese / Vi-SparkTTS examples are CUDA — [F5 repo](https://github.com/nguyenthienhy/F5-TTS-Vietnamese); [Vi-SparkTTS](https://huggingface.co/DragonLineageAI/Vi-SparkTTS-0.5B)

### Inferences
- Apple M4 lacks x86 VNNI, so VieNeu int8 ONNX is likely unsupported/unsafe on the M4; fp32 ONNX is the expected path. (Inference from the VNNI requirement; not tested.)
- The project's own notes say the Vy LoRA runs on MPS with `batch_size=1` to avoid NaN (voice-tuning.md) — this local experience is more reliable than any published claim.
- F5-family models generally run under PyTorch MPS in the upstream F5-TTS project, but no Vietnamese fine-tune documents it.

### Gaps
- No published Apple Silicon RTF for any Vietnamese model; no MLX port found.

## 6. Licence for monetised YouTube (model + dataset)

### Takeaway
Commercially usable: VieNeu v3 Turbo (Apache-2.0, explicitly covers weights and generated audio) and ZaloPay F5 (CC-BY-4.0, attribution). Non-commercial: hynt F5 (CC-BY-NC-SA), EraX (CC-BY-NC; commercial model on request), Vi-SparkTTS (CC-BY-NC-ND), viet-tts weights (CC BY-NC), valtec-tts (CC BY-NC). viXTTS is under the Coqui Public Model License. Dataset provenance (viVoice scraped from 186 YouTube channels) is a shared risk.

### Cited Findings
- VieNeu: Apache-2.0 covering weights, ONNX exports, configs, tokenizers and preset-voice assets; preset voices and generated audio may be used commercially; speakers consented; training dataset VieNeu-TTS-10k-ENVI is gated; cloning others is user's responsibility — [HF card](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo)
- v4 kept proprietary over voice-cloning misuse concerns — [GitHub](https://github.com/pnnbao97/VieNeu-TTS); [ai-tldr](https://ai-tldr.dev/tools/vieneu-tts/)
- hynt F5 weights CC-BY-NC-SA-4.0 (code MIT) — [HF](https://huggingface.co/hynt/F5-TTS-Vietnamese-ViVoice); [GitHub](https://github.com/nguyenthienhy/F5-TTS-Vietnamese)
- EraX cc-by-nc-4.0; base trained on Emilia (BY-NC) — [HF](https://huggingface.co/erax-ai/EraX-Smile-UnixSex-F5)
- ZaloPay CC-BY-4.0, data = public Vietnamese + YouTube audio — [HF](https://huggingface.co/zalopay/vietnamese-tts)
- viXTTS: "coqui-public-model-license" (CPML); dataset viVoice from 186 YouTube channels — [HF](https://huggingface.co/capleaf/viXTTS); [viVoice](https://huggingface.co/datasets/capleaf/viVoice)
- Vi-SparkTTS cc-by-nc-nd-4.0 — [HF](https://huggingface.co/DragonLineageAI/Vi-SparkTTS-0.5B)
- viet-tts weights CC BY-NC; built-in voices include celebrity/character names — [HF](https://huggingface.co/dangvansam/viet-tts)
- valtec-tts CC BY-NC 4.0, commercial use needs written permission — [GitHub](https://github.com/tronghieuit/valtec-tts)
- VietVoice-TTS: code MIT, model/data licence not stated — [GitHub](https://github.com/nguyenvulebinh/VietVoice-TTS)

### Inferences
- CPML is generally understood as a non-commercial licence, and Coqui (the licensor) shut down in early 2024, so a commercial licence for XTTS-derived weights is likely unobtainable — I did not fetch coqui.ai/cpml in this session; verify before relying on it.
- ZaloPay's CC-BY-4.0 still rests on YouTube-sourced audio; the licence on weights does not clean the data provenance.
- For a monetised channel, the practical shortlist is VieNeu v3 Turbo (current) and possibly ZaloPay F5 or EraX's on-request commercial model as complements.

### Gaps
- Full CPML text not checked; PhoAudiobook dataset licence not confirmed; licences for toandev Orpheus-VN and o6Dool CosyVoice2-VN not checked (Orpheus base is Llama-derived; CosyVoice2 is Apache-2.0 upstream — unverified for these fine-tunes).
