"""Bespoke landmark portraits for bayan-nur — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    STONE,
    TEMPLE_GREEN,
    ancient_town,
    church,
    mosque,
    museum_box,
    rgb,
    stadium_bowl,
)


def draw_yinshan_rock_paintings(c, x, base):
    """Yinshan Rock Paintings: heritage waterside scene — whitewashed walls, dark
    tiled roofs."""
    ancient_town(c, x, base, 16)


def draw_bayannur_museum(c, x, base):
    """Bayannur Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 14, STONE, GREY_TILE, "flat")


def draw_bayannur_stadium(c, x, base):
    """Bayannur Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 24, "full")


def draw_bayannur_mosque(c, x, base):
    """Bayannur Mosque: domed mosque with twin minarets."""
    mosque(c, x, base, TEMPLE_GREEN, 14)


def draw_bayannur_catholic_church(c, x, base):
    """Bayannur Catholic Church: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 10)


BESPOKE = {
    "bayan-nur": [
        ("yinshan-rock-paintings", draw_yinshan_rock_paintings, 20),
        ("bayannur-museum", draw_bayannur_museum, 56),
        ("bayannur-stadium", draw_bayannur_stadium, 94),
        ("bayannur-mosque", draw_bayannur_mosque, 130),
        ("bayannur-catholic-church", draw_bayannur_catholic_church, 162),
    ]
}
