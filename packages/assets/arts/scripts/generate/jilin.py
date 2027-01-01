"""Bespoke landmark portraits for jilin — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    church,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_jilin_confucius_temple(c, x, base):
    """Jilin Confucius Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 13, RED_WALL, GREY_TILE)


def draw_beishan_temple(c, x, base):
    """Beishan Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 13, RED_WALL, IMPERIAL_YELLOW)


def draw_jilin_museum(c, x, base):
    """Jilin Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 14, STONE, GREY_TILE, "flat")


def draw_jilin_stadium(c, x, base):
    """Jilin Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 26, "partial")


def draw_jilin_catholic_church(c, x, base):
    """Jilin Catholic Church: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 10)


BESPOKE = {
    "jilin": [
        ("jilin-confucius-temple", draw_jilin_confucius_temple, 20),
        ("beishan-temple", draw_beishan_temple, 56),
        ("jilin-museum", draw_jilin_museum, 94),
        ("jilin-stadium", draw_jilin_stadium, 130),
        ("jilin-catholic-church", draw_jilin_catholic_church, 162),
    ]
}
