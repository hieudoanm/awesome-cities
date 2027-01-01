"""Per-city landmark sprite export — replicates the per-city logic of
landmark_sprites.py for a single city WITHOUT wiping the tree, safe for
concurrent use. Usage: python3 export_city_landmarks.py <city-id> [...]
"""

import random
import sys

import generate_capitals as gen
from export_sprites import trim, write_png
from landmark_sprites import (
    CURATED_TITLES,
    LANDMARKS_ROOT,
    differentiate,
    slugify_title,
    vary_palette,
)


def export_city(city_id):
    plan = gen.build_corpus()
    entry = next((e for e in plan if e["id"] == city_id), None)
    if entry is None:
        print(f"unknown city: {city_id}")
        return 0
    landmarks = gen.load_landmarks()
    target_dir = LANDMARKS_ROOT / entry["path"].parent / city_id
    bespoke = {
        slug: draw for slug, draw, _x in gen.BESPOKE_LANDMARKS.get(city_id, [])
    }
    emitted = set()
    rows = [(rank, t) for rank, t in enumerate(CURATED_TITLES.get(city_id, []), 1)]
    rows += [(100 + rank, t) for rank, t in landmarks.get(city_id, [])]
    used_archetypes = []
    written = 0
    for _rank, title in rows:
        if written >= 5:
            break
        slug = slugify_title(title)
        if not slug or slug in emitted:
            continue
        draw_bespoke = bespoke.get(slug)
        feature = None
        if draw_bespoke is None:
            feature = gen.classify_landmark(title)
            if feature is None or feature not in gen.FEATURES:
                continue
            draw_feature = gen.FEATURES[feature]
        canvas = gen.Canvas()
        rng = random.Random(f"landmark:{city_id}:{slug}")
        if draw_bespoke is not None:
            draw_bespoke(canvas, gen.W // 2, gen.BASE_Y)
        else:
            draw_feature(canvas, gen.W // 2, gen.BASE_Y, rng)
        result = trim(canvas)
        if result is None:
            continue
        target_dir.mkdir(parents=True, exist_ok=True)
        pixels, width, height = result
        if feature is not None:
            seen = used_archetypes.count(feature)
            used_archetypes.append(feature)
            if seen:
                pixels = vary_palette(pixels, rng)
            pixels = differentiate(pixels, rng)
        write_png(pixels, width, height, target_dir / f"{slug}.png")
        emitted.add(slug)
        written += 1
    for slug, draw in bespoke.items():
        if slug in emitted or written >= 5:
            continue
        canvas = gen.Canvas()
        draw(canvas, gen.W // 2, gen.BASE_Y)
        result = trim(canvas)
        if result is None:
            continue
        target_dir.mkdir(parents=True, exist_ok=True)
        pixels, width, height = result
        write_png(pixels, width, height, target_dir / f"{slug}.png")
        written += 1
    print(f"{city_id}: {written} sprites")
    return written


if __name__ == "__main__":
    for cid in sys.argv[1:]:
        export_city(cid)
