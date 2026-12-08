# Milo Animation Formula

Entry for make.fun competition
`u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d`
— "Scene-Locked: The Milo Animation Formula".

One offline Python 3.13 program, `main.py` (stdlib only, deterministic:
no randomness, no clock, no network). It writes the scene-locked
animation formula for "Milo the Orange Cat and the Rain Lantern" to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

The formula (986 characters, within the 1–1000 gate) packs:

- **LOCK** — Milo's fixed character design (orange tabby, white
  chest and chin, M forehead stripes, green eyes, pink nose,
  3 heads tall, tail 1 head) and a locked palette, pasted verbatim
  atop every scene prompt, with seed 42 and one reference image.
- **TEMPLATE** — `[LOCK]+[scene]+[action]+[camera]+[light]+[sound]`
  plus a negative prompt that blocks drift.
- **CHAIN** — storyboard 6 shots → image gen → img2vid → upscale →
  teal-orange grade → mix, with concrete settings (seed 42, cfg 7,
  motion 0.3, locked camera, 24fps, grain 5%); re-render any shot
  where the cat drifts.
- **SOUND** — rain loop, lantern hum (220 Hz from scene 3), one piano
  motif, one narrator voice, all level-locked across scenes.
- **SCENES** — six shots from the first rainy street to the lantern's
  glow fading into dawn.
- **CHECK** — every shot must pass the LOCK, sound beds stay
  continuous, grade stays matched.

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/o python3 main.py
```

## Verify

Output is byte-identical across runs, 986 chars / 998 bytes, UTF-8,
non-blank — inside the gate (1–1000 characters).
