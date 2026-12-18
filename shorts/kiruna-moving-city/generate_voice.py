import asyncio
import json
import os
import subprocess
import wave
import edge_tts
import numpy as np
from faster_whisper import WhisperModel

OUT_DIR = r"C:\Users\admin\.gemini\antigravity\scratch\toomanytabs-style\shorts\kiruna-moving-city\audio"
os.makedirs(OUT_DIR, exist_ok=True)
SEG_DIR = os.path.join(OUT_DIR, "segments")
os.makedirs(SEG_DIR, exist_ok=True)

NARRATOR_VOICE = "en-US-AndrewNeural"
CHARACTER_VOICE = "en-US-ChristopherNeural"

# (id, speaker, rate, pitch, pause_after_s, text)
LINES = [
    ("01_hook1", "narrator", "+10%", "+0Hz", 0.38, "If you stood in this Swedish town's main square in 2010, you'd be in a sunny park. Today, that exact spot is collapsing into a sinkhole."),
    ("02_hook2", "narrator", "+10%", "+0Hz", 0.50, "So why is Sweden literally picking up an entire city of 18,000 people and moving it 3 kilometers east?"),
    ("03_setup", "narrator", "+10%", "+0Hz", 0.42, "Back in 1900, Kiruna was built above the Arctic Circle right beside the world's richest vein of iron ore."),
    ("04_cut1",  "character", "+4%", "+6Hz", 0.50, "Best buns in the Arctic!"),
    ("05_mine",  "narrator", "+10%", "+0Hz", 0.42, "For a century, the underground mine powered Sweden's economy, digging deeper and deeper until its tunnels reached over 1,300 meters below ground."),
    ("06_trap",  "narrator", "+10%", "+0Hz", 0.42, "But here was the hidden trap. The giant iron ore vein doesn't go straight down—it slants at a 60-degree angle directly underneath the city."),
    ("07_twist1","narrator", "+10%", "+0Hz", 0.35, "Every blast underground emptied rock beneath the streets, creating massive cracks that crept closer to homes, schools, and the town center year after year."),
    ("08_cut2",  "character", "+8%", "+10Hz", 0.48, "Hey, my oven's sliding!"),
    ("09_choice","narrator", "+10%", "+0Hz", 0.42, "Engineers gave the city two choices: shut down the mine that employs almost everyone, or move the entire town out of the mine's path. So the mining company pledged over 2 billion dollars to build a brand-new city center 3 kilometers east."),
    ("10_move",  "narrator", "+10%", "+0Hz", 0.48, "Instead of demolishing everything, crews hoisted whole 600-ton historic wooden buildings onto mega-trailers and rolled them down the highway."),
    ("11_twist2","narrator", "+10%", "+0Hz", 0.42, "Then, just as the new city opened, geologists dropped a bombshell. Right next door sits Europe's largest deposit of rare-earth metals—over a million tons needed for electric cars and wind turbines."),
    ("12_expand","narrator", "+10%", "+0Hz", 0.45, "That means the mine isn't slowing down—and even more of the old town has to keep rolling east."),
    ("13_end",   "narrator", "+10%", "+0Hz", 0.72, "Today, thousands of residents already live in the new center, watching their historic landmarks slowly drive past on flatbed trucks."),
    ("14_cut3",  "character", "-2%", "-4Hz", 0.35, "At least the view keeps changing."),
]

async def synth_all():
    for seg_id, spk, rate, pitch, _, text in LINES:
        voice = NARRATOR_VOICE if spk == "narrator" else CHARACTER_VOICE
        mp3_path = os.path.join(SEG_DIR, f"{seg_id}.mp3")
        comm = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch)
        await comm.save(mp3_path)
        print(f"Synthesized {seg_id} ({spk})")

def trim_and_stitch():
    sr = 44100
    parts = []
    segment_map = []
    cursor = 0.0

    for seg_id, spk, _, _, pause_after, text in LINES:
        mp3_path = os.path.join(SEG_DIR, f"{seg_id}.mp3")
        wav_path = os.path.join(SEG_DIR, f"{seg_id}_trim.wav")
        # Trim leading/trailing silence aggressively so 0.00s starts immediately and pauses are exact
        cmd = [
            "ffmpeg", "-y", "-v", "error", "-i", mp3_path,
            "-af", "silenceremove=start_periods=1:start_silence=0.005:start_threshold=-58dB,areverse,silenceremove=start_periods=1:start_silence=0.015:start_threshold=-55dB,areverse",
            "-ar", str(sr), "-ac", "1", "-acodec", "pcm_s16le", wav_path
        ]
        subprocess.run(cmd, check=True)
        with wave.open(wav_path, "rb") as wf:
            pcm = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16)
        dur = len(pcm) / sr
        segment_map.append({
            "id": seg_id,
            "speaker": spk,
            "italic": spk == "character",
            "start_s": round(cursor, 3),
            "end_s": round(cursor + dur, 3),
            "duration_s": round(dur, 3),
            "pause_after_s": pause_after,
            "text": text,
        })
        parts.append(pcm)
        parts.append(np.zeros(int(pause_after * sr), dtype=np.int16))
        cursor += dur + pause_after

    full_pcm = np.concatenate(parts)
    voice_wav = os.path.join(OUT_DIR, "voice.wav")
    with wave.open(voice_wav, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(full_pcm.tobytes())

    # Export 16kHz wav for Whisper and mp3 for user playback
    voice_16k = os.path.join(OUT_DIR, "voice_16k.wav")
    voice_mp3 = os.path.join(OUT_DIR, "voice.mp3")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", voice_wav, "-ar", "16000", "-ac", "1", voice_16k], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", voice_wav, "-b:a", "192k", voice_mp3], check=True)

    return voice_16k, round(len(full_pcm) / sr, 3), segment_map

def align_words(voice_16k, total_dur, segment_map):
    with wave.open(voice_16k, "rb") as wf:
        audio_np = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    model = WhisperModel("small", device="cpu", compute_type="int8")
    segs, _ = model.transcribe(audio_np, word_timestamps=True, beam_size=5, vad_filter=False)
    words = []
    for s in segs:
        if s.words:
            for w in s.words:
                mid = 0.5 * (w.start + w.end)
                # Match speaker/italic from segment_map
                is_italic = False
                seg_id = ""
                for sm in segment_map:
                    if sm["start_s"] - 0.1 <= mid <= sm["end_s"] + 0.1:
                        is_italic = sm["italic"]
                        seg_id = sm["id"]
                        break
                words.append({
                    "word": w.word.strip(),
                    "start": round(w.start, 3),
                    "end": round(w.end, 3),
                    "italic": is_italic,
                    "segment": seg_id,
                })

    # Build 2-4 word caption chunks (never mixing italic and non-italic in the same chunk)
    chunks = []
    buf = []
    for w in words:
        if buf and (buf[-1]["italic"] != w["italic"] or len(buf) >= 3 or (w["start"] - buf[-1]["end"] > 0.30) or buf[-1]["word"].endswith((".", "!", "?", "—"))):
            chunks.append({
                "text": " ".join(x["word"] for x in buf),
                "start": buf[0]["start"],
                "end": buf[-1]["end"],
                "italic": buf[0]["italic"],
            })
            buf = []
        buf.append(w)
    if buf:
        chunks.append({
            "text": " ".join(x["word"] for x in buf),
            "start": buf[0]["start"],
            "end": buf[-1]["end"],
            "italic": buf[0]["italic"],
        })
    # Ensure first caption starts at 0.00s per TooManyTabs Style rule!
    if chunks:
        chunks[0]["start"] = 0.0

    wpm = round(len(words) / (total_dur / 60.0), 1)
    out = {
        "duration_s": total_dur,
        "word_count": len(words),
        "wpm": wpm,
        "first_word": words[0] if words else None,
        "last_word": words[-1] if words else None,
        "caption_chunk_count": len(chunks),
        "avg_words_per_chunk": round(len(words) / max(1, len(chunks)), 2),
        "segments": segment_map,
        "words": words,
        "captions": chunks,
    }
    with open(os.path.join(OUT_DIR, "word_timings.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)

    print(f"\n=== VOICE METRICS ===")
    print(f"Duration: {total_dur}s | Words: {len(words)} | WPM: {wpm}")
    print(f"First word: {words[0]}")
    print(f"Captions: {len(chunks)} chunks (avg {out['avg_words_per_chunk']} words/chunk)")
    for sm in segment_map:
        pct = round(100.0 * sm["start_s"] / total_dur, 1)
        print(f"  {sm['id']:10s} [{sm['start_s']:5.2f}s - {sm['end_s']:5.2f}s] ({pct:4.1f}%) | {sm['speaker']:9s} | {sm['text'][:55]}")

if __name__ == "__main__":
    # Skip synth if mp3s already exist
    if not all(os.path.exists(os.path.join(SEG_DIR, f"{x[0]}.mp3")) for x in LINES):
        asyncio.run(synth_all())
    v16, dur, smap = trim_and_stitch()
    align_words(v16, dur, smap)
