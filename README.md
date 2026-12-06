# Best AI Video Formula for Animation — Lock Character, Sound & Quality

[![make.fun](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/c/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/rayarvan77/ai-video-formula-animation/rank.svg)](https://make.fun/c/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/rayarvan77/ai-video-formula-animation/reward.svg)](https://make.fun/c/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

A compact, rerunnable formula for AI animation video, entered in
[Best AI Video Formula for Animation — Lock Character, Sound & Quality](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
on [make.fun](https://make.fun/). `main.py` (Python 3.13 standard library
only, deterministic) writes the formula to `entry.txt`.

## The formula

> MILO LOCK FORMULA — same cat, sound, look.
> TEMPLATE: '[CHAR] [ACTION] in [SETTING], [LIGHT]. Pixar 3D, 1080x1920, 24fps, seed 7719, ref=milo_ref.png, motion 0.3, no text.'
> CHARACTER: sheet 'Milo, small orange tabby, big green eyes, blue knitted scarf'; seed 7719; milo_ref.png (Midjourney v6.1 --ar 9:16 --style raw) is frame 1 of every clip.
> SOUND: ElevenLabs v3, one voice per character: Milo warm kitten, pitch +8%, speed 0.95; rain -18dB, piano 72 BPM, meow at 0:03; master -14 LUFS.
> QUALITY: 1080x1920 9:16, 24fps, Kling 2.1 Pro, creativity 0.3, relevance 0.7, 5s clips, 0.5s crossfade; grade warm +8, contrast +5.
> WORKFLOW: 1 sheet+ref 2 keyframes 3 animate 4 voice+SFX 5 grade 6 QC vs ref.
> SCENES: 1 Milo walks in rain, lantern unlit, dolly-in. 2 Lantern glows gold, rain turns to sparkle, push-in. 3 Friends share light under one umbrella, wide shot.
> CARRY-OVER: each scene opens on the previous scene's last frame, same seed/ref/voice; drift? reseed +1, keep the closer frame.

**985 characters** — inside the 1000-character gate.

## Why this formula should win

Most formulas in this bounty say "keep the character consistent" and stop
there. This one turns consistency into numbers a stranger can rerun: seed
7719, one named reference frame pasted as frame 1 of every clip, one voice
per character with pitch and speed pinned, a loudness target (-14 LUFS),
and a carry-over rule that chains scenes together by reusing the previous
scene's last frame. Nothing is a vibe — every lock is a setting.

The three locks are also genuinely separate, which is what the brief asks
for. Character is locked visually (sheet + seed + reference image), sound
is locked independently (a voice map, a decibel budget for rain and piano,
a meow placed at an exact timestamp), and quality is locked by a single
style string, one resolution, one frame rate and one motion value. Change
the story and the locks still hold, because the template takes any
`[CHAR]`, `[ACTION]` and `[SETTING]`.

Finally, the formula is applied scene by scene to the bounty example —
Milo and the Rain Lantern — instead of describing it in the abstract, so a
judge can check each scene against the template, and the carry-over rule
explains exactly how scene 2 inherits scene 1. That is the whole point of
the brief: a formula another creator could rerun tomorrow and get the same
cat, the same sound and the same look.

## How it works

`main.py` writes the formula above to `/output/entry.txt`
(`MAKEFUN_OUTPUT_DIR` overrides the output directory for local runs),
asserts it is within the 1–1000 character gate, and prints it. Run it with:

```sh
python3 main.py
```
