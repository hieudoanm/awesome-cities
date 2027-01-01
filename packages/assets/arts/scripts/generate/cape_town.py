"""Bespoke landmark portraits for Cape Town — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "cape-town"


def draw_table_mountain_tower(c, x, base):
    """Table Mountain Aerial Cableway: the cable car ascending the great
    flat-topped massif — the mountain's level crest, the cable lines,
    the rotating car."""
    sandstone = rgb(172, 152, 128)
    dark = rgb(136, 118, 96)
    grey = rgb(120, 116, 110)
    # the great flat-topped massif — table mountain's level crest
    c.fill_poly([(x - 11, base), (x - 9, base - 7), (x + 7, base - 7), (x + 10, base)], sandstone)
    c.line(x - 9, base - 7, x + 7, base - 7, grey)
    # cliff-face strata
    c.line(x - 8, base - 4, x + 8, base - 4, dark)
    c.line(x - 9, base - 2, x + 9, base - 2, dark)
    # the cable lines — rising to the upper station
    c.line(x + 2, base - 7, x + 8, base - 13, INK)
    c.line(x + 3, base - 7, x + 9, base - 13, INK)
    # the rotating cable car — the round cabin on the line
    c.fill_rect(x + 5, base - 11, x + 6, base - 9, rgb(190, 76, 56))
    # upper station mast
    c.line(x + 8, base - 13, x + 8, base - 11, grey)


def draw_castle_good_hope(c, x, base):
    """Castle of Good Hope: the dutch star fort of 1666 — the pentagonal
    ramparts, corner bastions, the arched entrance gate."""
    ochre = rgb(212, 188, 148)
    dark = rgb(170, 148, 112)
    # star-fort ramparts
    c.fill_rect(x - 9, base - 4, x + 9, base, ochre)
    c.line(x - 9, base - 4, x + 9, base - 4, dark)
    # corner bastions
    for bx in (x - 9, x + 9):
        c.fill_poly([(bx - 1, base - 4), (bx, base - 6), (bx + 1, base - 4)], ochre)
        c.line(bx - 1, base - 4, bx, base - 6, dark)
    # crenellation
    for cx in range(x - 8, x + 9, 2):
        c.set(cx, base - 5, ochre)
    # the arched entrance gate — the ornate VOC gable
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.fill_rect(x - 2, base - 7, x + 2, base - 4, ochre)
    c.fill_poly([(x - 2, base - 7), (x, base - 9), (x + 2, base - 7)], ochre)
    c.line(x - 2, base - 7, x, base - 9, dark)


def draw_bo_kaap(c, x, base):
    """Bo-Kaap Museum: the malay quarter — the colourful terrace houses,
    flat roofs, vivid painted facades stacked up the slope."""
    # the famous painted terraces — each a different vivid colour
    colours = [rgb(224, 118, 96), rgb(96, 176, 168), rgb(228, 190, 92), rgb(148, 130, 190), rgb(108, 158, 108)]
    for i, col in enumerate(colours):
        hx = x - 10 + i * 4
        lift = (2 - abs(2 - i))
        c.fill_rect(hx, base - 4 - lift, hx + 3, base, col)
        # flat parapet roofline
        c.line(hx, base - 4 - lift, hx + 3, base - 4 - lift, INK)
        # door + window
        c.fill_rect(hx + 1, base - 2, hx + 2, base, INK)
        c.set(hx + 1, base - 3 - lift, INK)


def draw_cape_town_stadium(c, x, base):
    """Cape Town Stadium: the green point world cup bowl — the sweeping
    white fabric-ring roof, lattice shell glowing above the bowl."""
    white = rgb(228, 230, 232)
    dark = rgb(182, 186, 192)
    width = 28
    x0 = x - width // 2
    # the bowl
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(96, 102, 112))
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, white)
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, dark)
    # the great fabric ring — the floating translucent halo
    c.fill_ellipse(x, base - 9, width // 2 - 1, 2, white)
    c.line(x0 + 2, base - 9, x0 + width - 2, base - 9, dark)
    # lattice shell hints
    for lx in range(x0 + 5, x0 + width - 4, 4):
        c.line(lx, base - 8, lx, base - 10, dark)


def draw_city_hall_ct(c, x, base):
    """Cape Town City Hall: the edwardian baroque landmark — limestone
    facade, the great central clock tower, mandela's first speech."""
    limestone = rgb(222, 208, 178)
    dark = rgb(178, 164, 138)
    slate = rgb(96, 100, 108)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, limestone)
    for wx in range(x0 + 2, x0 + width - 1, 4):
        c.fill_rect(wx, base - 5, wx + 1, base - 2, rgb(100, 128, 148))
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # the great central clock tower
    c.fill_rect(x - 2, base - 14, x + 2, base - 8, limestone)
    c.line(x - 2, base - 14, x - 2, base - 8, dark)
    c.line(x + 2, base - 14, x + 2, base - 8, dark)
    c.fill_circle(x, base - 11, 1, INK)
    c.set(x, base - 11, limestone)
    # ornate cap
    c.fill_poly([(x - 2, base - 14), (x, base - 18), (x + 2, base - 14)], slate)
    c.line(x, base - 18, x, base - 20, GOLD)


LANDMARKS = [
    ("table-mountain-aerial-tower", draw_table_mountain_tower, 20),
    ("castle-of-good-hope", draw_castle_good_hope, 56),
    ("bo-kaap-museum", draw_bo_kaap, 94),
    ("cape-town-stadium", draw_cape_town_stadium, 130),
    ("city-hall-cape-town", draw_city_hall_ct, 162),
]
