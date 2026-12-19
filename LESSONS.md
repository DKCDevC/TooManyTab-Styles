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

### Rule #7 — Pure-Code V3 Recipes (No `image-generator` Required) (2026-12-19)
- **Trigger / Context:** Verified in `point_roberts_toomanytabs_v3.mp4` (`56.87 MB`, `-14.0 LUFS`, `LRA 3.1 LU`, `7` pauses `≥ 250 ms`, Map `Edge 7.32%`, Cutaway #1/#2 `Edge 5.37% / 4.26%`, Twist 2 `sat 108.26`, Ending `b* +3.56`).
- **Rule:** When producing 100% deterministically in code without AI image generation:
  - **ALWAYS (Tight TTS Pacing):** Strip dead internal TTS breaths on narrator clips with FFmpeg `silenceremove=stop_periods=-1:stop_duration=0.14:stop_threshold=-38dB:detection=rms` (reserving the single `0.65–0.75 s` comedic beat before the final callback line) to keep `pauses ≥ 250 ms` at `≤ 10` (target `7`).
  - **ALWAYS (2-Pass Linear Loudnorm + Act Dynamics):** Shape narrator energy slightly across acts (`+0.75 dB` hook/crisis, `-0.7 dB` calm setup, `-1.4 dB` cutaways with `150 ms` smoothing), soft-clip peaks gently (`0.78 * tanh(mix/0.78)`), and run **2-pass linear** `loudnorm=I=-14:TP=-1.2:LRA=5:linear=true` so final `LRA` lands cleanly in `2.5–3.5 LU`.
  - **ALWAYS (Procedural SVG Cutaway Detail):** Author repeating `<pattern>` textures (chain-link fence, perspective masonry/cobblestone road, organic `240×160` pebble/sand scatter with NO uniform horizontal grid lines), multi-tier trees, distant sailboats/mountains, and foreground props (pier pilings, cones, mailboxes, companion animals) to lift Cutaway `Canny edge` to `4.0–5.5%`.
  - **ALWAYS (Seamless Optical Map & VFX):**
    - Use `patternUnits="objectBoundingBox" patternContentUnits="objectBoundingBox" width="1" height="1"` for territory flag masks so flags never tile inside a country/state.
    - Crossfade higher-LOD map plates (`macroOpacity` / `detailOpacity`) ONLY after the plate fully covers the viewport (`zoom >= 8.2` / `zoom >= 9.8`) so zero rectangular plate edges appear.
    - Render optical **Radial Zoom Blur** with a sharp center map plane plus 2 outer scaled radial-masked blurred shells (`blur(3.2px)`) during whip-zooms.
    - Tint Twist 2 crisis territory with a clean axis-aligned `<linearGradient>` locked to the border (`stroke="none"` — no stray diagonal border strokes).
    - Animate rolling counters with SVG **liquid-fill wave** masks inside numerals.
  - **ALWAYS (Lean Export):** Render final Remotion H.264 video at **`--crf=22`** (`~55 MB` for `85 s` @ `1080×1920`, ~40% smaller than `CRF 20` with visually identical sharpness).

### Rule #8 — Prefer Real Local Foley/SFX Library Over `numpy` Synth (2026-12-19)
- **Trigger / Context:** User added the real `BVKER - Footsteps Foley Sound Effects` pack (`880` `.wav` files, `809 MB`) into `H:\Video\TooManyTab-Styles\assets\`.
- **Rule:** ALWAYS prefer real `.wav` SFX/foley from `H:\Video\TooManyTab-Styles\assets\BVKER - Footsteps Foley Sound Effects\` (mapped in [SOUND_AUDIO_MIX.md](references/SOUND_AUDIO_MIX.md) Section 4: `Transitions`, `Pops`, `Clicks`, `Thud`, `Bass Drops`, `Beep`, `Vinyl Crackles`, `Car`, `Forest`, `Urban`, `Drones`) over synthetic `numpy` SFX. Ignore `__MACOSX` / `._*` stubs, and keep `*.wav` / `*.mp3` gitignored so large audio packs are never committed.

### Rule #9 — Clean Natural Vocal Mastering & Expressive Cutaways (No Synthetic Air Hiss) (2026-12-19)
- **Trigger / Context:** User feedback (`"bị xì"`) after pumping filtered white-noise `air shimmer` (`6.2–14.5 kHz`) and aggressive treble EQ (`+6 dB @ 6.8 kHz`) to chase Ref's `Centroid` / `Air Side` numbers, combined with segment findings from `analysis v2.md`.
- **Rule:**
  - **NEVER** inject filtered white-noise/hiss layers to hit synthetic `Air Side` or `Spectral Centroid` targets, and NEVER boost TTS treble past `+3 dB` without a de-esser. **Clean ear-verified audio always overrides spectral metrics.**
  - **ALWAYS** process TTS voice with smooth de-essed EQ: `highpass=f=85,equalizer=f=300:t=q:w=1.2:g=-2.6,equalizer=f=2400:t=q:w=1.0:g=1.6,equalizer=f=5200:t=q:w=1.4:g=-1.2,highshelf=f=7500:g=2.4,deesser=i=0.45:m=0.5:f=0.55,lowpass=f=13500`, and low-pass outdoor/urban ambience beds at `6000 Hz` (`-31 to -32 dB`).
  - **ALWAYS** give **Cutaway** character lines distinct pitch/energy separation from the Map narrator (e.g., Act 1 cheerful `+10%`, Act 2 surprised `+22%`, Act 3 deadpan), and master via **2-pass linear `loudnorm=I=-14:TP=-1.5:LRA=4`** so final AAC stays safely below `-1.0 dBTP` with zero clipping.

### Rule #10 — Anti-Clip Counters, Anti-Overlap Landmarks & Post-Render Frame Audit (2026-12-20)
- **Trigger / Context:** Post-render visual audit of `whittier_alaska_toomanytabs_final.mp4` caught clipped SVG `"270 people"` counter (`width={520}`), `"GATE LOCKED"` pill hidden behind 3D `Begich Towers`, overlapping twin towers in `1964`, and visible rectangular `z=11` plate edge during zoom (`1.8 s`).
- **Rule:**
  - **ALWAYS (Counter SVG Width):** Size liquid-fill counter `<svg>` width to **`≥ 920 px`** (`viewBox="0 0 960 160"`, `fontSize ≤ 106 px`) so multi-word counters like `"270 people"`, `"10:30 PM"`, or `"80 mph"` NEVER clip at left/right edges.
  - **ALWAYS (Landmark & Pill Anti-Overlap):** Offset adjacent 3D map miniatures horizontally (`±75–90 px`) whenever both are visible, place alert/status pills cleanly away from tall tower silhouettes (`opacity ≥ 0.9`), and clip arched cutaway window interiors with `<clipPath>` matching the exact border radius.
  - **ALWAYS (Early Macro / Full-Bleed Detail LOD):** Bring mid-tier `z=7/8` map plates in early (`zoom 5.8–6.8`) so `1–2 s` zoom never blurs, and hold high-res `z=11` detail crossfades until full viewport coverage (`zoom ≥ 10.6`) so zero rectangular edges ever appear.
  - **ALWAYS (Final MP4 Visual Audit):** After Step 7 encoding, ALWAYS extract and inspect **5–6 frames directly from the final MP4** (including every rolling counter peak, landmark pair, VHS transition, and `1.5–2.0 s` post-open zoom) before delivering.
