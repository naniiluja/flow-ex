# N02: Smartphones/gadgets (A) and PC/hobby hardware (B), English Shorts demand, window 2026-10-28 to 2026-11-27

Method notes (read first)
- YouTube Data API via `mcp__youtube-josie__call_api`. Used exactly 4 `search.list` calls (type video, videoDuration short, publishedAfter 2026-10-28, order viewCount, relevanceLanguage en, regionCode US): A1 "iPhone Samsung Pixel phone tips review", A2 "smartphone gadget news new tech", B1 "gaming PC GPU build mechanical keyboard", B2 "desk setup headphones PC hardware". No quota error. Everything else is `videos.list`, `channels.list`, `playlistItems.list` (1 unit each).
- Caveats on the search data: A1 returned only 2 items (resultsPerPage 2) despite totalResults 99,516, an API anomaly; `order=viewCount` results are only roughly sorted; B1 and B2 top results were low-view. So the search sample is NOT a census. Several of the best-performing Shorts below were found through channel upload playlists (marked "uploads"), not through search. `totalResults` is a relative indicator only.
- "Shorts" here means videos returned by `videoDuration=short` or in a Shorts-only channel's uploads; some are 1-3 min (YouTube allows up to 3 min).
- All view counts were read on 2026-11-27, so videos from the last 1-3 days are not mature.
- Labels: facts carry a video id, channel id or URL. "Inference:" marks my reasoning.
- Pricing/availability background (iPhone Duo, memory crisis, Nvidia supply) comes from web search in the same window; where only a low-quality aggregator carries a number I say so.

---

# NICHE A: Smartphone and gadget news, comparisons, reviews, tips

## Verdict
- Demand is real and large, but the measured top is dominated by (1) big or mid channels and (2) hands-on or on-camera formats. In this window I found NO English small-channel outlier by the literal definition (channel under 10k subs and a Short over 100k views). Closest: Technical Mehedi (6,100 subs) at 99,411 views on a concept-render Short; Loko_tech7 (6,500 subs, channel created 2026-06-29) at 53,368.
- Best sub-niche to test first: faceless **phone tips and "how to use X" explainers (iOS/Android settings, new-feature walkthroughs) plus short "why does this phone news matter" explainers**, built on screen recordings (iOS Simulator on the requester's Mac) and spec/text graphics. Evidence for the format: tips Shorts on Johnny's channel at 310k-533k, and a tips Short from a Telugu-audio channel at 251k.
- Main risk: the headline hits (iPhone Duo) are event-driven and decay in days to weeks, and the proven repeatable winner (Johnny) appears to rely on physical devices. A faceless, device-less copy has measured ceilings of 50-100k views with median 7-9k.
- Confidence: HIGH that English demand exists; LOW-MEDIUM that a faceless 2-sub channel reproduces the winners (no measured small faceless outlier above 100k; best small-channel evidence is two channels with medians of 7k-9k).

## Demand table (top Shorts in window; "(uploads)" = found via channel uploads, not search)
| Video (id) | Title | Views | Dur | Channel (subs / videos / created) | Published |
|---|---|---|---|---|---|
| k1pQID3I3VY (uploads) | WHO HURT MOTOROLA?! | 2,192,920 | 1:01 | Johnny (108k / 306 / 2023-12-17) | 2026-11-10 |
| 0-SP-hRbN3o | iPhone Duo vs Pixel 11 Fold - SPEED TEST | 1,311,734 | 0:52 | TechDroider (1.05M / 2,693 / 2014, IN) | 2026-10-29 |
| 1zq9Mk6C4Xc (uploads) | UPGRADE TO THE IPHONE 20 | 800,664 | 1:01 | Johnny | 2026-11-21 |
| Xw4KGIHTXxE (uploads) | DURABILITY testing a CHINESE Phone | 663,173 | 1:06 | Johnny | 2026-10-29 |
| JEJCh9S_wv8 | Is the IPHONE DUO worth BUYING?! | 584,931 | 1:23 | Johnny | 2026-11-23 |
| QTcG-zvpWSE (uploads) | HOW TO use your iPhone DAY 4 | 533,393 | 1:11 | Johnny | 2026-11-09 |
| d7V8s3p663A (uploads) | HOW TO use the iPhone DUO | 490,400 | 1:15 | Johnny | 2026-10-25 |
| HCyO1b6ouJA | Best Chatgpt Tricks | 251,479 | 0:29 | MSquare Tech (audio language tag te) | 2026-11-18 |
| 1jTkpf4QcoY | Tamil-language "old RAM in new phone" | 232,000 | 1:29 | Tamil Tech MrTT (audio ta) | 2026-11-08 |
| w6fHeFraYhQ | Motorola Ki Sabse Badi Galti! Signature 27 | 165,907 | 0:58 | Techfish (audio hi) | 2026-11-04 |
| K_VUeXi1zKc (uploads) | Galaxy S27 Ultra 5G First Look (concept) | 99,411 | 0:16 | Technical Mehedi (6.1k / 243 / 2026-08-01, US) | 2026-11-23 |
| Vq1HrESQoz4 (uploads) | iPhone Depends on Samsung! | 53,368 | 0:25 | Loko_tech7 (6.5k / 103 / 2026-06-29) | 2026-11-23 |

Notes: Of the 27 videos returned by A1+A2, at least 11 carry non-English `defaultAudioLanguage` (hi x7, ta, te x2, ur) despite `relevanceLanguage=en`, so the search "English" filter is leaky. Source for all rows: videos.list / channels.list, 2026-11-27.

## Repeatability (last 15 uploads each, uploads playlist = "UU" + channelId minus "UC")
- **Johnny (UCmtuKvd44YRQbtCcC1Xs0KA)**, Shorts-only, ~2.3 uploads/week ([prepublish.ai](https://prepublish.ai/youtube-channel/johnnyytech)): 15 uploads 2026-10-24 to 11-27, median 328,638 views, 10 of 15 over 100k, max 2,192,920, min 10,074 (7 hours old). NOT a one-off. Same source lists older hits: 3.5M ("I bought the most UNIQUE Samsung phone", Jul 23), 3.1M (Sep 26), 2.7M ("I BOUGHT a CHINESE Phone", Oct 11). Format signals: first-person hands-on ("I bought", durability, returning a phone), a numbered tips series ("HOW TO use your iPhone DAY 4"). Descriptions are empty (k1pQID3I3VY, 1zq9Mk6C4Xc). Inference: this is a physical-device channel; I could not verify whether faces appear. The same title "WHO HURT MOTOROLA?!" was posted twice (Nov 10: 2.19M, Nov 16: 77.8k), a re-post test that shows how much variance there is for the same content.
- **Loko_tech7 (UCaOsSHyg22B9TFn-C4Fe8Yg)**, 6.5k subs, created 2026-06-29, 103 videos, 2.52M channel views: median of last 15 = 8,972; zero over 100k; max 53,368; 20-36 s business/spec explainers ("iPhone Depends on Samsung!", "Why Are Smartphone Companies Removing Chargers?" 41,598). A "Why Are Smartphone Prices Increasing Worldwide?" Short got only 1,640 (Nov 24), even though phone price rises are a live story (below). Posts about 3/day.
- **Technical Mehedi (UCdXeyqJ80_nhhRTBkSobtAw)**, 6.1k subs, created 2026-08-01, 243 videos, 3.5M views: median 7,252; zero over 100k; max 99,411. 11-21 s "first look" Shorts on phones that do not exist ("Galaxy S27 Ultra", "Xiaomi 18 Pro Max"); the description of K_VUeXi1zKc admits "based on a smartphone concept and speculative features".
- **Alisentech (UCdScaN5fJg3C1Si1-regxHQ)**, 73.8k subs, created 2026-02-21, 113 videos, 37.7M views: median of last 15 = 3,526; zero over 100k; max 21,102. Lifetime views per video (~333k) are far above the current median. Inference: it had earlier hits that did not repeat, a clear one-off/decay pattern.
- **thebizbuzzwire (UCjwc9KRgF-xiDYYYRi3yHSQ)**, 26 subs, 31 videos, created 2026-08-19: median of last 15 = 689; best 8,231 (non-tech). Generic news-clip Shorts on a new channel are a negative example.
- Inference: the only repeatable winner in my sample is the established 100k-sub, device-in-hand channel; the small faceless-style channels hit a ceiling around 50-100k.

## Supply
- `search.list` totalResults: A1 99,516 (anomalous, 2 items returned), A2 933,168; for comparison B1 7,254, B2 14,628. Relative only: the broad phone/gadget query space is 60-130x larger than the PC-hardware queries I used.
- Large channels: TechDroider 1.05M subs posting daily-scale Shorts (2,693 videos); Mrwhosetheboss 23.1M subs, SuperSaf 2.26M, Austin Evans 5.87M, Brandon Butch 1.44M, C4ETech English 1.83M ([prepublish.ai](https://prepublish.ai/youtube-channel/mrwhosetheboss), [supersaf](https://prepublish.ai/youtube-channel/supersaf), [austinevans](https://prepublish.ai/youtube-channel/austinevans)); long-form heavyweights cover the iPhone Duo with 400k-774k-view videos in the window (e.g. fpt. 607K subs, 400,477 views; [YouTube](https://www.youtube.com/watch?v=xEwMuwdXiJw)).
- Inference: crowded at the top, with a very long tail of Hindi/Tamil/Telugu/Bengali-language and low-effort concept/"first look" channels. Dense, saturated niche.

## Audience and demand type
- Event-driven core: Apple announced iPhone Duo on 2026-09-09 ([Apple Newsroom](https://www.apple.com/newsroom/2026/09/apple-unveils-iphone-duo)); sales began ~2026-10-23 at about $2,000 with scarce supply ([Reuters](https://www.reuters.com/business/retail-consumer/apple-bets-iphone-duo-can-remake-foldable-market-sales-begin-2026-10-22)). Chinese press on 2026-11-23/24 reports third-party prices already under list and sales below expectations ([Jiemian via QQ](https://news.qq.com/rain/a/20261123A08SEJ00), [Yicai via Sina](https://news.sina.cn/2026-11-24/detail-inizvuzi4786012.d.html)).
- Measured decay: Johnny's Duo-specific Shorts: Oct 24-27 = 328k-490k; Nov 2 "Folding the iPhone Duo 75,000 TIMES" = 73k (3 weeks after the announcement, 10 days after sales). The Nov 27 Duo Short is 10k after ~7 hours. Inference: a Duo Short loses most of its pull in about 1-2 weeks, but the "durability/flaw/return" angle kept producing 300k+ for about a week.
- Evergreen layer: "how to use your iPhone" tips Shorts (435k-533k) and settings tips (MSquare Tech "Change this 8 Settings to Save Your Battery", 80,382 views, te audio).
- Macro hook with a long runway: Counterpoint forecasts smartphone shipments -14% in 2026 and -6% in 2027 because of memory costs ([Counterpoint](https://counterpointresearch.com/en/insights/global-smartphone-shipments-to-fall-6-in-before-memory-led-rebound-in)); reported 2027 target cuts: vivo 85M to 60M, Xiaomi 120M to 90M, Samsung 232M to 210M, Apple 233M to 220M, from Jiemian via [Android Authority](https://www.androidauthority.com/smartphone-makers-reduce-shipment-targets-2027-3739223/) (reported, unconfirmed); memory is 54% of a budget phone's parts cost, up from 20% a year ago ([Seoul Economic Daily](https://en.sedaily.com/business/2026/11/12/memory-costs-hit-54-percent-of-budget-smartphone-parts-bill)). Black Friday is 2026-11-27 ([PC Game Check](https://pcgamecheck.com/blog/best-gaming-pc-black-friday-deals-what-to-expect-2026)).
- Who watches: no sourced audience demographics (age, country) found for English tech Shorts. Gap. Weak available sources (Tubular Labs gender-by-category data is from 2013-2014) were not used.

## Faceless production
- Works without a face: spec comparisons, "who makes the money" business explainers (Loko), tips from screen recording, news explainers over press images. Cost per Short: roughly 20-40 minutes with a script template, TTS and stock/press imagery (Inference).
- Own screen recordings: the requester has Xcode and iOS Simulator (per the project CLAUDE.md), so iOS settings/feature tips are recordable without owning an iPhone. Simulator lacks some hardware features (camera, sensors), so tip topics must be software-only (Inference).
- Without the product: manufacturer press footage/images. Apple publishes a Rights and Permissions page for use of its photography and video ([Apple Legal](https://www.apple.com/legal/contact/rights-permissions.html)) and trademark/copyright guidelines ([Apple](https://www.apple.com/legal/intellectual-property/guidelinesfor3rdparties.html)); I did not read the full terms, so whether press video is reusable in monetized Shorts is UNVERIFIED. Safer: own recordings, Blender renders, text and spec graphics.
- Music: Content ID claims on licensed music are possible; use royalty-free or no music. No licensed footage is needed for the tips/explainer formats.

## Monetization and policy
- RPM (sourced): AIR Media-Tech (300 channels, 3,595 monetized channel-months, May 2025-May 2026, YouTube Analytics medians) gives Gadgets & Tech long-form median RPM $2.33 (typical $0.70-$3.71), studio CPM $5.73, only 34% of views serve an ad, about 430,000 views to earn $1,000; Shorts RPM across all niches $0.02-$1.48, 3-14% of long-form, no tech-specific Shorts figure ([AIR](https://air.io/en/air-data-findings/which-youtube-niche-makes-the-most-money-in-2026-ranked-by-real-rpm-and-cpm)). A vendor blog claims tech Shorts RPM $0.05-$0.20 ([fluxnote](https://fluxnote.io/guides/youtube-shorts-rpm-tech-niche)), unverified method. The earlier report cites Digiday's <$0.20 for Shorts.
- Affiliate: Amazon US rates: PC/PC components 2.5%, headphones 3%, TVs 2%, Amazon devices 4%, phones likely in the 4% "other" line (confirm on Amazon's schedule); three qualifying sales within 180 days required ([TheoryRoad summary](https://www.theoryroad.com/insights/amazon-associates-commission-rates), secondary source). URLs in Shorts descriptions and comments are non-clickable ([YouTube Help](https://support.google.com/youtube/answer/13748639?hl=en)); the YouTube Shopping affiliate program is clickable, needs YPP, and a third-party guide lists Vietnam and the US among 18 eligible countries and says Shorts can carry product tags ([monetizedchecker](https://monetizedchecker.com/blog/youtube-shopping-affiliate-program-requirements-2026), secondary). Inference: affiliate revenue from Shorts for a pre-YPP channel is about zero for months.
- Policies that bite (see earlier report for YPP/inauthentic/reused text): templated AI-voice explainers risk "inauthentic content"; concept renders presented as "first look" risk misleading-metadata and viewer-trust problems (Inference; I did not read the misleading-metadata policy page); health-claim wearables content (e.g. blood-pressure watches) can brush YMYL medical rules (Inference).

## Risks
1. Event decay: the biggest numbers are tied to the iPhone Duo window; the product is already reported discounted and under plan.
2. The winner needs devices in hand; a device-less copy has measured ceilings of 50-100k.
3. Saturation and fake "first look" concept spam compete for the same keywords.
4. Press-footage IP is not cleared for monetized reuse.
5. Pre-YPP: affiliate and ad revenue effectively zero; the 10M/20M Shorts-view thresholds in the earlier report apply.

## Gaps
- Audience age/country for English tech Shorts: not found.
- Tech-specific Shorts RPM: no sourced number (only cross-niche $0.02-$1.48).
- No search-based sample of dedicated phone "tips" or wearables Shorts beyond the 4-call cap; wearables and accessories got almost no coverage.
- Whether Johnny shows a face: not verified.
- Press-footage terms (Apple/Samsung/Google) not read.
- No Google Trends or historical launch-decay series for earlier phone launches.

---

# NICHE B: PC and hobby hardware (GPUs, budget builds, keyboards, audio, desk setups)

## Verdict
- Demand exists mainly for **PC build showcase videos** (templated, 2-3 min, spec list in the description) and **tiny/ITX builds**; it is NOT evident for desk-setup, headphone or mechanical-keyboard Shorts: B2 ("desk setup headphones PC hardware") topped out at 13,901 views, and the keyboard-ASMR channel found via web search has long videos at 4k-7k views.
- No small-channel outlier (under 10k subs and over 100k views) found in the window. Winners are 36k-121k-sub channels that physically own and film hardware.
- Best sub-niche for a faceless channel with a strong live hook: **GPU/RAM price and supply explainers** ("why graphics cards are expensive again", Black Friday price checks) as text-on-screen plus Blender/spec visuals. Caution: I have NO measured Shorts evidence that this format reaches 100k views for a small channel; it is a hook-driven hypothesis.
- Main risk: the repeatable winners are hardware-owning production, and the news hook is crowded by text sites and large channels.
- Confidence: MEDIUM that English demand exists for PC builds; LOW that a faceless PC-hardware news Short repeats at 100k for a new channel.

## Demand table
| Video (id) | Title | Views | Dur | Channel (subs / videos / created) | Published |
|---|---|---|---|---|---|
| CV0lhs3hF6U (uploads) | The Worlds Easiest Tiny Gaming PC Build.. | 628,883 | 2:56 | Jammy Munky (36.4k / 132 / 2016, GB) | 2026-11-02 |
| K-_EbZrHO_U (uploads) | MSI B650M GAMING PC SETUP! AMD 9600X + RTX 5060 Ti | 328,965 | 2:57 | PC BUILD~USA (121k / 672 / 2025-02-06, US) | 2026-11-21 |
| o9NT5WrDmzI | 4K BEST VALUE GAMING PC BUILD! AMD 5700X + RTX 5060 Ti | 176,703 | 2:55 | PC BUILD~USA | 2026-11-06 |
| yD8WBhnIhXQ (uploads) | Gigabyte B760M GAMING PC Build! i5-12400F + RTX 5060 | 107,507 | 2:58 | PC BUILD~USA | 2026-11-23 |
| dzufQ7DT7k8 (uploads) | Gigabyte B760M ... i5-14490F + RX 7650 | 76,135 | 2:58 | PC BUILD~USA | 2026-11-25 |
| 0GsTHxbxlXw | GAMING PC SETUP / NOOB VS PRO VS HACKER VS GOD / MINECRAFT | 22,751 | 0:41 | MrRifat (116k / 115 / 2019, US) | 2026-11-23 |
| Si5-2PVgTt0 | A large portable gaming PC setup | 15,332 | 0:22 | Jammy Munky | 2026-11-17 |
| Tj88ndm6guI | Gen Z Meets Gen 4 iMac / Apple Wired Headphones Unboxing | 13,901 | 0:20 | We Fix Stupid Computers (74.4k / 267 / 2025-07-29) | 2026-11-04 |
| 8xzQ2ZbXlMg | You'll NEVER Hate RTX 3050 Again! | 1,624 | 0:11 | TechAlex (94 subs) | 2026-11-08 |

Also (hardware-adjacent, uploads): We Fix Stupid Computers, "She's Back! 1999 iMac G3 ASMR" (Xb_kYtAev9I), 549,692 views, 20 s, Nov 23.
Of the 30 videos from B1 + B2, only 3 exceeded 15k views, and most small-channel hits in the B2 query were product-promo or vlog Shorts at 1k-2k; B-sample search coverage is thin.

## Repeatability (last 15 uploads)
- **PC BUILD~USA (UCpjD4_qigmlmPeK9TjAR27Q)**: 15 uploads Nov 21-27 (about 2/day), median 22,292; 2 of 15 over 100k (328,965; 107,507); max 328,965; min 2,204 (a 7:12 video). Lifetime 57.2M views on 672 videos (about 85k average). Fixed template: "[Board] GAMING PC Build! [CPU] + [GPU]" and a parts list with brand names (Segotep, JONSBO, V-Color) in the description. Inference: a template-driven, build-per-day channel; the hit rate is a lottery of about 1-in-8 above 100k, not a single one-off.
- **Jammy Munky (UCjRPE_TOvrTL5JQspB4Sm8Q)**: median 21,403; 2 of 15 over 100k (628,883 on Nov 2; 170,389 on Sep 18); Amazon-affiliate description with a full parts list and "As an Amazon Associate I earn from qualifying purchases". Tiny-PC builds are a repeated hit theme (8.4k-628k).
- **We Fix Stupid Computers (UCopHDosGwQnCzVxOcWk38FQ)**: 74.4k subs, 119M lifetime views on 267 videos in 16 months. Median of last 15 = 22,635; 2 over 100k (549,692 and 118,087). Retro-Apple dissections and ASMR in 14-20 s Shorts.
- **MrRifat (UC9Z9nFjG7PKVEFLhruvTxYg)**: Minecraft/skit content with "gaming PC" title; not hardware content in substance.
- Inference: repeatable but only for channels that physically own and film hardware; none is a small faceless channel.

## Supply
- B1 totalResults 7,254; B2 14,628 (relative indicator; about 1/10 to 1/100 of A's query space).
- Inference: top results are scattered small channels and retailer or brand promo accounts (HONORCHOICE, Redragon official, Dell tech). Fewer 100k+ daily posters than phones in my sample, but my coverage is thin, and big PC channels were not enumerated. I did not measure supply for keyboards or headphones separately.

## Audience and demand type
- Event-driven hook with unusual strength right now: Nvidia is reportedly cutting GeForce supply to board partners by 20-30% (Board Channels via [TweakTown](https://www.tweaktown.com/news/114884/nvidia-gaming-gpu-supply-to-be-cut-by-20-to-30-percent-deepening-the-rtx-50-series-crunch/index.html) and [Club386](https://www.club386.com/nvidia-reportedly-cutting-geforce-gpu-supply/), 2026-11-25; rumor, not confirmed by Nvidia), and RTX 60 may be delayed ([TrendForce](https://www.trendforce.com/news/2026/11/25/news-nvidia-b300-lead-times-reportedly-hit-40-weeks-rtx-60-may-face-delays-as-memory-supply-tightens)). DRAM revenue in Q3 2026 near $200B, up 369% YoY per Counterpoint, with relief expected only late 2027 or 2028 ([Android Authority](https://www.androidauthority.com/smartphone-makers-reduce-shipment-targets-2027-3739223/)); NAND spot -20% while DRAM holds ([DigitalToday](https://www.digitaltoday.co.kr/en/view/130658/nand-spot-prices-plunge-20-percent-dram-holds-up-memory-market-polarisation-seen-in-2027)).
- Price claims: one aggregator (techfuelhq, 2026-11-24) says GPUs are +63.6% to +120.2% above MSRP before Black Friday ([source](https://techfuelhq.com/articles/black-friday-pc-parts-deals-2026/)); I did not verify against a primary tracker (Tom's Hardware page fetch was truncated), treat as unconfirmed.
- Inference: this is a multi-quarter structural story (shortage into 2027-28), so it decays slower than a launch, but individual news beats still burn in days. Build content ("RTX 5060 Ti build") is semi-evergreen, tied to SKU lifecycle.
- Who watches: no sourced demographics found (Gap).

## Faceless production
- Without hardware: price/supply explainers, "which GPU is worth it" comparisons with spec cards, benchmark charts from public data, Blender 3D of components. Cost per Short about 30-45 min (Inference). Own screen recordings are of limited use (software-only: benchmarks, price pages). Stock footage of PCs is limited and generic.
- What winners show on screen: close-up filmed builds with RGB, ASMR assembly sounds, spec text overlays (PC BUILD~USA, Jammy Munky, We Fix Stupid Computers). The requester cannot copy this without buying parts (no budget). Inference: no lookalike without hardware.
- Copyright: use of Nvidia/AMD press images has the same uncleared-terms issue as niche A; music Content ID risk similar.

## Monetization and policy
- Gaming long-form median RPM $2.05 (range $0.70-$3.62), studio CPM $4.05, about 487,000 views per $1,000; the study has a Gaming section but NO PC-hardware section ([AIR](https://air.io/en/air-data-findings/which-youtube-niche-makes-the-most-money-in-2026-ranked-by-real-rpm-and-cpm)). Gadgets & Tech $2.33 median RPM as in niche A. Shorts RPM about 3-14% of long-form (cross-niche).
- Affiliate potential is the strongest of the two niches: hardware parts lists convert via Amazon (PC components 2.5%, headphones 3%, [TheoryRoad](https://www.theoryroad.com/insights/amazon-associates-commission-rates)), and Jammy Munky and PC BUILD~USA use parts-list descriptions; but Shorts descriptions are non-clickable ([YouTube Help](https://support.google.com/youtube/answer/13748639?hl=en)), so link revenue flows only through YouTube Shopping tags (YPP required) or a linked long video.
- Policy: kids/teens watch PC and gaming content; "made for kids" designation can strip ads and comments if misapplied (Inference, policy page not read); template-style channels (PC BUILD~USA) are the "mass-produced content" archetype the earlier report flags.

## Risks
1. Winners need owned hardware; the news-only faceless version is unmeasured.
2. Heavy rumor content (supply-cut reports are single-source, "reportedly").
3. Price and stock data change daily; stale numbers in a Short become wrong.
4. Product-image IP and music Content ID.
5. Memory-crisis stories already saturated by text outlets and large channels.

## Gaps
- No Shorts-level evidence for keyboards, headphones, audio gear or desk-setup demand beyond B2's low ceiling.
- No small-channel faceless hardware-news outlier found; search capped at 4 calls.
- Audience demographics and country mix unknown.
- No primary GPU/RAM price tracker data read (Tom's Hardware page truncated; aggregator numbers unverified).
- Black Friday Short decay not measurable yet (event is today).
- PC BUILD~USA's production method (own hardware vs stock/reused) is not verified; channel label says USA but the parts brands in the description suggest a different base (Inference).
