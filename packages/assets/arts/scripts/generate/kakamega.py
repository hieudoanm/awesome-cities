"""Bespoke landmark portraits for Kakamega — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "kakamega"


def draw_kakamega_cathedral(c, x, base):
    """Kakamega Cathedral: the diocesan church — red-brick gabled nave,
    small bell gable at the west front."""
    brick = rgb(162, 94, 66)
    dark = rgb(126, 72, 50)
    slate = rgb(96, 100, 108)
    c.fill_rect(x - 8, base - 8, x + 8, base, brick)
    c.fill_poly([(x - 8, base - 8), (x, base - 13), (x + 8, base - 8)], slate)
    for wx in range(x - 6, x + 7, 3):
        c.line(wx, base - 2, wx, base - 5, INK)
    c.fill_rect(x - 1, base - 15, x + 1, base - 13, brick)
    c.fill_rect(x - 1, base - 14, x + 1, base - 13, INK)
    c.line(x, base - 15, x, base - 17, GOLD)


def draw_kakamega_mosque(c, x, base):
    """Kakamega Central Mosque: the green-domed central mosque — white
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


def draw_bukhungu(c, x, base):
    """Bukhungu Stadium: the western kenya bowl — continuous ring,
    simple cantilevered main-stand roof."""
    concrete = rgb(198, 196, 190)
    dark = rgb(158, 156, 150)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 4, base - 7, x0 + width - 4, base - 5, rgb(94, 100, 110))
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    c.fill_rect(x - 6, base - 9, x + 6, base - 8, concrete)
    c.line(x - 6, base - 9, x + 6, base - 9, dark)


def draw_crying_stone(c, x, base):
    """Crying Stone of Kakamega — Ilesi: the legendary weeping rock —
    a tall pillar stone crowned by a balanced boulder, water streaking
    down its face."""
    granite = rgb(148, 142, 134)
    dark = rgb(116, 110, 102)
    water = rgb(120, 156, 188)
    # the tall pillar stone
    c.fill_poly([(x - 2, base), (x - 1, base - 10), (x + 1, base - 10), (x + 2, base)], granite)
    c.line(x - 2, base, x - 1, base - 10, dark)
    c.line(x + 2, base, x + 1, base - 10, dark)
    # the balanced boulder crown
    c.fill_ellipse(x, base - 11, 3, 2, granite)
    c.line(x - 2, base - 11, x + 2, base - 11, dark)
    # the weeping — water streaks down the face
    c.line(x, base - 9, x, base - 3, water)
    c.line(x - 1, base - 8, x - 1, base - 5, water)


def draw_forest_gate(c, x, base):
    """Kakamega Forest Gate: the rainforest reserve entry — timber gate
    arch, dense jungle canopy massing behind."""
    timber = rgb(126, 94, 62)
    dark = rgb(96, 70, 46)
    jungle = rgb(58, 102, 62)
    leaf = rgb(74, 122, 78)
    # dense canopy masses behind — the last rainforest
    for cx in (x - 7, x + 5):
        c.fill_ellipse(cx, base - 9, 4, 3, jungle)
        c.fill_ellipse(cx + 1, base - 11, 3, 2, leaf)
    c.fill_ellipse(x - 1, base - 12, 4, 3, leaf)
    # canopy trunks
    for tx in (x - 7, x + 5):
        c.fill_rect(tx, base - 7, tx + 1, base, rgb(96, 70, 46))
    # the timber gate arch — two posts and a lintel
    c.fill_rect(x - 3, base - 6, x - 2, base, timber)
    c.fill_rect(x + 2, base - 6, x + 3, base, timber)
    c.fill_rect(x - 4, base - 7, x + 4, base - 6, timber)
    c.line(x - 4, base - 7, x + 4, base - 7, dark)


LANDMARKS = [
    ("kakamega-cathedral", draw_kakamega_cathedral, 20),
    ("kakamega-central-mosque", draw_kakamega_mosque, 56),
    ("bukhungu-stadium", draw_bukhungu, 94),
    ("crying-stone-monument", draw_crying_stone, 130),
    ("kakamega-forest-gate", draw_forest_gate, 162),
]
