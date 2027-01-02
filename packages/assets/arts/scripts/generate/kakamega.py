"""Bespoke landmark portraits for Kakamega — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "kakamega"


def draw_kakamega_cathedral(c, x, base):
    """Kakamega Cathedral: the red-brick mission church — long nave under a
    steep pitched roof, squat square bell tower at the corner."""
    brick = rgb(172, 88, 62)
    dark = rgb(132, 64, 46)
    roof = rgb(88, 74, 66)
    # long nave
    c.fill_rect(x - 5, base - 4, x + 3, base, brick)
    c.line(x - 5, base - 2, x + 3, base - 2, dark)
    # steep pitched roof
    c.fill_poly([(x - 6, base - 4), (x - 1, base - 8), (x + 4, base - 4)], roof)
    c.line(x - 6, base - 4, x - 1, base - 8, INK)
    # squat square bell tower at the corner — flat capped
    c.fill_rect(x + 4, base - 7, x + 6, base, brick)
    c.line(x + 4, base - 7, x + 6, base - 7, dark)
    c.fill_rect(x + 4, base - 8, x + 6, base - 7, roof)
    # cross
    c.line(x + 5, base - 8, x + 5, base - 10, GOLD)

def draw_kakamega_mosque(c, x, base):
    """Kakamega Central Mosque: the modest town mosque — cream prayer hall,
    small white dome, short single minaret with green cap."""
    cream = rgb(238, 228, 206)
    dark = rgb(192, 182, 162)
    green = rgb(70, 140, 90)
    # cream prayer hall — wider than tall
    c.fill_rect(x - 6, base - 3, x + 4, base, cream)
    c.line(x - 6, base - 3, x + 4, base - 3, dark)
    # small white dome over the centre
    c.fill_ellipse(x - 1, base - 3, 3, 2, rgb(244, 242, 236))
    c.line(x - 1, base - 5, x - 1, base - 6, GOLD)
    # short single minaret with green conical cap
    c.fill_rect(x + 5, base - 7, x + 6, base, cream)
    c.line(x + 5, base - 7, x + 5, base, dark)
    c.fill_poly([(x + 5, base - 7), (x + 5, base - 9), (x + 7, base - 9), (x + 6, base - 7)], green)

def draw_bukhungu(c, x, base):
    """Bukhungu Stadium: the home of western kenya football — one proper
    grandstand with a white cantilever roof, open grass banking on the other
    three sides."""
    white = rgb(234, 236, 238)
    dark = rgb(178, 182, 186)
    green = rgb(96, 140, 92)
    width = 24
    x0 = x - width // 2
    # open grass banking — low green ring, no structure
    c.fill_rect(x0 + 2, base - 2, x0 + width - 2, base, green)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, rgb(74, 112, 72))
    # the one proper grandstand — concrete mass on the left half
    c.fill_rect(x0 + 3, base - 4, x0 + 13, base - 2, rgb(196, 194, 186))
    c.line(x0 + 3, base - 4, x0 + 13, base - 4, dark)
    # white cantilever roof over the grandstand only
    c.fill_poly([(x0 + 2, base - 4), (x0 + 3, base - 8), (x0 + 14, base - 8), (x0 + 13, base - 4)], white)
    c.line(x0 + 3, base - 8, x0 + 14, base - 8, dark)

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
