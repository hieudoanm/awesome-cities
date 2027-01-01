#!/usr/bin/env python3
"""Export every sprite primitive — landmark archetypes and street props — as
individual transparent PNGs under sprites/. The scenes compose these pieces;
exporting them standalone makes the vocabulary reusable for documentation,
the landing page, and eyeballing one piece at a time during authoring.

Each sprite is rendered on the standard scene canvas (deterministic rng keyed
by sprite name), then trimmed to its non-transparent bounding box. Rerunnable;
output is deterministic and safe to commit.
"""

import random
import struct
import zlib
from pathlib import Path

import generate_capitals as gen

OUT = Path(__file__).resolve().parent / "sprites"

# name -> callable drawing onto canvas c at (x, base)
PROPS = {
    "tree": lambda c, x, y: gen.draw_tree(c, x, y),
    "palm_tree": lambda c, x, y: gen.draw_tree(c, x, y, palm=True),
    "bush": lambda c, x, y: gen.draw_bush(c, x, y),
    "cactus": lambda c, x, y: gen.draw_cactus(c, x, y),
    "rock": lambda c, x, y: gen.draw_rock(c, x, y),
    "streetlamp": lambda c, x, y: gen.draw_streetlamp(c, x, y),
    "car": lambda c, x, y: gen.draw_car(c, x, y),
    "boat": lambda c, x, y: gen.draw_boat(c, x, y),
    "bus": lambda c, x, y: gen.draw_bus(c, x, y),
    "doubledecker": lambda c, x, y: gen.draw_doubledecker(c, x, y),
    "taxi": lambda c, x, y: gen.draw_taxi(c, x, y),
    "tuktuk": lambda c, x, y: gen.draw_tuktuk(c, x, y),
    "scooter": lambda c, x, y: gen.draw_scooter(c, x, y),
    "bicycle": lambda c, x, y: gen.draw_bicycle(c, x, y),
    "jeepney": lambda c, x, y: gen.draw_jeepney(c, x, y),
    "tram": lambda c, x, y: gen.draw_tram(c, x, y),
    "pickup": lambda c, x, y: gen.draw_pickup(c, x, y),
    "phonebox": lambda c, x, y: gen.draw_phonebox(c, x, y),
    "postbox": lambda c, x, y: gen.draw_postbox(c, x, y),
    "hydrant": lambda c, x, y: gen.draw_hydrant(c, x, y),
    "vendingmachine": lambda c, x, y: gen.draw_vendingmachine(c, x, y),
    "trafficlight": lambda c, x, y: gen.draw_trafficlight(c, x, y),
    "lantern": lambda c, x, y: gen.draw_lantern(c, x, y),
}


def write_png(pixels, width, height, path):
    raw = b"".join(
        b"\x00" + pixels[y * width * 4 : (y + 1) * width * 4] for y in range(height)
    )

    def chunk(tag, payload):
        return (
            struct.pack(">I", len(payload))
            + tag
            + payload
            + struct.pack(">I", zlib.crc32(tag + payload) & 0xFFFFFFFF)
        )

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(raw, 9))
    png += chunk(b"IEND", b"")
    Path(path).write_bytes(png)


def trim(canvas):
    """Bounding box of non-transparent pixels on the scene canvas."""
    xs, ys = [], []
    for y in range(gen.H):
        for x in range(gen.W):
            if canvas.pixels[(y * gen.W + x) * 4 + 3] != 0:
                xs.append(x)
                ys.append(y)
    if not xs:
        return None
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    width, height = x1 - x0 + 1, y1 - y0 + 1
    out = bytearray(width * height * 4)
    for y in range(height):
        src = ((y0 + y) * gen.W + x0) * 4
        dst = y * width * 4
        out[dst : dst + width * 4] = canvas.pixels[src : src + width * 4]
    return out, width, height


def render_one(draw, rng_seed):
    canvas = gen.Canvas()
    rng = random.Random(rng_seed)
    draw(canvas, gen.W // 2, gen.BASE_Y, rng)
    return trim(canvas)


def main():
    (OUT / "features").mkdir(parents=True, exist_ok=True)
    (OUT / "props").mkdir(parents=True, exist_ok=True)

    count = 0
    for name in sorted(gen.FEATURES):
        result = render_one(gen.FEATURES[name], f"sprite:{name}")
        if result is None:
            print(f"  WARNING empty sprite: {name}")
            continue
        pixels, width, height = result
        write_png(pixels, width, height, OUT / "features" / f"{name}.png")
        count += 1

    prop_count = 0
    for name, draw in sorted(PROPS.items()):
        canvas = gen.Canvas()

        def invoke(c, x, base, _rng, draw=draw):
            draw(c, x, base)

        result = render_one(invoke, f"sprite:{name}")
        if result is None:
            print(f"  WARNING empty prop: {name}")
            continue
        pixels, width, height = result
        write_png(pixels, width, height, OUT / "props" / f"{name}.png")
        prop_count += 1

    print(f"sprites exported: {count} features, {prop_count} props -> {OUT}")


if __name__ == "__main__":
    main()
