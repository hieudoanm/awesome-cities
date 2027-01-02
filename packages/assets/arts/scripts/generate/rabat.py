"""Bespoke landmark portraits for Rabat — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "rabat"


def draw_hassan_tower(c, x, base):
    """Hassan Tower: the unfinished minaret — massive square sandstone
    shaft stopping flat at half its intended height, surrounded by the
    field of column stumps."""
    stone = rgb(204, 158, 108)
    dark = rgb(162, 122, 80)
    # the massive square shaft — flat topped, never completed
    c.fill_rect(x - 4, base - 20, x + 4, base, stone)
    c.line(x - 4, base - 20, x - 4, base, dark)
    c.line(x + 4, base - 20, x + 4, base, dark)
    # carved arched panels — blind arcade on each face
    for py in range(base - 4, base - 18, -5):
        c.fill_rect(x - 2, py - 2, x - 1, py, dark)
        c.fill_rect(x + 1, py - 2, x + 2, py, dark)
    # flat unfinished crown — small merlons
    for cx in range(x - 4, x + 5, 2):
        c.set(cx, base - 21, stone)
    # the column stumps field — short white pillars around the base
    for sx in (-12, -9, 7, 10, 13):
        c.fill_rect(x + sx, base - 3, x + sx + 1, base, rgb(226, 216, 196))


def draw_kasbah_udayas(c, x, base):
    """Kasbah of the Udayas: the blue-white fortress — massive ochre
    walls and the great ornate gate, whitewashed lanes behind."""
    ochre = rgb(196, 150, 94)
    dark = rgb(154, 116, 68)
    white = rgb(236, 234, 228)
    width = 22
    x0 = x - width // 2
    # massive walls — battered profile
    c.fill_poly([(x0, base), (x0 + 2, base - 9), (x0 + width - 2, base - 9), (x0 + width, base)], ochre)
    # crenellated crown
    for cx in range(x0 + 2, x0 + width - 1, 2):
        c.set(cx, base - 10, ochre)
    c.line(x0 + 2, base - 9, x0 + width - 2, base - 9, dark)
    # the great gate — horseshoe arch with ornate frame
    c.fill_rect(x - 3, base - 7, x + 3, base, ochre)
    c.fill_rect(x - 1, base - 4, x + 1, base, rgb(62, 46, 32))
    c.fill_circle(x, base - 4, 1, rgb(62, 46, 32))
    c.line(x - 2, base - 6, x + 2, base - 6, dark)
    # whitewashed houses behind the walls
    c.fill_rect(x + 5, base - 12, x + 8, base - 9, white)
    c.fill_rect(x + 9, base - 11, x + 11, base - 9, white)


def draw_mohammed_v_mausoleum(c, x, base):
    """Mausoleum of Mohammed V: the white marble pavilion — green tiled
    pyramidal roof, open arched sides, slim white minaret beside."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    green = rgb(52, 122, 92)
    # the pavilion — open arched square
    c.fill_rect(x - 6, base - 7, x + 6, base, white)
    for ax in range(x - 4, x + 5, 3):
        c.fill_rect(ax, base - 4, ax + 1, base, rgb(80, 70, 58))
    # green pyramidal tile roof
    c.fill_poly([(x - 7, base - 7), (x, base - 13), (x + 7, base - 7)], green)
    c.line(x - 7, base - 7, x, base - 13, rgb(38, 96, 72))
    c.line(x, base - 13, x + 7, base - 7, rgb(38, 96, 72))
    c.set(x, base - 14, GOLD)
    # the slim minaret beside
    tx = x + 10
    c.fill_rect(tx - 1, base - 15, tx + 1, base, white)
    c.line(tx - 1, base - 15, tx - 1, base, dark)
    c.fill_rect(tx - 2, base - 17, tx + 2, base - 15, green)
    c.line(tx, base - 17, tx, base - 19, GOLD)


def draw_chellah_gate(c, x, base):
    """Chellah Gate: the Marinid ruin entrance — twin octagonal towers
    flanking the arched gateway, crumbling crenellations."""
    stone = rgb(186, 142, 96)
    dark = rgb(146, 108, 70)
    # twin octagonal-ish towers — stepped profiles
    for tx in (x - 8, x + 3):
        c.fill_rect(tx, base - 11, tx + 4, base, stone)
        c.line(tx, base - 11, tx, base, dark)
        c.line(tx + 4, base - 11, tx + 4, base, dark)
        # crumbling crown — irregular merlons
        c.set(tx, base - 12, stone)
        c.set(tx + 2, base - 13, stone)
        c.set(tx + 3, base - 12, stone)
    # the arched gateway between
    c.fill_rect(x - 4, base - 8, x + 3, base, stone)
    c.fill_rect(x - 1, base - 4, x, base, rgb(62, 48, 34))
    c.fill_circle(x - 1, base - 4, 1, rgb(62, 48, 34))
    c.line(x - 4, base - 8, x + 3, base - 8, dark)


def draw_moulay_abdellah(c, x, base):
    """Prince Moulay Abdellah Stadium: the 2025 populous arena — nineteen
    thousand champagne-gold aluminium triangles shimmering on the facade
    like fez embroidery, the steep kop rising inside."""
    gold = rgb(216, 178, 96)
    dark = rgb(150, 120, 64)
    green = rgb(90, 148, 88)
    width = 26
    x0 = x - width // 2
    # the golden triangle facade — shimmering parametric skin
    for row in range(4):
        for i, px in enumerate(range(x0 + 2, x0 + width - 2, 2)):
            hi = (i + row) % 3 == 0
            col = rgb(232, 200, 128) if hi else gold
            c.fill_rect(px, base - 5 + row, px + 1, base - 4 + row, col)
    # triangle texture — point accents
    for px in range(x0 + 3, x0 + width - 2, 4):
        c.set(px, base - 5, dark)
    c.fill_rect(x0, base - 1, x0 + width, base, rgb(190, 160, 100))
    # pitch glimpsed inside the bowl
    c.fill_rect(x - 5, base - 6, x + 5, base - 5, green)
    # the 360 roof ring floating over the golden drum
    c.fill_rect(x0 + 1, base - 8, x0 + width - 1, base - 7, rgb(236, 230, 216))
    c.line(x0 + 1, base - 8, x0 + width - 1, base - 8, dark)
    # palm trees of the green belt flanking
    for px in (x0 - 2, x0 + width + 2):
        c.line(px, base, px, base - 4, rgb(96, 70, 40))
        c.line(px, base - 4, px - 2, base - 6, rgb(80, 128, 70))
        c.line(px, base - 4, px + 2, base - 6, rgb(80, 128, 70))
        c.line(px, base - 4, px, base - 7, rgb(80, 128, 70))


LANDMARKS = [
    ("hassan-tower", draw_hassan_tower, 20),
    ("kasbah-of-the-udayas", draw_kasbah_udayas, 56),
    ("mausoleum-of-mohammed-v", draw_mohammed_v_mausoleum, 94),
    ("chellah-gate", draw_chellah_gate, 130),
    ("prince-moulay-abdellah-stadium", draw_moulay_abdellah, 162),
]
