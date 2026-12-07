"""Create PetalType's original, gentle plucked melody as a small WAV loop."""

import math
import struct
import wave
from pathlib import Path


SAMPLE_RATE = 22_050
BPM = 72
BEAT = 60 / BPM
BAR = 4 * BEAT
BARS = 4
FRAMES = round(SAMPLE_RATE * BAR * BARS)
OUT = Path(__file__).resolve().parents[1] / "assets" / "music.wav"


def note(semitone: int) -> float:
    return 440 * 2 ** ((semitone - 69) / 12)


def add_pad(samples: list[float], frequencies: tuple[float, ...], start: float) -> None:
    length = round(BAR * SAMPLE_RATE)
    attack = round(0.22 * SAMPLE_RATE)
    release = round(0.28 * SAMPLE_RATE)
    for index in range(length):
        t = index / SAMPLE_RATE
        env = min(1.0, index / attack, (length - index) / release)
        if env <= 0:
            continue
        tone = sum(math.sin(math.tau * freq * t) for freq in frequencies) / len(frequencies)
        samples[round(start * SAMPLE_RATE) + index] += 0.13 * env * tone


def add_pluck(samples: list[float], frequency: float, start: float, duration: float) -> None:
    count = min(round(duration * SAMPLE_RATE), FRAMES - round(start * SAMPLE_RATE))
    offset = round(start * SAMPLE_RATE)
    for index in range(max(0, count)):
        t = index / SAMPLE_RATE
        attack = 1 - math.exp(-t / 0.008)
        decay = math.exp(-t / 0.58)
        tone = (
            math.sin(math.tau * frequency * t)
            + 0.27 * math.sin(math.tau * frequency * 2 * t)
            + 0.075 * math.sin(math.tau * frequency * 3 * t)
        )
        samples[offset + index] += 0.28 * attack * decay * tone


def main() -> None:
    samples = [0.0] * FRAMES
    chords = [
        ("D3", "F#3", "A3", "C#4"),
        ("G3", "B3", "D4", "F#4"),
        ("B2", "D3", "F#3", "A3"),
        ("A2", "D3", "E3", "A3"),
    ]
    semitones = {
        "A2": 45, "B2": 47, "D3": 50, "E3": 52, "F#3": 54, "G3": 55,
        "A3": 57, "B3": 59, "D4": 62, "F#4": 66, "A4": 69,
        "B4": 71, "C#4": 61, "D5": 74, "E5": 76, "F#5": 78,
    }
    melody = [
        ("F#4", "A4", "D5", "A4"),
        ("B4", "A4", "F#4", "D4"),
        ("G4", "B4", "D5", "F#5"),
        ("E5", "D5", "B4", "A4"),
    ]
    semitones["G4"] = 67

    for bar, chord in enumerate(chords):
        start = bar * BAR
        add_pad(samples, tuple(note(semitones[name]) for name in chord), start)
        for beat, name in enumerate(melody[bar]):
            add_pluck(samples, note(semitones[name]), start + beat * BEAT, 0.68)

    fade = round(0.018 * SAMPLE_RATE)
    for index in range(fade):
        factor = index / fade
        samples[index] *= factor
        samples[-1 - index] *= factor

    peak = max(abs(value) for value in samples) or 1
    target_peak = 0.45  # Leaves headroom for the app's 2x playback gain.
    scale = target_peak / peak
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(OUT), "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(SAMPLE_RATE)
        wav.writeframes(b"".join(struct.pack("<h", round(max(-1, min(1, value * scale)) * 32767)) for value in samples))
    print(f"Wrote {OUT} ({FRAMES / SAMPLE_RATE:.2f}s, peak {target_peak:.2f}, 2x-safe master)")


if __name__ == "__main__":
    main()
