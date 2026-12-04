# Niche screen n04: (A) US personal finance Shorts and (B) business and brand-story Shorts (measured 2026-10-28 to 2026-11-27)

Conventions: "Measured" = pulled from the YouTube Data API on 2026-11-27 (video id, channel id given) or from a fetched page (URL given). "Inference:" = my reasoning, not a source. "Gap" = not found or not verifiable.

Method limits that apply to both niches (read first):
- I used exactly 4 search.list calls (publishedAfter 2026-10-28, type video, videoDuration short, order viewCount, relevanceLanguage en, regionCode US): finance q1 "money tips credit score budgeting saving" (totalResults 26,612), finance q2 "side hustle make money online taxes" (46,073), business q1 "how company makes money billionaire" (418,162), business q2 "brand story company collapse startup failed" returned 0 items (totalResults 1,180, resultsPerPage 0, so the "rise and fall / product failure" angle has NO measured data; Gap).
- search.list with order=viewCount returned only 25 hits per query and was not strictly sorted by views; it demonstrably missed a hit I found later through a channel's uploads (Growaswealth, video YFRWU_f4k7c, 279,407 views, published 2026-10-29, never appeared in search). Treat the tables as a sample of the top of the query, not a census. totalResults is only a relative crowding indicator (a "billionaire" keyword is far broader than "credit score").
- videoDuration "short" in the API means under 4 minutes, so some rows are 1:20-2:50, not 60 s Shorts.
- Quota left unknown (shared); videos.list / channels.list / playlistItems.list were used freely.

---

# A. Personal finance for a US audience (saving, credit scores, budgeting, taxes, side income)

## Verdict
Do not pick this as the first niche for a faceless, no-history channel. In my measured window sample the best small-channel finance Short had 2,037 views and the median of the top rows was about 1,000; there was no small-channel outlier over 100k. The niche is saturated with mass-produced faceless channels (one channel created 2026-09-28 already has 580 videos), YouTube's July 2026 clarification explicitly names finance in its AI-persona and templated-content demonetization rules, and Shorts RPM is cents per thousand views anyway (no finance-specific measured Shorts RPM found). If the requester still wants to test it: US tax and deadline explainers built from primary IRS/CFPB sources, on-screen text plus own screen recordings of official pages, no AI "expert" avatar. Confidence: medium that finance is a poor first pick (demand is real at the top but the small-channel sample is weak and the policy risk is sourced); low on any upside number.

## Demand table (window 2026-10-28..2026-11-27, from search.list + videos.list + channels.list)
| # | Short (video id) | Views | Dur | Channel (id) | Subs | Videos | Channel created |
|---|---|---|---|---|---|---|---|
| 1 | "Figuring out your taxes is worth the profit… #sidehustle" (yrCsKg_gAbI) | 2,037 | 0:52 | Rockwell Resell (UCIZIWBkcHz5a9n5Vvxhty5Q), US | 10,600 | 694 | 2021-01 |
| 2 | Hindi title, "product in your shop" money tip (VnMEWeEl1Q4) | 1,335 | 0:43 | Investment For Beginners Ajay (UCCrNF7mE9mEgiHJocuIfpxg), IN | 13 | 20 | 2026-08 |
| 3 | "Why Paying Off Debt Can Actually LOWER Your Credit Score!" (rc9hrUyOp3M) | 1,235 | 0:45 | Greenbuck Folio (UCYIIAVLcc1Mp0-o1PQdofLQ), IN | 5 | 6 | 2022-10 |
| 4 | "andy vs joshua mortgage2" (LZqi85tKgIs) | 1,296 | 0:39 | Stick to the Money (UCYz1TPB6nvj3yLfONQUb3zg) | 16 | 51 | 2023-08 |
| 5 | "The credit card beginners overlook…" (dVc-UhVY-KE) | 1,111 | 1:21 | Uncle Sam Secrets (UCO6fjVWcCdG5RZao8SRJxrA) | 6 | 580 | 2026-09-28 |
| 6 | "The Hidden Trap Destroying Retirement" (NfHCqe6kQgM) | 1,061 | 1:48 | The Rich Clarity (UCiEOV_jkqH7HZLv8loUv10w) | not fetched | | |
| 7 | "Top 3 Financial Moves To Retire Early…" (R87mvOs4s4o) | 1,013 | 0:39 | Joshua Ramirez (UCCjNM4762PqPpTBJ_EAAKVA) | not fetched | | |
| 8 | "What Actually Affects Your Credit Score?" (fpDn1DUbCVw) | 1,009 | 0:46 | Pocket Lessons (UCLVR5vTJkKjS8GT9bH4Js8Q), ZA | 7 | 31 | 2020-04 |
| 9 | "Download Bon credit… comment CREDIT for the link" (rzbFV-fDkTc) | 954 | 0:42 | Breanne (UClZmmMGY7JEKu-EezX6Y7qg), affiliate-style promo | not fetched | | |
| 10 | "My credit card took me from no credit to the 700s in six months" (lSPapZrdMas) | 619 | 1:28 | Only Living Trust Book (UC6H2EW6jXkssnIOp-UTU6Iw) | 72,500 | 3,371 | 2026-01 |
| ref | "You Can Now Make £3,000 Tax FREE On Vinted!?" (uCenk1rFslM), UK tax-change news | 14,603 | 1:05 | Culture Force (UCrI7hsIwJf9guZjv2TIXmDQ) | 155,000 | 429 | 2020-08 |

Outlier flags (channel under 10k subs AND Short over 100k views): none in the finance sample. Closest: Rockwell Resell (10.6k subs, 2,037 views). The UK row is the highest finance-adjacent number in the sample but belongs to a 155k-sub UK channel, not a small US one.

Other measured facts: the lowest-view rows came from channels with 2-24 subscribers (Money Minute USA UCj5BJ2wdJFLvAHPvAqn6W-w, 2 subs, 9 videos; Hidden Margin 9 subs; Fortune Cabinet 24 subs). Several channels tagged "US" in topic are India/South Africa channels by channel country field (Smart money usa UCe3c_o8KeuJ8W1VIOfCLKjw, IN; Greenbuck Folio, IN; Pocket Lessons, ZA).

## Repeatability
Small-channel outliers do not exist in the sample, so there was nothing to test. The one repeatability fact available: Only Living Trust Book (72.5k subs, 3,371 videos since 2026-01-13, i.e. roughly 10 uploads a day) has Shorts at 332 and 619 views, so volume alone is not producing views. Inference: the finance Shorts channels that do reach 6-figure views are not visible among new faceless uploads in this window; a US finance case would need a different method (channel-level analytics of older winners) that I did not have.

## Supply
Measured: finance q1 totalResults 26,612 and q2 46,073 (relative indicator only, short videos in 30 days). Inference: dense and mass-produced. Evidence: Uncle Sam Secrets has 580 videos in under 2 months at 6 subs; Only Living Trust Book 3,371 videos; a channel literally titled "Money finence - 4.6M Views - 1hours" (UCrxZvH0W1UMdpRrT5NnY0NQ) posted a 75-view Short; names like "Money Minute USA", "Smart money usa", "Simple Money Help" are generic. I did not measure how many 100k+-sub finance channels post daily (Gap).

## Audience and demand type
Gap on hard demographics: no sourced age or country split for US finance Shorts. Content types in the window sample: credit score (5 rows), credit-card debt, retirement, side-hustle taxes; seasonal items present (Black Friday, Christmas budget: Desk & Dollars UC2m8jC7L3iayc867jsxE1Mw, 429 and 156 views). Event-driven example with measured pull: the UK £3,000 trading-allowance news produced several Shorts at once (Culture Force 14,603; Big side hustle wLqk0COJKY0 and others), which shows policy-change news spikes. Inference: US tax content is deadline/seasonal (US tax season is January to April; not sourced here), credit-score and budgeting content is evergreen but already saturated.

## Faceless production
Inference: formats that work without a face are text-on-screen with TTS, own screen recordings (IRS.gov, credit-card terms, calculators), simple 2D charts. Time per Short: about 1-2 hours once a template exists (inference, unsourced). No licensed footage needed; the music/Content ID risk is limited to music beds. Copyright risk is low if visuals are your own screens and charts. Accuracy is the production cost: each number (limits, rates, deadlines) needs a primary source and a year stamp.

## Monetization and policy
- Measured RPM evidence for Shorts is thin. AIR (274 channels, 13 niches, YouTube Analytics API, full-year medians) found Shorts RPM across all niches between $0.02 and $1.48 and Shorts at roughly 3-14% of long-form RPM per 1,000 views, but the fetched text gave no Business & Finance figure: [AIR](https://air.io/en/air-data-findings/what-is-youtube-shorts-rpm-in-your-niche-in-2026). Kineo lists finance and make-money at $0.15-$0.40 and business at $0.12-$0.30 per 1,000 monetized Shorts views but states these are "estimated typical ranges... not Kineo platform data" (unsourced estimate): [Kineo](https://www.usekineo.com/youtube-shorts-rpm-by-niche). autoaishorts reports creator-reported Shorts RPMs "between one and ten cents per thousand views" and ranks finance in the top tier with no figure, all self-reported: [autoaishorts](https://www.autoaishorts.com/blog/youtube-shorts-rpm-by-niche). Answer to the key question: finance is ranked highest by estimators, but I found no measured, sourced finance-specific Shorts RPM.
- YouTube: the monetization policy "inauthentic content" (renamed 2025-07-15) bars mass-produced, generic, repetitive or template-like content, including "image slideshows, templated storylines, or scrolling text with minimal or no narrative, commentary, or educational value" and AI content from generic templates: [YouTube Help](https://support.google.com/youtube/answer/1311392?hl=en). On 2026-07-16 YouTube clarified that it does not want to monetize AI personas of real people discussing finance, legal and health topics, and that "too much" generic/template content blocks monetization (no threshold given), per [TechCrunch](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos). Inference: a plain TTS narrator over original visuals is not an "AI persona of a real person", but an AI "financial expert" avatar would be.
- YouTube has no single finance advice policy; finance content falls under spam/deceptive practices (guaranteed-profit claims, pyramid schemes), misleading metadata and advertiser suitability (secondary source, not official): [Hooklab](https://hooklab.co.uk/blog/youtube-rules-for-health-finance-and-children-advice-content). I did not find YouTube's official YMYL or advertiser-friendly finance page (Gap).
- FTC: material connections (affiliate links, sponsorships) must be disclosed: [16 CFR 255.5](https://www.ecfr.gov/current/title-16/section-255.5) and [Disclosures 101](https://www.ftc.gov/business-guidance/resources/disclosures-101-social-media-influencers) (I read search snippets only, not the full text). SEC: the Investor Advisory Committee issued finfluencer recommendations in Dec 2024, which are recommendations, not rules: [SEC IAC](https://www.sec.gov/files/approved-finfluencer-recommendations-20241210.pdf). FINRA's finfluencer review concerns member firms that contract or compensate influencers; the page does not address independent creators: [FINRA](https://www.finra.org/media-center/finra-unscripted/finfluencer-social-media-targeted-review). Crypto/trading-specific restrictions: not researched (Gap). Headlines (full text blocked, 403): "Study finds YouTube leads social media platforms in misleading financial advice" ([ACA International](https://www.acainternational.org/news/study-finds-youtube-leads-social-media-platforms-in-misleading-financial-advice)) and "Nearly 30% of finance videos on social media are misleading" ([mpamag](https://www.mpamag.com/nz/news/general/nearly-30-of-finance-videos-on-social-media-are-misleading-study/590988)); methodology unverified.
- Made-for-kids: not relevant to this niche. AI disclosure: a secondary source says synthetic-media disclosure applies to realistic generated content that could be mistaken for reality, not obviously narrated explainers ([Thothium](https://thothium.com/blog/faceless-youtube-legal-basics)); verify against YouTube's own page.

## Risks
1. Policy: finance is explicitly named in the July 2026 AI-persona clarification, and a faceless template channel is the profile that rule targets. 2. Accuracy: a non-expert who gets a limit or rate wrong publishes harm in a YMYL topic; describing, not advising, helps but does not remove the risk. 3. Competition: floods of near-identical Shorts get ~1k views. 4. Affiliate and "link in comments" patterns (row 9) attract FTC disclosure and scam-suspicion issues. 5. Shorts RPM is cents; finance's ad premium mostly applies to long-form.

## Gaps
No small-channel finance outlier measured; no sourced demographics; no measured finance Shorts RPM; crypto/trading restrictions and YouTube's official finance ad rules not found; the 30-day sample is one query slice, not the whole niche.

---

# B. Business and brand stories ("how X makes money", rise and fall, product failures, billionaire and startup stories)

## Verdict
Demand at the top of this niche is clearly larger than in finance (two School of Hard Knocks Shorts at 353k-387k, Financian median about 33k per Short), but proof for a no-history faceless channel is weak: the only under-10k-sub channel with a 100k+ Short is an India-focused channel (Mr Priyash Panda, 121,490) that did not repeat. Best sub-niche to test first: short "business case" stories about pricing, packaging and brand decisions (the Financian pattern), narrated over own graphics and public-domain or properly licensed images, each fact tied to a primary source (10-K, press release, interview). Main risk: factual errors and copyright on company imagery. Confidence: medium-low (top-of-niche demand is measured; small-channel repeatability and the rise/fall angle are not).

## Demand table (window 2026-10-28..2026-11-27)
| # | Short (video id) | Views | Dur | Channel (id) | Subs | Videos | Created |
|---|---|---|---|---|---|---|---|
| 1 | "The plumbing BILLIONAIRE" (4VLj4bseTcM) | 387,068 | 2:00 | School of Hard Knocks (UCmtBqvOp6xHlecDO0Un9O4w), US | 2,540,000 | 846 | 2021-06 |
| 2 | "She Became a BILLIONAIRE Using AI" (TsPqQjc48rY) | 353,559 | 2:09 | School of Hard Knocks | 2,540,000 | 846 | 2021-06 |
| 3 | "This business can make you billionaire" (749KyQ7trBM) | 121,490 | 1:20 | Mr Priyash Panda (UCI86wAPEVByAGcE9gBHzI7A), India-focused | 1,780 | 60 | 2026-09-14 |
| 4 | "Why a Chiropractor Making $700,000 Pays More Tax Than a Billionaire" (X6VVGsfnz44) | 41,562 | 1:10 | Financian (UC0Cyf-sOPE0AGY41I6andkQ), US | 1,800,000 | 937 | 2021-08 |
| 5 | "He tought her lesson that make billionaire" (61ubVpHR1jQ) | 23,457 | 0:34 | Growaswealth (UC2dN-kdpCVoZAVPNZ2rCIOg), US | 13,000 | 172 | 2026-01 |
| 6 | "How Amazon Really Makes Money" (kzUaemCp8Qo) | 3,847 | 1:09 | GrowthX (UCIVl4K2afJgLJv0b2ToTs_g), IN | 696,000 | 1,126 | 2019-05 |
| 7 | "Making Money will never make you Rich!" (7HIWroMx06U) | 1,847 | 1:56 | Mrityunjay Mondal official (UCyGHzimx1LpLaSPSN2ZQ0lQ) | not fetched | | |
| 8 | "Billionaires Don't Have a Billion in the Bank" (g5WdbWcc2Lo) | 1,444 | 0:48 | MysteryVault (UCPQJs66ODpkVhDFiBWet7HA), IN | 103 | 53 | 2026-02 |
| 9 | "Why Billionaires Buy Jets Through Their Companies" (9dv6YO9fJpo) | 1,376 | 1:07 | Hidden Margin (UCN84jn1wRjGcoU2qouqVz9g) | 9 | 11 | 2026-11-08 |
| 10 | "How Billionaires Borrow Money and Pay Almost No Tax." (W-yVAyCciUE) | 1,240 | 1:39 | Fortune Cabinet (UC2QhErnk3V2jv5uFVJpGRWA), US | 24 | 21 | 2026-10-24 |

Outlier flag: row 3 (1,780 subs, 121,490 views). Near-outlier: row 5 (13k subs, 23,457; the same channel also has a 279,407-view Short, YFRWU_f4k7c, published 2026-10-29). Most other small channels sit at 1.1k-1.4k, the same floor as finance. Note the second part of Priyash Panda's hit (XagVA5hd6nM) and other in-window rows were not stat-checked.

## Repeatability (last 15 uploads each, videos.list views on 2026-11-27)
- Mr Priyash Panda (uploads 2026-11-07..11-27): median 1,995; 0 of 15 over 100k; top 18,017 (xbNBmsvPNOE "The GOLD Scam"), 11,088, 10,807; the 121k hit (2026-11-01) is older than this window of 15. Looks like a one-off. Topics are India-centric (₹ crore, Shah Rukh Khan, Amitabh Bachchan), so not a US-audience signal.
- Growaswealth (2026-10-17..11-27, 15 uploads): median 4,857; 1 of 15 over 100k (279,407), plus 63,403 and 23,457; mean views per video across the channel 19,064,546 / 172 = about 110,800, so earlier hits were larger. Titles are story/motivation clips ("Her mom level of teaching to son is crazy"). Inference: likely clip-style content with occasional viral hits, not a repeatable method; I did not verify whether the visuals are original.
- Financian (2026-11-23..27, 15 uploads, ~3-4 per day): median 33,056; 2 of 15 over 100k (2,232,586 for "When Top Gear Wanted To Make Tesla Appear Useless", 193,178 for the Fendi logo story); 13 of 15 above 900 views and 11 of 15 above 13k. This is a 1.8M-sub channel, so it shows the format's ceiling, not what a new channel gets. Titles are "When [company] did [unexpected pricing/branding/psychology move]" case stories; I did not verify how its visuals are made (Gap).
- School of Hard Knocks (15 uploads): median 304,532; 14 of 15 over 100k; max 5,247,020. Format is its own on-camera interviews and clips, not replicable under the requester's constraints.

## Supply
Measured: business q1 "how company makes money billionaire" totalResults 418,162 (very broad keyword; relative only). Large faceless business channels exist at long-form: ColdFusion 5.2M subs, MagnatesMedia 1.9M, Company Man 1.8M, How Money Works 1.7M, Business Casual 1.1M, Modern MBA 801k (per [OutlierKit](https://outlierkit.com/resources/faceless-business-documentary-channels), snapshot figures, channel stats unverified by me). In Shorts, the window sample shows two giants (SoHK, Financian) plus a long tail at ~1-2k views, many with generic "billionaire" titles from India-based or brand-new channels. Inference: moderate supply of generic "billionaire secrets" content, much less supply of specific, well-sourced case stories (judged from the tail's titles, not measured).

## Audience and demand type
Gap on demographics. Evergreen: "how X makes money", pricing and branding stories (Financian's Fendi and chocolate-price stories are not news-tied). Event-driven: company rise-and-fall and product-failure stories depend on news (none measured; the query returned 0). Billionaire stories have broad entertainment intent; Inference: viewers are mixed-age, global, with a US skew only where the channel is US-based.

## Faceless production
Footage and imagery without licensing problems (secondary sources, planning-level): public-domain archives (US government footage, Prelinger Archives, pre-1930 film) low risk; company press assets low-to-medium risk because many press kits exclude commercial reuse; news broadcast clips high risk; own motion graphics, AI-generated scenes and licensed stock low risk (OutlierKit, which states its figures are planning estimates). Pexels footage is free for commercial use without credit but cannot be resold unaltered or redistributed ([vidgenn](https://www.vidgenn.com/blog/free-stock-footage-sites-for-youtube)). Fair use is "a legal defense you argue after being accused" and "no copyright intended" has no effect; Content ID claims route revenue to the claimant and disputing is the creator's burden ([Thothium](https://thothium.com/blog/faceless-youtube-legal-basics)). Production time: OutlierKit estimates 16-28 hours for an 11-minute documentary (not Shorts). Inference: a 45-60 s Short with own charts and a still or two takes about 2-4 hours including sourcing, because fact-checking dominates. Company logos are not covered by the sources I found (Gap); Inference: showing a logo to identify the subject is common but untested here, avoid using it as a thumbnail ornament or implying endorsement.

## Monetization and policy
- RPM: same sourced evidence as section A (Shorts cents per thousand views; Kineo estimate for business $0.12-$0.30, unsourced; AIR no business figure in fetched text). Long-form business documentary "$10-$25 CPM" is an unsourced planning estimate from OutlierKit; overseeros cites vidIQ planning guidance of about $4-$12 RPM for Finance & Investing (snippet only, unverified): [overseeros](https://www.overseeros.com/blog/youtube-rpm-by-niche).
- Policy: the inauthentic-content and reused-content rules apply (reused content must show a "meaningful difference" and original commentary), and templated stories with minimal narrative are not monetizable: [YouTube Help](https://support.google.com/youtube/answer/1311392?hl=en); the July 2026 clarification adds that channels with "too much" generic or template content cannot monetize: [TechCrunch](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos). Business stories fall less under the finance AI-persona line than finance advice does. Defamation: videos about real people or companies can defame if they "present unverified claims as fact" (Thothium). Sensitive events (scandals, deaths) are advertiser-sensitive; not sourced in detail.

## Risks
1. Factual accuracy on named companies and people (defamation, correction burden). 2. Imagery rights: the cheapest visuals (news clips, press photos, logos) are the riskiest. 3. Generic "billionaire" Shorts are over-supplied and at 1-2k views. 4. Top-end demand (SoHK, Financian) comes from established channels; a new channel inherits none of it. 5. Hits can be one-off (Priyash Panda 121k followed by a median of 2k).

## Gaps
Rise-and-fall and product-failure angle unmeasured (query returned zero); how Financian produces its visuals unverified; no demographics; no measured Shorts RPM for business; company-logo fair-use position not sourced; only the top of the query was sampled.

---

# Cross-niche notes for the screening report
- Both niches show the same floor for new faceless channels: about 1-2k views per Short in the sample, with a thin top tail.
- Business has measurable large-channel proof of format (Financian story Shorts, median 33k, 2.2M peak); finance has none visible in this window sample.
- Shorts-specific monetization is cents per thousand views in all sourced evidence; the high finance "RPM" figures are long-form planning estimates.
- Compared with finance, business stories carry lower YMYL/AI-persona policy exposure but higher imagery-rights and accuracy exposure.
