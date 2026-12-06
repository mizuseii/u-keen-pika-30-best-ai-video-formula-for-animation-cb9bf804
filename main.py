#!/usr/bin/env python3
"""Write the chosen make.fun entry text to /output/entry.txt.

The program holds the entry text as a single constant and writes it, and
nothing else, to ``entry.txt``. It is deterministic: no network, no
randomness, no time dependence, no input. Before writing, it runs the same
gate the bounty applies: the text must be non-blank UTF-8 of 1-1000
characters. Falls back to ./output/entry.txt locally when /output does not
exist.
"""

import os

ENTRY_TEXT = (
    "TEMPLATE: '[CHAR], [ACTION], [SETTING], [LIGHT], Pixar-style 3D, soft warm "
    "lighting, 9:16, 24fps, camera [MOVE]'. CHAR: 'Milo, small orange tabby cat, "
    "big green eyes, blue knitted scarf'. CHARACTER LOCK: sheet + seed 424242 + "
    "ref milo_ref.png as start frame each scene; drift = regenerate, same seed. "
    "TOOLS: Runway Gen-4, Kling 2.1 motion brush, ElevenLabs (Milo meow, one "
    "voice), Suno piano 72 BPM, CapCut -14 LUFS. SET: 1080x1920, 24fps, cfg 7, "
    "motion 5/10, 5s/scene, LUT Warm Rain. STEPS: lock sheet/seed/ref > stills > "
    "animate > voice+SFX > piano > grade > QC. SCENES: S1 Milo walks alone, "
    "gentle rain, lantern unlit, slow push-in, rain only. S2 lantern lights warm "
    "gold, rain turns to sparkles, slow orbit, piano swells. S3 Milo shares light "
    "with friends under one big umbrella, static wide, meow + piano + rain. "
    "SOUND: one rain loop -20dB, one piano track, one meow voice, all scenes. "
    "CARRY-OVER: last frame = next start frame; seed, ref, voice, LUT fixed."
)


def validate_entry(text):
    """Gate self-check mirroring the bounty gate.

    The entry must be non-blank UTF-8 text of 1-1000 characters.
    Raises ValueError (or UnicodeEncodeError) instead of writing bad output.
    """
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry text must be non-blank")
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry text must be 1-1000 characters, got %d" % len(text))
    text.encode("utf-8")
    return text


def main():
    text = validate_entry(ENTRY_TEXT)
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(".", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
