# TooManyTabs Style — Lessons Learned

> **Living Rulebook:** Every time the user gives feedback on any step or Short, immediately append it here as a new numbered `ALWAYS` / `NEVER` rule.
> Read this file before starting every step. Rules here override default ranges in `SKILL.md` and `references/ANALYSIS.md`.

---

## Active Rules

### Rule #1 — Strict Measured Grammar Only (2026-12-18)
- **Trigger / Context:** Initial skill lock after analyzing `ref 1` (flop) vs. `ref 2` (hit).
- **Rule:** ALWAYS follow the measured viral Hit (`ref 2`) grammar strictly without adding unrequested personal style overrides.

### Rule #2 — Understated Documentary Captions (2026-12-18)
- **Trigger / Context:** Caption style confirmation.
- **Rule:** ALWAYS use understated white sans-serif captions (`~23 px` cap height / `1.2%` of `1920 px` height, subtle dark drop shadow, centered at `70–73.5%` Y, *italic* for character dialogue) from `0.00 s` to the final frame — NEVER switch to oversized bold/yellow Shorts captions unless explicitly requested.

### Rule #3 — 80–95 s Runtime & Pipeline 1 Only (2026-12-18)
- **Trigger / Context:** Runtime and production pipeline confirmation.
- **Rule:** ALWAYS target `80–95 s` runtime only (no 60 s compressed variant) and produce via **Pipeline 1 (Code-Driven)**: Remotion (React/TS) + MapLibre/Mapbox 3D relief maps + SVG pill-character rigs + TTS/word-alignment + FFmpeg `-14.0 LUFS` audio mastering.

### Rule #4 — Stop for User OK After Every Step (2026-12-18)
- **Trigger / Context:** Workflow definition.
- **Rule:** ALWAYS follow the 7-step workflow (`ideas -> script -> voice -> look -> greybox -> test frames -> render`) and STOP for the user's explicit OK after EVERY single step — NEVER auto-advance across steps.

### Rule #5 — Cinematography, Lighting, Color Science & VFX Standard (2026-12-18)
- **Trigger / Context:** Frame-by-frame forensic cinematography, lighting, color grading, editing, and VFX analysis of `ref 2` (Hit) vs. `ref 1` (Flop).
- **Rule:**
  - **ALWAYS (Camera & Framing):** Keep camera moving `45–55%` of runtime with purposeful `0.9–3.0 s` glides (`16–22` moves/min); open `0.00 s` mid-zoom; frame 2D cutaways dead-level (`horizon Y ≈ 42–55%`, characters `Y ≈ 36–64%`) so `Y = 70–74%` stays clear for captions.
  - **ALWAYS (Lighting):** Grade high-key (`CIELAB L* 55–68`, luma `p10/p50/p90 ≈ 100/145/175`, shadow crush `< 0.5%`, subtle `8–15%` corner vignette) with a consistent top-left (`~315°`) virtual sun casting soft bottom-right shadows on 3D miniatures, droplets, and 2D rigs.
  - **ALWAYS (Color Science):** Use a complementary neutral-warm ground vs. saturated focal accent (`a* -2 to +2`, `b* +8 to +18`) and script intentional temporal color shifts across acts (e.g., dip `L*` & peak saturation at Twist 2 climax, cool `b*` for crisis/winter, lift `L* 68–75` for the bright ending).
  - **ALWAYS (Editing & VFX):** Enter 2D cutaways via `7–10` frame (`0.23–0.33 s`) crossfades and exit via single-frame **hard cuts**; use `15–20` controlled radial-blur whip-zooms (`0.3–1.1 s`, never over-blurred below Laplacian sharpness `~90`); composite captions *above* VHS rewind scanline/jitter VFX; pair `2–3 px` crisp white country borders with `8–12 px` feathered focal bloom, weather wipes, and liquid-fill/diegetic counters.
  - **NEVER:** Crush shadows (`> 2%`), apply heavy tunnel vignettes (`> 25%`), let the frame drift into a dark analogous green/brown swamp (`L* < 45`, `a* < -5`), or over-blur whip-zooms into unreadable smears (`sharpness < 30`).


### Rule #6 — Forensic V2 Production & Quality Gates (2026-12-19)
- **Trigger / Context:** Frame-by-frame forensic comparison of `point_roberts_toomanytabs_final.mp4` vs. viral reference `This Giant Lake Did Not Exist 60 Years ago.mp4` (`H:\Video\analysis.md`).
- **Rule:**
  - **ALWAYS (Detail & Richness):** Maintain `Canny edge density ≥ 5.0%` on map segments and `≥ 2.5%` on 2D cutaways. NEVER use crude primitive shapes (single-triangle trees, flat oval clouds, bare rectangle cars, floating structures); always layer textured ground planes, multi-layer distant mountains, companion animals/foreground props, and 3D isometric map miniatures with `315°` drop shadows.
  - **ALWAYS (Geopolitical Flag Masks & Seamless Maps):** Reveal featured countries/states at `0.50 s` using real vector-clipped flag masks with `2–3 px` white outer strokes — NEVER rely on overlapping floating HTML pill boxes or radial-gradient masked JPEG tiles that create blurry outer edges.
  - **ALWAYS (Real Motion & Optical Flow):** Verify actual rendered `flow_moving_pct ≥ 48%`, `opening_mad_f0_f5 ≥ 9.0`, and active cutaway micro-motion (`MAD ≥ 1.0`) before final render.
  - **ALWAYS (CIELAB & Color Arc Gates):** Keep global `CIELAB a*` between `-2.5` and `+2.5` (NEVER `< -5` green cast), peak Twist 2 saturation `≥ 95`, and balance blue-water Ending cutaways with a warm sunlit sand/dock foreground (`25–35%` bottom) so Ending `b* ≥ +2.0`.
  - **ALWAYS (Natural Audio & Tight Pacing):** Keep inter-sentence pauses tight (`0.12–0.24 s`, `≤ 10` pauses `≥ 0.25 s`, reserving `0.65–0.75 s` strictly for the final callback beat), maintain `LRA = 2.5–3.5 LU`, land the opening stereo whoosh by `0.20 s`, and preserve `Air 6–16 kHz` presence (`≥ -34 dBFS` mono, `≥ -54 dBFS` stereo).
  - **ALWAYS (Captions):** Render captions at `38–40 px` CSS (`21–24 px` actual cap height) with 360° dual-layer soft drop shadow, and NEVER run bright vertical road dashes behind the `Y = 70–74%` caption band.
  - **ALWAYS (Automated Hard QA Gate Table — MUST PASS before presenting Step 6 / Step 7):**

| Gate Metric | Step Checked | Hard Pass Threshold | Auto-Block / Fix Trigger |
| :--- | :---: | :---: | :--- |
| **Canny Edge Density (Map / Cutaway)** | Step 6 | Map `≥ 5.0%` · Cutaway `≥ 2.5%` | `< 3.5%` map or `< 1.5%` cutaway (add terrain relief, textures, miniatures, props) |
| **Optical Flow Moving %** | Step 5 & 7 | **`48–75%`** moving (`flow_mean ≥ 1.5 px`) | `< 45%` (increase glide velocity / eliminate dead static map holds) |
| **Opening Motion (`f0 -> f5 MAD`)** | Step 6 & 7 | **`≥ 5.5`** (target `≥ 9.0` whip-zoom) | `< 4.0` (steepen `0.00–1.5 s` zoom curve) |
| **Cutaway Micro-Motion (`MAD`)** | Step 5 & 7 | **`≥ 1.0`** (`≥ 80%` active frames) | `< 0.5` (add companion animal, water waves, clouds, exhaust/birds, lip-sync) |
| **Global `CIELAB a*` (Green Cast)** | Step 4, 6, 7 | **`-2.5` to `+2.5`** | `< -4.0` (warm land LUT to remove green/teal cast) |
| **Twist 2 Peak Saturation** | Step 6 & 7 | **`≥ 95 / 255`** | `< 80` (remove muddy grey storm wash; use crisp crimson + soft atmospheric mist) |
| **Ending `CIELAB b*` (`80–95 s`)** | Step 4, 6, 7 | **`≥ +2.0`** (warm balanced payoff) | `< 0.0` (add warm sunlit sand/dock foreground occupying `25–35%` bottom) |
| **Audio Loudness / True Peak / LRA** | Step 3 & 7 | `-14.0 ± 0.5 LUFS` · `-1.5 to -1.0 dBTP` · **`2.5–3.5 LU`** | `LRA < 2.2 LU` (relax `loudnorm` LRA target to `4`) |
| **Air Sparkle (`6–16 kHz` Mono / Stereo)** | Step 3 & 7 | Mono `≥ -34.5 dBFS` · Stereo `≥ -54.0 dBFS` | Mono `< -35.5` or Stereo `< -56.0` (add voice air EQ + stereo shaker/foley) |
| **Pauses `≥ 250 ms` & First Stereo SFX** | Step 3 & 7 | Inter-sentence `0.12–0.24 s` (`≤ 10` pauses `≥ 250 ms`) · First SFX `≤ 0.25 s` | `> 15` pauses or SFX `> 0.35 s` |
| **Caption Cap Height & Contrast** | Step 4 & 6 | `21–24 px` actual cap height (`38–40 px` CSS), `Y = 70–73.5%`, 360° shadow | `< 20 px` or bright lines crossing caption band |
