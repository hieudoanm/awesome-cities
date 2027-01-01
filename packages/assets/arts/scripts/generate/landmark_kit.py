"""Shared drawing vocabulary for modular bespoke landmark portraits.

The canvas primitive itself lives in generate_capitals.py; these are only the
small color and monument helpers new city files need, kept dependency-free so
city modules never import the monolithic generator.
"""


def rgb(r, g, b, a=255):
    return (r, g, b, a)


INK = rgb(31, 42, 55)
WHITE = rgb(250, 252, 255)
GOLD = rgb(228, 175, 55)
GLASS = rgb(75, 153, 190)
GLASS_LIGHT = rgb(151, 215, 232)
GLASS_DARK = rgb(39, 94, 132)
STONE = rgb(190, 151, 101)
STONE_DARK = rgb(119, 88, 59)
SAND = rgb(220, 183, 105)
SAND_DARK = rgb(177, 132, 73)
CONCRETE = rgb(170, 178, 178)
CONCRETE_DARK = rgb(105, 116, 120)


def shade(color, factor):
    """Scale an rgb tuple by factor, clamped to byte range."""
    return (
        min(255, int(color[0] * factor)),
        min(255, int(color[1] * factor)),
        min(255, int(color[2] * factor)),
        color[3],
    )


def paint_dome(c, cx, basey, r, color, dark=None):
    """Solid hemisphere of radius r sitting on row basey."""
    for dy in range(1, r + 1):
        span = int((r * r - dy * dy) ** 0.5)
        y = basey - dy
        c.line(cx - span, y, cx + span, y, color)
        if dark is not None and span > 1:
            c.line(cx + span - 1, y, cx + span, y, dark)


def paint_onion(c, cx, basey, r, color):
    """Onion dome: bulging belly closing to a point with a finial."""
    rows = [1, r, r + 1, r, max(1, r - 1), max(1, r - 2), 1]
    for i, span in enumerate(rows):
        y = basey - r - 1 + i
        c.line(cx - span, y, cx + span, y, color)
    c.line(cx, basey - r - 1, cx, basey - r - 3, color)
    c.set(cx, basey - r - 4, GOLD)


def paint_minaret(c, x, base, height, color, dark=None):
    """Pencil minaret: shaft, two balcony rings, and a pointed cap."""
    top = base - height
    c.fill_rect(x - 1, top + 4, x + 1, base, color)
    if dark is not None:
        c.line(x + 1, top + 4, x + 1, base, dark)
    for by in (top + height // 3, top + 2 * height // 3):
        c.line(x - 2, by, x + 2, by, color)
    c.fill_poly([(x - 1, top + 4), (x, top), (x + 1, top + 4)], color)
    c.line(x, top - 1, x, top + 1, color)
