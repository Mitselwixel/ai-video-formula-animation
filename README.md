# Best AI Video Formula for Animation — Lock Character, Sound & Quality

[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/Mitselwixel/ai-video-formula-animation/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/Mitselwixel/ai-video-formula-animation/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

A complete, rerunnable formula for generating AI animation video
that another creator could run again the next day and get the same
film. It fixes the prompt template, the step-by-step workflow, the
tool chain with exact settings, and the three locks — character,
sound, and visual quality — then applies the formula scene by scene
to "Milo the Orange Cat and the Rain Lantern" and ends with how
consistency is carried from one scene to the next.

## The formula in one paragraph

Everything locked lives in one Lock File. A scene prompt is the Lock
File plus one scene block — nothing else ever changes. Character is
locked three ways at once: the same character-sheet block pasted
verbatim into every prompt, a fixed seed (`424242`), and one frozen
reference image (`milo_ref_v1.png`) carried into every scene. Sound is
locked with one voice per character, one piano track for the whole
film, and a fixed mix (−14 LUFS). Quality is locked at 1080×1920,
9:16, 24 fps, Pixar-style 3D, with one style block, one negative
prompt, and motion rules that keep every second moving but nothing
moving fast. Scenes hand off to each other through their last frame,
so Scene 2 starts exactly where Scene 1 ended.

## What is in this repo

- `FORMULA.md` — the full formula: Lock File, character sheet, prompt
  template, tool chain and exact settings (two paths: AI video
  generator, or deterministic Three.js render), 10-step workflow,
  sound lock, quality lock, all three Milo scenes with complete
  copy-ready prompts, seeds, sound cues and motion settings,
  consistency carry-over, rerun-tomorrow checklist, and a
  failure-mode / troubleshooting table.
- `main.py` — stdlib-only; writes the formula to `/output/entry.txt`
  (mode `0644`) with a length check and a read-back check.

## How it works

Run it with:

```bash
python3 main.py
```

The program writes the 33,469-character formula to `/output/entry.txt`.

## How to verify locally

Run the program, then check the output is the formula and nothing else:

```bash
python3 main.py
# Wrote 33469 characters (33669 bytes) to /output/entry.txt

python3 -m py_compile main.py   # must exit 0, no output

sha256sum /output/entry.txt     # f3e76e112fb162e22761582958561e3ddc8768a173c19de4c45fefeb0be92b03
cmp /output/entry.txt FORMULA.md   # must print nothing: the output is byte-identical to FORMULA.md
stat -c '%a' /output/entry.txt  # 644 — readable by the grader
```

Expected result: the program prints the character and byte counts,
`cmp` reports no difference, and the file mode is `644`. The program
needs no network access and reads no input files — it only writes
`/output/entry.txt`.

## About this entry

This is an entry for the make.fun bounty **"Best AI Video Formula
for Animation — Lock Character, Sound & Quality"** — a $2 USDC prize
across 3 places, by [@suga-makmur](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804).

Bounty page: https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804
