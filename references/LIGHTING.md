# Lighting Reference — TooManyTabs Style

Measured frame-by-frame from `ref 2` (Hit) vs. `ref 1` (Flop) across all 30 fps frames.

---

## 1. Hit vs. Flop Measured Lighting Metrics

| Metric | `ref 2` (Hit) | `ref 1` (Flop) | Target Range |
| :--- | :---: | :---: | :---: |
| **Luma Percentiles (`p10 / p50 / p90`)** | **`108.7 / 144.3 / 173.8`** | `34.4 / 64.7 / 119.3` | **`~95–115 / 135–160 / 170–195`** |
| **Mean Brightness (`0–255`)** | **`163.0`** | `90.5` | **`135–175 / 255`** |
| **Perceptual Lightness (`CIELAB L*`)** | **`59.9 / 100`** | `31.9 / 100` | **`55–68 / 100`** |
| **Shadow Crush (`luma < 20`)** | **`0.03%`** | `4.48%` (`149×` worse) | **`< 0.5%`** |
| **Highlight Clip (`luma > 235`)** | **`1.07%`** | `0.84%` | **`< 2.0%`** |
| **Corner Vignette Falloff** | **`10.0%`** (`corner/center = 0.90`) | `35.8%` (`corner/center = 0.64`) | **`8–15%`** |

---

## 2. Key Light & Shadow Direction

- **Consistent Top-Left Virtual Sun (`~315°` azimuth):**
  - 3D satellite relief hillshade is lit from top-left.
  - Isometric 3D miniatures (dams, red-roofed village houses at `ref 2: 73.3 s`) cast grounded soft shadows toward the **bottom-right**.
  - Glossy UI/particle elements (water droplets at `53.3 s`) place specular highlights at **top-left**.
  - 2D pill-bodied characters place white eye specular dots at **top-left** and cast soft Gaussian drop shadows slightly down-right.

---

## 3. 2D Cutaway Lighting Grammar

- **High-Key Daylight Exteriors (Hit Pattern):**
  - Use airy sky gradients (`#CADBDE` -> soft white horizon) and sunlit foreground planes so mobile viewers can read expressions effortlessly even in bright daylight.
  - Apply only a subtle **`8–15%`** soft corner vignette to focus the eye without darkening the frame.
- **Avoid Low-Key Dim Interiors (Flop Pattern):**
  - `ref 1`'s dark brick mint room (`40–48 s`, flickering candles + `35.8%` tunnel vignette) crushed blacks and dropped perceptual lightness to `L* ~32`, looking muddy on phone screens.

---

## 4. Rules (Lighting)
- **ALWAYS** match lighting to the selected Visual Mode (see [COLOR_GRADING_SCIENCE.md](COLOR_GRADING_SCIENCE.md) Section 5): **Mode A Daylight** (`L* 55–68`, `< 0.5%` crush, `8–15%` vignette), **Mode B Moody Glow** (`L* 28–36`, `≤ 1.3%` crush, `≤ 38.5%` vignette with glowing accents), or **Mode C Vintage Parchment** (`L* 38–56`, `30–35%` vignette).
- **ALWAYS** maintain a unified top-left (`~315°`) key light across terrain, 3D miniatures, particles, and 2D characters.
- **NEVER** crush shadows (`> 2%`) or create muddy unmotivated dark interiors with no bright focal contrast (`ref 1` Flop mint room mistake).
