# Sound, Voice & Audio Mix Reference — TooManyTabs Style

Measured from `ref 2` (Hit) vs. `ref 1` (Flop) using EBU R128 `loudnorm`, stereo mid/side separation, pause-bed RMS, and Whisper word-level alignment.

---

## 1. Hit vs. Flop Measured Audio Metrics

| Metric | `ref 2` (Hit) | `ref 1` (Flop) | Target Range |
| :--- | :---: | :---: | :---: |
| **Integrated Loudness** | **`-14.03 LUFS`** | `-14.07 LUFS` | **`-14.0 ± 0.5 LUFS`** |
| **True Peak** | **`-1.11 dBTP`** | `-2.35 dBTP` | **`-1.5 to -1.0 dBTP`** |
| **Loudness Range (LRA)** | **`2.70 LU`** | `2.70 LU` | **`2.5–3.5 LU`** *(use `loudnorm=LRA=4` to avoid crushing to `< 2.0 LU`)* |
| **Reference Naming Note** | Earlier sections (`ANALYSIS.md` §§1–5) labeled **Flop (US Dollar)** as `ref 1` and **Hit (Giant Lake)** as `ref 2`. From Rules #11–#12 onward, the **3 Viral Refs** are **Ref #1 (*Giant Lake*)**, **Ref #2 (*Japan Electricity*)**, and **Ref #3 (*Houston Port City*)**. |
| **Air Sparkle (`6–16 kHz`)** | Reference measurement only (Mono `-32..-33.5 dBFS` · Side `-52..-55 dBFS`) — **Rule #9 strictly forbids synthetic white-noise shimmer to chase this metric.** |
| **Voice Pace** | **`186.2 WPM`** | `165.7 WPM` | **`180–195 WPM`** |
| **Voice Median RMS** | **`-18.64 dBFS`** (mono) | `-18.68 dBFS` (mono) | **`-19.0 to -18.0 dBFS`** |
| **Music Bed Under Voice** | **`-19.7 to -15.2 dB`** rel. voice | `-21.2 to -15.9 dB` rel. voice | **`-20 to -15 dB` under voice** *(prefer real instrumental documentary bed over `numpy` synth)* |
| **Clean Stereo SFX / 10 s** | **`2.74 / 10 s`** (`25` hits) | `3.31 / 10 s` (`29` hits) | **`2.5–3.5 / 10 s`** *(prefer real stereo foley: surf, wind, metal barrier, ferry horn)* |
| **First SFX Landing** | **`0.20–0.26 s`** at **`-10.43 dBFS`** | `0.62 s` at `-19.00 dBFS` | **`0.15–0.25 s`** *(lead before voice peak)* at **`-12 to -10 dBFS`** |

---

## 2. Voice & Pause Timing

- **Narrator vs. Character Separation:**
  - Narrator: Crisp, energetic, conversational storyteller at `180–195 WPM` (e.g., `en-US-AndrewNeural` `+10%` rate, mono-centered).
  - Recurring Character: Distinct voice/pitch/rate per act (happy/bright in Act 1, frantic/higher in Act 2, dry/deadpan `-2% / -4Hz` in Act 3).
- **Controlled Pauses:**
  - Standard inter-sentence pauses: **`6–21` short natural breaths `≤ 0.55 s`** (keep tight `0.12–0.24 s` pacing for punchy stories; `0.65–0.75 s` reserved strictly for the final callback beat).
  - Apply **smooth de-essed EQ** on TTS (Rule #9): `highpass=f=85,equalizer=f=300:t=q:w=1.2:g=-2.6,equalizer=f=2400:t=q:w=1.0:g=1.6,equalizer=f=5200:t=q:w=1.4:g=-1.2,highshelf=f=7500:g=2.4,deesser=i=0.45:m=0.5:f=0.55,lowpass=f=13500`. *(Never use raw `treble=g=3.5` without a de-esser.)*
  - Final punchline setup beat: **`0.65–0.75 s`** deliberate comedic pause right before the final callback line (`ref 2: 0.74 s` at `88.86–89.60 s`).
- **0.00 s Trim Rule:** Trim leading silence gently (`-58 dB` threshold, never `-45 dB` which clips soft consonants like `"If"`) so the first spoken word lands at `0.00–0.05 s`.

---

## 3. SFX Placement & FFmpeg Mastering Chain

- **Where SFX Land:**
  - `0.15–0.35 s`: Opening zoom whoosh (`-12 to -10 dBFS`).
  - Map whip-zooms: Stereo whooshes (`-18 to -12 dBFS`).
  - Cutaway dissolves & hard cuts: Subtle pop/swoosh or diegetic hit (water splash, rumble, brake screech, crowd/wind).
  - Rolling counters & red `!` alert badges: Crisp soft ticks/blips.
- **FFmpeg Mastering Command (2-Pass Linear, Pipeline 1 V3):**
  1. **Tighten dead TTS pauses on individual narrator clips** (keeps `pauses ≥ 250 ms ≤ 10`, matching Ref's `7`):
     ```powershell
     ffmpeg -y -i clip_raw.wav -af "silenceremove=stop_periods=-1:stop_duration=0.14:stop_threshold=-38dB:detection=rms" clip_tight.wav
     ```
  2. **Preserve natural `LRA 2.5–3.5 LU`:** Apply subtle act-level vocal dynamics (`+0.75 dB` hook/crisis, `-0.7 dB` calm setup, `-1.4 dB` cutaways with `150 ms` smoothing), soft-clip transients gently (`0.78 * tanh(mix/0.78)`), then run **2-pass linear `loudnorm`**:
     ```powershell
     # Pass 1: measure
     ffmpeg -y -i mixed_raw.wav -af "loudnorm=I=-14:TP=-1.5:LRA=4:print_format=json" -f null -
     # Pass 2: apply exact measured values with linear=true
     ffmpeg -y -i mixed_raw.wav -af "loudnorm=I=-14:TP=-1.5:LRA=4:measured_I=<I>:measured_LRA=<LRA>:measured_TP=<TP>:measured_thresh=<TH>:offset=<OFF>:linear=true:print_format=summary" -c:a aac -b:a 192k -ar 44100 final_audio.m4a
     ```

---

## 4. Local Real Foley & SFX Library (`assets/`)

A real studio foley/SFX pack (**874 `.wav` files, ~806.5 MB**) is tracked via **Git LFS** in this repo at:
`./assets/BVKER - Footsteps Foley Sound Effects/` *(local Windows mirror: `H:\Video\TooManyTab-Styles\assets\...`)*.

**Default Priority:** ALWAYS prefer real stereo `.wav` files from this library over synthetic `numpy` SFX bursts. Ignore any `__MACOSX/` or `._*` AppleDouble metadata stubs (`120–312 B`).

| TooManyTabs Event | Real Library Subfolder | Usage |
| :--- | :--- | :--- |
| **Opening & Whip-Zoom Whooshes** | `Synth Sounds\Transitions` | First SFX `≤ 0.25 s`, map camera glides |
| **Flag / Pin / Pill Pop-Ins** | `Real Sounds\Pops` | Soft playful pop on country/stat reveals |
| **Rolling Counter Ticks** | `Real Sounds\Clicks` | Subtle crisp ticks during number rolls |
| **Barrier Slam / Map Stamp** | `Real Sounds\Thud` | Heavy grounded impact hits |
| **Twist 2 Crisis Reveal** | `Synth Sounds\Bass Drops` | Dramatic low-end drop on turning point |
| **Alert `!` Badge / Border Ping** | `Synth Sounds\Beep` | Crisp attention blip on `!` callouts |
| **1980s / VHS Rewind Texture** | `Synth Sounds\Vinyl Crackles` | Analog crackle bed during rewind/archival beats |
| **Traffic / Border Queue Foley** | `Real Sounds\Car` & `Real Sounds\Urban` | Realistic cutaway background motion |
| **Outdoor / Nature Ambience** | `Real Sounds\Forest` | Quiet background ambience in outdoor cutaways |
| **Tension Bed Layer** | `Synth Sounds\Drones` | Low-volume tonal bed during crisis acts (`-26 to -22 dB`) |

---

## 5. Rules (Sound & Audio Mix)
- **ALWAYS** pull real Foley/SFX from `assets/BVKER - Footsteps Foley Sound Effects/` first before falling back to synthetic `numpy` SFX.
- **ALWAYS** process TTS voice with gentle de-essed EQ (`highpass=f=85`, cut `300 Hz -2.6 dB`, presence `2400 Hz +1.6 dB`, soften `5200 Hz -1.2 dB`, `highshelf=7500 Hz +2.4 dB`, `deesser=i=0.45:m=0.5:f=0.55`, `lowpass=f=13500`), low-pass outdoor/urban ambience at `6000 Hz`, and separate Cutaway character pitch per act (Act 1 `+10%`, Act 2 `+22%`, Act 3 deadpan).
- **ALWAYS** master to `-14.0 LUFS` and **`TP=-1.5 dBTP`** via 2-pass linear `loudnorm` so AAC encoding stays safely below `-1.0 dBTP`.
- **NEVER** inject filtered white-noise `air shimmer` or boost raw TTS treble sharply just to hit synthetic `Air Side` / `Centroid` metrics.
- **ALWAYS** strip dead internal TTS pauses (`silenceremove`) while preserving the `0.65–0.75 s` comedic beat before the final callback line.
- **ALWAYS** land the first loud SFX whoosh by `0.35 s`.
- **NEVER** let narration drop below `170 WPM` or bury voice under music louder than `-14 dB` relative to speech.

---

## 6. Multi-Ref Universal Audio Laws (Ref #1 vs. Ref #2 Japan)

Measured across both viral references (`H:\Video\japan_ref_analysis.md`) — separates rock-solid invariants from context-driven dynamics:

| Metric | Ref #1 (*Giant Lake*) | Ref #2 (*Japan Electricity*) | Universal Audio Rule |
| :--- | ---: | ---: | :--- |
| **Loudness (LUFS)** | `-14.03 LUFS` | **`-14.08 LUFS`** | **`-14.0 ± 0.1 LUFS`** |
| **True Peak (`dBTP`)** | **`-1.11 dBTP`** | **`-1.11 dBTP`** | **`-1.1 dBTP` ceiling** (`-1.5 dBTP` pre-AAC target) |
| **LRA / Clip Samples** | `2.70 LU` / `0` | **`2.40 LU` / `0`** | **`2.4–3.0 LU`**, `0` clip |
| **Pauses `≥ 250 ms`** | `8` (max `0.40 s`) | **`21` (`0.25–0.35 s`, max `0.55 s`)** | **Flexible:** `7–21` short natural breaths `≤ 0.55 s` (`0.65–0.75 s` strictly for final callback beat) |
| **`F0` Mean / Std (`st`)** | `144.0 / 38.4 Hz` (`10.81`) | **`145.3 / 39.0 Hz` (`11.39`)** | **`~145 / 39 Hz` (`10.5–11.5 st`)** |
| **Centroid / Rolloff 85%** | `2345.6 / 4974.2 Hz` | **`2131.6 / 4069.8 Hz`** | **`2100–2400 Hz` / `4000–5000 Hz`** |
| **Air Mono / Side (`6–16 kHz`)** | `-32.80 / -52.15 dBFS` | **`-33.40 / -54.89 dBFS`** | Reference only — **Rule #9 strictly forbids white-noise air shimmer** |
| **Stereo `Side − Mid`** | `-27.73 dB` | **`-24.95 dB`** *(crisis **`-22.70 dB`**)* | Widen stereo field during disaster/electrical beats |
| **SFX / 10 s (side spikes)** | `2.74 / 10 s` | **`5.22 / 10 s`** (`51` hits) | Base `2.5–3.5 / 10 s`; **crisis bursts up to `5.2 / 10 s`** (`0.45–0.90 s` apart) |

### 6.1 Ref #2 Per-Segment Expressive Voice Profile

| Segment | Dur | RMS | Peak | `F0` mean / std (`st`) | Centroid / Rolloff | `Side − Mid` | Pauses |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Hook Map (`0–18.5 s`)** | `18.5 s` | `-16.81` | `-1.14` | `148.1 / 38.4 Hz` (`11.12`) | `2186 / 4307 Hz` | `-27.75 dB` | `5` |
| **Vintage Map (`19–38.5 s`)** | `19.5 s` | `-16.78` | `-1.31` | `140.5 / 37.6 Hz` (`11.76`) | `2292 / 4253 Hz` | `-25.77 dB` | `4` |
| **Cutaway #1 Factory (`38.5–46 s`)** | `7.5 s` | **`-16.60`** | `-1.18` | **`170.1 / 54.8 Hz` (`13.00`)** | `2265 / 4231 Hz` | `-30.44 dB` | `3` |
| **Vintage Map (`46–54.5 s`)** | `8.5 s` | `-17.66` | `-1.22` | `143.1 / 47.1 Hz` (`12.26`) | `2129 / 4199 Hz` | `-24.16 dB` | `1` |
| **Cutaway #2 Diet (`55–63.5 s`)** | `8.5 s` | `-17.65` | `-1.44` | **`135.8 / 34.4 Hz` (`9.66`)** | `1970 / 3488 Hz` | `-28.89 dB` | `1` |
| **Crisis Map (`63.5–97.6 s`)** | `34.1 s` | `-17.26` | `-1.15` | `140.2 / 34.5 Hz` (`10.03`) | `2092 / 4145 Hz` | **`-22.70 dB`** | `6` |

- **Confirmed Expressive Pattern Across Both Viral Refs:**
  1. **Cutaway #1 Pitch Jump:** Sharp lift in mean & spread vs. Map narrator (`Ref #1: 152.5 / 57.8 Hz`, `Ref #2: 170.1 / 54.8 Hz` vs. `~141 / 38 Hz`).
  2. **Dark/War Mood Dip:** Lower pitch & darker spectrum on sombre eras (`1945` post-war Diet drops to `135.8 Hz`, `Centroid 1970 Hz`).
  3. **Crisis Stereo Expansion:** Continuous disaster/electrical real-SFX bursts open `Side − Mid` to `-22.70 dB` (`Air Side -51.8 dBFS`) without needing any synthetic hiss.

### 6.2 Ref #3 (*Houston Port City*) Per-Segment Audio Confirmation (`101.45 s`)

- **Global 3-Ref Super-Invariants:** `-14.07 LUFS`, `LRA 2.50 LU`, `0` clip, **`6` pauses `≥ 250 ms` (max `0.33 s`)**, **`59` side SFX (`5.82 / 10 s`, first at `0.37 s`)**, true bandpass Air (`6–16 kHz`) Mono **`-32.13 dBFS`** / Side **`-52.62 dBFS`**.

| Segment | Dur | RMS | Peak | `F0` mean/std (`st`) | Centroid | `Side − Mid` |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Hook Map (`0–16.5 s`)** | `16.5 s` | `-16.56` | `-1.31` | `152.7 / 55.3 Hz` (`13.24`) | `2887.5` | `-23.84 dB` |
| **Vintage Map 1 (`16.5–39.7 s`)** | `23.2 s` | `-16.87` | `-1.09` | `149.4 / 68.4 Hz` (`14.34`) | `2848.2` | `-22.73 dB` |
| **Cutaway #1 Tycoon (`39.7–43.9 s`)** | `4.2 s` | `-16.88` | **`-0.37`** | **`194.8 / 68.1 Hz` (`14.95`)** | `3139.4` | `-29.03 dB` |
| **Hurricane Map (`43.9–48.2 s`)** | `4.3 s` | `-17.21` | `-1.37` | `160.9 / 83.5 Hz` (`24.15`) | `2426.9` | `-20.39 dB` |
| **Cross-Sec Storm (`48.2–54.1 s`)** | `5.9 s` | `-18.05` | `-2.67` | **`131.8 / 44.0 Hz` (`9.61`)** | **`3293.9`** | **`-19.86 dB`** |
| **Crisis Map (`54.1–59.9 s`)** | `5.8 s` | `-18.70` | `-2.17` | `141.8 / 77.0 Hz` (`18.77`) | `2818.9` | **`-16.55 dB`** |
| **Cross-Sec Seawall (`59.9–68.1 s`)** | `8.2 s` | `-16.93` | `-1.44` | `140.1 / 34.8 Hz` (`10.93`) | `2899.9` | `-32.43 dB` |
| **Oil / Channel Map (`68.1–94.6 s`)** | `26.5 s` | `-17.02` | `-1.35` | `145.9 / 56.9 Hz` (`12.31`) | `2544.8` | `-24.23 dB` |
| **Modern Callback (`94.6–101.4 s`)** | `6.8 s` | `-18.54` | `-1.51` | `146.5 / 72.7 Hz` (`13.94`) | `2856.2` | `-22.42 dB` |

- **3/3 Key Audio Takeaways:** Cutaway #1 expressive spike (`194.8 Hz`), storm/disaster real stereo widening (`-19.86 dB` → **`-16.55 dB`**), then instantly tight & clean during engineering explanation (`-32.43 dB`).
