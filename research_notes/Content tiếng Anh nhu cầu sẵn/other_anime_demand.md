# Non-JoJo anime and fandom topics with existing English YouTube Shorts demand (as of 2026-11-27)

Method note for the report writer. WebSearch was unavailable (403 account error) for this whole session, so web coverage is limited to WebFetch of Wikipedia and Anime News Network pages. The main evidence is a direct pull from the YouTube Data API (`search.list`, `videos.list`, `channels.list`) run on 2026-11-27 with `regionCode=US`, `relevanceLanguage=en`, `videoDuration=short`, `publishedAfter=2026-10-27`. Caveats on that data:
- `search.list` with `order=viewCount` returned lists that were NOT strictly sorted by views, so each list is a convenience sample of top-relevance results per keyword, biased toward successes (survivorship). It is not a census.
- `videoDuration=short` means under 4 minutes, so a few "Shorts" below are 1-3 minutes long (flagged where relevant).
- View counts and subscriber counts were read live on 2026-11-27. YouTube rounds subscriber counts above ~1,000 to 3 significant figures.
- Video URL pattern: https://www.youtube.com/watch?v=ID. Channel URL pattern: https://www.youtube.com/channel/ID.

## 1. Ranked shortlist of non-JoJo topics (demand, supply, formats, risk)

### Takeaway
Observed demand is huge for every candidate: samples of recent English Shorts show 0.3M to 11.5M views per video on all six franchises checked. The best fit for a new, faceless, commentary-led channel is, in order: (1) Hunter x Hunter (evergreen, no new episodes needed, small channels hit 0.9M to 1.7M), (2) Cyberpunk: Edgerunners 2 (a batch drop on Oct 20, so demand is decaying, but tiny channels with 0.7k to 5k subs hit 1M to 3.9M and supply is low), (3) Firefly Wedding (weekly, supply is by far the thinnest, but the sampled small-channel winners were 10k+ subs and it is likely nearly over), (4) Black Clover S2 (weekly, large fact-Short channel proves the lore/commentary format, but supply is crowded), (5) Dragon Ball (Super: Beerus remake plus huge evergreen DBZ clip demand, extremely crowded), (6) One Piece (huge but dominated by 100k to 10M-sub channels; evergreen and "what if" formats win), with Bleach and Jujutsu Kaisen as weak candidates because there are currently no new episodes.

### Cited Findings
Per-franchise samples (views as of 2026-11-27; subs of the posting channel):

**Hunter x Hunter (no new anime; evergreen clips of the 2011 series)**
- 13-video sample ranged 571k to 2.41M views. Top: ANIVARO "Alluka Throws Killua Into the Air | Hunter x Hunter #shorts" 2,414,924 views, posted 2026-11-05, 34 s — [video](https://www.youtube.com/watch?v=XmyngOHgNLE)
- ANIVARO channel: created 2026-02-27, 267 videos, 94,400 subs, 626.6M total views. Its HxH Shorts follow one template, "<Character> <does X> | Hunter x Hunter #shorts", with 8 uploads inside a 13-item sample between Nov 4 and Nov 17 — [channel](https://www.youtube.com/channel/UCwuo-emAYgBed0UhXJ1v91Q)
- Small-channel hit: WayOfAnime (2,980 subs, 66 videos, created 2025-02-24) "The only good ending in the Chimera Ant arc" 1,726,523 views, 1:51 long, posted 2026-11-08 — [video](https://www.youtube.com/watch?v=yZh4hRHdg0A); same channel "How NOT to fight a Zoldyck" 882,052 views, posted 2026-11-18 — [video](https://www.youtube.com/watch?v=oSgHQuXMnIM); [channel](https://www.youtube.com/channel/UC5i9R8BOfrYjo9wEp_du9zQ)
- Lock Editz (12,900 subs) "The Moment Gon FINALLY Defeats the BOMBER!" 1,573,192 views — [video](https://www.youtube.com/watch?v=3sfb03CfHpo)
- No new Hunter x Hunter anime announcement was found on the Wikipedia disambiguation page fetched (it gave no 2026/2027 info) — [Wikipedia](https://en.wikipedia.org/wiki/List_of_Hunter_%C3%97_Hunter_episodes). This is absence of evidence from one page, not confirmation.

**Cyberpunk: Edgerunners 2 (Netflix, 10 episodes, all released Oct 20, 2026)**
- Premiered on Netflix 2026-10-20 as a 10-episode original net animation; the episode table shows one shared date (batch); debuted No. 3 on Netflix's weekly non-English chart with 4.6M views in week one; nominated for Best Adaptation at The Game Awards 2026 (result pending per the page); the page lists no planned second season or spin-off — [Wikipedia](https://en.wikipedia.org/wiki/Cyberpunk:_Edgerunners_2)
- 25-video sample ranged 514k to 3.86M views. WhiffedUp (2,250 subs, 62 videos, channel from 2015) "Meaning behind iconic jackets in Edgerunners..." 3,864,764 views, 12 s, posted 2026-11-05 — [video](https://www.youtube.com/watch?v=g_f0uIlx07g), [channel](https://www.youtube.com/channel/UCQ3t0SPlXeI7YnWXCcWBQqQ)
- 00Nomad (691 subs, 53 videos, created 2026-08-14) "V storms Arasaka Tower Meme" 1,664,833 views, 7 s, posted 2026-11-06 — [video](https://www.youtube.com/watch?v=hKfVOgF2iPY); "Kyoko Is The GOAT!!!" 891,759 views — [video](https://www.youtube.com/watch?v=9Z_RydxyZeU); [channel](https://www.youtube.com/channel/UCNHUyk2ajKTRxRxUWToQ05g)
- Saint Keoni Too (2,980 subs, 325 videos, created 2026-09-23) "Nah King was really a MONSTER before ngl | Cyberpunk Edgerunners 2" 1,535,837 views, 21 s, posted 2026-10-30 — [video](https://www.youtube.com/watch?v=gmsNaRwPU28), [channel](https://www.youtube.com/channel/UC0g8nwdA-zU6nEXu607u_WA)
- cursed man (2,650 subs, only 16 videos): three Edgerunners Shorts at 1,258,821 / 1,004,040 / 1,002,836 views ("King's gun is insane", "king HAD to be nerfed", "Maine, King or David?"), the first posted 2026-11-25 — [video](https://www.youtube.com/watch?v=LT8Jz3iJVwE), [channel](https://www.youtube.com/channel/UCughRPzXgSQSMuc-rH8wUxw)
- Akiel.J (4,640 subs): "What Kingsley Left Behind..." 1,893,631 views and "First happy ending in Night City" 1,340,101 — [video](https://www.youtube.com/watch?v=O77MSTRSqV0), [channel](https://www.youtube.com/channel/UCnFd6e6YAJDwlEPn2MvBGcg)
- Anime Larp (2,010 subs, 17 videos, created 2026-03-27) "David and Adam Smasher vs D is not even close" 669,657 views, posted 2026-11-20 — [video](https://www.youtube.com/watch?v=s3_lowCCdTE)
- Winning formats in this sample: lore / Easter egg explainers ("meaning behind jackets"), game-versus-anime comparisons (Prizzaa Gaming "Roman's Home in Edgerunners 2 vs Game" 2,885,799 views, 131k subs — [video](https://www.youtube.com/watch?v=clyO_I5UrFw)), power-scaling and character-ranking questions, and 7 to 21 s memes.

**Firefly Wedding (Fuji TV Noitamina, David Production, Crunchyroll; weekly Fridays JST)**
- Premiered Oct 9, 2026; weekly air dates listed Oct 9, 16, 23, 30 and Nov 6, 13, 20, 2026; infobox says 6 episodes while the episode list has 7 entries (internally inconsistent, page edited Nov 23) — [Wikipedia](https://en.wikipedia.org/wiki/Firefly_Wedding). Episode 8 preview Shorts appeared Nov 22, consistent with episode 8 airing around Nov 27 (user-supplied preview video: [Anime dance lover](https://www.youtube.com/watch?v=1QJ87nwvSlg), 634,516 views).
- 25-video sample ranged 266k to 2.41M views. D34TH (9,650 subs, 66 videos, created 2026-06-07) "I swear I'll make you happy - Firefly Wedding Edit" 2,413,887 views, 1:10 — [video](https://www.youtube.com/watch?v=epxtUZwD_NU); Starlight Editz (48.3k subs) 2,091,155 — [video](https://www.youtube.com/watch?v=iAM2hqRbyzY)
- Smallest channels in the sample: Nui5 Zephy 11,700 subs, 608,248 views; Kai Edits 14,900 subs, 740,300 views. No sub-5k Firefly Wedding winner was found in the top-25 sample.
- Crunchyroll's own channel (9.49M subs) posts Firefly Wedding Shorts: 683,597 / 500,401 / 418,124 / 265,714 views — e.g. [video](https://www.youtube.com/watch?v=RS_0fLGqgas). The rights-holder/distributor is itself competing in this niche.
- Formats: shipper-focused emotional clips with a one-line reaction caption ("Shinpei x Satoko", "He DOESN'T WANT TO SEE Satoko crying"), episode previews, and fan edits.
- Total volume of Firefly Wedding Shorts is small: YouTube's relevance-matched estimate for one day window (Nov 21) was about 1,204 results (see section 3).

**Black Clover Season 2 (Studio Pierrot; weekly Saturdays JST)**
- Premiered Oct 3, 2026; Wikipedia's episode table lists episodes 171 to 179: ep 176 Nov 7, 177 Nov 14, 178 Nov 21, 179 Nov 28; no December dates listed, planned total not stated (overview says 8 episodes with last date TBA while table has 9 entries, so the page is inconsistent) — [Wikipedia: episode list](https://en.wikipedia.org/wiki/List_of_Black_Clover_episodes); studio Pierrot and Oct 3 premiere also at [Wikipedia: Black Clover](https://en.wikipedia.org/wiki/Black_Clover)
- Biggest recent hit in the sample is not an episode clip but a lore explainer: Animent OG (506k subs, 1,741 videos, created 2023-06-02, 1.076B total views) "Why Yami Left the Black Bulls After Asta Became Wizard King in Black Clover!" 1,968,456 views, 44 s, posted 2026-10-30 — [video](https://www.youtube.com/watch?v=t_jH_Ib0JSI), [channel](https://www.youtube.com/channel/UCWSc-suEjXXdk3-pCO3GMuA). Its other Black Clover "explained / top 5 / did you know" Shorts: 951,408; 823,068; 618,484; 561,828; 519,053; 456,961; 431,925; 407,204; 396,031; 394,063; 334,310 views.
- Episode-5 "Magna vs Dante" wave (posted Oct 31 to Nov 2): Itachi's Crow 1,175,539 (195k subs); GLANX 1,073,168 (19.8k subs, 1:00); Better Yogesh 424,816 (user data lists a 100k to 213k range); ClassicMan D 393,478 (1.36M subs); Cartoonze 428,316 (61.1k subs); Scarrow Editz 491,965 (9,890 subs); Ablaze.c7 422,785 (179k subs); Noves 503,727 (24.3k subs).
- Smallest: Otakuzz VFX (4,770 subs, 78 videos, created 2025-12-17) "Magna vs Dante, Full Fight Episode 5" 363,733 views — [video](https://www.youtube.com/watch?v=QreVTMe4-H4), [channel](https://www.youtube.com/channel/UCgEuOlC4mGdfYiM9bSLlLcQ)

**Dragon Ball (Dragon Ball Super: Beerus remake plus evergreen DBZ)**
- Wikipedia says Dragon Ball Super: Beerus premieres in Japan Sunday Oct 11, 2026 at 11:15pm JST, produced by Toei Animation as a remastered, faster-paced version; episode count, platform and Nov-Jan dates are not stated. Also announced: Dragon Ball Super: The Galactic Patrol (announced Jan 25, 2026, no date) — [Wikipedia](https://en.wikipedia.org/wiki/Dragon_Ball_Super). The ANN fall preview guide lists it, with no schedule on the page fetched — [ANN](https://www.animenewsnetwork.com/news/2026-10-25/).
- 25-video sample ranged 1.43M to 5.12M views. Small-channel hits: Krauser (2,690 subs, 290 videos, created 2025-10-08) "Vegeta's Look Says Everything You're Thinking | Goku in the Saiyan Armor | DBZ" 5,122,171 views, 14 s, posted 2026-11-03 — [video](https://www.youtube.com/watch?v=LJxiVWu0JJE), [channel](https://www.youtube.com/channel/UCMT7GfIPbjhY5Ga858EkTQQ); Puffer Senpai (3,870 subs, created 2026-06-18) "Dragon Ball X Goku has zero rizz" 2,336,573 views — [video](https://www.youtube.com/watch?v=ZaMIQbe8-o0).
- Mid-size: RK7 KAKASHI 007 (375k subs) 4,759,854 and 4,350,589 views (one is 2:59 long); HK Narrations (83.1k subs) narrated power-scaling Shorts 3,157,088 and 2,296,635 views ("How Android 17 Was Able To Keep Up With SS Blue Goku", "Super Saiyan Blue Goku Was WAY Stronger In The Manga") — [video](https://www.youtube.com/watch?v=kVLLkm3ZkQw).

**One Piece (anime Elbaph arc; Netflix live-action S2 released Mar 2026)**
- Anime: the Elbaph arc (season 22) resumed Apr 5, 2026 after a Jan to Mar 2026 hiatus; the series now runs two cours per year with at most 26 episodes annually; page lists 25 episodes so far, end date TBA; Sunday broadcasts; Crunchyroll has simulcast since 2013 — [Wikipedia](https://en.wikipedia.org/wiki/One_Piece_(1999_TV_series)). The page may be stale; I could not retrieve a Nov-Jan broadcast calendar.
- Live action: season 2 "Into the Grand Line" released Mar 10, 2026 (8 episodes); season 3 (Alabasta) filming reportedly finished by Jun 30, 2026, release "expected in 2027", no date — [Wikipedia](https://en.wikipedia.org/wiki/One_Piece_(2023_TV_series)).
- 25-video sample ranged 0.91M to 11.5M views. Examples: zxpic7 (60.5k subs, created 2026-06-22) "What If Football Stars Were in One Piece?" 11,509,839 views — [video](https://www.youtube.com/watch?v=9Ig95Kk83eo); Besheck (20.8k subs, 123 videos, created 2026-07-01) "THE DAY SANJI HAD TO COOK HIS OWN CREWMATE!" 1,674,865 and "5 WORKS THAT MADE REFERENCE TO ONE PIECE!" 1,513,935 — [video](https://www.youtube.com/watch?v=CG4eIdCJc2w), [channel](https://www.youtube.com/channel/UC04KQCA1FIKRtihy_yCWgig); Pirate Pulse (13.6k subs) "Luffy Has the Strongest Military Force in One Piece" 1,090,297; TalksWithOtaku (6,790 subs) "LUFFY BECAME A MONSTER?! He DESTROYED the Rain God! | One Piece Chapter 1198" 910,983 views — [video](https://www.youtube.com/watch?v=ixqQ1ol1_l4). Most other results in the sample come from channels with 100k to 9.8M subs (KingChris 9.83M, SAM7-JK 1.65M, YEJ 2.17M, Sam Anime 571k).
- Formats: fact lists ("5 works that made reference to One Piece"), "what if" crossovers, manga-chapter reaction, and character trivia.

**Bleach and Jujutsu Kaisen (no current episodes)**
- Bleach: Thousand-Year Blood War Part 4 "The Calamity" ran Jul 25 to Oct 27, 2026 (10 episodes), and Oct 27 is the series finale date on the page; Part 3 aired Oct to Dec 2024 — [Wikipedia](https://en.wikipedia.org/wiki/List_of_Bleach_episodes). The page's finale label is as given; I did not find any newer Bleach anime announcement.
- Jujutsu Kaisen: Season 3 (Culling Game Part 1) aired Jan 9 to Mar 27, 2026 (12 episodes); Season 4 (Culling Game Part 2) was announced with a Jun 19, 2026 teaser; no premiere date found — [Wikipedia](https://en.wikipedia.org/wiki/List_of_Jujutsu_Kaisen_episodes). I did not retrieve any JJK Shorts view data in this pass.

### Inferences
- Ranking by "demand already exists AND small channels can get in": HxH > Edgerunners 2 > Firefly Wedding > Black Clover S2 > Dragon Ball > One Piece > Bleach/JJK. This weighs (a) count of sub-10k winners in the sample, (b) crowding index in section 3, (c) whether new episodes keep refreshing demand.
- HxH and Dragon Ball demand is evergreen: it does not depend on a release calendar, so a faceless channel can publish daily without waiting for episodes. Inference: part of the Dragon Ball spike probably benefits from the Beerus remake, but the sample's winners are DBZ-era clips, so this is unproven.
- Edgerunners 2 is a decaying asset: no more episodes will drop (batch), so the window is likely weeks, though a Game Awards result and holiday viewing could give a bump (the date of the ceremony was not verified).
- Firefly Wedding has the thinnest supply but the sampled winners are 10k to 285k-sub edit channels; being first/fast per episode (within 24 h of Friday JST release, which is Thursday night US time) is the likely lever. Since Noitamina cours are short, the run may end in December, but this is not sourced; the Wikipedia count is inconsistent (6 vs 7 vs 8 implied).
- Black Clover S2: the demand is real and the fact/lore format (Animent OG) is exactly what a fact-checked commentary channel does; but Animent OG alone posted ~10 of the 25 sampled Black Clover Shorts, so a small channel competes directly with a 506k-sub specialist.

### Gaps
- Could not obtain: Black Clover S2 planned episode count; One Piece anime airing calendar for Nov 2026 to Jan 2027; Dragon Ball Super: Beerus episode count and platform; Firefly Wedding finale date; Edgerunners 2 Game Awards ceremony date; Winter 2027 big-title slate (ANN fetch only gave minor titles). WebSearch was down, and Wikipedia pages were sometimes stale or inconsistent.
- No MyAnimeList/AniList seasonal chart or weekly search-interest (Google Trends) data was retrievable (AniList returned 403; no Trends access).
- Other hot 2026 seasons (e.g. Chainsaw Man, Frieren, Solo Leveling, Demon Slayer, Dandadan) were NOT checked in this pass.

## 2. Airing calendars through December 2026 and January 2027

### Takeaway
Only Black Clover S2 (through at least Nov 28), Firefly Wedding (through at least ep 7 on Nov 20; ep 8 around Nov 27), Dragon Ball Super: Beerus (premiered Oct 11, count unknown) and One Piece anime (two cours per year, schedule unverified) have weekly episodes that could refresh demand; Edgerunners 2 is a finished batch; Bleach ended Oct 27; JJK S4 has no date. The January 2027 slate retrieved from ANN is minor titles only.

### Cited Findings
- Black Clover S2: premiered Oct 3, 2026; episodes 176-179 on Nov 7, 14, 21, 28; no December dates listed; total not stated — [Wikipedia](https://en.wikipedia.org/wiki/List_of_Black_Clover_episodes)
- Firefly Wedding: premiered Oct 9, 2026, weekly through Nov 20 on Wikipedia's list; infobox 6 vs list 7 — [Wikipedia](https://en.wikipedia.org/wiki/Firefly_Wedding). ANN has a fall preview guide entry and a review of episode 7 — [ANN](https://www.animenewsnetwork.com/news/2026-10-25/)
- Dragon Ball Super: Beerus: premiered Sunday Oct 11, 2026, 11:15pm JST; no count/platform on page — [Wikipedia](https://en.wikipedia.org/wiki/Dragon_Ball_Super)
- Edgerunners 2: all 10 episodes on Oct 20, 2026 (Netflix) — [Wikipedia](https://en.wikipedia.org/wiki/Cyberpunk:_Edgerunners_2)
- One Piece anime: Elbaph arc resumed Apr 5, 2026; two cours per year, max 26 episodes per year — [Wikipedia](https://en.wikipedia.org/wiki/One_Piece_(1999_TV_series)); live-action S3 expected 2027 — [Wikipedia](https://en.wikipedia.org/wiki/One_Piece_(2023_TV_series))
- Bleach TYBW finale Oct 27, 2026 — [Wikipedia](https://en.wikipedia.org/wiki/List_of_Bleach_episodes)
- JJK S4 announced, no date; S3 ended Mar 27, 2026 — [Wikipedia](https://en.wikipedia.org/wiki/List_of_Jujutsu_Kaisen_episodes)
- January 2027 premieres seen on ANN's front page (Nov 24-27): Final-Boss Prince is Somehow Obsessed with the Chubby Villainess (Jan 1), Iruma-kun: IruMafia Edition (Jan 4, NHK), Now That We Draw and Historie (Jan 8), Akane-banashi S2 (Jan 9, TV Asahi), Red Cat Ramen S2 and Inherit the Winds (Jan 10), a Pokemon program (Jan 8), and a new Pokemon anime season for Oct 2027 — [ANN](https://www.animenewsnetwork.com/)

### Inferences
- A Short-first channel starting now has about 4 weeks of weekly Black Clover/Firefly Wedding episodes at best; the evergreen topics (HxH, Dragon Ball, One Piece) are the ones that survive the holiday break.
- The Jan 2027 titles above are small relative to the topics measured; I found no evidence yet of a Jan 2027 mega-premiere. This could be a retrieval gap, not an absence.

### Gaps
- Run lengths/final episode dates for Black Clover S2, Firefly Wedding, Beerus; any December breaks for One Piece; major January 2027 premieres (e.g. any big Crunchyroll winter title) were not found.

## 3. Small-channel evidence and supply saturation

### Takeaway
Yes: sub-5k-sub channels hit 0.5M to 5M views on Edgerunners 2, HxH and Dragon Ball within the window, usually with very short (7 to 34 s) clips or short lore explainers. Supply is lowest for Firefly Wedding and Edgerunners 2 and highest for Dragon Ball, HxH and Black Clover, by a rough relevance-matched index.

### Cited Findings
Channels under about 7k subs with 500k+ views on a single recent Short (all views as of 2026-11-27):
- 00Nomad, 691 subs: 1,664,833 (Edgerunners, 7 s) — [video](https://www.youtube.com/watch?v=hKfVOgF2iPY)
- Anime Larp, 2,010 subs: 669,657 (Edgerunners) — [video](https://www.youtube.com/watch?v=s3_lowCCdTE)
- WhiffedUp, 2,250 subs: 3,864,764 (Edgerunners, 12 s) — [video](https://www.youtube.com/watch?v=g_f0uIlx07g)
- cursed man, 2,650 subs: 1,258,821 (Edgerunners) — [video](https://www.youtube.com/watch?v=LT8Jz3iJVwE)
- Krauser, 2,690 subs: 5,122,171 (DBZ, 14 s) — [video](https://www.youtube.com/watch?v=LJxiVWu0JJE)
- WayOfAnime, 2,980 subs: 1,726,523 and 882,052 (HxH) — [video](https://www.youtube.com/watch?v=yZh4hRHdg0A)
- Saint Keoni Too, 2,980 subs: 1,535,837 (Edgerunners 2) — [video](https://www.youtube.com/watch?v=gmsNaRwPU28)
- Puffer Senpai, 3,870 subs: 2,336,573 (Dragon Ball) — [video](https://www.youtube.com/watch?v=ZaMIQbe8-o0)
- Akiel.J, 4,640 subs: 1,893,631 (Edgerunners 2) — [video](https://www.youtube.com/watch?v=O77MSTRSqV0)
- Otakuzz VFX, 4,770 subs: 363,733 (Black Clover) — [video](https://www.youtube.com/watch?v=QreVTMe4-H4)
- Crispy Cranky 5,120 subs: 514,430 (Edgerunners 2); Luck 5,220 subs: 1,088,950 (Edgerunners 2) — [video](https://www.youtube.com/watch?v=jtgCZ-2JdHM); Marc.Aeditor 6,820: 771,252; TalksWithOtaku 6,790: 910,983 (One Piece ch. 1198) — [video](https://www.youtube.com/watch?v=ixqQ1ol1_l4)
- Channel-age signal: many winners are NEW channels (00Nomad created 2026-08-14; Saint Keoni Too 2026-09-23; Puffer Senpai 2026-06-18; D34TH 2026-06-07; Besheck 2026-07-01; zxpic7 2026-06-22) — channel details from `channels.list`, e.g. [00Nomad](https://www.youtube.com/channel/UCNHUyk2ajKTRxRxUWToQ05g)
- Relevance-matched estimate of English-region Shorts per one-day window (YouTube `pageInfo.totalResults`, a rough approximation that loosely matches keywords and is not a literal count): Firefly Wedding (Nov 21) 1,204; Edgerunners 2 (Nov 22) 3,691; Black Clover (Nov 22) 53,005; Hunter x Hunter (Nov 22) 65,654; Dragon Ball (Nov 22) 134,765. Same estimate over the whole Oct 27 to Nov 27 window for the query "Black Clover episode shorts": 120,675; "Hunter x Hunter shorts": 528,178. Source: YouTube Data API `search.list` run 2026-11-27 (no public URL).
- High-volume specialist posters: Animent OG posts Black Clover lore Shorts at about one every 1 to 3 days (10 of 25 sampled); ANIVARO produced 267 videos in 9 months for 627M views — [Animent OG](https://www.youtube.com/channel/UCWSc-suEjXXdk3-pCO3GMuA), [ANIVARO](https://www.youtube.com/channel/UCwuo-emAYgBed0UhXJ1v91Q)
- User-supplied outlier, Nyx Anime (HxH, 217k views, 2,360 subs), was not re-verified in this pass (I did not re-query that channel).

### Inferences
- Edgerunners 2 and Firefly Wedding are the least saturated: the daily-window index is 15x to 100x lower than HxH and Dragon Ball. The index is only a relative signal; absolute counts are not trustworthy.
- Very short (7 to 21 s) meme-style clips and short lore explainers reach 1M+ from near-zero subs, so the algorithm is clearly distributing by topic, not by channel size. Survivorship caveat: failures on the same topics are invisible here (a large share of posts from tiny channels will have far lower views).
- Viewers of these Shorts are mixed-language (several top results come from Arabic, Spanish, Indonesian and Hindi channels), so US-first English targeting is a choice, not a given; `relevanceLanguage=en` is only a ranking hint.

### Gaps
- No actual Shorts-per-day counts; no failure-rate data for new channels; no per-video analytics on retention or US share.

## 4. Rights holders, Content ID and how successful channels cope

### Takeaway
I found no source documenting which specific rights holder (Toei, Shueisha, Aniplex, Crunchyroll) strikes clip channels. What the data does show: many of the top Shorts carry the YouTube "licensedContent" flag (a Content-ID-style partner claim) yet still get millions of US views, and some Firefly Wedding and Edgerunners clips are region-blocked in Russia only. That points to claim-and-monetize rather than takedown being the common outcome, but it is inference from a flag.

### Cited Findings
- YouTube Data API `contentDetails.licensedContent` and `regionRestriction`, sampled on 16 top videos (2026-11-27): `licensedContent=true` on 10: HxH Alluka (ANIVARO, 2.4M), Black Clover Yami explainer (Animent OG, 1.97M), Black Clover "GREATEST Comeback" (Itachi's Crow), DB RK7 (2:59, 4.76M), Edgerunners jackets (WhiffedUp, 3.86M), Firefly Wedding (Flixtime, 790k), HxH Lock Editz (1.57M), One Piece "Football Stars" (zxpic7, 11.5M), One Piece S2E5 edit (c_Cheerrrr, 2.17M), Crunchyroll's own upload. `licensedContent=false` on 6: WayOfAnime HxH 1.73M, GLANX Black Clover 1.07M, Krauser DBZ 5.12M, D34TH Firefly Wedding 2.41M, Saint Keoni Edgerunners 1.54M, 00Nomad 1.66M. Edgerunners (WhiffedUp) and Firefly Wedding (Flixtime) videos were blocked in RU only (`regionRestriction.blocked=["RU"]`). Source: YouTube Data API `videos.list`, e.g. [WhiffedUp video](https://www.youtube.com/watch?v=g_f0uIlx07g), [Flixtime video](https://www.youtube.com/watch?v=czipMHrK010). Note: the API defines `licensedContent` as content uploaded to a channel linked to a content partner and claimed by that partner; this is documented API behavior I am recalling, not fetched this session, and it cannot tell a music claim from a video claim.
- YouTube Partner Program policy, as fetched: from July 15, 2025 "repetitious content" became "inauthentic content" (repetitive or mass-produced; templated content and generic AI content not eligible). "Reused content" not eligible: minimal-change edits, clip compilations with little narrative, unmodified downloads, reactions without voice commentary. Eligible: critical reviews, edited footage with a new storyline or commentary, original narration. The policy applies to the whole channel and is separate from copyright enforcement — [YouTube Help](https://support.google.com/youtube/answer/1311392)
- Crunchyroll (the Firefly Wedding and One Piece simulcaster) uploads its own Shorts for Firefly Wedding, and the sample has 683,597 / 500,401 / 418,124 / 265,714 views for them — [Crunchyroll video](https://www.youtube.com/watch?v=RS_0fLGqgas)
- ANN's headlines on Nov 27 contained no clip-copyright or takedown news — [ANN](https://www.animenewsnetwork.com/)

### Inferences
- Channels that survive appear to rely on clips of 7 to 40 s with a caption or short original line; the policy page implies that faceless narration over footage can qualify as "original narration" only if it adds real commentary. A fact-checked voice-over per clip is better aligned with this than the raw 7 s edits that dominate the winners.
- The risk that matters most for a channel with 2 subscribers is channel-level monetization rejection (reused/inauthentic content) rather than per-video Content ID; per-video claims seem commonly tolerated by the algorithm in this sample (claimed videos still reach 1M to 11M views).
- Per-franchise aggression: nothing sourced. Toei (Dragon Ball, One Piece), Shueisha (manga, HxH, Black Clover), Aniplex (Bleach and others) and Crunchyroll are all known anime rights entities, but I found no evidence in this session ranking them. Treat Dragon Ball/One Piece (Toei) and Netflix-owned Edgerunners as highest-visibility, but that is an assumption.

### Gaps
- No creator posts, Reddit threads or news on strikes versus claims for anime Shorts were retrievable (WebSearch down; Reddit fetch refused; DuckDuckGo/Bing/Brave blocked or unhelpful).
- The meaning of `licensedContent=true` for each video (music vs visual claim) is unknown; the `licensedContent` meaning above was not verified against Google documentation this session.
- No data on strikes (as opposed to claims) against any channel in the sample; the sample only includes channels that survived.
