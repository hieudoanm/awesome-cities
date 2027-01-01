"""Bespoke landmark portraits for zibo — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    ancient_town,
    museum_box,
    stadium_bowl,
    temple_hall,
)


def draw_zibo_ceramic_museum(c, x, base):
    """Zibo Ceramic Museum: civic museum — bold horizontal slab, slit windows,
    plinth."""
    museum_box(c, x, base, 14, STONE, GREY_TILE, "flat")


def draw_qi_kingdom_museum(c, x, base):
    """Qi Kingdom Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 16, STONE, GREY_TILE, "curve")


def draw_zibo_sports_center_stadium(c, x, base):
    """Zibo Sports Center Stadium: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 25, "partial")


def draw_zhoucun_ancient_city(c, x, base):
    """Zhoucun Ancient City: ancient-town skyline — whitewashed walls, stepping
    dark tile roofs."""
    ancient_town(c, x, base, 18)


def draw_liaozhai_temple(c, x, base):
    """Liaozhai Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 11, RED_WALL, IMPERIAL_YELLOW)


BESPOKE = {
    "zibo": [
        ("zibo-ceramic-museum", draw_zibo_ceramic_museum, 20),
        ("qi-kingdom-museum", draw_qi_kingdom_museum, 56),
        ("zibo-sports-center-stadium", draw_zibo_sports_center_stadium, 94),
        ("zhoucun-ancient-city", draw_zhoucun_ancient_city, 130),
        ("liaozhai-temple", draw_liaozhai_temple, 162),
    ]
}
