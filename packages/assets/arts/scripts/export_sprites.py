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
from export_sprite_manifest import write_manifest

OUT = Path(__file__).resolve().parent.parent / "sprites"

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
    "motorcycle": lambda c, x, y: gen.draw_motorcycle(c, x, y),
    "airplane": lambda c, x, y: gen.draw_airplane(c, x, y),
    "helicopter": lambda c, x, y: gen.draw_helicopter(c, x, y),
    "phonebox": lambda c, x, y: gen.draw_phonebox(c, x, y),
    "postbox": lambda c, x, y: gen.draw_postbox(c, x, y),
    "hydrant": lambda c, x, y: gen.draw_hydrant(c, x, y),
    "vendingmachine": lambda c, x, y: gen.draw_vendingmachine(c, x, y),
    "trafficlight": lambda c, x, y: gen.draw_trafficlight(c, x, y),
    "lantern": lambda c, x, y: gen.draw_lantern(c, x, y),
    "pine_tree": lambda c, x, y: gen.draw_pine(c, x, y),
    "snow_pine": lambda c, x, y: gen.draw_pine(c, x, y, snow=True),
    "dead_tree": lambda c, x, y: gen.draw_dead_tree(c, x, y),
    "flowers": lambda c, x, y: gen.draw_flowers(c, x, y),
    "grass": lambda c, x, y: gen.draw_grass(c, x, y),
    "bench": lambda c, x, y: gen.draw_bench(c, x, y),
    "bin": lambda c, x, y: gen.draw_bin(c, x, y),
    "signpost": lambda c, x, y: gen.draw_signpost(c, x, y),
    "flagpole": lambda c, x, y: gen.draw_flagpole(c, x, y),
    "fountain": lambda c, x, y: gen.draw_fountain(c, x, y),
}


def encode_png(pixels, width, height):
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
    return png


def write_png(pixels, width, height, path):
    Path(path).write_bytes(encode_png(pixels, width, height))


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


# props grouped by kind so the catalog stays navigable as it grows
PROP_CATEGORIES = {
    "vehicles": [
        "airplane",
        "bicycle",
        "boat",
        "bus",
        "car",
        "doubledecker",
        "helicopter",
        "jeepney",
        "motorcycle",
        "pickup",
        "scooter",
        "taxi",
        "tram",
        "tuktuk",
    ],
    "nature": [
        "bush",
        "cactus",
        "dead_tree",
        "flowers",
        "grass",
        "palm_tree",
        "pine_tree",
        "rock",
        "snow_pine",
        "tree",
    ],
    "street-furniture": [
        "bench",
        "bin",
        "flagpole",
        "fountain",
        "hydrant",
        "lantern",
        "phonebox",
        "postbox",
        "signpost",
        "streetlamp",
        "trafficlight",
        "vendingmachine",
    ],
}
all_props = sorted(n for names in PROP_CATEGORIES.values() for n in names)
assert all_props == sorted(PROPS), "PROP_CATEGORIES must partition PROPS exactly"


def prop_subfolder(name):
    for category, names in PROP_CATEGORIES.items():
        if name in names:
            return category
    raise KeyError(name)


def read_png(path):
    """Minimal decoder for the PNGs this pipeline writes: 8-bit RGBA, no
    interlacing, filter bytes per scanline. Enough to composite sheets
    without third-party imaging libraries."""
    data = Path(path).read_bytes()
    pos = 8
    width = height = 0
    idat = bytearray()
    while pos < len(data):
        length = struct.unpack(">I", data[pos : pos + 4])[0]
        tag = data[pos + 4 : pos + 8]
        payload = data[pos + 8 : pos + 8 + length]
        if tag == b"IHDR":
            width, height, depth, ctype, _comp, _filt, interlace = struct.unpack(
                ">IIBBBBB", payload
            )
            assert depth == 8 and ctype == 6 and interlace == 0
        elif tag == b"IDAT":
            idat += payload
        pos += 12 + length
    raw = zlib.decompress(bytes(idat))
    stride = width * 4
    pixels = bytearray(width * height * 4)
    prev = bytearray(stride)
    off = 0
    for y in range(height):
        ftype = raw[off]
        line = bytearray(raw[off + 1 : off + 1 + stride])
        off += 1 + stride
        if ftype == 1:  # sub
            for i in range(4, stride):
                line[i] = (line[i] + line[i - 4]) & 0xFF
        elif ftype == 2:  # up
            for i in range(stride):
                line[i] = (line[i] + prev[i]) & 0xFF
        elif ftype == 3:  # average
            for i in range(stride):
                a = line[i - 4] if i >= 4 else 0
                line[i] = (line[i] + (a + prev[i]) // 2) & 0xFF
        elif ftype == 4:  # paeth
            for i in range(stride):
                a = line[i - 4] if i >= 4 else 0
                b = prev[i]
                cc = prev[i - 4] if i >= 4 else 0
                pp = a + b - cc
                pa, pb, pc = abs(pp - a), abs(pp - b), abs(pp - cc)
                pred = a if pa <= pb and pa <= pc else (b if pb <= pc else cc)
                line[i] = (line[i] + pred) & 0xFF
        pixels[y * stride : (y + 1) * stride] = line
        prev = line
    return pixels, width, height


def compose_sheet(entries, path, scale=3, cols=9, pad=6, bg=(0, 0, 0, 0)):
    """Nearest-neighbor upscale + grid paste of sprite PNGs into one sheet."""
    loaded = []
    for png in entries:
        pixels, w, h = read_png(png)
        sw, sh = w * scale, h * scale
        big = bytearray(sw * sh * 4)
        for y in range(sh):
            for x in range(sw):
                si = ((y // scale) * w + (x // scale)) * 4
                di = (y * sw + x) * 4
                big[di : di + 4] = pixels[si : si + 4]
        loaded.append((png.stem, big, sw, sh))
    rows = (len(loaded) + cols - 1) // cols
    cw = max(s[2] for s in loaded) + pad
    chh = max(s[3] for s in loaded) + pad + 8
    width, height = cols * cw + pad, rows * chh + pad
    sheet = bytearray(width * height * 4)
    if bg[3]:
        for i in range(width * height):
            sheet[i * 4 : i * 4 + 4] = bytes(bg)
    for idx, (_name, big, sw, sh) in enumerate(loaded):
        ox = pad + (idx % cols) * cw + (cw - pad - sw) // 2
        oy = pad + (idx // cols) * chh + (chh - 8 - pad - sh) // 2
        for y in range(sh):
            for x in range(sw):
                si = (y * sw + x) * 4
                if big[si + 3] == 0:
                    continue
                di = ((oy + y) * width + (ox + x)) * 4
                sheet[di : di + 4] = big[si : si + 4]
    write_png(sheet, width, height, path)


def instantiated_archetypes():
    """Archetype names instantiated by at least one city in the landmark
    catalog. Byte-level dedupe against the landmark tree is meaningless
    since per-city material variation made every landmark sprite unique —
    but a structure whose archetype already represents real landmarks is
    still conceptually a duplicate, so the dedupe oracle is name-based."""
    import landmark_sprites as lm

    used = set()
    landmarks = gen.load_landmarks()
    for entry in gen.build_corpus():
        if entry["code"] not in lm.target_countries():
            continue
        city_id = entry["id"]
        bespoke_slugs = {
            slug for slug, _d, _x in gen.BESPOKE_LANDMARKS.get(city_id, [])
        }
        titles = list(lm.CURATED_TITLES.get(city_id, []))
        titles += [t for _r, t in landmarks.get(city_id, [])]
        for title in titles:
            if lm.slugify_title(title) in bespoke_slugs:
                continue
            feature = gen.classify_landmark(title)
            if feature in gen.FEATURES:
                used.add(feature)
    return used


def main():
    (OUT / "props" / "structures").mkdir(parents=True, exist_ok=True)
    for category in PROP_CATEGORIES:
        (OUT / "props" / category).mkdir(parents=True, exist_ok=True)

    existing = instantiated_archetypes()
    # wipe so archetypes that became instantiated since the last run do not
    # linger as stale duplicates
    for stale in (OUT / "props" / "structures").glob("*.png"):
        stale.unlink()
    count = 0
    skipped_dupes = 0
    for name in sorted(gen.FEATURES):
        if name in existing:
            skipped_dupes += 1
            continue
        result = render_one(gen.FEATURES[name], f"sprite:{name}")
        if result is None:
            print(f"  WARNING empty sprite: {name}")
            continue
        pixels, width, height = result
        write_png(pixels, width, height, OUT / "props" / "structures" / f"{name}.png")
        count += 1

    prop_count = 0
    for name, draw in sorted(PROPS.items()):

        def invoke(c, x, base, _rng, draw=draw):
            draw(c, x, base)

        result = render_one(invoke, f"sprite:{name}")
        if result is None:
            print(f"  WARNING empty prop: {name}")
            continue
        pixels, width, height = result
        write_png(
            pixels, width, height, OUT / "props" / prop_subfolder(name) / f"{name}.png"
        )
        prop_count += 1

    compose_sheet(
        sorted((OUT / "props" / "structures").glob("*.png")),
        OUT / "props" / "structures.png",
        cols=9,
    )
    for category in PROP_CATEGORIES:
        compose_sheet(
            sorted((OUT / "props" / category).glob("*.png")),
            OUT / "props" / f"{category}.png",
            cols=8,
        )
    print(
        f"sprites exported: {count} structures "
        f"({skipped_dupes} dupes skipped), {prop_count} props -> {OUT}"
    )
    write_manifest()


if __name__ == "__main__":
    main()
