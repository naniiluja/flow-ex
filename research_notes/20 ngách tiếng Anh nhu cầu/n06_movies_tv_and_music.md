# Niches A and B: non-anime movies/TV Shorts and music Shorts (English, US-first)

Measurement window 2026-10-28 to 2026-11-27 (today 2026-11-27). All numbers from the YouTube Data API were read on 2026-11-27 (videos.list statistics are cumulative, so young videos are still growing). Quota used: 4 search.list calls (400 units) plus ~12 cheap list calls.

**Method limits that apply to every number below (measured):**
- `relevanceLanguage=en` + `regionCode=US` did NOT keep results English. The four searches returned many Tamil, Hindi, Malayalam and Korean-run channels (PlotLine, Hollyzone, Aditya Productions, MOVIE SHINE, Juwonhei...). Only 4 search calls were allowed, so the English-US slice is thin. Treat the tables as "what YouTube surfaces for these queries", not a census.
- `search.list` `totalResults` came back 1,000,000 (the API cap) for "movie ending explained", 138,603 for "movie easter eggs theory trivia" (but only 9 items returned), 643,826 for "song meaning explained lyrics"; the 4th query (artist story music news facts) returned 1 item (totalResults 358,669). Relative indicator only; not a real count.
- `licensedContent` (videos.list contentDetails) is a proxy only. Inference: it is true when a YouTube content partner has claimed the video, but it does not say whether the claim blocks, monetizes for the owner, or only tracks. It was `true` on 100% of SuperMegaOwl, CartRap, LackReal and BehindTheReel clips, yet `false` on 3 popculture Verity clip Shorts (2.4M, 401k, 348k views) and on all 15 Juwonhei K-pop edits. I did not re-fetch the API reference definition this session, so the exact definition is unverified here.

---

# NICHE A: Non-anime movies and TV (explained endings, theories, easter eggs, recaps)

## Verdict
**Takeaway:** Demand is large and proven in this window, but the biggest hits are (a) tied to a specific release event, (b) built on actual footage, and (c) mostly from established channels or non-English channels. A faceless channel with no footage can plausibly compete only on a narrow "text/stills/voice-over on a hot release" format.
- Best sub-niche to test first (Inference): "Avengers: Doomsday" and "Dune: Part Three" theory/explainer Shorts for 2026-12-18, plus streaming-series "what the finale means" Shorts, using poster art, trailer-frame stills (risky, see below), text cards and TTS. The two openings land in the 4-week window and trailer demand is at record level.
- Format to avoid: ending-explained Shorts of a film that already has footage-dependent hits (clip recaps), because that is the format with licensedContent=true and Content ID exposure.
- Main risk: Content ID/studio claims plus YouTube's "reused/inauthentic content" rules for a faceless stills-and-TTS channel; and the Feb 2027 Shorts-pay threshold (10M views per 90 days, see below).
- Confidence: **medium** for "demand exists" (many measured 1M+ Shorts); **low** for "a 2-subscriber faceless channel can capture it without clips" (no measured example of exactly that in my sample).

## Demand table (top Shorts in window; views as of 2026-11-27)
| Title | Views | Dur | Channel | Subs / videos / created | Notes |
|---|---|---|---|---|---|
| Ramayana Post Credit Scene Details You Missed (qGaDFfNiSWk) | 5,088,508 | 33s | Ns explain | 509k / 601 / 2022 | Indian film, released 2026-11-05; licensed=true |
| Ultron Changes For The Better, VisionQuest S1E8 FINALE (6QV-xwcNHsI) | 4,772,604 | 48s | SuperMegaOwl | 37.5k / 402 / 2019 | Marvel Disney+ finale, clip recap; licensed=true |
| ALL GTA 6 Ending Explained + Post Credit Scene (indyZGrLKNM) | 4,381,226 | 74s | Arcade Aditya | 7.47k / 100 / 2016 | Game, adjacent proof of "ending explained"; licensed=false; OUTLIER |
| Ultron Spares Humanity, VisionQuest FINALE (A1Aki5WWiRA) | 2,901,965 | 74s | SuperMegaOwl | as above | licensed=true |
| "Jeremy no longer worshiped me" #Verity2026 (C1bOD0Tbvrw) | 2,411,010 | 61s | popculture | 70.8k / 1,284 / 2014 (GB) | Movie-clip Short; licensed=false; sibling Shorts 400,785 and 348,077 |
| Explaining famous cartoon endings: Masha and the Bear (_DYN4DmGyWQ) | 1,658,360 | 96s | crazyflamesxd | 68k / 1,057 / 2022 | Cartoon, clip-based; licensed=true; sibling Simpsons 231,228 |
| GTA 6 All 5 Endings Explained (T8VNrypH48o) | 1,662,787 | 3m17s | TheGamingRevolution | subs not fetched | Game; licensed=true |
| Why the Odyssey's Ending is Much DARKER (tqJ42e-gjj8) | 495,441 | 25s | BehindTheReel | 158k / 1,070 / 2012 (US) | Nolan film; licensed=true |
| COD MW4 Ending Explained (xYJHBsDX5t0) | 484,235 | 54s | PREDATOR | 3.23k / 70 / 2022 | Game; OUTLIER |
| GTA 6 Ending: What Really Happens? (ykcWob2-bD0) | 364,157 | 74s | IF Unlocked | 112 / 42 / created 2026-11-13 | Game; OUTLIER (channel 2 weeks old) |
| Ramayana Part 1 Ending Explained (sVzr4SFltqw) | 191,887 | 3m08s | MOVIE SHINE | 4.05k / 126 / 2025 | Indian film; OUTLIER |
| Celestials/Omnipotence City (CVHwIgn2bfU) | 71,381 | 97s | Hollyzone | 168 / 8 / created 2026-10-01 | Tamil-language Marvel; shows small-channel Marvel demand exists |
| Spider-Man Confirmed In Avengers Doomsday?! (h7N96ToBVEE) | 2,420 | 68s | The Aarish Theory | not fetched | Posted today; only Doomsday-specific Short surfaced |

Outlier flag (channel under 10k subs and a Short over 100k): Arcade Aditya (GTA 6), PREDATOR (COD), IF Unlocked (GTA 6), MOVIE SHINE (Ramayana). None is an English-language US live-action movie/TV channel; two of the four are Indian-run channels on an Indian film; three of the four are about video games, not film/TV.

## Repeatability
Last 12-20 uploads, from uploads playlists (UU + channelId minus "UC"):
- **SuperMegaOwl** (37.5k subs; not under 10k, but the clearest English clip-recap engine): last 15 uploads median ~61k views, 5 of 15 over 100k (1,775,225 on a 17s Mentalist clip; 228,205; 198,641; 189,821; 110,041). Last 15 is mixed with 2-day-old videos still accumulating (1.8k to 6k). All 15 licensed=true. Repeatable: yes, but the format is real episode clips with a caption, i.e. exactly the footage-dependent format. Source: playlist UURjUsUiCFCearhKFZNtwVbg.
- **BehindTheReel** (158k subs): last 12 Shorts median ~253k, 7 of 12 over 100k; 20-34s Shorts about Nolan's Odyssey (Odyssey Shorts 4 months after the film's summer release still reach 200k to 859k, e.g. ZB-1T4za2ys 858,585). All licensed=true. Release date of The Odyssey was not verified in this session.
- **MOVIE SHINE** (4.05k subs): last 20 uploads median ~1.6k views, max other than the hit is 4.6k; one 192k video. One-off. Hit is a 3-minute Ramayana ending explainer riding the Nov 5 release spike.
- **IF Unlocked** (112 subs, GTA 6): last 15 median ~313 views, none over 100k in those 15; the 364k hit (Nov 19) sits outside that window and copycat Shorts on the same topic made 1k to 4k. One-off. Source: playlist UU6iDiOjjmQjwb96pNNRcyPQ.
- **Arcade Aditya / PREDATOR**: hit videos are single large outliers on channels of 100 and 70 videos; I did not pull their playlists (not film/TV).
- **popculture** (70.8k subs): three of three Verity clip Shorts 348k to 2.4M, but channel is not small and the video count (1,284) suggests a long history.

## Supply
- Measured (relative only): query totalResults 1,000,000 (cap) for "movie ending explained" vs 138,603 for "easter eggs theory trivia". Inference: ending-explained is saturated (most results were mass-produced channels: PlotLine 109k subs created 2026-06-12 posting multiple Tamil voice-over recaps per day with 1M to 2.5M views each; CineLine; KEEZ WORLD; Ns explain 509k).
- PlotLine, a 5-month-old channel at 109k subs / 159 videos / 76.7M views, shows that daily AI/voice-over movie-recap Shorts is a crowded, high-volume game, run from India.
- Inference: for English-US, supply of 100k+ channels posting daily is high (SuperMegaOwl, BehindTheReel, popculture, crazyflamesxd).

## Audience and demand type
- Event-driven with a long tail on lore-heavy tentpoles. Evidence: VisionQuest finale Shorts posted 2026-11-11 hit 4.77M and 2.90M; Ramayana Short on 2026-11-11 (six days after release) 5.09M; GTA 6 ending Shorts clustered 2026-11-19 to 11-21 within 2 days of the game's launch. SuperMegaOwl's Dexter Resurrection S2E4 Shorts (Nov 20-21) reached 110k to 199k within 7 days. Inference: peak demand per title is days 0 to 10 after release/finale, then falls; BehindTheReel suggests deep-lore films keep a tail for months (Inference, one channel).
- Audience age/country: not directly measured. The measured top-view set has heavy South-Asian origin. Inference: US-first English comedic/fandom audience skews 16 to 34 (no source).
- Release calendar (verified dates):
  - Dec 18: Avengers: Doomsday and Dune: Part Three, both wide ([Disney](https://movies.disney.com/avengers-doomsday), [dunemovie.com](https://www.dunemovie.com/), [FilmBook December list](https://film-book.com/release-calendar/year-2026/december/)). Dune Part Three UAE date Dec 17 ([tbreak](https://tbreak.com/dune-part-three-final-trailer)).
  - Doomsday final trailer 563M views, best ever for Disney, second most-viewed trailer of all time; US presales over $100M ([Deadline](https://deadline.com/2026/11/avengers-doomsday-final-trailer-viewership-record-1237232943/), [Deadline presales](https://deadline.com/2026/11/avengers-doomsday-box-office-presales-1237233410/)). Opening forecasts conflict: Deadline headline "$270M+ opening, Dune 3 $75M+" ([Deadline](https://deadline.com/2026/11/avengers-doomsday-dune-3-box-office-opening-projection-1237233326/), page body not retrievable, headline only) vs 9to5marvel "$375M-$424M" ([9to5marvel](https://www.9to5marvel.com/avengers-doomsday-box-office/)).
  - Other FilmBook December wide releases: Dec 4 Violent Night 2; Dec 11 Zero A.D.: The Birth of Christ; Dec 23 The Angry Birds Movie 3; Dec 25 Jumanji: Open World, Werwulf, Mr. Irrelevant ([FilmBook](https://film-book.com/release-calendar/year-2026/december/)); FilmBook noted no date changes.
  - Just released: The Hunger Games: Sunrise on the Reaping opened Nov 20 with about $120M for the four-day period ([NYT](https://www.nytimes.com/2026/11/22/business/media/hunger-games-box-office.html), [Deadline](https://deadline.com/2026/11/box-office-hunger-games-sunrise-on-the-reaping-1237229925/)). Ramayana (Indian) opened Nov 5, over Rs 990 crore by day 22 ([Hindustan Times](https://www.hindustantimes.com/entertainment/bollywood/ramayana-box-office-collection-day-22-ranbir-kapoor-and-yash-film-stays-steady-manages-to-cross-990-crore-101795710324932-amp.html)).
  - Streaming Dec (single secondary source, [miscelana](https://miscelana.com/2026/11/24/streaming-in-december-2026-the-biggest-premieres-of-the-month), medium reliability, verify before betting): Dec 3 Pride and Prejudice (Netflix); Dec 8 Only Murders in the Building S6; Dec 23 The Further Mis-Adventures of Cliff Booth; Dec 24 Emily in Paris final season; Dec 25 Harry Potter and the Philosopher's Stone series (HBO Max). Deadline lists Nov 25 Blade Runner 2099 (Prime Video) and Nov 26 The Hunting Wives S2 (Netflix) ([Deadline](https://deadline.com/feature/2026-tv-premiere-dates-1236391902/), search snippet only).

## Faceless production
- Formats that work without a face (measured): clip + caption recaps (SuperMegaOwl, 17 to 74s), 20-30s voice-over over footage (BehindTheReel), clip + text overlay (popculture). All need footage.
- Formats that avoid clips (Inference, none measured as a hit): poster art and press stills with TTS and text cards; theory text-on-screen; "release date / runtime / cast list / trailer details" explainers; Blender 3D recreations of lore objects (Dune ornithopter etc.) are possible but slow. No measured example of a 1M+ English film/TV Short made without footage in my sample.
- Time per Short (Inference): 30 to 60 minutes with TTS, still images, text edit; recap with licensed clips similar but with higher claim risk.
- No budget for licensed footage. Official trailers are not licensed for reuse by default (no source fetched; Inference).

## Monetization and policy
- Shorts revenue: pooled, creators get 45% of their allocated share; Shorts with claimed third-party content are not credited in the pool; music use reduces the pool but not the creator's share ([YouTube Help](https://support.google.com/youtube/answer/12504220?hl=en)). Copyright claims can stop monetization "even if you only use a few seconds" ([YouTube Help: fair use](https://support.google.com/youtube/answer/9783148?hl=en)).
- Fair use is case by case; Content ID cannot judge it; credit or "no infringement intended" does not protect ([YouTube Help: fair use](https://support.google.com/youtube/answer/9783148?hl=en)).
- Inauthentic content rule (renamed from "repetitious" in July 2025) targets mass-produced/repetitive content; reused-content rules are separate ([YouTube Community](https://support.google.com/youtube/blog/356734251?hl=en)). A TTS-over-stills recap channel posting near-template Shorts is the profile the rule describes (Inference).
- Feb 1, 2027: every channel needs 10M qualifying Shorts views in 90 days to earn Shorts revenue; new-channel YPP entry 1,000 subs plus 20M Shorts views in 90 days or 8,000 watch hours ([YouTube Help](https://support.google.com/youtube/answer/12843009?hl=en), [Shorts monetization](https://support.google.com/youtube/answer/12504220?hl=en), and the earlier report `/Users/naniiluja/Developer/projects/flow-ex/reports/Content tiếng Anh nhu cầu sẵn.md`). Not re-verified on the page itself this session beyond the fetch summary.
- RPM evidence: Shorts RPM mostly about $0.07 to $0.20 per 1,000 views; US about $0.33 (AIR Media-Tech Shorts study of 274 channels, via [Mubert](https://mubert.com/blog/how-much-does-youtube-pay-per-1000-views-shorts), secondary). No film/TV figure found.
- Advertiser-friendliness: spoilers and fandom content are generally brand-safe; violent clips (Dexter, Violent Night 2) may get limited ads (Inference, unsourced).

## Risks
1. Studio claims on any clip; 100% of the clip-recap channels carry licensedContent=true.
2. Peak decays within ~10 days of release, so you must publish in the first 24 to 72 hours; a 2-subscriber channel gets no seed audience advantage.
3. Hit data survivorship: three of four small-channel outliers are game channels and two are Indian-film spikes.
4. Doomsday spoilers/leaks and unverified "theory" Shorts can get strikes for misleading metadata (Inference).
5. 10M-view threshold from Feb 2027 makes ad revenue unlikely in the near term.

## Gaps
- No measured English-US small-channel film/TV Short with footage-free format; no direct measurement of studio claim rates (licensedContent is a proxy only).
- No time-series decay curve per title (only single snapshots); decay is inferred from post dates.
- Audience demographics not found in any source.
- Deadline body pages sit behind a paywall redirect (402), so Doomsday/Dune forecasts are from headlines only; forecasts conflict.
- Dec streaming list is single-source and unverified against Netflix/HBO/Disney primary pages.
- Could not run more than 4 search.list calls, so Doomsday/Dune/Hunger Games-specific Short rankings are not measured (only one 2.4k-view Doomsday Short surfaced).

---

# NICHE B: Music (song meaning and lyrics breakdowns, artist stories, chart news)

## Verdict
**Takeaway:** Music Shorts demand is real (1M+ hits exist) but the hits in my sample are either comment-bait snippet formats on mid-size channels (CartRap, LackReal), K-pop fan edits, or Hindi/Indian-language lyric translations. Using the audio is the core problem: every route to a hit uses the song, and Content ID plus publisher claims make a no-budget faceless channel's monetization fragile.
- Best sub-niche to test first (Inference): chart news and "story behind the song" Shorts with TTS over text, album-art stills and no song audio (or a 5 to 10 second snippet with the expected claim), anchored on measurable news hooks: Ella Langley's "Choosin' Texas" at #1 on the Hot 100 for a record-extending 29th week (week of Nov 23), holiday songs re-entering the top 10, Billboard top five including Tame Impala and JENNIE "Dracula", Tate McRae "Housewife", Olivia Rodrigo "Stupid Song" ([Billboard](https://www.billboard.com/lists/ella-langley-choosin-texas-hot-100-number-one-29th-week), [Billboard Canada chart page](https://ca.billboard.com/charts/hot-100), [Yahoo/Billboard](https://www.yahoo.com/entertainment/music/articles/ella-langley-choosin-texas-leads-175728348.html)).
- Main risk: Content ID and music-publisher claims; and RPM is lowest where Content ID bites (Music Shorts RPM 41% to 60% of long-form Music RPM).
- Confidence: **low to medium**. Demand is proven; repeatable small-channel success without audio is not demonstrated in my data.

## Demand table (top music-meaning/lyrics/artist Shorts in window)
| Title | Views | Dur | Channel | Subs / videos / created | Notes |
|---|---|---|---|---|---|
| "You Won't Know The Meaning Of These Lyrics Unless You Check The Comments" (kKwVwF2LHWg) | 2,337,430 | 16s | CartRap | 138k / 195 / 2025-11-12 (PL) | Comment-bait + song snippet; licensed=true |
| "The Real Meaning of the Lion King Song is just TOO funny" (_eiu780hO0E) | 1,749,574 | 24s | LackReal | 141k / 931 / 2023 (OM) | Disney song snippet; licensed=true |
| Chan explains lyric, Stray Kids "Suiatsu" (ZnDfguKTIVE, cTb72nZ99os) | 16,265 and 16,973 | 37-38s | small fan channels | not fetched | Fan clips of artists explaining songs |
| ADELA explains lyric "i like my boys a little feminine" (CdXQ1y1dNCo) | 378,717 | 40s | adelasdiary | 41.6k / 471 / 2026-05-17 | Interview clip, licensed=false |
| Illit's "You're Under Arrest" lyrics meaning (6NIJhnEZDc8) | 349,549 | 27s | Juwonhei | 7,980 / 159 / 2025-04-21 (CA) | OUTLIER (K-pop); licensed=false |
| The Hidden Meaning of Sita's Aspiration Song (puGB45ojlXU) | 159,052 | 73s | The Aditya Productions | 8,070 / 85 / 2024 (IN) | OUTLIER, Ramayana film song; licensed=false |
| ELA PEIDA FUNK: This Song Means WHAT? (4DhsIAV-uRc) | 143,525 | 13s | Korean dance channel | 1.33M / 1,649 / 2022 | Big channel |
| comehelpglo "onsra" Lyrics & Meaning, Genius Verified (xJ6IRuipyro) | 63,577 | 2m52 | Genius | 12.4M / 4,081 / 2011 (US) | Official lyrics channel, licensed=true |
| Central Cee Had To Explain Doja Lyrics (wK9AzObiIxY) | 36,073 | 39s | Trap vault | 127k / 206 / 2025 | licensed=true |
| Rito Riba story: song made in 2 hours (yUCDaPR2JXY) | 1,823 | 28s | Gossip Junction | not fetched | Hindi artist-story Short; query 4 returned only this item |
Non-lyric K-pop hits from Juwonhei: "Kpop idols risking it for an MV scene" 1,871,099 (28s, 7iuSvJxkE6Y) and a 9s KATSEYE edit 817,004 (dEPG17U9W2E).
Search results in this niche are dominated by Hindi lyric-translation Shorts (Alfaaz, Dilruba Dilnasheen, Pokito, Barsaat), so US-English demand is only partly captured.

## Repeatability
- **Juwonhei** (7,980 subs): last 14 uploads median ~45k views; 3 of 14 over 100k (1,871,099; 817,004; 209,966), plus the lyrics-meaning Short at 349k = 4 of 15. Hits are 6 to 28 second K-pop edits/trends rather than lyric breakdowns, uploaded daily. Moderately repeatable (about 1 in 4 over 100k), format is fan edits using clips/audio but flagged licensed=false on all 15. Source: playlist UU9EL8xVwrcRNMac6dhEWhNA.
- **The Aditya Productions** (8,070 subs): last 15 median ~84k, 6 of 15 over 100k (2,782,575; 1,397,763; 810,963; 559,126; 171,661; 159,052); all licensed=false, Hindi titles around a single Ramayana film event. Event-driven (Ramayana release Nov 5), not English. Source: playlist UUb_TMOOeyNTkAxqTB1Br4uQ.
- **CartRap** (138k): last 12 median ~19k, 0 of 12 over 100k; the 2.34M video is a one-off among the last 15 uploads pulled. All licensed=true. Source: playlist UUiL4yA3g6y2kQh3wfMTAbAA.
- **LackReal** (141k): last 10 median ~16k, 0 of 10 over 100k (max 81k, MJ roast Short). Whole channel recent AI/meme MJ Shorts. licensed=true.
- Inference: music hits at the CartRap/LackReal scale are one-offs; Juwonhei is the only measured small-channel stream with repeated 100k+ results, and it is K-pop news/edits, not lyric explanations.

## Supply
- Measured (relative): "song meaning explained lyrics" totalResults 643,826 (vs 1,000,000 cap for movie endings), "artist story music news facts" 358,669. Inference: crowded but less than film/TV recaps; many entries are lyric-video uploaders (Moonlit lyrics, lyrics_with_Ap, THE LYRICIST) and Genius itself.
- Inference: 100k+ channel density is high for K-pop, Hindi translation and US rap news (Trap vault 127k, CartRap 138k, LackReal 141k).

## Audience and demand type
- Evergreen core (song meaning of old catalogue, e.g. Lion King) plus event-driven spikes (new album, chart milestone, award show: Billboard cited the 60th Annual CMA Awards boosting Ella Langley that week). K-pop is fan-driven with a daily news cadence.
- Country/age: not measured in sources. Hindi lyric demand is clearly South-Asian; K-pop English-language audience skews young fans (Inference, unsourced).
- Hot 100 context, 2026-11-23: #1 Ella Langley "Choosin' Texas" (29th week), #2 Stella Lefty "Boston", #3 Tame Impala and JENNIE "Dracula", #4 Tate McRae "Housewife", #5 Olivia Rodrigo "Stupid Song" ([Billboard Canada chart page](https://ca.billboard.com/charts/hot-100)).

## Faceless production
- Works without a face (measured): snippet + on-screen comment-bait text (CartRap 15-17s), fan-edit montages (Juwonhei 6 to 28s), clipped interview with caption (adelasdiary), AI-image roast memes (LackReal).
- Avoids audio (Inference): chart-news cards (Hot 100 week), "how this song was written" voice-over over album art and text, lyric meaning as paraphrase without quoting lines. Time per Short: 20 to 40 minutes with TTS.
- Own screen recordings: possible for streaming-chart or Billboard page walkthroughs (Inference).

## Monetization and policy
- How labels and publishers treat audio: Content ID compares every upload including Shorts, and a match can block, track or monetize; YouTube says a claim can follow "even if you only use a few seconds" and cites "short uses of popular songs" ([YouTube Help: fair use](https://support.google.com/youtube/answer/9783148?hl=en)). Fair use for commentary is case-by-case and YouTube's own advice to avoid claims is to use the Audio Library or remove copyrighted music. Whether a 5 to 10 second snippet is safe: no source supports "safe"; the page implies no (measured via the page text).
- In Shorts, other third-party content is "not currently credited in the pool calculation, even when a Content ID monetize policy applies" (so a monetize-claim does not pay the creator) ([YouTube Help](https://support.google.com/youtube/answer/12504220?hl=en)). Shorts over one minute with claims were blocked; a Sept 24, 2026 change reportedly stops auto-blocking claimed Shorts over a minute, but English docs conflict, and monetization effect not stated ([DeadMod](https://deadmod.com/news/youtube-shorts-music-length-content-id), secondary).
- Publisher side (lyrics): NMPA historically sues unlicensed lyric sites and sends takedowns to platforms ([NMPA](https://www.nmpa.org/nmpa-files-suits-against-two-unlicensed-lyric-sites), 2014; [Billboard, NMPA vs Spotify lyrics C&D](https://www.billboard.com/business/streaming/nmpa-spotify-cease-desist-letter-unlicensed-lyrics-video-1235682873/)). No source found describing how publishers treat lyric quotations in commentary Shorts on YouTube; that is a gap.
- RPM: Music Shorts RPM was 41% to 60% of long-form Music RPM, attributed by AIR to Content ID; small Music channels listed up to $1.48 per 1,000 views; long-form Music median $2.28 ([AIR via Mubert](https://mubert.com/blog/how-much-does-youtube-pay-per-1000-views-shorts), secondary; it is unclear whether $1.48 is an average or a top value). General Shorts RPM about $0.07 to $0.20 (same source).
- Policy: inauthentic/reused content applies to TTS-over-lyric-video templates; Feb 2027 10M-view requirement applies equally ([YouTube Help](https://support.google.com/youtube/answer/12843009?hl=en)).
- Advertiser-friendliness: explicit lyrics (rap, "sus lyrics") likely limited ads (Inference, unsourced).

## Risks
1. Copyright: audio and lyrics, the most aggressive rights holders (labels/publishers) of any entertainment niche.
2. What small channels actually do: Juwonhei and Aditya Productions had licensed=false on every Short (no audio claim registered, or edits without partner-claimed audio), yet this proves nothing about future claims (Inference).
3. Lyrics-meaning hits found are mostly non-US/non-English or K-pop; US-English signal is thin.
4. Single-channel evidence (Juwonhei) for repeatability.
5. Same Feb 2027 pay threshold.

## Gaps
- No measured US-English small-channel (<10k subs) lyric-meaning outlier; only Juwonhei (CA, K-pop) and Hindi/Indian channels.
- No source on safe snippet length; no source on publisher treatment of commentary Shorts.
- Artist-story and chart-news Shorts were not measured (query 4 returned 1 item); chart-news demand is inferred from Billboard coverage only.
- Ella Langley "Choosin' Texas" context verified via Billboard pages; the Hot 100 #2 to #5 entries come from a Billboard Canada page snippet, week unconfirmed beyond the date shown.
- Music RPM figures are secondary (Mubert quoting AIR); the primary AIR pages were not fetched.
