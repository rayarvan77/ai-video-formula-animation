#!/usr/bin/env python3
"""Best AI Video Formula for Animation — Lock Character, Sound & Quality.

A rerunnable formula for AI animation video: one prompt template, one
workflow, one tool chain and exact settings that lock the character, the
sound and the look across every scene. The whole trick is that nothing is
left to chance: the seed, the reference frame, the voice and the grade are
fixed numbers, so a different creator running the same lines tomorrow gets
the same Milo. Applied here to Milo the Orange Cat and the Rain Lantern. Python 3.13 standard library only; deterministic.
"""

import os
from pathlib import Path

FORMULA = """MILO LOCK FORMULA — same cat, sound, look.
TEMPLATE: '[CHAR] [ACTION] in [SETTING], [LIGHT]. Pixar 3D, 1080x1920, 24fps, seed 7719, ref=milo_ref.png, motion 0.3, no text.'
CHARACTER: sheet 'Milo, small orange tabby, big green eyes, blue knitted scarf'; seed 7719; milo_ref.png (Midjourney v6.1 --ar 9:16 --style raw) is frame 1 of every clip.
SOUND: ElevenLabs v3, one voice per character: Milo warm kitten, pitch +8%, speed 0.95; rain -18dB, piano 72 BPM, meow at 0:03; master -14 LUFS.
QUALITY: 1080x1920 9:16, 24fps, Kling 2.1 Pro, creativity 0.3, relevance 0.7, 5s clips, 0.5s crossfade; grade warm +8, contrast +5.
WORKFLOW: 1 sheet+ref 2 keyframes 3 animate 4 voice+SFX 5 grade 6 QC vs ref.
SCENES: 1 Milo walks in rain, lantern unlit, dolly-in. 2 Lantern glows gold, rain turns to sparkle, push-in. 3 Friends share light under one umbrella, wide shot.
CARRY-OVER: each scene opens on the previous scene's last frame, same seed/ref/voice; drift? reseed +1, keep the closer frame."""


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = FORMULA.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
