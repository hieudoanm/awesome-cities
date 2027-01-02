#!/usr/bin/env python3
"""Check a 1x sprite PNG. Usage: check.py sprite.png [max_colours]"""
import sys
from PIL import Image

def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    img = Image.open(sys.argv[1]).convert("RGBA")
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 16
    w, h = img.size
    px = img.load()
    pts = [(x, y) for y in range(h) for x in range(w)]
    colours = {px[p] for p in pts if px[p][3]}
    soft = [p for p in pts if 0 < px[p][3] < 255]
    lone = []
    for x, y in pts:
        if not px[x, y][3]:
            continue
        near = [(x + dx, y + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if dx or dy]
        if not any(0 <= a < w and 0 <= b < h and px[a, b] == px[x, y] for a, b in near):
            lone.append((x, y))
    print(f"size {w}x{h}, {len(colours)} colours")
    if soft:
        print("FAIL semi-transparent pixels:", soft[:10])
    if len(colours) > limit:
        print(f"FAIL more than {limit} colours")
    if lone:
        print("WARN lone pixels (fine if deliberate, e.g. a glint):", lone[:10])
    sys.exit(1 if soft or len(colours) > limit else 0)

if __name__ == "__main__":
    main()