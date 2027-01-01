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
    """Southern Cliff Buddhist Sculptures: giant buddha carved into the cliff —
    niche and seated figure."""
    cliff_buddha(c, x, base, 16)


def draw_bazhong_museum(c, x, base):
    """Bazhong Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 18, STONE, GREY_TILE, "pitch")


def draw_bazhong_stadium(c, x, base):
    """Bazhong Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 31, "partial")


def draw_bazhong_confucius_temple(c, x, base):
    """Bazhong Confucius Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 15, RED_WALL, TEMPLE_GREEN)


def draw_bazhong_church(c, x, base):
    """Bazhong Church: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 11)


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
