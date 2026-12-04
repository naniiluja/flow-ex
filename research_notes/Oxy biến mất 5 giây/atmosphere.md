# Atmospheric physics of "all O2 (or all O3) vanishes for exactly 5 s, then returns"

Conventions used below. CERTAIN = follows from cited data plus arithmetic/definitions. LIKELY = standard physics but my own derivation or depends on a recalled constant. SPECULATIVE = plausible, not checkable from what I found.
"Cited Findings" hold sourced facts. "Inferences" hold my own calculations (inputs stated, so the writer can reuse them). Numbers were computed with Python (stdlib only) on 2026-11-17; scripts are in the session scratchpad, not in the repo.

Assumption fork that matters for everything involving bodies, buildings, ears and windows:
- Branch A (default reading): ALL O2 everywhere vanishes, including O2 inside lungs, middle ears, rooms, cabins. Then every volume loses the same 20.95% of its pressure, so there is NO pressure difference across any wall, eardrum or window.
- Branch B: only the free atmosphere loses O2, enclosed gas keeps it. Then there is a 21.2 kPa difference across every wall.
The thought experiment as worded ("all O2 in Earth's atmosphere") is ambiguous; flag this to the script.

## 1. Composition, instantaneous pressure/density/temperature, and does air rush anywhere?

### Takeaway
Removing O2 at constant temperature drops pressure by 20.95% (to 80.1 kPa, "pressure altitude" about 1.94 km) but density by 23.1% (to 0.942 kg/m3, "density altitude" about 2.66 km), because O2 is heavier than the rest of the air. The loss is uniform everywhere, so there is no horizontal wind and no rush of air; the only real imbalance is a small (2.85% of g) vertical one that moves the air up only about 3.5 m in 5 s.

### Cited Findings
- Dry air by volume: O2 20.946%, N2 78.084%, Ar 0.934%; by mass: O2 23.14%, N2 75.52%, Ar about 1.288% — [Engineering ToolBox, air composition](https://www.engineeringtoolbox.com/air-composition-d_212.html); [molecular mass of air](https://www.engineeringtoolbox.com/molecular-mass-air-d_679.html)
- ISA (standard atmosphere): sea level 288.15 K, 101.33 kPa, 1.2250 kg/m3, c = 340.3 m/s; 2000 m: 79.50 kPa, 1.007 kg/m3, 275.2 K; 2500 m: 74.69 kPa, 0.957 kg/m3; 3000 m: 70.12 kPa, 0.909 kg/m3 — [Engineering ToolBox, ISA table](https://www.engineeringtoolbox.com/international-standard-atmosphere-d_985.html)
- Pressure disturbances that stay trapped near the surface travel as Lamb waves at about 310 m/s (Hunga Tonga 2022: 308-319 m/s measured) — [PMC10306286](https://pmc.ncbi.nlm.nih.gov/articles/PMC10306286/); [ResearchGate summary of surface-pressure measurements](https://www.researchgate.net/publication/370064481_Effect_of_Hunga_Tonga_-_Hunga_Ha'apai_Volcanic_Eruptions_on_Atmospheric_Pressure)

### Inferences
Inputs: mole fractions N2 0.78084, O2 0.209476, Ar 0.00934, CO2 0.00042 plus traces; molar masses 28.0134, 31.9988, 39.948, 44.01. M_air = 28.966 g/mol (computed); remaining gas M' = 28.163 g/mol.
- CERTAIN: surface pressure just after removal p' = (1 - 0.2095) x 101.325 = 80.10 kPa (0.7905 atm; drop 21.22 kPa = 159 mmHg = 3.08 psi). Pressure is set by molecule count, so mole fraction is what matters. The O2 partial pressure is exactly what disappears.
- CERTAIN: density falls by the mass fraction: rho'/rho = 1 - 0.2314 = 0.7686 (check: 0.7905 x 28.163/28.966 = 0.7686). Sea-level density 1.225 -> 0.942 kg/m3.
- CERTAIN (by definition of temperature): the remaining N2/Ar keep their kinetic energy per molecule, so T stays 288 K at the instant of removal. No work is done and no heat flows. Heat capacity ratio of the remainder: cv/R = 2.489 vs 2.4965 for air, gamma 1.4018 vs 1.4014 (negligible).
- LIKELY: equivalent ISA altitudes by interpolating the table above: p' = 80.10 kPa matches ISA altitude about 1,940 m; rho' = 0.9416 kg/m3 matches ISA altitude about 2,660 m. They differ because the real air stays at 288 K whereas ISA at 2 km is 275 K. So the air is "like 2 km up" in pressure but "like 2.7 km up" in density; what a wing feels is density.
- CERTAIN: no net horizontal pressure gradient is created; mole fractions of O2 are the same all over the homosphere (well mixed to about 100 km), so every constant-height pressure level scales by the same 0.7905. No rarefaction front sweeps horizontally and there is nothing to rush into: no vacuum is created because the O2 molecules were interspersed among the N2 molecules, spaced molecule by molecule.
- LIKELY (order of magnitude): the horizontal pressure-gradient force per unit mass changes by factor 0.7905/0.7686 = 1.0285 (+2.85%), so winds that were in balance become very slightly out of balance. With a typical geostrophic acceleration of order 1e-3 m/s2 (my order-of-magnitude, not sourced) the extra acceleration is about 3e-5 m/s2, giving about 1.4e-4 m/s in 5 s. Zero in practice.
- LIKELY, the real effect (vertical hydrostatic mismatch): before removal, dp/dz = -rho g. After removal the pressure gradient scales by 0.7905 but the weight of the gas per volume scales by 0.7686, so there is net upward force per volume = (0.7905 - 0.7686) rho g, i.e. net upward acceleration a = (0.7905 - 0.7686)/0.7686 x g = 0.0285 g = 0.280 m/s2 (a is the same at every altitude).
  - If unopposed for 5 s: v = 1.40 m/s, displacement = 1/2 a t^2 = 3.5 m. Applies only to air higher than c x t = about 1.7 km (a sound wave from the ground has not arrived there yet); closer to the ground the rigid surface holds the air back.
  - Equivalent view: the remaining column weighs 0.7686 x 101.325 = 77.88 kPa but the gas pressure at the ground is 80.10 kPa; the 2.22 kPa excess is the force that must eventually lift the column (scale height 8.43 km -> 8.67 km, +3%).
  - Near the ground, treating the lower atmosphere as locally uniform with a rigid wall, linear acoustics (rho' u_t = -p_z + rho' a, p_t = -rho' c^2 u_z) gives wall-pressure fall rate = rho' c a = 0.9416 x 345 x 0.280 = 91 Pa/s, so about 455 Pa (4.6 hPa, 0.57% of 80.1 kPa) in 5 s on top of the 21.2 kPa step. Vertical air displacement near the ground in 5 s is well under 1 m. This is a back-of-envelope 1-D estimate (ignores stratification, rotation, Earth curvature): treat the 455 Pa as +/- 50%.
  - Cooling from lifting air 3.5 m: dT = -g dz / cp = -9.8 x 3.5 / 1005 = -0.03 K. Zero.
  - Timescale for the full vertical re-adjustment (not reached in 5 s): crossing one scale height takes H/c = 8,400/340 = 25 s; the atmosphere's natural vertical oscillation (acoustic cutoff) period is 2 pi / (gamma g / 2c) = 311 s, about 5 min (my calculation from the standard acoustic-cutoff formula).

### Gaps
- No source found that treats an instantaneous removal of one species from a stratified atmosphere; the vertical-imbalance result is my own linear-acoustics derivation. A numerical hydrostatic/compressible model would be needed to confirm the 455 Pa and 3.5 m figures.
- Geostrophic acceleration magnitude (1e-3 m/s2) is an unsourced order of magnitude.

## 2. Sound: speed, loudness (dB), pitch

### Takeaway
Sound travels 1.4% faster in the N2/Ar remainder (+4.9 m/s at 15 C), so pitch of resonators (voices, wind instruments) rises about 25 cents (a quarter semitone). Loudness falls only about 1.1 to 2.3 dB depending on the source type, near the textbook 1 dB just-noticeable difference, so most people would barely notice it.

### Cited Findings
- Speed of sound in ISA sea level: 340.3 m/s; air at 20 C: 343 m/s — [ISA table](https://www.engineeringtoolbox.com/international-standard-atmosphere-d_985.html); [Engineering ToolBox, air speed of sound](https://www.engineeringtoolbox.com/air-speed-sound-d_603.html)
- Pure N2: 354.4 m/s at 29 C; Ar: 323 m/s at 27 C — [Engineering ToolBox, speed of sound in gases](https://www.engineeringtoolbox.com/speed-sound-gases-d_1160.html) (the same search showed N2 334 m/s at 0 C on that page, which is 2-3 m/s below the ideal-gas value; treat as rounded)
- Human just-noticeable difference for sound level is about 1 dB — [Britannica](https://www.britannica.com/science/frequency-just-noticeable-difference); single-source level, qualified "under standard conditions" by [Logison](https://www.logison.com/blog-article_/17588/blog-entry-19256/sometimes-change-isntgood)
- ISO 9613-1 models atmospheric sound absorption as classical loss + rotational relaxation + vibrational relaxation of O2 and N2; vibrational relaxation dominates above roughly 1 kHz — [Jamison demo of ISO 9613-1](https://dougjam.github.io/demos/atmospheric-absorption/); [Spectronics](https://spectronics.net/atmospheric-absorption)

### Inferences
- CERTAIN (ideal-gas formula c = sqrt(gamma R T / M), T = 288.15 K): air gives 340.46 m/s (matches ISA 340.3); N2/Ar/CO2 remainder gives 345.33 m/s. Ratio 1.0143, +4.87 m/s. Check: pure N2 at 29 C computes to 354.3 m/s, matching the cited 354.4. At 20 C: 343.4 -> 348.3 m/s. Pure N2 would be +1.6%; the 1.2% argon pulls the mix to +1.4%.
- CERTAIN (arithmetic): pitch shift of anything whose frequency scales with c (organ pipes, clarinets, vocal-tract formants) = 1200 log2(1.0143) = +24.6 cents. Audible to trained ears next to a reference, not to most listeners.
- LIKELY: acoustic impedance Z = rho c falls by factor 0.7686 x 1.0143 = 0.780 (-1.08 dB). Resulting level changes depend on the source:
  - Source with fixed surface velocity (speaker cone, vibrating surface): pressure p = Z v, so SPL changes by 20 log 0.780 = -2.16 dB; radiated intensity -1.08 dB.
  - Fixed volume-velocity source (small monopole): p proportional to rho, SPL -2.29 dB, power ratio 0.7686/1.0143 = 0.758 (-1.20 dB).
  - Fixed pressure drive: SPL unchanged (+0 dB), intensity +1.08 dB.
  - Summary: -1 to -2.3 dB for ordinary mechanical sources, i.e. about 1-2 times the ~1 dB JND. LIKELY barely perceptible; the sudden onset might be noticed in a quiet room.
- LIKELY (qualitative): the O2 vibrational-relaxation term of air absorption disappears, which changes high-frequency propagation over long distances (distant thunder, aircraft); magnitude unquantified here, irrelevant within a 5 s window except for very distant sounds. SPECULATIVE on size.
- CERTAIN: nothing here changes in a way that makes a loud "bang"; no shock is produced by removal (uniform, no pressure gradient).

### Gaps
- Did not compute the ISO 9613-1 absorption coefficients with and without O2; I only have the qualitative structure of the model.
- Human-perceived loudness vs. a change in medium impedance (ear canal/eardrum load) was not found; the 1 dB JND is a laboratory figure.

## 3. Sky colour: Rayleigh scattering with 21% fewer molecules

### Takeaway
O2 supplies about 19% of the sky's Rayleigh scattering (it scatters slightly less per molecule than N2), so the Rayleigh optical depth at 550 nm falls from 0.0973 to about 0.0789 (-19%, -0.23 magnitude). The sky radiance away from the sun dims by about a fifth but stays the same blue; the effect is clearly above eye thresholds if you watch for it, but has no colour change.

### Cited Findings
- Rayleigh optical depth of a standard atmosphere at 550 nm is about 0.0973 — [Frontiers in Remote Sensing 2023](https://www.frontiersin.org/journals/remote-sensing/articles/10.3389/frsen.2023.1060908/full) (reported by several secondary pages; not traced to Bodhaine et al. 1999 in the snippet)
- N2 Rayleigh cross-section 5.1e-31 m2 at 532 nm — [Wikipedia, Rayleigh scattering](https://en.wikipedia.org/wiki/Rayleigh_scattering); measured N2, Ar and O2 cross-sections agree with refractive-index/King-factor theory to a few percent — [Sneep & Ubachs 2005](https://www.semanticscholar.org/paper/Direct-measurement-of-the-Rayleigh-scattering-cross-Sneep-Ubachs/f5af2c365b35c7af4cd0e6db068f107ded3daaf2)
- King (depolarization) factors used in Rayleigh optical depth calculations (Bodhaine et al. 1999): N2 1.034 + 3.17e-4 lambda^-2; O2 1.096 + wavelength-dependent terms; Ar 1.00; CO2 1.15 — [NOAA repository PDF](https://repository.library.noaa.gov/view/noaa/45217/noaa_45217_DS1.pdf)
- Brightness discrimination (Weber fraction) is roughly 1-2% over a wide range of luminance — [Broadcast Bridge](https://www.thebroadcastbridge.com/content/entry/15641/is-gamma-still-needed-part-4) (single secondary source)
- Ozone's Chappuis band (about 400-650 nm, peaks near 575 and 603 nm) is what makes the zenith sky blue at twilight; Hulburt (1953) found that without ozone the twilight sky would be greyish green-blue or yellowish — [Wikipedia, Chappuis absorption](https://en.wikipedia.org/wiki/Chappuis_absorption); [skyrenderer blog](http://skyrenderer.blogspot.com/2012/10/ozone-absorption.html) (the Hulburt claim comes from a blog, secondary)

### Inferences
Method: per-molecule cross-section proportional to (n-1)^2 x F_King at equal STP number density, optical depth proportional to sum of (mole fraction x cross-section). Refractivities at 550 nm: N2 2.991e-4, O2 2.716e-4 (formulas recalled from Peck & Khanna / Bates 1984, NOT fetched, flagged), Ar 2.81e-4, CO2 4.5e-4 (typical values). King factors at 550 nm: N2 1.035, O2 1.102 (O2 terms recalled), Ar 1.00, CO2 1.15.
- LIKELY: cross-section ratio sigma_O2/sigma_N2 = 0.879 at 550 nm (0.885 at 450 nm, 0.876 at 650 nm). Sanity check: my N2 value at 532 nm is 5.31e-31 m2 vs cited 5.1e-31 (+4%), so assume +/- 3% on the O2 share.
- LIKELY: shares of Rayleigh scattering at 550 nm: N2 80.2%, O2 18.9%, Ar+CO2 0.9%. Remaining fraction 0.811. Optical depth 0.0973 -> 0.0789 (-18.9%), about -0.23 magnitude or -0.30 photographic stop.
- CERTAIN (given the above): single-scattering sky radiance away from the sun scales with optical depth at this small tau (about 0.1), so sky luminance drops about 19%.
- LIKELY: colour (hue) essentially unchanged: O2 share is 18.8-19.0% across 450-650 nm, so the spectral shape (about lambda^-4) is preserved to a fraction of a percent. Direct sunlight transmission at zenith goes 0.907 -> 0.924 (+1.9%), imperceptible.
- LIKELY: a 19% drop is about ten times the cited 1-2% Weber fraction, so a viewer watching a patch of sky would perceive the step; without a reference, absolute judgement of sky brightness is much poorer than differential judgement (no source fetched) and the 5 s duration is shorter than full dark/light re-adaptation. Reasonable verdict: "noticeable as a brief dimming if you are looking up; not alarming; no colour shift".
- CERTAIN: clouds, which scatter by Mie scattering off droplets, do not change.
- Ozone-only scenario: LIKELY no visible sky change at noon. Chappuis optical depth for 300 DU: tau(600 nm) = 300 x 2.687e16 molecules/cm2 x about 5.1e-21 cm2 = 0.041 (DU conversion and cross-section recalled, not fetched), i.e. about 4% more red-orange light reaching the surface, 1-2% in green. At sunset/twilight, where the slant path is much longer, ozone matters strongly (cited), so a sunset/twilight dusk during the 5 s would shift toward a greyer/yellower sky; SPECULATIVE in size.

### Gaps
- Could not fetch the original Bodhaine et al. (1999) or Bates (1984) refractivity formulas; O2 refractivity and King-factor terms are from memory (the 532 nm N2 check is within 4%).
- No source for the O2 Rayleigh cross-section value at 532 nm (Sneep & Ubachs abstract gave no numbers).
- No cited value for the Chappuis cross-section at 600 nm.

## 4. Ozone vanishing for 5 s: surface UV dose vs sunburn and DNA-damage thresholds

### Takeaway
Five seconds of ozone-free noon sun delivers roughly 14-32 J/m2 of erythemally weighted UV (0.14-0.32 SED, i.e. 6-13% of a fair-skin sunburn dose, equal to about 1-2 minutes of a UVI-10 summer sun), including about 1-5 J/m2 of germicidal UV-C near 254 nm. That is not enough for sunburn, is below the 8-hour occupational limit (27-66% of it), and is below even what bare sunlit space gives in the same 5 s. It would cause real but small DNA damage in sun-exposed skin and eyes, not a hazard.

### Cited Findings
- 1 SED = 100 J/m2 of erythemally weighted UV; MED is individual; for fair skin types II-III the MED is typically 2.5-3.0 SED (250-300 J/m2) — [Opsytec](https://www.opsytec.com/uv-knowledge/uv-faq/standard-erythema-dose-sed-and-minimal-erythema-dose-med); [ResearchGate MED paper](https://www.researchgate.net/publication/8419862_Determination_of_the_Minimal_Erythema_Dose_and_Colorimetric_Measurements_as_Indicators_of_Skin_Sensitivity_to_UV-B_Radiation)
- 1 UV Index unit = 25 mW/m2 erythemally weighted; a typical midday summer value of 250 mW/m2 is UVI 10 — [Bentham](https://www.bentham.co.uk/knowledge/tools-resources/application-guides/article/uv-index-340/); [WHO/WMO/UNEP/ICNIRP guide listing](https://climate-adapt.eea.europa.eu/en/metadata/publications/global-solar-uv-index-a-practical-guide)
- ACGIH 8-hour exposure limits for UV: 60 J/m2 at 254 nm; 30 J/m2 at 270 nm (the peak of the actinic spectrum) — [PMC4854786](https://pmc.ncbi.nlm.nih.gov/articles/PMC4854786/); [IRPA](https://www.irpa.net/irpa8/cdrom/VOL.1/M1_189.PDF)
- Ozone absorption cross-section in the Hartley band about 1.1e-17 cm2 near 253-257 nm (Hodges et al. 2019: 1.1329e-17 cm2) — [ResearchGate, Hodges et al.](https://www.researchgate.net/publication/265018229_Accurate_measurements_of_ozone_absorption_cross-sections_in_the_Hartley_band); [EPA 2022 slide deck](https://www.epa.gov/system/files/documents/2022-10/2022%20NAAMC%20Cross%20Section%208-24-2022%20without%20pictures%20508.pdf)
- Germicidal 254 nm D90 doses: E. coli about 6-10 J/m2, S. aureus 10.4 J/m2, viruses in air about 10 J/m2, adenovirus about 90 J/m2, anthrax spores 46 J/m2 — [Luminor chart](https://luminoruv.com/media/1141/microbiological-destruction-chart.pdf); [ResearchGate table of viruses in air](https://www.researchgate.net/figure/Summary-of-all-dose-data-at-254-nm-UV-C-for-90-inactivation-D-90-of-viruses-in-air_tbl3_358950350); [PowerStores chart](https://assets-powerstores-com.s3.amazonaws.com/data/org/22755/media/doc/uv-inactivationchart_info-ec448dcb75e6687ba1ba85a1e38d16f5.pdf)
- An ozone-free (Archean) atmosphere let surface UV at 200-300 nm be several orders of magnitude above modern values, and the DNA-weighted dose up to about 1000x modern; almost all light below 200 nm is still absorbed — [Cnossen et al. 2007, arXiv](https://arxiv.org/abs/astro-ph/0702529) (abstract; DNA 1000x figure is from a secondary summary and the Archean atmosphere had different CO2, so use only as a sign of order)
- Extraterrestrial spectrum used: ASTM E490-00a AM0 table — [pyspectral data file (E490)](https://github.com/pytroll/pyspectral/blob/main/pyspectral/data/e490_00a.dat)

### Inferences
Setup: sun at 20 degrees zenith angle (noon in the tropics/summer), sea level, clean air, no aerosols, ground albedo ignored, ozone absent, O2 present (so it still absorbs below about 242 nm). Rayleigh optical depth tau_R(lambda) = 0.008569 lambda^-4 (1 + 0.0113 lambda^-2 + 0.00013 lambda^-4), lambda in micrometres (Hansen-Travis form, recalled; reproduces 0.0973 at 550 nm and gives tau_R(254 nm) = 2.48, tau_R(290 nm) = 1.33). Erythema action spectrum: CIE (weight 1 up to 298 nm, then 10^(0.094(298-lambda)) up to 328 nm, then 10^(0.015(140-lambda)) to 400 nm) — recalled standard form. ACGIH actinic weights as recalled (254 nm = 0.5, 270 nm = 1.0), consistent with the two cited TLV points (30/0.5 = 60 J/m2). Two bounds on the sky-diffuse light: (a) direct beam only, lower bound; (b) two-stream approximation T = 1/(1 + 0.75 tau) times cos(zenith), which includes scattered sky light; accuracy of (b) about +/- 30-40% (no radiative-transfer code available here).
- CERTAIN: normal ozone makes UV-C and short UV-B vanish. Ozone column 300 DU = 300 x 2.687e16 = 8.06e18 molecules/cm2 (DU definition recalled); optical depth at 255 nm = 8.06e18 x 1.1e-17 = 88.7, transmission e^-88.7 = 3e-39. Ozone is removed -> that factor is gone.
- LIKELY (computed from E490, SZA 20 degrees):
  - Erythemally weighted irradiance: (a) 2.76 W/m2 (UVI about 110) to (b) 6.4 W/m2 (UVI about 255), versus 0.25 W/m2 at UVI 10. Roughly 10-25x the strongest normal summer sun.
  - UV-C 242-280 nm irradiance: 0.56 to 1.9 W/m2; UV-B 280-315: 4.4 to 8.3 W/m2.
  - 5 s erythemal dose: 14 to 32 J/m2 = 0.14 to 0.32 SED = 0.06 to 0.13 of a 250 J/m2 MED. Equivalent to 0.9 to 2.1 minutes of UVI-10 sun. At 45 degrees zenith: 6 to 24 J/m2.
  - 5 s ACGIH-weighted dose: 8 to 20 J/m2 = 27% to 66% of the 8-hour limit of 30 J/m2 (skin and eye limit).
  - Germicidal band 250-270 nm: 0.27 to 0.99 W/m2, i.e. 1.3 to 4.9 J/m2 in 5 s, which is 0.1 to 0.8 of an E. coli D90 (6-10 J/m2): less than one log of kill, only on sunlit surfaces.
- CERTAIN (from E490): full unshielded sun in space has erythemally weighted irradiance 16.1 W/m2 (UV-C 200-280 nm 6.63 W/m2, UV-B 16.86, UV-A 83.0 W/m2). In space, 1 SED takes 6.2 s and 1 MED (250 J/m2) takes 15.4 s. So 5 s in orbit gives 80 J/m2 = 0.8 SED = 0.32 MED; the ozone-free ground dose for 5 s is below that.
- LIKELY verdict on danger: 5 s of ozone-free noon sun does not give sunburn (below MED, even if a very fair skin has a lower MED than the cited 250 J/m2, which I did not find), does not exceed the 8-h exposure limit, and does not reach sterilising doses. DNA damage (cyclobutane pyrimidine dimers) accumulates roughly in proportion to weighted dose without a threshold (standard assumption, not sourced here), so damage equivalent to about 1-2 minutes of UVI-10 sun occurs in exposed skin and eyes; this is repairable by normal cell repair (not sourced here). SPECULATIVE: any further biological outcome.
- LIKELY: the atmosphere's response is nil in 5 s: ozone mass is 300 DU x (0.048 kg/mol / 6.022e23) = 6.4 g/m2 vs about 10,300 kg/m2 of air (about 6e-7 of the column mass), so removing O3 changes pressure and density by nothing measurable. Stratospheric heating from ozone absorption stops, but the radiative relaxation time of the stratosphere is of order weeks (textbook; not fetched), so no temperature change in 5 s. Photochemistry: O3 returns instantly in place; no ozone is made from O2 in 5 s because O2 photolysis requires <242 nm light that O2 still absorbs high in the atmosphere. Organisms and materials: no effect in 5 s.

### Gaps
- No radiative-transfer model (libRadtran/SMARTS) was available; the diffuse sky component is bracketed, not computed. Aerosol, ground albedo, altitude, latitude, season and Earth-Sun distance (+/- 3%) were not varied.
- MED for skin type I or photosensitised skin not found. Eye damage thresholds beyond the ACGIH limit not found. DNA-repair and CPD-yield per J/m2 not found.
- Cnossen et al. numbers beyond the abstract were not accessible (the PDF download returned a 1-page redirect).

## 5. What happens when O2 reappears "in place": shockwave or boom? Vertical column over 5 s

### Takeaway
No shock and no boom. If O2 returns at the same positions, pressure returns to about 1 atm everywhere, minus a leftover disturbance of about 0.5 kPa (about 5 hPa) near the ground and about 1.4 m/s of upward air motion higher up, which then relaxes over minutes as an acoustic/gravity adjustment. No horizontal wind is created.

### Cited Findings
- Surface-trapped pressure disturbances propagate as Lamb waves at about 310 m/s (Hunga Tonga 2022) — [PMC10306286](https://pmc.ncbi.nlm.nih.gov/articles/PMC10306286/)
- ISA scale numbers and surface density/speed of sound listed under question 1 — [ISA table](https://www.engineeringtoolbox.com/international-standard-atmosphere-d_985.html)

### Inferences
- CERTAIN: during the 5 s there is no vacuum for the remaining N2/Ar to expand into. Molecules are mixed at molecular spacing about 3 nm, so the remaining gas simply has less pressure and less weight, and only the 2.85% hydrostatic imbalance from question 1 acts.
- LIKELY: displacement of N2 during the 5 s is at most about 3.5 m (above about 1.7 km altitude) and well under 1 m near the ground; vertical velocity at most 1.4 m/s; pressure at the ground fallen an additional about 455 Pa (+/- 50%) beyond the removal step.
- LIKELY: when O2 returns with exactly its original local density, the total pressure at ground is p_original minus about 0.45 kPa, a slow-varying, nearly static deficit (like a deep weather low), not a step wavefront. In a horizontally uniform atmosphere, the pressure then oscillates about equilibrium with a period near the acoustic-cutoff period (about 5 min) while decaying through leakage to the upper atmosphere; amplitude at most about 5 hPa. 5 hPa equals about 40 m of altitude (dp / (rho g) = 455 / (1.2 x 9.8)). A barometer would register it; ears and people would not.
- LIKELY: a "boom" would need an impulsive pressure gradient. Both the removal and the return are spatially uniform (same fractional change in every location), so no sound-wave front is generated by them. If instead O2 returned in a different arrangement (not "in place"), a genuine pressure wave problem arises; that case is not defined by the brief.
- SPECULATIVE: second-order effects at terrain and over oceans (dissolved O2 degassing/absorbing, mountains blocking the vertical motion) were not modelled.

### Gaps
- No reference or simulation for the atmosphere's relaxation after an instantaneous mass-fraction change; derivation above is linearised and 1-D.

## 6. Ears and pressure-change rate vs. aircraft rapid decompression

### Takeaway
In Branch A (O2 gone from inside the body too) the ears feel nothing because there is no pressure difference. In Branch B the instant 21.2 kPa difference (159 mmHg) is at the low end of the cited clinical eardrum-rupture range and counts as "explosive" by FAA rate classification (under 0.5 s), though its size is smaller than a high-altitude airliner decompression.

### Cited Findings
- FAA/aviation classification: cabin pressure change in under 0.5 s = explosive decompression, faster than the lungs can vent; small-volume pressurized aircraft decompress 10-200 times faster than large transports — [FAA AC 61-107B Change 1](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_61-107B_CHG_1.pdf)
- Pressurized transport cabins must hold cabin pressure altitude at or below 8,000 ft at maximum operating altitude in normal operation, and not exceed 15,000 ft after a probable failure — [14 CFR 25.841 (eCFR)](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-C/part-25/subpart-D/subject-group-ECFRc61d71ee0787390/section-25.841); [GovInfo 2012 edition](https://www.govinfo.gov/content/pkg/CFR-2012-title14-vol1/pdf/CFR-2012-title14-vol1-sec25-841.pdf)
- Clinical literature: a differential of 100-500 mmHg (about 13-67 kPa) across the eardrum can rupture it — [Otic Barotrauma PDF](https://propartner.se/wp-content/uploads/2013/06/OticBarotrauma.pdf); a cadaver study found an average perforation overpressure of 172 kPa (1,290 mmHg) — [PMC8313787](https://pmc.ncbi.nlm.nih.gov/articles/PMC8313787/) (the two sources disagree by a factor of about 3-13; reasons not given)
- Window glass shatters at about 1 psi (6.9 kPa) of blast overpressure; minor damage from 0.1-0.3 psi — [NOAA ALOHA overpressure levels](https://response.restoration.noaa.gov/oil-and-chemical-spills/chemical-spills/resources/overpressure-levels-concern.html); [Defense Lite](https://www.defenselite.com/blog/blast-resistant-windows/)

### Inferences
- CERTAIN (arithmetic): removal step = 21.22 kPa = 159 mmHg = 3.08 psi, instantaneous (much less than 0.5 s). The cabin pressure at 8,000 ft is 75.3 kPa by interpolating the ISA table (2,438 m between 79.50 kPa at 2,000 m and 74.69 kPa at 2,500 m). A removal step of 21.2 kPa equals the pressure change of climbing from sea level to about 1.94 km.
- LIKELY (Branch A): no barotrauma. Middle ear, lungs, sinuses lose O2 together with the outside gas; the Eustachian tube does not need to equalise anything.
- LIKELY (Branch B): 159 mmHg lies inside the 100-500 mmHg clinical rupture range (lower end) but is about 8 times below the cadaver mean; expect painful ear barotrauma with some risk of rupture, and the instant rate falls in the FAA "explosive" class. The 21.2 kPa pressure is also 3 times the 6.9 kPa glass-shattering benchmark; on a 2 m2 door the force is 42 kN (about 4.3 tonnes-force). Caveat: the benchmark is for blast pulses, not a sustained static load; static failure thresholds of glass are not known here. SPECULATIVE on whether windows break.
- LIKELY: typical airliner decompression from 8,000 ft cabin altitude (75.3 kPa) to the ambient pressure at cruise altitude (about 20-30 kPa; ISA value for 10-12 km not fetched) gives a differential of 45-55 kPa, 2-2.5 times the 21.2 kPa here.
- SPECULATIVE: lung overpressure injury depends on the pressure ratio and the venting path; Branch B is a drop from 1 to 0.79 (ratio 1.27), well below the ratios (2-3+) of high-altitude explosive decompression, so serious lung injury is unlikely. No source for lung injury thresholds was found.
- Not covered here: hypoxia physiology. For a 5 s interruption the body's own stores carry on; another researcher has this.

### Gaps
- No cited data for lung-injury pressure ratios, ISA pressures at cruise altitude, or static glass-failure pressures.

## 7. Aircraft, birds and insects in flight

### Takeaway
Lift falls 23% instantly (density 0.7686 of normal) while indicated airspeed reads 12% low and the barometric altimeter jumps up about 1.5-2 km. An airliner would feel about 0.23 g of sink for 5 s at most (about 28 m, upper bound); jet engines and piston engines would flame out. Flying animals are used to densities well below this, but not to a step change.

### Cited Findings
- Lift L = C_L x 1/2 rho V^2 S is proportional to air density; an aircraft stalls at the same indicated airspeed regardless of altitude, which means the true stall speed rises as density falls — [FAA Pilot's Handbook of Aeronautical Knowledge, ch. 5](https://www.faa.gov/sites/faa.gov/files/07_phak_ch5_0.pdf)
- Alpine bumblebees sustained hovering in chambers simulating 7,400 m altitude (some above 9,000 m), mainly by increasing stroke amplitude by about 20 degrees (to about 145-150 degrees) while keeping wingbeat frequency — [Biology Letters 2014 (PubMed 24501268)](https://pubmed.ncbi.nlm.nih.gov/24501268/); [California Academy of Sciences](https://www.calacademy.org/explore-science/bumblebees-reach-new-heights)

### Inferences
- CERTAIN: lift and dynamic pressure at the same true airspeed fall to 0.7686 (-23.1%). Indicated airspeed (pitot dynamic pressure referenced to sea-level density) reads sqrt(0.7686) = 0.877 of before (-12.3%; 250 kt IAS reads about 219 kt). True stall speed rises by 1/sqrt(0.7686) = 1.14 (+14%): a landing aircraft at 1.3 times stall speed is suddenly at 1.14 times stall speed, still above stall.
- LIKELY: lift deficit of 0.231 W gives a sink acceleration of 2.27 m/s2 (0.23 g); over 5 s with no pilot, no angle-of-attack change: speed 11.3 m/s down, about 28 m lost. This is an upper bound: a stable aircraft's angle of attack rises as it starts to sink (short-period response about 1-3 s), restoring part of the lift, and the autopilot adds more. Cruise lift coefficient has margin below C_L,max. SPECULATIVE on actual trajectory.
- LIKELY: instruments jump: static pressure falls to 0.7905 of the local value, so barometric altimeters read higher by about H ln(1/0.7905) = 0.235 H, about 1.98 km (isothermal 8.43 km scale height; ISA gives 1.94 km) at the surface and about 1.5 km at cruise-level temperatures (H of about 6.3 km at 217 K); vertical-speed indicators spike. The speed of sound rises 1.4%, so Mach number falls about 1.4% at the same true airspeed.
- CERTAIN (physics of combustion, noted briefly per the brief): no O2, no combustion; gas-turbine and piston engines flame out within milliseconds; relight takes longer than 5 s (relight time not sourced here). Compressor spools windmill; no source on relight.
- LIKELY: for insects and birds, 77% density is a mild environment: the bumblebee result (hover at about half or less of sea-level density by widening stroke by about 20 degrees) shows a margin of several times what is needed. The true challenge is the step change: lift drops 23% with only the muscular response time; without compensation a hovering insect sinks at 2.3 m/s2 (about 0.23 g). Insects react in tens of milliseconds, so SPECULATIVE that the visible effect is a brief dip, not a fall. Birds and bats: no source gathered; bar-headed geese and other high-altitude flyers are known examples but I did not verify.
- LIKELY: viscosity of the N2/Ar mix is almost unchanged, so kinematic viscosity rises by 1/0.7686 = 1.30 and Reynolds numbers of flying animals and wings drop 23% (low enough for micro-aircraft and insect scale to matter, not for airliners).

### Gaps
- No sourced data on engine relight times, aircraft short-period dynamics, bird/bat low-density flight, or the ISA pressure at cruise altitude.

## 8. Overall verdict: certain physics vs speculation

### Takeaway
The robust, citable core: pressure -20.95% (80.1 kPa), density -23.1%, temperature unchanged, no horizontal wind, sound +1.4% faster and about 1-2 dB quieter, sky radiance -19% with unchanged hue, 5 s of ozone-free sun gives under 0.15-0.3 MED (no sunburn), O2 return in place makes no boom, aircraft lose 23% lift. Everything about the vertical re-adjustment (3.5 m, 455 Pa) and the aircraft trajectory is my own estimate, and whether ears/windows are stressed depends on the Branch A/B reading of the thought experiment.

### Cited Findings
- All quantitative sourcing is in sections 1-7 (composition, ISA table, speed of sound, FAA decompression and lift material, Rayleigh/King-factor data, UV index/SED/MED, ACGIH limits, germicidal D90s, E490 spectrum).

### Inferences
| Claim | Status |
|---|---|
| p = 0.7905 atm (80.1 kPa), rho = 0.7686 of normal (0.942 kg/m3) at sea level | CERTAIN |
| Temperature unchanged at the instant of removal | CERTAIN |
| No horizontal wind, no air rushing anywhere, no vacuum | CERTAIN |
| Pressure altitude about 1.94 km, density altitude about 2.66 km (ISA) | LIKELY (interpolated) |
| Net vertical imbalance 0.0285 g; up to 3.5 m / 1.4 m/s in 5 s above 1.7 km | LIKELY (own derivation) |
| Extra ground-pressure fall of about 455 Pa in the 5 s; leftover about 5 hPa after return | SPECULATIVE-LIKELY (1-D linear estimate, +/- 50%) |
| Full column re-adjustment takes about 25 s to 5 min, not 5 s | LIKELY |
| Speed of sound +1.43% (+4.9 m/s); pitch +25 cents | CERTAIN (ideal-gas formula, matched to cited N2 value) |
| Loudness change -1.1 dB (intensity) to -2.3 dB (SPL), near the 1 dB JND | LIKELY (depends on the source model) |
| Sky: tau(550) 0.0973 -> 0.0789 (-19%), hue unchanged | LIKELY (O2 refractivity from memory, +/- 3%) |
| Visible as brief dimming, not as colour change | LIKELY |
| Ozone-free 5 s dose 14-32 J/m2 erythemal = 0.06-0.13 MED = 27-66% of 8-h limit; no sunburn | LIKELY (two-stream bracket) |
| 5 s ozone-free ground dose below the 5 s dose in space (80 J/m2) | CERTAIN given E490 and Rayleigh tau |
| No boom or shock on return | LIKELY |
| Eardrum/window damage | Branch A: none (CERTAIN); Branch B: eardrum LIKELY borderline, windows SPECULATIVE |
| Aircraft: -23% lift, IAS -12%, altimeter +1.5-2 km, engines flame out, sink at most 28 m | CERTAIN for ratios, SPECULATIVE for trajectory |
| Insect/bird behaviour | SPECULATIVE |

### Gaps
- The brief leaves undefined: whether O2 inside bodies/buildings vanishes (Branch A vs B), whether O2 dissolved in oceans/blood vanishes, and what "in place" means precisely at return. These change ear, window and body outcomes but not the atmospheric physics.
- Independent confirmation of the vertical-adjustment numbers (compressible-flow simulation) and of the UV numbers (libRadtran/SMARTS ozone-free run) would turn the two LIKELY estimates into firm ones.
