# n03: AI tools news/how-to Shorts (A) and software/productivity tips Shorts (B)

Measured 2026-10-28 to 2026-11-27 (today 2026-11-27). Data source: YouTube Data API v3 (search.list, videos.list, channels.list, playlistItems.list) via `mcp__youtube-josie__call_api`, plus web search/fetch. Facts carry a video/channel id or URL. Everything labeled "Inference:" is my reasoning, not a measured or sourced fact.

## Method notes and caveats (read first)

- search.list calls used: 4 (cap reached). A1 "ChatGPT Gemini Claude AI tool tutorial" (totalResults 86,571); A2 "AI video generator image generator prompt trick" (59,324); B1 "Excel Google Sheets tips shortcuts" (13,866); B2 "iPhone Android Windows hidden tricks free tools" returned `totalResults 13,924` but ZERO items (API quirk, call still consumed). So iPhone/Android/Windows/Notion/free-tools demand was NOT measured by API; only Excel/Sheets was. All four used type=video, videoDuration=short, publishedAfter 2026-10-28, order=viewCount, relevanceLanguage=en, regionCode=US.
- Caveat 1: `order=viewCount` is approximate. Returned lists are not strictly sorted by views (e.g. B1: 3,619 / 2,026 / 1,818 / 1,416 / 1,215 / 1,508 / 2,043 ...). Treat each list as "a high-ranking sample", not the true top 10 of the niche. Big English channels may be missing.
- Caveat 2: `videoDuration=short` means under 4 minutes, not "YouTube Short". Shorts max out at 3:00. Items longer than 3:00 (e.g. QESMCxQQDNo 3:13, RbxsreAreXM 3:52) are regular videos and are excluded from "Short" counts below.
- Caveat 3: `relevanceLanguage=en` + `regionCode=US` did not stop the sample from being dominated by Hindi, Telugu, Malayalam, Nepali, Indonesian and Spanish results. English-US demand is therefore under-sampled. Audience country per video is unknown (no Analytics access to other people's channels).
- The earlier report `reports/Content tiếng Anh nhu cầu sẵn.md` was not re-read; YPP rules are cited only where they bite for these two niches.

---

# NICHE A: AI tools news and how-to Shorts

## Verdict

Demand is real and large in absolute numbers, but it is trend-riding, India-heavy, and decays within days. Small-channel outliers exist (several <10k-sub channels with 100k to 1.08M views) but none repeats: recent medians of those channels are 325 to 2,107 views. The only stable English example in the sample is a 55k-sub US channel that posts about twice a day and sits at a median of about 8k views per Short, which is the realistic ceiling for a well-run channel, not a 2-subscriber one.
Best sub-niche to test first: evergreen "copy-paste prompt recipes" (ChatGPT/Gemini image and photo prompts, Claude/ChatGPT workflows for a named task), as screen recording plus synthetic voice, 25 to 50 seconds. Do not build on a single meme or event trend.
Main risk: decay plus accuracy (tool UIs and model names change every few weeks), and YouTube's July 2026 mass-produced-content clarification, which names template-style and copied tutorials as non-monetizable.
Confidence: LOW to MEDIUM. Reason: the sample is skewed to non-English creators, the sort order is approximate, and only 2 search queries per niche were allowed. The decay and non-repeatability pattern, however, shows consistently across 5 independent small channels.

## Demand table (high-ranking Shorts, 2026-10-28 to 2026-11-27; sub counts read 2026-11-27)

| Video id | Title (shortened) | Views | Dur | Channel (id) | Subs / videos / created | Flag |
|---|---|---|---|---|---|---|
| Kasq1e8rmyc | How to Create Viral Sheru Bhai AI Videos Using ChatGPT | 1,078,213 | 1:20 | Chitransh Asthana (UCVJUq4inW8RxehuyltajQMg) | 7,810 / 61 / 2026-09-08 | OUTLIER |
| QrXry48lEN4 | Which AI tool is best for your work (Telugu) | 420,459 | 1:01 | iSmart Shiva (UCJ3IEvcqG6v8N8zkCIuMaXg) | 4.17M / 537 / 2018 | big channel, Telugu |
| cC06MNabpLA | ChatGPT Photo Trick: Recreate Any Pinterest Photo With Your Face | 370,964 | 0:37 | Pruthvi Mehta (UCNuVxUVNiioGbSUlSdM1qcw) | 1,440 / 89 / 2022 | OUTLIER (India CA channel) |
| FrasUANJYJM | How to Create Viral Stickman Animation Videos Using AI | 255,431 | 0:51 | Chitransh Asthana | 7,810 | OUTLIER |
| EVaEcG7tMfg | How to Edit like a Pro with Claude (Hindi audio) | 248,321 | 1:17 | AI by Moiz (UCu2J9rbrvFkpQ2AeugBTQNQ) | 5,070 / 132 / 2024, PK | OUTLIER |
| -OKO0S3WSBU | Claude FREE Plan AI Video Editing (Hinglish) | 243,607 | 0:55 | Raj Photo Editing (UCqtMrF1ZSr5sPX1vgoPIefw) | 3.67M | big channel |
| eA9Sr8IXHn4 | Trending AI Diwali Reels Editing Tutorial | 237,384 | 0:54 | Azim Editing Zone (UCdG9tfjSj69RkCuhSD-Nldg) | not fetched | |
| BTJs--3X-Us | Sheru Bhai (Malayalam) | 195,461 | 0:08 | TipNo (UC6zPNOUN13NWactx5x6up7A) | not fetched | |
| U6XfEGqF1Js | Sheru Bhai AI Video tutorial (Hindi) | 147,119 | 0:45 | GrowYTics (UCch_JueTE-qgz-3TI9y-MKw) | not fetched | |
| YtS15tDSZ1o | How To Make Viral Roblox Stories For Free | 113,191 | 1:26 | Alex (UCrgfH9YtYCPnXJ1MOctmRRw) | 1,980 / 25 / 2024, GB | OUTLIER |
| IkU65R8yOvo | ChatGPT Diwali Selfie Trick: Festive Photo Prompts | 112,951 | 0:24 | Pruthvi Mehta | 1,440 | OUTLIER |
| 6xhyB8Hlznc | How People Make These Animated Videos With Claude (en-US) | 101,650 | 0:49 | Behind the Business (UCYqk4ozMytQxvKQNRc7DjOg) | 366 / 197 / 2026-07-29, US | OUTLIER |
| JbF8nyjYcLA | How to Edit Videos with Claude Code | 100,341 | 1:03 | Pruthvi Mehta | 1,440 | OUTLIER |
| QESMCxQQDNo | Roblox "In This Town" 3D Animations With Claude | 108,436 | 3:13 | Sajawal Gigabyte (UCdNBh5_Qcoq13W89G7Jra8A) | 483 / 15 / 2025 | NOT a Short (>3:00) |

Theme read-out (measured from titles): (1) Indian trend recipes (Sheru Bhai AI videos, Diwali AI photo prompts, 8+ channels in one query list); (2) "make faceless/animated videos with Claude, ChatGPT or Gemini" meta-tutorials; (3) "free/unlimited premium model" promises (e.g. sf42wBU8lKY "Get Claude 5.2 for FREE?" 61,202 views; RbxsreAreXM "Claude Code FREE Unlimited" 9,033); (4) Claude Code tips. Only 1 of the 13 Shorts above (6xhyB8Hlznc) has `defaultAudioLanguage` en-US; most with a language tag are hi, te, ml, pk-region Hindi.

## Repeatability (last ~15 uploads, uploads playlist = UU + channel id minus UC)

| Channel | Subs | Median views of last 15 | # over 100k in last 15 | Pattern |
|---|---|---|---|---|
| Chitransh Asthana | 7,810 | 1,369 | 0 (2 hits, 1.08M and 255k, fall just before the 15-video window, Nov 7 and Nov 11) | Hits tied to the Sheru Bhai and stickman trends; since Nov 14 top is 28,868 (GnylWWNlhQ8), rest 643 to 5,794 |
| Behind the Business | 366 | 1,035 | 0 (101,650 on Nov 6 is outside the window) | One-off; last 15 range 157 to 1,506. Its own Short "We Made 799 Faceless Videos. Most of Them Flopped" (agohQPZIKxk) has 1,252 views; the claim itself is unverified |
| Alex | 1,980 | 325 | 1 (113,191, Nov 4) | Nov 1: 14,702; Nov 4: 113,191; Nov 6: 3,565; Nov 20: 2,917. Earlier Aug 2026 uploads: 84 to 525. Clear one-off |
| Pruthvi Mehta | 1,440 | 2,107 | 3 (370,964 Oct 30; 112,951 Nov 5; 100,341 Oct 29) | All three hits are ChatGPT image-prompt or Claude Code Shorts in a 7-day window around Diwali. After Nov 5 the best is 8,461 |
| Sajawal Gigabyte | 483 | 281 | 1 (108,436, a 3:13 non-Short) | One-off, and not a Short |
| Maverick Maltin (comparison) | 55,500 | 8,070 for 14 Shorts (7,793 incl. one 15:39 video) | 0 | Steady: 1,363 to 22,577 over Nov 19 to 26, about 2 uploads per day, US channel since 2018, 534 videos |

Inference: the outliers are trend-timing hits (a meme or festival wave), not format-driven wins. The same creators posting the same format 1 to 3 weeks later get 0.1% to 3% of the hit's views. Within the sample, 4 of 5 small channels' hit-to-median ratio is 50x to 300x.

## Supply

- Relative indicator only (search `totalResults` is an estimate and depends on the query): A1 86,571 and A2 59,324 fresh sub-4-minute videos in 30 days, versus 13,866 for Excel/Sheets query B1. Treat as "AI is several times more crowded than Excel Shorts".
- Measured: the same trend ("Sheru Bhai AI video tutorial") appears from at least 8 different channels in query A2's top 25; "Diwali ChatGPT prompt" from at least 6.
- Winners in this window are a mix: huge Indian channels (iSmart Shiva 4.17M, Raj Photo Editing 3.67M) and many <10k-sub channels. Established English AI channels (AI Grid ~396K, AI Revolution ~557K, Matt Wolfe ~720K, Wes Roth ~330K per [faceless.my](https://faceless.my/youtube/top-ai-faceless-youtube-channels), an aggregator with unsourced subscriber counts) own the news lane; that page says saturation is high and most channels start by reacting to news the bigger ones already covered, and suggests publishing within about 4 hours of a major announcement.

## Audience and demand type

- Event-driven first (model launches, memes, festivals), evergreen only for the "prompt recipe" and "how to use X for task Y" layer. Chitransh's Sheru Bhai Short: 1.08M on Nov 7 vs 1,014 and 12,835 for later uploads on the same theme.
- Audience in the sample is largely India/Pakistan/South Asia (Diwali, Hindi, Telugu, "Desi superhero" titles). Pruthvi Mehta's channel is an Indian chartered-accountant channel (country IN). That lowers RPM (see below). US English demand is evidenced by Maverick Maltin (country US; all English; 8k median).
- Intent: practical "show me a trick" and "free access" intent; age not sourced.

## Faceless production

- Format that works without a face: screen recording plus voice-over, or on-screen prompt text plus the tool's output. [faceless.my](https://faceless.my/youtube/top-ai-faceless-youtube-channels): "Production is screen recording over voiceover" for tool tutorials.
- Of the English-title outliers, Behind the Business (6xhyB8Hlznc) and Alex describe/animate AI-made videos; I did not watch frames, so I cannot confirm which are screen recordings versus generated clips. The sample titles suggest recipes where the output (AI image or video) is the visual.
- Inference: with the requester's own screen recording and TTS, one 30 to 50 s Short is roughly 30 to 60 minutes once a template exists (my estimate, unsourced). No licensed footage is needed; copyright risk is low if only own-screen captures and tool outputs are used. Music via Content ID is the avoidable risk.
- Accuracy burden: high. Model names and plan limits in the titles alone change weekly (titles in the window mention "Claude 5.2", "Opus 5.5", "Seedance 2.5", "Google Flow 15 seconds"). A tip recorded today can be wrong in 2 to 4 weeks. "Free/unlimited premium model" promises are the clickbait-prone pattern; I did not test any of them (unverified).

## Monetization and policy

- Measured policy: [TechCrunch 2026-07-20](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos) reports YouTube's July 16, 2026 clarification of "inauthentic content": generic, repetitive or template-based content that is easy to mass-produce with AI, CGI or templates; tutorials that copy material already common on the platform "could also qualify"; AI personas discussing finance, legal or health are named too. A channel with too much of any type cannot monetize. This bites directly on templated AI-tool Shorts.
- Disclosure: YouTube requires creators to disclose realistic AI-generated or altered content ([YouTube Help](https://support.google.com/youtube/answer/14328491) and [YouTube Blog](https://blog.youtube/news-and-events/improving-ai-labels-viewers-creators), snippets only read). An AI voice-over over screen recording is not obviously "realistic altered content", but realistic AI images/video of people shown in Shorts may need the label. Inference.
- RPM: No sourced RPM for AI/tech Shorts found. [AIR Media-Tech](https://air.io/en/air-data-findings/what-is-youtube-shorts-rpm-in-your-niche-in-2026) (274 channels, 3,044 channel-months, YouTube Analytics API data) found Shorts RPM from $0.02 to $1.48 across the niches it covers and Shorts about 3 to 14% of long-form RPM; it has no tech/AI niche. [AutoAIShorts](https://www.autoaishorts.com/blog/youtube-shorts-rpm-by-niche) (a vendor, self-reported creator figures, not YouTube data) says typical Shorts RPM is 1 to 10 cents, SaaS/tech is in its highest tier, and viewer country matters most (India and Pakistan low, US/UK/CA high). [faceless.my](https://faceless.my/youtube/top-ai-faceless-youtube-channels) claims AI-tech CPM $15 to $40 (long-form, unsourced). Do not use as Shorts RPM.
- Advertiser-friendliness: AI tool tutorials are generally brand-safe (inference). Finance/health/legal AI use cases (e.g. Pruthvi's accounting/stock-research Shorts) approach the YMYL/AI-persona rule above; avoid.

## Risks

1. Decay: hits last about 3 to 10 days; the same format fades within 1 to 3 weeks.
2. Saturation of every trend: 8+ channels per meme within weeks.
3. Accuracy and outdated tips; one wrong claim about a plan limit or "free" access hurts trust.
4. YPP "inauthentic content" exposure for template Shorts; AI-realistic imagery labels.
5. Audience skew: most measured volume is South Asian, low RPM.
6. A 2-sub channel competes with 55k+ English channels for the same US queries.

## Gaps

- True top-10 English-only AI Shorts of the window (search order approximate, 2 queries only).
- Audience country and age of any competitor; no Analytics access.
- Which of the outliers are screen recordings versus generated clips (I did not watch frames).
- Any sourced RPM for AI/tech Shorts.
- How fast AI-news (as opposed to how-to) Shorts decay: not isolated in this sample; the sample mostly has how-to/meme content. Decay of how-to hits is measured; news decay is Inference only.
- Subscriber counts for Azim Editing Zone, TipNo, GrowYTics and other trend channels (not fetched).

---

# NICHE B: Software and productivity tips (Excel, Google Sheets, Notion, Windows, macOS, iPhone, Android, free tools)

## Verdict

Evergreen and stable, but the measured Short-level demand in the window is small: the highest-ranking Excel/Sheets Shorts sampled had 417 to 3,619 views, no outlier over 100k, and no channel over 10k subs in the sample had a Short over 5k. Only Excel/Sheets was measured (the iPhone/Android/Windows query returned zero items, see method notes), so this is one third of niche B. The strongest evidence for upside comes outside the sample: established channels such as Leila Gharani (3.09M subs per [YouTube](https://www.youtube.com/@LeilaGharani)) and iOSProHacker (126,000 subs, see below).
Best sub-niche to test first: iPhone/macOS "hidden setting" tips, recorded with the requester's own Mac and iOS Simulator (Inference: feasible since Xcode and Simulator are installed; the Simulator lacks some real-device features), text-on-screen plus TTS, 20 to 40 s. Or "AI inside Excel/Sheets" as a hybrid with niche A (Inference).
Main risk: low views per Short in a crowded long tail, plus mass-produced-content demonetization for template "5 Excel shortcuts" Shorts.
Confidence: LOW. Reason: sample covers only Excel/Sheets, ordering is approximate, and no small-channel outlier was found to learn from.

## Demand table (query B1: top 25 by API order; ordering not strictly by views; 2026-10-28 to 2026-11-27)

| Video id | Title (shortened) | Views | Dur | Channel (id) | Subs / videos / created |
|---|---|---|---|---|---|
| 4TAQXLnlanA | Discount Calculation in Excel | 3,619 | 0:11 | Automate Excel (UCJ_3KcpNKuqiNGQZ-6Axk_Q) | 1,060 / 58 / 2025, BD |
| flazW414MZg | Formula in excel advanced tutorial | 2,043 | 0:03 | Digital Skyro (UCjDSjSowBrQ-5IZkoTvVDMw) | not fetched |
| sszfETQ_AQQ | 3 Excel Shortcuts That Save Time (Hindi) | 2,026 | 0:27 | Deepak Jhanswa (UCHZTuX26DdcW-HJtm_JedSg) | not fetched |
| D51RXsV8njM | Excel Shortcut to Convert Data into a Table | 1,818 | 0:14 | Gramin Digital Computer Training Institute | not fetched |
| hkMgNxf-g0k | Excel Flash Fill Ctrl+E | 1,508 | 0:19 | Skillfull Academy (UCu5Wi6h1yiYBqzMCjhyBM3Q) | not fetched |
| 3pBbpoy8Cic | Excel 100 shortcut keys (Hindi) | 1,467 | 0:15 | Teach with Manish | not fetched |
| zl_fXiO6Xmw | Generate 30 Days in 2 Seconds Using One Excel Formula (en) | 1,432 | 0:14 | ZERO TO SHEET (UCRZDnycIXaTvoTZC8-LheRg) | 5 / 6 / 2026-11-16 |
| CWAnmR_vNRA | Secret Mouse Shortcut Every Excel User Needs (en) | 1,416 | 0:32 | Excel For Jobs (UCvF8jby0eKYhjLM9kaMGOQQ) | 3,440 / 368 / 2011, PK |
| FcrADQ4V3v4 | Google Sheets 50 Keyboard Shortcuts (Hindi) | 1,373 | 0:19 | datawithasim | not fetched |
| 2WcInv1AAXo | Stop Resizing Excel Columns Manually (en) | 1,286 | 0:12 | Office Klips (UC3OiClex9dLRymPwHU9pCxg) | 26 / 30 / 2013 |
| IVj_1TVwuUY | 5 Most Useful Excel Shortcut Keys (Hindi) | 1,256 | 0:17 | MS Excel Tips 3.0 | not fetched |
| e0703yGsFIQ | Delete Cells in Excel Instantly (en) | 417 | 0:19 | Excel Sprint (UCoC2XME3cgUWTgUim9BdilQ) | 23 / 38 / 2024, BD |

No outliers by the definition (<10k subs and >100k views). Other 13 rows in the 25 are in the 500 to 1,300 range. Most carry hi/ne language tags or Hindi titles; only about 6 of 25 are tagged English.

## Repeatability

No small-channel outlier existed in niche B's sample, so the repeatability test could not be run on B1. Closest measured proxies:
- ZERO TO SHEET: created 2026-11-16, 5 subs, 6 videos, 3,112 total views. Its two Excel Shorts got 1,432 (zl_fXiO6Xmw) and 1,014 (OvTdl73jvls) within 5 to 10 days of launch. Measured: a brand-new 5-sub channel can get ~1k views per Excel Short; no growth trajectory is known yet.
- iOSProHacker (126,000 subs, [prepublish.ai](https://prepublish.ai/youtube-channel/iosprohacker), data read Nov 20, 2026): median 11,426 views per long-form video; 4 sampled Shorts had 971, 1.4K, 19.5K and 150.7K views. Four items is too few to conclude anything; its main strength is long-form fix tutorials ("iPhone stuck in recovery mode", "iCloud activation lock").
Inference: Excel Shorts content appears as a long tail with small per-video views; there is no sign in this sample of breakout format wins.

## Supply

- Relative indicator: query B1 `totalResults` 13,866 fresh sub-4-minute videos in 30 days, about one sixth of A1, about one fourth of A2. Query B2 `totalResults` 13,924 but no items returned; no density figure for iPhone/Android.
- Measured: B1's top results are dominated by small non-US channels (BD, PK, IN, NP); no English Excel channel above 10k subs appeared. Established English Excel leaders exist (Leila Gharani 3.09M subs, 653 videos per YouTube channel page) but publish mostly long-form; their Shorts did not surface in this sample.
- Inference: Excel Shorts are crowded at the bottom (many low-view mass-produced shortcut clips) and thinly contested at the top by English Shorts-native channels; the sample cannot prove that.

## Audience and demand type

- Evergreen: Excel formulas and shortcuts are stable for years. Event-driven component for phones and OS: iOS/Windows release cycles (a Sep 26, 2026 iOS 27 recovery-mode video is iOSProHacker's #2 outlier, 48.1K) and "how to fix X" problem searches.
- Audience: students and office workers; page snippets mention students and CA/accounting users, but I found no sourced age/country split. Inference: Excel Shorts viewers in this sample are mostly South Asian, based on creator countries and language tags.

## Faceless production

- Natural format: screen recording of Excel/Sheets/macOS plus on-screen text and TTS; no face needed. Requester's Mac mini can record Excel for Mac (if installed), Google Sheets (browser), macOS settings, iPhone via iOS Simulator (Inference), but not Windows or Android natively. Windows/Android tips would need a VM, emulator, or Blender-style mock UI (Inference; costlier and lower fidelity).
- Production time (Inference, unsourced): 20 to 40 minutes per 15 to 30 s Short once a template exists. Very short clips (3 to 14 s) are already the norm in the sample (flazW414MZg 3 s, rIijGVxm4HU 6 s).
- Accuracy burden: low for Excel formula/shortcut tips (stable), medium for Windows/macOS/iOS (version-specific, moves each September for iOS and each Windows feature update), high for free-tool roundups (tools shut down or change plans). Many sampled titles promise "100 shortcuts" in 6 to 19 seconds, which is clickbait (the measured 6 s video rIijGVxm4HU "100 Essential Keyboard Shortcuts" cannot show 100).
- Copyright: own screen recording is low risk; avoid stock music (Content ID) and third-party logos beyond fair mention. Inference.

## Monetization and policy

- Same July 2026 inauthentic-content clarification applies, and more sharply here: templated "5 Excel shortcuts" Shorts are exactly the repetitive, easy-to-mass-produce pattern, and tutorials that copy common material "could also qualify" ([TechCrunch](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos)).
- RPM: no sourced Shorts RPM for software/productivity. The AIR study has no such niche and shows Shorts RPM $0.02 to $1.48 for niches it does cover ([air.io](https://air.io/en/air-data-findings/what-is-youtube-shorts-rpm-in-your-niche-in-2026)). AutoAIShorts places "SaaS and tech reviews" in its highest RPM tier but gives no number for it (vendor, self-reported). Audience country dominates RPM, so a South Asian audience (what the sample implies) earns less than a US one.
- Advertiser-friendliness: highly brand-safe (inference). No YMYL, no made-for-kids exposure in Excel/Windows/iPhone tips. Disclosure rules matter only if AI-generated realistic visuals are used (not needed here).

## Risks

1. Views per Short are small in the measured slice (max 3.6k in the sample); no breakout evidence.
2. Mass-produced-content demonetization for template shortcut Shorts.
3. Crowded long tail from low-cost South Asian creators in the measured query.
4. Device coverage: no Windows/Android capture on a Mac mini without extra tooling.
5. Version drift: iOS and Windows tips go stale at each major release.
6. Long-form dominates this niche's established winners, so a Shorts-only channel faces a monetization and discovery ceiling (Inference).

## Gaps

- iPhone, Android, Windows, macOS, Notion and free-tools demand was not measured by API (query B2 returned no items; cap prevented a retry).
- English-US-only Excel Shorts leaders; the sample is heavily non-English and approximate in order.
- Any outlier channel to run a repeatability check on.
- Sourced RPM for productivity Shorts; audience age/country.
- The 150.7K Short of iOSProHacker was not identified by title (prepublish page gives only numbers), so its format is unknown.
