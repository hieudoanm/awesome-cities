"""Bespoke landmark portraits for yantai — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    lighthouse,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_penglai_pavilion(c, x, base):
    """Penglai Pavilion: the mirage pavilion of the northern sea — red halls and
    terraces on the cliff above the waves."""
    cliff = rgb(158, 138, 108)
    sea = rgb(60, 110, 155)
    c.fill_rect(x - 10, base - 1, x + 10, base, sea)
    c.fill_rect(x - 5, base - 3, x + 6, base - 1, cliff)
    temple_hall(c, x, base - 3, 8, RED_WALL, TEMPLE_GREEN, steps=False)


def draw_yantai_hill_lighthouse(c, x, base):
    """Yantai Hill Lighthouse: banded lighthouse on rocks by the sea."""
    lighthouse(c, x, base, 12)


def draw_nanshan_temple(c, x, base):
    """Nanshan Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 12, RED_WALL, TEMPLE_GREEN)


def draw_yantai_sports_park_stadium(c, x, base):
    """Yantai Sports Park Stadium: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 26, "full")


def draw_yantai_museum(c, x, base):
    """Yantai Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 16, STONE, GREY_TILE, "curve")


BESPOKE = {
    "yantai": [
        ("penglai-pavilion", draw_penglai_pavilion, 20),
        ("yantai-hill-lighthouse", draw_yantai_hill_lighthouse, 56),
        ("nanshan-temple", draw_nanshan_temple, 94),
        ("yantai-sports-park-stadium", draw_yantai_sports_park_stadium, 130),
        ("yantai-museum", draw_yantai_museum, 162),
    ]
}
