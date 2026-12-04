# Niches 07: (A) Sports stats, rumors, transfers and explainers, and (B) Cars, EVs and motorcycles (YouTube Shorts, English, US-first)

Date of research: 2026-11-27. Measured window: 2026-10-28 to 2026-11-27. All view counts were read via YouTube Data API on 2026-11-27 (videos.list, channels.list, playlistItems.list).

## Method caveats (read first)

- search.list budget (4 calls) was spent and behaved badly. Both sports queries (totalResults 1,376 and 6,450) returned ZERO items; the two cars queries returned only 4 and 9 items, and those were low-view videos, not the true top by views. So the search-based "top 10" could not be built as requested. Inference: the API's search index for `videoDuration=short` + `order=viewCount` was unreliable today; not retried because of the hard cap.
- Substitute used for demand: `videos.list chart=mostPopular`, regionCode US, videoCategoryId 17 (Sports) and 2 (Autos), 50 items each (1 unit each), filtered to Shorts-length items. Caveat: this chart is biased toward large or fast-growing channels and mostly shows reposted footage. Small-channel outliers were then pulled from those lists and from the search hits, and their last 12-15 uploads were fetched for repeatability.
- "Shorts" is inferred from duration (under 3 min) and titles/tags; the API does not return aspect ratio. The Space Man's 2:5x videos could not be confirmed as vertical (a WebFetch of `/shorts/d9jVf-DemFw` was inconclusive).
- No small-channel outlier under 10k subs and over 100k views was found in sports (nearest: 11.6k-15k subs). One was found in cars: VehicleMint (3,590 subs, 897k views, India audience).
- RPM numbers online are from vendor blogs with weak or undisclosed methods; treated as weak evidence.

---

# A. SPORTS (stats, rumors, transfers, explainers)

## Verdict

- Demand is enormous and verified: US Sports chart for 2026-11-22..27 is full of Shorts at 1M to 115M views. But the winners are (1) reposted game footage/clips, (2) memes about live news (Aaron Rodgers benched by the Steelers), and (3) AI-generated footballer parody clips. None of those is "stat graphics + AI voice".
- Best sub-niche to test first: NFL/NBA news-event explainers (a "Rodgers benched, what it means" or "NBA Cup quarterfinal stakes" style Short) built from stat cards, stills with licence, and text, tied to the fixed calendar below. Fallback if the owner wants a visual hook: Blender-made generic (non-real-player) animated stat graphics.
- Main risk: footage and likeness. The winning formats either need league footage (copyright claims rising: NBA, Nov 2026) or real players' AI likeness (inauthentic-content policy, removed channels).
- Confidence: MEDIUM-LOW for the stat/rumor-graphics format specifically (no measured small-channel example of it); HIGH that sports demand exists.

## Demand table (US Sports chart, Shorts-length, 2026-11-16..27; subs from channels.list)

| Short (id) | Views | Dur | Channel | Subs / videos | Note |
|---|---|---|---|---|---|
| Yamal & Olise Laughed Too Early... Haaland's Surprise (wJ-A54rpHr0) | 115,031,426 | 15s | GOATZVERSE | 471k / 95 | AI-style footballer clip |
| Mbappe and Yamal laughed too soon... A surprise from Haaland (Yo_wPV_GxLk) | 36,923,509 | 15s | StrongerT | 15k / 18 (channel created 2026-10-19) | Near-outlier; copy of same viral template |
| Bro Really Forgot...(@warriors) (mfZSOSFSP64) | 18,053,518 | 16s | PeakzSanity | 202k / 72 | NBA clip |
| They Thought He Flopped (h34PsebXa0Y) | 17,019,897 | 12s | Coach Clank | 153k / 458 | clip |
| Steph Curry didn't let that happen (rWhXk94GwU0) | 16,229,246 | 29s | GD's Highlights | 8.07M / 7,978 | clip |
| Is Steph Curry the Actual GOAT? (I30ZiaKO7yw) | 11,278,055 | 41s | NOTRYAN19 | 44.6k / 147 (created 2026-03-25) | clip/montage |
| #player #football #viralvideo ... (95O5XCHGPps) | 5,265,338 | 1:01 | DebtDrop | 14.2k / 32 (created 2026-06-19, BA) | youth football reposts |
| Lowkey the Pats might sign him #aaronrodgers (xZDqHiCj1Z8) | 1,707,582 | 13s | Odds Off | 12.7k / 156 | news-meme about Rodgers |
| Wemby Is 7'4"... But Another NBA Player Is EVEN TALLER! (_Ot-MlDqClc) | 2,364,542 | 58s | Daybreak Radio | 11.6k / 88 (created 2026-06-21) | fact/explainer style, closest to the requester's format |
| Worst call in MLB history.. (yzESi8fnE0U) | 811,010 | 38s | basernks | 11.6k / 111 (created 2026-03-23) | MLB clip |

Source: videos.list chart mostPopular cat 17 US; channels.list. Dates 2026-11-14..27.

## Repeatability (last 12-15 uploads, 2026-10-26..11-27)

| Channel | n | Median views | Over 100k | One-off? |
|---|---|---|---|---|
| StrongerT (15k subs) | 15 | 86,484 | 7 of 15 (36.9M, 5.6M, 1.05M, 620k, 423k, 236k, 156k) | No on the AI-footballer template; its own non-football posts (Blender tutorial) got 106-172 views |
| Daybreak Radio (11.6k) | 14 (Nov 24-27) | ~27.5k | 2 of 14 (577,717 and 102,100) | Mixed: celebrity/sports gossip template; sports-fact items hit; extremely high cadence (~7 per day) |
| DebtDrop (14.2k) | 13 | 103,305 | 7 of 13 (5.27M, 2.21M, 1.82M, 1.80M, 409k, 192k, 103k) | Repeatable but it is reposted youth-football footage |
| basernks (11.6k) | 12 | ~227k | 8 of 12 (max 811k) | Repeatable; MLB clips (reposted footage) |
| Odds Off (12.7k) | 12 | ~81k | 6 of 12 (1.71M, 622k, 619k, 155k, 107k, 101k) | Event-driven: peaks follow the Rodgers news (Nov 25-26) |

Inference: repeatability is real for clip and meme channels, but the repeatable mechanism is borrowed footage or real-player likeness, which the requester cannot replicate cleanly.

## Supply

- Very crowded at the top: chart shows many channels with 100k-8M subs posting daily (GD's Highlights 8.07M, deagzzzshorts 7.01M, Rim Reaper 295k, I Love Basketball 229k). Search totalResults (relative only, unreliable today): 1,376 and 6,450 for two sports queries versus 62,194 for a generic cars/EV query, so Shorts-labelled sports results looked thinner than cars in raw count. Inference: not meaningful as a crowding measure.
- Viral Shorts channels are new: StrongerT (Oct 2026), Why In Motion (Nov 2026), DebtDrop and Daybreak Radio (Jun 2026). New channels CAN break out, but the format is the copied template.
- Source: viralshooter study (Nov 22, 2026), 12 AI football-star channels, 5.52 billion views, 1,084 Shorts, 131 over 10M in 9 weeks; seven of 12 channels started in 2026; Egg Clash (47M-view Short) and Mr Muzu (19M) are gone from the platform for unknown reasons [viralshooter](https://viralshooter.com/blog/guides/ai-football-star-shorts).

## Audience and demand type

- Mostly event-driven and fixture-driven. Present drivers (Nov 2026): Aaron Rodgers benched by the Steelers, Thanksgiving NFL slate, NBA Cup, Steph Curry clips, Haaland/Mbappe/Yamal AI parody.
- Audience: US-first (chart is regionCode US); young skew is plausible but no sourced age data found (inference only). The 2026 World Cup aftermath is NOT visible in the Shorts chart in late Nov; football content is now AI-parody, not tournament news (inference from chart).
- Dec 2026 - Jan 2027 calendar (all sourced):
  - NBA: Cup quarterfinals Dec 4-5, semifinals Dec 8/9, final Dec 11 (Indianapolis); Christmas Day five games Dec 25 (Spurs-Knicks, Heat-Celtics, 76ers-Lakers, Thunder-Timberwolves, Nuggets-Warriors); Jan 5 10-day contracts; Jan 10 contracts guaranteed; Paris game Jan 14; Manchester game Jan 17; trade deadline Feb 11 [nba.com key dates](https://www.nba.com/news/key-dates).
  - NFL: Week 13 Thu Dec 3 (Chiefs at Rams); Dec 24 Texans at Eagles (Prime); Dec 25 Packers-Bears, Bills-Broncos (Netflix), Rams-Seahawks (FOX); Week 18 Jan 9-10; Wild Card Jan 16; Divisional Jan 23-24; Conference finals Jan 31; Super Bowl LXI Feb 14 [usagametime](https://usagametime.com/nfl-2026-season-schedule-key-dates/), [NBC](https://www.nbc.com/nbc-insider/the-full-2026-2027-nfl-schedule).
  - Premier League festive: rounds 17-20, 26 Dec to 7 Jan; e.g. Newcastle v Man City Dec 26, Man Utd v Nott'm Forest Dec 27, Crystal Palace v Arsenal Dec 27, Brighton v Man Utd Jan 2 [premierleague.com](https://www.premierleague.com/en/news/4713230/seven-boxing-day-matches-confirmed-as-festive-fixtures-are-released).
  - F1: Abu Dhabi GP Dec 3-6 (season finale) [abudhabigp.com](https://www.abudhabigp.com/en).
  - UFC: Fight Night Riyadh Dec 5 (Adesanya vs Magomedov) [UFC.com](https://www.ufc.com/events); a UFC 335 on Dec 12 (Oliveira vs Lopes) appears only in an older Independent listing, not re-verified.
  - Gap: transfer-window dates (January window) were not sourced.

## Faceless production

- Works without a face: AI voice + stat cards + licensed stills/text. But the measured winners use footage or AI player likeness. Daybreak Radio (closest analog: news-style title, 1-minute, ~7 per day) looks template/AI-assembled (inference from titles; method not verified).
- Time: a 30-45 second stat card Short is roughly 30-60 minutes manually (inference, no source); automation possible with the owner's pipeline.
- Footage: leagues are aggressive. The NBA's free clip site went dark in opening week of 2026-27; Timberwolves Clips received its first NBA copyright complaint in 7 years on Nov 9; Basketball Performances was suspended then restored; the NBA did not reply to press [Cap Space / Substack](https://sammcquillan.substack.com/p/the-nba-gave-away-highlights-for). Unsourced alternatives small channels use: freeze-frame thumbnails and stats overlays (a secondary source says so: [sportsepreneur](https://sportsepreneur.com/how-youtubers-are-monetizing-sports-content-without-owning-it)).
- Safe visuals: own stat graphics, Blender-animated generic players/stadium, text-on-screen, public-domain/CC images (Wikimedia, with attribution per licence). Team logos and player photos still carry trademark/right-of-publicity risk (inference).

## Monetization and policy

- Policy: YouTube's July 2026 clarification lists three non-monetizable categories: generic or repetitive (template-looking) content, "unsatisfying or off-putting" emotionally manipulative formulas, and AI personas posing as human experts on sensitive topics (health, legal, finance, politics) [Tubefilter](https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update), [TechCrunch](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos). Sports facts are not a YMYL category, but a template-driven daily Shorts feed fits "repetitive". Betting/odds content adds finance/advertiser limits (inference).
- Sports and cars RPM: no reliable sourced Shorts RPM. AIR Media-Tech's 274-channel study gives Shorts RPM range $0.02-$1.48 across 13 niches and says Shorts pay 3-14% of long-form RPM, with no sports-specific figure [AIR](https://air.io/en/air-data-findings/what-is-youtube-shorts-rpm-in-your-niche-in-2026). English-audience CPM $8-$20 for US/UK/AU versus $0.20-$1.50 for other regions is also from AIR's article.
- AI disclosure: viralshooter notes none of the 12 AI footballer channels label their videos as AI; whether YouTube requires a label for realistic altered likenesses was not verified here (gap).

## Risks

1. Content ID and DMCA from leagues (NBA now active); channel termination after 3 strikes (Justia thread on 4 UEFA/Premier League strikes is a layperson Q&A, low weight).
2. Real-player AI likeness: not sourced as policy, but two high-view channels vanished (reason unknown).
3. News Shorts expire in 24-48 hours, so output must be fast and daily.
4. Template look triggers "repetitive" demonetization.

## Gaps

- No measured stat-graphics faceless Short with large views (search.list failed).
- No sourced sports Shorts RPM.
- Transfer window dates and rumor-source reliability (Fabrizio Romano style) not covered.
- Reasons for Egg Clash/Mr Muzu removals unknown.

---

# B. CARS, EVs AND MOTORCYCLES (news, facts, comparisons, history)

## Verdict

- Demand verified, and cars is the stronger of the two for a faceless, footage-free creator. Evidence: The Space Man (213k subs; created 2024-07-31) gets a median ~384k views on its last 15 "5 Cars..." list videos (10 of 15 over 100k; peak 1,145,083); VehicleMint (3,590 subs) posts 8-second text/spec comparison Shorts with a median ~37.6k views and one at 897,480.
- Best sub-niche to test first: "5 cars that..." list/history Shorts (forgotten, banned, "nobody wanted then, everyone wants now") using manufacturer press images and licensed/CC images; second test: 8-15 second spec comparison cards for US-market models/EVs.
- Main risks: (1) the Space Man format is being copied (The Space Voyager, 4 subs, same title, 1 view) and the format is the "repetitive" policy risk; (2) press images carry editorial-only licences; (3) the strongest small-channel outlier (VehicleMint) is India-focused, so US RPM may not transfer.
- Confidence: MEDIUM. Strong evidence of list-format demand at one mid-size channel and spec-card repeatability at one small channel; most small history/facts channels measured got only ~1k views.

## Demand table (Autos chart plus search hits; Nov 2026)

| Short (id) | Views | Dur | Channel | Subs / videos | Note |
|---|---|---|---|---|---|
| Tough mess after accident? Satisfying result (205i9jKKHFs) | 30,294,303 | 15s | liziyin | 21.5k / 50 (created 2026-03-14, SG) | car-cleaning satisfying; not news |
| Toyota Built a Self-Driving Car for 5-Year-Olds (AwZcxBMtnf4) | 11,709,031 | 23s | AvoMind | 30.1k / 116 | car-news/fact style, closest to target |
| How a Gas Pump Becomes a 120-Pump Gas Station (1iiD9XyWb4k) | 10,937,830 | 1:01 | The CarMakers | 60.7k / 59 (created 2026-09-16) | explainer animation |
| When Top Gear Wanted To Make Tesla Appear Useless (4mi0SvdPpr4) | 2,232,586 | 1:39 | Financian | 1.8M / 937 | story/history |
| Ice Roads: Why a 70-Ton Truck Crawls... (KFyfpgizgIE) | 2,049,506 | 1:34 | OddFrame | 208k / 143 | explainer |
| 5 Cars Built by Motorcycle Companies That Shocked the Automotive World! (d9jVf-DemFw) | 1,145,083 | 2:52 | The Space Man | 213k / 192 | list; may not be vertical |
| 5 1960s Station Wagons Nobody Wanted Then... (dMCjIhAkMFc) | 965,334 | 2:46 | The Space Man | 213k | list |
| Top 3 Electric Cars in India (VvnNH3iKCE8) | 897,480 | 7s | VehicleMint | 3,590 / 500 | OUTLIER (under 10k subs, over 100k) |
| TVS X vs TVS Orbiter V2 vs TVS iQube (HwayYwntQIM) | 147,370 | 8s | VehicleMint | 3,590 | spec comparison |
| Same title as Space Man (QjFlCLrHtZc) | 1 | 2:37 | The Space Voyager | 4 / 25 | copycat flop |

Most other top Autos-chart Shorts (6-30M) are dashcam, biker-versus-cop and tow-truck footage (KingBikerTV, Havoc Cams, Glint, etc.), i.e. borrowed or UGC footage, not applicable to the requester.

## Repeatability

| Channel | n | Median views | Over 100k | Notes |
|---|---|---|---|---|
| VehicleMint (3.6k subs, India, created 2026-03) | 15 | 37,581 | 2 of 15 (897k, 147k); 13 of 15 over 8k, only 1,292 min | Template (8-second spec/price comparisons) repeats; India-market models |
| The Space Man (213k) | 15 | ~384k | 10 of 15 | Lists; not small |
| Torque Daily (499 subs, 289 videos) | 15 | 614 | 0 (max 1,710) | History facts, 1 per day; flat |
| deow (47 subs) | 15 | ~1.5k | 0 (max 11,175 GTA 6 cars vs real life, 17s) | Mixed formats |
| CAR GAY (121 subs) | 15 | ~1.7k | 0 | Records/trivia |
| Engine Rhythm (53 subs) | 14 | ~0.9k | 0 | 2-minute car histories; also 14-minute versions at 36-199 views |

Inference: car history/fact channels at under 500 subs do NOT break out with plain history Shorts. The two repeatable patterns are (a) number-list titles with a nostalgia/"nobody wanted" hook at a channel that already has authority, and (b) very short comparison cards tied to a market with high search interest (India).

## Supply

- Crowded in general (62,194 results for a generic cars/EV Shorts query, relative only). Big car Shorts channels dominate the chart with footage.
- Copy-cat risk is visible: The Space Voyager (4 subs) duplicated a 1.1M-view title and got 1 view.
- Source: channels.list data above.

## Audience and demand type

- Mix of evergreen (history, "forgotten cars", comparisons) and event-driven (launches, price cuts, recalls, auto shows). Event hooks live now: LA Auto Show Nov 20-29, 2026; Kia, Lucid and VW EV price cuts of $10,000+ for Black Friday (Electrek, Nov 20); CES January 2027 with automakers; hybrid-over-EV buyer shift [LA Auto Show](https://laautoshow.com/press_releases/everything-you-need-to-know-about-the-2026-los-angeles-auto-show/), [Electrek](https://electrek.co/2026/11/20/kia-lucid-vw-slash-ev-prices-by-10000-black-friday/), [Forbes](https://www.forbes.com/sites/gregmigliore/2026/11/02/carmakers-mobility-firms-return-as-ces-gears-up-with-auto-sector).
- Audience demographics: no sourced data (gap). VehicleMint's numbers suggest India is a large Shorts audience for spec comparisons (title-based inference).
- GTA 6 cars versus real life got 11,175 views on a 47-subscriber channel (deow, Ra7UdQl1La8): small tie-in signal, not an outlier.

## Faceless production

- Fits well: AI voice + still images + text/spec cards + Blender turntables. A 45-90 second list Short needs 5 images and a script. Spec-card Shorts (8 seconds) are near-zero edit work (inference).
- Visuals: manufacturers offer press-kit images. Terms: Tesla's gallery says images are for media use in connection with a story or article and require the notice "Courtesy of Tesla, Inc." [tesla.com](https://www.tesla.com/tesla-gallery); Toyota's global download agreement limits Content to editorial or personal non-commercial use and bars advertising/marketing [global.toyota](https://global.toyota/en/downloadable-assets); Ford publishes press-kit repositories [fordpresskits.com](https://www.fordpresskits.com/). A monetized YouTube channel could be argued as commercial; whether it is "editorial" is unresolved (gap, needs legal reading). Safer: Wikimedia Commons CC images with attribution, own Blender models.
- No music or footage licence needed if no licensed clips are used; background music must still be royalty-free.

## Monetization and policy

- Cars/auto "RPM $6-$12" appears on FlowShorts but the page discloses no method or source and does not separate Shorts from long-form [FlowShorts](https://flowshorts.app/youtube-money/cars). Treat as unsourced. AIR's Shorts RPM range $0.02-$1.48 overall (no cars figure) is the only measured Shorts number found.
- Advertiser-friendly overall (no sensitive-events rule in normal use). Watch recalls/crash stories (graphic content), and AI-voiced "expert" claims about safety are not covered by the AI persona rule unless presented as a human expert (inference).
- Same July 2026 inauthentic content clarification applies: a channel posting daily identical-format lists risks "generic or repetitive".

## Risks

1. Copying a top format when you are a 2-subscriber channel (Space Voyager precedent).
2. Press-image licence limits; editor-only licences; logos/trademarks.
3. Factual errors in car history/specs (viewer comments and corrections).
4. India-first demand does not guarantee US RPM.

## Gaps

- No measured US-market small-channel outlier for EV/car news.
- Space Man shorts' vertical format unconfirmed; its production method is not documented.
- No sourced Shorts RPM for automotive.
- Whether press images may be used on a monetized channel was not resolved.

---

# Cross-niche answer

- Which has more repeatable small-channel results? Sports (clip/meme/AI-parody channels under 20k subs: 5 of 5 checked had 6-8 of 12-15 uploads over 100k, except Daybreak Radio) shows the most repeatability, but it depends on borrowed footage or real-player likeness. Cars shows repeatability only at VehicleMint (8-second comparison cards, median 37.6k) and The Space Man (large). For a footage-free faceless creator, cars list/spec-card formats have the more reproducible mechanism; sports demand is larger but its mechanism is blocked by rights and policy.
- Suggested first test pair (inference): (1) cars: "5 cars nobody wanted then" style list at 45-60s with CC images, (2) sports: calendar-timed stat-card Shorts for NBA Cup (Dec 4-11) and NFL Christmas games (Dec 24-25), then compare views after 2 weeks.

## Key sources

- YouTube Data API results (2026-11-27): videos/channels/playlistItems as cited by id above.
- [viralshooter AI football study](https://viralshooter.com/blog/guides/ai-football-star-shorts); [NBA clips going dark](https://sammcquillan.substack.com/p/the-nba-gave-away-highlights-for); [NBA key dates](https://www.nba.com/news/key-dates); [Premier League festive fixtures](https://www.premierleague.com/en/news/4713230/seven-boxing-day-matches-confirmed-as-festive-fixtures-are-released); [NFL key dates](https://usagametime.com/nfl-2026-season-schedule-key-dates/); [Tubefilter on YPP](https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update); [AIR Shorts RPM](https://air.io/en/air-data-findings/what-is-youtube-shorts-rpm-in-your-niche-in-2026).
