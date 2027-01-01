"""Bespoke landmark portraits for Perth — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "perth"


def draw_bell_tower(c, x, base):
    """The Bell Tower (Swan Bells): the waterfront icon — sweeping copper
    sails half enclosing the glass bell chamber, on its stone base."""
    copper = rgb(146, 100, 66)
    cdark = rgb(112, 76, 50)
    glass = rgb(130, 168, 190)
    stone = rgb(180, 172, 158)
    # stone base
    c.fill_rect(x - 5, base - 3, x + 5, base, stone)
    # glass bell chamber — tall slim shaft
    c.fill_rect(x - 2, base - 18, x + 2, base - 3, glass)
    c.line(x - 2, base - 18, x - 2, base - 3, rgb(90, 120, 140))
    c.line(x + 2, base - 18, x + 2, base - 3, rgb(90, 120, 140))
    # the two great copper sails — curved planes sweeping past the glass
    c.fill_poly([(x - 4, base - 2), (x - 4, base - 14), (x - 2, base - 20), (x - 1, base - 20), (x - 3, base - 12), (x - 3, base - 2)], copper)
    c.fill_poly([(x + 4, base - 2), (x + 4, base - 14), (x + 2, base - 20), (x + 1, base - 20), (x + 3, base - 12), (x + 3, base - 2)], copper)
    c.line(x - 4, base - 14, x - 2, base - 20, cdark)
    c.line(x + 4, base - 14, x + 2, base - 20, cdark)
    # spire tip
    c.line(x, base - 20, x, base - 23, INK)


def draw_optus_stadium(c, x, base):
    """Optus Stadium: the bronze halo — broad lightweight bowl wrapped in
    the bronze fabric shell, sweeping oval roof edge."""
    bronze = rgb(158, 124, 88)
    dark = rgb(122, 94, 66)
    white = rgb(232, 232, 230)
    width = 32
    x0 = x - width // 2
    # the bronze shell wrapping the bowl
    c.fill_ellipse(x, base - 4, width // 2, 4, bronze)
    c.fill_rect(x0, base - 4, x0 + width, base, bronze)
    # fabric facets — vertical panel lines
    for px in range(x0 + 3, x0 + width, 4):
        c.line(px, base - 6, px, base, dark)
    # the white roof ring floating above — light halo edge
    c.fill_ellipse(x, base - 8, width // 2 - 1, 3, white)
    c.fill_ellipse(x, base - 8, width // 2 - 4, 2, rgb(70, 76, 86))


def draw_st_marys_perth(c, x, base):
    """St Mary's Cathedral, Perth: the gothic revival pile extended in
    concrete — twin western spires, great nave, the modern curved
    concrete addition visible as a sweeping shell."""
    stone = rgb(204, 184, 148)
    dark = rgb(164, 146, 114)
    slate = rgb(98, 102, 110)
    concrete = rgb(190, 190, 184)
    # nave
    c.fill_rect(x - 8, base - 8, x + 8, base, stone)
    c.fill_poly([(x - 8, base - 8), (x, base - 13), (x + 8, base - 8)], slate)
    # lancets
    for wx in (x - 4, x, x + 4):
        c.line(wx, base - 2, wx, base - 6, INK)
    # twin western spires
    for tx in (x - 8, x + 5):
        c.fill_rect(tx, base - 12, tx + 3, base, stone)
        c.fill_poly([(tx - 1, base - 12), (tx + 1, base - 20), (tx + 4, base - 12)], slate)
        c.line(tx - 1, base - 12, tx + 1, base - 20, dark)
    # modern curved concrete shell at the rear — the sweep
    c.fill_poly([(x + 8, base), (x + 8, base - 6), (x + 13, base - 9), (x + 13, base)], concrete)
    c.line(x + 8, base - 6, x + 13, base - 9, dark)


def draw_perth_town_hall(c, x, base):
    """Perth Town Hall: the convict-built Victorian gothic — red brick and
    sandstone trim, steep roofs, corner clock tower with candle-snuffer
    spire."""
    brick = rgb(158, 92, 66)
    dark = rgb(124, 70, 50)
    slate = rgb(90, 94, 102)
    cream = rgb(216, 202, 172)
    # main hall — steep gabled block
    c.fill_rect(x - 9, base - 8, x + 5, base, brick)
    c.fill_poly([(x - 9, base - 8), (x - 2, base - 14), (x + 5, base - 8)], slate)
    # sandstone banding — the striped trim
    for by in (base - 3, base - 6):
        c.line(x - 9, by, x + 5, by, cream)
    # corner clock tower
    tx = x + 8
    c.fill_rect(tx - 2, base - 16, tx + 2, base, brick)
    c.line(tx - 2, base - 5, tx + 2, base - 5, cream)
    c.fill_circle(tx, base - 11, 1, rgb(240, 238, 228))
    c.set(tx, base - 11, INK)
    # candle-snuffer spire
    c.fill_poly([(tx - 3, base - 16), (tx, base - 24), (tx + 3, base - 16)], slate)
    c.line(tx, base - 24, tx, base - 26, INK)


def draw_rac_arena(c, x, base):
    """RAC Arena: the geometric puzzle — an angular faceted shell of
    interlocking triangular panels, like a crushed origami box."""
    shell = rgb(152, 162, 172)
    dark = rgb(112, 122, 132)
    light = rgb(186, 194, 202)
    width = 26
    x0 = x - width // 2
    # faceted body — irregular angular mass
    c.fill_poly([(x0, base), (x0, base - 6), (x0 + 6, base - 9), (x0 + 14, base - 7), (x0 + 20, base - 10), (x0 + width, base - 6), (x0 + width, base)], shell)
    # triangular facet lines
    c.line(x0, base - 6, x0 + 6, base - 9, dark)
    c.line(x0 + 6, base - 9, x0 + 12, base - 1, dark)
    c.line(x0 + 14, base - 7, x0 + 20, base - 10, dark)
    c.line(x0 + 20, base - 10, x0 + width - 2, base - 2, dark)
    c.line(x0 + 6, base - 9, x0 + 14, base - 7, light)
    # entry slit
    c.fill_rect(x - 2, base - 3, x + 2, base, INK)


LANDMARKS = [
    ("the-bell-tower-perth", draw_bell_tower, 20),
    ("optus-stadium", draw_optus_stadium, 56),
    ("st-mary-s-cathedral-perth", draw_st_marys_perth, 94),
    ("perth-town-hall", draw_perth_town_hall, 130),
    ("rac-arena", draw_rac_arena, 162),
]
