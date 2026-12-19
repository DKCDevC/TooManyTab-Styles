# Camera & Cinematography Reference — TooManyTabs Style

Measured frame-by-frame from `ref 2` (Hit, `2,734` frames @ 30 fps) vs. `ref 1` (Flop, `2,626` frames @ 30 fps).

---

## 1. Hit vs. Flop Measured Metrics

| Metric | `ref 2` (Hit) | `ref 1` (Flop) | Target Range |
| :--- | :---: | :---: | :---: |
| **Camera Still vs. Moving** | **50.5% still / 49.5% moving** | 62.1% still / 37.9% moving | **`45–55%` moving** |
| **Camera Moves / Min** | **18.4 / min** (`28` sustained moves) | 23.3 / min (`34` short twitches) | **`16–22` moves/min** |
| **Typical Move Duration** | `0.9–3.0 s` smooth glides | `0.2–0.8 s` brief twitches | **`0.8–2.5 s` purposeful glides** |
| **Opening Frame (`0.00 s`)** | **Already mid-zoom** (`0.03–3.00 s` push-in) | Locked static until `0.27 s` | **Mid-zoom / mid-pan at `0.00 s`** |
| **Mid-Video Locked Holds** | `4.77 s` (`14.0–18.8 s`), `2.10 s` (`46.3–48.4 s`) | `8.60 s` 100% still (`39.7–48.3 s`) | **`2.0–5.0 s` max** |

---

## 2. The Three Camera Modes

1. **Orbital 3D Globe / Satellite Rig:**
   - Steep top-down perspective (`~60–80°` pitch) with exponential ease-in-out whip-zooms connecting macro geography to local landmarks.
   - Never jump-cut between two map locations — always fly/whip-zoom the camera so spatial geography stays intuitive.
2. **2.5D Isometric Map Stage:**
   - Tilted orthographic-style close-up where 3D miniature assets (dams, villages, flags, animals) anchor to terrain coordinates (`ref 2: 22–46 s`, `68–82 s`).
   - Use slow continuous drift or zoom-in while narrating causal explanations.
3. **Locked Flat 2D Cutaway Stage:**
   - Dead-level orthographic tripod (`96–99%` camera still) reserved strictly for the **3 recurring character cutaways**.
   - **Vertical Framing Safe Zones (`1080×1920`):**
     - Sky / background ceiling: `Y = 0–42%`
     - Horizon / ground plane: **`Y = 42–55%`**
     - 2D character body & face: **`Y = 36–64%`**
     - Caption band (kept completely clear of clutter): **`Y = 70–74%`** (`1350–1410 px`)
     - YouTube Shorts UI danger zone (no essential action/text): **`Y > 78%`**

---

## 3. Rules (Camera & Cinematography)
- **ALWAYS** start `0.00 s` already in camera motion (mid-zoom or mid-pan, `f0→f5 MAD ≥ 11.5`, 3-ref `12–16`).
- **ALWAYS** favor smooth `0.8–2.5 s` eased camera glides (`48–75%` moving in Mode A/C; `27–55%` allowed in **Mode B** static split-maps so glowing borders/arcs read sharply).
- **ALWAYS** lock the 2D cutaway horizon at `Y = 42–55%` so characters sit cleanly above the `70–74%` caption band.
- **NEVER** hold a static *unchanging* cutaway longer than `5.0 s` in the middle of the Short (`7.5–8.5 s` dual-character cutaways are allowed only when the environment actively morphs every `~3.5 s`, per Rule #11).
