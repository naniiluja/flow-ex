# Free VFX assets (fire/smoke/explosion/flak) and public-domain WWII archive footage for a 1080x1920 code-rendered history Reel

Research date: 2026-11-10. Constraint checked for every source: commercial use on Facebook/YouTube must be allowed. Non-commercial or restricted terms are flagged with **[NC]** or **[CHECK]**.

## 1. Free / CC0 VFX flipbooks, particle textures and stock clips: license, format, attribution

### Takeaway
The safest zero-attribution sources are CC0: Unity Labs' 23 fire/smoke/explosion flipbooks (flipbook sheets + HDR EXR + TGA sequences) and Kenney's Particle Pack (80 textures, 512x512). Pexels and Pixabay clips (fire-on-black etc.) are commercial-OK with no attribution, but forbid standalone resale. Mixkit has two licenses; only the "Free" one allows monetized use, the "Restricted" one is personal only. ActionVFX free assets are commercial-OK under its EULA but with a revenue cap per tier and a ban on AI/ML use. JangaFX has NOT yet released its promised CC0 flipbook pack (only CC0 VDB volumes, which need a 3D renderer).

### Cited Findings

**Unity Labs free VFX flipbooks (CC0, best fit)**
- 23 assets: CandleSmoke01, Cloud01-04, DiscSmoke01, WispySmoke01-03/03b, Explosion00, Explosion01 (+ -light, -light-nofire, -nofire), Explosion02, Explosion02HD, FireBall01-04, Flame02, Flame02-temperature, Flame03, Flame03-hollow, SmallFlame01 variants. Each offered as pre-assembled flipbook sheet, HDR linear EXR sequence, and uncompressed TGA sequence. Released "under CC0 license" (CC0 1.0). Resolution not stated on the page. — [Unity blog: Free VFX image sequences & flipbooks](https://unity.com/blog/engine-platform/free-vfx-image-sequences-flipbooks)
- Download URL pattern: `https://unity3d.com/files/labs/downloads/vfx/assets01/<Name>/<Name>-flipbooks.zip`, `...-sequence-exr.zip`, `...-sequence-tga.zip` (a few assets, e.g. Flame02-temperature, use a different folder name). — [Unity blog](https://unity.com/blog/engine-platform/free-vfx-image-sequences-flipbooks)

**Kenney Particle Pack (CC0)**
- 80 files, 512x512 tiles, tagged particle/shader/vfx, licensed Creative Commons CC0. Page does not list file format (Kenney packs are normally PNG). — [kenney.nl/assets/particle-pack](https://kenney.nl/assets/particle-pack)

**CGHEVEN flipbooks (CC0, per secondary source)**
- Reported as 113 flipbook VFX assets (muzzle flashes, fires, bursts, shockwaves, etc.) released May-June 2025, all CC0. Not verified on the vendor's own license page. — [JangaFX search summary citing cgheven.com](https://cgheven.com/blog/what-are-flipbook-vfx-and-why-should-you-use-them)

**JangaFX / EmberGen**
- Roadmap item "CC0 Flipbook Texture Pack For Games - Free Assets (Public Domain)" (explosions, fire, smoke, blood, splashes) is marked "Delayed", i.e. not released. — [JangaFX roadmap](https://jangafx.com/roadmap/jangafx)
- What is free now: EmberGen simulations exported as VDB volumes under CC0 (needs Blender/Houdini to render; not ready-to-composite 2D). — [CG Channel CC0 tag](https://www.cgchannel.com/tag/cc0-licence/); [awesome-cc0 list](https://github.com/madjin/awesome-cc0)
- The old free-assets URL (jangafx.com/software/embergen/download/free-vfx-assets) returned 404 on 2026-11-10. — direct fetch, this session

**ActionVFX free collection [CHECK: revenue cap, AI ban]**
- FAQ: all assets including permanently free downloads are under a perpetual, royalty-free commercial license, no attribution required "for most uses"; free library 650+ elements across 20+ collections. — [ActionVFX FAQ](https://www.actionvfx.com/faq)
- EULA tiers: Individual license = full commercial rights for one individual with < US$200,000/yr revenue or funding; Educational = non-commercial only. Limitation: stock files may not be used to create media through machine-learning/AI models and tools. — [ActionVFX license](https://www.actionvfx.com/license) (page returned HTTP 429 to direct fetch; terms taken from search snippets of that page)
- Some free packs are free only for a limited window (e.g. Asteroids pack free until 3 Dec 2024). Download requires a free account + questionnaire. Practice Footage Library: commercial OK, 10 downloads/day. — [CG Channel 2024](https://www.cgchannel.com/2024/12/download-actionvfxs-20-free-stock-vfx-clips-of-asteroids/); [CG Channel 2023](https://www.cgchannel.com/2023/10/actionvfx-launches-free-practice-footage-library/)
- ActionVFX formats are typically ProRes/PNG sequences with alpha or on black, up to 4K — not verified this session (gap).

**Pexels (videos)**
- All photos and videos free; commercial use incl. social media; attribution not required. Prohibited: selling unaltered copies, redistributing on other stock platforms, implying endorsement by people/brands shown, showing identifiable people offensively, use as a trademark. — [Pexels license](https://www.pexels.com/license/)

**Pixabay**
- Free use and modification, attribution not required. Prohibited: standalone sale/distribution "where no creative effort has been applied", commercial use of content showing trademarks/logos, misleading use, use as a brand mark. User must check third-party rights. — [Pixabay license summary](https://pixabay.com/service/license-summary/)

**Mixkit [CHECK per clip]**
- Two video licenses: "Stock Video Free License" and "Stock Video Restricted License"; each clip page shows which applies. — [Mixkit license page](https://mixkit.co/license/)
- Free License: commercial incl. YouTube/social/ads, no attribution. Restricted License: personal non-commercial only; monetized YouTube/social explicitly excluded. — [NonCopyrighted: Mixkit](https://noncopyrighted.com/creator/mixkit/); [uwarp.design guide](https://www.uwarp.design/curated/mixkit) (secondary sources; the official per-license text was not rendered by fetch)

**Unreal / Fab marketplace free VFX**
- Fab Standard License: assets may be used with any compatible tool (not limited to Unreal) and distributed commercially when incorporated into a project; no credit needed; cannot redistribute the raw asset standalone. Not legally binding summary; full EULA governs. — [Fab EULA](https://www.fab.com/eula?lang=en)
- Exceptions per Epic forum answers: "Reference-Only" license, "Quixel Legacy" license, and Epic sample/tutorial content remain Unreal-only. — [Epic forum thread](https://forums.unrealengine.com/t/ability-to-use-purchased-items-outside-of-unreal-engine/2370367); [Fab free assets license question](https://forums.unrealengine.com/t/fab-com-free-assets-license-question/2337478)

**OpenGameArt**
- Not researched this session (tool budget). See gaps.

### Inferences
- For a code renderer (Remotion/p5/HTML canvas), flipbook sheets (Unity Labs, Kenney) are the easiest: draw one cell per frame, scale up. Unity's EXR sequences are HDR-linear, so convert to 8-bit PNG with a tone curve before use.
- Unity Labs and Kenney sizes (Kenney 512 px per tile) will look soft if blown up to fill 1080 px width; use them as mid/background elements or upscale.
- For flat vector art, stock fire on black from Pexels/Pixabay gives realistic fire but clashes stylistically unless graded (see Q3).

### Gaps
- Unity Labs flipbook resolution and frame counts not stated on page.
- Official Mixkit per-license text and ActionVFX full EULA could not be fetched directly (404/429); relied on search snippets/secondary summaries.
- OpenGameArt and Wikimedia Commons particle/fire categories not checked (OpenGameArt licenses vary per asset: CC0/CC-BY/CC-BY-SA/GPL — must check each).
- No source checked on whether Pexels/Pixabay fire clips get Content ID / Facebook Rights Manager false claims.

## 2. Public-domain WWII archive footage (B-24, flak, D-Day, ditching, burning aircraft)

### Takeaway
US federal government films (Army Signal Corps RG 111, AAF RG 18/342, Navy, OWI) are not copyrightable in the US (17 U.S.C. 105) and are the safe core. But NARA does not certify PD status per item, and some archive.org mirrors of NARA films carry "Use: Possibly Restricted (Copyright)". Imperial War Museum footage is **[NC]** under its free licence; commercial use costs per second. UK Crown/RAF films on Commons need a separate check.

### Cited Findings

**NARA (National Archives) — legal status**
- "Films made by the US government are not eligible for copyright protection in the United States and are treated as though they are in the public domain"; but not all holdings are PD (esp. Special Media / donated films); NARA "does not confirm copyright status… or provide a definitive statement of public domain status". — [NARA Motion Pictures permissions](https://www.archives.gov/research/motion-pictures/permissions)
- Most catalog digital items are PD; check the "Use Restriction(s)" field of each record; credit to NARA appreciated, not required. — [NARA FAQ](https://www.archives.gov/faqs)
- Moving Images branch (Archives II, College Park MD) holds ~1 million items; government films focus on wars WWI-Vietnam. — [NARA copyright guide (FDR Library PDF)](https://www.fdrlibrary.org/documents/356632/390886/NARA+Copyright+Guide/16c8e600-820d-4341-9b1c-e8b88c679a2e); [SLRC guide](https://www.slrc.info/research/guides/movie-public-performance-rights/public-domain-movies)
- Library of Congress offers PD National Film Registry titles as high-res ProRes 422 .mov downloads. — [LoC blog](https://blogs.loc.gov/loc/2017/12/free-to-use-and-reuse-selections-from-the-national-film-registry/)

**Internet Archive items found (Public Domain Mark unless noted)**
- SFP-194 "July 1945 B-24 Liberators": color, silent, unedited AAF footage, 7th AAF Combat Camera; bomb runs, B-24 takeoffs from Yontan (Okinawa), nose art. (Pacific, not Europe.) — [archive.org/details/SFP-194](https://archive.org/details/SFP-194)
- "FLAK" (1943): 16-min War Department training film on evasive maneuvers vs. anti-aircraft fire, Disney animation plus captured footage of enemy AA batteries firing. — [archive.org/details/Flak_](https://archive.org/details/Flak_)
- "Target for Today" (1944): 8th Air Force October 1943 raids, much B-17 and B-24 combat footage. — [archive.org/details/TargetForToday1944VideoAudioUpgrade](https://en.wikipedia.org/wiki/Target_for_Today)
- Combat Bulletin series, pattern archive.org/details/CB-## (e.g. CB-20 1944: buzz bombs, Toulon, 15th AAF fliers; CB-35 1945: CBI, B-29). — [CB-20](https://archive.org/details/CB-20); [CB-35](https://archive.org/details/CB-35)
- "DITCHING AT SEA" (ca. 1939-45), NARA RG 111 Signal Corps, 90.1 MB: B-24 in flight over ocean, engines dying, crew, radio operator setting automatic SOS. **[CHECK]** NARA metadata: "Use: Possibly Restricted… Copyright". — [archive.org/details/111-adc-9797](https://archive.org/details/111-adc-9797)
- B-24D ditching test film in the James River, 1944 (NACA Langley), linked from Wikipedia "Water landing" as "Flight" and "Preparations" clips. — [Wikipedia: Water landing](https://en.wikipedia.org/wiki/Water_landing)
- Prelinger Archives: only ~65% of holdings are PD; check each item. — [Wikipedia: Prelinger Archives](https://en.wikipedia.org/wiki/Prelinger_Archives)

**Wikimedia Commons — Category:Videos of World War II (99 files, 9 subcats)**
- Subcats incl. "Videos of military aircraft of World War II" (15 C, 24 F), "Special Film Project 186" (57 files, George Stevens color film), "First Motion Picture Unit films", "World War II propaganda films". — [Commons category](https://commons.wikimedia.org/wiki/Category:Videos_of_World_War_II)
- Relevant files with sizes: "D-Day 1944 Office of War Information.webm" 9:40, 1920x1080, 140.8 MB; "Liberators Blast Naples.ogv" 2:39, 320x240, 5.8 MB; "Bombing of Hamburg.ogv" 1:36, 400x288; "Doolittle Raid Over Tokyo.ogv" 9:37, 640x476, 90 MB; "Bombing and surrender of Cezembre - 1944 (US Army video).ogv" 45 s, 1920x1080; SFP 186 clips 640x480; Tirpitz attack films (RAF) 640x480. — [Commons category](https://commons.wikimedia.org/wiki/Category:Videos_of_World_War_II)
- Still: "B-24 hit by Flak.jpg", 10 April 1945 (MACR 13711), US federal work, PD in the US. — [Wikipedia file page](https://en.wikipedia.org/wiki/File:B-24_hit_by_Flak.jpg)

**Imperial War Museum [NC]**
- Free IWM Non-Commercial Licence = equivalent to CC BY-NC; private/non-commercial use only; film via embed or paid MP4 order; not all items covered. — [IWM Non-Commercial Licence](https://www.iwm.org.uk/corporate/policies/non-commercial-licence)
- Commercial use requires a paid licence: broadcast per-second rates £24-£98/s (30 s minimum); 2022 card listed online channels by subscriber count (e.g. £3-£4/s for 0-999 subscribers); plus digitisation fees (low-res scan with IWM logo from £70, 2K/4K £275-£475 per order). — [IWM film rate card](https://www.iwm.org.uk/commercial/collections-sales-licensing/film/rate-card); [2022 rate card PDF](https://www.iwm.org.uk/sites/default/files/files/2022-10/2022%20IWM%20Film%20Rate%20Card.pdf); [digitisation fees](https://www.iwm.org.uk/commercial/collections-sales-and-licensing/digitisation-on-demand/pricing)
- For comparison, the National WWII Museum (New Orleans) also licenses footage for a fee (2026 fee schedule). — [NWWII Museum fee PDF](https://www.nationalww2museum.org/sites/default/files/2026-06/Fee-Structure-for-Licensing-Revised-2026.pdf)

### Inferences
- A monetized Facebook page using IWM footage downloaded "free" would breach the NC licence; route IWM-only shots through a paid licence or replace with NARA equivalents.
- Many IWM-held clips are actually copies of US government or British Crown films; the same US footage is often on NARA/archive.org and is PD there.
- Search terms for NARA catalog (catalog.archives.gov, filter "Moving Images"): "B-24", "Liberator", "flak", "anti-aircraft", "Ploesti", "ditching", "air-sea rescue", "Eighth Air Force", "Fifteenth Air Force", "bomber crash", record groups RG 18 (AAF), RG 111 (Signal Corps), RG 342 (USAF). Archive.org: collection "usgovfilms", queries "Combat Bulletin", "Army-Navy Screen Magazine", "SFP", "Combat America", "Memphis Belle" (1944 Wyler, a US government production).
- PD footage is still frequently claimed by third-party Content ID / Rights Manager holders who uploaded restorations; keep the source URL and NARA identifier for disputes (inference, not sourced this session).
- Typical archive.org/Commons files are 320x240-640x480 SD, 4:3. For 1080x1920 vertical, a 4:3 SD shot fills width only at ~2.25x upscale; plan to frame it as a panel/card inside graphics or upscale (e.g. Real-ESRGAN) rather than full-bleed.

### Gaps
- Army-Navy Screen Magazine and Memphis Belle archive.org items not confirmed this session.
- AFHRA (Air Force Historical Research Agency) film access policy not checked.
- UK Crown copyright status of RAF Tirpitz films on Commons not verified (Commons hosts them as PD; check each file's license tag).
- No direct NARA catalog result for "B-24 shot down / burning" footage retrieved; needs a catalog search.
- No HD (2K/4K) scans of B-24 flak footage located; NARA on-site scans or LoC ProRes are the only HD routes found.

## 3. How to composite (screen/add on black, premultiplied alpha, grading to flat vector art)

### Takeaway
Fire/smoke/explosions shot or rendered on black should be blended with Add (or Screen), not keyed; Add is physically correct when done in linear light, Screen is gentler on highlights. Media with a real alpha channel must be handled as premultiplied or straight correctly, otherwise dark/bright fringes appear. Dark smoke cannot be "screened" (it turns faint) and needs real alpha.

### Cited Findings
- Pyro is commonly shot on black without alpha; use Add or Screen to drop the black instead of a luma key. — [ProVideo Coalition](https://www.provideocoalition.com/composite_modes_in_final_cut_pro/); [Enchanted Media](https://www.enchanted.media/using-video-blending-modes-to-remove-black-backgrounds/)
- Screen clips less than Add; Add blows highlights to white quickly. — [anfx.co blend modes](https://anfx.co/blog/screen-vs-add-vs-overlay-blend-modes-video-compositing/)
- "Don't key or matte fire"; Add is physically correct (adding light) and only looks wrong at default gamma; Add/Multiply should be done in linear light. — [Frame.io: compositing fire](https://blog.frame.io/2016/09/29/composite-fire/)
- Dark elements (smoke) go faint and semi-transparent under Screen/Add. — [Surfaced Studio](https://www.surfacedstudio.com/tutorials/remove-black-background-from-stock-footage/)
- Fire on black without matte is effectively premultiplied with alpha = 1; for straight-alpha renders, alpha-over on black = convert to premultiplied and drop alpha; game-VFX renders may need un-premultiply to remove edge fringes. — [Blender T52988](https://developer.blender.org/T52988); [RealTimeVFX forum](https://realtimevfx.com/t/trying-to-grasp-textures-blend-modes-additive-alpha-blended/20914)
- ffmpeg: H.264 has no alpha; use `format=yuva420p` on the overlay branch; a dark halo means the matte is premultiplied → add `alpha=premultiplied` to `overlay`. — [ffmpeg-micro blog](https://www.ffmpeg-micro.com/blog/your-ffmpeg-overlay-isn-t-broken-your-transparent-video-is)

### Inferences
- ffmpeg recipe (from general knowledge, not sourced this session): `[bg][fire]blend=all_mode=screen` (or `addition`) after converting both to the same size and `format=gbrp`; for linear Add, linearize with `zscale` first.
- In a browser/canvas renderer the equivalents are CSS `mix-blend-mode: screen` / `plus-lighter` or canvas `globalCompositeOperation = 'screen' | 'lighter'`.
- Matching flat vector art: posterize/reduce the fire's palette (e.g. ffmpeg `curves`, `lutrgb`, or a 3-5 step gradient map), boost saturation into the art's oranges, and optionally add a flat outline; or use flat stylized flipbooks (Kenney) instead of photoreal stock. Archive footage can be graded monochrome/duotone and placed in a framed panel so the style contrast reads as intentional.

### Gaps
- No source checked for a tested "photoreal fire → flat vector" grading recipe; the above is inference.
- Exact ffmpeg `blend` syntax and linear-light workflow not verified against ffmpeg docs this session.
