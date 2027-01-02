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
    """National Museum of Gabon: the 1940 colonial house that was long the US
    embassy — two levels behind a square-pillar gallery under a broad hipped roof."""
    cream = rgb(226, 212, 184)
    dark = rgb(160, 142, 112)
    roof = rgb(116, 92, 66)
    glass = rgb(82, 126, 148)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0 + 1, base - 8, x0 + width - 1, base, cream)
    for wx in range(x0 + 3, x0 + width - 2, 4):
        c.fill_rect(wx, base - 6, wx + 1, base - 4, glass)
    for px in range(x0 + 1, x0 + width, 3):
        c.line(px, base - 3, px, base, dark)
    c.fill_rect(x0, base - 3, x0 + width, base - 2, rgb(198, 184, 156))
    c.fill_poly([(x0 - 2, base - 8), (x0 + 2, base - 11), (x0 + width - 2, base - 11), (x0 + width + 2, base - 8)], roof)
    c.line(x0 - 2, base - 8, x0 + width + 2, base - 8, dark)
    c.line(x0 + 2, base - 10, x0 + width - 2, base - 10, dark)


def draw_omar_bongo(c, x, base):
    """Stade Omar Bongo: Libreville's circular national concrete bowl, its
    continuous ring animated by Gabonese green, yellow and blue seat blocks."""
    concrete = rgb(190, 182, 164)
    dark = rgb(122, 116, 102)
    green = rgb(58, 126, 78)
    yellow = rgb(204, 164, 48)
    blue = rgb(58, 108, 154)
    grass = rgb(62, 126, 70)
    c.fill_ellipse(x, base - 4, 14, 5, concrete)
    c.fill_ellipse(x, base - 4, 11, 3, dark)
    c.fill_ellipse(x - 5, base - 4, 4, 2, green)
    c.fill_ellipse(x, base - 4, 4, 2, yellow)
    c.fill_ellipse(x + 5, base - 4, 4, 2, blue)
    c.fill_ellipse(x, base - 4, 6, 1, grass)
    for px in range(x - 12, x + 13, 4):
        c.line(px, base - 5, px, base, dark)
    c.fill_rect(x - 6, base - 9, x + 6, base - 8, concrete)
    c.line(x - 6, base - 9, x + 6, base - 9, dark)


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
