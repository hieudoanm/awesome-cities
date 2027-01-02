#!/usr/bin/env python3
"""Render a .sprite text file to 1x and 8x PNGs. Usage: render.py in.sprite [outdir]"""
import sys
from pathlib import Path
from PIL import Image

def load(path):
    palette, rows = {".": (0, 0, 0, 0)}, []
    for n, line in enumerate(Path(path).read_text().splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        if "=" in line:
            key, value = (p.strip() for p in line.split("=", 1))
            h = value.lstrip("#")
            if len(key) != 1 or len(h) != 6:
                sys.exit(f"line {n}: expected 'c = #rrggbb'")
            palette[key] = tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
        else:
            rows.append(line)
    if not rows or len({len(r) for r in rows}) != 1:
        sys.exit(f"rows missing or uneven: widths {[len(r) for r in rows]}")
    unknown = set("".join(rows)) - set(palette)
    if unknown:
        sys.exit(f"characters not in palette: {sorted(unknown)}")
    return palette, rows

def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    src = Path(sys.argv[1])
    out = Path(sys.argv[2] if len(sys.argv) > 2 else ".")
    out.mkdir(parents=True, exist_ok=True)
    palette, rows = load(src)
    img = Image.new("RGBA", (len(rows[0]), len(rows)))
    img.putdata([palette[c] for r in rows for c in r])
    img.save(out / f"{src.stem}.png")
    img.resize((img.width * 8, img.height * 8), Image.NEAREST).save(out / f"{src.stem}_8x.png")
    print(f"{src.stem}: {img.width}x{img.height}")

if __name__ == "__main__":
    main()