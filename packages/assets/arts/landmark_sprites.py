#!/usr/bin/env python3
"""Export the bespoke per-city landmark sprites as standalone PNGs.

The drawing functions live in generate_capitals.py (BESPOKE_LANDMARKS), where
the scene composer uses them as the feature layer for cities that have them.
This exporter renders each one standalone into
sprites/landmarks/<continent>/<region>/<country>/<city>/<landmark>.png —
the same taxonomy slot as the city's skyline scene — reusing the corpus build
for the path mapping so the two trees can never drift apart.
"""

import generate_capitals as gen
from export_sprites import OUT, trim, write_png

LANDMARKS_ROOT = OUT / "landmarks"


def main():
    gen.validate_capitals()
    paths = {entry["id"]: entry["path"].parent for entry in gen.build_corpus()}

    written = 0
    for city_id, sprites in sorted(gen.BESPOKE_LANDMARKS.items()):
        target_dir = LANDMARKS_ROOT / paths[city_id] / city_id
        target_dir.mkdir(parents=True, exist_ok=True)
        for slug, draw, _x in sorted(sprites):
            canvas = gen.Canvas()
            draw(canvas, gen.W // 2, gen.BASE_Y)
            result = trim(canvas)
            if result is None:
                print(f"  WARNING empty landmark sprite: {city_id}/{slug}")
                continue
            pixels, width, height = result
            write_png(pixels, width, height, target_dir / f"{slug}.png")
            written += 1
    print(f"landmark sprites: {written} written -> {LANDMARKS_ROOT}")


if __name__ == "__main__":
    main()
