"""Bespoke landmark portraits for puxi — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    ancient_town,
    museum_box,
    office_slab,
    rgb,
    temple_hall,
)


def draw_yu_garden(c, x, base):
    """Yu Garden: heritage waterside scene — whitewashed walls, dark tiled roofs."""
    ancient_town(c, x, base, 16)


def draw_jing_an_temple(c, x, base):
    """Jing'an Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 14, RED_WALL, GREY_TILE)


def draw_shanghai_museum(c, x, base):
    """Shanghai Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 19, STONE, GREY_TILE, "curve")


def draw_shanghai_customs_house(c, x, base):
    """Shanghai Customs House: civic slab block — regular window grid."""
    office_slab(c, x, base, 14, 8, rgb(210, 204, 194))


def draw_longhua_temple(c, x, base):
    """Longhua Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 14, RED_WALL, IMPERIAL_YELLOW)


BESPOKE = {
    "puxi": [
        ("yu-garden", draw_yu_garden, 20),
        ("jing-an-temple", draw_jing_an_temple, 56),
        ("shanghai-museum", draw_shanghai_museum, 94),
        ("shanghai-customs-house", draw_shanghai_customs_house, 130),
        ("longhua-temple", draw_longhua_temple, 162),
    ]
}
