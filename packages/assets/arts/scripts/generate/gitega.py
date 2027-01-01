"""Bespoke landmark portraits for Gitega — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "gitega"


def draw_gitega_museum(c, x, base):
    """Gitega National Museum: the national collection — long low
    colonial hall, hipped roof, deep entry porch."""
    cream = rgb(228, 218, 198)
    dark = rgb(184, 174, 154)
    iron = rgb(148, 128, 100)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 6, x0 + width, base, cream)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, rgb(100, 128, 148))
    c.fill_poly([(x0 - 1, base - 6), (x0 + 3, base - 9), (x0 + width - 3, base - 9), (x0 + width + 1, base - 6)], iron)
    # entry porch gable
    c.fill_rect(x - 1, base - 4, x + 1, base, rgb(90, 72, 54))
    c.fill_poly([(x - 2, base - 6), (x, base - 8), (x + 2, base - 6)], iron)


def draw_gitega_cathedral(c, x, base):
    """Gitega Cathedral — Christ the King: the catholic cathedral of the
    new capital — twin small towers, gabled nave."""
    brick = rgb(166, 98, 66)
    dark = rgb(128, 74, 50)
    slate = rgb(96, 100, 108)
    for tx in (x - 8, x + 4):
        c.fill_rect(tx, base - 10, tx + 3, base, brick)
        c.line(tx, base - 10, tx, base, dark)
        c.fill_rect(tx + 1, base - 7, tx + 2, base - 5, INK)
        c.fill_poly([(tx - 1, base - 10), (tx + 1, base - 13), (tx + 4, base - 10)], slate)
    c.fill_rect(x - 5, base - 8, x + 4, base, brick)
    c.fill_poly([(x - 5, base - 8), (x, base - 11), (x + 4, base - 8)], slate)
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(64, 48, 34))


def draw_ingoma_stadium(c, x, base):
    """Ingoma Stadium: the 'drum' stadium — continuous ring, white
    cantilevered roof ring."""
    white = rgb(228, 230, 232)
    dark = rgb(182, 186, 192)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(96, 102, 112))
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, white)
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, dark)
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, white)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)


def draw_gitega_palace(c, x, base):
    """Royal Palace of Gitega: the mwami's traditional seat — the great
    thatched dome palace, woven reed walls, royal enclosure."""
    thatch = rgb(152, 120, 80)
    dark = rgb(118, 90, 58)
    reed = rgb(176, 148, 106)
    # woven reed base walls
    c.fill_rect(x - 8, base - 3, x + 8, base, reed)
    for px in range(x - 7, x + 8, 2):
        c.line(px, base - 3, px, base, dark)
    # the great thatched dome — the royal beehive silhouette
    for row in range(8):
        half = 8 - int(round(abs(row - 4) * 2.1))
        if half < 1:
            half = 1
        y = base - 3 - row
        c.fill_rect(x - half, y, x + half, y, thatch)
        if row % 2 == 1:
            c.line(x - half + 1, y, x + half - 1, y, dark)
    c.line(x, base - 11, x, base - 13, dark)


def draw_gitega_mosque(c, x, base):
    """Gitega Central Mosque: the modest central mosque — white prayer
    hall, small dome, pencil minaret."""
    white = rgb(238, 236, 230)
    dark = rgb(192, 190, 184)
    green = rgb(74, 130, 86)
    c.fill_rect(x - 7, base - 5, x + 7, base, white)
    c.line(x - 7, base - 5, x + 7, base - 5, dark)
    paint_dome(c, x, base - 5, 3, green)
    for wx in range(x - 5, x + 6, 3):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    # pencil minaret
    tx = x + 9
    c.fill_rect(tx, base - 11, tx + 1, base, white)
    c.fill_rect(tx - 1, base - 8, tx + 2, base - 7, dark)
    c.fill_poly([(tx - 1, base - 11), (tx, base - 14), (tx + 2, base - 11)], green)


LANDMARKS = [
    ("gitega-national-museum", draw_gitega_museum, 20),
    ("gitega-cathedral", draw_gitega_cathedral, 56),
    ("ingoma-stadium", draw_ingoma_stadium, 94),
    ("royal-palace-of-gitega", draw_gitega_palace, 130),
    ("gitega-central-mosque", draw_gitega_mosque, 162),
]
