# N08: History / ancient mysteries (A) and Geography / travel / country comparisons (B), English Shorts demand, window 2026-10-28 to 2026-11-27

## Method notes (read first)

- YouTube Data API via `mcp__youtube-josie__call_api`. Used exactly 4 `search.list` calls (type video, videoDuration short, publishedAfter 2026-10-28, order viewCount, relevanceLanguage en, regionCode US, maxResults 25): A1 "ancient history mystery what really happened" (totalResults 203,387), A2 "dark history facts war empire" (53,731), B1 "countries ranked map geography" (91,287), B2 "country comparison travel facts cities" (63,345; returned only 14 items). No quota error. All other data from `videos.list`, `channels.list`, `playlistItems.list` (1 unit each).
- Caveats: `totalResults` is a relative indicator only and the four queries differ, so the numbers are not comparable like for like. `order=viewCount` results were only roughly sorted. The search sample is NOT a census: several of the best Shorts below were found through channel upload playlists (marked "uploads"), not through search. Everything was read on 2026-11-27, so videos from the last 1-3 days are not mature.
- "Shorts" = videos returned by `videoDuration=short` (up to ~3 min) or uploads of Shorts-only channels. Almost all geography Shorts are 11-60 s; history Shorts run 30 s-3 min.
- View counts caveat: Google's developer revision history says that from 2026-08-27 "YouTube will count public views the moment a video begins to play" for all formats ([Analytics API revision history](https://developers.google.com/youtube/analytics/revision_history), search snippet). A 12-25 s looping Short therefore collects public views more easily than before; public views are not engaged views. Inference: this inflates the ~400k-1M numbers for 11-25 s geography Shorts relative to older benchmarks.
- Survivor bias: every channel below was found because it already has a high-view video. Labels: facts carry a video id, channel id or URL; "Inference:" marks my reasoning. Notes are in English like the sibling files n02-n04.
- Money rule that applies to both niches (YouTube blog, 2026-08-10; verified through [YouTube Blog](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn) and the secondary [Drawn Films summary](https://drawnfilms.com/blog/youtube-shorts-monetization-requirements)): from 2027-02-01 a channel needs 10 million qualified Shorts views in the last 90 days to earn Shorts ad revenue, and new YPP applicants need 8,000 watch hours in 365 days or 20 million Shorts views in 90 days (plus 1,000 subs). Channels under the bar stay in YPP and keep long-form earnings. The earlier report `reports/Content tiếng Anh nhu cầu sẵn.md` states the same rule.

---

# A. History and ancient mysteries

## Verdict

**Weak measured demand for a 2-sub channel; do not make it the lead niche.** In the 30-day window the top Shorts from two history queries (50 videos) peaked at 41k views, and the best real-history Short I found, "10 Worst Ottoman Sultan Ranked" (`9GXjDiWMRwA`), reached 220,427 views on a 2,020-sub channel (a single outlier; the next-best video of that channel has 61,947). Geography on the same method returned several Shorts above 500k. If tested at all: **ranked or countdown series about ONE empire or dynasty with original script and numbers** (the `context` channel pattern), 60-150 s, public-domain art. Main risk: a flood of near-identical AI-voice channels plus the inauthentic-content policy. Confidence: **medium** that history is weaker than geography in this window (measured on the same method), **low** on which history sub-niche is best (one outlier, no verified public-domain-imagery success story).

## Demand table (search sample, window 10/28-11/27; Shorts only)

| # | Title | Video id | Views | Duration | Channel (id) | Subs | Videos | Channel created |
|---|---|---|---|---|---|---|---|---|
| 1 | The Emperor You Killed in Skyrim Threw Hammerfell Out of the Empire (game lore, not real history) | 9_wsOO_n9FY | 41,432 | 0:34 | TinyTamriel (UCIMlstHeFQkYzoM-QGB502g) | 2,140 | 18 | 2018 |
| 2 | The Dark Side of Ottoman Succession | dkojyc1wYss | 24,258 | 1:41 | context (UCqjWPpxiAN34Ch5iEFp_vRw), PK | 2,020 | 23 | 2025-12-01 |
| 3 | The British Execution Method That Terrified India in 1857 | nQVLl-udegA | 15,179 | 0:05 | Dark History (UCmkAC3OgpgCGOv6pPQVDS7A), US | 1,750 | 559 | 2025-12-26 |
| 4 | Did Humans Kill the Neanderthals? | ldVWME7OgXo | 14,224 | 2:03 | History Quest Hindi (UCVtlIfXSEyld8MGw5lGDfGQ), IN | 580 | 99 | 2025-10-11 |
| 5 | World War I Cost $186 Billion | 3JfBJKrYdKY | 8,037 | 0:06 | Dark History (same as #3) | 1,750 | 559 | 2025-12-26 |
| 6 | Sita's Swayamvar that never actually happened | D6SfpFZJgBI | 6,742 | 2:18 | Rudra Katha (UCw55LEQmOyBEmHmx1U-zj_A) | not fetched | n/a | n/a |
| 7 | The Missing 18 Years of Jesus (Part 1) | QGO8JGYXLSA | 3,325 | 0:54 | Owl & Lantern (UCZl76QpLXBFc9840KYKIJlA) | 353 | 20 | 2026-05-19 |
| 8 | Mohenjo-Daro: The 4,500-Year-Old Mystery | 6PqZgZlkAGg | 2,610 | 0:34 | Discover The Past (UC_OSsz8qIQqbSNKde9pflOA) | not fetched | n/a | n/a |
| 9 | What Actually Happened Inside Ancient Egyptian Tomb? | k-PUPWG34JE | 2,534 | 2:06 | Fact Crusade (UCjQtUmCzgg5DTtbgiIwdzCQ) | not fetched | n/a | n/a |
| 10 | 6 Bizarre Historical Events That Actually Happened | QxuNcRLDRqg | 2,431 | 1:19 | FUCT Archives (UCSPgd7XLV1ANv9o09mym58w) | not fetched | n/a | n/a |
| uploads | **10 Worst Ottoman Sultan Ranked** (outlier) | 9GXjDiWMRwA | **220,427** | 2:29 | context | 2,020 | 23 | 2025-12-01 |
| uploads | 08 Worst Ottoman Sultan Ranked | 4_09VC0xFtU | 61,947 | 1:46 | context | 2,020 | 23 | 2025-12-01 |

The other ~38 videos of the 50 sit at 634-1,700 views (e.g. Mohenjo-Daro `nq2gth-QtE4` 2,491; Bermuda Triangle `jSe8SGwJSK8` 1,507; Unit 731 `QJ0bZyyMMq0` 1,348). Outlier flag (channel under 10k subs and a Short over 100k): **one**, `9GXjDiWMRwA`, found only through uploads, not through search.

## Repeatability

Uploads playlist (UU + id) fetched for the three best small channels:

| Channel | Last N uploads | Median views | Over 100k | Reading |
|---|---|---|---|---|
| context (UCqjWPpxiAN34Ch5iEFp_vRw) | 15 (11/09-11/23) | 11,846 | 1 (220,427) | Countdown "Worst Ottoman Sultan Ranked" 10 to 5: 220k, 18.8k, 61.9k, 22.0k, 17.1k, 11.8k. "How [ruler] Died" single-person Shorts: 1.5k-4.8k. |
| Dark History (UCmkAC3OgpgCGOv6pPQVDS7A) | 15 (11/25-11/27) | 4,168 | 0 | Max 33,865 (German MG 15). Lifetime 22.7M views over 559 videos (about 40k per video), so earlier uploads did much better than the current 4k median. |
| Riccardo Harrison (UCQRAcPekYN6FxZHsnCUC_0g) | 15 | about 1.1k | 0 | Flat 0.6k-4.1k, 171 videos, 1,750 subs. |

- Inference: the 220k hit is closer to a one-off than a repeatable engine (next ranked entries 12-62k), but the ranked-series format kept producing 12-62k on a 2k-sub channel, which is the best repeatable signal found in history.
- Same-topic duplication: "Rome / Caligula declared war on the ocean" appears from five unrelated channels in five days (11/08-11/13): `X487K2MVLrM` 1,196; `a_1j8ZViYlQ` 1,328; `wkZp8Hw-zdQ` 1,263; `dVgpGbztUWc` 1,226; `xdWmhAftAwo` 1,246 views. Mohenjo-Daro also appears from two channels (`6PqZgZlkAGg`, `nq2gth-QtE4`).

## Supply

- Relative `totalResults`: 203,387 for the mystery query and 53,731 for the dark-history query, vs 91,287 / 63,345 for geography (not like for like).
- The window is dominated by brand-new, tiny channels: Crax Clips (9 subs, created 2026-11-21), Dark Archive (7 subs, 2026-11-09), THE MIDNIGHT DOSSIER (13 subs, 2026-11-06, 8 videos), RewindLab (269 subs, 2026-11-01), War & Empire (14 subs), The Dark Historian (73 subs, 83 videos, about 450 lifetime views per video), History's Epic Stories (65 subs, 66 videos).
- Inference: roughly 1.0-1.7k views looks like the standard floor for a new history Short from an unknown channel; about 30 of 50 results sit in that band. Dozens of AI-voice channels share the same topics (ocean war, Mohenjo-Daro, Cambyses' lost army, Library of Alexandria).
- A ByNiche aggregator page for "ancient history" (est. data, not YouTube's) reports 73 long-form channels tracked, 88% faceless, median 1,864 views per video, and 26 Shorts channels tracked ([ByNiche](https://byniche.app/en/niches/ancient-history), updated 2026-11-27; methodology = Data API plus its own RPM estimates).
- I did not find any 100k+ sub history Shorts channel in the sample; this does not prove none exist (see Gaps).

## Audience and demand type

- Evergreen with spikes around anniversaries and viral curiosities. Measured: many topics are Indian-subcontinent history (Mohenjo-Daro, Ramayana, Kuldhara, Bhangarh Fort, Ottoman/Mughal, Ashoka) and the channels with the best numbers are from PK/IN (context, History Quest Hindi, Rudra Katha). Inference: audience is a mix of South Asia and the US/UK; age and intent not visible in the sources. Search intent is "what really happened" curiosity, entertainment rather than study.
- Titles that repeat in the window: "What really happened", "mystery", "dark history", "Declared war on the ocean": the hook formula is saturated.

## Faceless production

- Formats that need no face: AI-voice narration over public-domain art/maps/stock; text-on-screen countdowns (context pattern); Blender 3D is unnecessary. A 60-120 s Short needs research plus a source-checked script, so an honest estimate is 1.5-3 hours per Short (Inference; no sourced production-time figure).
- Imagery without budget: The Met Open Access has over 492,000 public-domain images with free and unrestricted use ([The Met](https://www.metmuseum.org/hubs/open-access), search snippet; its FAQ page returned HTTP 429). Wikimedia Commons: reuse terms vary per file (the Commons reuse page returned 404 in this session, so CC BY / CC BY-SA attribution detail is unverified here). A first-person history-Shorts blog warns that "'Historical footage' does not mean 'copyright-free'" and lists Prelinger Archive, Library of Congress, NASA, Wikimedia Commons, CriticalPast and National Archives as safer sources ([Earn with YouTube](https://www.earnwithyoutube.com/blog/how-to-make-history-shorts-channel-2026); no channel numbers given).
- Music: YouTube Audio Library or self-synthesised only; with a Content ID claim "a Short's earnings can be reduced or removed" ([ShortSync](https://www.shortsync.app/resources/how-much-do-youtube-shorts-pay-2026), secondary).

## Monetization and policy

- **Inauthentic content** (renamed July 15, 2025): "content that is repetitive or mass-produced"; not allowed: "AI-generated content made with generic or unoriginal templates giving the impression of mass production" and "minimal variation across videos"; allowed: same intro/outro with different bulk content, series with "distinct storyline, focus, or concept" ([YouTube Help: channel monetization policies](https://support.google.com/youtube/answer/1311392)). Reused content: allowed if viewers "can tell that there's a meaningful difference"; applies "to your channel as a whole" (same page).
- **Visible effect in 2026 (all secondary reporting):** Google research on a Scalable Cluster Termination System is reported to have terminated "50,000 clusters covering 130,000 channels" in six months, detecting shared templates, non-human posting frequency and synced upload schedules; the article says it is published research, not confirmed live infrastructure, and does not break channels out by niche ([Fstoppers](https://fstoppers.com/artificial-intelligence/how-google-machine-terminated-130000-ai-slop-youtube-channels-six-months-903645)). Headlines of 2026-01-28 report YouTube removing top AI-slop channels (4.7 billion+ views) ([The Verge](https://www.theverge.com/news/869684/youtube-top-ai-channels-removed-kapwing), [Android Police](https://www.androidpolice.com/youtube-is-indeed-getting-rid-of-ai-slop); search snippets only, both pages blocked for fetch). Kapwing (Oct 2025 data): 104 of the first 500 Shorts (21%) shown to a new account were AI-generated, 165 (33%) brainrot; it does not discuss history or facts channels ([Kapwing](https://www.kapwing.com/blog/ai-slop-report-the-global-rise-of-low-quality-ai-videos)).
- No source found that names a history AI-slideshow channel demonetized in 2026. Inference: the policy shows up as a ceiling on views and a clustering risk, not as visible public cases; Dark History's drop from ~40k lifetime average to a 4.2k recent median is consistent with decay but not proof.
- **Sensitive and graphic content** ([Advertiser-friendly guidelines](https://support.google.com/youtube/answer/6162278?hl=en)): full ads for violence "shown in historical events like wars, as part of an educational video"; limited ads for "dead bodies with obvious injury or damage in educational or documentary settings" and "raw footage of armed conflict without injuries"; no ads for graphic dead bodies in non-educational video. Sensitive events: loss of life discussed in a non-exploitative way keeps full ads; "creators may not monetize content that profits from or exploits a sensitive event". Hateful content: protected groups referenced non-hurtfully keep full ads; unobscured slurs used for education get limited ads. Inference: genocide/atrocity topics (Unit 731, executions) are monetizable only as sober educational treatment; a thumbnail or hook that exploits gore risks limited/no ads, and the policy applies to title and thumbnail too (secondary: [auditsocials](https://www.auditsocials.com/blog/youtube-advertiser-friendly-guidelines-2026-content-categories-self-certification-inventory-modes-brand-suitability)).
- **AI disclosure:** required for AI scenes that look realistic and "alter footage of a real event or place" or "generate a realistic scene that didn't actually occur"; not required for non-realistic content, scripts, thumbnails ([YouTube Help](https://support.google.com/youtube/answer/14328491?hl=en)). Inference: AI-rendered realistic "ancient scenes" or photoreal battle reconstructions need the label; using real public-domain art avoids it.
- **RPM:** no credible Shorts RPM for history. ByNiche estimates long-form history RPM $2.2-5.5 and Shorts $0.04-0.1 per 1,000 views (estimated, aggregator). AIR (274 channels): most niches' Shorts RPM about $0.07-0.20, United States $0.328 per 1,000 ([AIR Media-Tech](https://air.io/en/air-data-findings/youtube-shorts-rpm-vs-long-form-how-much-do-shorts-earn-in-2026)); Education & Science long-form RPM $14.97-18.23 there, no Shorts sample.

## Risks

1. Mass duplication: five identical topics in five days at about 1.2k views each means a new channel competes with an AI-slideshow flood and gets the "new-channel floor".
2. Inauthentic/reused-content review hits templated AI-voice-over-stock exactly; history Shorts are the canonical example.
3. Fact-check burden and sensitive-event handling (a wrong claim in "what really happened" is both a credibility and an advertiser risk).
4. Evidence of a ceiling: after 50 videos, no verified small-channel public-domain history Short above 41k; the 220k video came from a countdown, not from mystery content.
5. 2027 Shorts revenue threshold (10M views/90 days) is far from the ~12k median seen on the best history channel.

## Gaps

- I did not measure the real top history Shorts (millions of views); two narrow queries returned a ceiling of 41k, so mature big channels are not represented. I did not use a third query because of the 4-call cap.
- No audience-country or age analytics (no access to other people's Analytics).
- No sourced case of a small channel with original scripting plus public-domain imagery growing in the window (the best, `context`, imagery source unknown).
- No source for RPM of history Shorts, no Google Trends, Reddit or creator post-mortems with numbers (the one first-person post-mortem has no numbers).
- Wikimedia Commons reuse page was not retrievable; Met FAQ blocked (429).

---

# B. Geography, travel and country comparisons

## Verdict

**Strongest measured demand of the two, and the only one with several sub-10k-sub channels at 500k-1M views in 30 days.** Test first: **true-size / "X fits inside Y" country-comparison map Shorts, 20-30 s, with sourced public-domain data (Natural Earth plus NASA Blue Marble), music from the YouTube Audio Library and AI narration**, i.e. the Drowsy Atlas and Geo Space pattern. Main risks: the format is templated (inauthentic-content exposure), views are likely South Asian-heavy (low RPM), disputed-border handling, and view inflation from 12-25 s loops. Confidence: **medium-high** that demand exists (8+ small channels, 30 days, sample of 15 uploads each), **medium** that a brand-new 2-sub channel can reproduce it (the winners are 1-9 months old and some were created in October 2026, but survivor bias is large).

## Demand table (search sample unless marked uploads; window 10/28-11/27)

| # | Title | Video id | Views | Duration | Channel (id) | Subs | Videos | Channel created |
|---|---|---|---|---|---|---|---|---|
| 1 | **The Fall of the French Empire 1812** (uploads, countryball edit, AMOUR PLASTIQUE audio) | Yt2vrhgsinU | 1,056,553 | 0:24 | GeoGO_Editz (UCSE_uEHCVA6OMQKrmo4yPmA), IN | **6,820** | 17 | **2026-10-20** |
| 2 | Destroying Europe (Part 11) | u28tozyVFpM | 1,048,932 | 1:01 | PortugalCountryBali (UC7hbGuZl4d6zGZ45b4WK3Jw) | 140,000 | 1,134 | 2023-12-16 |
| 3 | Countries Ranked by their Safety | OklT-pB9A2c | 852,674 | 0:46 | GeoGO_Editz | 6,820 | 17 | 2026-10-20 |
| 4 | Countries that are similar to shapes | Hhl5cezQubg | 789,658 | 0:22 | GeoGO_Editz | 6,820 | 17 | 2026-10-20 |
| 5 | Countries And Their Civil Wars | -_k9G8PEBR0 | 745,893 | 0:19 | BE KIND PAK (UCqz0JXd0GSAUnATofwjpZqA), PK | 53,700 | 54 | 2023-08-22 |
| 6 | Destroying Europe (Part 12) | Z9Vv60E-Ik0 | 669,285 | 0:55 | PortugalCountryBali | 140,000 | 1,134 | 2023-12-16 |
| 7 | **South Korea Geography Facts (vs India, China, Russia)** | iFqOWGG-4f0 | 651,101 | 0:22 | Geo Space (UCItPqxu7XH4ZgEGs_T08yaA), IN | **7,220** | 69 | **2026-10-14** |
| 8 | **What If Pakistan Moved to Kazakhstan?** (uploads) | IkS8mCduxhk | 543,056 | 0:22 | Geo Space | 7,220 | 69 | 2026-10-14 |
| 9 | Countries ranked by their freedom | cBIlR_X0LoY | 519,813 | 0:46 | Austro-Canadian_Editz (UCMcxM4qYmXflUbggRejHPFQ) | 111,000 | 1,207 | 2006 |
| 10 | Countries ranked by military | 8BXFbKu9kek | 446,498 | 0:46 | Countrylog (UCMZeUaw791T3sSbjYI_oZCA) | 19,300 | 33 | 2026-10-01 |

More outliers (channel under 10k subs and a Short over 100k):

| Title | Video id | Views | Duration | Channel | Subs / videos / created |
|---|---|---|---|---|---|
| Pakistan Is Way Bigger Than You Think (uploads) | H-UcpoyqTNY | 307,595 | 0:26 | Drowsy Atlas (UClDzdUU7iiaQp_M3ki2dUCw), US | 1,350 / 83 / 2015 |
| Iraq Is Way Bigger Than You Think | ejTmZia7p1k | 291,466 | 0:31 | Drowsy Atlas | same |
| Saudi Arabia Is Way Bigger Than You Think (uploads) | seR1nABHJuc | 159,034 | 0:26 | Drowsy Atlas | same |
| Countries Distance (uploads) | qOAV1SgY8fA | 320,247 | 0:12 | Ghar Tv Drama (UCimEa2kSJoiCIPKquweGJjA), PK | 10,000 / 144 / 2026-06-01 |
| There's nothing we can do - Qing Dynasty (uploads) | jXNaZrvXKXg | 345,323 | 0:21 | Ghar Tv Drama | same |
| Which countries can end the world (Hindi title, uploads) | 2tUmctrKJPo | 375,884 | n/a | TerraXmap (UCaCFWfjnuevfpYtlze9gVag), IN | 722 / 25 / 2026-10-25 |
| Countries And Their Footballers Part 1 | P2si3qmO7ms | 161,870 | 0:26 | Atlasnap (UCzY614tuXpu1kv4zfjBz4EQ), BR | 517 / 16 / 2026-02-22 |
| Weakest vs. Most Powerful Country in Africa Ranked | kXrYzJSS7ac | 140,413 | 1:27 | Globe Gauge (UCQ4VKKgm1Ln_FX5OneoeKPQ), US | 1,260 / 7 / 2024-07-09 |

Other: Geo Space `4qA9QMm9tZ8` (Chile is longer than you think) 423,787, `2JrdODAmSAs` 384,146; EVERLOOP `gpJAxZMyM_Q` (Europa vs countries, space) 714,227; GeoNique (UCqbsrT9KKnfNtmNASAbGzrA, 26.8k subs) `9ta6h1KiBVY` 423,357.

## Repeatability (last 15 uploads, uploads playlist)

| Channel | Median views | Over 100k | Reading |
|---|---|---|---|
| Geo Space (7,220 subs, 69 videos, 2 per day) | 102,243 | 8 of 15 | Range 30k-543k; best repeatable. Format: country size comparisons, "what if X moved to Y". |
| Ghar Tv Drama (10,000 subs) | 143,881 | 9 of 15 | Range 22k-345k; series "Countries compared by population Part N", "Distance". |
| GeoGO_Editz (6,820 subs, 17 videos, 1 per day) | 88,912 | 6 of 15 | Range 6k-1.06M; 4.3M lifetime views in 38 days. Follow-ups decay: "Countries similar to shapes" 789,658 then part 2 51,193. |
| Drowsy Atlas (1,350 subs, 2 per day) | 31,300 | 2 of 15 (plus Iraq 291k) | One title template "X Is Way Bigger Than You Think": 0.8k-307k, US states lower (Arizona 818), countries higher. |
| Atlasnap (517 subs, daily) | 17,487 | 1 of 15 | "Countries And Their [theme] Part N": 0.3k-162k. |
| Globe Gauge (1,260 subs, 7 videos) | 2,669 | 1 of 7 | Hit not repeated: 1.7k-55k, one 140k. |
| TerraXmap (722 subs, Hindi titles) | about 2.2k | 1 of 15 | One 376k, the rest 25-12k: a one-off. |

Inference: at least four sub-10k-sub channels sustain a 30k-140k median on country-comparison Shorts for weeks, so it is not only one-off luck; sequels of a viral Short typically decay (790k to 51k), so the engine is volume of new angles, not repeating a hit. The October-2026 channels (GeoGO, Geo Space, TerraXmap, Countrylog) are about one month old, so durability beyond 30 days is unmeasured.

## Supply

- Mid-size clones are many and growing: PortugalCountryBali 140k subs, 1,134 videos, 202M lifetime views; Austro-Canadian_Editz 111k; Geo Spark 88k (377 videos); Polandball Go 60.5k; BE KIND PAK 53.7k; ThatOneTitanic 33.1k; GeoNique 26.8k; Countrylog 19.3k (33 videos, 15.2M lifetime views, created 2026-10-01); Philip DeSantis 263k (1,428 videos, broader geography). Relative `totalResults`: 91,287 and 63,345.
- Titles repeat the same frames ("Countries ranked by X", "Countries compared by population", "[Country] is way bigger than you think"), so supply is dense but most of it is South Asian-run clones.
- Inference: not as saturated by AI-slideshow slop as history because the format is a visual template, not a narrative script; but identical templates across many channels are the same exposure to the inauthentic-content "cluster" detection.

## Audience and demand type

- Evergreen facts and comparisons; spikes around news (wars, borders, military rankings). Channel countries: IN (GeoGO_Editz, Geo Space, TerraXmap, FactFleet), PK (Ghar Tv Drama, GeoNique, Geo Spark, BE KIND PAK), BR (Atlasnap), US (Drowsy Atlas, Polandball Go, Globe Gauge, Philip DeSantis). Several descriptions address Indian viewers directly ("If you're from India, don't forget to LIKE", `IkS8mCduxhk`). Inference: a large share of views is probably from South Asia and from teens interacting with country-identity content; no analytics were available to confirm. Search used regionCode US, which only biases ranking.
- Intent: entertainment, national pride, "where is my country", quick curiosity; not travel planning.

## Faceless production

- Three formats found: (1) countryball/edit with After Effects and trending slowed audio, no voice (GeoGO description tags `#aftereffects`; 22-46 s); (2) AI-voice true-size map overlay (Drowsy Atlas, 26-31 s); (3) ranked lists with voice and map (Polandball Go, Globe Gauge, up to 1:27).
- Drowsy Atlas descriptions disclose its stack: borders from Natural Earth (public domain), imagery from NASA Blue Marble (public domain), music from the YouTube Audio Library, narration "AI voice", area figures cited to the US Census and Wikipedia, with a note that the Kashmir boundary follows Natural Earth and is not a statement on any claim (`H-UcpoyqTNY`, `seR1nABHJuc`).
- Map data licences: Natural Earth is public domain, attribution not required, commercial use allowed ([Natural Earth terms](https://www.naturalearthdata.com/about/terms-of-use)). OpenStreetMap is ODbL and requires visible attribution ([OSM copyright](https://www.openstreetmap.org/copyright), [OSMF attribution guideline](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines)); GADM was not verified in this session. An open-source pipeline for map explainers uses NASA Blue Marble + Natural Earth, a script, a voice and ffmpeg ([Geography-Map-Style-Animations](https://github.com/Caesarscales/Geography-Map-Style-Animations); production time per video not stated).
- Inference: for this requester (Blender, scripts, TTS, no budget) a Natural Earth + Blue Marble pipeline is fully in reach and cheap: roughly 30-60 min per Short after a template exists (no sourced time figure; the cadence of 1-2 daily uploads by one-person channels suggests it). Content ID risk is mainly music: use the YouTube Audio Library; the trending phonk audio used by the Editz channels is chosen inside the YouTube app and is a monetization/claim risk (Shorts music reduces the pool and a claim can zero a Short, ShortSync, secondary).

## Monetization and policy

- Same 2027 threshold as above: 10M views per 90 days to earn Shorts ads. Inference (arithmetic from channel totals): Geo Space has 8.5M lifetime views in about 44 days and GeoGO 4.3M in 38 days, i.e. roughly 10-17M per 90 days, so only the hottest channels would clear the bar; a median 30k-per-Short channel at 2 per day gives about 5M per 90 days.
- Shorts RPM: AIR Media-Tech 274 channels: most niches about $0.07-0.20 per 1,000 views; United States $0.328 (no sample size given); Shorts pay 3-14% of long-form RPM in almost every niche ([AIR](https://air.io/en/air-data-findings/youtube-shorts-rpm-vs-long-form-how-much-do-shorts-earn-in-2026)). By viewer country: US $0.33, AU $0.19, UK $0.17, CA $0.17, DE $0.16 ([ShortSync](https://www.shortsync.app/resources/how-much-do-youtube-shorts-pay-2026), secondary reporting AIR data). No geography-specific Shorts RPM found. Inference: a South Asian-heavy audience pushes the blended RPM toward the low end.
- Policy exposures: (1) templated repetition, as in the inauthentic-content wording above; Drowsy Atlas uploads the same title template twice daily, which is exactly "minimal variation across videos" unless each video carries distinct data and script; (2) disputed borders and territorial "what if" content (Kashmir, Taiwan, Qing territories); `jXNaZrvXKXg` and `WuJ-6D0ehR8` carry disclaimers ("does not promote any political ideology or territorial claims"). Advertiser guidelines treat controversial issues as limited ads when presented educationally and no ads when graphic ([YouTube Help](https://support.google.com/youtube/answer/6162278?hl=en)); no source says maps of disputed borders are demonetized; (3) made-for-kids: cartoon/countryball formats and songs tagged "GeographyForKids" (`rez3UFWG13M`) risk MFK classification; YouTube says it uses machine learning to identify videos "clearly directed to young audiences" and MFK videos are recommended alongside kids' videos ([YouTube Help](https://support.google.com/youtube/answer/9527654?hl=en)); consequences for ads are in a separate page not fetched.
- AI disclosure: not needed for non-realistic maps and graphics; AI voice-over was not addressed on the disclosure page.

## Risks

1. Template saturation: many clones, hit sequels decay, and 30-day-old winners may fade.
2. Audience and RPM: South Asia-weighted views make a 10M-view/90 day bar even less valuable; US share unknown.
3. Inauthentic-content/cluster detection on identical templates posted daily.
4. Borders and politics: needs a single declared data source, a neutral boundary policy and careful wording.
5. View-count inflation since 2026-08-27 and 12-25 s loops: views overstate engaged demand.
6. Music claim risk if copying the phonk-edit format.

## Gaps

- No audience country/age data; RPM by niche or country for geography Shorts not found.
- GADM licence, Wikimedia Commons per-file reuse rules and NASA media-usage terms were not verified here (NASA public-domain status is taken from the channel's own disclosure and the Geo Kit repo, not from NASA).
- I did not watch the videos; production method (AI voice vs music only) is inferred from descriptions and titles, except where a description states "Narration: AI voice".
- Durability beyond 30 days for the October-2026 channels is unknown; no creator post-mortem with revenue found for map Shorts.
- The Verge and Mashable pages were blocked, so the 2026-01 AI-slop removal is cited from search snippets and Android Police title only.
