# Paid (API) TTS services for Vietnamese long-form narration, alternatives to Vbee (as of 2026-11-10)

Workload assumed throughout: 15,000-20,000 characters per video, ~6 videos/month = 90,000-120,000 characters/month. Exchange rate used for VND conversions: ~26,000 VND/USD (approximate, my assumption, not sourced).

## Which services support Vietnamese, and how good is it

### Takeaway
Vietnamese is now supported by every major global vendor checked (ElevenLabs v3/v4/Flash v2.5, Google Chirp 3 HD and Gemini TTS, Azure, OpenAI, MiniMax, Cartesia), but NOT by ElevenLabs Multilingual v2. The newest relevant models are ElevenLabs Eleven v4 and Google Gemini 3.8 Flash TTS, both listing Vietnamese. No independent blind test of Vietnamese quality was found; evidence is vendor docs plus biased Vietnamese blog reviews.

### Cited Findings
**ElevenLabs**
- Model support for Vietnamese: `eleven_v4` and `eleven_v4_turbo` yes (90+ languages); `eleven_v3` yes (70+); `eleven_multilingual_v2` NO (its 29 languages exclude Vietnamese); `eleven_flash_v2_5` yes; `eleven_turbo_v2_5` yes but deprecated. Eleven v4 is the newest model — [ElevenLabs Models docs](https://elevenlabs.io/docs/overview/models)
- Per-request character limits: v4 10,000 (~10 min), v3 5,000 (~5 min), Flash v2.5 40,000. v4 is described as offering "reliable speaker preservation across long text generations"; Flash v2.5 does not normalize numbers by default (text normalization for v2.5 is enterprise-only) — [ElevenLabs Models docs](https://elevenlabs.io/docs/overview/models)
- Vietnamese was first added mid-2024 with Turbo v2.5 (languages 29 → 32) — [ElevenLabs blog](https://elevenlabs.io/blog/introducing-vietnamese-norwegian-and-hungarian)
- v3 launched June 2025; described by a reseller as "experimental… notable trade-offs in stability and consistency" — [ElevenLabs v3 blog](https://elevenlabs.io/blog/eleven-v3); [Artlist help](https://help.artlist.io/hc/en-us/articles/33143492937757-Elevenlabs-Eleven-v3)
- Vietnamese reviewers: natural-sounding but misreads Sino-Vietnamese words and numbers, "quality good but not as good as English" — [topungdung.net](https://topungdung.net/app/elevenlabs); occasionally ungrammatical pauses, misstressed loanwords — [deaitinh.com](https://deaitinh.com/danh-gia-elevenlabs/); an older (~8 months) piece said ElevenLabs "does not yet support Vietnamese well" — [ikigaiteck](https://ikigaiteck.com/blogs/cong-cu-ai-sang-tao/chon-nen-tang-tts-cho-sang-tao-noi-dung)

**Google Cloud TTS (Chirp 3 HD)**
- `vi-VN` is supported for Chirp 3 HD and not flagged Preview (only pa-IN and zh-HK are). Chirp 3 HD is GA in global/us/eu/asia-southeast1 and other regions. For vi-VN: pace control yes (all locales), pause tags in the `markup` field yes, custom pronunciations NO (vi-VN is on the exclusion list). SSML/voice-control sections carry Preview warnings — [Google Chirp 3 HD docs](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd)
- Chirp 3 HD has ~30 voice personas (Aoede, Puck, Charon, Kore…) — [diyai.io](https://diyai.io/ai-tools/audio-generation/google-cloud-text-to-speech-pricing/) (aggregator)

**Google Gemini TTS**
- Gemini API currently lists `gemini-3.8-flash-tts` (recommended, "highest fidelity and expressive control"), `gemini-3.8-flash-lite-tts` (replaces 3.1 Flash TTS preview), plus older 3.1 Flash TTS Preview and 2.5 Pro Preview TTS. Vietnamese is in the supported-language table for both 3.8 models. For non-English scripts, docs say to keep inline tags in English — [Gemini speech generation docs](https://aistudio.google.com/docs/speech-generation)
- Google Cloud's Gemini-TTS page lists vi-VN as GA (covering gemini-2.5-flash-tts, 2.5-pro-tts, 3.1-flash-tts-preview etc.) — [Google Cloud Gemini-TTS docs](https://docs.cloud.google.com/text-to-speech/docs/gemini-tts) (via search summary, not fetched directly)

**Azure Neural TTS**
- vi-VN voices currently listed: `vi-VN-HoaiMyNeural` (female, standard neural), `vi-VN-NamMinhNeural` (male, standard neural), and a new `vi-VN-Linh:MAI-Voice-2-Flash` (female, "Neural HD Flash" tier). None of the vi-VN voices lists styles/roles. vi-VN feature row: HD voice, neural voice, multi-style voice — but vi-VN is NOT listed as cross-lingual or multilingual primary/secondary, and no Custom voice lite — [Microsoft Learn language support](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support?tabs=tts)
- Voices whose name contains `MultilingualNeural` / `DragonHDLatestNeural` / `DragonHDOmniLatestNeural` speak multiple languages — [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support?tabs=tts)

**OpenAI**
- gpt-4o-mini-tts: Vietnamese is in OpenAI's language list but built-in voices are "optimized for English"; OpenAI's model page now labels gpt-4o-mini-tts "Deprecated"; max input 2,000 tokens per request — [OpenAI model page](https://developers.openai.com/api/docs/models/gpt-4o-mini-tts); [PromptLayer](https://blog.promptlayer.com/gpt-4o-mini-tts-steerable-low-cost-speech-via-simple-apis/)
- One user measuring real bills called gpt-4o-mini-tts "very slightly robotic" (English) — [s-anand.net](https://www.s-anand.net/blog/openai-tts-cost/)

**MiniMax**
- Speech-02 launch lists Vietnamese among 30+ languages; API has `language_boost` = Vietnamese. Speech-02 is now under "Legacy Models"; current flagship reported as Speech-2.8 — [MiniMax news](https://www.minimax.io/news/speech-02-series); [MiniMax pricing](https://platform.minimax.io/docs/guides/pricing-paygo); [knowara review](https://knowara.com/ai-tools/voice/minimax-speech-review/)

**Cartesia**
- Sonic 3 (Oct 2025) expanded to 42 languages, Asian list includes Vietnamese; Sonic 3.6 is now recommended (44 languages) — [therundown Sonic 3](https://www.therundown.ai/tools/sonic-3); [therundown Sonic 3.6](https://www.therundown.ai/tools/sonic-3-6) (aggregators; not confirmed on docs.cartesia.ai)

**Fish Audio**
- S1 does NOT support Vietnamese (13 languages). S2.1-pro claims 83 languages; no source confirmed Vietnamese is among them — [therundown Fish S1](https://www.therundown.ai/tools/fish-audio-s1); [smallest.ai](https://smallest.ai/blog/fish-audio-pricing-plans-api-billing-commercial-use-in-2026)

**Vietnamese vendors**
- FPT.AI: "version 5" voices are its best quality — [FPT.AI pricing docs](https://docs.fpt.ai/docs/vi/speech/documentation/tts-pricing/)
- Viettel AI: 16 "high-quality" voices on every tier, Website + REST API — [Viettel AI pricing](https://viettelai.vn/en/bang-gia)
- Vbee's own comparison claims deeper 3-region optimization and better handling of Sino-Vietnamese and abbreviations than ElevenLabs (vendor-biased) — [Vbee blog](https://vbee.vn/blog/compare/vbee-aivoice-vs-elevenlabs/)

### Inferences
- For Vietnamese on ElevenLabs, only v4 (newest, 10k chars/request), v3 (5k/request, less stable) and Flash v2.5 (fast, lower quality, no number normalization) are usable; a 15-20k-character script must be split into 2-4 requests on v4, which re-introduces seams (the very "choppy" problem). Request stitching with `previous_text`/`next_text` context may mitigate this but I did not verify it for v4.
- Gemini 3.8 Flash TTS and ElevenLabs v4 are the two most plausible "close to or better than ElevenLabs" candidates for Vietnamese expressiveness; Azure's vi-VN catalog is thin (2 old voices + 1 new Flash HD voice, no styles).
- All Vietnamese blog comparisons found are written by vendors or affiliate/review sites; treat them as weak evidence.

### Gaps
- No blind test / MOS data for Vietnamese across these vendors was found. Reddit/YouTube creator comparisons for Vietnamese specifically were not found in the searches run.
- Zalo AI and VinBigData/VinAI TTS: not researched in depth (no current pricing/API page found within budget). Zalo AI previously had a public TTS API; current status unknown.
- Cartesia and Fish S2.1 Vietnamese support not confirmed on official language lists.
- OpenAI's replacement for the deprecated gpt-4o-mini-tts was not identified.

## Southern-accent female voice and expressiveness controls

### Takeaway
Explicit Southern female voices are documented only for Vietnamese vendors (Viettel: 5 Southern female; FPT: Lan Nhi, and possibly Hà Tiểu Mai) and Vbee. Global vendors provide accent only via voice libraries/voice design (ElevenLabs Voice Library, Gemini Extended Voice Library/voice design) or cloning; Azure/Google vi-VN catalog voices do not state a regional accent.

### Cited Findings
- Viettel AI supports all three regions: Northern 5 female/3 male, Central 1/1, Southern 5 female/1 male (2024 article, ~2 years old); an older page lists only 1 male + 1 female Southern — [FPT Shop on Viettel AI](https://fptshop.com.vn/tin-tuc/danh-gia/viettel-ai-voice-179037); [giaiphapviettel.vn](https://giaiphapviettel.vn/dich-vu/93/viettel-ai-text-to-speech--speech-to-text.html)
- FPT.AI launched with Northern female/male, Huế female and Southern male voices, later adding a Southern female voice (Lan Nhi); other sources mention Hà Tiểu Mai (Southern female) and Minh Quang (Southern male) — [chungta.vn](https://chungta.vn/cong-nghe/giong-moi-cua-fpt-ai-chat-hon-chi-google-1123692.html); [congdongai.vn](https://congdongai.vn/threads/top-5-ai-doc-giong-nu-mien-nam-truyen-cam-giai-phap-ke-chuyen-xuat-sac.1195/)
- ElevenLabs: Vietnamese blogs say voice library includes Southern female voices — [dienmayxanh](https://www.dienmayxanh.com/kinh-nghiem-hay/elevenlabs-ai-la-gi-1588350); [congdongai.vn](https://congdongai.vn/threads/gioi-thieu-elevenlabs-ai-tao-giong-noi-giong-nguoi-that.77/). v3 supports inline audio tags for emotion — [ElevenLabs v3 blog](https://elevenlabs.io/blog/eleven-v3)
- Gemini 3.8 TTS: turn-level `speech_metadata.style` (emotion, delivery, pacing, volume), inline tags (`<laugh>`, `<sigh>`, `<short pause>`, `<long pause>`), CAPS for emphasis, punctuation/ellipses for rhythm; 30 prebuilt voices + Extended Voice Library filterable by language/accent/gender/pitch + voice design/replication/remix. Docs say NOT to set a permanent accent via `style`; pick a regional voice or create one with voice design — [Gemini speech generation docs](https://aistudio.google.com/docs/speech-generation)
- Google Chirp 3 HD vi-VN: pace control and pause markup supported, custom pronunciation not supported for vi-VN — [Google Chirp 3 HD docs](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd)
- Azure vi-VN voices list no speaking styles or roles — [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support?tabs=tts)
- gpt-4o-mini-tts is "steerable" via natural-language instructions (tone, style) — [PromptLayer](https://blog.promptlayer.com/gpt-4o-mini-tts-steerable-low-cost-speech-via-simple-apis/)

### Inferences
- Only a clone of a consenting Southern speaker (or Gemini voice design, if it can produce Southern Vietnamese) gives a Southern female voice on the high-expressiveness global models. This needs an ear test; whisper/metrics cannot judge accent (consistent with the project's voice-tuning rules).

### Gaps
- Regional accent of Azure HoaiMy/Linh and Google Chirp 3 HD vi-VN personas not documented (HoaiMy is widely perceived as Northern, but I found no source).
- Whether Gemini voice design reliably yields a Southern Vietnamese accent: untested, no source.
- Exact ElevenLabs Voice Library voice IDs for Southern female Vietnamese not collected.

## Voice cloning: policy, consent, minimum audio, Vietnamese quality

### Takeaway
ElevenLabs Professional Voice Cloning requires Creator+ ($22/mo), 30+ minutes of audio, and a voice-captcha that restricts PVC to the account holder's OWN voice — so a hired Southern voice actor would need their own account or ElevenLabs enterprise route. Instant cloning (10 s minimum) has no such captcha. MiniMax charges $3 per cloned voice; Cartesia Pro includes instant cloning; Gemini 3.8 offers "voice replication".

### Cited Findings
- ElevenLabs PVC: Creator plan or above; voice-captcha verifies the clone is made from "your own voice samples"; read verification lines once; clone stays in draft until verified — [ElevenLabs Voices docs](https://elevenlabs.io/docs/overview/capabilities/voices)
- PVC limited to your own voice even with the other person's consent; minimum 30 min audio, recommended 1-3 h; fine-tuning 3-6 h. Instant clone: min 10 s, 1-2 min recommended, available from Starter ($6) — [aiproductivity.ai](https://aiproductivity.ai/guides/elevenlabs-voice-cloning-tutorial/); [forasoft](https://www.forasoft.com/learn/ai-for-video-engineering/articles-ai/elevenlabs-pricing-voice-cloning-no-fakes-act) (third-party, Oct 2026)
- PVC slots: 1 on Creator/Pro, 3 Scale, 10 Business (third-party) — [stork.ai](https://www.stork.ai/blog/elevenlabs-voice-cloning-guide)
- MiniMax voice cloning costs $3 per voice — [knowara review](https://knowara.com/ai-tools/voice/minimax-speech-review/)
- Cartesia Pro ($5/mo) includes instant voice cloning; cloned voices cost the same ~1 credit/char — [cekura.ai](https://www.cekura.ai/blogs/cartesia-pricing)
- Gemini 3.8: custom voices via voice design, replication, remixing; stateful custom voices limited to 200/project with 1-year TTL; stateless `voicekey_` voices 7-day TTL — [Gemini speech generation docs](https://aistudio.google.com/docs/speech-generation)
- Google Instant Custom Voice priced $60/1M chars — [diyai.io](https://diyai.io/ai-tools/audio-generation/google-cloud-text-to-speech-pricing/) (aggregator); Chirp 3 HD docs page did not cover consent or vi-VN availability — [Google docs](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd)
- Azure vi-VN is not listed for "Custom voice lite" — [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support?tabs=tts)

### Inferences
- With a consenting Southern female speaker: ElevenLabs Instant clone (on v4/v3) or Gemini voice replication are the low-friction paths; PVC needs the speaker to own the account.

### Gaps
- No reports found on Vietnamese clone quality (tones preserved? accent preserved?) for any vendor.
- Consent/verification rules for Gemini voice replication, MiniMax and Cartesia cloning not fetched.
- Whether Google Instant Custom Voice supports vi-VN: unknown.

## Price for ~90k-120k characters/month (6 videos × 15-20k chars)

### Takeaway
Monthly cost is low everywhere ($0-25). Google Chirp 3 HD is effectively free (1M free chars/month). ElevenLabs Creator ($22) covers the volume. Vietnamese vendors are cheapest per character among paid tiers.

### Cited Findings
| Service | Price facts | Est. monthly cost for 120k chars (my arithmetic) |
|---|---|---|
| ElevenLabs API | Starter $6 (75k chars), Creator $22 (275k), Pro $99 (1.238M), Scale $299, Business $990; overage $0.08/1k chars for Multilingual v2/v3, $0.04/1k for Flash/Turbo. Page labels included chars as "(v4)" — [ElevenLabs API pricing](https://elevenlabs.io/pricing/api) | Creator $22 (or Starter $6 + 45k overage × $0.08 = ~$9.6) |
| ElevenLabs subscription (UI) | Creator listed as ~121k credits by third-party guides — [forasoft](https://www.forasoft.com/learn/ai-for-video-engineering/articles-ai/elevenlabs-pricing-voice-cloning-no-fakes-act); conflicts with 275k shown on API page | ~$22 |
| Google Chirp 3 HD | $30/1M chars, first 1M/month free — [texttolab](https://texttolab.com/blog/google-cloud-tts-pricing); [diyai.io](https://diyai.io/ai-tools/audio-generation/google-cloud-text-to-speech-pricing/) (official pricing page did not render) | $0 (inside free tier) |
| Google Instant Custom Voice | $60/1M — [diyai.io](https://diyai.io/ai-tools/audio-generation/google-cloud-text-to-speech-pricing/) | ~$7 (free tier status unknown) |
| Gemini 2.5 Pro Preview TTS | $1/1M input tokens, $20/1M output audio tokens, no free tier (sources conflict: some list $1.25/$10) — [invideo](https://invideo.io/blog/gemini-tts-ai-voice/); [holori](https://calculator.holori.com/llm/google/gemini%2Fgemini-2.5-pro-preview-tts) | billed by audio length; Gemini 3.8 Flash TTS price not found |
| OpenAI gpt-4o-mini-tts | $0.60/1M input, $12/1M audio output ≈ $0.015/min; tts-1 $15/1M chars, tts-1-hd $30/1M — [texttolab](https://texttolab.com/blog/openai-tts-pricing); [costgoat](https://costgoat.com/pricing/openai-tts) | ~90 min audio ≈ $1.4 |
| MiniMax | speech-2.6-hd / 02-hd $100/1M chars; turbo $60/1M; clone $3/voice — [MiniMax pricing](https://platform.minimax.io/docs/guides/pricing-paygo) | ~$12 (HD) |
| Cartesia | Free 20k credits (no commercial), Pro $5 = 100k credits (commercial + instant clone), Startup $49 = 1.25M; 1 credit/char; Pro overage $65/1M — [cekura.ai](https://www.cekura.ai/blogs/cartesia-pricing) | ~$6.3 (Pro + 20k overage) |
| Fish Audio | $15/1M UTF-8 bytes (s1, s2-pro, s2.1-pro); Drama 3 $50/1M bytes — [smallest.ai](https://smallest.ai/blog/fish-audio-pricing-plans-api-billing-commercial-use-in-2026); [orcarouter](https://www.orcarouter.ai/blog/fish-audio-drama-3-vs-gemini-3-8-tts) | Vietnamese diacritics use 2-3 bytes each; ~$2-3 (if Vietnamese supported) |
| FPT.AI | Free 100k chars/month (v5 voices, slow, daily limits); 500,000 VND = 1.5M chars; 1,000,000 VND = 4M; 2,000,000 VND = 10M; 5,000,000 VND = 27M — [FPT.AI pricing](https://docs.fpt.ai/docs/vi/speech/documentation/tts-pricing/) | Free tier nearly covers it; else 500k VND (~$19) lasts >1 year |
| Viettel AI | Tiny 20k VND/50k chars; Basic 190k VND/500k chars; Standard 380k/1M; Premium 525k/1.5M; Pro 1.12M/4M; Vip 2.3M/10M; chars/request 5,000 (Tiny) to 50,000 (Vip) — [Viettel AI pricing](https://viettelai.vn/en/bang-gia) | Basic 190k VND (~$7) |
| Azure Neural | not fetched | gap |

### Inferences
- Cost is not the deciding factor at this volume; quality and long-form continuity are. Per-request limits matter more: ElevenLabs v4 10k / v3 5k, OpenAI 2k tokens, Viettel 5k on small tiers, versus Vbee's 100k ceiling the project relies on for one-call narration.

### Gaps
- Azure vi-VN pricing (standard neural vs Neural HD Flash/MAI-Voice-2-Flash) not fetched.
- Gemini 3.8 Flash TTS pricing not found.
- Official Google pricing page did not render; Chirp figures are from aggregators that agree with each other.

## Commercial / monetization rights for YouTube

### Takeaway
All paid tiers of ElevenLabs, Cartesia Pro+, and Fish Audio paid usage grant commercial use; free tiers of Cartesia and Fish do not. Vietnamese vendors' pages don't state commercial terms.

### Cited Findings
- ElevenLabs: all paid plans include a commercial license (excluding Beta services); content generated while subscribed keeps that license after cancelling — ElevenLabs help center as cited by [aiproductivity.ai](https://aiproductivity.ai/guides/elevenlabs-voice-cloning-tutorial/). Free plan has no commercial license or cloning — [droidcrunch](https://droidcrunch.com/elevenlabs-voice-cloning/)
- Cartesia Free plan has no commercial license; Pro $5 adds commercial use — [cekura.ai](https://www.cekura.ai/blogs/cartesia-pricing)
- Fish Audio ToS: non-paying users may use output only for internal, personal, non-commercial purposes; paid users get commercial rights (pricing page contradicts by showing commercial on free) — [smallest.ai](https://smallest.ai/blog/fish-audio-pricing-plans-api-billing-commercial-use-in-2026)
- FPT.AI pricing page does not mention commercial rights — [FPT.AI pricing](https://docs.fpt.ai/docs/vi/speech/documentation/tts-pricing/)

### Inferences
- Note: v3 was labelled experimental/"alpha" at launch; if ElevenLabs still classes a model as Beta, the "excluding Beta services" clause could matter. Verify v3/v4 status in the ToS before monetizing.
- Google Cloud, Azure and OpenAI generally assign output to the customer under their service terms, but I did not fetch those terms here.

### Gaps
- Google Cloud/Gemini, Azure, OpenAI, MiniMax, Viettel output-ownership clauses not fetched.
- Gemini TTS output is SynthID-watermarked (my knowledge, not verified this session); relevant to YouTube "altered/synthetic content" disclosure.

## Blind comparisons and user reports of Vietnamese quality

### Takeaway
No credible blind comparison exists in the sources found. Vietnamese reviews are mostly vendor or affiliate content and agree only that ElevenLabs is more expressive while Vbee/local vendors handle regional accents, Sino-Vietnamese words and numbers better.

### Cited Findings
- Vbee criticized as monotone, limited to basic intonation — [ikigaiteck](https://ikigaiteck.com/blogs/cong-cu-ai-sang-tao/chon-nen-tang-tts-cho-sang-tao-noi-dung)
- ElevenLabs Vietnamese: natural but errors on Sino-Vietnamese and numbers — [topungdung.net](https://topungdung.net/app/elevenlabs); wrong-model pitfall: choosing Multilingual v2 gives poor Vietnamese — summarised in search results from [toponseek](https://www.toponseek.com/blogs/elevenlabs-la-gi/)
- TOS blog ranks Vbee first for regional-voice needs and domestic support — [toponseek](https://www.toponseek.com/blogs/elevenlabs-la-gi/)
- FPT claimed its new voice "better than 'chị Google'" (vendor PR) — [chungta.vn](https://chungta.vn/cong-nghe/giong-moi-cua-fpt-ai-chat-hon-chi-google-1123692.html)

### Inferences
- The only reliable selection method is a short A/B with the same Southern-dialect paragraph (with JoJo names in phonetic spelling) across ElevenLabs v4 (library Southern female or instant clone), Gemini 3.8 Flash TTS, Google Chirp 3 HD vi-VN, Viettel Southern female, FPT Lan Nhi, judged by the owner's ear.

### Gaps
- No Reddit/YouTube creator blind tests for Vietnamese were found; Vietnamese forum threads (voz, tinhte) not searched within budget.
