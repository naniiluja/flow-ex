# n10: Quiz/trivia/guessing Shorts (A) and language-learning Shorts (B)

Date of measurement: 2026-11-27. Window: Shorts published 2026-10-28 to 2026-11-27. Tool: YouTube Data API (youtube-josie). `search.list` calls used: 4 of 4 (2 per niche; no quota error). All other numbers come from videos.list, channels.list and playlistItems.list.

Method caveats (read first):
- `search.list` with `order=viewCount`, `q`, `videoDuration=short`, `publishedAfter` did NOT return strictly view-sorted lists (e.g. a 0-view video listed before an 11.7k one in the quiz query). Each query returned at most 25 items. Treat the sample as "top of a relevance-limited pool", not the true top of the niche. A viral quiz Short from a channel that does not match my four query strings could be missing. `totalResults` is only a relative indicator (Q1 quiz: 96,666; Q2 quiz/WYR/IQ: 233; Q3 learn English: 1,000,000 (cap); Q4 Spanish/Korean/Japanese: 6,574).
- `videoDuration=short` in the API means under 4 minutes, so some "Shorts" below are 1:19 to 3:04 and may not be vertical Shorts. Durations are listed.
- Channel `country` is the creator's self-set country, NOT audience geography. No audience analytics are available for third-party channels.
- Channel `publishedAt` can be a rebrand/re-creation date, not the true first upload.

---

# A. Trivia, quiz and guessing-game Shorts

## Verdict
Demand exists but is weak and unproven for a brand-new small channel: in the measured window the best small-channel quiz Short in my sample reached 11,743 views, and there is no outlier (channel under 10k subs AND Short over 100k views). Typical new quiz channels sit at a ~1,000-view floor per Short. Big players exist (Quiz Blitz 2.51M subs) but their huge hits are old and mostly long-form "guess in 3 seconds" videos. The policy risk (template-based = "generic or repetitive content") is the highest of any niche I looked at, and the made-for-kids trap reduces comments/ads. Best sub-niche to test if at all: general-audience (not kid-styled) geography/"name 3 ..." mini-quizzes with a different visual treatment per video, plus occasional long-form compilations. Main risk: YPP rejection/demonetization for template sameness, and low RPM. Confidence: medium (that it is a poor first bet for a 2-subscriber channel); low-to-medium on the size of the ceiling because the search sample is limited.

## Demand table (top measured quiz Shorts, 28-day window)

| # | Video (id) | Views | Dur | Channel (id) | Subs | Videos | Channel created | MFK |
|---|---|---|---|---|---|---|---|---|
| 1 | Can You Name 3 Countries Starting With C? (u-9NaDV3qcA) | 11,743 | 12s | Quizzzen (UC6Z2BfFaiEfP_W6BJLtOgOQ) | 476 | 322 | 2025-12-18 (US) | false |
| 2 | Can You Name 3 Countries Starting With N? (HYCX7nSVBFw) | 7,894 | 12s | Quizzzen | 476 | 322 | same | - |
| 3 | Wait for the Reveal... Guess This Flag #4 (VtIDJJyibV8) | 5,911 | 15s | CountryBall Factory (UCKFvmoZw2p4JD0ynRYdH8jw) | 2,010 | 45 | 2026-07-15 | false |
| 4 | Synonym Quiz (Q-Q68l_PrVs) | 2,698 | 9s | Quizzzen | 476 | 322 | same | - |
| 5 | Three Animals That Starts With T? (HXUOFvC1N4w) | 2,455 | 12s | Quizzzen | 476 | 322 | same | - |
| 6 | #flagchallenge #flagexpert ... (NxIHB9sp5_8) | 1,555 | 11s | Challenging mind (UCK4xoXbngxMUj3cvNms-a7Q) | 284 | 239 | 2026-08-18 (IN) | false |
| 7 | Synonym Quiz! What Us Your Score? (mITFDc8BLQQ) | 1,410 | 40s | Quizzzen | 476 | 322 | same | - |
| 8 | What would you choose? #iqtest (KH-snfWtnvA) | 1,369 | 38s | F-Quizes. (UC9c5J-K9Kduit1hc50M4lxw) | 93 | 19 | 2026-08-26 | - |
| 9 | 99% CAN'T GUESS ALL 5 FLAGS! (zzFryH4AFBk) | 1,330 | 42s | QuizVerse Shorts (UCdZNxrY0fiaW3dXKkWooL_Q) | 24 | 15 | 2026-10-28 (US) | - |
| 10 | Would you rather... Spooky edition (oHmUTnK2_hQ) | 1,304 | 46s | Brain Snack (UCF01tHZdg8zDQqshiyxKifA) | 335 | 242 | 2026-10-07 (LV) | - |

Other measured: Quiz Horizon (UCMbZNjD10NIjxTf6XnULXAQ, 36 subs, 56 videos, TR) car-logo challenge Shorts 431-1,247 views at 1:19; Cognor Quiz (35 subs, US) 1,178; Story AI (3 subs) 1,214. Outliers (<10k subs and >100k views): none in the quiz sample.
Source: YouTube Data API videos.list / channels.list, 2026-11-27.

Big established quiz channels (not new; for supply/ceiling): Quiz Blitz, 2,510,000 subs, 561M total views, 1,196 videos, created 2023-02-21, US; its top videos are from 2023-2025 (27.4M "Guess 120 Animals in 3 Seconds"; 15.2M KPop Demon Hunters character quiz; 13.1M all 195 flags), and its newest upload had 8,510 views after 7 hours — [vidIQ Quiz Blitz](https://vidiq.com/youtube-stats/channel/@quizblitz_/) (third-party estimator, figures as scraped 2026-11-27). Quiz Rainbow, 1,000,000 subs, whose five most recent uploads are all long-form and got 417 to 19,825 lifetime views — [vidIQ Quiz Rainbow](https://vidiq.com/youtube-stats/channel/@quizrainbow05/videos/).

## Repeatability
Measured on the last 12 uploads of each small channel (playlistItems of uploads playlist, then videos.list):
- Quizzzen (476 subs): median ~1,000 views per Short (range 53 to 7,894 across the last 12; one earlier 11,743). 0 videos over 100k. Pattern: flat ~1k floor with occasional 3-8k; lifetime 777,380 views / 322 videos = ~2.4k average.
- Challenging mind (284 subs, flag Shorts at 8-11s, 239 videos): median ~1,070, tightly clustered 560 to 1,589, 0 over 100k. Extremely repeatable but at a ~1k ceiling.
- Brain Snack (335 subs, ~5 uploads/day, "Would you rather" and quizzes): the first 15 Shorts (Oct 28-Nov 13) each got 854 to 1,304 views (very uniform); the last 12 uploads (Nov 22-26) have median 2 views (0,0,0,1,1,1,3,4,46,82,242,1,088). Looks like a decline or a distribution test failing. Inference: the uniform ~1k is a new-channel seeding floor, and the later collapse suggests either saturation of identical content or a quality/spam classification.
- CountryBall Factory (2,010 subs): its real hits are long-form (9-11 min "Making Every Middle East Countryball" 273,842 views; Oceania 195,429), not quiz Shorts; the one guess-the-flag Short got 5,911. So the repeatable engine is ASMR-style making videos, not quiz Shorts.
Verdict on repeatability: no small quiz Short channel in the sample shows 100k+ hits; the pattern is a flat ~1k floor. Declining or flat results; no repeatable breakout found.

## Supply
Crowded by the ~1k-view long tail: Q1 totalResults 96,666 for "guess the flag/logo/movie quiz shorts" in 30 days (relative indicator only); Q2 (WYR/IQ/general knowledge) 233. At the top are established channels with 1M-2.5M subs posting both long and short formats (Quiz Blitz, Quiz Rainbow). Many tiny, recently created (Aug-Nov 2026) channels with 3-476 subs post daily with near-identical templates (Quizzzen, Brain Snack, Challenging mind, QuizVerse, Quiz Horizon). Inference: low barrier to entry means many identical channels competing for the same ~1k seed audience.

## Audience and demand type
Evergreen formats (flags, countries, emoji, logos, "would you rather"); seasonal edits (Christmas, Halloween) appear in titles. Audience unmeasured: no audience analytics for third-party channels. Many creators are in IN/TR/LV/US (self-set country). Quiz audiences skew young; the channels themselves often add kid-oriented titles ("Fun Learning with Mika & Chichi"; a "Quizzes for Kids" playlist surfaced in search). Inference: a large share of the audience is children/teens, which collides with the made-for-kids rules below.

## Faceless production
Fully faceless and highly automatable: 9-15 s text + image templates (Quizzzen 9-14s; Challenging mind 8-11s). Cost per Short: minutes if scripted/templated (Inference). Needs: TTS or none, flag images (public-domain/Wikimedia-style assets are the safe choice; Inference, not verified here), no music or a royalty-free bed. Guess-the-logo/movie/song formats rely on trademarked logos, film stills, or song audio: Content ID/claim risk (Inference; no source checked). Own screen recordings and Blender animation (e.g. 3D flag flipbook like CountryBall Factory) can differentiate.

## Monetization and policy
- Inauthentic content: YouTube Help states generic or repetitive content "includes content that looks like it's made with a template" or "may feel repetitive to viewers after watching several videos in a row from the same channel"; non-exhaustive examples include "Similar or repetitive content with low educational value, commentary, narratives, or minimal variation across videos", "Image slideshows, templated storylines, or scrolling text with minimal or no narrative, commentary, or educational value", and "AI-generated content made with generic or unoriginal templates giving the impression of mass production" — [YouTube channel monetization policies](https://support.google.com/youtube/answer/1311392). The same page says reused-content policy is separate (commentary, clips, compilations, reaction) and was not changed.
- Tubefilter (2026-07-13) describes a reworked guidance with three categories: generic/repetitive content, unsatisfying/off-putting content, AI personas on sensitive topics; it does not mention quizzes — [Tubefilter](https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update). The YouTube Help page I fetched mentioned only the 15 July 2025 update; the July 2026 wording is from Tubefilter only (not confirmed on the primary page).
- Does the quiz template fall under it? No source says "quiz" is banned and none documents a quiz-channel demonetization. Inference: a fixed layout where only the question text changes fits "minimal variation across videos" closely, so this is the format most exposed to a Partner Program "inauthentic" rejection or channel-level demonetization. Mitigation (Inference): vary visual treatment, add real commentary/explanations ("why"), change structure every video, and avoid posting dozens of identical clones per day.
- Made-for-kids (MFK): YouTube lists factors including child actors, "characters, celebrities, or toys that appeal to children, including animated characters", "language ... intended for children", "activities that appeal to children, such as play-acting, simple songs or games, or early education"; "Mixed audience content ... is considered a type of made for kids content"; animation alone does not qualify ("Animated content that appeals to everyone" is general audience) — [Determining if your content is made for kids](https://support.google.com/youtube/answer/9528076). Consequences: comments, notifications and personalized ads are restricted/turned off on MFK content; misdesignation may bring "compliance issues with the FTC or other authorities, and we may take action on your YouTube account"; YouTube overrides settings only "in cases of error or abuse" — [Set your audience](https://support.google.com/youtube/answer/9527654), [MFK FAQ](https://support.google.com/youtube/answer/9684541). Only contextual ads can run on MFK — [PlacementGraph](https://www.placementgraph.com/resources/made-for-kids-youtube-ads) (secondary).
- Measured: in my API sample all adult-style quiz Shorts had `madeForKids=false`, and the English-for-kids hits in niche B are `madeForKids=true` with 0 comments.
- How to avoid being flagged (Inference from the factor list): no cartoon mascots, toys or nursery-style songs; adult-oriented language and topics (geography, history, IQ-style puzzles); do not tag titles/metadata for kids ("Fun Learning with Mika & Chichi" type); set audience honestly per video. Do not game the setting.
- RPM: no quiz-specific RPM found. General: Shorts RPM across niches $0.02 to $1.48 and US-audience Shorts RPM $0.328 per 1,000 views (AIR Media-Tech 274 channels, via [Mubert](https://mubert.com/blog/youtube-rpm-by-niche-and-country), secondary). Shorts revenue comes from a shared pool and creators keep 45% of their allocation (same source).
- Advertiser-friendliness: quizzes are brand-safe; "hate speech"/sensitive topics are rare in this niche (Inference).

## Risks
1. YPP rejection/demonetization for template sameness (highest).
2. Kid-skewed audience yields MFK designation (no comments, contextual ads only) or mixed-audience classification.
3. Ceiling: flat ~1k views per Short for new channels in this sample; Brain Snack's late collapse suggests saturation.
4. Copyright/Content ID for logos, movie stills and songs.
5. Reach is rate-limited by the 2-subscriber start (no prior signal).

## Gaps
- No view-sorted global top list of quiz Shorts (search sample not strictly sorted; only 4 searches allowed). A viral small quiz channel using other keywords (emoji, brain teasers, "find the odd one") may be missing.
- No audience geography/age data; no quiz-specific RPM; no creator post-mortem of a quiz channel demonetized under the 2025/2026 policy.
- Effect of MFK on Shorts reach: only an unverified Reddit thread title ("Shorts get 0 views because comments are disabled (child detected)") — [r/youtube](https://www.reddit.com/r/youtube/comments/1qazp7z/youtube_shorts_get_0_views_because_comments_are/); page not fetchable. SSRN paper "COPPAcalypse?" on the settlement's impact on kids content (https://papers.ssrn.com/abstract=4430334) could not be fetched.

---

# B. Language-learning Shorts (English for learners; Spanish/Korean/Japanese for English speakers)

## Verdict
Demand clearly exists and is large, and small-channel outliers exist: THAKUREE (7,840 subs) has 16 Shorts over 100k views in 38 uploads from Nov 1-20; FluentEasy (6,990 subs) and Speak With Flow (6,380 subs) each have a 424k-446k hit. But (1) the biggest numbers are English-vocabulary-for-kids on 5-12M-sub Indian/French channels, made-for-kids, comments off, not reachable for a new channel; (2) the audience for English-learning Shorts looks South Asian (creator countries IN/PK/BD, Hindi/Urdu/Malayalam titles), so ad rates are low; (3) the one "for English speakers" sample (Spanish/Japanese/Korean tiny channels) shows no outliers except THAKUREE's Korean cards, which look mass-produced and collapsed in the last 7 days. Best sub-niche to test first: real-life English conversation/phrase scenes for non-native learners (FluentEasy format: 12-upload median ~11k views, consistent, no kid designation), with an A/B test of a Korean-words-for-English-speakers series at low cost. Main risk: low RPM audience plus the inauthentic/template rule. Confidence: medium (demand high; monetization and repeatability partly unproven).

## Demand table (top measured language Shorts, 28-day window)

| # | Video (id) | Views | Dur | Channel (id) | Subs | Videos | Country | MFK |
|---|---|---|---|---|---|---|---|---|
| 1 | Compound Words for Kids: Eggplant, Pancake (Zbhepn2GfXM) | 38,526,352 | 20s | Adi Connection (UCy_DlTwLI812Lh-OIKYrwrQ) | 5.58M | 1,114 | IN | true |
| 2 | This Is Big, Bigger, Biggest (4HmMbgTXjsU) | 30,828,837 | 21s | Anokha (UCnAh77mRKbACPlEEEdSFAFw) | 6.59M | 453 | IN | true |
| 3 | Compound Words for Kids: Basketball... (qIKE4eQ_JN8) | 7,121,844 | 20s | Adi Connection | 5.58M | 1,114 | IN | - |
| 4 | Easy English: combine two words (jc8G6eIdUhg) | 2,516,365 | 23s | Kidi Fun (UCKG_7KqdGT4YceIh-lCfNUA) | 12.1M | 663 | FR | true |
| 5 | I'm Switzerland: 6 Country Idioms (suN2SAkFFpU) | 2,215,409 | 1:29 | Riya (UCRekq5ThFOgQnpceQjLTcyA) | 19.9k | 38 | IN | - |
| 6 | English Idioms with Countries (mTuLPDVpl4Q) | 1,319,286 | 33s | English In General (UC6ZkcQGAj_C7HT3PRGosXVA) | 1.53M | 361 | - | - |
| 7 | Learn Simple Korean Words (r4jV3e5Na3M) | 1,203,668 | 7s | THAKUREE (UCckKyZbWq6N8h8pbq_-LEYQ) | 7,840 | 100 | (en-IN metadata) | false |
| 8 | Learn Korean Family Members' Names (55i51fuAzv4, Nov 2) | 1,784,469 | 6s | THAKUREE | 7,840 | 100 | - | false |
| 9 | 20 Daily Use English Sentences with Urdu Meaning (GH98li-ykPE) | 835,341 | 2:13 | English With Ez (UCUiG_i9eYa8JJn6Q5wyaM4g) | 58.4k | 285 | PK | - |
| 10 | Silent Letters in English (l2StbG28DSA) | 746,207 | 9s | English Grammar Shorts (UCaO079p2sWyaNL1Jz5wxWmQ) | 17.6k | 823 | IN | false |

Small-channel outliers (<10k subs, >100k views) measured:
- THAKUREE (7,840 subs, 12.97M total views, 100 videos): 55i51fuAzv4 1,784,469 (6s), r4jV3e5Na3M 1,203,668, BzPVQO5y7W8 587,739, xcYtfdUKNGo 531,440, Ny7hxb5I-Z0 425,880, XoNo9-wAaeY 340,456, 4h8KXopTlyg 300,183, k_WAkMqnHIQ 252,384 (6-8s each, all `madeForKids=false`).
- Speak With Flow (UCzOvoO51k9XzfqpZlu3Rk0Q, 6,380 subs, IN): 20tJry1ihl4 "A Little Act of Kindness" 446,245 (16s); nRT8-ne4yps "How to Offer Your Seat in English" 86,827 (16s).
- FluentEasy (UCN2qH8YMggqNLMjA6w_j6KQ, 6,990 subs, BD): mccgHckMv-0 "English Conversation on the Bus" 424,886 (20s).
- Royal Gurukul Spoken English (UC1skb34xumWiQ2mofOcB2FQ, 2,840 subs, IN): smyOMEswAdI Diwali firecracker names 544,686 (16s); a school/hostel channel, the hit is a one-off.
Tiny English-speaker-targeted channels (Kotatabi Japanese, 62 subs: 1,074 views; KoKo Vocabulary App, 16 subs: 78-1,213; Just Speak Spanish, 15 subs: 136-174; Vamos Nihongo 574) show no outliers.
Source: YouTube Data API 2026-11-27 (videos.list, channels.list).

## Repeatability
Last ~12 uploads (Nov 2026), views:
- THAKUREE: uploads Nov 1-20 (38 videos): median ~75k, 16 of 38 (42%) over 100k, ceiling 1.78M. Uploads Nov 21-27 (last 12): median ~4.8k, max 34,342, 0 over 100k. Two readings: a hit batch followed by a fade, or an ongoing decline (Inference: cannot distinguish with the data; 7-day-old Shorts are not immature). Engagement is very thin: 43 comments on 1.78M views; 7,840 subs for 12.97M views. Titles carry stray "**" markdown, which suggests scripted/AI-generated production (Inference). This is the channel most likely to be flagged as inauthentic template content.
- FluentEasy (190 videos): last 12 median ~11.1k (range 993 to 45,619), 0 over 100k (earlier 424,886). Steady, repeatable mid-range.
- Speak With Flow (134 videos): short-form median ~1.4k over the last 8 Shorts with one 86.8k outlier; long videos (10-33 min) get 51-82 views. One-off hits (446k, 87k), not a stable engine.
- English Grammar Shorts (17.6k subs, 823 videos, 6-8s): last 12 median ~19.3k (4,415 to 56,014), plus earlier 746k and 691k; mixes motivation/study content. Repeatable but low-effort format.
- Riya (19.9k subs, only 38 videos, celebrity-quote to English word format, 34-70s): last 12 median ~19.0k (7,853 to 88,328); a Nov 8 video hit 2.2M. Uses celebrities' names in titles (likeness/copyright exposure; Inference).
- Royal Gurukul: median under 1k; one 544k hit is a one-off.
Verdict: three distinct patterns exist: consistent mid-teens-thousands (FluentEasy, English Grammar Shorts, Riya), spiky one-offs (Speak With Flow, Royal Gurukul), and a hit-then-fade channel (THAKUREE).

## Supply
Extremely crowded at the top: Kidi Fun 12.1M subs, Anokha 6.59M, Adi Connection 5.58M, English In General 1.53M, Learn with Ashmeet 497k subs (Shorts 513k-724k views), FEWGROW21 117k subs. Q3 "learn english vocabulary phrases" returned totalResults capped at 1,000,000 (relative indicator only: the densest query of the whole task). Q4 (Spanish/Korean/Japanese) 6,574, far less dense, and its measured results were mostly tiny channels plus a daily-posting spam-like "KoKo | Vocabulary App" (16 subs, 99 videos, near-identical titles). Inference: English-for-learners is saturated at the top but still gives mid-size channels (7k-20k subs) 10-50k views per Short; "language X for English speakers" is thin but the evidence of demand for it in this sample is mostly THAKUREE.

## Audience and demand type
Evergreen. Two distinct audiences:
1. Non-native English learners (the bulk of the measured views): creator countries IN, PK, BD, Hindi/Urdu/Malayalam-language titles; kids' English vocabulary channels IN and FR. Intent: school/exam English (hashtags #ssc, #ssccgl in Riya titles), spoken English. Audience geography is not measured; the creator-country evidence indicates South Asia.
2. English speakers learning another language (Korean, Japanese, Spanish). Demand signal from Duolingo's 2025 report: global top 10 English, Spanish, French, Japanese, German, Korean, Italian, Chinese, Portuguese, Hindi; Japanese rose to #4 and Korean to #6 — [Duolingo 2025 Language Report](https://blog.duolingo.com/2025-duolingo-language-report/). Duolingo saw 22% growth in US Korean learners over a year, driven by KPop Demon Hunters — [NYT 2026-01-31](https://www.nytimes.com/2026/01/31/us/kpop-demon-hunters-korean-lessons.html) (search snippet only; page not fetchable). Korean demand is partly event/trend-driven (K-pop film), Spanish is the structural US demand; English-for-learners is structural (English is the #1 studied language in 154 countries per Duolingo).
Inference: a US-first English-speaker audience is real but small in my sample; the measurable scale is in non-US English learners.

## Faceless production
Format works without a face and is cheap: 6-20 s text cards with TTS (THAKUREE 6-8s; English Grammar Shorts 6-8s); 15-60 s animated two-character conversations with captions (FluentEasy, Speak With Flow: likely AI/TTS voices; Inference). All feasible with TTS + simple 2D/3D animation (Blender) + text-on-screen. No licensed footage is needed; music optional. Copyright risk low unless celebrities/movie clips (Riya-style) or song lyrics are used. Time per Short for cards: minutes if templated; for scene-based conversations: tens of minutes to an hour (Inference).
Accuracy for a non-native creator: I found no source setting a requirement. Inference: for English lessons, pronunciation errors and unnatural phrasing are the main credibility risk, so use high-quality native-sounding en-US/en-GB TTS and a proofreading pass (LLM plus a native check); for Korean/Japanese, romanization and TTS accuracy must be verified against a dictionary. Evidence that creator nativity is not a barrier: successful channels are registered in BD/IN/PK (country field), though their nativity is not known.

## Monetization and policy
- Same inauthentic-content text applies: "scrolling text with minimal or no narrative, commentary, or educational value" and "minimal variation across videos"; language cards have educational value, which is a mitigating factor in the quoted wording but a 6-second word card repeated daily is exactly "minimal variation" (Inference) — [YouTube Help](https://support.google.com/youtube/answer/1311392).
- Made-for-kids: English-for-kids channels are `madeForKids=true` (Adi Connection, Anokha, Kidi Fun: verified via API) and show 0 comments — this explains why the 38M/30M Shorts have no engagement signal. Early-education content ("educational content for preschoolers", "early education") is explicitly a MFK factor — [YouTube Help](https://support.google.com/youtube/answer/9528076). For adult-targeted lessons, MFK was false on THAKUREE, FluentEasy, Speak With Flow, Riya and English Grammar Shorts. Avoid kid framing (cartoon mascots, "for kids", nursery tone).
- Policy re expert personas: AI personas on health/legal/finance get demonetized; language teaching is not a sensitive topic (Tubefilter), but note an AI teacher presenting as a human expert is a gray area (Inference).
- RPM: no language-learning Shorts RPM found from a reliable source. Context: AIR Media-Tech country CPM (June 2025): US $14.67, India $0.74, Pakistan $0.53, Bangladesh $0.53 (about 28x gap US vs PK/BD) and US-audience Shorts RPM $0.328 per 1,000 views — both via [Mubert](https://mubert.com/blog/youtube-rpm-by-niche-and-country) (secondary). Education-niche Shorts RPM "$0.04-$0.15" appears in a low-quality secondary snippet — [Fluxnote](https://fluxnote.io/guides/youtube-shorts-rpm-education-niche) (unverified). Inference: a South Asian-heavy English-learner audience monetizes at a small fraction of a US audience; 1M views there could be worth single or low double-digit dollars. Income may come mainly from other routes (affiliate apps, courses; Fluxnote claims course conversion, unverified).

## Risks
1. Low RPM audience (South Asia) conflicts with the US-first goal.
2. Template/mass-production classification (THAKUREE-style 6-second cards, daily posting).
3. MFK designation if the content is kid-oriented (comments disabled, contextual ads).
4. Accuracy/credibility as a non-native creator teaching English or Korean/Japanese.
5. Saturation by 1M-12M-sub incumbents in "English vocabulary", and hit-then-fade volatility (THAKUREE).
6. Celebrity-name hooks (Riya) carry likeness/trademark risk.

## Gaps
- No audience analytics (country/age) for any channel; geography is inferred from creator country and title language only.
- No reliable language-learning Shorts RPM; no creator post-mortem found; no source on how accurate a non-native creator must be.
- THAKUREE's recent decline cannot be explained from public data; I did not confirm whether its channel was re-created (API created date 2026-09-30 with 100 videos).
- No US-targeted "learn Spanish/Japanese" Short outlier found in a 25-result search sample; a different keyword set (e.g. "Spanish phrases for travel", "Japanese for beginners") might find one.
- NYT and Reddit pages could not be fetched (only search-result snippets used).
