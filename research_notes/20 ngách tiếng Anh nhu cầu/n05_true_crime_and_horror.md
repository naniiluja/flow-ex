# N05: True crime / unsolved mysteries (A) and horror / Reddit story narration (B), English Shorts, US-first

Window of measured data: videos published 2026-10-28 to 2026-11-27 (stats read 2026-11-27). Method: 4 `search.list` calls (2 per niche; no quota error), then `videos.list`, `channels.list`, `playlistItems.list`. Source for every number is the YouTube Data API (videos/channels ids given inline). Notes on data quality:
- `order=viewCount` did NOT return a strictly sorted list (observed), so "top 10" below is the top of what the API surfaced plus the uploads of outlier channels. It is a sample, not a census.
- Views are lifetime-to-date, so videos from 28 Oct have had 4 weeks and videos from 25 Nov have had 2 days.
- The window contains the Halloween tail (31 Oct), which probably inflates horror (Inference).
- `search.list` `totalResults` is a relative indicator only: "true crime unsolved mystery" 77,583; "cold case disappearance" 157,019 (includes TV/news clips); "reddit scary story nosleep" 19,630; "creepy horror story" 530,353 (includes Hindi and Roblox content). Query-specific and noisy.
- "Short" here = `videoDuration=short` (<4 min). Some 2-3 min items may be on the Shorts shelf or in the regular feed; the API did not tell me which.

---

## A. True crime and unsolved mysteries

### Verdict
- Demand is real but the average English true-crime Short is small: in a sample of 37 Shorts the median was about 4,800 views and only two channels (DARK LOGS, GrimTrace Archives) produced anything over 100k.
- Best sub-niche to test first: "dark case story" Shorts of 60-100 s about historical or long-closed cases (missing persons, hoaxes, vanished heirs), told non-graphically, with a hook title in the pattern "In 1910 She Left to Buy a Dress. She Was Never Seen Again." Avoid recent homicides and living private people.
- Main risk: repeatability. The only clear small-channel outlier (GrimTrace, 432k on 2,170 subs) looks like a one-off; the one repeatable channel (DARK LOGS) is 47k subs and is horror/true-crime hybrid, not pure documentary.
- Confidence: low to medium. High confidence that demand exists; low confidence that a 2-subscriber channel can reproduce DARK LOGS-type results.

### Demand table (English true-crime / mystery Shorts surfaced, window 28 Oct - 27 Nov)
| Video id | Title (trimmed) | Views | Dur | Channel | Subs / videos / created |
|---|---|---|---|---|---|
| 4u5jEPrbAYA | Turned Human Skin Into Leather | 508,194 | 1:13 | DARK LOGS | 47.3k / 109 / 2026-02-02 |
| TNlzzSN-0xk | In 1910 She Left to Buy a Dress. She Was Never Seen Again. (Dorothy Arnold) | 432,386 | 2:25 | GrimTrace Archives | 2,170 / 161 / 2021-06-25 (OUTLIER) |
| qlbg-yCC7KY | Her Parrots Begged for Their Lives | 180,905 | 1:38 | DARK LOGS | as above |
| 18Ds-jPhMV8 | Masked Killer Who Returned #MichaelMyers | 141,368 | 1:12 | DARK LOGS | as above |
| 4uevfg7x7Go | Nine Children Died After Meeting | 127,775 | 1:38 | DARK LOGS | as above |
| kn95DXsd0nI | Woman Who Fooled an Entire Town | 101,399 | 1:34 | DARK LOGS | as above |
| MH9snH_1aqQ | Kentucky's Oldest Missing Child Case | 56,894 | 1:09 | Scary Mysteries | 1.04M / 1,302 / 2016 |
| A7Ir-Q6BYx0 | Tara Calico Polaroid | 29,499 | 1:43 | ScaryAT | 3,610 / 27 / 2025-07 (mostly Hindi uploads) |
| Xf7om6-Btbk | celebrities who went missing | 29,424 | 1:01 | celebritynews79 | 24.9k / 505 / 2026-07-25 |
| ndVEelYAQ0Y | She Was Missing for 3 Years... Inside Her Own House | 24,573 | 0:43 | fvcTUNE | 703k / 348 / 2025-09 |

Outlier rule (channel <10k subs and a Short >100k views): only GrimTrace Archives `UCZb9WjjJoAcbtD2TD4KP_VA` (432,386 views = 75% of the channel's 572,168 lifetime views). ScaryAT has 3.6k subs and 195k/660k hits, but those are Hindi-language Shorts (Green Boots `T8yw4u6ON8k`, Amanda Berry `EZDpK8klPUM`), so they are not evidence for an English audience.

### Repeatability
- DARK LOGS (`UC6D4_wNLbuhJ_t_Noh2ivtA`, last 15 uploads 8-25 Nov): median 36,628; 4 of 15 over 100k (101k, 128k, 141k, 181k); plus the 508k Short from 5 Nov. The single 8:21 long video got 3,590. Total 19.8M views over 109 videos in 9 months. This is repeatable at roughly a 25-30% hit rate. Not "small" (47k subs) and its titles use the hashtags #HorrorStories/#CreepyStories while its video tags say "true crime" (video 4u5jEPrbAYA description), i.e. a hybrid.
- GrimTrace Archives (last 15 uploads 11-27 Nov): median 108 views; best 13,956; zero over 100k. The Dorothy Arnold Short (28 Oct) is outside this 15 and is a one-off. Its 9-15 min long videos got 30-65 views each. Description of the hit asks for "what happened to her" comments and says "true stories the system got wrong" (video TNlzzSN-0xk).
- Scary Mysteries (1.04M subs, `UCiE86yS_VM7qjiICqRPmwLQ`): its Shorts (57 s - 1:14) got 6.7k-17.7k (median about 8.3k), while its 25-30 min videos got 75k-126k in the same weeks. Even a large channel's Shorts are weak here.
- Inference: Dorothy Arnold-type historical-mystery hooks can pop once; sustained hits need the DARK LOGS pattern (very high posting cadence, about 1/day, plus a hybrid horror/true-crime framing).

### Supply
- Crowded. Channels seen in this window range from 1M-sub incumbents (Scary Mysteries 1.04M, fvcTUNE 703k) through mass-posters (celebritynews79: 505 videos in 4 months; History Decoded Hub: 575 videos since 2026-06-02, 44k subs; GrimTrace: 161 videos) to micro-channels with 25-36 subs (CASEFILE ZERO 25 subs, Deep Case 36 subs) whose Shorts got 2-4k views.
- Many creators declare countries other than the US (NG, RU, LU, PK in channel metadata), consistent with a mass-produced, template-based supply (Inference).
- Real news outlets (CBS 13, 6abc, FOX59) and Netflix's JonBenét trailer (24 Nov) also rank for the same queries, so event-driven news competes with evergreen explainers.

### Audience and demand type
- Evergreen core (D.B. Cooper, Isdal Woman, Dorothy Arnold, Zodiac) plus an event-driven layer (new arrests, documentaries, anniversaries) visible in the search results above.
- Audience demographics: no sourced data found in this research. Inference only: general adult audience, curiosity-driven, US/UK/India skew likely; verify with analytics.

### Faceless production
- Format that works without a face: TTS or AI voice, 60-100 s, archival photos/maps/newspaper clippings with slow zoom, on-screen dates and place names, caption words. Blender can make abstract atmosphere (empty road, rooms) with no gore.
- Time per Short: unsourced; Inference: about 1-2 hours per Short once a template exists, because script and image gathering dominate.
- Licensing: avoid news-channel footage and victim social-media photos (Content ID/copyright). Use public-domain archives (e.g. newspapers before 1930), Wikimedia Commons, own maps and screen recordings. Music: royalty-free only.
- Do not name or accuse living private individuals; stay with convicted, officially named or deceased/historical figures.

### Monetization and policy
- Advertiser-friendly rules (primary: https://support.google.com/youtube/answer/6162278): "content focused on blood, violence, or injury when presented without other context" is not suitable for ads; news/educational/documentary context matters. Full ads: fully obscured dead bodies in educational or historical content. Limited ads: dead bodies with obvious injury in educational settings, graphic details of tragedies. No ads: "graphic dead bodies in a non-educational video", ultra-graphic violence.
- Sensitive events: "Discussions involving the loss of life or tragedy that are not exploitative or dismissive" can earn full ads; creators "may not monetize content that profits from or exploits a sensitive event" (same page).
- Controversial issues (child abuse, domestic abuse, suicide, etc.) apply even to commentary; non-graphic descriptive content can earn full ads, child abuse as the main topic is limited, descriptive child abuse gets no ads (same page).
- Third-party summary (vendor blog, Oct 2026, verify against the YouTube page): narration counts, graphic audio can push a video to limited ads, describe that a death happened rather than how it looked, keep gore out of titles/thumbnails: https://fyreinteractive.co/blog/true-crime-youtube-demonetization/
- Real victims: since Jan 2024 YouTube removes content that "realistically simulates" minors and other crime victims narrating their deaths: https://www.theverge.com/2024/1/8/24030107/youtube-ai-deepfakes-true-crime-victims-minors (read via search snippet only; page not fetched).
- Inauthentic content (https://support.google.com/youtube/answer/1311392): not allowed are "image slideshows, templated storylines, or scrolling text with minimal or no narrative, commentary, or educational value" and "AI-generated content made with generic or unoriginal templates giving the impression of mass production". Channels that "use AI-generated personas to deliver information on sensitive topics" cannot monetize (examples are medical/legal; true crime is not named). That page contains no explicit AI-disclosure requirement.
- RPM evidence is weak: true crime Shorts "$0.03-$0.12 RPM" (vendor blog, unverified: https://fluxnote.io/guides/youtube-shorts-rpm-true-crime-niche); Shorts RPMs "cluster between one and ten cents per thousand views", self-reported, not YouTube data (https://www.autoaishorts.com/blog/youtube-shorts-rpm-by-niche). Long-form true crime $2.50-9.00 per 1,000 views, typical about $4.80 (estimate site, method unknown: https://www.revenuelab.fyi/answers/what-is-the-youtube-rpm-for-true-crime-channels).
- AI-disclosure for realistic synthetic imagery of real events: not verified in this session (gap).

### Risks
- Slideshow-with-TTS looks like "templated" content to reviewers; one analytics-visible hit does not make a niche (GrimTrace shows 75% of lifetime views in one Short).
- Defamation/ethics: recent cases and living suspects. Victim exploitation (using a victim's photo for shock).
- Shorts RPM is near-zero; money is indirect (subs, later long form).
- Competition from channels posting daily with the same template.

### Gaps
- No per-country audience split for any channel (no analytics access to others' data).
- No measured RPM from a real channel; all figures above are vendor estimates.
- Whether DARK LOGS is monetized, and its production method (images vs AI video), is unknown.
- Did not check what share of GrimTrace's Oct 28-Nov 11 uploads were hits (outside last-15 window).

---

## B. Horror and creepy story narration (Reddit stories, nosleep, AITA, confessions)

### Verdict
- Split result. "TTS reads a Reddit post over gameplay" shows almost no measured demand for small channels in this window: every small channel in that format got hundreds of views (median about 500), and even MrCreepyPasta (1.72M subs) gets 1.7k-3.8k views on its 2:30 Shorts. The same format is also the one most exposed to the reused/inauthentic-content policy and to author-rights problems.
- Large demand exists for ORIGINAL horror fiction packaged as short stories: fake-history "what this man did was pure evil" Shorts (Afterpast), rule-based Roblox-style town horror (Kip Stories), 12-20 s micro-horror (Disturbia Files), AI cartoon horror (DAS_anomaly). Those channels have 13k-27k subs (Disturbia 202k) and per-video views in the 100k-5M range.
- Best sub-niche to test first: original, rights-clean horror fiction (own script, own visuals via Blender or simple 2D, TTS), 45-90 s, one-idea "rule/town/object" hooks. Do NOT start with narrated Reddit posts.
- Main risk: the successful small channels all use one repeated title/story template, which YouTube's policy lists as non-monetizable ("highly similar storyline template"). Evidence on whether those channels are monetized: none found.
- Confidence: medium for original-fiction demand (several independent small channels), high that Reddit-narration-over-gameplay is a weak starting point.

### Demand table (English horror Shorts / short videos surfaced, window)
| Video id | Title (trimmed) | Views | Dur | Channel | Subs / videos / created |
|---|---|---|---|---|---|
| SRtfJEwG1_0 | Full Moon | 11,781,426 | 2:39 | Baseplate | 1.15M / 275 / 2026-02 |
| 5An6qMbP9rY | Masha and the Bear... NEVER Turn Around (AI) | 8,543,502 | 0:28 | DAS_anomaly | 13.6k / 24 / 2026-07-20 |
| gfgKxcl2r5U | He Built the Cheapest Town in America. Then the Sun Went Out | 4,856,798 | 1:19 | Afterpast | 27.3k / 52 / 2017 |
| t4gvFALEaSs | He Sold the Most Famous Fried Chicken on Route 66... | 3,690,321 | 1:27 | Afterpast | as above |
| KaJN6U5qQU0 | This Kid Fell For The Skinwalker's Trap | 3,253,281 | 0:16 | Disturbia Files | 202k / 241 / 2025-06 |
| gzGATcOnUYw | In This Town, Never Let the Monsters Know You Can See Them | 3,247,470 | 2:52 | Kip Stories | 27k / 19 / 2024-03 |
| 8t6Ds1EbOOc | how could he have found out?! #storytime #redditstories (slime visuals) | 2,884,210 | 1:13 | reddnea | 862k / 363 / 2024-07 (slime creator) |
| HsIhJ8IQpM0 | In This Town, When It Waves, You Have to Wave Back | 2,997,818 | 2:49 | Kip Stories | as above |
| vXIU1EHAdAc | Scary Stories from The Internet / Nosleep Radio | 16,290 | live/long | The Dark Somnium | 885k / 1,053 |
| 0N0eyu3z6R4 | Right on Time (nosleep) | 3,842 | 2:30 | MrCreepyPasta | 1.72M / 3,502 |

Small-channel Reddit-narration items that actually carry the "reddit/nosleep/creepypasta" label: Sophryx (66 subs) 304-1,208 views per Short; Reddit Stories `UCqPeFvTOzI2-E2lGdzebSLg` (49 subs) 346-463; Story Court (4 subs) 1,305; Night Shadow Stories (34 subs, 107 videos) 959; Reddit Nightmares (4 subs) 534; slye13 (146 subs) 1,557; SomethingScary 175; HorrorHiveDaily 411. None approaches 10k.

Outliers (<10k subs and >100k views): none strictly. Closest: DAS_anomaly (13.6k subs, 9.3M channel views, created 2026-07-20) and Afterpast/Kip Stories (27k subs).

### Repeatability
- Afterpast `UCjOTrHNGO5wbOLbzZ_6HxGw` (last 15 uploads, 12-26 Nov): median 590k; 13 of 15 over 100k (min 90k, max 4.86M). Strongly repeatable. Description of the checked video says "Horror fiction. This story, its characters and the restaurant are invented... An analog horror story from AFTERPAST" (video BEk0Zh4Utmw). Every title follows "He [owned/built] the most famous X in America. He never [did Y]....".
- Kip Stories `UCJHN9Q6_vpQtEcjjiTpIiLg` (all 19 uploads, 17-27 Nov, about 1 per day): median 192k; 11 of 19 over 100k; best 3.25M. Series "In This Town..." on Roblox visuals. Repeatable.
- Disturbia Files `UCLEqFVXtyrGtYl5F1npgQ8g` (last 15, 12-26 Nov): median 101k; 7 of 15 over 100k; Shorts of 12-24 s. Large channel (202k) so not a small-channel case. One checked description reads "Credit: kelseycosgrove0 via tiktok", i.e. it republishes another creator's clip (reused-content exposure).
- DAS_anomaly `UCq_KfkbR1LmySXxk5mA0FqA` (all 24 uploads): median 20k; 3 over 100k; 8.54M is a clear one-off (Masha and the Bear derivative of a copyrighted cartoon; the series of 5 Masha videos got 30k-8.5M). Its longer 3-6 min "analog horror" uploads got 644-2,841 views.
- Reddit-narration channels: no repeats of any size.
- Inference: pattern is "rule/premise hook + one-idea fiction, posted daily", not "Reddit narration".

### Supply
- Reddit-narration supply: very high, low yield (see small channels above; big incumbents MrCreepyPasta 1.72M, The Dark Somnium 885k get low Shorts views and focus on long videos).
- Original-fiction horror Shorts: crowded by fast-growing AI/Roblox channels (Baseplate 1.15M, AuraRoblox 219k, DAS_anomaly, Kip Stories). Many channels are 2026-created (Sophryx 2026-02, Baseplate 2026-02, DAS_anomaly 2026-07), suggesting a fast-moving, saturated trend (Inference).

### Audience and demand type
- Evergreen with an October seasonality peak (Inference; my window includes Halloween). The broad "creepy horror story" query also returned a large amount of Hindi and Roblox content, so audience geography is mixed. No sourced demographic data found for English horror Shorts; Roblox-style story content likely skews young (Inference, unsourced), which raises the made-for-kids question below.

### Faceless production
- Reddit narration: TTS + subtitle + background clip (gameplay, stock). Cheap (under about 30-60 min per Short, unsourced estimate), but background gameplay is another recorder's footage unless self-recorded; Minecraft's own guidelines (quoted by a vendor blog, 2026-10-27) permit monetized gameplay if you "add enough of your own unique content", and warn "the person who recorded it can claim your video": https://www.autoaishorts.com/blog/minecraft-parkour-background-legal (Mojang page itself not fetched).
- Original fiction: you can do this with own Blender scenes, simple 2D, or Roblox/Minecraft self-recording; TTS voice plus subtitles; 45-90 s. A sustained 1/day cadence implies heavy templating (Inference). Music: royalty-free or self-made; sound effects self-made.

### Monetization and policy
- Does the July 2025 "inauthentic content" policy hit TTS narration of other people's stories over unrelated gameplay? YouTube's own text (https://support.google.com/youtube/answer/1311392, fetched) says the old "repetitious content" policy was renamed "inauthentic content" on 15 July 2025 and lists as not allowed "similar or repetitive content with low educational value, commentary, narratives, or minimal variation", "image slideshows, templated storylines, or scrolling text with minimal or no narrative, commentary, or educational value", and for reused content "clips ... edited together with little or no narrative"; permission from the original creator "does not exempt content". It names no TTS or Reddit case. So there is no explicit rule against TTS; the exposure is "no added value + templated". A vendor blog reading the policy says reading out material you did not write "may not earn, however good the voice" (https://www.sonexlabs.com/creators/youtube-monetization-ai-voice; vendor of voice AI, so treat as opinion). Another vendor blog (https://falconvid.ai/blog/reddit-story-youtube-channel) says reused content "sinks these channels at Partner Program review"; it quotes no YouTube text and cites no named rejected channel. Sourced evidence of actual demonetizations: one self-reported Reddit case of a 507K Hindi documentary channel flagged "Inauthentic Content" (cited by Sonex, unverified). I could not fetch the r/NewTubers thread.
- Reddit content rules and authors' rights: Reddit User Agreement (https://redditinc.com/policies/user-agreement-july-1-2026) is the primary source but I could not fetch it (blocked); one vendor blog states that posters keep ownership of their text and "crediting the author does not count as a license" (falconvid, unverified). r/nosleep: its moderators went dark in Feb 2020 to protest narrators; stories are under a non-commercial Creative Commons licence and narrators earning AdSense without permission violate it, per a moderator quoted by Tubefilter (https://www.tubefilter.com/2020/02/26/horror-subreddit-r-nosleep-goes-dark-to-protest-youtubers-stealing-their-stories, 2020, may be outdated). The r/nosleep wiki page "Guide: r/nosleep Audio, Image & Video Rules" exists (https://www.reddit.com/r/nosleep/wiki/index/audioimagevideo/) but I could not open it; a search snippet shows r/nosleep bans comments asking authors for permission (ask by DM). r/AmItheAsshole content/narration rules: no source found.
- Practical read: to narrate a specific nosleep story you need the author's explicit permission; AITA-style posts are a grey zone. Original scripts avoid this entirely.
- Made-for-kids: Roblox-themed story content may attract a child audience (Inference); not verified for these channels.
- Shorts RPM: one to ten cents per 1,000 views, self-reported (autoaishorts); horror and true crime sit in a "middle tier" there. No horror-specific sourced figure.
- Synthetic-media disclosure: Afterpast's own description labels its stories fiction, which also reduces the "presented as true" misinformation risk; I found no YouTube text in this session requiring AI disclosure for non-realistic horror fiction (unverified).

### Risks
- Template risk: Afterpast titles and Kip's "In This Town" titles are textbook "highly similar storyline template" examples; they may be demonetized or limited at review (unknown; no source).
- Copying a successful format 1:1 invites accusations; 4-week trend windows (Masha, Roblox towns) can end fast.
- Fiction presented as fact ("true story" in title, e.g. 'True Story, Every Night at 1:18 AM I Get Dragged to Hell') is misleading; avoid.
- Content ID/derivative IP (Masha and the Bear, FNAF, Peppa Pig appear in DAS_anomaly titles).

### Gaps
- No evidence on monetization status of Afterpast/Kip/DAS/Disturbia.
- Their production method (AI images/video vs. hand-made) was not verified.
- r/AmItheAsshole and Reddit User Agreement text unverified; r/nosleep wiki not fetched.
- No audience-geography data.
