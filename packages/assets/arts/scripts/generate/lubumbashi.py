"""Bespoke landmark portraits for Lubumbashi — one file per city so
parallel authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, paint_dome, rgb


CITY_ID = "lubumbashi"


def draw_sts_peter_paul_lubumbashi(c, x, base):
    """Cathedral of Sts Peter and Paul, Lubumbashi: the copper-belt
    cathedral — red-brick twin towers, gabled nave."""
    brick = rgb(168, 100, 66)
    dark = rgb(132, 76, 52)
    slate = rgb(96, 100, 108)
    for tx in (x - 9, x + 4):
        c.fill_rect(tx, base - 12, tx + 4, base, brick)
        c.line(tx, base - 12, tx, base, dark)
        c.fill_rect(tx + 1, base - 9, tx + 2, base - 6, INK)
        c.fill_poly([(tx - 1, base - 12), (tx + 1, base - 15), (tx + 5, base - 12)], slate)
    c.fill_rect(x - 5, base - 9, x + 4, base, brick)
    c.fill_poly([(x - 5, base - 9), (x, base - 12), (x + 4, base - 9)], slate)
    c.fill_circle(x, base - 6, 1, rgb(100, 130, 168))
    c.fill_rect(x - 1, base - 3, x + 1, base, rgb(64, 48, 34))


def draw_zoo_gate(c, x, base):
    """Lubumbashi Zoo Gate: the colonial-era zoological entrance —
    arched masonry gateway, animal-relief pediment, flanking lodges."""
    stone = rgb(206, 194, 170)
    dark = rgb(164, 152, 130)
    # flanking lodges
    for lx in (x - 9, x + 6):
        c.fill_rect(lx, base - 5, lx + 3, base, stone)
        c.fill_poly([(lx - 1, base - 5), (lx + 1, base - 7), (lx + 4, base - 5)], rgb(148, 128, 100))
    # the arched gateway
    c.fill_rect(x - 4, base - 7, x - 1, base, stone)
    c.fill_rect(x + 1, base - 7, x + 4, base, stone)
    c.fill_rect(x - 4, base - 7, x + 4, base - 5, stone)
    c.line(x - 4, base - 7, x + 4, base - 7, dark)
    # the arch void
    c.fill_rect(x - 1, base - 4, x + 1, base, INK)
    c.set(x - 1, base - 5, INK)
    c.set(x + 1, base - 5, INK)
    # pediment relief — a small animal roundel
    c.fill_circle(x, base - 6, 1, dark)


def draw_mazembe_stadium(c, x, base):
    """TP Mazembe Stadium: the copper-belt football cauldron — continuous
    ring, sweeping white cantilevered roof."""
    white = rgb(228, 230, 232)
    dark = rgb(182, 186, 192)
    width = 28
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(96, 102, 112))
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, white)
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, dark)
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, white)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)


def draw_lubumbashi_museum(c, x, base):
    """Lubumbashi National Museum: the art-deco museum — cream mass,
    stepped central block, horizontal wings."""
    cream = rgb(230, 224, 210)
    dark = rgb(184, 178, 164)
    width = 20
    x0 = x - width // 2
    # horizontal wings
    c.fill_rect(x0, base - 5, x0 + width, base, cream)
    c.line(x0, base - 5, x0 + width, base - 5, dark)
    # stepped central block — deco massing
    c.fill_rect(x - 3, base - 8, x + 3, base - 5, cream)
    c.line(x - 3, base - 8, x + 3, base - 8, dark)
    c.fill_rect(x - 2, base - 10, x + 2, base - 8, cream)
    c.line(x - 2, base - 10, x + 2, base - 10, dark)
    # entry
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    for wx in (x0 + 2, x0 + width - 4):
        c.fill_rect(wx, base - 3, wx + 2, base - 1, rgb(100, 128, 148))


def draw_grand_mosque_lubumbashi(c, x, base):
    """Grand Mosque, Lubumbashi: the green-domed grand mosque — white
    prayer hall, twin minarets."""
    white = rgb(240, 238, 232)
    dark = rgb(194, 192, 186)
    green = rgb(74, 130, 86)
    c.fill_rect(x - 8, base - 6, x + 8, base, white)
    c.line(x - 8, base - 6, x + 8, base - 6, dark)
    paint_dome(c, x, base - 6, 3, green)
    for wx in range(x - 6, x + 7, 3):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    for tx in (x - 10, x + 9):
        c.fill_rect(tx, base - 12, tx + 1, base, white)
        c.fill_rect(tx - 1, base - 9, tx + 2, base - 8, dark)
        c.fill_poly([(tx - 1, base - 12), (tx, base - 15), (tx + 2, base - 12)], green)


LANDMARKS = [
    ("cathedral-of-sts-peter-and-paul-lubumbashi", draw_sts_peter_paul_lubumbashi, 20),
    ("lubumbashi-zoo-gate", draw_zoo_gate, 56),
    ("tp-mazembe-stadium", draw_mazembe_stadium, 94),
    ("lubumbashi-national-museum", draw_lubumbashi_museum, 130),
    ("grand-mosque-lubumbashi", draw_grand_mosque_lubumbashi, 162),
]
