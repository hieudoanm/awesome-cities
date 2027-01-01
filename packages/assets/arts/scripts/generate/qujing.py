"""Bespoke landmark portraits for qujing — registered into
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


def draw_qujing_cultural_and_sports_park(c, x, base):
    """Qujing Cultural and Sports Park: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 27, "full")


def draw_qujing_museum(c, x, base):
    """Qujing Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 18, STONE, GREY_TILE, "pitch")


def draw_qujing_confucius_temple(c, x, base):
    """Qujing Confucius Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 15, RED_WALL, TEMPLE_GREEN)


def draw_qujing_mosque(c, x, base):
    """Qujing Mosque: domed mosque with twin minarets."""
    mosque(c, x, base, rgb(80, 130, 170), 14)


def draw_qujing_church(c, x, base):
    """Qujing Church: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 12)


BESPOKE = {
    "qujing": [
        ("qujing-cultural-and-sports-park", draw_qujing_cultural_and_sports_park, 20),
        ("qujing-museum", draw_qujing_museum, 56),
        ("qujing-confucius-temple", draw_qujing_confucius_temple, 94),
        ("qujing-mosque", draw_qujing_mosque, 130),
        ("qujing-church", draw_qujing_church, 162),
    ]
}
