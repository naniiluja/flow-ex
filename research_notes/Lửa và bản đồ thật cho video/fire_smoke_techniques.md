# Procedural fire, smoke, explosions, flak and burning engines for offline code-rendered 2D video (1080x1920, 30 fps)

Context: a top-down WWII B-24 with 3 burning engines trailing smoke, flak bursts, an explosion over the sea, a plane sinking. The current look (stacked orange circles, soft radial blobs, dark flak blobs) reads as clip-art. Target machine: Mac mini M4 16 GB, offline, commercial-safe licenses.

## Q1. Which techniques produce convincing fire/smoke, what do they look like, what do they cost, how to implement offline?

### Takeaway
Clip-art comes from three missing ingredients: (1) internal detail that moves (fBm + domain warping, or a real advected density field), (2) a temperature-driven colour ramp with brightness growing much faster than temperature (blackbody, T^4), plus glow, and (3) divergence-free motion (curl noise or a Stam-style solver) so smoke rolls and folds instead of drifting as blobs. The cheapest convincing combination for offline 2D is: particles moved by curl noise, each particle drawn as a domain-warped noise sprite (or a CC0 Houdini flipbook), coloured by a blackbody ramp from a per-particle "temperature" that decays with age, fire drawn into a separate buffer and composited with a blurred glow pass; smoke alpha-blended (not additive) and sorted.

### Cited Findings

**fBm and domain warping (the internal texture of flames/smoke)**
- iq's domain warping: `q = vec2(fbm(p), fbm(p+vec2(5.2,1.3)))`, result `fbm(p + 4.0*q)`; second level `r = vec2(fbm(p+4.0*q+vec2(1.7,9.2)), fbm(p+4.0*q+vec2(8.3,2.8)))`, result `fbm(p + 4.0*r)`. The offsets have no special meaning; q and r are also returned and used to drive colour. — [Inigo Quilez, Warping](https://iquilezles.org/articles/warp/)
- The matching Shadertoy (lsl3RH) rotates the domain between octaves with `mat2(0.80, 0.60, -0.60, 0.80)` and uses lacunarity ~2.01–2.04 (not exactly 2.0, to avoid grid artefacts); it has fbm4 and fbm6 variants. — [search summary of Shadertoy lsl3RH via iq article](https://iquilezles.org/articles/warp/)
- Standard fire-shader fbm: amplitudes 0.5, 0.25, 0.125, 0.0625 (4 octaves, gain 0.5), frequency doubling; a naive colour map `vec3(2n^3, 2n^3, n)`. — [greentec, Shadertoy Fire Shader](https://greentec.github.io/shadertoy-fire-shader-en/)
- "Simple and realistic fire shader": 5 octaves of gradient noise (lygia fbm), warp `q = vec3(fbm(p+vec3(0,0,t)), fbm(p+vec3(0.3,1.3,t)), t)`, colour `fbm(p + q*0.5) * 10.0 * vec3(0.9765, 0.2784, 0.0)` (i.e. over-driven orange that clips to yellow/white in the core). — [Will Doenlen](https://www.willdoenlen.com/blog/realistic-fire-shader)
- Flame silhouette: fade intensity with height, e.g. `noise * intensity * (1.5 - pow(uv.y, 14.0))`. — [gameidea.org Fire Shader](https://gameidea.org/2024/05/01/fire-shader/)
- Scale the distortion so noise warps more at the top than the bottom: solid base, licking tips. — [RasterTek Tutorial 33: Fire](https://www.rastertek.com/gl4linuxtut33.html)
- XT95's raymarched flame (Shadertoy MdX3zr): surface displaced by `(noise(p+vec3(0,t*2,0)) + noise(p*3)*.5)*.25*p.y` — noise scrolling upward, more displacement with height. — [SableRaf port of XT95 Flame](https://github.com/SableRaf/Processing-Experiments/blob/master/2013/Shaders/Shadertoy/Flame/data/shader.glsl)

**Curl noise (motion field for particles)**
- Bridson, Hourihan, Nordenstam (SIGGRAPH 2007): take the curl of a vector potential made of three uncorrelated Perlin noises → a divergence-free turbulent velocity field; walls handled by ramping down the normal component near objects. Plain noise velocity fields have sinks where particles bunch up; curl removes them. Public-domain example code on Bridson's page. — [ACM DOI](https://dl.acm.org/doi/10.1145/1275808.1276435); [Bridson homepage](https://www.cs.ubc.ca/~rbridson/)
- Curl noise is commonly used to add small-scale detail on top of a low-res smoke simulation (e.g. Brochu & Bridson 2009 smoke-as-surface). — [Animating Smoke as a Surface](https://www.cs.ubc.ca/~rbridson/docs/brochu-sca09-smoke.pdf)

**Stable fluids / grid smoke (Jos Stam style)**
- PavelDoGreat WebGL-Fluid-Simulation pipeline: splat (Gaussian, `SPLAT_RADIUS` 0.25) → curl → vorticity confinement (`CURL` 30) → divergence → Jacobi pressure (`PRESSURE_ITERATIONS` 20, `PRESSURE` 0.8) → gradient subtract → semi-Lagrangian advection with dissipation `/(1 + dissipation*dt)`; defaults `SIM_RESOLUTION` 128, `DYE_RESOLUTION` 1024, `DENSITY_DISSIPATION` 1, `VELOCITY_DISSIPATION` 0.2; bloom 8 iterations, res 256, intensity 0.8, threshold 0.6, soft knee 0.7; sunrays res 196. — [script.js](https://github.com/PavelDoGreat/WebGL-Fluid-Simulation/blob/master/script.js)
- Its loop uses wall-clock time: `dt = (Date.now() - lastUpdateTime)/1000`, capped at 0.016666, driven by `requestAnimationFrame` (lines ~1172–1191) — must be replaced by a fixed `dt = 1/30` (or substeps) for deterministic offline frames. — [script.js (verified by download)](https://raw.githubusercontent.com/PavelDoGreat/WebGL-Fluid-Simulation/master/script.js)
- Taichi `stable_fluid.py` example: `res = 512`, `dt = 0.03`, `dye_decay = 1 - 1/(maxfps*time_c)` applied per advection step, optional vorticity confinement (`curl_strength` toggles 0 ↔ 7). — [taichi stable_fluid.py](https://github.com/taichi-dev/taichi/blob/master/python/taichi/examples/simulation/stable_fluid.py)
- GPU Gems 3 ch.30: fire is simulated like smoke but also stores a "reaction coordinate" tracking how long ago the gas ignited (that drives colour/temperature). — [GPU Gems 3 ch.30](https://developer.nvidia.com/gpugems/gpugems3/part-v-physics-simulation/chapter-30-real-time-simulation-and-rendering-3d-fluids)
- A FumeFX guide summarises what makes sim smoke look real: buoyancy (rises), turbulence (breaks uniform motion), dissipation (fades realistically). — [Super Renders Farm FumeFX tutorial](https://superrendersfarm.com/article/fumefx-tutorial-realistic-fire-smoke-simulation)
- EmberGen's model: fuel burns to produce temperature; incomplete combustion produces smoke; "extinction smoke temp" converts flames below a temperature into smoke, "extinction smoke gain" sets how much smoke each unit of dying flame produces; dissipation is either multiplicative (rate/second) or subtractive (much more aggressive); smoke colour can be remapped by temperature instead of density; forces (turbulence) can be masked by temperature so only the hot core churns. — [JangaFX EmberGen node list](https://docs.jangafx.com/embergen/pages/references/node_list.html)
- Fireball physics reference: fireball rises like a hot-air balloon, its surface cools and becomes a rotating spheroidal vortex; rotation slows as it cools (→ strong buoyancy + temperature dissipation produces the rolling mushroom). — [Wikipedia, Mushroom cloud](https://en.wikipedia.org/wiki/Mushroom_cloud)

**Blackbody / temperature colour ramp**
- Blackbody ramp order with rising temperature: red → yellow → white → blue (Wien). — [realtimevfx wiki, Blackbody](https://realtimevfx.fandom.com/wiki/Blackbody)
- Houdini Pyro offers Color Ramp, Physical Blackbody and Planck Blackbody modes, with "Temperature at 0 (K)" / "Temperature at 1 (K)" to map normalized temperature to kelvin. — [SideFX Karma Pyro Shader](https://www.sidefx.com/docs/houdini/nodes/vop/kma_pyroshader.html)
- FumeFX: brightness follows Stefan–Boltzmann (emission ∝ T^4), with a Lin-Exp bias blending constant intensity (0) to full physical law (1). — [FumeFX Standard Shader](https://docs.afterworks.com/FumeFX6C4D/Standard%20Shader.htm)
- Tanner Helland kelvin→RGB fit (temp = K/100): if temp ≤ 66: R=255, G=99.4708025861·ln(temp)−161.1195681661, B = 0 if temp ≤ 19 else 138.5177312231·ln(temp−10)−305.0447927307; else R=329.698727446·(temp−60)^−0.1332047592, G=288.1221695283·(temp−60)^−0.0755148492, B=255; clamp 0–255. Sample values: 1000 K ≈ (255,56,0) = #FF3800; 1600 K ≈ (255,115,0) = #FF7300; 2000 K ≈ (255,138,18) = #FF8A12; 5000 K ≈ (255,228,206) = #FFE4CE. Most accurate 1500–10000 K. — [Tanner Helland](https://tannerhelland.com/2012/09/18/convert-temperature-rgb-algorithm-code.html); [paulkaplan gist](https://gist.github.com/paulkaplan/5184275)

**Sprites / flipbooks, blending, glow, heat haze (GPU Gems "Vulcan")**
- Fully procedural flames needed ~5,000 particles; NVIDIA switched to video-textured sprites and the final demo used only a few hundred particles. Flipbooks: 64 frames per animation (2 flame + 1 smoke), interframe blending smooths low frame counts; a 64×64×256 volume still "looked great". — [GPU Gems ch.6 Fire in the Vulcan demo](https://developer.nvidia.com/gpugems/gpugems/part-i-natural-effects/chapter-6-fire-vulcan-demo)
- Variety: random per-particle size, position, decay rate, flipbook start frame, transparency; u/v flipping; two sprite types mixed at set percentages. Smoke particles given a rolling motion on one axis so smoke "folds into itself" at no cost. — same source
- Additive blending was dropped: it oversaturated colours and made flame–smoke mixing hard; they used sorted alpha blending (sorting a few hundred particles was negligible). — same source
- Particles start strongly weighted to their emitter and the influence fades with age, then they drift freely. — same source
- Glow: two-pass 8-px box blur at 1/4 res (blur target 256×192 for 1024×768 scene), added on top. Heat shimmer: heat particles rendered to a texture whose R/G become UV offsets for sampling the scene (scaled by 17 and 23 in their composite); cut only because the scene was too dark. — same source
- GPU Gems 3 ch.23: smoke/fog images contain only low frequencies, so expensive particle layers can be rendered off-screen at a fraction of resolution and upsampled. — [GPU Gems 3 ch.23](https://developer.nvidia.com/gpugems/gpugems3/part-iv-image-effects/chapter-23-high-speed-screen-particles)
- Unity Labs released Houdini-made flipbooks under CC0: Explosion00/01/02, Explosion02HD, no-fire and "light" variants, FireBall01, SmallFlame01, DiscSmoke01, WispySmoke01–03b, as EXR and TGA sequences (Jan 2017). — [Unity blog, Free VFX image sequences & flipbooks](https://unity.com/blog/engine-platform/free-vfx-image-sequences-flipbooks)
- Kenney Particle Pack is CC0; TornadoGames itch pack (explosions 25–26 frames, 49-frame smoke trail) stated CC0 by the author. — [search results: particlefx.studio / itch devlog](https://tornadogames.itch.io/magic-sparksattacks-for-the-devs/devlog/823492/just-posted-an-awesome-new-free-pack-of-sprites-under-cc0)
- For flipbooks rendered from a sim: render from top view with "6-point lighting", otherwise everything looks flat (RealTimeVFX forum advice). — [RealTimeVFX thread](https://realtimevfx.com/t/how-to-achieve-a-realistic-game-explosion-with-embergen/27306)

### Inferences
- Technique → look → cost → offline implementation (my synthesis of the above):
  - **fBm + domain warp in a fragment shader** → flowing, organic internal flame/smoke texture; cheap (5–6 octaves, a few ms per 1080x1920 frame on M4 GPU via WebGL); render in headless Chrome or port to numpy (vectorised value/simplex noise; 1080x1920 x 6 octaves x 3 warps is ~seconds/frame in numpy — acceptable offline). Best for flame tongues and for the texture inside each smoke puff.
  - **Curl-noise-advected particles** → smoke that curls and trails without clumping; cost scales with particle count (thousands are trivial offline). Implement in JS/numpy: v = curl(ψ) via finite differences of 2D noise ψ (in 2D the curl of a scalar potential is `(∂ψ/∂y, −∂ψ/∂x)`), advect each particle with RK2.
  - **2D stable fluids (Stam)** → real rolling, billowing, vortex shedding; most physical. Cost: 512² grid x 20–40 Jacobi iterations per substep — fast on GPU (WebGL/taichi), slow-ish but feasible in numpy for 256²–512². Inject density + temperature at engine positions; buoyancy force ∝ (T − T_ambient); render density with a lighting/shadow term and temperature with the blackbody ramp.
  - **Blackbody ramp + T^4 brightness + bloom** → the single biggest jump away from "orange circles": cores clip to near-white, edges go deep red, and glow bleeds onto the wing. Cheap.
  - **Additive vs alpha**: use additive (or "screen") ONLY for the emissive flame/ember layer, and premultiplied alpha "over" for smoke (dark smoke cannot be additive). This matches NVIDIA dropping pure additive.
  - **Heat haze** → subtle shimmer above/behind engines; cheap (one noise-driven UV offset pass, a few px). Worth it on the wing behind burning nacelles.
  - **Embers/sparks** → small additive streaks with short lifetime; draw as velocity-aligned lines (= motion blur) not dots.
  - **Motion blur** → offline you can afford true sub-frame accumulation (render N=4–8 sub-steps at t + k/(N·30) s and average) — removes the "stop-motion" feel of fast particles and flak flashes.
  - **Flipbooks** (Unity CC0 Houdini explosions/smoke) → instantly photoreal for explosions; cost is just texture sampling; top-down mismatch is the risk (they were rendered side-on; for a top-down camera, DiscSmoke/WispySmoke and explosion sequences still read OK because the camera axis is ambiguous for a puff, but fireballs show a ground/up direction).

### Gaps
- No source gave measured per-frame render times on Apple M4 for any of these; timing numbers above are my estimates.
- iq's "Warping" article page returned 404 to the fetcher; formulas come from a search summary of it plus secondary sources quoting the same code.
- Exact current licence text of the TornadoGames/Kenney packs not opened directly; verify before use.

## Q2. Best realistic approach for a top-down burning engine trailing smoke on a moving aircraft

### Takeaway
Emit in WORLD space (particles stay where they were spawned while the plane moves on), give each new particle only a fraction of the aircraft's velocity plus drag so it decelerates relative to the air, add a constant wind and curl-noise turbulence that grows with age, and let size grow / opacity and temperature decay with age. Spawn per distance travelled (not per frame) so the trail is continuous at any speed.

### Cited Findings
- With simulation space = World, emitted particles stay put when the emitter moves; Inherit Velocity gives new particles a share of the source's velocity; in Unity's rocket-trail example smoke is emitted along the path and does not follow the rocket. — [DancingPhoenix88/particles-training](https://github.com/DancingPhoenix88/particles-training)
- Local space looks wrong on fast vehicles; world space gives very long trails unless lifetimes are short. Fixes: inherit all or some of the vehicle velocity; several emitters with "spawn per unit" (distance-based spawning) at different speed ranges. — [RealTimeVFX, Vehicle smoke emitter advice](https://realtimevfx.com/t/vehicle-smoke-emitter-advice/14395)
- VelocityInheritance 0–1 factor; wind only acts on particles when Drag > 0; acceleration + drag + wind is "the classic way" to make convincing smoke react to wind. — [Roblox VFX skill summary](https://skillselion.com/skills/nonlooped/roblox-suite/roblox-vfx)
- Phoenix FD jet-vapour tutorial: smoke dissipation 0.05, time scale 6, gravity OFF to avoid unwanted upward drift (relevant for a horizontal/top-down trail). — [The Pixel Lab](https://www.thepixellab.net/creating-realistic-fighter-jet-vapor-clouds-and-smoke)
- Vulcan demo: particle starts weighted to its emitter, influence fades with age, then drifts freely. — [GPU Gems ch.6](https://developer.nvidia.com/gpugems/gpugems/part-i-natural-effects/chapter-6-fire-vulcan-demo)
- Trapcode Particular "Smoke Trails" (Video Copilot): emitter = moving light with `wiggle(.5,150)`, emitter velocity 0, particle type Sprite textured with a cloud image, large size. — [Video Copilot Smoke Trails](https://www.videocopilot.net/tutorials/smoke_trails)
- Particular tips: Size-over-Life curve so particles fade rather than pop; Aux opacity over life; subtle Physics > Turbulence Field; the Displace Turbulence Field at 100% "follows the wind", giving a realistic fire/smoke look. — [motiongraphics.nu](https://motiongraphics.nu/after-effects/create-a-volumetric-smoke-trail-in-after-effects-with-trapcode-particular/); [machiDesign Particular notes](https://note.com/aetutorialhuack/n/nc6597159343f?hl=en)

### Inferences
- Concrete recipe for one burning B-24 engine, top-down, 1080x1920 @30 fps (starting values to tune, not sourced numbers):
  - Emit from the nacelle's rear in world space, spawn by distance: one smoke particle every ~4–6 px of travel, one flame particle every ~2 px; ~150–400 live smoke particles per engine, ~60–120 flame particles.
  - Velocity at birth = 0.0–0.2 × aircraft velocity + small random spread; drag so relative speed decays with τ ≈ 0.3 s; wind constant (e.g. 20–40 px/s sideways) applied through drag; curl-noise velocity whose amplitude ramps from 0 at birth to full at ~1 s, noise scale ~1/150 px⁻¹, evolving slowly in time.
  - Lifetimes: flame 0.15–0.4 s (hugs the nacelle, trailing 30–80 px), smoke 3–6 s. Smoke size grows 3–6× over life (Particular's size-over-life), opacity rises in the first 0.1 s then falls; temperature T(age) = T0·exp(−age/0.15 s) drives colour so the flame→smoke handoff is continuous (EmberGen's "extinction smoke" idea: when T < threshold, the particle becomes smoke).
  - Colour: emissive part through the blackbody ramp (≈#FFE4CE core → #FF8A12 → #FF3800 → dark red ~#5A0A00 → transparent); smoke from oil fire = near-black brown (#1A1714 → #3A3632) close to the engine, lightening and desaturating to grey (#6E6C6A) and thinning as it ages and spreads; the lower-sun side gets a soft orange underlight from the flame within ~60 px (fake light: multiply smoke by the blurred emissive buffer).
  - Draw each smoke particle as a rotated domain-warped noise sprite or CC0 WispySmoke frame, never a plain radial gradient; randomise rotation, flipbook start frame, and a slow spin.
  - Top-down depth cue: cast a faint offset shadow of the smoke trail onto the sea (same alpha mask, blurred, offset by sun direction, ~15–25% opacity). This is what sells "above the water" from a top-down camera.
  - Alternative higher-fidelity path: run a 2D stable-fluids grid in the CAMERA frame (if the camera tracks the plane, the air moves past the plane: inject a uniform "freestream" velocity opposite to flight direction), inject density + temperature at the three nacelles, vorticity confinement for curls, dissipation tuned so the trail fades over the screen height.

### Gaps
- No source specifically documents top-down (bird's-eye) aircraft smoke rendering; recipe values are inferences.
- No WWII footage analysis was done here for real engine-fire trail length/colour (look-reference stills would help the writer).

## Q3. What pro motion designers do for "documentary" fire, replicable in code

### Takeaway
The pros rarely simulate: they combine textured sprites (real fire/smoke stock or cloud textures) emitted from a moving emitter, fractal-noise displacement layered in mild doses, size/opacity-over-life curves, glow, and grain. Real footage elements or Houdini/EmberGen flipbooks give the realism; noise and turbulence break up repetition.

### Cited Findings
- Particular smoke trail = sprite particles textured with a cloud image + 3D turbulence; size-over-life fade; subtle turbulence field. — [Video Copilot](https://www.videocopilot.net/tutorials/smoke_trails); [motiongraphics.nu](https://motiongraphics.nu/after-effects/create-a-volumetric-smoke-trail-in-after-effects-with-trapcode-particular/)
- An Adobe community accepted answer says truly wispy, swirling smoke is beyond Particular (no real vorticity/volume renderer); fake it with Fractal Noise + Vector Blur + Turbulent Displace in mild doses on several duplicated layers with different settings, or use Blender. (Old thread; newer Particular fluid physics may change this.) — [Adobe Community](https://community.adobe.com/t5/after-effects-discussions/trapcode-particular-wispy-smoke-fx/m-p/9247245)
- NVIDIA likewise used real-fire video sprites instead of procedural flames because procedural needed ~10x more particles. — [GPU Gems ch.6](https://developer.nvidia.com/gpugems/gpugems/part-i-natural-effects/chapter-6-fire-vulcan-demo)
- Stylized vs realistic explosions: stylized keeps shapes simple (large voxels), gradients, contrast, density remapping. — [80.lv](https://80.lv/articles/making-anime-inspired-stylized-3d-explosions-with-jangafx-s-embergen)

### Inferences
- Code equivalents of the AE stack: Fractal Noise = fBm; Turbulent Displace = domain warp of the layer's UV by a noise vector field; Vector Blur = directional blur along the velocity/noise gradient; "duplicate layers with different settings" = 2–3 noise layers at different scales/speeds composited; Glow = threshold + multi-level Gaussian bloom (PavelDoGreat uses threshold 0.6, soft knee 0.7, intensity 0.8); add film grain and a slight warm grade at the end so CG elements sit with archive-looking footage.
- For a "documentary" look in this channel's style, the strongest move is probably: CC0 Unity Houdini flipbooks for the explosion and flak, procedural (curl particles + noise sprites) for the long engine trails where flipbooks would repeat.

### Gaps
- No primary source on Saber (Video Copilot) settings was fetched.

## Q4. Flak bursts and the explosion over the sea: what they should look like

### Takeaway
A WWII 88 mm flak burst = a sharp-edged black puff that appears near-instantly, sometimes with a brief bright red/orange interior flash, then hangs and slowly fades/spreads; many puffs stay in the sky at once. A bomb/aircraft explosion at the sea surface throws up a whitish spray dome then a column/plume of spray, a falling "cauliflower" top and a low base surge of mist spreading outward; dark slick on the water.

### Cited Findings
- Exploding 88 mm shell left a characteristic black cloud hanging in the sky. — [NMUSAF Flak 36 fact sheet](https://www.nationalmuseum.af.mil/Visit/Museum-Exhibits/Fact-Sheets/Display/Article/196233/flak-36-88mm-multipurpose-gun/)
- American flyers reported puffs of black smoke with bright red interiors; appearance differed day vs night. — [histclo flak essay](https://www.histclo.com/essay/war/ww2/air/eur/sbc/gd/flak.html)
- 17-lb shells exploding into ≥1,500 fragments, leaving tell-tale black puffs; aircraft within 200 yards at risk. — [HistoryNet](https://historynet.com/germanys-88-flak-gun/)
- Eyewitness: black puffs, the smoke cleared away, leaving vapor trails and a slight haze. — [Warfare History Online / search summary](https://www.warhistoryonline.com/war-articles/flak.html)
- Shallow underwater burst sequence: illumination/"crack" and dark slick → whitish spray dome (forming within milliseconds) → hollow column/plume of spray → condensation (Wilson) cloud expanding into a disk/doughnut then vanishing → column top becomes a "cauliflower" falling back → base surge rolling outward like mist at a waterfall's foot. Objects in the way punch holes in the plume. — [Glasstone & Dolan ch.2](https://atomicarchive.com/resources/documents/effects/glasstone-dolan/chapter2.html); [Wikipedia, Operation Crossroads](https://en.wikipedia.org/wiki/Operation_Crossroads); [Wikipedia, Underwater explosion](https://en.wikipedia.org/wiki/Underwater_explosion)

### Inferences
- Flak recipe (code, top-down): frame 0–1: small additive flash (white-orange core, radius ~20–30 px, 1–2 frames) + bloom; frames 1–4: black puff expands fast to full radius (ease-out), built from 6–15 overlapping noise sprites (not one blob) with a domain-warped alpha edge and a dark core #0E0E10 → edge #2B2B2E, faint red interior for the first ~4 frames; afterwards near-static, slow growth (+20–40% over 5–10 s), alpha fade, drift with wind, sheared by curl noise. Keep old puffs on screen (they "linger"). Add a faint shadow on the sea below each puff for depth.
- Sea explosion recipe: flash + fireball (Unity CC0 Explosion02 flipbook or blackbody-ramp particles) transitioning to black smoke via temperature → white spray dome/column made of white/grey-blue additive-free particles with gravity (fall-back), expanding white base-surge ring on the water (ring of noise sprites moving radially with drag), dark slick + ring waves on the water surface. Sinking plane: oil slick spreading (dark, iridescent-free, domain-warped edge), bubbles/foam ring, small smoke from wreck.

### Gaps
- No detailed source on a WWII aircraft (not bomb) impact on the sea; the Glasstone data are for nuclear/large charges, scaled-down look is an inference.

## Q5. GitHub repos usable offline (stars, license, deterministic headless rendering)

### Takeaway
For GPU: PavelDoGreat/WebGL-Fluid-Simulation (MIT, ~16.8k★) is the best-looking 2D smoke/dye solver but must be patched to a fixed dt and driven frame by frame (timecut/CCapture or own puppeteer loop). For pure Python: GregTJ/stable-fluids (Unlicense, numpy) and taichi's stable_fluid.py (Apache-2.0) render deterministically with no browser. Capture tools: timecut (BSD-3, virtual time) and CCapture.js (MIT). Note macOS caveat on Chrome deterministic mode.

### Cited Findings (stars checked via GitHub API on 2026-11-10)
| Repo | Stars | License | Notes |
|---|---|---|---|
| PavelDoGreat/WebGL-Fluid-Simulation | 16,808 | MIT | last push 2024-11; Date.now dt, rAF loop → patch to fixed dt |
| taichi-dev/taichi | 28,454 | Apache-2.0 | latest release v1.7.4 (2025-07-31); examples include stable_fluid.py, eulerfluid2d.py, vortex_rings.py, karman_vortex_street.py |
| keijiro/StableFluids | 1,173 | Unlicense | Unity GPU Stam (reference only) |
| amandaghassaei/gpu-io | 1,493 | MIT | WebGL GPGPU library with fluid examples |
| mharrys/fluids-2d | 482 | NOASSERTION | WebGL 2D fluids (2017) — licence unclear |
| GregTJ/stable-fluids | 215 | Unlicense | minimal numpy Stam solver |
| mattatz/THREE.Fire | 169 | MIT | three.js volumetric fire shader (2020) |
| yomotsu/VolumetricFire | 104 | none | no licence → not usable commercially |
| SebLague/Smoke-Simulation | 102 | none | no licence |
| githole/webglSmoke | 51 | MIT | WebGL smoke sim + render |
| ethanhjennings/webgl-fire-particles | 61 | none | no licence |
| Erkaman/regl-fire | 18 | MIT | regl fire particles |
| spite/ccapture.js | 3,782 | MIT | fixed-framerate canvas capture, pushed 2026-10 |
| tungs/timecut | 655 | BSD-3-Clause | puppeteer + virtual time |
— sources: [GitHub API / gh search](https://github.com/PavelDoGreat/WebGL-Fluid-Simulation), [taichi](https://github.com/taichi-dev/taichi), [GregTJ](https://github.com/GregTJ/stable-fluids), [timecut](https://github.com/tungs/timecut), [ccapture.js](https://github.com/spite/ccapture.js/)

- `gh search repos "fire shader" --sort stars` returns only tiny repos (≤13★); good fire shaders live on Shadertoy (default Shadertoy licence is CC BY-NC-SA unless the author states otherwise — verify per shader before commercial use; not verified here).
- timecut overrides `Date`, `performance.now`, `requestAnimationFrame`, `setTimeout`, `setInterval` via `evaluateOnNewDocument`; experimental `--canvas-capture-mode` copies canvas pixels (the `immediate:` prefix is "sometimes needed for some WebGL renderers"); CSS animations are not virtualised. — [timecut README](https://github.com/tungs/timecut)
- CCapture.js replaces the page clock with one that advances one fixed step per captured frame; drive motion from performance.now/rAF timestamps, not per-frame increments. — [CCapture](https://spite.github.io/ccapture.js/)
- puppeteer-capture / HyperFrames use Chrome `--deterministic-mode` + `--enable-begin-frame-control` (HeadlessExperimental.beginFrame), but on macOS these flags are unreliable/crash; HyperFrames falls back to Page.captureScreenshot on macOS. — [puppeteer-capture](https://github.com/alexey-pelykh/puppeteer-capture); [HyperFrames architecture post](https://martianlee.github.io/posts/2026-10-07-hyperframes-architecture)
- Real-time screen recorders drop frames, partly from missing hardware acceleration in headless. — [puppeteer-screen-recorder #69](https://github.com/prasanaworld/puppeteer-screen-recorder/issues/69)
- Taichi GGUI offscreen: `ti.ui.Window(..., show_window=False)`, then `window.save_image('frame.png')` (before `show()`); the GGUI doc lists only x64, CUDA, Vulkan for GGUI. `stable_fluid.py` itself maps `--arch` cpu/arm64 → `ti.cpu`, cuda/gpu → `ti.cuda`. — [Taichi GGUI docs](https://docs.taichi-lang.org/docs/ggui); [stable_fluid.py](https://github.com/taichi-dev/taichi/blob/master/python/taichi/examples/simulation/stable_fluid.py)

### Inferences
- Simplest deterministic path on this Mac: own the loop. Write the effect as `render(frameIndex)` with `t = frameIndex/30`, fixed-dt simulation substeps, seeded RNG; in WebGL use `preserveDrawingBuffer: true` and `gl.readPixels`/`canvas.toDataURL` per frame from a puppeteer `page.evaluate`, then pipe PNGs to ffmpeg. This avoids depending on Chrome's deterministic-mode flags, which are unreliable on macOS. (The project's HyperFrames / Remotion setups already follow "seek, don't play".)
- Pure-Python path (numpy/taichi CPU on arm64, or taichi Metal if available) avoids the browser entirely and is inherently deterministic with a fixed seed; numpy is fine for 256²–512² grids at 30 fps offline.
- Avoid repos with no licence (VolumetricFire, SebLague, webgl-fire-particles) for commercial output.

### Gaps
- "pyronia" (named in the brief) was not found; no evidence such a fire library exists — likely a misremembered name. JAX stable-fluids implementations were not searched.
- Whether taichi's Metal backend (`ti.metal`) works on macOS 26 / M4 with v1.7.4 was not verified; GGUI docs don't list Metal.
- Shadertoy licence status for specific fire shaders not checked.

## Q6. Concrete parameter values people report

### Takeaway
Reported numbers: fBm 4–6 octaves, gain 0.5, lacunarity ~2.0–2.04 with a rotation between octaves; domain-warp strength 4.0 (iq) or 0.5 (Doenlen); fluid sim 128 velocity / 1024 dye, 20 pressure iterations, curl 30, velocity dissipation 0.2; bloom threshold 0.6 / knee 0.7 / intensity 0.8; glow blur 8 px at quarter res; blackbody 1000 K #FF3800 → 1600 K #FF7300 → 2000 K #FF8A12 → 5000 K #FFE4CE, brightness ∝ T^4; a few hundred textured sprites beat thousands of procedural ones.

### Cited Findings
- All values above are cited in Q1 (iq, greentec, Doenlen, PavelDoGreat script.js, GPU Gems ch.6, Tanner Helland, FumeFX).
- Phoenix FD vapour: smoke dissipation 0.05, time scale 6, gravity off. — [The Pixel Lab](https://www.thepixellab.net/creating-realistic-fighter-jet-vapor-clouds-and-smoke)
- Taichi stable fluid: res 512, dt 0.03, vorticity strength 7 when on. — [stable_fluid.py](https://github.com/taichi-dev/taichi/blob/master/python/taichi/examples/simulation/stable_fluid.py)
- Vulcan flipbooks: 64 frames per animation; flames rendered at 1/4 screen res with minimal loss. — [GPU Gems ch.6](https://developer.nvidia.com/gpugems/gpugems/part-i-natural-effects/chapter-6-fire-vulcan-demo)

### Inferences
- Suggested full fire ramp (normalised temperature 0→1, combining Helland stops with dark ends; inference): 0.00 transparent → 0.10 #2A0500 → 0.25 #7A1200 → 0.40 #FF3800 (1000 K) → 0.60 #FF7300 (1600 K) → 0.75 #FF8A12 (2000 K) → 0.90 #FFC98A → 1.00 #FFE4CE (5000 K); emissive intensity ∝ t^4 (blend 0.5–1.0 toward the physical law, FumeFX-style), then let values > 1 clip through bloom.
- Smoke from burning aviation fuel/oil: dark, so use density-driven alpha with colour lightened by age (black-brown → grey), plus a fake light term (smoke lit from below by the fire buffer, from the sun side by a constant directional tint); never additive.

### Gaps
- No source gave reported particle counts/lifetimes specifically for aircraft engine fires; the Q2 numbers are starting-point inferences to be tuned against reference frames.
