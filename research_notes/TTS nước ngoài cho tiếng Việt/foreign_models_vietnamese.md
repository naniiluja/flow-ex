# Foreign TTS models/APIs for Vietnamese beyond the earlier report (state as of 2026-11-10)

Scope: candidates NOT covered earlier (ElevenLabs, Chirp 3 HD, Gemini Flash TTS, Fish Audio, Breeze, Ming, Voxtral, Chatterbox, VibeVoice, Higgs, VoxCPM2, VieNeu, viXTTS excluded). GitHub stars/licenses pulled with `gh api` on 2026-11-10; HF license fields pulled from the HF API the same day.

## 1. Which candidates actually speak Vietnamese (and is there a Southern voice)?

### Takeaway
Only a handful of the listed foreign candidates officially support Vietnamese: OmniVoice (open, Apache-2.0, ~8,482 h of Vietnamese training data), MiniMax Speech 2.8 (API), Cartesia Sonic 3.6 (API), Inworld Realtime TTS-2 (API, "experimental" tier), Azure (vi-VN, incl. a new MAI-Voice-2-Flash HD voice) and OpenAI gpt-4o-mini-tts (secondhand claim). CosyVoice 3, IndexTTS-2/2.5, Qwen3-TTS, Spark-TTS, Kokoro (official), Sesame CSM, Hume Octave and Amazon Polly do NOT support Vietnamese officially; Vietnamese exists only through community fine-tunes (F5-TTS, ZipVoice, Kokoro, IndexTTS2, Spark, Orpheus). No source documents a named Southern-accent preset in any foreign product; a Southern voice would have to come from zero-shot cloning of a Southern reference clip.

### Cited Findings
**Open models with official Vietnamese**
- OmniVoice (k2-fsa, released 2026-03-31, paper arXiv:2604.00688): zero-shot TTS for 600+ languages, base model Qwen3-0.6B; its `docs/languages.md` lists row 607 "Vietnamese | vi | vie | 8481.98" (hours of training data). GitHub 16,440 stars, repo license Apache-2.0 — [GitHub k2-fsa/OmniVoice](https://github.com/k2-fsa/OmniVoice); [languages.md](https://github.com/k2-fsa/OmniVoice/blob/master/docs/languages.md); [DEV article](https://dev.to/sangrokjung/omnivoice-open-source-tts-with-600-languages-and-zero-shot-voice-cloning-1mpn)
- OmniVoice README: voice cloning is "the most stable mode"; voice design is trained on Chinese/English only and "may produce unstable results for some low-resource languages" — [GitHub README](https://github.com/k2-fsa/OmniVoice)
- HF model k2-fsa/OmniVoice: ~3.5M downloads; the model card has NO license field in its YAML (only the GitHub repo states Apache-2.0) — [HF k2-fsa/OmniVoice](https://huggingface.co/k2-fsa/OmniVoice)

**Open models WITHOUT Vietnamese (official)**
- Fun-CosyVoice3-0.5B-2512: HF card languages zh, en, fr, es, ja, ko, it, ru, de; license apache-2.0. Repo moved to QwenAudio/CosyVoice (24,347 stars, Apache-2.0). No Vietnamese fine-tune found on HF search "cosyvoice vietnamese" — [HF Fun-CosyVoice3](https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512); [GitHub](https://github.com/FunAudioLLM/CosyVoice)
- IndexTTS-2.5 (released 2026-08-10) supports Chinese, English, Japanese, Spanish, Arabic; IndexTTS-2 is zh/en. Code+weights under the "bilibili Model Use License Agreement" (GitHub shows NOASSERTION), 25,009 stars — [GitHub index-tts](https://github.com/index-tts/index-tts)
- Qwen3-TTS covers 10 languages (zh, en, ja, ko, de, fr, ru, pt, es, it), no Vietnamese; Apache-2.0, 14,317 stars — [GitHub QwenLM/Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS)
- Spark-TTS-0.5B: languages en, zh; weights CC-BY-NC-SA-4.0 (code Apache-2.0); last push 2025-04 — [HF](https://huggingface.co/SparkAudio/Spark-TTS-0.5B); [GitHub](https://github.com/SparkAudio/Spark-TTS)
- Kokoro-82M official: card language "en"; mlx-audio lists Kokoro as EN, JA, ZH, FR, ES, IT, PT, HI (no VI) — [HF hexgrad/Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M); [mlx-audio README](https://github.com/Blaizzy/mlx-audio)
- Sesame CSM: English only per mlx-audio model table — [mlx-audio README](https://github.com/Blaizzy/mlx-audio)
- F5-TTS base: official weights trained on zh/en; HF SWivid/F5-TTS weights CC-BY-NC-4.0, code MIT (15,548 stars) — [HF SWivid/F5-TTS](https://huggingface.co/SWivid/F5-TTS)

**Community Vietnamese fine-tunes (on HF, 2026-11-10)**
- hynt/F5-TTS-Vietnamese-ViVoice: F5-TTS Base fine-tuned on 1,000 h (ViVoice + VLSP 2021-2023), 8,083 downloads/59 likes, updated 2026-09-27, CC-BY-NC-SA-4.0 "Non-commercial research use only"; text normalized to lowercase — [HF card](https://huggingface.co/hynt/F5-TTS-Vietnamese-ViVoice)
- hynt/ZipVoice-Vietnamese-2500h: ZipVoice (123M, flow matching) fine-tuned on 2,500 h (PhoAudioBook, ViVoice, UEH), CC-BY-NC-SA-4.0, non-commercial; an MLX port exists (mlx-community/zipvoice-vietnamese, no license field) — [HF card](https://huggingface.co/hynt/ZipVoice-Vietnamese-2500h); [MLX port](https://huggingface.co/mlx-community/zipvoice-vietnamese)
- zalopay/vietnamese-tts: F5-TTS fine-tune, 200+ h "public Vietnamese Voice and Youtube", card license CC-BY-4.0; card admits "Limited support for different accents or dialects", "Duplicated voice may occur"; last update 2025-04 — [HF card](https://huggingface.co/zalopay/vietnamese-tts)
- contextboxai/Kokoro-Vietnamese: Kokoro fine-tune with PyTorch + ONNX export and several voicepacks (e.g. `diem_trinh`), Vietnamese G2P via `vig2p`, Apache-2.0, 23,981 downloads, updated 2026-06-27 — [HF card](https://huggingface.co/contextboxai/Kokoro-Vietnamese)
- dinhthuan/index-tts-2-vietnamese: IndexTTS2 adapted to Vietnamese, zero-shot cloning from ≤15 s prompt; card tag says Apache-2.0 but the card itself warns "Commercial use requires permission from IndexTTS authors" (base weights are bilibili-licensed) — [HF card](https://huggingface.co/dinhthuan/index-tts-2-vietnamese)
- Smaller/unproven: huyvux3005/spark-tts-vietnamese (5 h data, 33 downloads); Orpheus Vietnamese fine-tunes all ≤10 downloads (wizbyrt, nguyenhh3305, toandev); multilingual-tts/F5-TTS-OpenBible-Vietnamese (CC-BY-SA-4.0, Bible-reading data) — [HF search](https://huggingface.co/models?search=vietnamese%20tts)
- danhtran2mind/Vi-F5-TTS (MIT) says its small vin100h dataset "can result in suboptimal audio quality, particularly in capturing varied intonations, accents" — [GitHub](https://github.com/danhtran2mind/Vi-F5-TTS) (via search snippet)

**APIs**
- MiniMax speech-2.8-hd / turbo: 40 languages, Vietnamese included (`language_boost: "Vietnamese"`) — [WaveSpeed docs](https://wavespeed.ai/docs/docs-api/minimax/minimax-speech-2.8-hd); [MiniMax CN docs](https://platform.minimaxi.com/docs/guides/speech-t2a-websocket); Replicate says 32 languages — [Replicate](https://replicate.com/minimax/speech-2.8-hd)
- Cartesia: "Sonic 3.6 speaks 44 languages", Vietnamese (`vi`) listed; snapshot `sonic-3.6-2026-08-27` stable — [Cartesia docs](https://docs.cartesia.ai/build-with-cartesia/tts-models/latest)
- Inworld Realtime TTS-2 (GA 2026-08-31): Vietnamese is Tier 2 / "experimental"; production languages are 15 (en, zh, ja, ko, ru, it, es, pt, fr, de, pl, nl, hi, he, ar); text normalization only in 12 of 94 languages — [Inworld docs](https://docs.inworld.ai/tts/capabilities/multilingual); [Replicate](https://replicate.com/inworld/realtime-tts-2); [Cekura](https://www.cekura.ai/blogs/top-multilingual-tts-voice-ai-platforms)
- Azure vi-VN voices: `vi-VN-HoaiMyNeural` (F), `vi-VN-NamMinhNeural` (M), and new `vi-VN-Linh:MAI-Voice-2-Flash` (F, "Neural HD Flash"); no vi-VN styles. Professional voice fine-tuning for vi-VN supports "HD voice, Neural voice, Multi-style voice" (no cross-lingual, no "custom voice lite") — [Microsoft Learn language support](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support?tabs=tts)
- OpenAI gpt-4o-mini-tts: Vietnamese claimed via OpenAI TTS guide (secondhand: Gate.AI) — [Gate.AI](https://gate.ai/blog/gpt-4o-mini-tts-openai-specs-pricing-api-use-cases); [OpenAI model page](https://developers.openai.com/api/docs/models/gpt-4o-mini-tts)
- Amazon Polly: Vietnamese absent from the supported-languages table (all engines) — [AWS Polly docs](https://docs.aws.amazon.com/polly/latest/dg/supported-languages.html)
- Hume Octave 2: 11 languages (en, ja, ko, es, fr, pt, it, de, ru, hi, ar), no Vietnamese; Hume announced TTS/EVI API access ends 2026-11-13 — [Hume FAQ](https://dev.hume.ai/voice/docs/text-to-speech-tts/faq); [Cartesia comparison page](https://www.cartesia.ai/vs/elevenlabs-vs-hume)
- PlayHT: acquired by Meta July 2025, API offline, platform closed 2025-12-31 (third-party sources only, no official statement found) — [Rinzara](https://rinzara.com/articles/playht-alternatives-2026); [aitoolspolice](https://aitoolspolice.com/reviews/playht/)

### Inferences
- For local use with commercial-safe weights AND official Vietnamese, OmniVoice is the only new foreign candidate; everything else is either no-Vietnamese or a non-commercial community fine-tune.
- Southern accent: cloning models (OmniVoice, MiniMax, Cartesia IVC, F5/ZipVoice fine-tunes) "keep the accent" of the reference (OmniVoice README), so a clean Southern female reference clip is the path. Azure HoaiMy/Linh accent region was not stated in docs.
- Inworld's "experimental" tier and lack of Vietnamese text normalization make it risky for numbers/dates in Vietnamese.

### Gaps
- No primary source on which Azure/Cartesia/MiniMax stock Vietnamese voices are Southern vs Northern.
- Zonos, MegaTTS3 and Orpheus-multilingual language lists were not re-verified this session (from memory: Zonos en/ja/zh/fr/de; MegaTTS3 zh/en; Orpheus multilingual research release has no vi) — treat as unverified. Orpheus multilingual HF repo is gated (API returned auth error).
- Resemble AI's own Vietnamese support beyond Chatterbox (excluded) was not checked.
- OpenAudio = Fish Audio's brand (excluded earlier); not re-researched.

## 2. Voice cloning / fine-tuning and reference audio

### Takeaway
Zero-shot cloning with a few seconds of reference is standard: OmniVoice 3-10 s, IndexTTS2-vi ≤15 s, F5/ZipVoice needs ref audio + ref transcript; Cartesia instant clone ~10 s (up to 60 s on Sonic 3.6+), with paid "Pro" cloning; Azure professional voice fine-tuning supports vi-VN.

### Cited Findings
- OmniVoice: "Use a 3–10 seconds reference audio clip. Longer audio slows down inference and may degrade cloning quality"; provide matching `ref_text` for stability — [GitHub](https://github.com/k2-fsa/OmniVoice); [mlx-audio README](https://github.com/Blaizzy/mlx-audio)
- F5-TTS-Vietnamese usage needs `--ref_audio` and `--ref_text` (lowercase) — [HF card](https://huggingface.co/hynt/F5-TTS-Vietnamese-ViVoice)
- IndexTTS2-vi: "≤15 s speaker prompt WAV/FLAC (22.05 kHz recommended)"; full fine-tune recipe (SentencePiece tokenizer, GPT fine-tune) included — [HF card](https://huggingface.co/dinhthuan/index-tts-2-vietnamese)
- Cartesia: instant cloning from ~10 s on Pro ($5/mo), Pro Voice Cloning from Startup ($49/mo, 2 slots), Sonic 3.6+ uses up to 60 s to hold accents (third-party) — [eesel](https://www.eesel.ai/blog/cartesia-sonic-3-pricing); [texttolab](https://texttolab.com/blog/cartesia-pricing)
- MiniMax voice clone page requires checking "I confirm that I have all necessary rights and authorization to upload these voice samples" — [MiniMax Voice Clone](https://www.minimax.io/audio/voices-cloning)
- Azure professional voice fine-tuning: vi-VN supported (HD voice / Neural voice / Multi-style) — [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support?tabs=tts)

### Inferences
- The channel's existing approved Vbee voice cannot legally be the cloning reference (it is not the owner's voice); a hired Southern voice actor with a written release, or the owner's own voice, is the clean reference.

### Gaps
- Minimum audio for Azure vi-VN professional voice and MiniMax clone duration not fetched.

## 3. Weight licenses, monetization and cloning terms

### Takeaway
Commercial-safe weights with Vietnamese: OmniVoice (Apache-2.0 per repo, HF card silent), contextboxai Kokoro-Vietnamese (Apache-2.0), zalopay F5 fine-tune (CC-BY-4.0 tag, but it sits on CC-BY-NC F5 base weights and YouTube data — legally murky). The best-quality Vietnamese community fine-tunes (hynt F5 1000h, ZipVoice 2500h) are CC-BY-NC-SA: not usable on a monetized channel. APIs allow commercial use on paid plans but put consent liability on the user.

### Cited Findings
- hynt F5-TTS-Vietnamese and ZipVoice-Vietnamese: CC-BY-NC-SA-4.0, "Non-commercial research use only" — [F5 card](https://huggingface.co/hynt/F5-TTS-Vietnamese-ViVoice); [ZipVoice card](https://huggingface.co/hynt/ZipVoice-Vietnamese-2500h)
- F5-TTS base weights CC-BY-NC-4.0 — [HF SWivid/F5-TTS](https://huggingface.co/SWivid/F5-TTS)
- zalopay/vietnamese-tts tagged CC-BY-4.0, trained on "public Vietnamese Voice and Youtube" — [HF card](https://huggingface.co/zalopay/vietnamese-tts)
- IndexTTS: bilibili Model Use License; Vietnamese adaptation says commercial use requires IndexTTS authors' permission — [GitHub](https://github.com/index-tts/index-tts); [HF card](https://huggingface.co/dinhthuan/index-tts-2-vietnamese)
- Spark-TTS weights CC-BY-NC-SA-4.0 — [HF](https://huggingface.co/SparkAudio/Spark-TTS-0.5B)
- MiniMax: API under Open Platform Terms (effective 2026-03-30) — user retains ownership of input and generated content, MiniMax may use them to improve services; may embed watermarks/identifiers; user must label AI content; general App/Web terms say "personal, non-commercial use only" while paid plans list commercial licenses (conflict noted by the source) — [minimax-ai.chat summary](https://minimax-ai.chat/guide/minimax-voice-cloning-guide/); [MiniMax ToS](https://www.minimax.io/audio/doc/terms-of-service.html); [MiniMax subscribe](https://www.minimax.io/audio/subscribe)
- Cartesia: free plan personal-use only, no cloning; Pro ($5/mo) includes a "Commercial use license"; consent verification "Not stated in docs; terms require permission" — [eesel](https://www.eesel.ai/blog/cartesia-sonic-3-pricing); [Stork](https://www.stork.ai/blog/best-ai-voice-cloning-tools-2026); [MarkTechPost](https://www.marktechpost.com/2026/09/21/best-voice-cloning-apis-in-2026-speaker-similarity-consent-checks-and-price-per-1m-characters/)

### Inferences
- ViVoice (the dataset behind most Vietnamese fine-tunes) is itself scraped YouTube audio; even CC-BY-tagged derivatives carry provenance risk.
- Every API puts the "rights to this voice" burden on the uploader: cloning a voice that is not yours (e.g. a Vbee voice or a YouTuber) breaches all checked terms.

### Gaps
- Cartesia and MiniMax primary ToS text on voice cloning not fetched directly (third-party summaries only).
- OmniVoice HF card has no license field; confirm LICENSE file covers weights.

## 4. Apple Silicon (M4 16 GB) support

### Takeaway
mlx-audio (now under Neywa-Labs/Blaizzy, 8,223 stars, MIT, active 2026-11-10) runs OmniVoice (bf16), Qwen3-TTS, Kokoro, Spark, CSM, Chatterbox on MLX; a ZipVoice-Vietnamese MLX port exists; Kokoro-Vietnamese has an ONNX export for CPU.

### Cited Findings
- mlx-audio model table: OmniVoice "Zero-shot multilingual TTS with voice cloning ... 646+ languages" → `mlx-community/OmniVoice-bf16`; Kokoro, Qwen3-TTS, Spark, CSM, Chatterbox also listed — [mlx-audio README](https://github.com/Blaizzy/mlx-audio)
- mlx-community/zipvoice-vietnamese exists (2026-04-04, 21 downloads, no license field) — [HF](https://huggingface.co/mlx-community/zipvoice-vietnamese)
- Kokoro-Vietnamese ships `kokoro_vi.onnx` with an ONNX Runtime CLI (`--device cpu`) — [HF card](https://huggingface.co/contextboxai/Kokoro-Vietnamese)
- OmniVoice RTF "as low as 0.025" (H100, fp16, 32 steps) — [GitHub](https://github.com/k2-fsa/OmniVoice)
- IndexTTS-2.5 production deployment via vLLM (CUDA-oriented) — [GitHub](https://github.com/index-tts/index-tts)

### Inferences
- OmniVoice (0.6B backbone) should fit easily in 16 GB on MLX; F5/ZipVoice Vietnamese can run via PyTorch MPS or the MLX ZipVoice port.

### Gaps
- No measured RTF on Apple Silicon for OmniVoice-MLX or Vietnamese fine-tunes found.

## 5. Max characters per request and long-form stability

### Takeaway
APIs cap single requests well below a 15-minute script (≈12-15k Vietnamese characters), so chunking is required everywhere except possibly MiniMax async; open flow-matching fine-tunes are trained on 1-30 s clips and must be run sentence-by-sentence.

### Cited Findings
- MiniMax sync: text < 10,000 characters, streaming recommended above 3,000; a third party claims 50K/request (likely async) — [Cloudflare docs](https://developers.cloudflare.com/ai/models/minimax/speech-2.8-hd/); [gradually.ai](https://www.gradually.ai/en/ai-models/minimax-speech-2.8/); [MuleRouter](https://www.mulerouter.ai/models/speech-2-8-hd)
- OpenAI gpt-4o-mini-tts: max 2,000 input tokens; model page shows a "Deprecated" label (unclear what it refers to) — [OpenAI model page](https://developers.openai.com/api/docs/models/gpt-4o-mini-tts)
- hynt F5/ZipVoice Vietnamese: training excluded clips shorter than 1 s or longer than 30 s — [F5 card](https://huggingface.co/hynt/F5-TTS-Vietnamese-ViVoice); [ZipVoice card](https://huggingface.co/hynt/ZipVoice-Vietnamese-2500h)
- zalopay F5: "Duplicated voice may occur", "pronunciation inconsistencies may occur" — [HF card](https://huggingface.co/zalopay/vietnamese-tts)
- OmniVoice has a `duration`/`speed` control per item and batch JSONL generation — [GitHub](https://github.com/k2-fsa/OmniVoice)

### Inferences
- Long-form from any of these = sentence/paragraph chunking + stitching, which reintroduces the seam problem the channel already fixed with one-call Vbee narration (`voice-tuning.md`).

### Gaps
- Cartesia max input length not stated in the docs page fetched; Azure SSML limits not fetched.

## 6. Independent quality evidence for Vietnamese; pricing

### Takeaway
No blind-test leaderboard or paper evaluating Vietnamese for any of these candidates was found; evidence is vendor claims plus HF download counts. Prices: Inworld $25/1M chars, Cartesia ~$37-50/1M, MiniMax HD $100 / Turbo $60 per 1M chars, gpt-4o-mini-tts ≈ $0.015/min.

### Cited Findings
- MiniMax 2.8: $100/1M chars HD, $60 Turbo — [gradually.ai](https://www.gradually.ai/en/ai-models/minimax-speech-2.8/)
- Inworld TTS-2: $25 per million characters (Replicate) — [Replicate](https://replicate.com/inworld/realtime-tts-2)
- Cartesia: 1 credit/char (1.5 with Pro clone); ~$37-50/1M chars; plans $5/$49/$299 — [MarkTechPost](https://www.marktechpost.com/2026/09/21/best-voice-cloning-apis-in-2026-speaker-similarity-consent-checks-and-price-per-1m-characters/); [eesel](https://www.eesel.ai/blog/cartesia-sonic-3-pricing)
- gpt-4o-mini-tts: $0.60/1M text tokens + $12/1M audio tokens ≈ $0.015/min — [Gate.AI](https://gate.ai/blog/gpt-4o-mini-tts-openai-specs-pricing-api-use-cases)
- A search for Reddit comparisons of Vietnamese F5-TTS vs VieNeu vs ZipVoice returned no Reddit threads — (search 2026-11-10, no source)

### Inferences
- Popularity proxy: Kokoro-Vietnamese (~24k downloads) and hynt F5 (~8k) are the most-used community Vietnamese models; OmniVoice's 3.5M downloads are across all languages.
- A 15-minute script (~13k chars) costs roughly $0.33 (Inworld), ~$0.5-0.65 (Cartesia), $0.8-1.3 (MiniMax) per render — cheap enough to A/B by ear.

### Gaps
- No Artificial Analysis / TTS Arena Vietnamese-specific ranking found; no MOS/WER for Vietnamese for OmniVoice, MiniMax, Cartesia or Inworld.
- Resemble, Zonos, MegaTTS3, Orpheus not checked in depth (budget).
