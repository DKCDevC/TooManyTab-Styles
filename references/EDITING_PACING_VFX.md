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
