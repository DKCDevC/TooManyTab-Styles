# Vertical Shorts Style Analysis — Hits vs. Flops

> **Naming Clarification (Multi-Ref Update):** In §§1–5 below (original benchmark), `ref 1` = **FLOP (US Dollar)** and `ref 2` = **HIT (Giant Lake)**. In §§6–7 and `LESSONS.md` Rules #11–#12, the **3 Viral Refs** are numbered chronologically: **Ref #1 (*Giant Lake*)**, **Ref #2 (*Japan Electricity*)**, and **Ref #3 (*Houston Port City*)**.

**References analyzed (30 fps full-frame extraction, scene-change & optical-flow analysis, EBU R128 loudness, stereo SFX/bed separation, word-level Whisper transcription):**
- **HIT (Viral):** `D:\ref 2.mp4` — 91.13 s (2,734 frames), 1080×1920 (9:16), 30 fps, AV1 + AAC 44.1 kHz stereo
- **FLOP (Few Views):** `D:\ref 1.mp4` — 87.53 s (2,626 frames), 1080×1920 (9:16), 30 fps, AV1 + AAC 44.1 kHz stereo

> **Core Genre Grammar (shared by both):** 3D satellite-relief map explainers (geopolitics/geography/history) combined with 2D vector pill-bodied character cutaways, radial-blur whip-zooms across the globe, diegetic map counters/labels, VHS-scanline time-rewind transitions, and dry comedic character beats.

---

## 1. Per-Video Measurements

### Video A — HIT (Viral): `D:\ref 2.mp4`

| Category | Metric | Measured Value (with Timestamp) |
| :--- | :--- | :--- |
| **First Second** | On screen at `0.00 s` | 3D satellite relief map of Central Asia **already mid-zoom** with radial motion blur; country flag mask pops in by `0.50 s` |
| | First word | `"If"` at `0.00 s` (`0.00–0.18 s`) |
| | First caption | `"If you looked"` **already visible at `0.00 s`**; switches to `"at a map of Uzbekistan"` at `0.50 s` |
| **Shots & Camera** | Total shots / major segments | **8 segments** (7 map/cutaway blocks + final dissolve cutaway at `82.47 s`), avg `11.39 s` (range `2.10–27.50 s`) |
| | Hard cuts vs. transitions | **2 hard cuts** (`18.77 s`, `48.37 s` — both exiting 2D character cutaways back to map); **6 smooth transitions** (crossfades/dissolves into 2D vignettes at `14.00 s`, `46.27 s`, `82.47–82.73 s`, plus radial-blur whip-zooms & VHS scanline rewind at `10.8–11.6 s`) |
| | Camera moves / min | **18.4 moves/min** (28 distinct sustained camera moves across `91.13 s`) |
| | % of time camera is still | **50.5% still** (camera moving **49.5%** of total runtime; map segments only **31.8–61.0% still**) |
| **Voice** | Words per minute (WPM) | **186.2 WPM** overall (`187.3 WPM` speaking span; **283 words** in `91.18 s`) |
| | Sentence length | **19 sentences**, avg **14.79 words** (min `4`, max `26`); mixes flowing causal narration (`18–26` words) with punchy `4–5` word character dialogue bursts (`16.6 s`, `46.2 s`, `88.5 s`) |
| | Pauses | **26 pauses ≥ 0.30 s** (`10` pauses ≥ `0.50 s`); longest pause `0.74 s` (`88.86–89.60 s`, dramatic comedic beat after `"Fine,"` before `"I sell fish now."`) |
| | Tone | Energetic, brisk, conversational storyteller; shifts cleanly into deadpan/exasperated character voices on 3 dialogue beats (`16.6 s`, `46.2 s`, `88.5 s`); tight vocal dynamics (`7.21 dB` RMS std) |
| **Script** | Hook (`0.00–10.28 s`, 0–11%) | Counterfactual visual paradox: *"If you looked at a map of Uzbekistan in 1950, or 1350, you'd see just barren desert. So why is there a giant 250 km long lake there today?"* Paired with live animated rolling distance counter (`25 -> 215 -> 250 km` at `8.0–10.0 s`) |
| | Setup (`10.86–32.50 s`, 12–36%) | Time-rewind (`10.8 s`) to dry salt flat (`1969`), introduces **recurring character** (`14.0–18.8 s`, *"Best salt in the desert!"*), then Soviet dam + emergency desert spillway (`19.2–32.5 s`) |
| | Twist 1 (`32.88–48.37 s`, **36–53%**) | Massive 1969 flood forces engineers to open desert gates (`43.98 s`, **48%**); **recurring character cutaway #2** at `46.27 s` (**51%**) waist-deep in water: *"Hey, that's my salt!"* |
| | Twist 2 / Escalation (`62.76–82.28 s`, **69–90%**) | After 20 years of shrinking (`59–62 s`), **USSR collapses (`62.76 s`, 69%)** -> upstream mountain republic releases water in winter -> frozen downstream river -> gates open repeatedly -> **lake doubles in size (`×2` at `82.0 s`)** |
| | Ending & callback (`82.74–90.66 s`, 91–100%) | Modern beach/fishery (`~1,000 tons/yr` rolling counter at `84–86 s`), tourists on camels, **recurring character #3 (now aged with white beard!)** in a fishing boat: *"Fine, I sell fish now."* **Yes — double callback** to both the `0.0 s` desert-vs-lake hook AND the `16.6 s` salt-seller character! |
| **Picture** | Colours & light | **Bright, sunlit, high-contrast palette**: mean brightness **163.0 / 255**, mean saturation `90.4 / 255`. Dominant: warm desert sand (`#a08f6a` 39.6%, `#807450` 21.5%, `#b9b097` 14.3%), pale sky (`#cadbde` 9.1%), deep olive (`#454a31` 8.1%), **electric cerulean water (`#238ed4` 7.4%)** that pops violently against the tan desert. Soft corner vignette on 2D vignettes |
| | Outlines | **No heavy black cartoon ink outlines.** Clean flat/soft-gradient vector fills with subtle `1–2 px` tonal darker strokes on clothing/details + soft Gaussian drop shadows behind characters, props, and country flag masks (`2–3 px` glowing white map borders) |
| | Character build | Pill/bell-shaped torso (no neck, stubby cylindrical arms with round ball hands, legs hidden behind counter/water/boat), round head with semicircular ears, cultural costume details (striped tunic, patterned cap), companion animals (donkey, camels) |
| | Facial emotion | Driven by **eye sclera + eyelids + mouth**: happy = black ovals with white specular dot + toothy smile (`17.5 s`); shocked = enlarged white sclera circles + wide-open mouth with pink tongue + both arms up (`47.5 s`); resigned = flat horizontal half-closed eyelids + flat mouth + limp arm raise (`89.5 s`). Visual aging cue (dark beard -> white beard) |
| **Motion** | Micro-animations | Continuous idle life even on 97–99% still-camera cutaways: character eyes/mouth/body active **96–99% of frames** (`14.2–18.5 s`, `83.2–90.8 s`), donkey breathing/wiggling **98%**, water ripples **61%**, clouds drifting **12%**, fish arcing into boat (`84–85 s`), snow/frost freeze wipe across map (`72–74 s`) |
| | Word-synced reactions | Arms raise on exclamations (`17.0 s`, `47.0 s`, `89.5 s`), red `!` warning badge pops on `"too small"` / `"flooded"` (`40–43 s`), animated rolling counters (`25->250 km` at `8–10 s`; `20%->60%` at `53–55 s`; `10->240 km` at `56–58 s`; `×2` at `82 s`; `~750->1,000 tons` at `84–85 s`) |
| **Captions** | Size & style | Clean white sans-serif, subtle dark drop shadow, **cap height ~23 px** (`~30 px` with descenders = **1.2–1.6% of 1920 px height**). **Regular** for narrator, **Italic** for character dialogue (`47.5 s`, `89.5 s`) |
| | Position | Horizontally centered at **Y = 1380.5 px (71.9% from top)** — safely above YouTube Shorts bottom UI chrome |
| | Words & timing | **~109 chunks** across `91.1 s` -> **2.60 words/caption** (range `1–5` words), **0.84 s avg duration**, appearing at **`0.00 s`** within `0.0–0.1 s` of spoken words |
| **Sound** | Loudness (LUFS) | **-14.03 LUFS** integrated, **-1.11 dBTP** true peak, **2.70 LU** loudness range (tightly mastered for YouTube Shorts) |
| | Music level under voice | Voice median `-18.64 dBFS`; pause bed `-38.33 dBFS` (p25) / `-33.86 dBFS` (median) -> **-19.7 dB to -15.2 dB under voice** (subtle, warm low-mid bed at `-42.8 dBFS` in 40–180 Hz) |
| | SFX per 10 s & landings | **2.74 clean SFX / 10 s** (25 stereo/pause hits: 15 stereo SFX + 11 pause hits); **first SFX hits at `0.26 s`** (`-10.43 dBFS` zoom whoosh). Lands on whip-zooms (`0.26 s`, `1.84 s`, `19.22 s`, `33.54 s`, `64.02 s`, `75.40 s`), cutaway dissolves (`14.12 s`, `43.78 s`, `82.62 s`), and water/fish splashes (`84.12 s`, `84.68 s`) |
| **Pace** | Total length | **91.13 s** (`1:31`) |
| | How often something new happens | Major visual motion burst every **4.34 s** (max static gap `4.70 s`); caption chunk updates every **0.84 s**; on-screen graphic/counter/label/animation beat every **~1.5–2.5 s** |

#### Shot-by-Shot Log — `D:\ref 2.mp4` (HIT)

| # | Start (s) | End (s) | Dur (s) | Transition In | Still % | Visual Content |
| :-: | :-: | :-: | :-: | :--- | :-: | :--- |
| 1 | `0.00` | `14.00` | `14.00` | Mid-zoom open (`0.00 s`) | 53.2% | Zoom into Uzbekistan flag -> 1950/1350 desert + camels -> animated `250 km` lake fill -> VHS rewind to `1969` dry salt flat |
| 2 | `14.00` | `18.77` | `4.77` | Soft crossfade | 98.6% | **2D Cutaway #1:** Uzbek salt seller + donkey on cracked salt flat (*"Best salt in the desert!"*) |
| 3 | `18.77` | `46.27` | `27.50` | **Hard cut** | 31.8% | Continuous map choreography: 1960s Soviet flag + dam -> Kyzylorda -> emergency spillway gates -> 1969 storm clouds + flood -> red `!` warning -> gates open |
| 4 | `46.27` | `48.37` | `2.10` | Fast dissolve | 96.7% | **2D Cutaway #2:** Same salt seller waist-deep in floodwater, shocked (*"Hey, that's my salt!"*) |
| 5 | `48.37` | `65.70` | `17.33` | **Hard cut** | 39.5% | `APR–DEC 1969` animated lake fill -> `20%–60%` droplets -> `240 km` counter -> `1973–1989` lake shrinks -> red USSR map collapses into Central Asian republics |
| 6 | `65.70` | `74.77` | `9.07` | Whip-zoom | 61.0% | Kyrgyzstan flag -> mountain reservoir dam -> winter frost/snow freeze sweeps map (`72–74 s`) |
| 7 | `74.77` | `82.47` | `7.70` | Whip-zoom | 66.0% | Frozen downstream river -> desert gates reopen -> lake doubles (`×2` at `82.0 s`) |
| 8 | `82.47` | `91.13` | `8.67` | 0.27 s crossfade (`82.47–82.73 s`) | ~95% | **2D Cutaway #3:** Aged white-bearded salt seller in fishing boat (`~1,000 tons/yr` jumping fish) + tourists on camels (*"Fine, I sell fish now."*) |

---

### Video B — FLOP (Few Views): `D:\ref 1.mp4`

| Category | Metric | Measured Value (with Timestamp) |
| :--- | :--- | :--- |
| **First Second** | On screen at `0.00 s` | **Static** 3D satellite map of North America with green-tinted US border; $1 bill pops in at `0.3–0.5 s` |
| | First word | `"This"` at `0.00 s` (`0.00–0.36 s`) |
| | First caption | **NONE** — `0` burned-in captions in the entire `87.53 s` video (only sparse map/diegetic labels starting with `Jáchymov` at `7.0 s`) |
| **Shots & Camera** | Total shots / major segments | **7 segments**, avg `12.50 s` (range `0.93–34.00 s`; longest uninterrupted map run `34.00 s` at `48.27–82.27 s`) |
| | Hard cuts vs. transitions | **1 hard cut** (`48.27 s` exiting mint room); **5 smooth transitions** (whip-zooms at `12.13 s`, `13.07 s`, `82.27 s`; dissolves into 2D interiors at `39.67 s`, `83.73 s`; VHS rewind at `12.5–13.5 s`) |
| | Camera moves / min | **23.3 moves/min** (34 short bursts, often brief `0.2–0.8 s` twitches separated by long holds) |
| | % of time camera is still | **62.1% still** (camera static nearly two-thirds of the video; mint room `39.67–48.27 s` is **100.0% still for 8.60 s**) |
| **Voice** | Words per minute (WPM) | **165.7 WPM** overall (`166.7 WPM` speaking span; **242 words** in `87.61 s`) — **20.5 WPM slower than Hit** |
| | Sentence length | **28 sentences**, avg **8.57 words** (min `2`, max `22`) — noticeably choppier, staccato phrasing |
| | Pauses | **36+ pauses ≥ 0.25 s** (frequent `0.36–0.52 s` stops between almost every short sentence; `0.68 s` pause at `47.92–48.60 s`) |
| | Tone | Informative, slightly flatter encyclopedia cadence; brief dialogue exchange at `39.6–47.9 s` feels like a slow skit (`8.6 s`), then returns to linear lecturing (`48.6–82.0 s`); `7.55 dB` RMS std |
| **Script** | Hook (`0.00–11.56 s`, 0–13%) | Fact + question: *"This is the US dollar, the most used money on Earth, and this tiny Czech town is where it got its name. So why would American dollars be named after a town 4,000 miles away?"* Slower to reach the mystery (`11.56 s`) |
| | Setup (`12.00–39.22 s`, 14–45%) | Rewind 500 years (`1516`) -> silver strike -> town grows to 18,000 -> king blocks raw silver export -> count mints 1 oz coins (`1520`) |
| | Twist 1 (`39.62–47.92 s`, **45–55%**) | Naming gag in stone mint room: *"Joachimsthaler -> Too long -> Call it the Thaler."* **Mild etymological joke, not a high-stakes reversal** |
| | Twist 2 / Escalation | **NONE.** From `48.60 s` to `82.27 s` (**55–94% of video**), the script is a flat chronological list: Dutch *daalder* -> Swedish *daler* -> English *dollar* -> Spanish silver -> US Congress `1792` -> 20+ countries. Zero tension or second reversal |
| | Ending & callback (`82.7–87.12 s`, 94–100%) | Irony tag in Czech shop with **two brand-new characters** (tourist + shopkeeper): *"Here, you pay in crowns."* Calls back conceptually to line 1 (Czech town / dollar), but **no recurring character payoff** |
| **Picture** | Colours & light | **Dark, muted forest-and-stone palette**: mean brightness **90.5 / 255** (**44% darker than Hit!**), mean saturation `121.2 / 255`. Dominant: dark teal/forest (`#1d3f42` 42.4%, `#142016` 18.1%, `#4b5c49` 17.8%), muted ocean (`#2b6d9c` 8.6%). Dark brown brick interior (`40–48 s`) feels dim on mobile |
| | Outlines | Same clean vector style (no heavy black outlines, soft gradients, subtle drop shadows, glowing white map outlines) |
| | Character build | Identical pill-bodied 2D vector rig; **multiple disconnected one-off characters** (miners, count, king, assistant, Englishman, tourist, shopkeeper — none recur across acts) |
| | Facial emotion | Expressive eyebrows + frown/smile + pink cheek blush (`45.0 s`, `86.0 s`), less extreme comedic contrast than Hit's wide-eyed panic + half-lidded resignation |
| **Motion** | Micro-animations | Still-camera mint room (`40–48 s`) has continuous idle breathing (**98%**), eyes/mouth (**88–96%**), flickering candles (**44%**), falling 3D chrome letters `"JOACHIMS"` (`44–45 s`) |
| | Word-synced reactions | Dollar bills scatter on globe (`3.0 s`), population counter `7,500 -> 17,000` (`25–26 s`), red border barrier + no-entry sign (`32–33 s`), coins spin on countries (`56–68 s`) |
| **Captions** | Size & style | **NONE (0 burned-in captions).** Only diegetic titles (`1516`, `THALER`, `daalder`, `daler`, `dollar`, `1792`, `Kč`) |
| | Position / Words / Timing | N/A — completely absent |
| **Sound** | Loudness (LUFS) | **-14.07 LUFS** integrated, **-2.35 dBTP** true peak (`1.24 dB` softer peaks than Hit), **2.70 LU** LRA |
| | Music level under voice | Voice median `-18.68 dBFS`; pause bed `-39.89 dBFS` (p25) / `-34.59 dBFS` (median) -> **-21.2 dB to -15.9 dB under voice** (`1.5 dB` quieter bed than Hit) |
| | SFX per 10 s & landings | **3.31 clean SFX / 10 s** (29 stereo/pause hits: 20 stereo + 9 pause); first SFX lands later & quieter at **`0.62 s`** (`-19.0 dBFS`, `8.6 dB` quieter than Hit's opening hit) |
| **Pace** | Total length | **87.53 s** (`1:28`) |
| | How often something new happens | Major visual motion burst every **3.37 s** (max static gap `4.66 s`), **but** zero caption updates and a **34.0 s** flat etymology stretch (`48.3–82.3 s`) with no narrative escalation |

#### Shot-by-Shot Log — `D:\ref 1.mp4` (FLOP)

| # | Start (s) | End (s) | Dur (s) | Transition In | Still % | Visual Content |
| :-: | :-: | :-: | :-: | :--- | :-: | :--- |
| 1 | `0.00` | `12.13` | `12.13` | Static open (`0.00 s`) | 46.3% | Static US map -> $1 bill pops in -> globe zoom-out -> Czechia flag -> whip-zoom to Jáchymov -> `4,100–4,200 mi` arc to Washington |
| 2 | `12.13` | `13.07` | `0.93` | Whip-zoom + VHS rewind | 0.0% | Fast rewind blur into `1516` |
| 3 | `13.07` | `39.67` | `26.60` | Zoom-in | 51.6% | Forest valley -> silver mine + miners -> town grows -> `1520–1534` (`17,000`) -> Prague comparison -> red border blockade -> 1 oz silver coin |
| 4 | `39.67` | `48.27` | `8.60` | Dissolve | **100.0%** | **2D Interior #1 (too long & dark):** Count & assistant debate `"JOACHIMSTHALER"` -> letters drop -> `"THALER"` |
| 5 | `48.27` | `82.27` | `34.00` | **Hard cut** | 66.5% | **Long flat middle:** trade network -> Netherlands (*daalder*) -> Sweden (*daler*) -> England (*dollar*) -> Spain -> US colonies -> New York/Philadelphia `1792` -> Australia/NZ |
| 6 | `82.27` | `83.73` | `1.47` | Whip-zoom | 0.0% | Fast globe zoom back to Czechia |
| 7 | `83.73` | `87.53` | `3.80` | Dissolve | 97.3% | **2D Interior #2 (new characters):** Tourist tries to pay in dollars at Czech shop; shopkeeper points to `Kč` sign |

---

## 2. HITS VS. FLOPS — What the Hit Does That the Flop Doesn't

*Because both videos come from the exact same production style and visual rig, the deltas below isolate the exact variables separating a viral Short from a flop:*

| # | Dimension | HIT (`ref 2`) | FLOP (`ref 1`) | Quantified Delta & Why It Matters |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Burned-in Captions** | **100% captioned** (`0.00–91.13 s`, `~109` chunks, `2.6` words/chunk, italic for dialogue) | **0 captions** (`0%`) | **Massive retention driver.** On mobile feeds (often muted or scrolled rapidly), `ref 2` gives a fresh visual/reading micro-beat every `0.84 s` right at `71.9%` Y. `ref 1` has dead air for silent scrollers. |
| **2** | **0.00 s Scroll-Stopper** | **Mid-zoom motion blur + caption on screen at `0.00 s` + `-10.4 dBFS` whoosh at `0.26 s`** | **Static map at `0.00 s` + no caption + `-19.0 dBFS` pop at `0.62 s`** | Hit hooks the eye and ear **0.36 s earlier** and **8.6 dB punchier** in the opening second, eliminating any "static thumbnail" feel. |
| **3** | **Second Twist at ~70%** | **2 major twists:** Flood (`48–51%`) **AND** USSR collapse + winter freeze doubling the lake (`69–90%`) | **1 mild joke** at `45–55%`, then **34.0 s flat list** (`55–94%`) | The biggest structural difference. When viewers think the story is over at `62 s` (lake drying up), `ref 2` drops a **second geopolitical twist** at `69%` that doubles the stakes. `ref 1` turns into a Wikipedia list after `48 s`. |
| **4** | **Recurring Character Arc (Rule of Three)** | **1 hero character** across 3 escalating cutaways (`15%`, `51%`, `91%`) + visual aging (dark -> white beard) | **One-off characters** that never return; `8.60 s` static skit at `40 s` | Viewers bond with the salt seller. Cutaway #2 (`2.10 s`) and #3 (`8.67 s`) earn instant emotional payoff because we already know him. `ref 1`'s `8.60 s` mid-video skit stalls momentum with zero later payoff. |
| **5** | **Speaking Pace & Flow** | **186.2 WPM**, `14.79` words/sentence (flowing causal momentum) | **165.7 WPM**, `8.57` words/sentence (choppy stops) | **+20.5 WPM faster (+12.4%)** with fewer dead stops between sentences. Feels urgent and cinematic rather than textbook-read. |
| **6** | **Brightness & Figure-Ground Pop** | **163.0 / 255** brightness (sunlit sand `#a08f6a` vs. electric blue water `#238ed4`) | **90.5 / 255** brightness (dark forest `#1d3f42` & dark brown brick `#142016`) | **+80% brighter!** High-luminance warm terrain + saturated cyan/blue focal elements pop dramatically on phone screens in daylight. |
| **7** | **Camera Activity** | **49.5% moving** (`50.5%` still); mid-video cutaway is a crisp **`2.10 s`** punch | **37.9% moving** (`62.1%` still); mid-video cutaway is a sluggish **`8.60 s`** static hold | **+11.6% more active camera time**, and mid-video comedic cutaways stay under `5 s` (`4.77 s`, `2.10 s`) so the map momentum never dies. |
| **8** | **Live Rolling Data Counters** | **4 animated rolling counters** (`25->250 km`, `20->60%`, `10->240 km`, `~750->1,000 tons`) + `×2` pop | **1 counter** (`7,500->17,000`) + static labels | Rolling numbers create micro-anticipation ("how high will it go?") and keep the eye locked during map explanations. |
| **9** | **Audio Punch** | True Peak **-1.11 dBTP**, music bed **-19.7 to -15.2 dB** under voice | True Peak **-2.35 dBTP**, music bed **-21.2 to -15.9 dB** under voice | **+1.24 dB hotter transients** and a slightly warmer bed make whooshes and reveals feel more tactile. |

---

## 3. The Recipe (Target Number Ranges)

| Parameter | Target Range | Anchor / Notes |
| :--- | :--- | :--- |
| **Format & Technical** | `1080×1920` (9:16), `30 fps`, `-14.0 ± 0.5 LUFS`, True Peak `-1.5 to -1.0 dBTP`, LRA `2.5–3.5 LU` | Mastered for YouTube Shorts / Reels |
| **Total Runtime** | **`75–95 s`** (sweet spot `~85–92 s`) | Long enough for a 2-twist causal story, tight enough for high completion |
| **First Second (`0.00–1.00 s`)** | Motion already active at **`0.00 s`**, first word at **`0.00–0.05 s`**, first caption on screen at **`0.00 s`**, first SFX at **`0.15–0.35 s`** (`-12 to -10 dBFS`), visual subject/flag revealed by **`0.50–0.80 s`** | Zero static lead-in |
| **Hook Duration** | **`8–11 s`** (`0–12%` of video) | End on a sharp *"So why..."* / *"How did..."* visual paradox question paired with an animated visual proof |
| **Script Beats** | Setup **`12–36%`** -> Cutaway #1 **`14–20%`** -> Twist 1 **`45–53%`** (+ Cutaway #2) -> **Twist 2 / Escalation `66–75%`** -> Callback Ending **`90–100%`** (+ Cutaway #3) | Rule of Three recurring character + mandatory second twist |
| **Voice Pace** | **`180–195 WPM`**, avg **`12–16 words/sentence`** (narration) + **`3–6 words`** (character dialogue), pauses **`0.30–0.58 s`** (reserve `0.65–0.80 s` strictly for final punchline setup) | Brisk, causal, zero-fluff storytelling |
| **Camera & Shots** | **`45–55%` still** (`45–55%` moving), **`16–22` camera moves/min**, **`1–3` hard cuts** (exiting 2D vignettes), **`5–7` smooth transitions** (radial-blur whip-zooms, `0.25–0.35 s` crossfades, VHS scanline rewind) | Keep mid-video 2D cutaways **`2.0–5.0 s`** max |
| **Visual Luminance** | Mean brightness **`135–175 / 255`**; high contrast between neutral warm/light terrain and 1–2 saturated focal colors (e.g., electric blue, crimson, gold) | Avoid dark-green/dark-brown swamps (`< 110 / 255`) |
| **Micro-Animations** | **`90–99%`** active idle frames on characters/companions during still shots; **`3–5`** animated rolling data counters per video; environmental transitions (weather/freeze/water fill) | Nothing ever looks frozen |
| **Captions** | White sans-serif + subtle dark drop shadow, **`22–32 px`** cap height (`1.2–1.7%` of height), centered at **`70–74%` Y** (`1345–1420 px`), **`2–4` words/chunk** (`0.7–1.0 s`), **Italic** for character dialogue | On from `0.00 s` to final frame |
| **Audio Mix** | Voice median **`-19 to -18 dBFS`**, music bed **`-20 to -15 dB` under voice**, **`2.5–3.5` clean SFX per 10 s** landing on whip-zooms, pops, cutaways, and diegetic actions | Clean stereo SFX around mono-centered voice |

---

## 4. Rules — ALWAYS / NEVER

### ALWAYS
1. **ALWAYS** open frame `0.00 s` already in motion (mid-zoom or mid-pan with subtle motion blur) with the first spoken word and first caption already visible, and land an audio whoosh/hit by `0.30 s`.
2. **ALWAYS** burn in clean, understated captions at `70–74%` Y (`2–4` words/chunk, synced within `0.1 s`), switching to *italic* whenever a 2D character speaks.
3. **ALWAYS** build the script around a **two-twist causal chain** (Twist 1 at `45–53%`, Twist 2 / Escalation at `66–75%`) — never a flat chronological list in the second half.
4. **ALWAYS** cast **one original recurring 2D character** who appears in **3 escalating vignette cutaways** (Setup ~`15%`, Midpoint disruption ~`50%`, Final callback ~`92%`), visually evolving with the story (e.g., props, weather, age).
5. **ALWAYS** keep mid-video 2D cutaways punchy (`2.0–5.0 s`) and exit them with a crisp **hard cut** back to the moving map.
6. **ALWAYS** animate live rolling counters (`km`, `%`, `tons`, `years`, `×2`) and environmental map changes (water fill, frost wipe, border glow) so a visual change lands every `1.5–4.0 s`.
7. **ALWAYS** keep 2D characters continuously alive (`90%+` active frames: subtle breathing bob, eye/mouth sync, props/water/clouds drifting) even when the camera is locked.
8. **ALWAYS** maintain bright, mobile-readable contrast (`135–175 / 255` mean luminance) with a clear neutral ground vs. saturated focal accent.
9. **ALWAYS** pace narration at `180–195 WPM` and master audio to `-14.0 LUFS` (`-1.5 to -1.0 dBTP`) with music `-20 to -15 dB` under voice and `2.5–3.5` clean stereo SFX per `10 s`.
10. **ALWAYS** invent **100% original** stories, characters, costumes, names, props, and scenes — apply only the structural and visual grammar.

### NEVER
1. **NEVER** open on a static map or silent/uncaptioned first second (`ref 1` mistake).
2. **NEVER** skip burned-in captions or place captions inside the bottom `22%` YouTube Shorts UI danger zone (`Y > 1500 px`).
3. **NEVER** let the second half (`55–90%`) become a linear list of facts/names without a second reversal or escalation (`ref 1`'s `34 s` flat etymology stretch).
4. **NEVER** hold a static 2D interior cutaway for more than `5.5 s` in the middle of the video (`ref 1`'s `8.60 s` static mint room killed pace).
5. **NEVER** introduce throwaway one-off skit characters who never pay off at the ending when a recurring character arc fits.
6. **NEVER** leave the frame predominantly dark/murky (`< 110 / 255` mean brightness) or use heavy black cartoon ink outlines that clash with the soft-vector + 3D-satellite aesthetic.
7. **NEVER** drop narration below `170 WPM` or pepper the script with choppy 6-word sentences separated by constant `0.45 s` dead pauses.
8. **NEVER** copy any character, costume, name, logo, map sequence, or gag from the reference videos.

---

## 5. Locked Decisions (Confirmed)

1. **Overrides:** None — follow the measured viral Hit (`ref 2`) grammar strictly.
2. **Captions:** Locked to `ref 2`'s exact understated white documentary look (`~23 px` cap height / `1.2%` of `1920 px` height, subtle dark drop shadow, centered at `70–74%` Y, regular for narrator, *italic* for character dialogue).
3. **Target Runtime & Pipeline:** Locked to **`80–95 s` only** (sweet spot `85–92 s`, ~`250–295` words at `180–195 WPM`) using **Pipeline 1 (Code-Driven)**: Remotion (React/TS) + MapLibre/Mapbox 3D relief maps + modular SVG pill-character rigs + TTS with word-level alignment + FFmpeg `-14 LUFS` audio mastering.

---

## 6. Ref #2 (Viral) — `Why Half of Japan Runs on Different Electricity.mp4`

Added `2026-12-20` (`H:\Video\japan_ref_analysis.md`) to separate **universal viral laws** from **theme-specific desert choices** measured in Ref #1 (`Giant Lake`).
- **Specs:** `97.62 s` (`2,929` frames @ `30.00 fps`), `1080×1920` (`9:16`), `AV1` + `AAC 44.1 kHz` stereo, `12.87 MB`.
- **Script (`faster-whisper base.en`):** **`292` words**, **`179.5 WPM`**, `18` segments (`16.2` words/segment), first word `"Japan"` at **`0.00 s`**.

### 6.1 Cross-Ref Comparison: Ref #1 (*Giant Lake*) vs. Ref #2 (*Japan Electricity*)

| Metric | Ref #1 (*Giant Lake*) | Ref #2 (*Japan Electricity*) | Universal / Mode Rule |
| :--- | ---: | ---: | :--- |
| **Duration** | `91.18 s` | **`97.62 s`** | Viral range: **`85–98 s`** |
| **Words / WPM** | `~283` · `186.2 WPM` | **`292` · `179.5 WPM`** | **Universal:** `178–195 WPM`, `~275–295` words |
| **First Word / Caption** | `0.04 s` / `0.00 s` | **`0.00 s` / `0.00 s`** | **Universal:** active at `0.00 s` |
| **Loudness (LUFS)** | `-14.03 LUFS` | **`-14.08 LUFS`** | **Universal:** `-14.0 ± 0.1 LUFS` |
| **True Peak (`dBTP`)** | **`-1.11 dBTP`** | **`-1.11 dBTP`** | **Universal:** exact `0.00 dB` match (`-1.5` pre-AAC target) |
| **LRA / Clip Samples** | `2.70 LU` / `0` | **`2.40 LU` / `0`** | **Universal:** `2.4–3.0 LU`, `0` clip |
| **Pauses `≥ 250 ms`** | `8` (max `0.40 s`) | **`21` (`0.25–0.35 s`, max `0.55 s`)** | **Flexible:** `7–21` short steady breaths `≤ 0.55 s` |
| **`F0` mean / std (`st`)** | `144.0 / 38.4 Hz` (`10.81`) | **`145.3 / 39.0 Hz` (`11.39`)** | **Universal:** `~145 / 39 Hz` (`10.5–11.5 st`) |
| **Centroid / Rolloff 85%** | `2345.6 / 4974.2 Hz` | **`2131.6 / 4069.8 Hz`** | `2100–2400 Hz` / `4000–5000 Hz` |
| **Air Mono / Side (`6–16 kHz`)** | `-32.80 / -52.15 dBFS` | **`-33.40 / -54.89 dBFS`** | Reference only (Rule #9: NEVER add white-noise hiss) |
| **Side − Mid Stereo** | `-27.73 dB` | **`-24.95 dB`** *(crisis `-22.7 dB`)* | Widens sharply during crisis SFX bursts |
| **SFX / 10 s (side spikes)** | `2.74 / 10 s` | **`5.22 / 10 s`** (`51` hits) | Scales up during earthquake/electrical sequences |
| **Opening `f0→f5 MAD`** | `11.98` | **`14.11`** (`7.1–10.0` across `0–1.0 s`) | **Universal:** `≥ 11.5`, rising brightness `52.5 → 76.7` |
| **Optical Flow Moving %** | `53.6%` | **`28.7%`** | **Mode-dependent:** split-map stays calmer so glows read |
| **`CIELAB L*` / `a*` / `b*`** | `59.30` / `+0.24` / `+12.14` | **`34.85` / `-1.80` / `-3.74`** | **Dual Mode:** High-Key vs. Moody Glow (`a*` stays neutral) |
| **Saturation Mean / P90** | `91.1 / 117.7` | **`139.38 / 210.56`** | High complementary orange vs. electric-blue contrast |
| **Vignette / Crush** | `13.3% / 0.09%` | **`38.5% / 1.29%`** | Deeper vignette on dark glow maps |
| **Laplacian Sharpness (med)** | `165.3` | **`2143.5`** (`P10 623.8` / `P90 5264.9`) | Ultra-crisp glowing coastlines & grid lines |
| **Canny Edge %** | `7.55%` | **`5.99%`** | **Universal:** `≥ 5.0%` |
| **Caption Band White %** | `5.70%` | **`5.85%`** | **Universal:** `~5.8%` at `Y ≈ 71.9%` |

### 6.2 Opening Second Telemetry (`0.00–1.00 s`)
- `f0 (0.000 s)`: luma `52.5`, first word `"Japan"` already speaking, mid-zoom active.
- `f1 (0.033 s)`: luma `52.0`, `MAD 8.50`.
- `f5 (0.167 s)`: luma `52.6`, `MAD 7.52` (`f0→f5 MAD = 14.11`).
- `f15 (0.500 s)`: luma `60.6`, `MAD 8.92` — **first SFX hits at `0.50 s`**.
- `f20 (0.667 s)`: luma `69.5`, `MAD 9.97` (peak zoom velocity).
- `f30 (1.000 s)`: luma `76.7`, `MAD 7.14` (`+46%` luminance lift in `1.0 s`).

### 6.3 Full Shot Log (`0.0–97.6 s`)

| Window | Share | Segment | Color Mode (`L* / Sat`) | Key Visual & Storytelling Beats |
| :--- | ---: | :--- | :--- | :--- |
| `0.0–18.4 s` | `19%` | **Hook Map** | Dark Glow (`28–33` / `190–207`) | Glowing split line + **two pill workers (`50`/`60`) standing directly on the map** (`5 s`), `33 Hz / 60 times` socket (`10 s`), `Sea of Japan / Pacific Ocean`, `140 miles` border (`15 s`) |
| `18.4–26.1 s` | `8%` | **Vintage Map** | Parchment (`38–42` / `52–56`) | White serif `1890`, muted orange/blue regions, 4 generators across Japan (`25 s`) |
| `26.1–38.4 s` | `13%` | **Whip-Pan + Vintage** | Parchment (`44–45` / `63–72`) | `1895` Tokyo orders from Germany → **cross-continent whip-pan (`30 s`)** → `1897` Osaka orders from America + workers on `Tokyo / Osaka` (`35 s`) |
| `38.4–45.9 s` | `8%` | **Cutaway #1 (`7.5 s`)** | Warm Brick (`45` / `88`) | Sun shafts across brick factory, spinning copper generator, waving US flag (`60`), italic quote (*“German. Very modern. American. Even better.”*) + `F0` spike **`170.1 / 54.8 Hz`** |
| `45.9–54.7 s` | `9%` | **Expansion Map** | Parchment → Glow (`40–45` / `55–112`) | Orange East & blue West grids collide at river beside Mount Fuji |
| `54.7–63.2 s` | `9%` | **Cutaway #2 (`8.5 s`)** | **`1939` wood → `1945` sepia (`28–34` / `87→66`)** | Same Diet courtroom morphs from rich warm `1939` wood into war-torn `1945` olive-grey (boarded windows, wall cracks, swinging bare bulb) while officials keep holding `50 Hz / 60 Hz` signs |
| `63.2–73.8 s` | `11%` | **Compromise Map** | Dark Glow (`32–33` / `189–198`) | `1965` converter stations on the border with blue/yellow lightning arcs |
| `73.8–82.9 s` | `9%` | **Twist 2 Crisis** | Dark Glow Peak (`28` / `211`) | March 2011 earthquake & tsunami cut 1/3 of East's power; rapid electrical SFX bursts (`~1.5 hit/s`) |
| `82.9–88.3 s` | `5%` | **Spotlight Crowd** | Dark Spotlight (`14–22` / `141–207`) | Map darkened (`L* 14`), Tokyo region gold-outlined + **`~26` crisp white person silhouettes** for `40 million+` (`85 s`) |
| `88.3–97.6 s` | `9%` | **Callback Ending** | Dark Glow (`29–31` / `194–212`) | `2021` doubled to `2.1 GW`; **exact same `50`/`60` pill workers return on the map** (`95 s`) for the final callback line |

---

## 7. Ref #3 (Viral) — `Why America's Biggest Port City is Not Near the Sea.mp4`

Added `2026-12-20` (`H:\Video\port_city_ref_analysis.md`) — **full 3,041-frame scan (`f0..f3040`, zero skipped frames)**.
- **Specs:** `101.45 s` (`3,041` frames @ `30.00 fps`), `1080×1920` (`9:16`), `AV1 Main` + `AAC-LC 44.1 kHz` stereo (`128 kbps`), `17.41 MB` (`1,440 kbps`).
- **Script (`faster-whisper base.en`):** **`298` words**, **`176.2 WPM`**, `31` segments (`9.6` words/seg), first word `"Why"` at **`0.00 s`**, last word `"beach."` at `100.50–100.66 s`.

### 7.1 3-Ref Universal Matrix

| Metric | Ref #1 (*Giant Lake*) | Ref #2 (*Japan*) | **Ref #3 (*Houston*)** | Locked 3-Ref Law |
| :--- | ---: | ---: | ---: | :--- |
| **Duration** | `91.18 s` | `97.62 s` | **`101.45 s`** | **`85–102 s`** |
| **Words / WPM** | `~283` · `186.2` | `292` · `179.5` | **`298` · `176.2`** | **`175–190 WPM`, `280–300` words** |
| **Loudness (LUFS)** | `-14.03` | `-14.08` | **`-14.07`** | **`-14.05 ± 0.05 LUFS`** |
| **LRA / Clip Samples** | `2.70` / `0` | `2.40` / `0` | **`2.50` / `0`** | **`2.4–2.8 LU`, `0` clip** |
| **Pauses `≥ 250 ms`** | `8` (max `0.40 s`) | `21` (max `0.55 s`) | **`6` (max `0.33 s`)** | **`6–21` short breaths** |
| **`F0` mean / std (`st`)** | `144.0 / 38.4` (`10.81`) | `145.3 / 39.0` (`11.39`) | **`143.1 / 50.6` (`12.65`)** | **`~144 / 38–51 Hz`** |
| **Cutaway #1 `F0` spike** | `152.5 / 57.8` | `170.1 / 54.8` | **`194.8 / 68.1` (`14.95`)** | **3/3 refs jump `+15..+45 Hz`** |
| **Bandpass Air (`6–16 kHz`)** | `-32.80 / -52.15` | `-33.40 / -54.89` | **`-32.13 / -52.62 dBFS`** | Reference only (Rule #9) |
| **Side SFX / 10 s (first s)** | `2.74` (`0.26 s`) | `5.22` (`0.50 s`) | **`5.82` (`0.37 s`)** | Up to `5.8 / 10 s` on action/crisis |
| **Opening `f0→f5 MAD`** | `11.98` | `14.11` | **`15.85`** | **`≥ 12.0` (`12–16`)** |
| **Optical Flow Moving %** | `53.6%` | `28.7%` | **`54.3%`** (`flow ≥ 0.25`) | **`48–55%`** for pan/zoom stories |
| **`CIELAB L*` / `a*` / `b*`** | `59.3 / +0.2 / +12.1` | `34.9 / -1.8 / -3.7` | **`47.0 / -2.71 / +8.29`** | Mode C Parchment Hybrid |
| **Vignette / Crush %** | `13.3% / 0.09%` | `38.5% / 1.29%` | **`33.9% / 0.064%`** | **`crush < 0.1%`** |
| **Canny Edge % / Sharpness** | `7.55% / 165.3` | `5.99% / 2143.5` | **`6.52% / 1133.5`** | **`6.0–7.6%` edges** |
| **Hard Cuts** | `2` | `2` | **`4`** (`16.53, 43.93, 54.13, 68.10 s`) | Crisp cutaway transitions |
