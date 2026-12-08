"""Milo Animation Formula: write the scene-locked formula to entry.txt.

Deterministic, stdlib only, no randomness, no clock, no network.
The formula text is embedded below; the program writes it verbatim.
"""

import os

FORMULA = """MILO FORMULA — Milo the Orange Cat and the Rain Lantern
LOCK (paste verbatim atop every prompt): Milo=orange tabby, white chest+chin, M forehead stripes, green eyes, pink nose, 3 heads tall, tail 1 head; palette fur #E8862E, night #2B3A55, lantern gold #FFC65C. Seed 42, same ref image, 16:9.
TEMPLATE: [LOCK]+[scene]+[action]+[camera]+[light]+[sound]. Neg: no extra cats, text, morphing, colour shift.
CHAIN: 6 shots→image gen (seed 42,cfg 7)→img2vid (motion 0.3,locked cam,24fps)→upscale→grade teal-orange LUT,grain 5%→mix. Re-render drift.
SOUND: rain -18dB always; lantern hum 220Hz -24dB from S3; piano C-Am-F-G 72bpm; narrator warm -12dB; no other voices.
SCENES: 1 Rainy street wide, Milo under awning, blue night. 2 Close-up: finds lantern, gold on fur. 3 Carries lantern, tracking, hum on. 4 Alley, lantern lights puddles. 5 Rooftop, lantern raised, city blooms. 6 Asleep by lantern, gold fades to dawn, rain stops.
CHECK: each shot passes LOCK, beds continuous, grade matched."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Atomic write: never leave a half-written entry.txt behind.
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    os.replace(tmp, path)


if __name__ == "__main__":
    main()
