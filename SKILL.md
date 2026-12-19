---
name: toomanytabs-style
description: >-
  TooManyTabs Style: Creates vertical 9:16 map-explainer Shorts (85-102 s) using
  Pipeline 1 (Remotion + MapLibre/Mapbox + SVG + TTS + FFmpeg) following the
  3-ref viral grammar in references/ANALYSIS.md and living rules in LESSONS.md.
  Use whenever the user asks to brainstorm, write, design, test, or render a
  vertical Short in the TooManyTabs Style, or gives feedback to refine the style.
---

# TooManyTabs Style

## When to Use This Skill
- Use whenever the user asks to plan, brainstorm, script, voice, design, greybox, test, or render a **vertical `9:16` map-explainer Short** in the **TooManyTabs Style**.
- Use whenever the user gives **feedback or corrections** on any Short or step — immediately record that feedback as a new rule in [LESSONS.md](./LESSONS.md) before proceeding.
- **Before starting any step**, always read [LESSONS.md](./LESSONS.md) (living user rules override defaults) and consult the modular references as needed:
  - [ANALYSIS.md](./references/ANALYSIS.md) — Full per-video tables, shot logs & Hits-vs-Flops deltas
  - [SCRIPT_STORYTELLING.md](./references/SCRIPT_STORYTELLING.md) — Hook formula, 2-twist structure, Rule-of-Three arc & sentence rhythm
  - [CHARACTER_ART_MOTION.md](./references/CHARACTER_ART_MOTION.md) — Pill-character SVG anatomy, facial emotion library & idle micro-motion
  - [CAMERA_CINEMATOGRAPHY.md](./references/CAMERA_CINEMATOGRAPHY.md) — 3 camera modes, glides, framing & safe zones
  - [LIGHTING.md](./references/LIGHTING.md) — Luma percentiles, `CIELAB L*`, `~315°` key light & vignette
  - [COLOR_GRADING_SCIENCE.md](./references/COLOR_GRADING_SCIENCE.md) — `CIELAB a*/b*`, hue harmony & 10-second color arc
  - [EDITING_PACING_VFX.md](./references/EDITING_PACING_VFX.md) — Cuts vs crossfades, radial blur, VHS, bloom & diegetic VFX
  - [CAPTIONS_TYPOGRAPHY.md](./references/CAPTIONS_TYPOGRAPHY.md) — Understated documentary captions (`23 px`, *italic*) & diegetic map typography
  - [SOUND_AUDIO_MIX.md](./references/SOUND_AUDIO_MIX.md) — `180–195 WPM` voice, pauses, music ducking, SFX & `-14 LUFS` FFmpeg master
  - [PIPELINE_REMOTION.md](./references/PIPELINE_REMOTION.md) — Pipeline 1 Remotion + MapLibre + SVG + `timeline.json` build architecture

---

## The Recipe (Locked Numbers)

| Parameter | Target Range | Details |
| :--- | :--- | :--- |
| **Format & Export** | `1080×1920` (`9:16`), `30 fps` | Pipeline 1: **Remotion** (React/TS) + **MapLibre/Mapbox** 3D relief maps + **SVG** pill-character rigs + **TTS/alignment** + **FFmpeg** mastering |
| **Total Runtime** | **`80–102 s`** (sweet spot `85–98 s`) | `250–300` spoken words across 3 viral refs (`91.2 / 97.6 / 101.5 s`) |
| **First Second (`0.00–1.00 s`)** | Motion at **`0.00 s`** (`f0→f5 MAD ≥ 11.5`, target `12–16`), word at **`0.00–0.05 s`**, caption at **`0.00 s`**, stereo whoosh at **`0.15–0.37 s`**, **vector-clipped flag mask** by **`0.50 s`** | Frame `0.00 s` is already mid-zoom/pan with radial motion blur (never flat CSS blur or overlapping HTML pills) |
| **Script Beats** | Hook **`0–16%`** (`8–16 s`) -> Setup **`12–40%`** (Cutaway #1) -> **Twist 1 `44–53%`** (Cutaway #2) -> **Twist 2 / Escalation `66–80%`** -> Callback Ending **`90–100%`** (Cutaway #3) | Rule of Three with **1 original recurring 2D character** who visibly evolves/ages and pays off line 1 |
| **Voice Pace** | **`175–195 WPM`** | Narration avg **`12–16` words/sentence**; character dialogue **`2–6` words**; **`6–21` short natural breaths `≤ 0.55 s`** (`0.65–0.75 s` reserved strictly for final punchline) |
| **Camera & Shots** | Mode A/C: **`48–75%` moving** (`flow_mean ≥ 1.0–1.5 px`); Mode B split-map: **`27–55%` moving** | Radial-blur whip-zooms on WebGL 3D map; `0.25–0.35 s` crossfades *into* 2D cutaways; **hard cuts** *out*; mid-video cutaways `2.0–5.0 s` (`7.5–8.5 s` OK only if morphing every `~3.5 s`) |
| **Visuals & Detail** | **3 Visual Modes (choose by theme):** **Mode A Daylight** (`L* 55–68`, vig `8–15%`) · **Mode B Moody Glow** (`L* 28–36`, Sat `139–212`, vig `≤ 38.5%`) · **Mode C Vintage Parchment** (`L* 38–56`, Sat `52–84`, vig `30–35%`) | **`Canny edge ≥ 5.0%` (map, 3-ref `6.0–7.6%`) / `≥ 2.5%` (cutaway)**, shadow crush `< 0.5–1.3%`, top-left (`~315°`) virtual sun + 3D miniatures |
| **Color Science & Arc** | Neutral-warm or complementary glow (`a* -2.7 to +2.5`, Twist 2 `sat ≥ 95`) | Avoid green-swamp Flop casts (`a* < -4.0`); Mode A blue-water Ending balances warm sand/dock (`25–35%` bottom) so **`Ending b* ≥ +2.0`** |
| **VFX & Transitions** | **15–20** controlled radial-blur whip-zoom bursts (`0.3–1.1 s`, min sharpness `≥ 90`) | `7–10` frame crossfades *into* 2D cutaways, single-frame **hard cuts** *out*; VHS scanline + `1–3 px` jitter (captions *above* VFX); **vector-clipped flag masks** with `2–3 px` white strokes + `8–12 px` focal bloom; diegetic `liquid-fill`/glow counters (**SVG `width ≥ 920 px`**) |
| **Characters & Micro-Motion** | Cutaway **`MAD ≥ 1.0`** (`≥ 80%` active frames); **`3–5` rolling counters** (`km`, `%`, `tons`, `×2`) | Pill-bodied 2D vector rig (no neck, round head, stubby arms; **tonal strokes** *or* optional **crisp `2–4 px` `#231f20` outlines** for sticker pop per Rule #12) + **companion animal/prop** |
| **Captions (Locked)** | **`21–24 px` actual cap height** (**`38–40 px` CSS**), centered at **`Y = 1350–1410 px`** (`70–73.5%` from top) | Clean white sans-serif + **360° dual-layer soft drop shadow**; **`2–4` words/chunk** (`0.7–1.0 s`), **`0.00 s`** to end; ***italic*** for character dialogue; zero bright vertical lines behind caption band |
| **Audio & Loudness** | **`-14.0 ± 0.1 LUFS`**, True Peak **`-1.5 dBTP` pre-AAC** (`≤ -1.0 dBTP` final), **LRA `2.4–3.0 LU`**, `0` clip | Prefer real documentary music + real foley from `./assets/` (`2.5–5.8 / 10 s`); **clean de-essed EQ (NO white-noise air shimmer — Rule #9)**; Cutaway #1 expressive pitch jump (`+15..+45 Hz`); **`6–21` short breaths `≤ 0.55 s`** |

---

## Rules — ALWAYS / NEVER

### ALWAYS
1. **ALWAYS** open frame `0.00 s` already in motion (mid-zoom/pan + radial motion blur) with the first spoken word and first caption already visible, and land an audio whoosh/hit by `0.35 s`.
2. **ALWAYS** burn in clean white documentary captions (`38–40 px` CSS / `21–24 px` actual cap height, 360° dual-layer soft shadow, `70–73.5%` Y, `2–4` words/chunk) from `0.00 s` to the final frame, using ***italic*** for character dialogue, with zero bright vertical lines crossing behind the text.
3. **ALWAYS** structure the script with **two twists**: Twist 1 at `45–53%` AND Twist 2 / Escalation at `66–75%`.
4. **ALWAYS** cast **1 original recurring 2D character** across **3 escalating cutaways** (`~15%`, `~50%`, `~92%`) who visually evolves/ages and delivers a double callback to line 1 and Cutaway #1.
5. **ALWAYS** keep mid-video 2D cutaways **`≤ 5.0 s`** (`7.5–8.5 s` allowed only when the environment actively morphs every `~3.5 s`) and exit them with a crisp **hard cut** back to the moving map.
6. **ALWAYS** include **`3–5` animated rolling data counters** (`SVG width ≥ 920 px`, Rule #10) and keep characters/props/water/clouds **`90%+` alive** with idle micro-animations even when the camera is locked.
7. **ALWAYS** choose the **theme-matched Visual Mode (`Mode A / B / C`)** at Step 4 (top-left `~315°` key light, crisp complementary contrast, `Canny edge ≥ 5.0%`), brisk narration (`175–195 WPM`), and clean de-essed audio (`-14.0 ± 0.1 LUFS`, `TP=-1.5 dBTP` pre-AAC, `LRA 2.4–3.0 LU`, Rule #9).
8. **ALWAYS** apply controlled, layered VFX: `0.3–1.1 s` radial-blur whip-zooms (keeping minimum sharpness `≥ 90` so frames stay readable), `7–10` frame crossfades *into* 2D cutaways and single-frame hard cuts *out*, VHS scanline rewind with captions composited *above* the distortion, `2–3 px` white border strokes + `8–12 px` feathered focal bloom, and weather/particle/liquid-fill counter VFX.
9. **ALWAYS** invent **100% original** stories, characters, costumes, names, logos, and scenes.
10. **ALWAYS** stop after every single workflow step and wait for explicit user OK before moving to the next step.
11. **ALWAYS** log every piece of user feedback into [LESSONS.md](./LESSONS.md) as a new permanent rule.

### NEVER
1. **NEVER** open on a static map, silence, or an uncaptioned first second.
2. **NEVER** omit burned-in captions or place them inside the bottom `22%` YouTube Shorts UI zone (`Y > 1500 px`).
3. **NEVER** let the second half (`55–90%`) become a flat chronological list without a second reversal/escalation.
4. **NEVER** hold a static mid-video 2D cutaway longer than `5.5 s`, or waste time on one-off skit characters who never pay off.
5. **NEVER** use muddy unmotivated dark green-swamp palettes (`a* < -4.0`, `> 2%` shadow crush, Twist 2 `sat < 80`, or cold blue Mode A Ending `b* < 0`), crude primitive cutaway shapes (single-triangle trees, flat oval clouds, floating structures), overlapping HTML pills in place of real vector flag masks, synthetic white-noise air shimmer (Rule #9), or disorienting over-blurred whip-zooms (`sharpness < 30`). Note: intentional **Mode B** dark glow maps (`L* 28–36`, vig `≤ 38.5%`) and **Mode C** vintage parchment maps are valid when paired with bright glowing/inked focal contrast (`Canny edge ≥ 5.0%`).
6. **NEVER** drop narration below `170 WPM` or fill the script with choppy 6-word sentences separated by constant `0.45 s` pauses.
7. **NEVER** copy any character, costume, name, logo, map sequence, or gag from the reference videos.
8. **NEVER** skip ahead to the next workflow step without the user's explicit OK.

---

## Workflow (MANDATORY GATE AFTER EVERY STEP)

Execute strictly in this order. **STOP and ask for the user's OK after EVERY step.** Never combine two steps or proceed without approval.

```text
1. ideas -> [STOP: user OK]
2. script -> [STOP: user OK]
3. voice -> [STOP: user OK]
4. look -> [STOP: user OK]
5. greybox -> [STOP: user OK]
6. test frames -> [STOP: user OK]
7. render -> [STOP: user OK]
```

### Step 1 — `ideas`
- Propose 3–5 original `80–95 s` map-explainer Short concepts.
- For each idea, specify: **0.00 s visual paradox hook**, **Twist 1 (`~50%`)**, **Twist 2 (`~70%`)**, **1 original recurring character + 3-act visual evolution**, and **callback punchline**.
- **STOP — ask user which idea to lock (or refine).**

### Step 2 — `script`
- Write the full word-counted script (`250–295` words, target `180–195 WPM`, `80–95 s`).
- Mark timestamps (`0.00 s`–`90 s`), Twist 1 (`45–53%`), Twist 2 (`66–75%`), *italic* character lines (`3–6` words), `3–5` rolling counter cues, and caption chunking (`2–4` words/chunk).
- **STOP — ask user for OK on the script.**

### Step 3 — `voice`
- Generate the voiceover audio (TTS) at `175–195 WPM` with distinct expressive delivery for narrator vs. character lines (Cutaway #1 pitch lift `+15..+45 Hz`), tight natural breaths (`6–21` pauses `≥ 250 ms`, max `≤ 0.55 s`; `0.65–0.75 s` strictly for final punchline), and **smooth de-essed EQ** (Rule #9 — NO harsh raw treble boost or synthetic air shimmer). Run word-level timestamp alignment and verify total duration is `80–102 s` with first word at `0.00–0.05 s`.
- Share the audio file + word-timing summary (incl. pause count & listening check for zero hiss).
- **STOP — ask user for OK on voice, pacing, and pauses.**

### Step 4 — `look`
- Define the visual palette (target mean brightness `135–175 / 255`, `a* -2.5 to +2.5`, `b* +8 to +18`, Ending `b* ≥ +2.0` with warm sand/dock foreground `25–35%` bottom), seamless WebGL 3D map style with **real vector-clipped flag masks**, and design the **original 2D SVG pill-character** in all 3 act states + multi-layer textured 2D cutaway backdrops with companion animal/prop.
- Show static visual previews of the palette, map frame (with flag mask), character rig expressions, and caption styling (`38–40 px` CSS / `21–24 px` actual cap height, 360° shadow, *italic* at `71.9%` Y).
- **STOP — ask user for OK on the look.**

### Step 5 — `greybox`
- Build `timeline.json` and render a fast **greybox / animatic pass** in Remotion synced to the approved voice track: verify actual optical-flow motion **`flow_moving_pct ≥ 48%`** (`opening_mad_f0_f5 ≥ 5.5`), cutaway **`MAD ≥ 1.0`**, `≤ 5.0 s` mid-video cutaways, hard cuts out, rolling counter timing, placeholder captions, and scratch stereo SFX (`first whoosh ≤ 0.25 s`)/music timing.
- **STOP — ask user for OK on pacing, cuts, and rhythm.**

### Step 6 — `test frames`
- Render full-quality still test frames (`1080×1920`) at key moments: `0.00 s` (mid-zoom + caption), `0.50 s` (vector-clipped flag mask reveal), Cutaway #1, Twist 1 / Cutaway #2, Twist 2 (`~70%`), rolling counter frame, and Cutaway #3 callback ending.
- **Hard QA Gate (auto-block before presenting):** verify `Canny edge density` (`≥ 5.0%` map / `≥ 2.5%` cutaway), `a*` (`-2.5 to +2.5`), Twist 2 `sat ≥ 95`, Ending `b* ≥ +2.0`, brightness (`135–175 / 255`), zero label/year-stamp collisions (scrim behind stamps over bright mountains; alert badges never hide featured territory), caption cap height (`21–24 px`), and clear `Y = 70–74%` / `> 78%` zones.
- **STOP — ask user for OK on final visual polish.**

### Step 7 — `render`
- Render the full `1080×1920 @ 30 fps` Remotion video (H.264 `CRF 22`, Rec. 709) with all micro-animations (`MAD ≥ 1.0`), mix mono de-essed voice + real documentary stereo music (`-20 to -15 dB` under voice) + real stereo foley/SFX from `./assets/` (`2.5–5.8 / 10 s`, first whoosh `≤ 0.37 s`) in FFmpeg, and master via **2-pass linear `loudnorm=I=-14:TP=-1.5:LRA=4`** (`0` clip, zero hiss).
- Run the final automated QA gate (`LESSONS.md` Rules #6, #9, #10, #11, #12) **AND inspect 5–6 extracted frames directly from the final MP4** before delivering.
- **STOP — ask user for final OK and log any feedback into [LESSONS.md](./LESSONS.md).**

---

## Feedback & Learning Protocol (`LESSONS.md`)
Whenever the user gives feedback — at any step, on any Short — **immediately append a new numbered rule to [LESSONS.md](./LESSONS.md)** using this format:
```markdown
### Rule #N — <Short Imperative Title> (YYYY-MM-DD)
- **Trigger / Context:** What prompted the feedback (step/Short).
- **Rule:** ALWAYS / NEVER ... (concrete, measurable instruction).
```
Never ignore, overwrite, or forget past lessons; `LESSONS.md` rules take precedence over default recipe ranges.
