#!/usr/bin/env python3
"""Write sprites/manifest.json: a scan of the whole sprite tree.

Truth-by-construction — the manifest is built by walking the PNG files on
disk, never from exporter bookkeeping, so it cannot drift from what the
pipeline actually wrote. Runs at the end of both sprite exporters; also
runnable standalone.
"""

import json
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPRITES = ROOT / "sprites"


def png_size(path):
    """Width/height from the IHDR — no decoding needed."""
    with open(path, "rb") as fh:
        header = fh.read(24)
    _w, _h = struct.unpack(">II", header[16:24])
    return _w, _h


def entry(path):
    w, h = png_size(path)
    return {
        "file": str(path.relative_to(SPRITES)),
        "width": w,
        "height": h,
    }


def scan():
    manifest = {"props": {}, "landmarks": {}, "sheets": {}}

    for category in sorted((SPRITES / "props").iterdir()):
        if not category.is_dir():
            continue
        manifest["props"][category.name] = {
            png.stem: entry(png) for png in sorted(category.glob("*.png"))
        }

    # landmarks mirror the cities taxonomy: continent/region/country/city/*.png
    landmarks = {}
    for png in sorted((SPRITES / "landmarks").rglob("*.png")):
        rel = png.relative_to(SPRITES / "landmarks")
        # skip loose files like the landmarks.png contact sheet at the tree
        # root — only continent/region/country/city/file.png entries belong
        if len(rel.parts) < 5:
            continue
        continent, region, country, city = rel.parts[:4]
        slot = (
            landmarks.setdefault(continent, {})
            .setdefault(region, {})
            .setdefault(country, {})
            .setdefault(city, {})
        )
        slot[png.stem] = entry(png)
    manifest["landmarks"] = landmarks

    # city scenes mirror the same taxonomy: continent/region/country/city.png
    cities = {}
    cities_root = SPRITES / "cities"
    if cities_root.is_dir():
        for png in sorted(cities_root.rglob("*.png")):
            rel = png.relative_to(cities_root)
            if len(rel.parts) != 4:
                continue
            continent, region, country, city_png = rel.parts
            slot = (
                cities.setdefault(continent, {})
                .setdefault(region, {})
                .setdefault(country, {})
            )
            slot[city_png[:-4]] = entry(png)
    manifest["cities"] = cities

    for png in sorted(SPRITES.glob("*.png")):
        manifest["sheets"][png.stem] = entry(png)
    # category contact sheets live next to their sprite subfolders
    for png in sorted((SPRITES / "props").glob("*.png")):
        manifest["sheets"][f"props-{png.stem}"] = entry(png)
    landmarks_sheet = SPRITES / "landmarks" / "landmarks.png"
    if landmarks_sheet.exists():
        manifest["sheets"]["landmarks"] = entry(landmarks_sheet)

    counts = {
        "props": sum(len(v) for v in manifest["props"].values()),
        "landmarks": sum(
            len(city)
            for continent in landmarks.values()
            for region in continent.values()
            for country in region.values()
            for city in country.values()
        ),
        "cities": sum(
            len(country)
            for continent in cities.values()
            for region in continent.values()
            for country in region.values()
        ),
        "landmark-cities": sum(
            1
            for continent in landmarks.values()
            for region in continent.values()
            for country in region.values()
            for _city in country
        ),
    }
    manifest["counts"] = counts
    return manifest


def write_manifest():
    manifest = scan()
    out = SPRITES / "manifest.json"
    out.write_text(json.dumps(manifest, indent=2) + "\n")
    c = manifest["counts"]
    print(
        f"sprites manifest: {c['props']} props, "
        f"{c['landmarks']} landmarks across {c['landmark-cities']} cities, "
        f"{c['cities']} city scenes -> {out}"
    )


if __name__ == "__main__":
    write_manifest()
