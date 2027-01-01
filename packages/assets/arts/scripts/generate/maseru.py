"""Bespoke landmark portraits for Maseru — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "maseru"


def draw_maseru_cathedral(c, x, base):
    """Cathedral of Our Lady of Victories, Maseru: the catholic
    cathedral — stone gabled nave, small tower."""
    stone = rgb(210, 198, 176)
    dark = rgb(166, 154, 134)
    slate = rgb(96, 100, 108)
    c.fill_rect(x - 8, base - 8, x + 6, base, stone)
    c.fill_poly([(x - 8, base - 8), (x - 1, base - 12), (x + 6, base - 8)], slate)
    for wx in range(x - 6, x + 5, 3):
        c.line(wx, base - 2, wx, base - 5, INK)
    tx = x + 9
    c.fill_rect(tx - 1, base - 11, tx + 1, base, stone)
    c.fill_rect(tx - 1, base - 9, tx + 1, base - 7, INK)
    c.fill_poly([(tx - 2, base - 11), (tx, base - 14), (tx + 2, base - 11)], slate)


def draw_maseru_mosque(c, x, base):
    """Maseru Central Mosque: the green-domed central mosque — white
    prayer hall, pencil minaret."""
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


def draw_basotho_hat(c, x, base):
    """Basotho Hat Tower: the craft-market landmark — a building shaped
    like the mokorotlo, the conical woven basotho hat that is the
    national symbol."""
    straw = rgb(200, 168, 110)
    dark = rgb(160, 130, 80)
    black = rgb(60, 54, 50)
    # the great conical hat — wide brim tapering to the woven peak
    c.fill_poly([(x - 8, base - 3), (x, base - 13), (x + 8, base - 3)], straw)
    # the brim edge — flaring slightly outward
    c.fill_rect(x - 9, base - 3, x + 9, base - 2, straw)
    c.line(x - 9, base - 3, x + 9, base - 3, dark)
    # woven banding — the concentric spiral of the hat
    for y in range(base - 4, base - 12, -2):
        half = 7 - (base - y - 3) * 1 // 1
        span = 7 - (base - 4 - y)
        c.line(x - max(1, span), y, x + max(1, span), y, dark)
    # the distinctive looped topknot of the mokorotlo
    c.line(x, base - 13, x, base - 15, dark)
    # base walls beneath the hat
    c.fill_rect(x - 6, base - 2, x + 6, base, black)


def draw_setsoto(c, x, base):
    """Setsoto Stadium: the national bowl — continuous ring, simple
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


def draw_lesotho_parliament(c, x, base):
    """Parliament of Lesotho: the national assembly — white mass,
    columned entry, flag."""
    white = rgb(234, 232, 226)
    dark = rgb(188, 186, 180)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, white)
    for px in range(x0 + 2, x0 + width - 1, 3):
        c.line(px, base - 5, px, base, dark)
    c.fill_rect(x0 + 1, base - 6, x0 + width - 1, base - 5, white)
    c.fill_rect(x0 - 1, base - 8, x0 + width + 1, base - 7, white)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.line(x, base - 8, x, base - 12, rgb(110, 110, 110))
    c.fill_rect(x, base - 12, x + 2, base - 11, rgb(70, 110, 180))


LANDMARKS = [
    ("cathedral-of-our-lady-of-victories-maseru", draw_maseru_cathedral, 20),
    ("maseru-central-mosque", draw_maseru_mosque, 56),
    ("basotho-hat-tower", draw_basotho_hat, 94),
    ("setsoto-stadium", draw_setsoto, 130),
    ("parliament-of-lesotho", draw_lesotho_parliament, 162),
]
