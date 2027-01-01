"""Bespoke landmark portraits for changchun — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    museum_box,
    stadium_bowl,
    temple_hall,
)


def draw_puppet_manchurian_palace_museum(c, x, base):
    """Puppet Manchurian Palace Museum: civic museum — bold horizontal slab, slit
    windows, plinth."""
    museum_box(c, x, base, 17, STONE, GREY_TILE, "flat")


def draw_banruo_temple(c, x, base):
    """Banruo Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 15, RED_WALL, IMPERIAL_YELLOW)


def draw_nanling_stadium(c, x, base):
    """Nanling Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 25, "full")


def draw_changchun_world_sculpture_park_museum(c, x, base):
    """Changchun World Sculpture Park Museum: civic museum — bold horizontal slab,
    slit windows, plinth."""
    museum_box(c, x, base, 14, STONE, GREY_TILE, "flat")


def draw_changchun_confucius_temple(c, x, base):
    """Changchun Confucius Temple: chinese temple hall — columned body under a
    heavy hip roof with lifted eaves."""
    temple_hall(c, x, base, 13, RED_WALL, GREY_TILE)


BESPOKE = {
    "changchun": [
        ("puppet-manchurian-palace-museum", draw_puppet_manchurian_palace_museum, 20),
        ("banruo-temple", draw_banruo_temple, 56),
        ("nanling-stadium", draw_nanling_stadium, 94),
        (
            "changchun-world-sculpture-park-museum",
            draw_changchun_world_sculpture_park_museum,
            130,
        ),
        ("changchun-confucius-temple", draw_changchun_confucius_temple, 162),
    ]
}
