# Color Grading & Color Science Reference — TooManyTabs Style

Measured frame-by-frame in RGB, HSV, and CIELAB (`L*`, `a*`, `b*`) from `ref 2` (Hit) vs. `ref 1` (Flop).

---

## 1. Technical Color Space & Encoding

- **Codec & Range (both refs):** `AV1 Main`, `yuv420p`, `tv` range, `bt709` transfer, `smpte170m` matrix, `bt470bg` primaries.
- **Pipeline 1 Export Standard:** `Rec. 709` (`bt709` primaries/transfer/matrix), `yuv420p`, full sRGB-calibrated SVG/MapLibre assets.

---

## 2. Global Color Science — Hit vs. Flop

| Metric | `ref 2` (Hit) | `ref 1` (Flop) | Target Range |
| :--- | :---: | :---: | :---: |
| **`CIELAB L*` (Lightness)** | **`59.9`** | `31.9` | **`55–68`** |
| **`CIELAB a*` (+Red / -Green)** | **`-0.76`** (neutral) | `-8.11` (heavy green cast) | **`-2.0 to +2.0`** |
| **`CIELAB b*` (+Yellow / -Blue)** | **`+12.78`** (sunlit warm) | `-0.53` (cool/flat) | **`+8.0 to +18.0`** |
| **Mean Saturation (`0–255`)** | **`90.3`** (`p90 = 140.1`) | `121.3` (`p90 = 174.7`) | **`85–115`** (`p90 = 135–165`) |
| **Hue Harmony** | **Complementary:** `76.9%` warm tan/sand (`20–60°`) vs. `14.9%` azure/cerulean (`180–220°`) | **Analogous swamp:** `61.7%` dark teal/cyan/forest (`140–220°`) | **70–80% neutral/warm ground vs. 10–20% complementary focal accent** |

---

## 3. Temporal Color Scripting (10-Second CIELAB Arc in `ref 2`)

Instead of a static flat grade, `ref 2` shifts color temperature and lightness to mirror story tension:

| Window | `L*` | `a*` | `b*` | Sat | Story Beat & Color Shift |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `0–10 s` | `57.5` | `+1.4` | **`+18.4`** | `90.7` | Warm sunlit desert establishes baseline |
| `10–20 s` | **`68.1`** | `-0.7` | `+9.7` | `60.8` | Bright airy 2D Cutaway #1 lifts energy |
| `20–50 s` | `58–61` | `-0.6` | `+9..+17` | `81–94` | Balanced map + flood disruption |
| `60–70 s` | **`50.2`** | `+0.4` | `+17.4` | **`114.2`** | **Twist 2 climax:** darkest `L*` & peak saturation (USSR red collapse) |
| `70–80 s` | `56.3` | `-1.3` | **`+4.1`** | `85.4` | **Crisis temperature drop:** `b*` plunges `-13.3` pts for winter freeze |
| `80–91 s` | **`70.3–74.6`** | **`-4.6`** | `+4.7..+8.2` | `87–91` | **Bright payoff:** highest `L*` sunlit turquoise beach resolution |

---

## 4. Rules (Color Grading & Science)
- **ALWAYS** build a complementary figure-ground split (~70–80% bright/warm neutral terrain vs. 10–20% saturated focal accent).
- **ALWAYS** script at least 2–3 intentional temporal color shifts: keep global **`a*` in `-2.5 to +2.5`** (apply warm land LUT for green forest/PNW maps), hold Twist 2 peak saturation **`≥ 95`** (use crisp crimson + soft atmospheric mist, never muddy grey storm wash), and balance blue-water endings with a warm sunlit sand/dock foreground (`25–35%` bottom) so **`Ending b* ≥ +2.0`**.
- **NEVER** allow a muddy dark-green/brown cast (`L* < 45` or `a* < -4.0`), a washed-out Twist 2 (`sat < 80`), or an icy cold blue ending (`b* < 0`).

---

## 5. Multi-Ref Color Modes (From Ref #2 — Japan Electricity)

Do **NOT** force Ref #1's desert luminance (`L* 55–68`) onto night, power-grid, or historical stories. Select the mode matching the subject while keeping `a*` neutral (`-2.5 to +2.5`):

| Color Mode | Best For | `CIELAB L*` | `a* / b*` | Saturation (`0–255`) | Vignette / Crush | Reference Anchor |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Mode A — High-Key Daylight** | Geography, lakes, towns, nature | **`55–68`** | `a* -2..+2`, `b* +8..+18` *(Ending `≥ +2.0`)* | `85–115` | `8–15%` / `< 0.5%` | Ref #1 *Giant Lake* (`L* 59.30`, `Sat 91.1`), *Whittier V2* (`L* 63.6`) |
| **Mode B — Moody Glow / Night Map** | Power grids, geopolitics, crisis, neon accents | **`28–36`** *(spotlight `14.0`)* | `a* -2..+1`, cool sea `b* ≈ -3.7` (`#0e3a5c`) | **`139–212`** *(orange vs. electric blue)* | **`≤ 38.5%`** / `≤ 1.3%` | Ref #2 *Japan Electricity* (`L* 34.85`, `P90 Sat 210.56`, `Edge 5.99%`) |
| **Mode C — Vintage Parchment & Era Morph** | `1890s` flashbacks & war-to-post-war cutaways | Parchment **`38–45`** · Sepia **`28–34`** | Warm wood → olive-grey shift | Parchment **`52–72`** · Morph **`87 → 66`** | Soft archival vignette | Ref #2 `1890` map (`18.4–38.4 s`) & `1939 → 1945` Diet morph (`54.7–63.2 s`) |

- **Universal Rule Across ALL Modes:** Maintain **high complementary contrast** (e.g., orange `50 Hz` East vs. electric-blue `60 Hz` West on dark ocean, OR tan desert vs. cerulean lake) and keep `a*` near neutral (`-2.5` to `+2.5`). Dark frames are ONLY valid in Mode B/C when glowing data accents or spotlights drive crisp readability (`Canny edge ≥ 5.0%`).
- **Mode C Quick Palette & Filter (Vintage Parchment):** Land `#b79f79` / `#9a8665`, ocean `#516c7b`, sepia ink `#3b2e22`, cream serif year `#f6efd9`; CSS base filter `sepia(0.58) saturate(0.42) brightness(1.06) contrast(0.92) hue-rotate(-8deg)` + procedural `feTurbulence` paper grain (`opacity 0.16`, `multiply`). Full 5-layer stack in [EDITING_PACING_VFX.md](EDITING_PACING_VFX.md) Section 6.
