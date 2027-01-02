"""Full-corpus contact sheet: every city skyline in one labelled grid,
grouped by continent with header bands — the visual index of all 512 scenes.
Regenerate with:

    python3 export_contact_sheet.py
"""

import csv
import unicodedata
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
REPO = ROOT.parents[2]
CITIES = ROOT / "sprites" / "cities"
CITIES_CSV = REPO / "packages" / "data" / "csv" / "cities.csv"
OUT = ROOT / "sprites" / "cities-contact-sheet.png"

CARD = (32, 34, 42, 255)  # #20222a — landing card colour
BAND = (24, 25, 32, 255)
INK = (235, 237, 245, 255)
DIM = (150, 154, 168, 255)

COLS = 6
PAD = 6
LABEL = 11
HEADER = 18


def main():
    names = {}
    with open(CITIES_CSV) as fh:
        for row in csv.DictReader(fh):
            names[row["id"]] = row["name"]

    entries = []
    for png in sorted(CITIES.glob("*/*/*/*.png")):
        rel = png.relative_to(CITIES).with_suffix("")
        continent, region, country, city = rel.parts
        entries.append((continent, country, city, png))
    entries.sort(key=lambda e: (e[0], e[1], e[2]))

    groups = []
    for entry in entries:
        if not groups or groups[-1][0] != entry[0]:
            groups.append((entry[0], []))
        groups[-1][1].append(entry)

    scene_w, scene_h = 180, 60
    cell_w = scene_w + PAD * 2
    cell_h = scene_h + LABEL + PAD * 2

    rows_total = 0
    for _, items in groups:
        rows_total += 1 + (len(items) + COLS - 1) // COLS  # header + grid rows

    width = cell_w * COLS
    height = rows_total * cell_h + len(groups) * (HEADER - cell_h) + HEADER
    # headers replace one grid row in height terms; simpler: compute directly
    height = sum(
        HEADER + ((len(items) + COLS - 1) // COLS) * cell_h for _, items in groups
    )
    out = Image.new("RGBA", (width, height), CARD)
    draw = ImageDraw.Draw(out)

    y = 0
    count = 0
    for continent, items in groups:
        draw.rectangle([0, y, width, y + HEADER], fill=BAND)
        draw.text(
            (PAD + 2, y + 5),
            f"{continent.replace('-', ' ')} — {len(items)} cities",
            fill=INK,
        )
        y += HEADER
        for idx, (_, country, city, png) in enumerate(items):
            cx = (idx % COLS) * cell_w
            cy = y + (idx // COLS) * cell_h
            im = Image.open(png).convert("RGBA")
            out.paste(im, (cx + PAD, cy + PAD), im)
            label = names.get(city, city.replace("-", " "))
            label = unicodedata.normalize("NFKD", label).encode("ascii", "ignore").decode()
            draw.text((cx + PAD + 1, cy + PAD + scene_h + 2), label[:24], fill=INK)
            count += 1
        y += ((len(items) + COLS - 1) // COLS) * cell_h

    out.convert("RGB").save(OUT, optimize=True)
    print(f"contact sheet: {count} cities, {out.width}x{out.height} -> {OUT}")


if __name__ == "__main__":
    main()
