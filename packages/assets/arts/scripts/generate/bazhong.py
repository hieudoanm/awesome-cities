"""Bespoke landmark portraits for bazhong — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    church,
    cliff_buddha,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_southern_cliff_buddhist_sculptures(c, x, base):
    """Southern Cliff Buddhist Sculptures: Bazhong's Nankan grotto wall —
    red sandstone honeycombed with many small shrine niches and one central
    seated figure."""
    cliff = rgb(164, 100, 68)
    dark = rgb(104, 58, 40)
    hi = rgb(194, 136, 96)
    c.fill_rect(x - 10, base - 13, x + 10, base, cliff)
    # irregular eroded top
    for dx in range(-10, 11, 3):
        c.set(x + dx, base - 14, cliff)
    # dense honeycomb of small grotto niches — Nankan's signature
    for row, yy in enumerate((base - 11, base - 8, base - 5, base - 2)):
        start = x - 8 + (row % 2)
        for nx in range(start, x + 9, 4):
            c.fill_rect(nx, yy - 1, nx + 1, yy + 1, dark)
            c.set(nx, yy - 2, dark)
            c.set(nx + 1, yy, hi)
    # slightly larger central seated shrine
    c.fill_rect(x - 1, base - 10, x + 1, base - 6, dark)
    c.set(x, base - 9, hi)
    c.fill_rect(x - 1, base - 7, x + 1, base - 6, hi)


def draw_bazhong_museum(c, x, base):
    """Bazhong Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 16, rgb(168, 164, 126), rgb(117, 117, 108), "curve")


def draw_bazhong_stadium(c, x, base):
    """Bazhong Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 30, "full", shell=rgb(225, 209, 188), band=rgb(55, 105, 170))


def draw_bazhong_confucius_temple(c, x, base):
    """Bazhong Confucius Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 13, rgb(184, 76, 45), rgb(207, 171, 63), roof_rise=4)


def draw_bazhong_church(c, x, base):
    """Bazhong Church: gabled church nave with spire."""
    church(c, x, base, rgb(221, 203, 168), rgb(109, 113, 107), 12)


BESPOKE = {
    "bazhong": [
        (
            "southern-cliff-buddhist-sculptures",
            draw_southern_cliff_buddhist_sculptures,
            20,
        ),
        ("bazhong-museum", draw_bazhong_museum, 56),
        ("bazhong-stadium", draw_bazhong_stadium, 94),
        ("bazhong-confucius-temple", draw_bazhong_confucius_temple, 130),
        ("bazhong-church", draw_bazhong_church, 162),
    ]
}
