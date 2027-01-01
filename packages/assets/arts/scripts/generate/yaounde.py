"""Bespoke landmark portraits for Yaounde — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "yaounde"


def draw_our_lady_victories(c, x, base):
    """Cathedral of Our Lady of Victories, Yaounde: the great catholic
    cathedral — twin towers, gabled brick nave."""
    brick = rgb(168, 100, 66)
    dark = rgb(132, 76, 52)
    slate = rgb(96, 100, 108)
    for tx in (x - 9, x + 4):
        c.fill_rect(tx, base - 12, tx + 4, base, brick)
        c.line(tx, base - 12, tx, base, dark)
        c.fill_rect(tx + 1, base - 9, tx + 2, base - 6, INK)
        c.fill_poly([(tx - 1, base - 12), (tx + 1, base - 15), (tx + 5, base - 12)], slate)
    c.fill_rect(x - 5, base - 9, x + 4, base, brick)
    c.fill_poly([(x - 5, base - 9), (x, base - 13), (x + 4, base - 9)], slate)
    c.fill_circle(x, base - 6, 1, rgb(100, 130, 168))
    c.fill_rect(x - 1, base - 3, x + 1, base, rgb(64, 48, 34))


def draw_yaounde_mosque(c, x, base):
    """Yaounde Central Mosque: the green-domed central mosque — white
    prayer hall, twin pencil minarets."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    green = rgb(74, 130, 86)
    c.fill_rect(x - 8, base - 5, x + 8, base, white)
    c.line(x - 8, base - 5, x + 8, base - 5, dark)
    paint_dome(c, x, base - 5, 3, green)
    for wx in range(x - 6, x + 7, 3):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    for tx in (x - 10, x + 9):
        c.fill_rect(tx, base - 12, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
        c.fill_poly([(tx - 1, base - 12), (tx, base - 15), (tx + 2, base - 12)], green)


def draw_reunification_monument(c, x, base):
    """Monument of Reunification, Yaounde: the spiral cone — the great
    concrete helix winding up around itself, topped by the flame-like
    finial, symbol of the two cameroons made one."""
    concrete = rgb(214, 210, 204)
    dark = rgb(170, 166, 160)
    # the spiral cone — stacked offset rings winding upward
    rows = [
        (0, 5), (2, 4), (4, 4), (6, 3), (8, 2), (10, 2),
    ]
    for i, (dy, half) in enumerate(rows):
        y = base - 2 - dy
        # each ring shifts slightly — the spiral effect
        off = (i % 3) - 1
        c.fill_rect(x - half + off, y, x + half + off, y, concrete)
        c.line(x - half + off, y, x - half + off + 1, y, dark)
    # tapering crown
    c.fill_poly([(x - 1, base - 12), (x, base - 17), (x + 1, base - 12)], concrete)
    c.line(x, base - 17, x, base - 19, GOLD)
    # stepped base
    c.fill_rect(x - 6, base - 1, x + 6, base, concrete)
    c.fill_rect(x - 5, base - 2, x + 5, base - 1, concrete)


def draw_ahidjo_stadium(c, x, base):
    """Ahmadou Ahidjo Stadium: the national bowl — continuous ring,
    sweeping white cantilevered roof ring."""
    white = rgb(228, 230, 232)
    dark = rgb(182, 186, 192)
    width = 28
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(96, 102, 112))
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, white)
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, dark)
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, white)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)


def draw_hilton_yaounde(c, x, base):
    """Hilton Yaounde: the hilltop hotel tower — concrete slab, grid
    windows, dark crown band."""
    concrete = rgb(208, 204, 198)
    dark = rgb(164, 160, 154)
    glass = rgb(110, 146, 170)
    c.fill_rect(x - 5, base - 18, x + 5, base, concrete)
    c.line(x - 5, base - 18, x - 5, base, dark)
    c.line(x + 5, base - 18, x + 5, base, dark)
    for wy in range(base - 2, base - 17, -3):
        c.line(x - 5, wy, x + 5, wy, glass)
    # dark crown band
    c.fill_rect(x - 5, base - 20, x + 5, base - 18, rgb(88, 92, 100))


LANDMARKS = [
    ("cathedral-of-our-lady-of-victories-yaounde", draw_our_lady_victories, 20),
    ("yaounde-central-mosque", draw_yaounde_mosque, 56),
    ("monument-of-reunification", draw_reunification_monument, 94),
    ("ahmadou-ahidjo-stadium", draw_ahidjo_stadium, 130),
    ("hilton-yaounde-tower", draw_hilton_yaounde, 162),
]
