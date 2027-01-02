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
    """Gitega Cathedral: Burundi's hilltop Catholic cathedral — broad red-brick
    nave under a very steep roof, with a plain white cross tower."""
    brick = rgb(162, 82, 52)
    roof = rgb(94, 70, 54)
    white = rgb(238, 236, 218)
    c.fill_rect(x - 10, base - 9, x + 10, base, brick)
    # disproportionately tall steep roof dominating the brick mass
    c.fill_poly([(x - 12, base - 9), (x, base - 21), (x + 12, base - 9)], roof)
    c.line(x, base - 21, x, base - 24, white)
    c.line(x - 2, base - 23, x + 2, base - 23, white)
    # small attached white bell porch
    c.fill_rect(x - 2, base - 13, x + 2, base, white)
    c.fill_circle(x, base - 6, 2, INK)
    c.fill_rect(x - 2, base - 6, x + 2, base, INK)
    for wx in (x - 7, x + 6):
        c.fill_rect(wx, base - 7, wx + 1, base - 3, INK)

def draw_ingoma_stadium(c, x, base):
    """Ingoma Stadium: Gitega's hill-country ground — a modest open oval with
    rust-red running track and green highland slopes rising close behind."""
    concrete = rgb(172, 166, 148)
    rust = rgb(166, 78, 44)
    green = rgb(58, 132, 72)
    hills = rgb(70, 116, 64)
    c.fill_poly([(x - 15, base - 5), (x - 8, base - 13), (x - 1, base - 7), (x + 7, base - 14), (x + 15, base - 5)], hills)
    c.fill_ellipse(x, base - 4, 13, 5, concrete)
    c.fill_ellipse(x, base - 4, 10, 4, rust)
    c.fill_ellipse(x, base - 4, 7, 2, green)
    c.fill_rect(x - 7, base - 4, x + 7, base - 2, green)
    c.fill_rect(x - 4, base - 10, x + 4, base - 7, concrete)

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
