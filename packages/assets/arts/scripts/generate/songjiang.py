"""Bespoke landmark portraits for songjiang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    ancient_town,
    mosque,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_zuibaichi_garden(c, x, base):
    """Zuibaichi Garden: heritage waterside scene — whitewashed walls, dark tiled
    roofs."""
    ancient_town(c, x, base, 16)


def draw_xilin_temple(c, x, base):
    """Xilin Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 11, RED_WALL, GREY_TILE)


def draw_songjiang_mosque(c, x, base):
    """Songjiang Mosque: domed mosque with twin minarets."""
    mosque(c, x, base, rgb(80, 130, 170), 14)


def draw_songjiang_museum(c, x, base):
    """Songjiang Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 18, STONE, GREY_TILE, "pitch")


def draw_songjiang_stadium(c, x, base):
    """Songjiang Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 25, "partial")


BESPOKE = {
    "songjiang": [
        ("zuibaichi-garden", draw_zuibaichi_garden, 20),
        ("xilin-temple", draw_xilin_temple, 56),
        ("songjiang-mosque", draw_songjiang_mosque, 94),
        ("songjiang-museum", draw_songjiang_museum, 130),
        ("songjiang-stadium", draw_songjiang_stadium, 162),
    ]
}
