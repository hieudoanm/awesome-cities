"""Bespoke landmark portraits for Quetta — one file per city so parallel
authoring never contends over the monolith.
"""

from generate.landmark_kit import GOLD, INK, rgb


CITY_ID = "quetta"


def draw_quetta_fort(c, x, base):
    """Quetta Fort — the Miri: the mud-brick stronghold on its mound
    above the bolan gateway, the british garrison's frontier anchor."""
    mud = rgb(198, 162, 114)
    dark = rgb(160, 126, 86)
    c.fill_poly([(x - 10, base), (x - 5, base - 3), (x + 4, base - 3), (x + 9, base)], rgb(172, 154, 124))
    c.fill_rect(x - 7, base - 6, x + 6, base - 3, mud)
    c.line(x - 7, base - 6, x + 6, base - 6, dark)
    for cx in range(x - 6, x + 6, 2):
        c.set(cx, base - 7, mud)
    for tx in (x - 8, x + 5):
        c.fill_rect(tx, base - 9, tx + 2, base - 3, mud)
        c.line(tx, base - 9, tx, base - 3, dark)
        for cx in range(tx, tx + 3, 2):
            c.set(cx, base - 10, mud)


def draw_quetta_museum(c, x, base):
    """Quetta Museum: the frontier heritage hall — stone mass, arched
    entry, hipped roof."""
    stone = rgb(216, 200, 172)
    dark = rgb(174, 160, 134)
    terra = rgb(168, 98, 66)
    width = 16
    x0 = x - width // 2
    c.fill_rect(x0, base - 5, x0 + width, base, stone)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    for wx in range(x0 + 2, x0 + width - 2, 4):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    c.fill_poly([(x0 - 1, base - 5), (x0 + 3, base - 8), (x0 + width - 3, base - 8), (x0 + width + 1, base - 5)], terra)


def draw_jinnah_clock(c, x, base):
    """Jinnah Road Clock Tower: the cantonment timekeeper — square
    stone shaft, clock crown, pyramid cap."""
    stone = rgb(212, 196, 170)
    dark = rgb(170, 156, 132)
    c.fill_rect(x - 2, base - 4, x + 2, base, stone)
    c.fill_rect(x - 1, base - 10, x + 1, base - 4, stone)
    c.line(x - 2, base - 4, x - 2, base, dark)
    c.line(x - 1, base - 10, x - 1, base - 4, dark)
    c.line(x + 1, base - 10, x + 1, base - 4, dark)
    c.fill_circle(x, base - 9, 1, INK)
    c.set(x, base - 9, stone)
    c.fill_poly([(x - 2, base - 11), (x, base - 14), (x + 2, base - 11)], rgb(100, 104, 112))
    c.line(x, base - 14, x, base - 16, GOLD)


def draw_bugti_stadium(c, x, base):
    """Bugti Stadium: the balochistan bowl — continuous ring, sweeping
    white cantilevered roof."""
    white = rgb(228, 230, 232)
    dark = rgb(182, 186, 192)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, rgb(96, 102, 112))
    c.fill_rect(x0 + 3, base - 4, x0 + width - 3, base, white)
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, dark)
    c.fill_ellipse(x, base - 8, width // 2 - 1, 2, white)
    c.line(x0 + 2, base - 8, x0 + width - 2, base - 8, dark)


def draw_cantonment_church(c, x, base):
    """Quetta Cantonment Church: the garrison church — brick nave,
    lancet windows, small bell tower with spire."""
    brick = rgb(186, 112, 70)
    dark = rgb(148, 84, 50)
    c.fill_rect(x - 5, base - 5, x + 2, base, brick)
    c.line(x - 5, base - 5, x + 2, base - 5, dark)
    c.fill_poly([(x - 5, base - 5), (x - 2, base - 8), (x + 2, base - 5)], rgb(150, 92, 62))
    for wx in (x - 3, x):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
        c.set(wx, base - 4, INK)
    tx = x + 3
    c.fill_rect(tx, base - 9, tx + 2, base, brick)
    c.line(tx, base - 9, tx, base, dark)
    c.fill_rect(tx - 1, base - 7, tx + 3, base - 6, dark)
    c.fill_poly([(tx - 1, base - 9), (tx + 1, base - 11), (tx + 3, base - 9)], rgb(100, 104, 112))
    c.line(tx + 1, base - 11, tx + 1, base - 13, GOLD)


LANDMARKS = [
    ("quetta-fort", draw_quetta_fort, 20),
    ("quetta-museum", draw_quetta_museum, 56),
    ("jinnah-road-clock-tower", draw_jinnah_clock, 94),
    ("bugti-stadium", draw_bugti_stadium, 130),
    ("quetta-cantonment-church", draw_cantonment_church, 162),
]
