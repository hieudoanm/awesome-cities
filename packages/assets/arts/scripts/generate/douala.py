"""Bespoke landmark portraits for Douala — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "douala"


def draw_sts_peter_paul(c, x, base):
    """Cathedral of Sts Peter and Paul, Douala: the twin-towered
    neo-romanesque cathedral — twin spires, rose window."""
    brick = rgb(168, 100, 66)
    dark = rgb(132, 76, 52)
    slate = rgb(96, 100, 108)
    for tx in (x - 9, x + 4):
        c.fill_rect(tx, base - 12, tx + 4, base, brick)
        c.line(tx, base - 12, tx, base, dark)
        c.fill_rect(tx + 1, base - 9, tx + 2, base - 6, INK)
        c.fill_poly([(tx - 1, base - 12), (tx + 1, base - 17), (tx + 5, base - 12)], slate)
        c.line(tx - 1, base - 12, tx + 1, base - 17, dark)
    c.fill_rect(x - 5, base - 9, x + 4, base, brick)
    c.fill_poly([(x - 5, base - 9), (x, base - 13), (x + 4, base - 9)], slate)
    c.fill_circle(x, base - 6, 1, rgb(100, 130, 168))
    c.fill_rect(x - 1, base - 3, x + 1, base, rgb(64, 48, 34))


def draw_la_pagode(c, x, base):
    """La Pagode, Douala — the Palace of the Bells: the astonishing
    japanese-pagoda villa of the bell king — stacked curved roofs,
    upturned eaves, tier on tier."""
    timber = rgb(140, 88, 56)
    dark = rgb(108, 66, 40)
    cream = rgb(232, 224, 206)
    # tiered pagoda — three stacked roofs with upturned eaves
    # lowest tier
    c.fill_rect(x - 5, base - 5, x + 5, base, cream)
    c.fill_poly([(x - 8, base - 5), (x - 5, base - 7), (x + 5, base - 7), (x + 8, base - 5), (x + 5, base - 5), (x - 5, base - 5)], timber)
    # upturned eave tips
    c.set(x - 8, base - 6, timber)
    c.set(x + 8, base - 6, timber)
    # middle tier
    c.fill_rect(x - 4, base - 9, x + 4, base - 7, cream)
    c.fill_poly([(x - 6, base - 9), (x - 4, base - 11), (x + 4, base - 11), (x + 6, base - 9), (x + 4, base - 9), (x - 4, base - 9)], timber)
    c.set(x - 6, base - 10, timber)
    c.set(x + 6, base - 10, timber)
    # top tier
    c.fill_rect(x - 2, base - 13, x + 2, base - 11, cream)
    c.fill_poly([(x - 4, base - 13), (x - 2, base - 15), (x + 2, base - 15), (x + 4, base - 13), (x + 2, base - 13), (x - 2, base - 13)], timber)
    c.line(x, base - 15, x, base - 17, dark)


def draw_maritime_museum(c, x, base):
    """Bonanjo Maritime Museum: the port authority palace — white
    colonial administrative mass, corner tower, deep arcades."""
    white = rgb(238, 234, 226)
    dark = rgb(192, 188, 180)
    width = 18
    x0 = x - width // 2
    c.fill_rect(x0, base - 8, x0 + width, base, white)
    # arcades
    for ax in range(x0 + 1, x0 + width, 3):
        c.fill_rect(ax, base - 3, ax, base, INK)
    # corner tower
    tx = x0 + width - 2
    c.fill_rect(tx, base - 11, tx + 3, base, white)
    c.line(tx, base - 11, tx, base, dark)
    c.fill_poly([(tx - 1, base - 11), (tx + 1, base - 14), (tx + 4, base - 11)], rgb(100, 104, 112))
    c.fill_rect(x0 - 1, base - 9, x0 + width + 1, base - 8, white)
    c.line(x0 - 1, base - 9, x0 + width + 1, base - 9, dark)


def draw_reunification_stadium(c, x, base):
    """Reunification Stadium, Douala: the renovated Bepanda bowl — a full
    360-degree mosaic of multicolour seats around the international track."""
    concrete = rgb(184, 178, 162)
    dark = rgb(112, 108, 96)
    red = rgb(172, 54, 44)
    green = rgb(66, 132, 78)
    yellow = rgb(204, 160, 48)
    grass = rgb(62, 126, 70)
    c.fill_ellipse(x, base - 4, 15, 5, concrete)
    c.fill_ellipse(x, base - 4, 12, 3, dark)
    c.fill_ellipse(x - 6, base - 4, 4, 2, red)
    c.fill_ellipse(x, base - 4, 4, 2, green)
    c.fill_ellipse(x + 6, base - 4, 4, 2, yellow)
    c.fill_ellipse(x, base - 4, 7, 1, grass)
    c.line(x - 14, base - 6, x + 14, base - 6, rgb(214, 210, 198))
    c.fill_rect(x - 8, base - 10, x + 8, base - 8, concrete)
    c.fill_poly([(x - 8, base - 10), (x, base - 12), (x + 8, base - 10)], rgb(220, 216, 202))
    for px in (x - 15, x + 15):
        c.line(px, base, px, base - 12, dark)
        c.fill_rect(px - 1, base - 13, px + 1, base - 12, rgb(226, 224, 202))


def draw_wouri_bridge(c, x, base):
    """Wouri Bridge: the great river crossing — long beam deck on many
    piers, the artery of the port city."""
    concrete = rgb(206, 204, 198)
    dark = rgb(162, 160, 154)
    water = rgb(96, 132, 164)
    width = 28
    x0 = x - width // 2
    c.fill_rect(x0, base - 1, x0 + width, base, water)
    c.fill_rect(x0, base - 5, x0 + width, base - 3, concrete)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    # many piers — the long causeway rhythm
    for px in range(x0 + 3, x0 + width - 2, 6):
        c.fill_rect(px, base - 3, px + 1, base - 1, concrete)
    # railing posts
    for rx in range(x0, x0 + width, 4):
        c.set(rx, base - 6, dark)


LANDMARKS = [
    ("cathedral-of-sts-peter-and-paul-douala", draw_sts_peter_paul, 20),
    ("la-pagode-douala", draw_la_pagode, 56),
    ("bonanjo-maritime-museum", draw_maritime_museum, 94),
    ("reunification-stadium", draw_reunification_stadium, 130),
    ("wouri-bridge", draw_wouri_bridge, 162),
]
