# Realistic documentary-quality maps for a code-rendered vertical history video (1080x1920, offline, Mac M4 16GB)

Targets: English Channel (Wimereux, Kent coast) and North Atlantic (Scotland, Iceland, Newfoundland). The goal is to replace flat Natural Earth vector polygons with hillshaded terrain, satellite-like colour, bathymetry, shallow water, an optional vintage WWII chart look, and a smooth zoom from continent scale to coastline scale.

## 1. Free imagery and DEM datasets: licences, commercial use, attribution

### Takeaway
Safe for commercial use (Facebook page monetisation): Natural Earth rasters (public domain), NASA Blue Marble NG (credit "NASA Earth Observatory"), ETOPO 2022 (CC0), GEBCO grid (public domain, attribution required), Copernicus DEM GLO-30 (free licence with a fixed notice), raw Copernicus Sentinel-2 scenes (free, full and open, notice required), and Sentinel-2 cloudless **2016 only** (CC BY 4.0). Do not use: Sentinel-2 cloudless 2018-2024 (CC BY-NC-SA, non-commercial), or Esri World Imagery (Esri Master Licence, no video/broadcast grant found).

### Cited Findings
- **Natural Earth (vector and raster, including NE1/NE2, cross-blended hypso, shaded relief, ocean bottom):** "All versions of Natural Earth raster + vector map data found on this website are in the public domain". Commercial use is invited, and "Crediting the authors is unnecessary" (the suggested optional credit is "Made with Natural Earth"). — [Natural Earth terms](https://www.naturalearthdata.com/about/terms-of-use/)
- The 1:10m cross-blended hypsometric tints (v3.2.0) come in several versions: hypso only, with shaded relief, with relief and water, with drainages, and with relief, water, drains and ocean bottom. — [Natural Earth 10m cross-blend hypso](https://www.naturalearthdata.com/downloads/10m-raster-data/10m-cross-blend-hypso/); [shadedrelief.com hypso](https://www.shadedrelief.com/hypso/hypso.html)
- The draft Natural Earth 6.0 offers Natural Earth 2 and Cross-Blended Hypso with "Flat Ocean" or "Ocean Bottom" options as 32,400 x 16,200 px GeoTIFFs, plus Gray Earth Light in "Lighter shallows"/"Darker shallows" versions. — [Preliminary Natural Earth 6.0](http://shadedrelief.com/ne-draft/)
- **NASA Blue Marble Next Generation:** monthly composites for 2004 at 500 m/pixel, in Base, Base+Topography, and Base+Topography+Bathymetry variants. The credit is "NASA Earth Observatory". Deep ocean isn't in the source data and is a uniform blue, "so coastal-to-deep-ocean transitions may look unnatural". — [NASA Blue Marble NG](https://science.nasa.gov/earth/earth-observatory/blue-marble-next-generation/)
- BMNG comes at 15, 60 and 240 arc-seconds (~500 m, 2 km, 8 km) in Plate Carrée/WGS84. The 500 m data is split into 8 tiles of 21600x21600 PNG; the full raw files are 3x86400x43200 bytes, with `world`, `world.topo` and `world.topo.bathy` prefixes. — [BMNG readme PDF](https://eoimages.gsfc.nasa.gov/images/imagerecords/74000/74218/readme.pdf)
- NASA material is not copyrighted unless noted. For commercial use it must not imply NASA endorsement. — [Wikimedia Commons BMNG file page](https://commons.wikimedia.org/wiki/File:Blue_Marble_-_2005_(Blue_Marble-_Next_Generation)_(8245544980).jpg); [Meta-Wiki NASA images](https://meta.wikimedia.org/wiki/Wikilegal/NASA_images)
- **ETOPO 2022 (15 arc-second, ~450 m, land+ocean):** NOAA waives rights worldwide under CC0-1.0. It is usable "for all private, academic, or commercial purposes", except navigation. The suggested (not required) citation is NOAA NCEI 2022, doi:10.25921/fd45-gt74. — [NOAA metadata](https://www.ncei.noaa.gov/access/metadata/landing-page/bin/iso?id=gov.noaa.ngdc.mgg.dem%3Aetopo_2022); [ETOPO 2022 User Guide](https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/docs/1.2%20ETOPO%202022%20User%20Guide.pdf)
- **GEBCO grid (15 arc-second bathymetry+land):** public domain and free of charge. Users may "commercially exploit The GEBCO Grid ... including it in their own product". You must acknowledge the source and must not imply GEBCO/IHO/IOC endorsement. Not for navigation. Citation format: "GEBCO Compilation Group (2025) GEBCO 2025 Grid (doi:10.5285/37c52e96-24ea-67ce-e063-7086abc05f29)". — [GEBCO_2025 Grid](https://www.gebco.net/data-products-gridded-bathymetry-data/gebco2025-grid)
- GEBCO lists GEBCO_2025 under historical datasets. A third-party site says a GEBCO_2026 grid exists (DOI 10.5285/4f68d5c7-45eb-f999-e063-7086abc036fa). This is unverified on gebco.net. — [GEBCO historical datasets](https://www.gebco.net/data-products/historical-data-sets); [geoscience-central](https://www.geoscience-central.com/databases/gebco)
- **Copernicus DEM GLO-30 (30 m land DEM):** the "Licence for the use of the Copernicus WorldDEM-30" is free and worldwide, for reproduction, distribution and adaptation. For modified data the required notice is: "produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved". Commercial use is confirmed only by secondary sources. — [Copernicus Data Space COP-DEM](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM); [licence PDF](https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM/resources/license/License-COPDEM-30.pdf); [Hugging Face derivative summary](https://huggingface.co/datasets/Emulated-Inc/copernicus-dem-glo30-tiles)
- **Raw Copernicus Sentinel-2 data:** "free, full and open access" under EU law, allowing reproduction, distribution, communication to the public and adaptation. For modified data the notice is "Contains modified Copernicus Sentinel data [Year]". The official notice lists no non-commercial restriction. — [EC Sentinel data legal notice](https://sentinels.copernicus.eu/documents/247904/690755/Sentinel_Data_Legal_Notice); [CDS Sentinel licence](https://cds.climate.copernicus.eu/licences/ec-sentinel)
- **EOX Sentinel-2 cloudless (s2maps):** the 2016 release is CC BY 4.0, so commercial use is OK with attribution. Its credit line is "Sentinel-2 cloudless - https://s2maps.eu by EOX IT Services GmbH (Contains modified Copernicus Sentinel data 2016 & 2017)". The 2018 through 2024 releases are CC BY-NC-SA 4.0 (non-commercial), and commercial use needs the paid "EOX Commercial Attribution-RestrictedUse 1.1 License". — [EOX 2016 tiles post](https://eox.at/2017/03/sentinel-2-cloudless-original-tiles-available/); [EOX S2 cloudless 2021](https://eox.at/2022/05/sentinel-2-cloudless-2021/); [EOX S2 cloudless 2024](https://eox.at/2025/03/sentinel-2-cloudless-2024/); [s2maps](https://s2maps.com/)
  - Conflict: the 2017 EOX post fetched directly names CC BY-SA 4.0 (not CC BY 4.0) for the original 2016 tiles. Treat the 2016 data as **attribution + share-alike** to be safe, and check https://s2maps.eu/#license before use.
- **Mapzen/Tilezen Terrain Tiles (AWS, terrarium PNG, z0-15):** no single licence. Each source's own terms apply, per joerd `attribution.md`, and use "for either analysis or display requires attribution". The Europe source is Copernicus EU-DEM, the UK source is © Environment Agency 2015, and the global sources are SRTM, GMTED2010 and ETOPO1. Elevation = (R*256 + G + B/256) - 32768 m. — [AWS registry](https://registry.opendata.aws/terrain-tiles/); [open-data-registry yaml](https://github.com/awslabs/open-data-registry/blob/main/datasets/terrain-tiles.yaml); [QGroundControl attribution](https://api.qgroundcontrol.com/master/classTerrariumElevationProvider.html)
- **Esri World Imagery:** licensed under the Esri Master License Agreement. The general Esri site terms allow use "solely for your own internal purposes, or for your own noncommercial external purposes unless otherwise specified" and grant no rights to third-party content. The required credit is "Sources: Esri, DigitalGlobe, GeoEye, i-cubed, USDA FSA, USGS, AEX, Getmapping, Aerogrid, IGN, IGP, swisstopo, and the GIS User Community". — [Esri media terms](https://www.esri.com/en-us/legal/terms/media); [Esri citation KB](https://support.esri.com/en-us/knowledge-base/what-is-the-correct-way-to-cite-an-arcgis-online-basema-000012040); [World Imagery item](https://www.arcgis.com/home/item.html?id=10df2279f9684e4a9f6a7f08febac2a9)
- BlenderGIS's built-in basemap sources are Google, OpenStreetMap and Bing. Google and Bing imagery carry their own commercial restrictions, so don't use them for a monetised video. — [BlenderGIS Quick start](https://github.com/domlysz/BlenderGIS/wiki/Quick-start)

### Inferences
- **Resolution budget per shot.** At 1080 px wide:
  - A North Atlantic frame (Scotland to Newfoundland, ~3,500 km) is ~3 km/px, so BMNG 500 m, ETOPO 2022 and GEBCO 450 m are more than enough.
  - A Channel-wide frame (~150 km) is ~140 m/px. BMNG 500 m would be upsampled ~3.5x and look soft, so it needs Sentinel-2 (10 m) colour and Copernicus GLO-30 relief.
  - A Wimereux/Kent coastline frame (~20-30 km) is ~20-30 m/px. GLO-30 is at its limit and Sentinel-2 10 m is comfortable.
- **Recommended commercial-safe stack.**
  - Continent scale: BMNG `world.topo.bathy` (or Natural Earth cross-blended hypso + ocean bottom) with a GEBCO/ETOPO hillshade on top.
  - Coast scale: a Sentinel-2 L2A scene composite you build yourself (credit "Contains modified Copernicus Sentinel data 20xx"), or EOX 2016 (CC BY/BY-SA), with a GLO-30 hillshade and GEBCO bathymetry for the sea.
- **WWII accuracy caveat.** All of this imagery shows the modern coastline and land cover (towns, ports). For 1940, a desaturated/stylised treatment is more honest than "satellite" colour.
- **Combined credit card** for the description or end card: NASA Earth Observatory (Blue Marble); GEBCO Compilation Group (2025) GEBCO 2025 Grid; Contains modified Copernicus Sentinel data [year]; produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved. Natural Earth needs no credit. Per the licence, the Copernicus DEM notice must be shown to the public, so put it in the video description at minimum.

### Gaps
- **NASA Black Marble:** I didn't verify its licence page. It's likely the same NASA no-copyright policy with a NASA Earth Observatory credit, but that is not confirmed. It's also of limited use for a 1940s blackout-era story, and modern city lights would be anachronistic.
- **Copernicus GLO-30 commercial use:** I did not read the official EULA PDF text myself. The confirmation is from secondary summaries.
- **SRTM:** no licence page was fetched. It is generally US-government public domain, but that is unverified here. GLO-30 supersedes it for Europe anyway.
- **GEBCO_2026:** existence and DOI were seen on a third-party site only.

## 2. Techniques: hillshade, hypsometric tint, Blender relief, texture shading, water, zoom

### Takeaway
The proven cartographic recipe has three layers:
1. Texture shading or multidirectional hillshade as the base.
2. Cross-blended hypsometric tint, or satellite colour, multiplied over it.
3. A separate bathymetry gradient with lightened shallows.

GDAL `gdaldem` does the basic layers headless. Blender (Cycles) relief rendering per Daniel Huffman gives the most "real" look and is fully scriptable. Smooth zoom works best from pre-rendered rasters at 2-3 scales that you crossfade, rather than live tiles.

### Cited Findings
- **`gdaldem hillshade` options:**
  - `-multidirectional` combines azimuths 225°, 270°, 315° and 360°.
  - `-combined` combines slope and oblique shading.
  - `-igor` (GDAL 3.0+) "minimizes effects on other map features beneath" and cannot be used with `-alt`. These three styles are mutually exclusive.
  - `-z` sets vertical exaggeration.
  - `-s` sets the vertical/horizontal unit ratio. Since GDAL 3.11 the ratio is auto-derived from the CRS if no scale is given, and `-xscale`/`-yscale` were added.
  
  — [gdal.org gdaldem](https://gdal.org/en/stable/programs/gdaldem.html)
- **`gdaldem color-relief`:** the colour file has `elevation R G B [A]` lines, an `nv` keyword for nodata, percentage elevations, and named colours or GMT `.cpt` support. `-alpha` adds alpha; `-nearest_color_entry` and `-exact_color_entry` give stepped colours. — [gdal.org gdaldem](https://gdal.org/en/stable/programs/gdaldem.html)
- Igor's hillshade was proposed for GDAL because it gives a "softer hillshade" that "doesn't alter (darken) flatlands". — [GDAL issue #1330](https://github.com/OSGeo/gdal/issues/1330)
- **Multidirectional hillshade** shows "more detail ... in areas typically affected by oversaturation and deep shadows". — [Esri hillshade function doc](https://gcfh.design.gatech.edu/arcgis/help/en/portal/11.5/use/hillshade-function.htm)
- **Cross-blended hypsometric tints** (Patterson & Jenny 2011) vary lowland colour by environment (Sahara dusty brown, boreal green, etc.) and are "most effective on maps when combined with shaded relief". — [shadedrelief.com hypso](https://www.shadedrelief.com/hypso/hypso.html); [Cartographic Perspectives 69](https://cartographicperspectives.org/index.php/journal/article/download/cp69-patterson-jenny/html?inline=1)
- **Patterson's zoom-dependent styling plan:** at the smallest scales, a lightened Natural Earth II with bathymetry. "With increasing scale the Natural Earth II textures and bathymetry will transition with each successive zoom level to pale beige shaded relief and flat blue water." Some cross-blend versions show shallow water as very light blue. — [Patterson, Creating Natural Earth map data](https://www.shadedrelief.com/new_zealand/natural_earth_nzcs.pdf); [Introducing Natural Earth Data](https://shadedrelief.com/borsa/natural_earth_paper.pdf)
- **Texture shading** (Leland Brown, NACIS 2010) applies a fractional Laplacian filter to the DEM and shows drainage and ridge structure. Patterson recommends blending it with shaded relief rather than using it alone. Open implementations:
  - rayshader (R) `texture_shade(heightmap, detail=0.5, contrast=1, brightness=0, ...)`
  - Brown's C source (`texture`, `texture_image`), which builds with gcc.
  
  — [Brown paper](https://mountaincartography.icaci.org/activities/workshops/banff_canada/papers/brown.pdf); [Patterson paper](https://mountaincartography.icaci.org/activities/workshops/banff_canada/papers/patterson.pdf); [rayshader texture_shade](https://www.rayshader.com/reference/texture_shade.html); [shadedrelief texture shading](https://www.shadedrelief.com/texture_shading/); [GMT forum](https://forum.generic-mapping-tools.org/t/tweaking-illumination-shading/1511)
- A layer stack proposed in Nov 2026: texture shading at the bottom, multidirectional hillshade over it, DEM colours on top. — [uw-cryo issue #49](https://github.com/uw-cryo/stereopipeline-quickstart/issues/49)
- **Daniel Huffman's "Creating Shaded Relief in Blender"** (text tutorial, 2017, updated 27 Nov 2023):
  - Uses Cycles ray tracing on a DEM-displaced plane, which he likens to photographing a plaster terrain model from overhead.
  - Tip: set nodata areas to 0 so they read as low ground and cast no shadow.
  
  — [Huffman 2017/2023 tutorial](https://somethingaboutmaps.wordpress.com/2017/11/16/creating-shaded-relief-in-blender/); [Huffman paper](https://carto.geogr.msu.ru/cmc/activities/workshops/banff_canada/papers/huffman.pdf)
- Related Blender colouring tutorials: Morgan Hite's BlenderGIS method, and Peter Atwood's colouring of shaded relief in Blender. — [Hite](https://wanderingcartographer.wordpress.com/2019/11/08/making-shaded-relief-with-blendergis-2019/); [Atwood](https://peteratwoodprojects.wordpress.com/shading-relief-maps-in-blender/)
- **Huffman's "Terrain in Photoshop: Layer by Layer"** covers manual layer blending of relief types. — [somethingaboutmaps 2016](https://somethingaboutmaps.wordpress.com/2016/10/03/terrain-in-photoshop/)

### Inferences (practical recipe; derived, not sourced)
1. **Crop first.** On 16 GB RAM, never load the full 86400x43200 BMNG. Crop with `gdal_translate -projwin` / `gdalwarp -te` to the AOI, then reproject to a conformal projection such as `EPSG:3035` or a custom Lambert/Transverse Mercator centred on the Channel.
2. **Relief.** `gdaldem hillshade -multidirectional -z 2..4` on GLO-30 (land) and GEBCO (sea). Optionally add a texture shade. Combine as multiply/soft-light in numpy, Pillow or ImageMagick.
3. **Colour.** Satellite RGB (BMNG or Sentinel-2) multiplied by the hillshade at ~40-60% opacity. Alternatively, gdaldem color-relief with a cross-blended palette for the "painted" look.
4. **Sea.** Generate the depth gradient with gdaldem color-relief on GEBCO: pale turquoise at 0 to -20 m, mid blue to -200 m (shelf edge), deep navy below. Add a subtle sea-floor hillshade at low opacity. For coast foam/shallow-water glow, buffer the coastline (from the DEM's 0 m contour or the Natural Earth/OSM coastline), blur it, and add it as a light band.
5. **Atmosphere.** Add a vignette, light grain, and slowly drifting cloud layers (Perlin noise or a cropped BMNG cloud texture) for depth at continent scale.
6. **Zoom.** Pre-render 3 GeoTIFF/PNG mosaics in the same projection:
   - L0: North Atlantic, ~3 km/px
   - L1: Channel, ~150 m/px
   - L2: Wimereux–Dover, ~15-25 m/px
   
   Each should be 3-6x larger than the frame on its zoom range. Use exponential (log-scale) zoom interpolation, `scale = s0 * (s1/s0)^t`, and crossfade between levels where their m/px match. This mirrors Patterson's level-dependent styling and avoids streaming tiles. An XYZ pyramid (`gdal2tiles`) only helps if you render through a tile engine such as MapLibre.

### Gaps
- No source measured render times or memory for these steps on an M4. Everything above is a design, not a benchmark.
- I found no authoritative tutorial specifically on "coastal foam" rendering. The buffer+blur method is my inference.

## 3. Tools and repos for headless, deterministic rendering on a Mac M4 16GB

### Takeaway
- **GDAL CLI + Python** (rasterio/numpy) for data preparation and 2D compositing is the core: deterministic and offline.
- **Blender** (`blender -b -P script.py`) with BlenderGIS or Huffman's method for true 3D/2.5D tilt shots.
- **MapLibre GL JS in headless Chrome** (Puppeteer/Remotion) for 3D terrain with `pitch`. MapLibre Native (Node) can render flat hillshade but has no 3D terrain.

### Cited Findings
- **BlenderGIS** (domlysz) has ~9.6k stars and 1.5k forks. It imports georeferenced rasters as basemap on a plane or on a mesh, displays web maps, and fetches SRTM via OpenTopography (API key required). Its web basemap sources are Google, OSM and Bing. — [BlenderGIS repo](https://github.com/domlysz/BlenderGIS); [Import georef raster wiki](https://github.com/domlysz/BlenderGIS/wiki/Import-georef-raster); [Quick start](https://github.com/domlysz/BlenderGIS/wiki/Quick-start)
- An unofficial site claims BlenderGIS v2.2.15 supports the Blender 4.x/5.x API. This is unverified. — [blendergis.com](https://blendergis.com/)
- **MapLibre Native Node** (`@maplibre/maplibre-gl-native`) renders styles headlessly to pixel buffers. Hillshade and colour-relief layers work, but "MapLibre Native does not yet" support 3D terrain (maplibre-native#252). For pitched 3D terrain you must run GL JS in a headless browser. — [maplibre-compose issue #1772](https://github.com/maplibre/maplibre-compose/issues/1772); [DeepWiki maplibre-native Node](https://deepwiki.com/maplibre/maplibre-native/4.3-node.js-integration)
- MapLibre Native has no hillshade `resampling` property, and a fork PR (Nov 2026) fixes hillshade seams and bugs that give white images. — [dave/maplibre-native PR #5](https://github.com/dave/maplibre-native/pull/5)
- The MapLibre GL JS 3D Terrain example uses a raster-dem source for terrain plus hillshade, at pitch 70 (maplibre-gl 6.16.0 in the example). Terrarium-encoded AWS terrain tiles plug in directly as raster-dem with no API key. — [MapLibre 3D terrain example](https://maplibre.org/maplibre-gl-js/docs/examples/3d-terrain/); [AWS Terrain Tiles summary](https://geodataviewer.com/datasets/dem/aws-elevation-tiles/)
- Still-image render APIs also exist in maplibre-native-ffi (C ABI), Go bindings and a Rust crate (`render_static`). — [maplibre-native-ffi still image](https://maplibre.org/maplibre-native-ffi/guides/render-a-static-image/); [Rust crate](https://crates.io/crates/maplibre_native)
- **rayshader** (R) does 2D/3D terrain mapping, including texture shading. — [rayshader](https://github.com/tylermorganwall/rayshader)
- GDAL hillshade tutorial repo: [clhenrick/gdal_hillshade_tutorial](https://github.com/clhenrick/gdal_hillshade_tutorial)

### Inferences
- **Determinism.** GDAL, numpy compositing and Blender Cycles with a fixed seed and sample count are deterministic offline. MapLibre GL JS in Chrome can load tiles asynchronously, so you must wait for the `idle` event per frame. Tile fetching also needs the internet unless you serve a local MBTiles/PMTiles. For a fully offline pipeline, the 2D path (pre-rendered rasters + Remotion/ffmpeg camera) is the most reliable.
- **Fit with this repo's setup.**
  - Remotion and headless Chrome are already in use (`video/`), and ffmpeg is installed via npm.
  - A 2D zoom over large pre-rendered PNGs fits Remotion's `<Img>` + `interpolate`. Remotion caps very large images by browser texture limits, so keep each level ≤ ~8-16k px per side; this is unverified.
  - The project memory notes the user's "one render at a time" constraint (3 parallel Chrome renders crashed the 16 GB Mac). Blender Cycles on M4 uses Metal GPU, so render Blender stills or sequences alone.
- **deck.gl/pydeck, datashader, Earth Engine.** Not researched in depth. Earth Engine needs an account and online access, so it is not offline. datashader is meant for point/vector aggregation and adds little for imagery.

### Gaps
- I did not verify GitHub star counts for GDAL, rasterio, rio-tiler, QGIS, deck.gl or rayshader in this session.
- I did not check Blender 4.x/5.x compatibility of BlenderGIS on the official release page.
- I found no source on frame-capture benchmarks for MapLibre + Puppeteer.

## 4. WWII/history documentary map styles: what makes them look good

### Takeaway
Big history channels mostly combine a simplified base map (Natural Earth or NASA "whole world" relief, flat or muted seas) built in Photoshop with After Effects animation of armies and arrows. Some use satellite-style imagery (Earthstar/GeoLayers 3), and 3D shots are done in Blender or Unreal. I found no primary source naming Kings and Generals' own tools.

### Cited Findings
- **Oversimplified:** NASA "Whole World Land and Oceans" base, Photoshop art, After Effects animation. **Invicta:** likely Natural Earth 1 with a plain single-colour sea "so labels stand out". **History Marsh:** Photoshop + After Effects for battle maps and army moves. Epic History TV and Kings and Generals are assumed similar, with no direct source. **The Military Show:** satellite-style imagery, crediting Map Tyler, OpenStreetMap and GeoLayers 3, with Earthstar Geographics watermarks. **Henry Stewart History / Heroes of Bronze:** Blender 3D maps. **Yanhob:** Unreal. — [readray/lilys "How History Animators Make Their Maps"](https://readray.ai/en/notes/map-animation-20260119/history-animators-maps). This is a secondary summary of a YouTube video; the claims are the narrator's guesses.
- Kings and Generals is said to be a team effort: one person does maps, another 3D, another the edit. The map work is done as separate After Effects comps per story segment, with the final edit in Premiere. — [Adobe Community thread](https://community.adobe.com/t5/after-effects-discussions/how-to-edit-like-kings-and-generals-youtube-channel/td-p/13068327)
- The techniques named are: simplified base maps (uniform colours, no urban areas), a flat sea colour for label legibility, satellite imagery for realism, illustrated backgrounds, layered animation of units, 3D terrain shots, and footage overlays. — [readray/lilys summary](https://readray.ai/en/notes/map-animation-20260119/history-animators-maps)
- Earthstar Geographics imagery (seen as watermarks) is a commercial licensed product, not a free source. — same source

### Inferences
- **Vintage WWII chart look.**
  - Desaturate the relief and multiply it onto a scanned-paper texture. Use public-domain paper scans or generated noise.
  - Draw contour lines from GEBCO depths (`gdal_contour -i 20`) for Admiralty-chart bathymetry lines. Use thin sepia coastlines and a graticule with degree labels.
  - Use period-style serif or condensed labels. Pick Google/OFL fonts and check Vietnamese diacritics per this repo's caption-font lesson.
  - Red/blue unit arrows that draw on progressively.
  
  These traits are recognisable from British Admiralty charts and "Why We Fight" (US government work, likely public domain). No source was fetched for those styles specifically.
- **Retention for a 9:16 Short.** Per the repo rules, keep the frame changing every 2-3 s by combining the continuous zoom with arrow and label beats. A flat sea and a bounded label set keep the map readable at phone size.

### Gaps
- I found no primary source (interview, FAQ) from Kings and Generals, Historigraph or Epic History on their exact tools or data.
- I did not research the "Why We Fight" (Capra/Disney maps) style or its public-domain status in this session.
