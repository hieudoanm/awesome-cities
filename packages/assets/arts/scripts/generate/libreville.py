"""Bespoke landmark portraits for Libreville — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "libreville"


def draw_st_michael(c, x, base):
    """St Michael's Cathedral, Libreville: the wooden cathedral — carved
    gabonese timber columns (the work of a blind sculptor), sweeping
    timber roof, entirely unique."""
    timber = rgb(150, 110, 72)
    dark = rgb(116, 84, 54)
    # the great sweeping timber roof — tall steep pitch
    c.fill_poly([(x - 9, base - 4), (x, base - 14), (x + 9, base - 4)], timber)
    c.line(x - 9, base - 4, x, base - 14, dark)
    c.line(x, base - 14, x + 9, base - 4, dark)
    # carved wooden columns — the blind sculptor's masterwork, their
    # rhythmic posts carrying the roof
    for px in range(x - 7, x + 8, 2):
        c.fill_rect(px, base - 4, px, base, timber)
        c.line(px, base - 4, px, base, dark)
    # open timber walls between columns
    c.fill_rect(x - 8, base - 1, x + 8, base, dark)
    # small cross finial
    c.line(x, base - 14, x, base - 17, GOLD)


def draw_hassan_ii_libreville(c, x, base):
    """Hassan II Mosque, Libreville: the white-and-gold grand mosque —
    central dome, twin minarets."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    gold = rgb(196, 158, 88)
    c.fill_rect(x - 8, base - 6, x + 8, base, white)
    c.line(x - 8, base - 6, x + 8, base - 6, dark)
    paint_dome(c, x, base - 6, 3, gold)
    for wx in range(x - 6, x + 7, 3):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    for tx in (x - 10, x + 9):
        c.fill_rect(tx, base - 12, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
        c.fill_poly([(tx - 1, base - 12), (tx, base - 15), (tx + 2, base - 12)], gold)


def draw_gabon_museum(c, x, base):
    """National Museum of Gabon: the cultural hall — long low hall,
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


def draw_omar_bongo(c, x, base):
    """Stade Omar Bongo: the national bowl — continuous ring, white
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


def draw_mines_tower(c, x, base):
    """Ministry of Mines Tower: the libreville high-rise — concrete slab,
    brise-soleil grid, small crown."""
    concrete = rgb(210, 206, 200)
    dark = rgb(166, 162, 156)
    c.fill_rect(x - 4, base - 17, x + 4, base, concrete)
    c.line(x - 4, base - 17, x - 4, base, dark)
    c.line(x + 4, base - 17, x + 4, base, dark)
    # brise-soleil grid
    for wy in range(base - 2, base - 16, -3):
        c.line(x - 4, wy, x + 4, wy, dark)
    for wx in range(x - 3, x + 4, 2):
        c.line(wx, base - 2, wx, base - 16, dark)
    c.fill_rect(x - 2, base - 19, x + 2, base - 17, concrete)
    c.line(x - 2, base - 19, x + 2, base - 19, dark)


LANDMARKS = [
    ("st-michael-cathedral-libreville", draw_st_michael, 20),
    ("hassan-ii-mosque-libreville", draw_hassan_ii_libreville, 56),
    ("national-museum-gabon", draw_gabon_museum, 94),
    ("stade-omar-bongo", draw_omar_bongo, 130),
    ("ministry-of-mines-tower", draw_mines_tower, 162),
]
