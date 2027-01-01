"""Bespoke landmark portraits for baoji — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    museum_box,
    stadium_bowl,
    temple_hall,
)


def draw_famen_temple(c, x, base):
    """Famen Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 12, RED_WALL, TEMPLE_GREEN)


def draw_baoji_bronze_ware_museum(c, x, base):
    """Baoji Bronze Ware Museum: civic museum — bold horizontal slab, slit windows,
    plinth."""
    museum_box(c, x, base, 17, STONE, GREY_TILE, "flat")


def draw_baoji_stadium(c, x, base):
    """Baoji Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 24, "full")


def draw_baoji_confucius_temple(c, x, base):
    """Baoji Confucius Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 12, RED_WALL, GREY_TILE)


def draw_jintai_temple(c, x, base):
    """Jintai Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 12, RED_WALL, IMPERIAL_YELLOW)


BESPOKE = {
    "baoji": [
        ("famen-temple", draw_famen_temple, 20),
        ("baoji-bronze-ware-museum", draw_baoji_bronze_ware_museum, 56),
        ("baoji-stadium", draw_baoji_stadium, 94),
        ("baoji-confucius-temple", draw_baoji_confucius_temple, 130),
        ("jintai-temple", draw_jintai_temple, 162),
    ]
}
