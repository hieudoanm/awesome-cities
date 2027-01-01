"""Bespoke landmark portraits for Nouakchott — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "nouakchott"


def draw_nouakchott_grand_mosque(c, x, base):
    """Grand Mosque of Nouakchott: the saudi-built white mosque — broad
    central dome, twin towering minarets, wide marble plaza front."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    c.fill_rect(x - 9, base - 5, x + 9, base, white)
    for ax in range(x - 7, x + 8, 3):
        c.fill_rect(ax, base - 3, ax + 1, base, rgb(84, 72, 58))
    paint_dome(c, x, base - 5, 4, white, dark)
    c.line(x, base - 9, x, base - 11, GOLD)
    for tx in (x - 11, x + 10):
        c.fill_rect(tx, base - 15, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 11, tx + 2, base - 10, dark)
        c.fill_poly([(tx - 1, base - 15), (tx, base - 18), (tx + 2, base - 15)], rgb(100, 104, 112))
        c.line(tx, base - 18, tx, base - 20, GOLD)


def draw_st_joseph_nouakchott(c, x, base):
    """Cathedral of St Joseph, Nouakchott: the low saharan mission church —
    ochre mass, simple gable, small bell tower."""
    ochre = rgb(204, 162, 106)
    dark = rgb(162, 126, 78)
    slate = rgb(98, 102, 110)
    c.fill_rect(x - 7, base - 6, x + 5, base, ochre)
    c.fill_poly([(x - 7, base - 6), (x - 1, base - 11), (x + 5, base - 6)], slate)
    for wx in range(x - 5, x + 4, 3):
        c.line(wx, base - 2, wx, base - 4, INK)
    # small bell tower
    tx = x + 8
    c.fill_rect(tx - 1, base - 9, tx + 1, base, ochre)
    c.fill_rect(tx - 1, base - 8, tx + 1, base - 6, INK)
    c.fill_poly([(tx - 2, base - 9), (tx, base - 12), (tx + 2, base - 9)], slate)
    c.line(tx, base - 12, tx, base - 14, GOLD)


def draw_mauritania_museum(c, x, base):
    """National Museum of Mauritania: the white modernist hall — long
    block, deep entry portal, flat sahara-shading roof."""
    white = rgb(232, 228, 218)
    dark = rgb(188, 184, 174)
    width = 20
    x0 = x - width // 2
    c.fill_rect(x0, base - 7, x0 + width, base, white)
    # deep entry portal — tall central void
    c.fill_rect(x - 1, base - 5, x + 1, base, rgb(74, 62, 48))
    # side slit windows
    for wx in range(x0 + 2, x0 + width - 1, 5):
        c.line(wx, base - 3, wx, base - 4, INK)
    # flat shading roof — double slab
    c.fill_rect(x0 - 1, base - 8, x0 + width + 1, base - 7, white)
    c.line(x0 - 1, base - 8, x0 + width + 1, base - 8, dark)


def draw_olympic_nouakchott(c, x, base):
    """Olympic Stadium of Nouakchott: the modern bowl — continuous ring,
    white cantilevered roof, desert-edge mass."""
    white = rgb(228, 230, 232)
    dark = rgb(182, 186, 192)
    width = 28
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(96, 102, 112))
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, white)
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, dark)
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, white)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)


def draw_amitie_lighthouse(c, x, base):
    """Port de l'Amitié Lighthouse: the harbor beacon — red-and-white
    banded tower, black lantern."""
    white = rgb(240, 240, 236)
    red = rgb(190, 70, 52)
    dark = rgb(194, 194, 190)
    black = rgb(50, 54, 60)
    # banded shaft — alternating red/white
    bands = [(base, base - 4, red), (base - 4, base - 8, white), (base - 8, base - 12, red)]
    for top, bottom, col in bands:
        c.fill_rect(x - 2, bottom, x + 2, top - 1 if top != base else base, col)
    # simpler robust banding
    c.fill_rect(x - 2, base - 12, x + 2, base, white)
    c.fill_rect(x - 2, base - 4, x + 2, base - 1, red)
    c.fill_rect(x - 2, base - 8, x + 2, base - 5, red)
    c.line(x - 2, base - 12, x - 2, base, dark)
    c.line(x + 2, base - 12, x + 2, base, dark)
    # lantern
    c.fill_rect(x - 1, base - 14, x + 1, base - 12, black)
    c.fill_poly([(x - 1, base - 14), (x, base - 16), (x + 1, base - 14)], black)


LANDMARKS = [
    ("grand-mosque-of-nouakchott", draw_nouakchott_grand_mosque, 20),
    ("cathedral-of-st-joseph-nouakchott", draw_st_joseph_nouakchott, 56),
    ("national-museum-of-mauritania", draw_mauritania_museum, 94),
    ("olympic-stadium-nouakchott", draw_olympic_nouakchott, 130),
    ("port-de-l-amitie-lighthouse", draw_amitie_lighthouse, 162),
]
