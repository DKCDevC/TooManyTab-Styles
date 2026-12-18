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
