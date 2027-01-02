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
    """Mbuji-Mayi Central Mosque: the kasai diamond city's grande mosquee —
    cream prayer hall, wide silvered dome, single tall octagonal minaret
    with balcony."""
    cream = rgb(232, 220, 196)
    dark = rgb(170, 158, 136)
    dome = rgb(200, 208, 214)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, cream)
    for ax in range(x0 + 3, x0 + width - 3, 3):
        c.fill_rect(ax, base - 3, ax + 1, base - 1, INK)
        c.set(ax, base - 4, INK)
    c.line(x0 + 2, base - 4, x0 + width - 2, base - 4, dark)
    c.fill_rect(x - 2, base - 6, x + 2, base - 4, cream)
    c.fill_ellipse(x, base - 6, 3, 2, dome)
    c.line(x, base - 8, x, base - 10, GOLD)
    c.fill_rect(x0 + width - 1, base - 9, x0 + width, base, cream)
    c.line(x0 + width - 2, base - 9, x0 + width + 1, base - 9, dark)
    c.fill_poly([(x0 + width - 1, base - 11), (x0 + width, base - 13), (x0 + width + 1, base - 11)], dome)
    c.line(x0 + width, base - 13, x0 + width, base - 14, GOLD)


def draw_mbuji_stadium(c, x, base):
    """Mbuji-Mayi Stadium: the kasai mining city's ground — simple open
    concrete ring, small covered honour tribune, red-earth fringe around
    the pitch."""
    concrete = rgb(198, 194, 186)
    dark = rgb(146, 144, 138)
    green = rgb(90, 148, 88)
    earth = rgb(176, 110, 66)
    width = 24
    x0 = x - width // 2
    c.fill_rect(x0, base - 1, x0 + width, base, earth)
    c.fill_rect(x0 + 2, base - 3, x0 + width - 2, base, concrete)
    c.line(x0 + 2, base - 3, x0 + width - 2, base - 3, dark)
    c.fill_rect(x - 6, base - 2, x + 6, base - 1, green)
    c.fill_rect(x - 3, base - 5, x + 3, base - 3, concrete)
    c.fill_poly([(x - 4, base - 5), (x, base - 8), (x + 4, base - 5)], rgb(188, 196, 204))
    c.line(x - 4, base - 5, x, base - 8, dark)
    for fx in (x - 9, x + 9):
        c.line(fx, base - 2, fx, base - 9, dark)
        c.set(fx, base - 9, rgb(255, 240, 180))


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
    """Kasai-Oriental Museum: the small provincial museum — modest modernist
    box, deep entry porch on pilotis, luba geometric motif band on the
    facade."""
    cream = rgb(224, 212, 188)
    dark = rgb(160, 148, 126)
    motif = rgb(150, 82, 48)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base - 1, cream)
    c.line(x0 + 2, base - 5, x0 + width - 2, base - 5, dark)
    c.fill_rect(x0, base - 6, x0 + width, base - 5, rgb(196, 186, 164))
    c.line(x0, base - 6, x0 + width, base - 6, dark)
    for i, px in enumerate(range(x0 + 3, x0 + width - 3, 2)):
        if i % 2 == 0:
            c.set(px, base - 4, motif)
            c.set(px, base - 2, motif)
        else:
            c.set(px, base - 3, motif)
    c.fill_rect(x - 2, base - 2, x + 2, base, INK)
    c.line(x - 2, base - 2, x - 2, base, dark)
    c.line(x + 2, base - 2, x + 2, base, dark)


LANDMARKS = [
    ("mbuji-mayi-cathedral", draw_mbuji_cathedral, 20),
    ("mbuji-mayi-central-mosque", draw_mbuji_mosque, 56),
    ("mbuji-mayi-stadium", draw_mbuji_stadium, 94),
    ("tshibwe-bridge-monument", draw_tshibwe_bridge, 130),
    ("kasai-oriental-museum", draw_kasai_museum, 162),
]
