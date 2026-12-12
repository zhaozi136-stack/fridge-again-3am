#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M. — v6, realistic "again?" version.

Writes ONE 1024x1024 PNG (at most 1 MiB) to /output/entry.png:
you have opened the fridge for the hundredth time at 3 a.m.,
hoping something new appeared. It has not. The food was waiting
for you: the milk holds up a cardboard sign reading "AGAIN?",
the egg yawns, and the pickle, cheese and carrot glare at you,
arms crossed, utterly done with you.

The artwork (art.jpg, generated for this entry in the recorded
session and shipped beside this program) is decoded, resized to
1024x1024 and palette-quantised so the PNG stays under the size
gate while keeping the photographic fridge light and food texture.
"""
import os

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.environ.get("ENTRY_ART", os.path.join(HERE, "art.jpg"))
OUT = os.environ.get("ENTRY_OUT", "/output/entry.png")
SIZE = (1024, 1024)
MAX_BYTES = 1_048_576


def main():
    img = Image.open(ART).convert("RGB")
    if img.size != SIZE:
        img = img.resize(SIZE, Image.LANCZOS)
    # 256-colour palette with dithering keeps the night-time gradients
    # smooth and the PNG comfortably under 1 MiB.
    img = img.quantize(256, method=Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG)
    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    img.save(OUT, "PNG", optimize=True)
    size = os.path.getsize(OUT)
    assert size <= MAX_BYTES, f"entry.png is {size} bytes, over the 1 MiB gate"
    print(f"wrote {OUT} {SIZE} {size} bytes")


if __name__ == "__main__":
    main()
