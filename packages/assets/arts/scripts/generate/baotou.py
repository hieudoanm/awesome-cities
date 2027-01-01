"""Bespoke landmark portraits for baotou — registered into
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


def draw_wudang_zhao_monastery(c, x, base):
    """Wudang Zhao Monastery: chinese temple hall — columned body under a heavy hip
    roof with lifted eaves."""
    temple_hall(c, x, base, 15, RED_WALL, IMPERIAL_YELLOW)


def draw_baotou_museum(c, x, base):
    """Baotou Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 14, STONE, GREY_TILE, "flat")


def draw_baotou_olympic_sports_center(c, x, base):
    """Baotou Olympic Sports Center: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 31, "partial")


def draw_nanhai_temple(c, x, base):
    """Nanhai Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 13, RED_WALL, IMPERIAL_YELLOW)


def draw_baotou_paradise_temple(c, x, base):
    """Baotou Paradise Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 12, RED_WALL, TEMPLE_GREEN)


BESPOKE = {
    "baotou": [
        ("wudang-zhao-monastery", draw_wudang_zhao_monastery, 20),
        ("baotou-museum", draw_baotou_museum, 56),
        ("baotou-olympic-sports-center", draw_baotou_olympic_sports_center, 94),
        ("nanhai-temple", draw_nanhai_temple, 130),
        ("baotou-paradise-temple", draw_baotou_paradise_temple, 162),
    ]
}
