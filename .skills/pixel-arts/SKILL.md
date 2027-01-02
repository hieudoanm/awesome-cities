---
name: pixel-arts
description:
  Create, edit, clean up and review pixel art sprites, icons, tiles and short
  animations. Use whenever the user mentions pixel art, sprites, tilesets, 8-bit
  or 16-bit style, retro game graphics, or wants an image turned into pixels,
  even if they don't name this skill.
---

# Pixel art

## 1. Agree the brief

Infer what you can. Ask only if the answer would change the result.

| Item                             | Default                |
| -------------------------------- | ---------------------- |
| Type (sprite, icon, tile, scene) | sprite                 |
| Canvas                           | 32x32                  |
| Palette                          | up to 16 colours       |
| View                             | front                  |
| Background                       | transparent            |
| Output                           | 1x PNG plus 8x preview |

Typical sizes: icons 16x16, characters 32x32 or 48x48, tiles 16x16, portraits
64x64 or larger. Smaller canvases need simpler shapes.

## 2. Workflow

1. **Silhouette.** Fill the shape in one flat colour. It should be recognisable
   before any detail.
2. **Base colours.** One flat colour per material.
3. **Shading.** Add shadows, then highlights.
4. **Outline.** Choose full dark, coloured, or none, and stay consistent.
5. **Details.** Eyes, seams, reflections. Remove anything unreadable at 1x.
6. **Check** against section 7 and fix before delivering.

## 3. Palette

- Give each material 3 or 4 steps: shadow, base, light, highlight.
- Shift hue along the ramp: shadows cooler, highlights warmer.
- Share dark colours between materials.
- If the user names a palette (e.g. PICO-8, Game Boy), use only its colours.

## 4. Lines and shading

- Curves should step evenly (3, 2, 1, 1, 2, 3), not randomly.
- Remove doubled corner pixels from 1px lines.
- Use one light direction, top-left by default.
- Avoid pillow shading (rings of shade following the outline).
- Anti-alias by hand, only inside the sprite or against a known background.
- Dither sparingly, on large areas only.

## 5. Animation and tiles

- Idle: 2 to 4 frames. Walk: 4 to 8 frames. Keep palette and canvas identical.
- Keep the feet anchored unless the character is moving vertically.
- Tiles must repeat without seams. Preview them in a 3x3 grid.

## 6. How to produce the image

Write the sprite as text rows, one character per pixel, then render it with
Python and Pillow. This keeps it exact and easy to edit.

```python
from PIL import Image

PALETTE = {".": (0, 0, 0, 0), "k": (34, 32, 52, 255),
           "r": (172, 50, 50, 255), "l": (217, 87, 99, 255)}

ROWS = [
    ".kk..kk.",
    "kllkkrrk",
    "klrrrrrk",
    "krrrrrrk",
    ".krrrrk.",
    "..krrk..",
    "...kk...",
]

assert len({len(r) for r in ROWS}) == 1, "rows differ in width"
img = Image.new("RGBA", (len(ROWS[0]), len(ROWS)))
for y, row in enumerate(ROWS):
    for x, ch in enumerate(row):
        img.putpixel((x, y), PALETTE[ch])

img.save("sprite.png")
img.resize((img.width * 8, img.height * 8), Image.NEAREST).save("sprite_8x.png")
```

Never use image generators or smooth resizing for final pixels. To convert a
photo: crop to the subject, downscale, reduce the palette, then clean up by
hand.

## 7. Quality check

Open the preview and look at it.

- Is the subject recognisable at 1x?
- Any stray single pixels?
- Any jagged or doubled lines?
- Is the light direction consistent?
- Is every colour from the palette, with no semi-transparent edges?

## 8. Delivery

Give the 1x PNG, the 8x preview and the source rows. State the canvas size and
palette in one line, plus any assumption made.
