"""Bespoke landmark portraits for huai-an — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    ancient_town,
    museum_box,
    stadium_bowl,
    temple_hall,
)


def draw_ciyun_temple_huai_an(c, x, base):
    """Ciyun Temple (Huai'an): chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 11, RED_WALL, TEMPLE_GREEN)


def draw_qing_yan_garden(c, x, base):
    """Qing Yan Garden: heritage waterside scene — whitewashed walls, dark tiled
    roofs."""
    ancient_town(c, x, base, 16)


def draw_huai_an_museum(c, x, base):
    """Huai'an Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 17, STONE, GREY_TILE, "flat")


def draw_huai_an_stadium(c, x, base):
    """Huai'an Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 25, "partial")


def draw_zhou_enlai_memorial_hall(c, x, base):
    """Zhou Enlai Memorial Hall: civic museum — bold horizontal slab, slit windows,
    plinth."""
    museum_box(c, x, base, 19, STONE, GREY_TILE, "curve")


BESPOKE = {
    "huai-an": [
        ("ciyun-temple-huai-an", draw_ciyun_temple_huai_an, 20),
        ("qing-yan-garden", draw_qing_yan_garden, 56),
        ("huai-an-museum", draw_huai_an_museum, 94),
        ("huai-an-stadium", draw_huai_an_stadium, 130),
        ("zhou-enlai-memorial-hall", draw_zhou_enlai_memorial_hall, 162),
    ]
}
