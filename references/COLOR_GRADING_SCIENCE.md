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
