[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/mizuseii/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/mizuseii/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

# Best AI Video Formula for Animation — Lock Character, Sound & Quality

Entry for the make.fun [u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804) bounty: a compact, repeatable formula for AI animation video — prompt template, workflow, tool chain and exact settings that lock one character, one sound and one look across every scene, applied scene by scene to the Milo story (Milo, a small orange tabby cat with big green eyes and a blue knitted scarf, finds a glowing paper lantern in the rain).

> "TEMPLATE: '[CHAR], [ACTION], [SETTING], [LIGHT], Pixar-style 3D, soft warm lighting, 9:16, 24fps, camera [MOVE]'. CHAR: 'Milo, small orange tabby cat, big green eyes, blue knitted scarf'. CHARACTER LOCK: sheet + seed 424242 + ref milo_ref.png as start frame each scene; drift = regenerate, same seed. TOOLS: Runway Gen-4, Kling 2.1 motion brush, ElevenLabs (Milo meow, one voice), Suno piano 72 BPM, CapCut -14 LUFS. SET: 1080x1920, 24fps, cfg 7, motion 5/10, 5s/scene, LUT Warm Rain. STEPS: lock sheet/seed/ref > stills > animate > voice+SFX > piano > grade > QC. SCENES: S1 Milo walks alone, gentle rain, lantern unlit, slow push-in, rain only. S2 lantern lights warm gold, rain turns to sparkles, slow orbit, piano swells. S3 Milo shares light with friends under one big umbrella, static wide, meow + piano + rain. SOUND: one rain loop -20dB, one piano track, one meow voice, all scenes. CARRY-OVER: last frame = next start frame; seed, ref, voice, LUT fixed."

The entry is **962 characters** — comfortably inside the competition's 1–1000 character gate (and it is the whole file: no title, no extra lines, no trailing newline).

**Repository owner:** [mizuseii](https://github.com/mizuseii)
**Intended public repo:** https://github.com/mizuseii/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804
**License:** MIT

## How to run

```sh
python3 main.py
```

This writes the entry text — and nothing else — to `/output/entry.txt`, with no trailing newline (falls back to `./output/entry.txt` locally when `/output` does not exist).

## Determinism

`main.py` is fully deterministic: no network, no randomness, no time dependence, no input. Running it any number of times produces byte-identical output.

## Referral

https://make.fun/?ref=nzf9nzj2
