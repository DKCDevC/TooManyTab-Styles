---
name: toomanytabs-style
description: >-
  TooManyTabs Style: Creates vertical 9:16 map-explainer Shorts (80-95 s) using
  Pipeline 1 (Remotion + MapLibre/Mapbox + SVG + TTS + FFmpeg) following the
  measured viral grammar in references/ANALYSIS.md and living rules in LESSONS.md.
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
| **Total Runtime** | **`80–95 s`** (sweet spot `85–92 s`) | Locked `80–95 s` only; `250–295` spoken words |
| **First Second (`0.00–1.00 s`)** | Motion at **`0.00 s`**, word at **`0.00–0.05 s`**, caption at **`0.00 s`**, first SFX at **`0.15–0.35 s`** (`-12 to -10 dBFS`), visual subject/flag by **`0.50–0.80 s`** | Frame `0.00 s` is already mid-zoom/pan with radial motion blur |
| **Script Beats** | Hook **`0–12%`** (`8–11 s`) -> Setup **`12–36%`** (Cutaway #1 at **`14–20%`**) -> **Twist 1 `45–53%`** (Cutaway #2) -> **Twist 2 / Escalation `66–75%`** -> Callback Ending **`90–100%`** (Cutaway #3) | Rule of Three with **1 original recurring 2D character** who visibly evolves/ages and pays off line 1 |
| **Voice Pace** | **`180–195 WPM`** | Narration avg **`12–16` words/sentence**; character dialogue **`3–6` words**; pauses **`0.30–0.58 s`** (`0.65–0.80 s` beat reserved for final punchline) |
| **Camera & Shots** | **`45–55%` still** (`45–55%` moving), **`16–22` moves/min**, **`1–3` hard cuts** (exiting 2D cutaways), **`5–7` smooth transitions** | Radial-blur whip-zooms on map; `0.25–0.35 s` crossfades *into* 2D cutaways; **hard cuts** *out*; mid-video 2D cutaways **`2.0–5.0 s` max** |
| **Visuals & Lighting** | Mean brightness **`135–175 / 255`**, **`CIELAB L* 55–68`**, shadow crush **`< 0.5%`**, corner vignette **`8–15%`** | Top-left (`~315°`) consistent virtual sun key light casting soft bottom-right shadows; high-key bright sky gradients on 2D cutaways |
| **Color Science & Arc** | Neutral-warm complementary palette (**`a* -2 to +2`**, **`b* +8 to +18`**, sat `85–115 / 255`) | ~70–80% warm/light ground vs. 10–20% complementary saturated focal accent; script temporal color shifts (e.g., dip `L*` & boost sat at Twist 2 climax, cool `b*` for cold/crisis, lift `L* 68–75` for bright ending) |
| **VFX & Transitions** | **15–20** controlled radial-blur whip-zoom bursts (`0.3–1.1 s`, sharpness drop to `100–300`, never over-blurred `< 30`) | `7–10` frame (`0.23–0.33 s`) crossfades *into* 2D cutaways, single-frame **hard cuts** *out*; VHS scanline + `1–3 px` jitter rewind (captions composited *above* VFX); `2–3 px` white country strokes + `8–12 px` feathered water/focal outer bloom; weather wipes & liquid-fill/diegetic counters |
| **Characters & Micro-Motion** | **`90–99%`** active idle frames during still shots; **`3–5` rolling counters** (`km`, `%`, `tons`, `×2`) | Pill-bodied 2D vector rig (no neck, round head, stubby arms, no heavy black ink outlines, `1–2 px` tonal strokes + drop shadow); emotion via sclera size, flat half-lids, eyebrows, mouth |
| **Captions (Locked)** | **`22–26 px`** cap height (`~1.2%` of `1920 px`), centered at **`Y = 1350–1410 px`** (`70–73.5%` from top) | Clean white sans-serif + subtle dark drop shadow; **`2–4` words/chunk** (`0.7–1.0 s`), synced within `0.1 s`, **`0.00 s`** to end; ***italic*** for character dialogue |
| **Audio & Loudness** | **`-14.0 ± 0.5 LUFS`**, True Peak **`-1.5 to -1.0 dBTP`**, LRA **`2.5–3.5 LU`** | Mono voice `-19 to -18 dBFS` median; warm stereo music bed **`-20 to -15 dB` under voice**; **`2.5–3.5` clean stereo SFX / `10 s`** |

---

## Rules — ALWAYS / NEVER

### ALWAYS
1. **ALWAYS** open frame `0.00 s` already in motion (mid-zoom/pan + radial motion blur) with the first spoken word and first caption already visible, and land an audio whoosh/hit by `0.35 s`.
2. **ALWAYS** burn in clean white documentary captions (`~23 px`, subtle dark shadow, `70–73.5%` Y, `2–4` words/chunk) from `0.00 s` to the final frame, using ***italic*** for character dialogue.
3. **ALWAYS** structure the script with **two twists**: Twist 1 at `45–53%` AND Twist 2 / Escalation at `66–75%`.
4. **ALWAYS** cast **1 original recurring 2D character** across **3 escalating cutaways** (`~15%`, `~50%`, `~92%`) who visually evolves/ages and delivers a double callback to line 1 and Cutaway #1.
5. **ALWAYS** keep mid-video 2D cutaways **`≤ 5.0 s`** and exit them with a crisp **hard cut** back to the moving map.
6. **ALWAYS** include **`3–5` animated rolling data counters** and keep characters/props/water/clouds **`90%+` alive** with idle micro-animations even when the camera is locked.
7. **ALWAYS** maintain high-key, mobile-readable lighting & color science (`CIELAB L* 55–68`, `< 0.5%` shadow crush, `8–15%` corner vignette, consistent top-left `~315°` key light, complementary warm/neutral ground vs. saturated focal accent, and intentional 10-second color-arc shifts across twists), brisk narration (`180–195 WPM`), and mastered audio (`-14.0 LUFS`, `-1.5 to -1.0 dBTP`, music `-20 to -15 dB` under voice, `2.5–3.5` SFX / `10 s`).
8. **ALWAYS** apply controlled, layered VFX: `0.3–1.1 s` radial-blur whip-zooms (keeping minimum sharpness `≥ 90` so frames stay readable), `7–10` frame crossfades *into* 2D cutaways and single-frame hard cuts *out*, VHS scanline rewind with captions composited *above* the distortion, `2–3 px` white border strokes + `8–12 px` feathered focal bloom, and weather/particle/liquid-fill counter VFX.
9. **ALWAYS** invent **100% original** stories, characters, costumes, names, logos, and scenes.
10. **ALWAYS** stop after every single workflow step and wait for explicit user OK before moving to the next step.
11. **ALWAYS** log every piece of user feedback into [LESSONS.md](./LESSONS.md) as a new permanent rule.

### NEVER
1. **NEVER** open on a static map, silence, or an uncaptioned first second.
2. **NEVER** omit burned-in captions or place them inside the bottom `22%` YouTube Shorts UI zone (`Y > 1500 px`).
3. **NEVER** let the second half (`55–90%`) become a flat chronological list without a second reversal/escalation.
4. **NEVER** hold a static mid-video 2D cutaway longer than `5.5 s`, or waste time on one-off skit characters who never pay off.
5. **NEVER** use a dark/murky analogous palette (`L* < 45`, brightness `< 110 / 255`, `> 2%` shadow crush, heavy `> 25%` corner vignette, or heavy green cast `a* < -5`), heavy black cartoon ink outlines, or disorienting over-blurred whip-zooms (`sharpness < 30`).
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
- Generate the voiceover audio (TTS) at `180–195 WPM` with distinct delivery for narrator vs. character lines, run word-level timestamp alignment, and verify total duration is `80–95 s` with first word at `0.00–0.05 s`.
- Share the audio file + word-timing summary.
- **STOP — ask user for OK on voice, pacing, and pauses.**

### Step 4 — `look`
- Define the visual palette (target mean brightness `135–175 / 255`, ground vs. 1–2 focal accent hex codes), map style, and design the **original 2D SVG pill-character** in all 3 act states (normal, shocked/disrupted, evolved/aged) + 2D cutaway backdrops.
- Show static visual previews of the palette, map frame, character rig expressions, and caption styling (`23 px` white / *italic* at `71.9%` Y).
- **STOP — ask user for OK on the look.**

### Step 5 — `greybox`
- Build `timeline.json` and render a fast **greybox / animatic pass** in Remotion synced to the approved voice track: timed camera moves (`45–55%` moving), whip-zooms, `≤ 5.0 s` mid-video cutaways, hard cuts out, rolling counter timing, placeholder captions, and scratch SFX/music timing.
- **STOP — ask user for OK on pacing, cuts, and rhythm.**

### Step 6 — `test frames`
- Render full-quality still test frames (`1080×1920`) at key moments: `0.00 s` (mid-zoom + caption), `0.50 s` (flag/subject reveal), Cutaway #1, Twist 1 / Cutaway #2, Twist 2 (`~70%`), rolling counter frame, and Cutaway #3 callback ending.
- Verify brightness (`135–175 / 255`), caption placement (`70–73.5%` Y), outlines/shadows, and zero UI overlap.
- **STOP — ask user for OK on final visual polish.**

### Step 7 — `render`
- Render the full `1080×1920 @ 30 fps` Remotion video with all micro-animations (`90%+` idle life), mix mono voice + stereo music (`-20 to -15 dB` under voice) + stereo SFX (`2.5–3.5 / 10 s`) in FFmpeg, and master to `-14.0 ± 0.5 LUFS` (`-1.5 to -1.0 dBTP`, `2.5–3.5 LU`).
- Run the final QA check (loudness, duration, `0.00 s` frame, caption coverage) and deliver the finished `.mp4`.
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
