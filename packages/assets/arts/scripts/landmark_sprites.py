#!/usr/bin/env python3
"""Export the bespoke per-city landmark sprites as standalone PNGs.

The drawing functions live in generate_capitals.py (BESPOKE_LANDMARKS), where
the scene composer uses them as the feature layer for cities that have them.
This exporter renders each one standalone into
sprites/landmarks/<continent>/<region>/<country>/<city>/<landmark>.png —
the same taxonomy slot as the city's skyline scene — reusing the corpus build
for the path mapping so the two trees can never drift apart.
"""

import random

import generate_capitals as gen
from export_sprite_manifest import write_manifest
from export_sprites import OUT, trim, write_png
from generate_capitals import CURATED_TITLES

LANDMARKS_ROOT = OUT / "landmarks"


# Curated landmark titles injected alongside the csv rows: culturally obvious
# landmarks the noisy geosearch data cannot be trusted to carry. Same
# classification+render path as csv rows — these just guarantee presence.


def vary_palette(pixels, rng):
    """Deterministically jitter channel mix so two landmarks sharing an
    archetype within one city still differ visually. Structural identity is
    preserved — only material tint shifts (a stone temple vs a brick one)."""
    fr = 0.82 + rng.random() * 0.36
    fg = 0.82 + rng.random() * 0.36
    fb = 0.82 + rng.random() * 0.36
    out = bytearray(pixels)
    for i in range(0, len(out), 4):
        if out[i + 3] == 0:
            continue
        out[i] = min(255, int(out[i] * fr))
        out[i + 1] = min(255, int(out[i + 1] * fg))
        out[i + 2] = min(255, int(out[i + 2] * fb))
    return out


def slugify_title(title):
    """'Statue of Liberty (New York)' -> 'statue-of-liberty'."""
    import re
    import unicodedata

    text = title.split("(")[0].strip().lower()
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


def target_countries():
    """country code set — the curated-landmark scope."""
    return {
        "AG",
        "BB",
        "BS",
        "BZ",
        "CA",
        "CR",
        "DM",
        "DO",
        "GD",
        "GT",
        "HN",
        "HT",
        "JM",
        "KN",
        "LC",
        "NI",
        "PA",
        "SV",
        "TT",
        "VC",
        "AR",
        "BO",
        "CL",
        "CO",
        "EC",
        "GY",
        "PE",
        "PY",
        "SR",
        "UY",
        "VE",
        "AE",
        "AU",
        "BR",
        "CD",
        "CU",
        "EG",
        "FR",
        "GB",
        "GH",
        "IN",
        "IT",
        "JP",
        "KE",
        "KZ",
        "MX",
        "PG",
        "PW",
        "RU",
        "US",
        "VN",
        "WS",
        "FJ",
        "FM",
        "KI",
        "MH",
        "NR",
        "NZ",
        "SB",
        "TO",
        "TV",
        "VU",
        "ZA",
        "AO",
        "BF",
        "BI",
        "BJ",
        "BW",
        "CF",
        "CG",
        "CI",
        "CM",
        "CV",
        "DJ",
        "DZ",
        "ER",
        "ET",
        "GA",
        "GM",
        "GN",
        "GQ",
        "GW",
        "KM",
        "LR",
        "LS",
        "LY",
        "MA",
        "MG",
        "ML",
        "MR",
        "MU",
        "MW",
        "MZ",
        "NA",
        "NE",
        "NG",
        "RW",
        "SC",
        "SD",
        "SL",
        "SN",
        "SO",
        "SS",
        "ST",
        "SZ",
        "TD",
        "TG",
        "TN",
        "TZ",
        "UG",
        "ZM",
        "ZW",
        "AF",
        "AM",
        "AZ",
        "BD",
        "BH",
        "BN",
        "BT",
        "CN",
        "CY",
        "GE",
        "ID",
        "IL",
        "IQ",
        "IR",
        "JO",
        "KG",
        "KH",
        "KP",
        "KR",
        "KW",
        "LA",
        "LB",
        "LK",
        "MM",
        "MN",
        "MV",
        "MY",
        "NP",
        "OM",
        "PH",
        "PK",
        "PS",
        "QA",
        "SA",
        "SG",
        "SY",
        "TH",
        "TJ",
        "TL",
        "TM",
        "TR",
        "UZ",
        "YE",
        "AD",
        "AL",
        "AT",
        "BA",
        "BE",
        "BG",
        "BY",
        "CH",
        "CZ",
        "DE",
        "DK",
        "EE",
        "ES",
        "FI",
        "GR",
        "HR",
        "HU",
        "IE",
        "IS",
        "LI",
        "LT",
        "LU",
        "LV",
        "MC",
        "MD",
        "ME",
        "MK",
        "MT",
        "NL",
        "NO",
        "PL",
        "PT",
        "RO",
        "RS",
        "SE",
        "SI",
        "SK",
        "SM",
        "UA",
        "VA",
    }


def main():
    gen.validate_capitals()
    plan = gen.build_corpus()
    paths = {entry["id"]: entry["path"].parent for entry in plan}
    landmarks = gen.load_landmarks()

    if LANDMARKS_ROOT.exists():
        import shutil

        shutil.rmtree(LANDMARKS_ROOT)

    written = 0
    skipped_unclassified = 0
    stats = {}

    for entry in plan:
        if entry["code"] not in target_countries():
            continue
        city_id = entry["id"]
        target_dir = LANDMARKS_ROOT / paths[city_id] / city_id
        bespoke = {
            slug: draw for slug, draw, _x in gen.BESPOKE_LANDMARKS.get(city_id, [])
        }
        emitted = set()

        # csv-driven: top-5 landmarks, archetype-classified, bespoke override
        # when a hand-authored portrait exists for the same slug
        used_archetypes = []
        rows = []
        for rank, title in enumerate(CURATED_TITLES.get(city_id, []), start=1):
            rows.append((rank, title))
        for rank, title in landmarks.get(city_id, []):
            rows.append((100 + rank, title))
        city_written = 0
        for _rank, title in rows:
            # exactly five sprites per city, hard cap: curated titles lead,
            # csv rows fill — nothing may push a city past five
            if city_written >= 5:
                break
            slug = slugify_title(title)
            if not slug or slug in emitted:
                continue
            draw_bespoke = bespoke.get(slug)
            feature = None
            if draw_bespoke is None:
                feature = gen.classify_landmark(title)
                if feature is None or feature not in gen.FEATURES:
                    skipped_unclassified += 1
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
            write_png(pixels, width, height, target_dir / f"{slug}.png")
            emitted.add(slug)
            written += 1
            city_written += 1

        # curated bespoke sprites export when csv coverage misses them —
        # still under the hard five-sprite cap
        for slug, draw in bespoke.items():
            if slug in emitted or city_written >= 5:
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
            city_written += 1
        stats[city_id] = city_written

    empty = [c for c, n in stats.items() if n == 0]
    print(f"landmark sprites: {written} written across {len(stats)} cities")
    print(f"unclassified titles skipped: {skipped_unclassified}")
    write_manifest()
    if empty:
        print(f"cities with zero sprites: {len(empty)} -> {empty[:8]}")


if __name__ == "__main__":
    main()
