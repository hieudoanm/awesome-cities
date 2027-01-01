"""Bespoke landmark portraits for cixi — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    arch_bridge,
    church,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_cixi_museum(c, x, base):
    """Cixi Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 15, STONE, GREY_TILE, "pitch")


def draw_tongji_bridge(c, x, base):
    """Tongji Bridge: multi-arched stone bridge over the water."""
    arch_bridge(c, x, base, 24, 3)


def draw_ningbo_cixi_stadium(c, x, base):
    """Ningbo Cixi Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 25, "full")


def draw_cixi_temple(c, x, base):
    """Cixi Temple: chinese temple hall — columned body under a heavy hip roof with
    lifted eaves."""
    temple_hall(c, x, base, 13, RED_WALL, GREY_TILE)


def draw_cixi_catholic_church(c, x, base):
    """Cixi Catholic Church: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 11)


BESPOKE = {
    "cixi": [
        ("cixi-museum", draw_cixi_museum, 20),
        ("tongji-bridge", draw_tongji_bridge, 56),
        ("ningbo-cixi-stadium", draw_ningbo_cixi_stadium, 94),
        ("cixi-temple", draw_cixi_temple, 130),
        ("cixi-catholic-church", draw_cixi_catholic_church, 162),
    ]
}
