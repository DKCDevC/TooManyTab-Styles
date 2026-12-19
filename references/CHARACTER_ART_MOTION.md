# Character Art & Micro-Motion Reference — TooManyTabs Style

Measured from full-resolution 2D cutaway frames and 30 fps frame-diff micro-motion analysis of `ref 2` (Hit) and `ref 1` (Flop).

---

## 1. 2D Pill-Character Anatomy (Original Characters Only)

- **Silhouette & Proportions:**
  - **Torso:** Rounded pill/bell shape, **no neck**, legs either hidden behind foreground props (counter, boat, water, truck) or minimal dark stubs.
  - **Head:** Clean circle (`~40–45%` of visible character height) with semicircular side ears.
  - **Arms:** Stubby rounded cylinders ending in simple circular hands that hold 1–2 iconic props (tray, tool, spirit level, rope).
  - **Costume Details:** Simple geometric cultural/occupational patterns (striped tunics, knit hats, aprons, embroidered caps) that read clearly at mobile size.
- **Line & Shading Style (Choose by Visual Mode):**
  - **Clean Soft Vector (Ref #1 *Giant Lake* default):** Clean flat or soft-gradient fills with subtle **`1–2 px` tonal darker strokes** on clothing seams/details.
  - **Crisp Sticker Ink Outline (Optional — Ref #3 *Houston*):** Crisp **`2–4 px` dark espresso/charcoal vector outlines (`#231f20`)** when characters/ships/houses need maximum sticker-like separation over textured satellite or vintage parchment maps (`Laplacian median 1133.5`).
  - Top-left (`~315°`) soft specular highlights + soft Gaussian drop shadows cast slightly down-right.

---

## 2. Facial Emotion Library

Expressions are driven cleanly by **eye sclera size + eyelids + eyebrows + mouth**:

| State | Eyes | Mouth & Body | Used On |
| :--- | :--- | :--- | :--- |
| **Happy / Proud** | Black ovals + crisp top-left white specular dot | Curved smile showing white teeth; one arm raised holding prop | Cutaway #1 (`~15%`) |
| **Shocked / Panicked** | **Enlarged white sclera circles** around dilated black pupils | Wide-open oval mouth with pink tongue; **both arms thrown straight up** | Cutaway #2 (`~50%`) |
| **Resigned / Deadpan** | **Flat horizontal skin-colored upper eyelids** covering top half of eyes | Flat closed horizontal line; one arm raised limply | Cutaway #3 (`~92%`) |
| **Annoyed / Sad** | Angled-up inner eyebrows + soft pink cheek blush | Downward-curved frown | Secondary reactions |

- **Visual Aging / Evolution Cue:** Between Act 1 and Act 3, visibly evolve the recurring character (e.g., dark beard/hair -> **grey/white beard/hair**, updated prop/setting) to reward attentive viewers.

---

## 3. Micro-Animation Rules (`90–99%` Active Idle Life)

Measured frame-to-frame activity during locked-camera cutaways in `ref 2`:
- Character eyes, mouth & body: **`96–99%` active frames** (gentle `2–4 px` vertical breathing bob, periodic eye blinks every `2.5–4.0 s`, word-synced mouth open/close during dialogue).
- Companion props/animals (donkey, camels, vehicles): **`95–98%` active** (subtle sway, ear/tail/wheel motion).
- Environment layers: Water ripples **`60%+` active**, clouds slowly drifting **`10–20%`**, foreground motion (jumping fish, rolling trucks, falling snow) timed to narration beats.

---

## 4. Rules (Character Art & Motion)
- **Detail & Layering Standard (`Canny edge density ≥ 2.5%` on 2D cutaways):**
  - **NEVER** use crude primitive shapes (single-triangle trees, flat single-oval clouds, bare rectangle+circle cars, or floating ungrounded landmarks).
  - Always build **≥ 3 depth planes**: multi-puff translucent clouds + flying distant birds, misty multi-layer mountain silhouettes, textured perspective ground planes (cracked salt crust, cobble/gravel horizontal bands, speckled warm sand with pebbles/grass tufts), and grounded props with soft `315°` shadows.
  - Always include **at least 1 active companion animal or secondary dynamic prop** per cutaway (donkey, wagging dog, idling cars with rising exhaust, jumping fish, bobbing seagull).
  - For blue-water **Act 3 endings**, frame a **warm sunlit sand or wooden dock foreground (`25–35%` bottom)** so `Ending b*` stays warm (`≥ +2.0`) and captions sit over clean calm texture.
- **ALWAYS** keep characters and environments `≥ 90%` frame-active (`MAD ≥ 1.0`, `≥ 80%` frames with `MAD > 0.5`) even when the camera is locked.
- **ALWAYS** express big emotional shifts via sclera size (shock) and flat horizontal half-lids (resignation), plus Act 3 visual aging/evolution.
- **NEVER** use heavy black cartoon ink outlines or freeze a 2D character like a static PNG cutout.
