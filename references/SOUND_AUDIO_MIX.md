# Sound, Voice & Audio Mix Reference — TooManyTabs Style

Measured from `ref 2` (Hit) vs. `ref 1` (Flop) using EBU R128 `loudnorm`, stereo mid/side separation, pause-bed RMS, and Whisper word-level alignment.

---

## 1. Hit vs. Flop Measured Audio Metrics

| Metric | `ref 2` (Hit) | `ref 1` (Flop) | Target Range |
| :--- | :---: | :---: | :---: |
| **Integrated Loudness** | **`-14.03 LUFS`** | `-14.07 LUFS` | **`-14.0 ± 0.5 LUFS`** |
| **True Peak** | **`-1.11 dBTP`** | `-2.35 dBTP` | **`-1.5 to -1.0 dBTP`** |
| **Loudness Range (LRA)** | **`2.70 LU`** | `2.70 LU` | **`2.5–3.5 LU`** *(use `loudnorm=LRA=4` to avoid crushing to `< 2.0 LU`)* |
| **Air Sparkle (`6–16 kHz` Mono / Stereo)** | **`-31.9 / -51.7 dBFS`** | — | **Mono `≥ -34.5 dBFS` · Stereo `≥ -54.0 dBFS`** |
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
  - Standard inter-sentence pauses: **`0.12–0.24 s`** (keep **`≤ 10` pauses `≥ 0.25 s`** total so narration flows seamlessly — never insert fixed `0.35–0.45 s` gaps between every TTS sentence).
  - Add subtle broadcast Air EQ on TTS (`highpass=f=75,equalizer=f=3200:t=q:w=1.2:g=1.8,treble=g=3.5:f=7000`) to match real studio mic sparkle.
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
     ffmpeg -y -i mixed_raw.wav -af "loudnorm=I=-14:TP=-1.2:LRA=5:print_format=json" -f null -
     # Pass 2: apply exact measured values with linear=true
     ffmpeg -y -i mixed_raw.wav -af "loudnorm=I=-14:TP=-1.2:LRA=5:measured_I=<I>:measured_LRA=<LRA>:measured_TP=<TP>:measured_thresh=<TH>:offset=<OFF>:linear=true:print_format=summary" -c:a aac -b:a 192k -ar 44100 final_audio.m4a
     ```

---

## 4. Rules (Sound & Audio Mix)
- **ALWAYS** keep voice mono-centered and stereo SFX/music wide around it, mastered to `-14.0 LUFS` and `-1.5 to -1.0 dBTP` via 2-pass linear `loudnorm`.
- **ALWAYS** strip dead internal TTS pauses (`silenceremove`) while preserving the `0.65–0.75 s` comedic beat before the final callback line.
- **ALWAYS** land the first loud SFX whoosh by `0.35 s`.
- **NEVER** let narration drop below `170 WPM` or bury voice under music louder than `-14 dB` relative to speech.
