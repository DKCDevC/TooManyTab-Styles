# Captions & Typography Reference — TooManyTabs Style

Measured pixel-by-pixel from `ref 2` (Hit, `1080×1920`) vs. `ref 1` (Flop, `0` burned-in captions).

---

## 1. Locked Documentary Caption Spec (`ref 2` Standard)

| Property | Measured Value (`ref 2`) | Locked Rule |
| :--- | :---: | :--- |
| **Coverage** | `100%` (`0.00–91.13 s`) | **`100%` from `0.00 s` to final frame** |
| **Font Style** | Clean neutral sans-serif (Inter / Arial / Roboto), regular weight | Clean white sans-serif (`#FFFFFF`) |
| **Character Dialogue** | **Italic** white sans-serif (`47.5 s`, `89.5 s`) | ***Italic*** whenever a 2D character speaks |
| **Cap Height / Size** | **`21–24 px`** actual cap height (`~1.2%` of `1920 px`) | **`38–40 px` CSS font-size** (verified `21–24 px` actual cap height; `33 px` CSS measured only `18 px`!) |
| **Drop Shadow / Legibility** | Soft dark drop shadow halo 360° around letters | **Dual-layer 360° soft drop shadow** (`0 0 8px rgba(0,0,0,0.85), 0 2px 6px rgba(0,0,0,0.82)`) — **NO heavy thick black outline or solid neon box** |
| **Vertical Position (`Y`)** | Center **`Y = 1380.5 px`** (`71.9%` from top) | **`Y = 1350–1410 px` (`70–73.5%` from top)** |
| **Chunk Length** | **`2.60` words/chunk** (`109` chunks, `0.84 s` avg) | **`2–4` words/chunk** (`0.70–1.00 s` avg), synced within `0.1 s` |
| **Z-Order** | Composited **above** VHS/weather VFX | Always top-most UI layer (never blurred or distorted by VHS/zoom VFX) |

---

## 2. Diegetic Map & Counter Typography

1. **Historical Year Stamps (`1969`, `1900`, `1960s`, `1846`):**
   - Warm cream/off-white **vintage serif** (`~72–96 px`) with deep soft drop shadow + **subtle dark translucent halo/scrim** when placed over snowy/bright mountain ridges so text never disappears.
2. **Rolling Data Counters (`250 km / 155 mi`, `60%`, `×2`, `~1,000 tons a year`):**
   - Heavy bold geometric sans-serif (`~64–110 px`), crisp white with thematic accent fill (animated **liquid-fill blue wave inside numerals** or luminous cyan/crimson outer glow) + **curved measuring arrow anchored directly next to the landmark/route** (avoid floating unanchored numbers far away).
   - Always include both metric & imperial equivalents when showing major geographic distances (`250 km` / `155 mi`) for global English audiences.
3. **Map Place Labels (`Kyzylorda`, `Kiruna`, `dam`):**
   - Clean crisp italic or semi-bold sans-serif (`~32–42 px`) with soft dark shadow, anchored directly beside the landmark without colliding with the `70–74%` caption band.

---

## 3. Rules (Captions & Typography)
- **ALWAYS** display the first caption chunk on frame `0.00 s` and keep captions active `100%` of the video at `70–73.5%` Y.
- **ALWAYS** switch captions to ***italic*** for 2D character dialogue and never mix narrator + character words in the same chunk.
- **NEVER** use giant yellow/boxed TikTok captions, never place captions below `Y = 1500 px` (`> 78%`), **never run bright vertical road dashes behind the `Y = 70–74%` caption band**, and never let VHS/blur VFX distort the caption text.
