"""Bespoke landmark portraits for Mbuji-Mayi — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "mbuji-mayi"


def draw_mbuji_cathedral(c, x, base):
    """Mbuji-Mayi Cathedral: the diamond-city cathedral — red-brick
    gabled nave, small bell tower."""
    brick = rgb(162, 94, 66)
    dark = rgb(126, 72, 50)
    slate = rgb(96, 100, 108)
    c.fill_rect(x - 8, base - 8, x + 6, base, brick)
    c.fill_poly([(x - 8, base - 8), (x - 1, base - 13), (x + 6, base - 8)], slate)
    for wx in range(x - 6, x + 5, 3):
        c.line(wx, base - 2, wx, base - 5, INK)
    tx = x + 9
    c.fill_rect(tx - 1, base - 11, tx + 1, base, brick)
    c.fill_rect(tx - 1, base - 9, tx + 1, base - 7, INK)
    c.fill_poly([(tx - 2, base - 11), (tx, base - 14), (tx + 2, base - 11)], slate)
    c.line(tx, base - 14, tx, base - 16, GOLD)


def draw_mbuji_mosque(c, x, base):
    """Mbuji-Mayi Central Mosque: the green-domed central mosque —
    white prayer hall, pencil minaret."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    green = rgb(74, 130, 86)
    c.fill_rect(x - 7, base - 5, x + 7, base, white)
    c.line(x - 7, base - 5, x + 7, base - 5, dark)
    paint_dome(c, x, base - 5, 3, green)
    for wx in range(x - 5, x + 6, 3):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    tx = x + 9
    c.fill_rect(tx, base - 11, tx + 1, base, white)
    c.fill_rect(tx - 1, base - 8, tx + 2, base - 7, dark)
    c.fill_poly([(tx - 1, base - 11), (tx, base - 14), (tx + 2, base - 11)], green)


def draw_mbuji_stadium(c, x, base):
    """Mbuji-Mayi Stadium: the kasai bowl — continuous ring, simple
    cantilevered main-stand roof."""
    concrete = rgb(198, 196, 190)
    dark = rgb(158, 156, 150)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 4, base - 7, x0 + width - 4, base - 5, rgb(94, 100, 110))
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.fill_rect(x - 6, base - 9, x + 6, base - 8, concrete)
    c.line(x - 6, base - 9, x + 6, base - 9, dark)


def draw_tshibwe_bridge(c, x, base):
    """Tshibwe Bridge Monument: the diamond-country crossing — beam
    deck on piers, small commemorative stele at the head."""
    concrete = rgb(206, 204, 198)
    dark = rgb(162, 160, 154)
    water = rgb(96, 132, 164)
    white = rgb(234, 232, 226)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0, base - 1, x0 + width, base, water)
    c.fill_rect(x0, base - 5, x0 + width, base - 3, concrete)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    for px in range(x0 + 3, x0 + width - 2, 6):
        c.fill_rect(px, base - 3, px + 1, base - 1, concrete)
    # the commemorative stele at the bridge head
    c.fill_poly([(x0 + 1, base - 5), (x0 + 2, base - 11), (x0 + 3, base - 5)], white)
    c.line(x0 + 2, base - 11, x0 + 2, base - 13, GOLD)


def draw_kasai_museum(c, x, base):
    """Kasai Oriental Museum: the provincial collection — long low hall,
    hipped roof, deep veranda."""
    cream = rgb(228, 218, 198)
    dark = rgb(184, 174, 154)
    iron = rgb(148, 128, 100)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, cream)
    for px in range(x0 + 1, x0 + width, 3):
        c.line(px, base - 4, px, base, dark)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, rgb(100, 128, 148))
    c.fill_poly([(x0 - 1, base - 6), (x0 + 3, base - 9), (x0 + width - 3, base - 9), (x0 + width + 1, base - 6)], iron)


LANDMARKS = [
    ("mbuji-mayi-cathedral", draw_mbuji_cathedral, 20),
    ("mbuji-mayi-central-mosque", draw_mbuji_mosque, 56),
    ("mbuji-mayi-stadium", draw_mbuji_stadium, 94),
    ("tshibwe-bridge-monument", draw_tshibwe_bridge, 130),
    ("kasai-oriental-museum", draw_kasai_museum, 162),
]
