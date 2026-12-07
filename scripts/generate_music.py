"""Render an original, Romantic-era-inspired piano loop for PetalType."""

import math
import struct
import wave
from pathlib import Path


SAMPLE_RATE = 22_050
BPM = 64
BEAT = 60 / BPM
BAR = BEAT * 4
BARS = 8
FRAMES = round(SAMPLE_RATE * BAR * BARS)
OUT = Path(__file__).resolve().parents[1] / "assets" / "music.wav"


def note(midi: int) -> float:
    return 440 * 2 ** ((midi - 69) / 12)


PIANO_NOTES: dict[tuple[int, int], list[float]] = {}


def piano_note(midi: int, held: int) -> list[float]:
    """Cache a softly struck, harmonically rich piano-like note."""
    key = (midi, held)
    if key in PIANO_NOTES:
        return PIANO_NOTES[key]

    frequency = note(midi)
    partial_gains = (1.0, 0.56, 0.31, 0.19, 0.12, 0.078, 0.05, 0.031)
    partial_sines = [0.0] * len(partial_gains)
    partial_cosines = [1.0] * len(partial_gains)
    delta_sines = []
    delta_cosines = []
    decay_factors = []
    decay_steps = []
    for partial_index in range(1, len(partial_gains) + 1):
        stretch = math.sqrt(1 + 0.00011 * partial_index**2)
        phase_step = math.tau * frequency * partial_index * stretch / SAMPLE_RATE
        delta_sines.append(math.sin(phase_step))
        delta_cosines.append(math.cos(phase_step))
        decay_factors.append(1.0)
        decay_steps.append(math.exp(-(partial_index - 1) * 0.19 / SAMPLE_RATE))

    count = min(held + round(2.1 * SAMPLE_RATE), FRAMES)
    samples = [0.0] * count
    for index in range(count):
        t = index / SAMPLE_RATE
        attack = 1 - math.exp(-t / 0.006)
        release = 1.0 if index < held else math.exp(-(index - held) / (0.24 * SAMPLE_RATE))
        envelope = attack * math.exp(-t / 2.6) * release
        tone = 0.0
        for partial in range(len(partial_gains)):
            sine = partial_sines[partial]
            cosine = partial_cosines[partial]
            partial_sines[partial] = sine * delta_cosines[partial] + cosine * delta_sines[partial]
            partial_cosines[partial] = cosine * delta_cosines[partial] - sine * delta_sines[partial]
            tone += partial_gains[partial] * decay_factors[partial] * sine
            decay_factors[partial] *= decay_steps[partial]
        samples[index] = envelope * tone

    PIANO_NOTES[key] = samples
    return samples


def add_piano_note(
    left: list[float], right: list[float], midi: int, start_beat: float,
    length_beats: float, velocity: float, pan: float,
) -> None:
    start = round(start_beat * BEAT * SAMPLE_RATE)
    held = round(length_beats * BEAT * SAMPLE_RATE)
    note_samples = piano_note(midi, held)
    count = min(len(note_samples), FRAMES - start)
    brightness = 0.65 + velocity * 0.58
    amplitude = 0.092 * velocity**1.45 * brightness
    left_gain = math.sqrt((1 - pan) / 2) * amplitude
    right_gain = math.sqrt((1 + pan) / 2) * amplitude
    for index in range(count):
        sample = note_samples[index]
        left[start + index] += sample * left_gain
        right[start + index] += sample * right_gain


def main() -> None:
    left = [0.0] * FRAMES
    right = [0.0] * FRAMES

    # A minor opens into F major, then leans through E7 back toward the tonic.
    # Each voicing is (bass, low chord tone, middle tone, upper tone, color tone).
    chords = [
        (45, 52, 57, 60, 64),  # A minor add 9
        (44, 52, 56, 59, 64),  # E dominant, with G sharp in the bass
        (41, 53, 57, 60, 64),  # F major 7
        (40, 52, 55, 60, 64),  # C over E
        (38, 50, 53, 57, 60),  # D minor 7
        (36, 48, 52, 57, 60),  # C over C
        (41, 48, 53, 57, 62),  # F with a suspended color
        (40, 47, 52, 56, 59),  # E7
    ]
    melody = [
        [(76, 0.0, 0.8, 0.56), (72, 1.0, 0.5, 0.42), (71, 1.5, 0.45, 0.38),
         (69, 2.0, 1.0, 0.62), (76, 3.15, 0.4, 0.46), (79, 3.55, 0.4, 0.48)],
        [(81, 0.0, 0.7, 0.57), (79, 0.9, 0.45, 0.43), (76, 1.5, 0.5, 0.44),
         (75, 2.15, 0.7, 0.57), (71, 3.2, 0.35, 0.42), (68, 3.55, 0.4, 0.48)],
        [(77, 0.0, 0.85, 0.62), (76, 1.0, 0.45, 0.45), (72, 1.5, 0.45, 0.46),
         (69, 2.1, 0.85, 0.62), (72, 3.15, 0.35, 0.48), (76, 3.5, 0.4, 0.52)],
        [(79, 0.0, 0.75, 0.60), (76, 1.0, 0.4, 0.46), (72, 1.5, 0.45, 0.48),
         (71, 2.2, 0.75, 0.60), (67, 3.2, 0.35, 0.44), (72, 3.55, 0.35, 0.49)],
        [(77, 0.0, 0.8, 0.62), (74, 0.9, 0.45, 0.48), (72, 1.5, 0.4, 0.48),
         (69, 2.0, 0.85, 0.64), (74, 3.1, 0.4, 0.51), (77, 3.5, 0.4, 0.55)],
        [(76, 0.0, 0.65, 0.61), (72, 0.8, 0.42, 0.48), (69, 1.4, 0.45, 0.49),
         (72, 2.0, 0.85, 0.66), (76, 3.1, 0.35, 0.54), (79, 3.5, 0.4, 0.58)],
        [(81, 0.0, 0.7, 0.66), (77, 0.9, 0.4, 0.54), (74, 1.4, 0.4, 0.52),
         (72, 2.0, 0.7, 0.65), (77, 3.0, 0.35, 0.58), (81, 3.5, 0.4, 0.62)],
        [(80, 0.0, 0.75, 0.60), (76, 1.0, 0.45, 0.49), (74, 1.6, 0.4, 0.48),
         (71, 2.25, 0.75, 0.58), (68, 3.2, 0.35, 0.44), (76, 3.55, 0.3, 0.46)],
    ]
    arpeggio_order = (0, 3, 2, 4, 1, 4, 2, 3)
    dynamics = (0.72, 0.82, 0.76, 0.86, 0.79, 0.92, 1.0, 0.78)

    for bar, chord in enumerate(chords):
        bar_beat = bar * 4
        dynamic = dynamics[bar]

        # Rolling eighth-note accompaniment, with a bass pulse at each bar.
        for step, tone_index in enumerate(arpeggio_order):
            midi = chord[tone_index]
            velocity = dynamic * (0.86 if step % 2 else 1.0)
            add_piano_note(left, right, midi, bar_beat + step * 0.5, 0.46, velocity, -0.36)
        add_piano_note(left, right, chord[0] - 12, bar_beat, 1.45, dynamic * 0.82, -0.68)
        add_piano_note(left, right, chord[0] - 12, bar_beat + 2, 1.15, dynamic * 0.56, -0.68)

        for midi, offset, length, velocity in melody[bar]:
            # Gentle timing looseness lends the line a played, lyrical feel.
            rubato = (0.018, -0.012, 0.01, -0.016, 0.012, -0.008)[round(offset * 2) % 6]
            add_piano_note(
                left, right, midi, bar_beat + offset + rubato, length,
                dynamic * velocity, 0.36,
            )

    # Crossfade the dominant-to-tonic cadence over the loop point.
    crossfade = round(0.12 * SAMPLE_RATE)
    for index in range(crossfade):
        blend = index / crossfade
        tail_index = FRAMES - crossfade + index
        left[tail_index] = left[tail_index] * (1 - blend) + left[index] * blend
        right[tail_index] = right[tail_index] * (1 - blend) + right[index] * blend

    peak = max(max(map(abs, left)), max(map(abs, right))) or 1
    target_peak = 0.45  # Leaves headroom for the app's 2x playback gain.
    scale = target_peak / peak
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(OUT), "wb") as wav:
        wav.setnchannels(2)
        wav.setsampwidth(2)
        wav.setframerate(SAMPLE_RATE)
        frames = (
            struct.pack(
                "<hh",
                round(max(-1, min(1, left[index] * scale)) * 32767),
                round(max(-1, min(1, right[index] * scale)) * 32767),
            )
            for index in range(FRAMES)
        )
        wav.writeframes(b"".join(frames))

    print(f"Wrote {OUT} ({FRAMES / SAMPLE_RATE:.1f}s, stereo, peak {target_peak:.2f})")


if __name__ == "__main__":
    main()
