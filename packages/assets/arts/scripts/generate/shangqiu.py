"""Bespoke landmark portraits for shangqiu — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    church,
    mosque,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_guide_fu_confucian_temple(c, x, base):
    """Guide Fu Confucian Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 11, RED_WALL, GREY_TILE)


def draw_shangqiu_museum(c, x, base):
    """Shangqiu Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 15, STONE, GREY_TILE, "pitch")


def draw_shangqiu_stadium(c, x, base):
    """Shangqiu Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 27, "partial")


def draw_shangqiu_mosque(c, x, base):
    """Shangqiu Mosque: domed mosque with twin minarets."""
    mosque(c, x, base, TEMPLE_GREEN, 14)


def draw_shangqiu_church(c, x, base):
    """Shangqiu Church: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 10)


BESPOKE = {
    "shangqiu": [
        ("guide-fu-confucian-temple", draw_guide_fu_confucian_temple, 20),
        ("shangqiu-museum", draw_shangqiu_museum, 56),
        ("shangqiu-stadium", draw_shangqiu_stadium, 94),
        ("shangqiu-mosque", draw_shangqiu_mosque, 130),
        ("shangqiu-church", draw_shangqiu_church, 162),
    ]
}
