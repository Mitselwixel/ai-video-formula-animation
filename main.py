#!/usr/bin/env python3
"""Best AI Video Formula for Animation.

Writes the complete formula (FORMULA.md) to /output/entry.txt:
the Three-Lock Formula for AI animation video - lock character,
lock sound, lock quality - applied scene by scene to "Milo the
Orange Cat and the Rain Lantern".

The program is deterministic, uses only the standard library, makes
no network calls, and reads no input files. The formula text is
embedded below so the entry is self-contained.

How it works, in plain terms: the whole formula — the Lock File, the
character sheet, the prompt template, the tool chain, the sound and
quality locks, and the three Milo scenes with their copy-ready
prompts — is stored inside this file as one long string. Running the
program just copies that string to /output/entry.txt and then proves
the copy is exact: it checks the length, reads the file back and
compares it character for character, and confirms the written file is
valid non-empty UTF-8 before reporting how many characters and bytes
it contains. Nothing about the formula itself is computed or altered
at run time, so the output is byte-identical on every run.
"""

import os

FORMULA = """# The Three-Lock Formula for AI Animation Video

**Lock Character. Lock Sound. Lock Quality. Then — and only then — generate.**

A repeatable formula for making a short AI animation video that another
creator can rerun tomorrow and get the same character, the same voices,
and the same look. It was written to be followed literally: every value
that matters is fixed below, every prompt is built from one template,
and nothing that affects consistency is ever retyped freehand.

**The one rule behind everything:** all locked values live in a single
Lock File. A scene prompt is the Lock File plus one scene block. If a
value is not in the Lock File, it is not locked, and it will drift.

**What the formula guarantees when followed exactly:**

- The same character in every scene (same face, fur, clothes, proportions).
- One voice per character, the same voice in every scene.
- One visual style, one resolution, one frame rate, smooth motion throughout.
- A video any second person can reproduce from this document alone.

**What it costs to rerun:** one character-sheet image (made once),
three scene generations (one per scene), one audio mix, one assembly
pass. About 45–60 minutes for a 24-second, three-scene short.

---

## 1. The Lock File

Create one file, `lock-file.md`, before generating anything. It holds
every value below. Paste from it verbatim — never retype a locked value
from memory. If a locked value must change, change it in the Lock File
first, note the change in the change log (Section 10), and regenerate
**all** scenes. A lock changed for one scene only is a broken lock.

| Lock | Value | Notes |
| --- | --- | --- |
| Project | `milo-rain-lantern` | Folder and file prefix for everything |
| Format | 1080 x 1920, 9:16 vertical | Both dimensions even; safe area 10% top, 15% bottom, 5% sides |
| Frame rate | 24 fps, constant | Never mix frame rates between scenes |
| Scene length | 8 seconds per scene | 3 scenes = 24 seconds total |
| Style | Pixar-style 3D animation | Style tokens in Section 3, verbatim every scene |
| Character seed | `424242` | Fixed for the character-sheet image and every reference use |
| Scene seeds | S1 `424201`, S2 `424202`, S3 `424203` | Fixed per scene; never re-roll a seed to "try again" |
| Reference image | `milo_ref_v1.png` | Made once in Step 2; carried into every scene |
| Voice — Milo | `MILO-WARM-01` | Warm young male cat; settings in Section 6 |
| Voice — Pip | `PIP-BRIGHT-02` | Bright small kitten |
| Voice — Nori | `NORI-SOFT-03` | Soft young rabbit |
| Music | One piano track, 72 BPM, C major | Same track under all three scenes; never swap mid-film |
| Mix target | −14 LUFS integrated, −1 dBTP ceiling | Measured on the final mix, not per clip |
| Audio | 48 kHz, 16-bit, stereo | Every stem rendered to this spec before mixing |

---

## 2. Character Sheet (the Character Lock, part 1)

Write the character sheet **once**, in words, before any image exists.
This block is the character. It is pasted verbatim into every prompt,
and it is the text the reference image is generated from. Do not
paraphrase it between scenes — paraphrase is how a cat changes colour.

### Milo — canonical description (paste verbatim)

> Milo, a small orange tabby cat, kitten proportions, round face, big
> round green eyes, small pink nose, short orange fur with darker orange
> tabby stripes on his forehead, cheeks and tail, white chest and white
> paws, wearing a blue knitted scarf with a fringe, the scarf wrapped
> twice around his neck with one end hanging down his chest.

### Friends — canonical descriptions (paste verbatim when they appear)

> Pip, a small grey kitten, round face, amber eyes, grey fur with a
> white belly, wearing a mustard-yellow knitted scarf.

> Nori, a small white rabbit, long ears with pink insides, dark eyes,
> soft white fur, wearing a red knitted scarf.

### Reference image (the Character Lock, part 2)

1. Generate the reference image from the Milo block alone, seed
   `424242`, 1024 x 1024, style tokens from Section 3, prompt:
   `Character sheet, front three-quarter view, neutral standing pose,
   plain warm-grey background, full body visible, [Milo block],
   [style tokens]`.
2. Inspect it against this checklist before accepting it: orange tabby
   stripes visible; green eyes; blue knitted scarf with fringe; white
   chest and paws; kitten proportions (head about one third of body
   height). If any item fails, regenerate with the **same seed** and a
   corrected prompt — never accept a wrong reference and "fix it later".
3. Save the accepted image as `milo_ref_v1.png`. This file is now
   frozen. Every scene uses this exact file as its image reference.
   Never regenerate it, never swap it for a "better" one mid-project.
4. Do the same, once each, for Pip (`pip_ref_v1.png`, seed `424243`)
   and Nori (`nori_ref_v1.png`, seed `424244`). Friends appear only in
   Scene 3, but their references are made now, while the style is
   being set — not later, when the style has drifted.

### Character Lock — the three mechanisms, and why all three are needed

1. **Character sheet (words):** the same description block in every
   prompt, verbatim. Words alone drift; words are the floor, not the
   lock.
2. **Fixed seed (`424242`):** the same seed for the character image
   every time it is needed again. A seed is not a guarantee of an
   identical image across tools, but within one tool it removes the
   largest source of random variation.
3. **Reference image (`milo_ref_v1.png`):** the same image carried into
   every scene generation as an image prompt / character reference, at
   reference strength 0.75 (see Section 4). The image is the anchor;
   the words and the seed keep the anchor honest.

Any one of the three alone fails: words alone drift, a seed alone does
not survive a tool change, an image alone gets reinterpreted. All
three together is the lock.

---

## 3. The Prompt Template

Every scene prompt is built by filling the slots of this one template.
Only the `[SCENE]` slot changes between scenes. Everything else is
copied verbatim from the Lock File.

```text
[STYLE — verbatim, every scene]
Pixar-style 3D animation, soft rounded forms, big expressive eyes,
subsurface fur, warm soft lighting, gentle depth of field, clean
readable silhouette, family-film look, high detail, smooth motion.

[CHARACTER — verbatim, every scene]
[Paste the Milo block from Section 2. Add Pip and Nori blocks only
in scenes where they appear.]

[SCENE — the only slot that changes]
[One paragraph: where Milo is, what he is doing, what the lantern
is doing, the weather, the mood. Two to four sentences. Present
tense. No new character traits, no new colours, no new clothes.]

[CAMERA + MOTION — verbatim structure, values per scene]
Camera: [movement, e.g. slow push-in]. Shot: [framing, e.g. medium
wide shot, eye level]. Motion: [what moves and how fast, e.g. Milo
walks at a slow stroll, scarf swaying gently, rain falling straight
down]. Duration: 8 seconds, 24 fps.

[NEGATIVE — verbatim, every scene]
No photorealism, no anime, no text, no watermark, no logo, no extra
limbs, no deformed paws, no changing fur colour, no missing scarf,
no harsh shadows, no flicker, no morphing, no jump cuts, no camera
shake.
```

**Template rules:**

- Never add a trait to the `[SCENE]` slot that is not in the character
  sheet. A new trait in one scene is a new character in that scene.
- Never shorten the `[CHARACTER]` block to "save tokens". The full
  block is the lock; a shortened block is an unlocked character.
- Never change the `[STYLE]` or `[NEGATIVE]` blocks between scenes.
  If the style needs changing, the project restarts from Step 1.
- Write the full prompt for a scene, read it back, and check it
  against the template before generating. A prompt checked after
  generation is a wasted generation.

---

## 4. Tool Chain and Exact Settings

The formula is tool-agnostic: any generator that accepts an image
reference and a fixed seed can run Path A, and any deterministic
renderer can run Path B. Pick one path for the whole film and do not
switch mid-project. The settings below are the same on either path;
only the tool that enforces them differs.

### Path A — AI video generator (image-to-video)

Use for: fastest route, generator-native motion and lighting.

| Setting | Value |
| --- | --- |
| Input | First-frame image = `milo_ref_v1.png` (or the previous scene's last frame, Section 9) + full text prompt from Section 3 |
| Reference strength / character weight | 0.75 |
| Seed | Scene seed from the Lock File (`424201` / `424202` / `424203`) |
| Resolution | 1080 x 1920 |
| Frame rate | 24 fps |
| Duration | 8 s per scene |
| Motion strength / dynamism | 5 out of 10 (medium-low: a walking cat, falling rain — never a chase) |
| Camera control | Fixed per scene (see Sections 8.1–8.3); no auto camera |
| Style preset | None — style comes from the prompt tokens, not a preset |

### Path B — Deterministic local render (Three.js + headless Chrome + ffmpeg)

Use for: fully reproducible frames, no generator randomness at all.
This is the pipeline of the `cinematic-3d-video` skill: a Three.js
scene rendered frame by frame in headless Chrome with a virtual clock,
encoded with ffmpeg. The `claude-shorts-skills` pipeline (three.js
inside Remotion) follows the same rules.

| Setting | Value |
| --- | --- |
| Scene code | One `index.html` per scene, `window.seek(t)` drawing frame `t`, `window.__ready` set only after all assets load |
| Randomness | Seeded `rng()` only — no `Math.random()`, no `Date.now()`, no `clock.getDelta()`; every animated value is a pure function of `t` |
| Characters | Built from geometry with the Section 2 proportions (Milo: orange tabby material, green-eye meshes, blue scarf torus/ribbon mesh); same character module imported by all three scenes |
| Resolution | 1080 x 1920, `devicePixelRatio` set, `--scale 2` on the final render only |
| Frame rate | 24 fps, 192 frames per 8 s scene |
| Encode | `libx264`, constant frame rate, yuv420p |
| Assembly | Render each scene to its own MP4 with identical settings, join with `ffmpeg -f concat -c copy` (no re-encode); crossfades live inside scenes, not between files |
| Verification | `ffprobe` for duration/size/fps, plus 2–3 extracted frames actually looked at per scene before accepting |

### Settings that are identical on both paths

- 1080 x 1920, 9:16, 24 fps, 8 s per scene.
- Style tokens, character blocks, negative prompt: verbatim from
  Sections 2–3.
- Character reference: `milo_ref_v1.png` (Path A) or the shared
  character module (Path B).
- Safe area: no character face, text, or important action outside
  10% top / 15% bottom / 5% sides.
- QA gate per scene before moving on: character matches the reference
  image; scarf present and blue; eyes green; no flicker; no frozen
  stretch longer than 1 second; no text in frame. A scene that fails
  any item is regenerated with the **same seed** — never a new seed.

---

## 5. Workflow, Step by Step

1. **Write the Lock File (Section 1).** All values, one file. This is
   the only place a locked value may be changed.
2. **Write the character sheet (Section 2) and generate the reference
   images.** Milo, Pip, Nori — once each, fixed seeds, checklist
   inspection, files frozen as `*_ref_v1.png`.
3. **Write the three scene prompts from the template (Section 3).**
   Full prompts, on paper, before any generation. Read each back
   against the template.
4. **Record the voices (Section 6).** One voice per character, test
   lines recorded and approved before any scene is generated, so a
   voice problem is found in minutes, not after three renders.
5. **Generate Scene 1.** Reference image + full prompt + seed
   `424201`. Run the QA gate (Section 4). Keep the last frame as
   `s1_last.png`.
6. **Generate Scene 2.** Reference image + full prompt + seed
   `424202`, first frame seeded from `s1_last.png` (Section 9). QA
   gate. Keep the last frame as `s2_last.png`.
7. **Generate Scene 3.** Reference image + full prompt + seed
   `424203`, first frame seeded from `s2_last.png`. Pip and Nori
   blocks included. QA gate.
8. **Sound design and mix (Section 6).** Lay the rain bed, piano, and
   voices on the locked timeline. Mix to −14 LUFS. Listen to the whole
   24 seconds in one pass, no skipping.
9. **Assembly.** Join the three scenes in order, add the crossfades
   (0.5 s, inside the scenes), add the title card only at the very
   start (first 1.5 s, inside the safe area). Export 1080 x 1920,
   24 fps, H.264.
10. **Final watch-through.** Watch the whole film twice: once with
    sound, once muted. Check the continuity list (Section 9). If
    anything fails, fix it in the Lock File or the scene prompt and
    regenerate that scene — never patch the finished video.

---

## 6. Sound Lock

Sound is locked the same way the character is: one voice per
character, one music track, one mix — all fixed before generation.

### Voice casting (one voice per character, never shared, never swapped)

| Character | Voice ID | Voice character | Settings |
| --- | --- | --- | --- |
| Milo | `MILO-WARM-01` | Warm young male cat, gentle, slightly curious | Pitch +0, rate 0.95, stability 0.65, similarity 0.80 |
| Pip | `PIP-BRIGHT-02` | Bright small kitten, quick, cheerful | Pitch +2, rate 1.05, stability 0.65, similarity 0.80 |
| Nori | `NORI-SOFT-03` | Soft young rabbit, calm, slow | Pitch +1, rate 0.90, stability 0.70, similarity 0.80 |
| Narrator | None — no narrator | The film has no narration; story is told by image and sound | — |

**Voice rules:**

- Record every line for one character in one session, with the same
  voice ID and the same settings. A voice recorded on two different
  days with two different settings is two voices.
- Milo's meow is one recorded sound, `milo_meow_warm.wav`, reused in
  every scene where he meows. Never generate a fresh meow per scene.
- No character ever speaks in another character's voice. If a line is
  reassigned, it is re-recorded in the new character's voice.
- Test line (record and approve before Scene 1): Milo — "Mrrp? Oh —
  hello, little light." If the test line sounds wrong, fix the voice
  now, not after the mix.

### Sound design (stated, per scene — full cue list in Section 8)

- **Rain:** one continuous soft-rain loop, `rain_soft_loop.wav`,
  48 kHz stereo, looped seamlessly across all three scenes. It never
  stops and never restarts between scenes — it is one bed, not three.
- **Scene 2 sparkle:** rain crossfades into a light sparkle shimmer
  (`sparkle_shimmer.wav`, high bell tones, no melody) over 2 seconds
  as the lantern lights. The rain bed drops 6 dB under the shimmer
  and returns to full level in Scene 3.
- **Lantern hum:** a single warm sine-pad tone, 220 Hz, barely audible
  (−30 dB), present only while the lantern glows (Scenes 2–3). It is
  the lantern's "voice".
- **Footsteps / movement:** soft paw pads on wet stone, one step per
  0.8 s while Milo walks (Scene 1 only), −24 dB, never louder than
  the rain.
- **Umbrella (Scene 3):** rain patter on fabric replaces rain on
  stone — same loop, low-pass filtered at 800 Hz, −3 dB. The change
  is a filter, not a new recording.
- **SFX source rule:** recorded or CC0 library sounds only, listed in
  the mix sheet with their source. No synthesised SFX except the
  lantern hum.

### Music plan

- **One track, whole film:** gentle solo piano, 72 BPM, C major,
  `piano_gentle_72bpm.wav`. Same track under all three scenes.
- **Arrangement by scene:** Scene 1 — sparse, one note every 2 bars,
  low register (the lonely walk). Scene 2 — the melody enters, mid
  register, as the lantern lights (the wonder). Scene 3 — full gentle
  melody with a second voice in harmony (the shared warmth).
- **Never:** a second track, a tempo change, a key change, or a music
  swap between scenes. The piano is the emotional continuity.
- **Mix levels (relative, before the −14 LUFS master):** voice −12 dB,
  rain bed −20 dB, piano −18 dB, sparkle shimmer −22 dB, lantern hum
  −30 dB, footsteps −24 dB. Music sits under the voice, never over it.
- **Loudness:** final mix −14 LUFS integrated, true peak −1 dBTP.
  Measure the finished 24 seconds, not individual clips.

---

## 7. Visual Quality Lock

- **Resolution:** 1080 x 1920, 9:16 vertical, both dimensions even.
  Upscaling a 720p scene to 1080p is forbidden — generate at full
  resolution.
- **Frame rate:** 24 fps constant, every scene, every export. No
  30 fps scene next to a 24 fps scene.
- **One style:** the Section 3 style tokens, verbatim, every scene.
  One style means one style — no scene gets a "slightly different"
  look for mood. Mood comes from lighting and colour temperature,
  not from changing the style.
- **Lighting:** soft warm key light, cool rim light for the rain
  (Scene 1), warm gold light from the lantern (Scenes 2–3). Colour
  temperature: Scene 1 cool blue-grey (6500 K feel), Scene 2 warming
  to gold (3500 K feel) as the lantern lights, Scene 3 warm gold
  throughout (3200 K feel). The temperature shift is the story's
  emotional arc — and it is the **only** thing allowed to change
  between scenes.
- **Motion settings that stay smooth:**
  - Camera: slow push-in only, at most 5% scale change per 8 s shot;
    no whip pans, no handheld shake, no snap zooms.
  - Character motion: walk cycle at a slow stroll (one step per
    0.8 s), scarf sway as a slow sine (period 2 s), tail sway slow
    (period 3 s). Nothing moves faster than the eye can follow.
  - Rain: falls straight down, constant speed, no gusts. Sparkles in
    Scene 2 rise slowly (0.2 m/s equivalent), never fast.
  - Motion strength (Path A): 5/10. Motion blur: light, only on the
    fastest element (rain). No motion blur on the character's face.
  - No frozen frames: something moves in every second — rain, scarf,
    tail, lantern glow, camera creep. A still frame is a failed frame.
- **Depth of field:** gentle, face sharp, background soft. The
  background never competes with Milo's face.
- **Quality QA gate (every scene, before moving on):** resolution
  1080 x 1920 confirmed by `ffprobe`; frame rate 24 fps confirmed;
  character matches `milo_ref_v1.png`; scarf blue and present; eyes
  green; no flicker; no frozen stretch over 1 s; no text, watermark,
  or logo in frame; safe area respected. Any fail: regenerate with
  the same seed.

---

## 8. The Formula Applied: "Milo the Orange Cat and the Rain Lantern"

Three scenes, 8 seconds each, 24 seconds total. Each scene below is a
complete, copy-ready generation order: full prompt, seed, reference,
camera, motion, sound cues, and the transition out.

### 8.1 Scene 1 — The Walk in the Rain (0:00–0:08)

**Story beat:** Milo walks alone through gentle rain. The lantern is
unlit. The mood is quiet and a little lonely.

**Full prompt (copy verbatim):**

```text
Pixar-style 3D animation, soft rounded forms, big expressive eyes,
subsurface fur, warm soft lighting, gentle depth of field, clean
readable silhouette, family-film look, high detail, smooth motion.

Milo, a small orange tabby cat, kitten proportions, round face, big
round green eyes, small pink nose, short orange fur with darker orange
tabby stripes on his forehead, cheeks and tail, white chest and white
paws, wearing a blue knitted scarf with a fringe, the scarf wrapped
twice around his neck with one end hanging down his chest.

A quiet cobblestone lane at dusk in gentle rain, cool blue-grey light.
Milo walks slowly alone down the middle of the lane toward camera,
carrying a small unlit paper lantern in his right paw, the lantern
dark and still. Puddles reflect the grey sky. Milo's ears are a little
low and his eyes look ahead, hopeful but alone. Rain falls straight
down in soft streaks.

Camera: slow push-in, 5% over the shot. Shot: medium wide shot, eye
level, Milo centred, full body visible. Motion: Milo walks at a slow
stroll, one step per 0.8 seconds, scarf swaying gently, tail low with
a slow sway, rain falling straight down. Duration: 8 seconds, 24 fps.

No photorealism, no anime, no text, no watermark, no logo, no extra
limbs, no deformed paws, no changing fur colour, no missing scarf,
no harsh shadows, no flicker, no morphing, no jump cuts, no camera
shake.
```

| Setting | Value |
| --- | --- |
| Seed | `424201` |
| Reference image | `milo_ref_v1.png`, strength 0.75 |
| First frame | `milo_ref_v1.png` (character) on the lane background |
| Camera | Slow push-in, 5%, eye level, medium wide |
| Motion | Walk 1 step / 0.8 s; scarf sway period 2 s; tail sway period 3 s |
| Lighting | Cool blue-grey, 6500 K feel; lantern unlit, no glow |
| Sound cues | Rain bed full (−20 dB); soft paw steps every 0.8 s (−24 dB); piano sparse, low register (−18 dB); no meow; no lantern hum |
| Transition out | Last 0.5 s: camera holds on Milo's face as he notices something off-screen right; save last frame as `s1_last.png` |

### 8.2 Scene 2 — The Lantern Lights (0:08–0:16)

**Story beat:** The lantern lights up warm gold, and the rain turns
to sparkles. The mood flips from lonely to wonder.

**Full prompt (copy verbatim):**

```text
Pixar-style 3D animation, soft rounded forms, big expressive eyes,
subsurface fur, warm soft lighting, gentle depth of field, clean
readable silhouette, family-film look, high detail, smooth motion.

Milo, a small orange tabby cat, kitten proportions, round face, big
round green eyes, small pink nose, short orange fur with darker orange
tabby stripes on his forehead, cheeks and tail, white chest and white
paws, wearing a blue knitted scarf with a fringe, the scarf wrapped
twice around his neck with one end hanging down his chest.

The same quiet cobblestone lane at dusk. Milo has stopped walking and
holds the paper lantern up with both paws at chest height. The lantern
lights up warm gold from inside, glowing bright and soft, and the warm
light washes over Milo's face and the wet cobblestones. The falling
rain turns to golden sparkles that drift upward slowly around him.
Milo's big green eyes are wide with wonder and his mouth is open in a
small happy gasp, ears up.

Camera: slow push-in, 5% over the shot, ending on a medium close-up of
Milo's face and the lantern. Shot: medium shot, eye level. Motion:
Milo still except for breathing and a slow blink, scarf swaying
gently, sparkles rising slowly at 0.2 m/s, lantern glow pulsing very
slowly, brighter on a 4-second cycle. Duration: 8 seconds, 24 fps.

No photorealism, no anime, no text, no watermark, no logo, no extra
limbs, no deformed paws, no changing fur colour, no missing scarf,
no harsh shadows, no flicker, no morphing, no jump cuts, no camera
shake.
```

| Setting | Value |
| --- | --- |
| Seed | `424202` |
| Reference image | `milo_ref_v1.png`, strength 0.75 |
| First frame | `s1_last.png` (last frame of Scene 1) — the carry-over frame |
| Camera | Slow push-in 5%, ending medium close-up on face + lantern |
| Motion | Milo still (breathing, one slow blink at 0:04); sparkles rise 0.2 m/s; glow pulse 4 s cycle |
| Lighting | Warms from 6500 K to 3500 K feel across the first 2 s; lantern is the key light from 0:02 on |
| Sound cues | Rain bed drops 6 dB at 0:01 and crossfades to sparkle shimmer over 2 s (−22 dB); piano melody enters, mid register, at 0:02; lantern hum 220 Hz fades in at 0:02 (−30 dB); Milo's warm meow `milo_meow_warm.wav` once at 0:03 (−12 dB) |
| Transition out | Last 0.5 s: glow at full warm gold, sparkles drifting; save last frame as `s2_last.png` |

### 8.3 Scene 3 — Sharing the Light (0:16–0:24)

**Story beat:** Milo shares the light with his friends under one big
umbrella. The mood is warm togetherness — the film's payoff.

**Full prompt (copy verbatim):**

```text
Pixar-style 3D animation, soft rounded forms, big expressive eyes,
subsurface fur, warm soft lighting, gentle depth of field, clean
readable silhouette, family-film look, high detail, smooth motion.

Milo, a small orange tabby cat, kitten proportions, round face, big
round green eyes, small pink nose, short orange fur with darker orange
tabby stripes on his forehead, cheeks and tail, white chest and white
paws, wearing a blue knitted scarf with a fringe, the scarf wrapped
twice around his neck with one end hanging down his chest. Pip, a
small grey kitten, round face, amber eyes, grey fur with a white
belly, wearing a mustard-yellow knitted scarf. Nori, a small white
rabbit, long ears with pink insides, dark eyes, soft white fur,
wearing a red knitted scarf.

The same cobblestone lane at dusk, now warm and golden. Milo, Pip
and Nori sit close together under one big umbrella, the glowing paper
lantern hanging from the umbrella's centre and lighting all three
faces warm gold. Milo holds the lantern's string, Pip leans against
Milo's side, Nori's ears are up and happy. Golden sparkles drift
slowly around the umbrella. Everyone is smiling, eyes bright, safe
and together in the rain.

Camera: slow push-in, 5% over the shot. Shot: medium wide shot, eye
level, all three characters fully visible under the umbrella. Motion:
all three breathe gently, Milo's tail sways slowly, Pip's ear twitches
once at 0:04, Nori blinks slowly, sparkles drift upward at 0.2 m/s,
lantern glow steady warm gold. Duration: 8 seconds, 24 fps.

No photorealism, no anime, no text, no watermark, no logo, no extra
limbs, no deformed paws, no changing fur colour, no missing scarf,
no harsh shadows, no flicker, no morphing, no jump cuts, no camera
shake.
```

| Setting | Value |
| --- | --- |
| Seed | `424203` |
| Reference images | `milo_ref_v1.png` + `pip_ref_v1.png` + `nori_ref_v1.png`, strength 0.75 each |
| First frame | `s2_last.png` (last frame of Scene 2) — the carry-over frame |
| Camera | Slow push-in 5%, eye level, medium wide, all three in frame |
| Motion | Breathing only + tail sway 3 s + Pip ear twitch at 0:04 + Nori slow blink; sparkles 0.2 m/s |
| Lighting | Warm gold throughout, 3200 K feel; lantern is the key light |
| Sound cues | Rain bed on fabric (low-pass 800 Hz, −3 dB, −20 dB); piano full gentle melody with harmony (−18 dB); lantern hum steady (−30 dB); Milo warm meow once at 0:02, Pip bright chirp at 0:04, Nori soft happy sound at 0:06 (each −12 dB, own voice) |
| Transition out | Last 1.0 s: slow fade to warm gold, then to black over the final 0.5 s; end card (title only) inside the safe area |

---

## 9. Consistency From One Scene to the Next

Consistency is not checked at the end. It is carried, frame by frame,
by four mechanisms:

1. **Last-frame handoff.** The last frame of Scene N (`s1_last.png`,
   `s2_last.png`) is the first frame of Scene N+1. The next scene
   starts from where the last one ended — same pose, same light
   direction, same lantern state. A scene that starts from a fresh
   image instead of the handoff frame has already broken continuity.
2. **The Lock File never changes mid-film.** Style tokens, character
   blocks, seeds, voices, music, mix levels — identical in every
   scene. The only values allowed to change between scenes are the
   ones listed in each scene's table (lighting temperature, sound
   cues, the scene block itself). If a value is not in a scene table,
   it does not change.
3. **The reference image travels.** `milo_ref_v1.png` is attached to
   every scene generation at strength 0.75, including Scenes 2 and 3
   — not just Scene 1. The handoff frame sets the pose; the reference
   image keeps the face.
4. **The continuity checklist (run after every scene, and once more
   on the finished film):**
   - [ ] Milo's fur is the same orange, stripes in the same places.
   - [ ] Scarf is blue, knitted, fringe visible, wrapped twice.
   - [ ] Eyes green in every scene; eye size unchanged.
   - [ ] Lantern: unlit in Scene 1, lit warm gold in Scenes 2–3,
     same shape and size throughout.
   - [ ] Lighting temperature follows the arc: cool (S1) → warming
     (S2) → warm gold (S3). No scene jumps back to cool.
   - [ ] Rain: falling in S1, turning to sparkles in S2, sparkles +
     fabric patter in S3. No scene repeats an earlier rain state.
   - [ ] Voices: Milo's meow is the same recording in S2 and S3.
   - [ ] Piano: one track, continuous, no restart or swap.
   - [ ] Camera: push-in only, same speed, same eye level, no cut
     to a new angle between scenes.
   - [ ] No text, watermark, or logo in any frame.

### Change log (the rule that protects the lock)

Any change to a locked value is written here first, with the reason,
and then all three scenes are regenerated. A change applied to one
scene only is not a change — it is a continuity error.

| Date | What changed | Why | Scenes regenerated |
| --- | --- | --- | --- |
| — | (none yet) | — | — |

---

## 10. Rerun-Tomorrow Checklist

Another creator, tomorrow, with only this document:

- [ ] Read the Lock File (Section 1). Do not start generating first.
- [ ] Copy the Milo block (Section 2) verbatim. Do not paraphrase.
- [ ] Generate `milo_ref_v1.png` with seed `424242`. Pass the
      Section 2 checklist before continuing.
- [ ] Generate Pip and Nori references with seeds `424243` / `424244`.
- [ ] Record the three voices with the Section 6 settings. Approve
      the Milo test line before Scene 1.
- [ ] Build Scene 1 from the Section 8.1 prompt, seed `424201`.
      Run the QA gate. Save `s1_last.png`.
- [ ] Build Scene 2 from the Section 8.2 prompt, seed `424202`,
      first frame `s1_last.png`. Run the QA gate. Save `s2_last.png`.
- [ ] Build Scene 3 from the Section 8.3 prompt, seed `424203`,
      first frame `s2_last.png`. Run the QA gate.
- [ ] Mix the sound to Section 6 levels, master to −14 LUFS.
- [ ] Assemble, export 1080 x 1920 / 24 fps, and run the Section 9
      continuity checklist on the finished film.
- [ ] If anything fails, fix the Lock File or the prompt and
      regenerate that scene with the **same seed** — never a new one.

**Time budget for a rerun:** Lock File + character sheet 15 min;
references 10 min; voices 10 min; three scenes 15 min; mix 10 min;
assembly + final watch 10 min. About 70 minutes, most of it waiting
on generation.

---

## 11. Failure Modes and Troubleshooting

| Symptom | Likely cause | Fix (in order) |
| --- | --- | --- |
| Milo's fur colour changes between scenes | Character block paraphrased, or reference image not attached | Paste the Section 2 block verbatim; attach `milo_ref_v1.png` at 0.75 to every scene |
| Milo's face looks like a different cat | Reference strength too low, or a new seed | Raise reference strength to 0.75; use the scene seed from the Lock File, never a fresh roll |
| Scarf missing or wrong colour | Negative prompt dropped, or scene block mentions clothing | Restore the full negative prompt; never describe clothes in the scene block |
| Eyes change colour or size | Style tokens changed between scenes | Copy the style block verbatim; check it character by character against Section 3 |
| Voice sounds like a different character | Voice ID or settings changed between sessions | Re-record with the Section 6 voice ID and settings in one session; reuse `milo_meow_warm.wav`, do not regenerate it |
| Rain drowns the voice | Mix levels guessed instead of measured | Reset to Section 6 levels (voice −12 dB, rain −20 dB); measure the master at −14 LUFS |
| Music restarts or changes between scenes | Two tracks, or one track re-triggered per scene | One track, laid once across the full 24 s timeline |
| Flicker or morphing in a scene | Motion strength too high, or camera move too fast | Motion strength 5/10; camera push-in at most 5% per shot; regenerate with the same seed |
| A scene looks frozen | Nothing moves in that second | Add the idle motion from Section 7 (breathing, scarf sway, tail sway, rain, glow pulse) — something must move every second |
| Scene 2 does not follow Scene 1 | No handoff frame used | Start Scene 2 from `s1_last.png`, not from a fresh image |
| Lighting jumps back to cool in Scene 3 | Lighting not carried through the handoff | Check the Section 9 checklist; regenerate Scene 3 from `s2_last.png` with the warm-gold lighting line in the prompt |
| Text or watermark in frame | Negative prompt dropped, or a preset added it | Restore the full negative prompt; do not use a style preset |
| Aspect ratio wrong (not 9:16) | Generator defaulted to landscape | Set 1080 x 1920 explicitly per scene; verify with `ffprobe` before accepting |
| Export stutters or drops frames | Mixed frame rates between scenes | Re-export every scene at 24 fps constant; join with `ffmpeg -f concat -c copy` |

---

## 12. What May Change, and What May Never Change

**May change (per story, per film):** the scene blocks; the number of
scenes; the characters' names and the story; the music track (one
track, chosen once); the voice IDs (one per character, chosen once);
the lighting arc (cool → warm, or any single arc).

**May never change (inside one film):** the character sheet wording;
the seeds; the reference images; the style tokens; the negative
prompt; the resolution, frame rate, and scene length; the voice
settings; the mix levels; the camera rules.

A formula is only a formula if the same inputs give the same film.
Change a locked value and you have a different film — which is fine,
as long as you change it in the Lock File, log it, and regenerate
everything.

---

*Formula version 1.0 — written for "Milo the Orange Cat and the Rain
Lantern". Rerun it tomorrow: it will still work, because nothing in it
depends on today.*
"""

OUTPUT_PATH = "/output/entry.txt"
EXPECTED_LENGTH = 33469


def build_entry():
    """Return the formula text."""
    return FORMULA


def main():
    entry = build_entry()
    if len(entry) != EXPECTED_LENGTH:
        raise SystemExit(
            "Refusing to write: entry is %d characters, expected %d"
            % (len(entry), EXPECTED_LENGTH)
        )
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry)
    # The grader reads outputs as another user, so the file itself
    # must be readable by everyone, not just its owner.
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        written = handle.read()
    if written != entry:
        raise SystemExit("Refusing to finish: read-back mismatch")
    if not written:
        raise SystemExit("Refusing to finish: output is empty")
    # The file must be valid, non-empty UTF-8: re-encode what was
    # read back and count its bytes, so a broken encoding or a
    # truncated write shows up here instead of in the grader.
    encoded = written.encode("utf-8")
    print(
        "Wrote %d characters (%d bytes) to %s"
        % (len(entry), len(encoded), OUTPUT_PATH)
    )


if __name__ == "__main__":
    main()
