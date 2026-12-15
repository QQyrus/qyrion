# /// script
# requires-python = ">=3.10,<3.13"
# dependencies = [
#     "kokoro==0.9.4",
#     "misaki[en]==0.9.4",
#     "numpy",
#     "soundfile",
# ]
# ///
"""Regenerate the spoken narration of the Qyrus API key tutorial video.

The landing page video (`assets/create-x-api-key.mp4`) was recorded silent; this
script reads the timed narration in `create-x-api-key.json`, speaks each line
locally with Kokoro (open-weight, Apache-2.0), places every line at its second,
and muxes one mono AAC track into the video with ffmpeg. The video stream is
copied unchanged, so the redaction in the frames is untouched. It also writes the
matching WebVTT captions from the times the lines were actually placed.

It deliberately does not download anything into the repository: Kokoro fetches
its weights (`hexgrad/Kokoro-82M`) into the Hugging Face cache on first run. It
never speaks a key value: the narration file holds words only.

Run from anywhere (needs `uv` and `ffmpeg` on PATH):

    uv run plugins/qyrion-agent-plugin/assets/narration/render.py

Example:
    A line {"start": 4.4, "text": "..."} that would begin while the line before
    is still speaking is moved to 0.25 s after that line ends.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import soundfile

SAMPLE_RATE = 24_000  # Kokoro's output rate.
GAP_SECONDS = 0.25  # Breath between two lines when the second has to wait.
AUDIO_BITRATE = "48k"  # Mono speech; keeps the file small.

HERE = Path(__file__).resolve().parent
NARRATION = HERE / "create-x-api-key.json"


@dataclass
class PlacedLine:
    """One narration line after speaking: where it sits and what it shows."""

    start: float
    end: float
    text: str
    audio: np.ndarray


def video_duration(video: Path) -> float:
    """Return the video's duration in seconds as ffprobe reports it."""
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)],
        check=True, capture_output=True, text=True,
    )
    return float(out.stdout.strip())


def speak(pipeline, text: str, voice: str, speed: float) -> np.ndarray:
    """Speak one line with Kokoro and return its samples at `SAMPLE_RATE`."""
    chunks = [np.asarray(result.audio) for result in pipeline(text, voice=voice, speed=speed)]
    return np.concatenate(chunks).astype(np.float32)


def place_lines(script: dict, pipeline, duration: float) -> list[PlacedLine]:
    """Speak every line and place it at its start, never over the line before it."""
    placed: list[PlacedLine] = []
    previous_end = 0.0
    for line in script["lines"]:
        audio = speak(pipeline, line.get("say", line["text"]), script["voice"], script["speed"])
        start = max(float(line["start"]), previous_end + GAP_SECONDS if placed else 0.0)
        end = start + len(audio) / SAMPLE_RATE
        if end > duration:
            sys.exit(f"Line ends at {end:.2f}s, after the video ({duration:.2f}s): {line['text']!r}. Shorten it.")
        placed.append(PlacedLine(start, end, line["text"], audio))
        previous_end = end
    return placed


def mix(placed: list[PlacedLine], duration: float) -> np.ndarray:
    """Lay the spoken lines onto one silent track exactly as long as the video."""
    track = np.zeros(int(round(duration * SAMPLE_RATE)), dtype=np.float32)
    for line in placed:
        offset = int(round(line.start * SAMPLE_RATE))
        track[offset:offset + len(line.audio)] += line.audio[: len(track) - offset]
    return np.clip(track, -1.0, 1.0)


def vtt_time(seconds: float) -> str:
    """Format seconds as a WebVTT timestamp, e.g. 64.5 -> '00:01:04.500'."""
    millis = int(round(seconds * 1000))
    hours, millis = divmod(millis, 3_600_000)
    minutes, millis = divmod(millis, 60_000)
    secs, millis = divmod(millis, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d}.{millis:03d}"


def write_captions(placed: list[PlacedLine], path: Path) -> None:
    """Write one caption cue per line, shown while that line is spoken."""
    cues = [f"{i}\n{vtt_time(l.start)} --> {vtt_time(l.end)}\n{l.text}\n" for i, l in enumerate(placed, 1)]
    path.write_text("WEBVTT\n\n" + "\n".join(cues), encoding="utf-8", newline="\n")


def mux(video: Path, narration_wav: Path, duration: float) -> None:
    """Replace the video's audio with the narration, copying the video stream as is."""
    with tempfile.TemporaryDirectory() as scratch:
        out = Path(scratch) / video.name
        subprocess.run(
            ["ffmpeg", "-v", "error", "-y", "-i", str(video), "-i", str(narration_wav),
             "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
             "-c:a", "aac", "-b:a", AUDIO_BITRATE, "-ac", "1",
             "-t", f"{duration:.3f}", "-map_metadata", "-1", "-movflags", "+faststart", str(out)],
            check=True,
        )
        shutil.move(out, video)


def main() -> None:
    """Speak the narration, write the captions and mux the audio into the video."""
    from kokoro import KPipeline  # Imported here so `--help`-style reads of this file stay cheap.

    script = json.loads(NARRATION.read_text(encoding="utf-8"))
    video = (HERE / script["video"]).resolve()
    duration = video_duration(video)
    pipeline = KPipeline(lang_code="a", repo_id="hexgrad/Kokoro-82M")  # "a" is American English.
    placed = place_lines(script, pipeline, duration)
    with tempfile.TemporaryDirectory() as scratch:
        wav = Path(scratch) / "narration.wav"
        soundfile.write(wav, mix(placed, duration), SAMPLE_RATE)
        mux(video, wav, duration)
    write_captions(placed, (HERE / script["captions"]).resolve())
    for line in placed:
        print(f"{line.start:6.2f}-{line.end:6.2f}  {line.text}")


if __name__ == "__main__":
    main()
