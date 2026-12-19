# Editing, Pacing & Visual Effects (VFX) Reference — TooManyTabs Style

Measured frame-by-frame from `ref 2` (Hit) vs. `ref 1` (Flop) using MAD cut detection, optical flow, Laplacian sharpness curves, and full-res VFX frame inspection.

---

## 1. Editing & Pacing Grammar

| Metric | `ref 2` (Hit) | `ref 1` (Flop) | Target Range |
| :--- | :---: | :---: | :---: |
| **Single-Frame Hard Cuts** | **2** (`18.77 s`, `48.37 s` — exiting 2D cutaways) | 1 (`48.27 s`) | **`1–3` hard cuts** (strictly *exiting* 2D cutaways) |
| **Smooth Cutaway Entries** | **3 crossfades** (`7–10` frames / `0.23–0.33 s`) | 2 dissolves | **`7–10` frames (`0.23–0.33 s`)** *into* 2D cutaways |
| **Major Visual Motion Bursts** | Every `4.34 s` (max static gap `4.70 s`) | Every `3.37 s` (but `34 s` flat middle) | **Every `2.5–4.5 s`** |
| **Caption Micro-Beat** | Every **`0.84 s`** (`109` chunks) | None (`0`) | **Every `0.70–1.00 s`** |
| **Graphic / Counter Beats** | Every **`1.5–2.5 s`** (`4` rolling counters + `×2`) | Sparse (`1` counter) | **`3–5` rolling counters / Short** |

- **Asymmetric Cutaway Rhythm:** Soft-dissolve (`7–10` frames) *into* a 2D character cutaway so it feels natural, then **hard-cut on a single frame** *out* of the cutaway back onto the moving map for crisp comedic punch.

---

## 2. VFX Stack (Verified Frame-by-Frame)

1. **Controlled Radial Motion-Blur Whip-Zooms:**
   - `ref 2` fires **19 motion-blur bursts** (`0.3–1.1 s` each) where Laplacian sharpness drops from median `1014.6` down to **`95–260`** (strong sense of speed while terrain landmarks remain readable).
   - **Use true radial zoom blur (sharp center + streaked edges)** rather than flat global CSS `filter: blur()`. Keep opening momentum high (`opening_mad_f0_f5 ≥ 5.5`, target `≥ 9.0`) and `flow_moving_pct ≥ 48%`.
   - `ref 1` over-blurs down to sharpness **`6.3–15.9`**, creating disorienting smears. Keep minimum sharpness **`≥ 90`**.
2. **VHS Rewind Time-Jump Overlay (`ref 2: 10.9–11.8 s`):**
   - Thin horizontal white tracking lines + `1–3 px` horizontal scanline displacement jitter + mild desaturation.
   - **Z-order rule:** Always composite burned-in captions **ABOVE** the VHS distortion layer so text stays razor-sharp.
3. **Luminous Map Polygons, 3D Miniatures & Vector Flag Masks:**
   - Reveal featured countries/states at **`0.50 s`** with **real vector-clipped flag masks** (single stretched flag, never tiled duplicates or overlapping HTML pills) + **`2–3 px` crisp white outer stroke** + soft drop shadow.
   - Use **seamless full-bleed map layers** (WebGL MapLibre GL JS 3D or clean opacity-faded tile pyramids) — **NEVER** use radial-gradient masked JPEG tiles that create blurry outer frames.
   - Anchor **3D isometric miniatures** (dams, red-roofed village houses, schools, ferries, planes) with `315°` shadows onto key coordinates, and offset alert banners (`BORDER CLOSED`, `CHECKPOINT`) cleanly *above* borders so they never hide featured enclaves.
4. **Atmospheric & Weather Wipes:**
   - Directional motion-blurred semi-transparent cloud/storm sweep (`ref 2: 33.5–35.0 s`).
   - Procedural frost/snow desaturation alpha wipe (`72–74 s`) + feathered white mist/spray puffs at water impact points (`73.3 s`).
5. **Diegetic UI & Particle VFX:**
   - **Liquid-fill / thematic typography (`53–55 s`):** Animated wavy blue water level *inside* rolling percentage numerals (`20% -> 60%`).
   - **3D glossy flow particles** (droplets at `52–55 s`), **pulsing red `!` warning badges** (`40–43 s`), and **arcing foreground motion** (jumping fish at `84–85 s`).
6. **Continuous Idle Micro-VFX:**
   - Even when the camera is locked (`97–99%` still), characters, companion animals, and background water/clouds remain **`90–99%` frame-active** (subtle breathing bob, blinks, lip-sync, drifting clouds, rippling water).

---

## 3. Rules (Editing, Pacing & VFX)
- **ALWAYS** crossfade (`7–10` frames) *into* 2D cutaways and **hard-cut** *out* back to the moving map.
- **ALWAYS** composite captions above VHS/weather VFX layers, and pair map focal fills with `2–3 px` white strokes or `8–12 px` soft bloom.
- **ALWAYS** keep whip-zoom radial blur controlled (`0.3–1.1 s`, min sharpness `≥ 90`) and idle character/environment motion `≥ 90%` active.
- **NEVER** over-blur transitions into unreadable smears (`sharpness < 30`) or let `> 5 s` pass without a visual/graphic/caption beat.

---

## 4. Ref #2 (Japan Electricity) Signature Techniques

Measured from `Why Half of Japan Runs on Different Electricity.mp4` (`H:\Video\japan_ref_analysis.md`) — expand the visual toolkit beyond Ref #1's desert template:

1. **Sustained `1.0 s` Opening Motion (`f0–f30`):**
   - `f0` opens already mid-zoom (`luma 52.5`), keeping per-frame `MAD` at **`7.1–10.0`** through `1.00 s` (`f0→f5 MAD = 14.11`), lifting brightness **`+46%` (`52.5 → 76.7`)** while opening narration starts at `0.00 s`.
2. **On-Map Recurring Characters (Hook & Callback):**
   - Stand two recurring pill-bodied characters (`50` orange-hat vs. `60` blue-hat) **directly on the satellite map** at `5 s` (Hook) and bring the exact same pair back at `95 s` (Callback), shooting arcs or holding symbols without leaving the map.
3. **Cross-Continent Whip-Pan (`30 s`):**
   - Connect origin & destination countries (e.g., Germany → Japan) with a full-frame directional motion-blur swipe instead of cutting.
4. **Same-Set Era Morph Cutaway (`7.5–8.5 s` Exception):**
   - Longer dual-character cutaways (`7.5 s` brick factory with diagonal sun shafts + spinning copper wheel + waving flag; `8.5 s` Parliament courtroom) work WITHOUT hurting retention **ONLY when the environment actively morphs every `~3.5 s`** — e.g., `1939` rich warm wood courtroom transforming at `58.1 s` into `1945` bombed olive-grey (wall cracks, boarded windows, swinging naked bulb) while characters hold the same signs (`50 Hz / 60 Hz`).
5. **Spotlight Crowd-Dot Infographic (`82.9–88.3 s`):**
   - Darken the entire map to **`L* 14.0`**, trace the focal region (`Tokyo/Kanto`) in glowing gold, and pack **`~26` crisp white human silhouettes** inside the outline under the hero number (`40 million+`).
6. **Mode B Static Split-Map Allowance:**
   - When two glowing territories/grids face off with moving lightning arcs, waves, or pulses, **`flow_moving_pct`** may sit as low as **`27–30%`** (`Ref #2: 28.7%`) — crisp static framing (`Laplacian sharpness median 2143.5`) maximizes glowing-line readability.

---

## 5. Ref #3 (Houston Port City) Signature Pure-Code Elements

Verified across all **3,041 frames** (`H:\Video\port_city_ref_analysis.md`):

1. **Crisp `2–4 px` Dark Vector Outlines (`#231f20`):** All 2D cutaway characters, ships, houses, stilt pilings, cotton bales, umbrellas, and on-map miniatures use clean dark espresso outlines + soft drop shadows for sticker-like separation over textured satellite & parchment maps (`Laplacian median 1133.5`).
2. **Dual Symmetrical Engineering Cross-Sections:**
   - *Storm Surge (`48.2–54.1 s`, `L* 26–34`):* dark angled rain, rising storm water crossing dashed `10.5 ft / 3.2 m` ruler.
   - *Seawall Rebuild (`59.9–68.1 s`, `L* 62.1`):* **same exact soil-strata cross-section** (3–4 curved earth bands + random pebble dots) flipped to sunny blue sky with concrete seawall (`17.0 ft / 5.2 m`), riprap boulders, jacked-up stilt houses, and sand-pumping pipes.
3. **Dual-Unit Rotated Route & Elevation Labels:** Yellow bold imperial primary + smaller white metric line (`41 mi / 66 km`, `80 mi / 130 km`, `50 mi / 80 km`, `21 ft / 6.4 m`) aligned parallel to white distance strokes.
4. **Golden Urban-Grid Bloom & Spark Telegraph:** Radiating gold road network under skyscraper clusters (`t_05.00s`), plus a motion-trailed yellow spark flying from Washington (President Wilson pressing red button) to Houston (cannon smoke puff at `t_88.00s`).
5. **Barrier-Island Casualty Row (`6,000+`):** `~20` white/red torso person icons lined tightly along the island shore (`t_56.00s`) + **4 crisp hard cuts** (`16.53, 43.93, 54.13, 68.10 s`) framing every historical/cutaway chapter.

---

## 6. Pure-Code Vintage Parchment Map Recipe (Optional — Mode C)

Use this **5-layer Remotion / SVG / CSS stack** whenever a scene flashes back to `1880s–1940s` history (verified against Ref #2 `1890s` & Ref #3 `1880–1914` frames — hits `L* 51–56`, `Sat 66–84`, `vignette 30–35%`, `crush < 0.1%`):

1. **Base Satellite Map Layer (CSS Filter):**
   - Keep full-bleed MapLibre/satellite relief tiles underneath so real topography remains readable:
     ```css
     filter: sepia(0.58) saturate(0.42) brightness(1.06) contrast(0.92) hue-rotate(-8deg);
     ```
2. **Parchment Land & Muted Ocean Tint Overlay:**
   - Blend a warm paper tint (`#cbb693` at `opacity: 0.28`, `mixBlendMode: "multiply"` or `"color"` on land masks) so lush green satellite land shifts into aged tan (`#b79f79`–`#9a8665`).
   - Tint ocean/water polygons to dusty slate-blue (`#516c7b`–`#465c67`, `opacity: 0.45–0.65`) — **never** bright modern cyan in historical arcs.
3. **Procedural Paper Grain Overlay (Pure SVG, Zero Image Assets):**
   ```tsx
   <svg style={{ position: "absolute", inset: 0, width: "100%", height: "100%", opacity: 0.16, mixBlendMode: "multiply", pointerEvents: "none" }}>
     <filter id="parchment-grain">
       <feTurbulence type="fractalNoise" baseFrequency="0.65" numOctaves="3" stitchTiles="stitch" />
       <feColorMatrix type="saturate" values="0.15" />
     </filter>
     <rect width="100%" height="100%" filter="url(#parchment-grain)" fill="#d6c4a0" />
   </svg>
   ```
4. **Ink Coastlines, Rivers & Period Year Stamps:**
   - Stroke key borders, bays, and rivers with thin sepia ink (`#3b2e22`, `1.2–2.0 px`, `opacity: 0.55–0.75`).
   - Render historical dates (`1890`, `1913`, `January 1901`, `1914`) in warm cream **vintage serif** (`#f6efd9`, `72–96 px` display, subtle dark drop shadow).
5. **Corner Vignette & Era Transitions:**
   - Radial vignette `rgba(28, 20, 12, 0)` from `45%` → `rgba(28, 20, 12, 0.42)` at `100%` (keeps center crisp while aging corners without crushing shadows).
   - **Into Vintage:** `0.25–0.35 s` VHS rewind *or* single-frame **hard cut** right after the hook question (`Ref #3: 16.53 s`).
   - **Back to Modern:** Crossfade (`0.3–0.5 s`) or whip-zoom directly back to full-saturation satellite tiles (`#0e3a5c` / `#238ed4`).
