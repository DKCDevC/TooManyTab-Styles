# Pipeline 1 (Code-Driven Remotion) Reference — TooManyTabs Style

Locked production architecture for rendering `1080×1920 @ 30 fps` TooManyTabs Style Shorts deterministically from code.

---

## 1. Stack Overview

| Layer | Technology | Role |
| :--- | :--- | :--- |
| **Video Engine** | **Remotion** (React + TypeScript) | Deterministic `1080×1920`, `30 fps`, `2,400–2,850` frames (`80–95 s`) |
| **3D Relief Map** | **MapLibre GL JS** (WebGL 3D satellite + DEM tiles) or seamless opacity-faded multi-tier relief pyramids | Per-frame camera keyframes (`center`, `zoom`, `pitch`, `bearing`), real **vector-clipped flag masks** (`2–3 px` white stroke), `8–12 px` bloom, 3D isometric miniatures; **no radial-gradient blurry tile edges** |
| **2D Cutaways & Rigs** | Modular **React + SVG** components | Pill-bodied characters (`idleBob`, `blink`, `mouthOpen`, `eyeState`, `ageVariant`), sky gradients, rolling props, subtle `10%` corner vignette |
| **Motion & VFX** | React + CSS/SVG filters | Radial-blur whip-zoom overlay (`0.3–1.1 s`), VHS scanline + `1–3 px` jitter, weather/frost wipes, rolling counters, liquid-fill numerals |
| **Captions** | `<DocumentaryCaptions />` driven by `word_timings.json` | **`21–24 px` actual cap height** (**`38–40 px` CSS**), white `#FFF`, 360° dual-layer shadow, `Y = 71.9%`, *italic* for character dialogue, z-index above VFX |
| **Voice & Timing** | **Edge-TTS** (`edge_tts`) + **Faster-Whisper** alignment | Narrator (`en-US-AndrewNeural` `+10%`) + Character (expressive pitch lift `+10–22%` / `+15..+45 Hz` on Cutaway #1), `-58 dB` trim -> `voice.wav` + `word_timings.json` |
| **Audio Master** | **FFmpeg** + Real Documentary Music / Foley Pack | Mix mono de-essed voice (Rule #9) + real stereo music (`-20 to -15 dB` under voice) + real stereo foley/SFX from `./assets/` (`2.5–5.8 / 10 s`) -> `loudnorm=I=-14:TP=-1.5:LRA=4` |

---

## 2. Standard `timeline.json` Schema

Every Short stores a single source-of-truth `timeline.json` feeding Remotion:

```json
{
  "meta": { "id": "short-slug", "fps": 30, "width": 1080, "height": 1920, "duration_s": 90.0 },
  "palette": { "ground": "#E8EEF2", "accent1": "#D93829", "accent2": "#14B8D4", "sky": "#CADBDE" },
  "scenes": [
    {
      "id": "hook_map",
      "type": "map | cutaway",
      "start_s": 0.0,
      "end_s": 14.5,
      "transition_in": "mid_zoom | crossfade_8f | hard_cut | whip_zoom",
      "camera_keyframes": [
        { "t": 0.0, "lng": 20.225, "lat": 67.855, "zoom": 4.2, "pitch": 45, "blur": 0.35 },
        { "t": 2.8, "lng": 20.225, "lat": 67.855, "zoom": 11.5, "pitch": 55, "blur": 0.0 }
      ],
      "counters": [{ "start_s": 7.5, "end_s": 10.0, "from": 0, "to": 3.0, "suffix": " km" }],
      "vfx": [{ "type": "vhs_rewind", "start_s": 13.5, "end_s": 14.4 }]
    }
  ],
  "sfx": [
    { "t": 0.26, "file": "whoosh_open.wav", "gain_db": -10.5 }
  ],
  "captions_file": "./audio/word_timings.json"
}
```

---

## 3. Step-to-Pipeline Mapping

- **Step 3 (`voice`):** `generate_voice.py` -> `audio/voice.wav`, `audio/voice.mp3`, `audio/word_timings.json`.
- **Step 4 (`look`):** Palette JSON + SVG character states (`act1`, `act2`, `act3`) + static lookboard PNGs.
- **Step 5 (`greybox`):** `timeline.json` + fast Remotion draft render (`720p` or low-bitrate preview) with approved voice.
- **Step 6 (`test frames`):** `npx remotion still` at key timestamps (`0.00 s`, `0.50 s`, Cutaways #1–#3, Twist 2, rolling counter) -> **automated OpenCV Hard QA Gate** (`Canny edge ≥ 5.0%` map / `≥ 2.5%` cutaway, `a* -2.5..+2.5`, Twist 2 `sat ≥ 95`, Ending `b* ≥ +2.0`, caption cap `21–24 px`).
- **Step 7 (`render`):** Full `1080×1920 @ 30 fps` Remotion render (`CRF 22` H.264, Rec. 709) + FFmpeg 2-pass linear `-14.0 LUFS` (`TP=-1.5 dBTP`, `LRA 2.4–3.0 LU`) audio master mux -> final `.mp4` + automated QA check **plus visual inspection of 5–6 extracted frames** against [LESSONS.md](../LESSONS.md) Rules #6, #9, #10, #11 & #12.

---

## 4. Pure-Code V3 Patterns (No `image-generator`)

- **Non-tiling Territory Flag Masks:** Set `patternUnits="objectBoundingBox" patternContentUnits="objectBoundingBox" width="1" height="1"` on SVG `<pattern>` flags so each country/state shows exactly one stretched flag silhouette.
- **Seamless Multi-Tier Map Crossfade (Rule #10):** Bring mid-tier `z=7/8` plates in early (`zoom 5.8–6.8`) so `1–2 s` zoom stays sharp, and delay high-res `z=11` detail ramp-in until full viewport coverage (`zoom ≥ 10.6`) so zero rectangular edges ever appear.
- **Optical Radial Zoom Blur (CSS/Remotion):** Stack the razor-sharp center map plane beneath 2 slightly scaled outer shells using `WebkitMaskImage: radial-gradient(circle at 50% 48%, transparent 24%, black 82%)` + `filter: blur(3.2px)` driven by camera `blur` velocity.
- **Crisis Zone Overlay:** Use an axis-aligned `<linearGradient>` clipped cleanly to the border coordinate (`stroke="none"`) instead of stroking a rough background polygon across inland cities.
- **Procedural SVG Cutaway Textures:** Lift 2D cutaway `Canny edge` to `4.0–5.5%` using `<pattern>` chain-link fences, perspective cobblestone masonry, and organic `240×160` irregular pebble/sand scatter (never uniform horizontal grid lines inside repeating sand tiles).
- **Liquid-Fill Rolling Counters:** Clip an animated SVG wave `<path>` inside rolling display numerals (`25 mi`, `-80%`, `19 mo`) for kinetic data beats.
- **Lean H.264 Export:** Use `--crf=22 --color-space=bt709` (`~55–60 MB` for `85 s` vs. `~97 MB` at `CRF 20`).
