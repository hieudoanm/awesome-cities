"""Bespoke landmark portraits for yiwu — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    STONE,
    TEMPLE_GREEN,
    arch_bridge,
    church,
    mosque,
    museum_box,
    rgb,
    stadium_bowl,
)


def draw_yiwu_museum(c, x, base):
    """Yiwu Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 19, STONE, GREY_TILE, "curve")


def draw_yiwu_stadium(c, x, base):
    """Yiwu Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 29, "partial")


def draw_yiwu_mosque(c, x, base):
    """Yiwu Mosque: domed mosque with twin minarets."""
    mosque(c, x, base, TEMPLE_GREEN, 14)


def draw_yiwu_catholic_church(c, x, base):
    """Yiwu Catholic Church: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 10)


def draw_guyue_bridge(c, x, base):
    """Guyue Bridge: multi-arched stone bridge over the water."""
    arch_bridge(c, x, base, 24, 3)


BESPOKE = {
    "yiwu": [
        ("yiwu-museum", draw_yiwu_museum, 20),
        ("yiwu-stadium", draw_yiwu_stadium, 56),
        ("yiwu-mosque", draw_yiwu_mosque, 94),
        ("yiwu-catholic-church", draw_yiwu_catholic_church, 130),
        ("guyue-bridge", draw_guyue_bridge, 162),
    ]
}
