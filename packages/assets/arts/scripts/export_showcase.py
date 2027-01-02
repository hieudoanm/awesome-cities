"""Showcase composite for the README: a labelled grid of representative city
skylines composited onto the deep-navy card colour the landing gallery uses,
so the transparent silhouettes read on any background. Regenerate with:

    python3 export_showcase.py
"""

from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
CITIES = ROOT / "sprites" / "cities"
OUT = ROOT / "sprites" / "showcase.png"

SCALE = 2
CARD = (32, 34, 42, 255)  # #20222a — the landing gallery card colour
INK = (235, 237, 245, 255)

SHOWCASE = [
    ("london", "europe/northern-europe/united-kingdom/london"),
    ("new york", "north-america/northern-america/united-states/new-york-city"),
    ("chicago", "north-america/northern-america/united-states/chicago"),
    ("paris", "europe/western-europe/france/paris"),
    ("tokyo", "asia/east-asia/japan/tokyo"),
    ("cairo", "africa/northern-africa/egypt/cairo"),
    ("sydney", "oceania/australia-and-new-zealand/australia/sydney"),
    ("rio de janeiro", "south-america/south-america/brazil/rio-de-janeiro"),
    ("new delhi", "asia/southern-asia/india/new-delhi"),
    ("toronto", "north-america/northern-america/canada/toronto"),
    ("ho chi minh city", "asia/southeast-asia/vietnam/ho-chi-minh-city"),
    ("hanoi", "asia/southeast-asia/vietnam/hanoi"),
    ("hue", "asia/southeast-asia/vietnam/hue"),
    ("can tho", "asia/southeast-asia/vietnam/can-tho"),
    ("hai phong", "asia/southeast-asia/vietnam/hai-phong"),
]

COLS = 3
PAD = 8
LABEL = 12


def main():
    cells = []
    missing = []
    for name, rel in SHOWCASE:
        path = CITIES / f"{rel}.png"
        if not path.exists():
            missing.append(rel)
            continue
        cells.append((name, Image.open(path).convert("RGBA")))
    if missing:
        raise SystemExit(f"missing scenes: {missing}")

    scene_w = max(im.width for _, im in cells)
    scene_h = max(im.height for _, im in cells)
    cell_w = scene_w * SCALE + PAD * 2
    cell_h = scene_h * SCALE + LABEL + PAD * 2
    rows = (len(cells) + COLS - 1) // COLS
    out = Image.new("RGBA", (cell_w * COLS, cell_h * rows), CARD)
    draw = ImageDraw.Draw(out)
    for idx, (name, im) in enumerate(cells):
        cx = (idx % COLS) * cell_w
        cy = (idx // COLS) * cell_h
        big = im.resize((im.width * SCALE, im.height * SCALE), Image.NEAREST)
        out.paste(big, (cx + PAD, cy + PAD), big)
        draw.text((cx + PAD + 2, cy + PAD + scene_h * SCALE + 3), name, fill=INK)
    out.convert("RGB").save(OUT)
    print(f"showcase: {len(cells)} cities, {out.width}x{out.height} -> {OUT}")


if __name__ == "__main__":
    main()
