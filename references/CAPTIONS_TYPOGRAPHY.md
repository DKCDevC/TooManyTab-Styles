# Captions & Typography Reference — TooManyTabs Style

Measured pixel-by-pixel from `ref 2` (Hit, `1080×1920`) vs. `ref 1` (Flop, `0` burned-in captions).

---

## 1. Locked Documentary Caption Spec (`ref 2` Standard)

| Property | Measured Value (`ref 2`) | Locked Rule |
| :--- | :---: | :--- |
| **Coverage** | `100%` (`0.00–91.13 s`) | **`100%` from `0.00 s` to final frame** |
| **Font Style** | Clean neutral sans-serif (Inter / Arial / Roboto), regular weight | Clean white sans-serif (`#FFFFFF`) |
| **Character Dialogue** | **Italic** white sans-serif (`47.5 s`, `89.5 s`) | ***Italic*** whenever a 2D character speaks |
| **Cap Height / Size** | **`23 px`** (`1.20%` of `1920 px` height; `~30 px` w/ descenders) | **`22–26 px` cap height (`~34–38 px` CSS font-size)** |
| **Drop Shadow / Legibility** | Subtle soft dark drop shadow (`0 2px 6px rgba(0,0,0,0.65)`) | Soft dark drop shadow — **NO heavy thick black outline or solid neon box** |
| **Vertical Position (`Y`)** | Center **`Y = 1380.5 px`** (`71.9%` from top) | **`Y = 1350–1410 px` (`70–73.5%` from top)** |
| **Chunk Length** | **`2.60` words/chunk** (`109` chunks, `0.84 s` avg) | **`2–4` words/chunk** (`0.70–1.00 s` avg), synced within `0.1 s` |
| **Z-Order** | Composited **above** VHS/weather VFX | Always top-most UI layer (never blurred or distorted by VHS/zoom VFX) |

---

## 2. Diegetic Map & Counter Typography

1. **Historical Year Stamps (`1969`, `1900`, `1960s`):**
   - Warm cream/off-white **vintage serif** (`~72–96 px`) with deep soft drop shadow, placed in upper third (`Y = 15–25%`) during time jumps.
2. **Rolling Data Counters (`250 km / 155 mi`, `60%`, `×2`, `~1,000 tons a year`):**
   - Heavy bold geometric sans-serif (`~64–110 px`), crisp white with thematic accent fill (e.g., animated **liquid-fill blue wave inside numerals** for water/volume metrics, or crisp glow matching the focal color) + soft drop shadow.
   - Always include both metric & imperial equivalents when showing major geographic distances (`250 km` / `155 mi`) for global English audiences.
3. **Map Place Labels (`Kyzylorda`, `Kiruna`, `dam`):**
   - Clean crisp italic or semi-bold sans-serif (`~32–42 px`) with soft dark shadow, anchored directly beside the landmark without colliding with the `70–74%` caption band.

---

## 3. Rules (Captions & Typography)
- **ALWAYS** display the first caption chunk on frame `0.00 s` and keep captions active `100%` of the video at `70–73.5%` Y.
- **ALWAYS** switch captions to ***italic*** for 2D character dialogue and never mix narrator + character words in the same chunk.
- **NEVER** use giant yellow/boxed TikTok captions, never place captions below `Y = 1500 px` (`> 78%`), and never let VHS/blur VFX distort the caption text.
