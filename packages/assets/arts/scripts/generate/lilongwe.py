"""Bespoke landmark portraits for Lilongwe — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "lilongwe"


def draw_lilongwe_cathedral(c, x, base):
    """Lilongwe Cathedral: the catholic cathedral — modern gabled nave,
    detached bell tower."""
    cream = rgb(228, 220, 204)
    dark = rgb(182, 174, 158)
    slate = rgb(98, 102, 110)
    c.fill_rect(x - 8, base - 8, x + 6, base, cream)
    c.fill_poly([(x - 8, base - 8), (x - 1, base - 13), (x + 6, base - 8)], slate)
    for wx in range(x - 6, x + 5, 3):
        c.line(wx, base - 2, wx, base - 5, INK)
    # detached bell tower
    tx = x + 9
    c.fill_rect(tx - 1, base - 12, tx + 1, base, cream)
    c.fill_rect(tx - 1, base - 10, tx + 1, base - 8, INK)
    c.fill_poly([(tx - 2, base - 12), (tx, base - 15), (tx + 2, base - 12)], slate)
    c.line(tx, base - 15, tx, base - 17, GOLD)


def draw_lilongwe_mosque(c, x, base):
    """Lilongwe Central Mosque: the green-domed central mosque — white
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


def draw_bingu_stadium(c, x, base):
    """Bingu National Stadium: the great new chinese-built bowl —
    continuous ring, sweeping white cantilevered roof ring."""
    white = rgb(228, 230, 232)
    dark = rgb(182, 186, 192)
    width = 28
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(96, 102, 112))
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, white)
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, dark)
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, white)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)


def draw_malawi_parliament(c, x, base):
    """Parliament of Malawi: the capital hill complex — monumental
    columned portico, administrative slab wings, flag."""
    white = rgb(234, 232, 226)
    dark = rgb(188, 186, 180)
    width = 20
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, white)
    # columned portico
    for px in range(x0 + 2, x0 + width - 1, 3):
        c.line(px, base - 6, px, base, dark)
    c.fill_rect(x0 + 1, base - 7, x0 + width - 1, base - 6, white)
    c.line(x0 + 1, base - 7, x0 + width - 1, base - 7, dark)
    c.fill_rect(x0 - 1, base - 9, x0 + width + 1, base - 8, white)
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    # flag
    c.line(x, base - 9, x, base - 13, rgb(110, 110, 110))
    c.fill_rect(x, base - 13, x + 2, base - 12, rgb(200, 60, 50))


def draw_kamuzu_mausoleum(c, x, base):
    """Kamuzu Mausoleum: the founder's marble tomb — the white domed
    memorial hall, four corner pillars, ceremonial approach."""
    white = rgb(238, 238, 234)
    dark = rgb(192, 192, 188)
    # marble memorial hall
    c.fill_rect(x - 7, base - 5, x + 7, base, white)
    c.line(x - 7, base - 5, x + 7, base - 5, dark)
    # corner pillars
    for px in (x - 7, x + 7):
        c.fill_rect(px - 1, base - 6, px + 1, base, white)
        c.line(px - 1, base - 6, px - 1, base, dark)
    # the white dome
    c.fill_ellipse(x, base - 6, 4, 3, white)
    c.line(x - 3, base - 8, x + 3, base - 8, dark)
    c.line(x, base - 9, x, base - 11, GOLD)


LANDMARKS = [
    ("lilongwe-cathedral", draw_lilongwe_cathedral, 20),
    ("lilongwe-central-mosque", draw_lilongwe_mosque, 56),
    ("bingu-national-stadium", draw_bingu_stadium, 94),
    ("parliament-of-malawi", draw_malawi_parliament, 130),
    ("kamuzu-mausoleum", draw_kamuzu_mausoleum, 162),
]
