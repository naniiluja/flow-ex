# Fine-tune Higgs TTS 3 (bosonai/higgs-tts-3-4b) on one speaker: code and data

Plan note: plan mode blocked writing to the requested path. Once plan mode ends, copy this file verbatim to
`/Users/naniiluja/Developer/projects/flow-ex/research_notes/Fine tune Higgs TTS 3 giọng Vy/code_and_data.md`.
Research date: 2026-11-15.

## 1. Official fine-tuning code from Boson AI

### Takeaway
I found no official fine-tuning script for v3. Boson ships inference and serving only: HF transformers code, SGLang-Omni, vLLM-Omni and the API. All working v3 trainers are community code. On HF discussion #5 ("Finetune guide"), the only answer is a community link to `tuanh123789/Higgs-tts-3-finetune`.

### Cited Findings
- The model card links SGLang-Omni (`sgl-omni serve --model-path bosonai/higgs-tts-3-4b`), the vLLM-Omni recipe, docs.boson.ai, PROMPTING.md and AGENTS.md. It has no training section. — [HF model card](https://huggingface.co/bosonai/higgs-tts-3-4b)
- The base repo holds `chat_template.jinja`, `config.json`, `model.safetensors`, `tokenizer.json`, `PROMPTING.md`, `AGENTS.md` and `LICENSE`. It has no training code. — [HF files](https://huggingface.co/bosonai/higgs-tts-3-4b/tree/main)
- The GitHub `boson-ai/higgs-audio` root lists `boson_multimodal`, `examples` (`generation.py`, `serve_engine`, `vllm`, `voice_prompts`, `scene_prompts`, `transcript`), `README_V2.md` and `tech_blogs`. It has no train or finetune folder. Last push 2026-06-05. — [GitHub boson-ai/higgs-audio](https://github.com/boson-ai/higgs-audio)
- HF discussion #5 "Finetune guide" (2026-06-07) asks for fine-tune code for Persian. The only answer (anhnct, 2026-07-24) points to the tuanh123789 repo. — [HF discussion #5](https://huggingface.co/bosonai/higgs-tts-3-4b/discussions/5)
- License: the Creator Use Grant does NOT cover "redistributing/reselling/fine-tuning the model for resale". The base is "Research and Non-Commercial" plus the Creator Use Grant for monetized content, with credit to Boson AI's Higgs Audio required. — [HF model card README](https://huggingface.co/bosonai/higgs-tts-3-4b)
- The tuanh123789 README says LoRA serving for Higgs v3 is NOT implemented in vllm-omni (`HiggsAudioV3TalkerForConditionalGeneration` lacks `SupportsLoRA`) or in sglang-omni (`HiggsTtsEngineBuilder` passes no LoRA args). So "merge-then-serve is the only path". — [tuanh123789/Higgs-tts-3-finetune README](https://github.com/tuanh123789/Higgs-tts-3-finetune)

### Inferences
- A local fine-tune that only renders our own monetized content probably falls under the Creator Use Grant, since we never redistribute or resell the weights. Read the LICENSE before training.

### Gaps
- I could not confirm whether docs.boson.ai has a private fine-tuning service. Not checked.
- I did not check the higgs-audio v2-era community trainers. The v2 architecture differs (3B, DualFFN), so they do not carry over directly. The only "higgs" code in Unsloth targets `transformers.models.higgs_audio_v2` (see section 3).

## 2. Community v3 fine-tunes on HF and their code

### Takeaway
The 18 "Finetunes" of the base split three ways. Most are re-packagings: transformers ports, MLX, CLI, endpoints. Real voice or language fine-tunes exist for Telugu single-speaker (BNarayanaReddy, 9 repos), Egyptian Arabic (ehabnegm, with full training code published) and Algerian Darija (Natiq, PEFT adapter, 303 h). Every real fine-tune uses PEFT LoRA r16–32 on all 7 attention+MLP projections. I found no Vietnamese fine-tune.

### Cited Findings
- HF API `base_model:finetune:bosonai/higgs-tts-3-4b` returns: multimodalart/higgs-audio-v3-tts-4b-transformers (transformers port), d6b057f/higgs-audio-v3-tts-cli, ehabnegm/higgs-tts-3-4b-egyptian-v3-serve, aufklarer/Higgs-TTS-3-4B-MLX-bf16, fairy322/…-transformers, eight BNarayanaReddy/higgs-telugu-* repos (female-iso, female-lora-iso, female-iso-partial, female-attn-lora, e4-lora, e4-lora-final, e4-lora-avg, e5-lora-epoch_6, e5-lora-epoch_9), hm508/…-endpoint, nikolai-bratanov/mlx-bf16, Infinix-ai/…-transformers and Kremon96/…-transformers. Adapters: ehabnegm/higgs-tts-3-4b-egy-phon, Natiq-Studio/Natiq-dz-ARG, niobures/Natiq-dz-ARG (a copy). — [HF API query](https://huggingface.co/api/models?filter=base_model:finetune:bosonai/higgs-tts-3-4b)
- Searching HF for "higgs vietnam" or "higgs-vi" returns no Vietnamese Higgs v3 fine-tune. — [HF search](https://huggingface.co/models?search=higgs) (no result)

### 2a. ehabnegm/higgs-tts-3-4b-egy-phon (most complete public recipe, code in repo `training/`)
- Base: `paymob-b` (their own production fine-tune). Polish = "LoRA r32/α64 on q/k/v/o/gate/up/down" plus 42 new phoneme-token embedding rows. LoRA merged, exported as a full `higgs_multimodal_qwen3` safetensors. — [model card](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon)
- Exact command (`training/README.md`): `python v3/code/train.py --model_dir v3/paymob-b --codes_dir v3/codes --manifest_dir v3/manifests/polish2 --out_dir v3/runs/polish_B --epochs 20 --max_steps 1000 --batch_size 1 --grad_accum 16 --lr 4e-5 --lora_r 32 --lora_alpha 64 --lora_dropout 0.05 --tgt_max_frames 480 --ref_max_frames 150 --max_seq 1500 --save_every 100 --eval_every 100 --keep_last 3 --log_every 10 --prompt_modes text=1.0 --phon_tokens --embed_lr 1e-3 ...`. "one 24 GB card is enough (LoRA training ≈10 GB with --batch_size 1 --grad_accum 16)". — [training/README.md](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon/blob/main/training/README.md)
- Main run: 75,836 clips, lr 5e-5 cosine, batch 2 × grad-accum 8, 3,500 steps. Polish A: 700 steps, lr 3e-5, 7,952 rows including "2,000 rehearsal" clips from the general corpus to keep general quality. Dev loss 4.379, flat from step 400. — [model card](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon)
- Results: WER 8 %/9 % (Soniox) unchanged versus base, hard-word errors 5/20 → 0/20, "0 runaway sentences". Observation: "WER cannot see tagdiim vs ta'diim". They used a Gemini listening judge. — [model card](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon)
- Data pipeline (`v3/code/data_build.py`): encodes each wav with `bosonai/higgs-audio-v2-tokenizer` (resamples to the codec `fe.sampling_rate`, 24000) → `v3/codes/<id>.pt = {codes [8,T], text_ids, text, video=ref_group}`. Text ids come from `text_tok.encode(text, add_special_tokens=False)`. Manifest row: `{"id","audio_path","ref_group","source","text",...}`. QC (`synth_qc_trust.py`) drops audio with "> 1.35x or < 0.6x the set's median seconds/char". — [training/README.md](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon/blob/main/training/README.md)
- Trainable model (`v3/code/higgs_v3_model.py`, `HiggsV3ForTTS`): Qwen3Model body + tied `audio_emb` [8*1026, 2560] used as both audio embedding and head. Loss = `F.cross_entropy` over the 8×1026 audio logits at "hidden at t predicts frame at t+1", `ignore_index=-100`. Text tokens get NO loss. — [higgs_v3_model.py](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon/blob/main/training/v3/code/higgs_v3_model.py)
- `train.py`: `get_peft_model` with `target_modules=["q_proj","k_proj","v_proj","o_proj","gate_proj","up_proj","down_proj"]`. The tied audio embedding/head is NOT in modules_to_save, so it stays frozen. The text embedding stays frozen bf16 except the optional new token rows. Gradient checkpointing, AdamW, warmup_ratio 0.03, max_grad_norm 1.0. — [train.py](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon/blob/main/training/v3/code/train.py)
- Reference handling in `train.py`: for each target, a reference is drawn from a DIFFERENT clip of the same `ref_group` (speaker), truncated to `--ref_max_frames` (150 = 6 s), with that clip's transcript as ref_text. The comment warns that a flat group across voices "would… train the model to ignore the reference entirely". The same audio (`clip_key`) is never paired with itself, because "that would… let the model simply copy it". If the sequence exceeds `--max_seq`, the ref is dropped. If it is still too long, the example is skipped rather than truncated, because truncation "teaches the model to rush and skip near the end". — [train.py](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon/blob/main/training/v3/code/train.py)

### 2b. tuanh123789/Higgs-tts-3-finetune (GitHub, 20★, created 2026-07-24; the author name suggests a Vietnamese developer)
- Full SFT or LoRA through Accelerate/FSDP, on `multimodalart/higgs-audio-v3-tts-4b-transformers`. Data JSONL: `{"audio","text","ref_audio","ref_text"}` → `scripts/prepare_data.py --codec-path bosonai/higgs-audio-v2-tokenizer` → `{"audio_codes":[T,8],"text","ref_audio_codes"}`. — [README](https://github.com/tuanh123789/Higgs-tts-3-finetune)
- LoRA example: `accelerate launch sft.py --use-lora --lora-rank 16 --lora-alpha 32 --per-device-batch-size 4 --gradient-accumulation-steps 8 --learning-rate 2e-5 --num-epochs 3 --mixed-precision bf16 --gradient-checkpointing`. Full fine-tune: lr 1e-5, batch 1 × 16. — [README](https://github.com/tuanh123789/Higgs-tts-3-finetune)
- `sft.py` defaults: `--lora-target-modules` = q/k/v/o/gate/up/down. `--lora-modules-to-save` defaults to `audio_embedding,audio_head`, so the FULL audio embedding and head are trained. That differs from ehabnegm, who kept them frozen. Also `--channelwise-loss-weight` (per-codebook weights, default uniform), weight_decay 0.1, betas 0.9/0.95. — [sft.py](https://github.com/tuanh123789/Higgs-tts-3-finetune/blob/main/sft.py)
- `src/processor.py`: required specials `("<|tts|>", "<|ref_audio|>", "<|text|>", "<|audio|>")`, optional `<|ref_text|>`. Delay pattern with `EOC_ID = 1025`. Audio positions use placeholder -100. — [processor.py](https://github.com/tuanh123789/Higgs-tts-3-finetune/blob/main/src/processor.py)
- `scripts/convert_to_omni.py` remaps the transformers keys (`model.*`, `audio_embedding.*`) back to the native layout (`body.*`, `tied.embedding.*`), copies the codec weights and merges the LoRA. The result can be served by `sgl-omni serve` or `vllm-omni serve`. — [README](https://github.com/tuanh123789/Higgs-tts-3-finetune)

### 2c. BNarayanaReddy Telugu single-speaker (closest analogue to "Vy")
- "Expressive single-speaker Telugu (code-switch) TTS… Generates this speaker's voice from text with no reference clip". Text is ISO-15919 romanized by `frontend.py`, because "Telugu tokenizes to byte-fragments otherwise". — [model card](https://huggingface.co/BNarayanaReddy/higgs-telugu-female-attn-lora)
- adapter_config: PEFT 0.20.0, r 32, alpha 64, dropout 0.05, all 7 projections, base `multimodalart/higgs-audio-v3-tts-4b-transformers`. The repo also ships `audio_embedding.pt` (42 MB) and `training_state.pt`. The e5 repos add `speaker_embedding.pt` and `tags_spec.json` = `{"speakers": ["pavani","ekta","kurzgesagt"], "serve_tags": ["<|prosody:expressive_high|>"]}`. — [files](https://huggingface.co/BNarayanaReddy/higgs-telugu-e5-lora-epoch_9/tree/main)
- No training code, data size or metrics are published. "Run #1… Research use." — [model card](https://huggingface.co/BNarayanaReddy/higgs-telugu-female-attn-lora)

### 2d. Natiq-Studio/Natiq-dz-ARG (Algerian, 303 h, >100 speakers)
- PEFT adapter r 16, alpha 32, dropout 0, all 7 projections, `task_type FEATURE_EXTRACTION`. Inference needs `base.prepare_inputs_for_generation = lambda *a, **k: {}  # PEFT compatibility shim` and `model.audio_head.weight = model.audio_embedding.weight  # tied weights`. Reference 2–20 s with transcript. — [model card](https://huggingface.co/Natiq-Studio/Natiq-dz-ARG)
- Their article names a pitfall: "Single-speaker training overfit… failed voice cloning because the model conflated dialect with speaker identity". It publishes no LR, steps or metrics. — [Natiq article](https://natiq.studio/articles/natiq-v1-algerian-ai-speech-model-en/)

### Inferences
- The Natiq shim and tie (`audio_head.weight = audio_embedding.weight`) show that a PEFT wrap can untie the tied audio head. If you train `modules_to_save=audio_embedding,audio_head` (the tuanh123789 default), the two copies diverge. ehabnegm's approach of keeping it frozen avoids this.

### Gaps
- None of the community fine-tunes reports whether the control tags still work after fine-tuning. Not found.
- The Telugu repos publish no training code.

## 3. mlx-audio, Unsloth, ComfyUI

### Takeaway
None of the three can train Higgs v3. mlx-audio supports v3 inference only. Unsloth's Higgs code targets v2 only. The ComfyUI nodes do inference only.

### Cited Findings
- mlx-audio tree: `mlx_audio/tts/models/higgs_audio_v3/{config,model,generation,prompt,continuous_batching}.py`, `docs/models/tts/higgs_audio_v3.md`. The only LoRA files belong to `stt/models/mega_asr` (`lora.py`, `convert_lora.py`). Nothing covers Higgs training. — [Blaizzy/mlx-audio](https://github.com/Blaizzy/mlx-audio)
- `HiggsAudioV3PromptBuilder.build_prompt` (mlx-audio `prompt.py`) builds `[<|tts|>]` + per reference (`<|ref_text|>` + text if present, `<|ref_audio|>` + codes) + `<|text|>` text `<|audio|>`. — [prompt.py](https://github.com/Blaizzy/mlx-audio/blob/main/mlx_audio/tts/models/higgs_audio_v3/prompt.py)
- Unsloth-zoo test `test_higgs_audio_autocast_embeddings.py`: "Higgs Audio v2 under CUDA autocast" (imports `transformers.models.higgs_audio_v2`). It has no v3 code. — [unsloth-zoo](https://github.com/unslothai/unsloth-zoo/blob/main/tests/test_higgs_audio_autocast_embeddings.py)
- `Saganaki22/Higgs_v3-TTS-ComfyUI` (76★) does "zero-shot voice cloning, inline emotion/style/prosody/SFX tags…". Its tree has no train/lora files. — [GitHub](https://github.com/Saganaki22/Higgs_v3-TTS-ComfyUI)
- `atomicmailer/Higgs-LoRA-Trainer` (created 2026-06-19, 0★) contains only placeholder README.md files in every folder. — [GitHub](https://github.com/atomicmailer/Higgs-LoRA-Trainer)

### Inferences
- Training needs CUDA (24 GB is enough for LoRA per ehabnegm). On the Mac M4 16 GB, run inference only (mlx-audio). Train on the laptop GPU or a rented GPU.

### Gaps
- I did not find out whether mlx-audio can load a merged fine-tune (key layout `body.*`/`tied.*`). Likely, if it is converted to native layout, but unverified.

## 4. Training data format, loss, tags, avoiding forgetting

### Takeaway
Sequence: `<|tts|> [<|ref_text|> ref_text] [<|ref_audio|> ref frames] <|text|> target_text <|audio|> target frames`. The chat_template.jinja (Qwen im_start) is NOT used for TTS. Audio = 8 codebooks × 1026 (1024 codes + BOC 1024 + EOC 1025), 25 fps, delay pattern. Loss covers target-audio frames only. The 43 control tags are single added tokens (ids 151681…). LoRA on the projections leaves their embedding rows untouched, but untagged training data can still erode tag-following.

### Cited Findings
- Token ids (verified from tokenizer by ehabnegm's `higgs_v3_common.py`): `TOK_TTS=151667, TOK_AUDIO=151670, TOK_AUDIO_END=151671, TOK_TEXT=151672, TOK_TEXT_END=151673, TOK_EOC=151674, TOK_REF_AUDIO=151679, TOK_REF_TEXT=151680, TOK_EOS=151643`. `NUM_CB=8, CB_SIZE=1026, BOC_ID=1024, EOC_ID=1025`, CB offsets `arange(8)*1026`. — [higgs_v3_common.py](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon/blob/main/training/v3/code/higgs_v3_common.py)
- `apply_delay_pattern`: [T,8] → [T+7,8]. Codebook c gets c leading BOC rows, then real codes, then EOC pad. "Exactly matches vLLM-omni higgs_audio_v3_tokenizer.apply_delay_pattern". Reference frames are also delay-patterned and labelled IGNORE. — [higgs_v3_common.py](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon/blob/main/training/v3/code/higgs_v3_common.py)
- Prompt layout per the ehabnegm card: "`<|tts|> <|ref_text|> {ref text} <|ref_audio|> {ref frames} <|text|> {text} <|audio|> …`". The card recommends a 150-frame (6 s) reference with its transcript, "one sentence per request", and splitting sentences longer than about 28 words. — [model card](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon)
- The base `chat_template.jinja` is a stock Qwen `<|im_start|>`/tools template with no TTS markers. — [chat_template.jinja](https://huggingface.co/bosonai/higgs-tts-3-4b/blob/main/chat_template.jinja)
- Codec: 8 codebooks, 1026 vocab each, 25 fps (40 ms/frame), delay pattern, 24 kHz. Backbone about 4B (36 layers, hidden 2560, GQA 32/8), context 8,192 tokens. — [HF model card](https://huggingface.co/bosonai/higgs-tts-3-4b)
- Tokenizer `added_tokens`: 84 total. `<|emotion:elation|>`=151681, then `<|emotion:amusement|>`=151682 … 45 added tokens shaped `<|x:y|>`. So the control tags are single special tokens, not plain text. — [tokenizer.json](https://huggingface.co/bosonai/higgs-tts-3-4b/resolve/main/tokenizer.json) (read directly)
- Tag placement rules (PROMPTING.md): emotion, style, speed, pitch and expressive go "at the start of the sentence". sfx and pause go inline. sfx syntax is "`<|sfx:tag|>onomatopoeia`" with no space (e.g. `<|sfx:laughter|>Haha,`). "Only the tags below are recognized — anything else degrades output or gets read literally". — [PROMPTING.md](https://huggingface.co/bosonai/higgs-tts-3-4b/blob/main/PROMPTING.md)
- Clip length used by the community: target ≤ 480 frames (19.2 s), reference ≤ 150 frames (6 s), max_seq 1500 (ehabnegm). Natiq reference 2–20 s at inference. — [train.py](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon/blob/main/training/v3/code/train.py), [Natiq card](https://huggingface.co/Natiq-Studio/Natiq-dz-ARG)
- Anti-forgetting measures actually used: mixing 2,000 "rehearsal" clips into the polish set "keeps general quality". Low LR (3e-5–5e-5 LoRA). LoRA only, with the audio embedding/head frozen. Short runs (700–1,000 steps), with dev loss flat by step 400. — [ehabnegm card](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon), [training/README.md](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon/blob/main/training/README.md)
- The base model already shows a known tag problem: on discussion #20, emotion tags shift timbre. In clone mode `<|emotion:anger|>` raises F0 by "+7.62 semitones, timbre drift ≈ 21.3%", and `<|emotion:arousal|>` "tends to put a random woman voice". A commenter suggests `repetition_penalty` 1.0–1.05 instead of 1.3. — [HF discussion #20](https://huggingface.co/bosonai/higgs-tts-3-4b/discussions/20)
- Users report tags sometimes do nothing. The answer given: an sfx tag needs the onomatopoeia ("haha") right after it. — [HF discussion #11](https://huggingface.co/bosonai/higgs-tts-3-4b/discussions/11), [#13](https://huggingface.co/bosonai/higgs-tts-3-4b/discussions/13)

### Inferences (not tested by anyone publicly; label as our design)
- With 1–2 h of Vy, follow ehabnegm's recipe: LoRA r16–32 on the 7 projections, audio emb/head frozen, lr 2e-5–4e-5, ~500–1,000 steps, target clips of 3–19 s, and a reference from a DIFFERENT Vy clip (≤6 s) for every example. That keeps clone mode working. Training without a reference (the Telugu approach) yields a reference-free voice.
- Tag preservation: (a) leave the tag token embeddings frozen (they are untouched by default LoRA). (b) Mix rehearsal data: synthesize several hundred tagged clips with the BASE model (tags + an onomatopoeia for sfx, using a Vy reference clip) and keep their tags in the transcripts. (c) Where Vy's real audio actually laughs, sighs or whispers, add the matching tag to her transcript. (d) Evaluate tag-on vs tag-off A/B before and after. This is an inference from the rehearsal practice and how the tokenizer is built. No source shows tag retention after fine-tuning.
- Do not train with `modules_to_save=audio_embedding,audio_head` (the tuanh123789 default). It retrains the shared codebook embedding on 1–2 h of data and breaks the tie.

### Gaps
- No public source says how Boson trained the tags, or what tag data ratio keeps them working. Not found.
- Whether a `<|audio_end|>`/EOC stop frame is needed in the labels: ehabnegm's `build_example` adds no `TOK_AUDIO_END` after the target, only the delay-pattern EOC pad. That pad acts as the stop signal. I did not verify this against vLLM-omni.

## 5. Reported results and pitfalls

### Takeaway
The only quantitative v3 fine-tune results come from ehabnegm (Egyptian): WER unchanged at 8–9 %, hard-word errors 5/20 → 0/20, zero runaways. No speaker-similarity numbers or tag-retention results exist publicly for any v3 fine-tune.

### Cited Findings
- ehabnegm: WER 8 %/9 % (base 8 %/9 %). polishB: 46/60 unseen sentences fully clean versus base 37/60. Rule: do not use `<phon>` spans, they hurt (3/19 errors). — [model card](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon)
- Pitfall: truncating audio while keeping the full text "teaches the model to rush and skip near the end". — [train.py](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon/blob/main/training/v3/code/train.py)
- Pitfall: a reference from another speaker, or the same clip as its own reference, makes the model ignore or copy the reference. — [train.py](https://huggingface.co/ehabnegm/higgs-tts-3-4b-egy-phon/blob/main/training/v3/code/train.py)
- Pitfall: single-speaker overfit, and the model conflating dialect with speaker identity. — [Natiq article](https://natiq.studio/articles/natiq-v1-algerian-ai-speech-model-en/)
- Pitfall: the PEFT config does not fit cleanly. The fix is a `prepare_inputs_for_generation` shim plus re-tying the audio head. — [Natiq card](https://huggingface.co/Natiq-Studio/Natiq-dz-ARG)
- Pitfall: LoRA cannot be served in sglang-omni or vllm-omni, so merge before serving. — [tuanh123789 README](https://github.com/tuanh123789/Higgs-tts-3-finetune)
- Base-model pitfalls that a fine-tune inherits: glitches, silence and infinite repetition with tags (discussion #18 "Glitches and Silence", 9 comments, and the note in #20). — [HF discussions list](https://huggingface.co/bosonai/higgs-tts-3-4b/discussions)

### Gaps
- No public v2 or v3 fine-tune reports SIM (speaker similarity).
- No Vietnamese or Southern-dialect fine-tune exists to compare against.
