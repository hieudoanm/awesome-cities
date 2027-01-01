"""Bespoke landmark portraits for zaozhuang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    ancient_town,
    museum_box,
    stadium_bowl,
    temple_hall,
)


def draw_taierzhuang_ancient_city(c, x, base):
    """Taierzhuang Ancient City: ancient-town skyline — whitewashed walls, stepping
    dark tile roofs."""
    ancient_town(c, x, base, 18)


def draw_zaozhuang_museum(c, x, base):
    """Zaozhuang Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 16, STONE, GREY_TILE, "curve")


def draw_zaozhuang_sports_center_stadium(c, x, base):
    """Zaozhuang Sports Center Stadium: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 24, "full")


def draw_baoduguang_temple(c, x, base):
    """Baoduguang Temple: chinese temple hall — columned body under a heavy hip
    roof with lifted eaves."""
    temple_hall(c, x, base, 11, RED_WALL, IMPERIAL_YELLOW)


def draw_qingtan_temple(c, x, base):
    """Qingtan Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 11, RED_WALL, TEMPLE_GREEN)


BESPOKE = {
    "zaozhuang": [
        ("taierzhuang-ancient-city", draw_taierzhuang_ancient_city, 20),
        ("zaozhuang-museum", draw_zaozhuang_museum, 56),
        ("zaozhuang-sports-center-stadium", draw_zaozhuang_sports_center_stadium, 94),
        ("baoduguang-temple", draw_baoduguang_temple, 130),
        ("qingtan-temple", draw_qingtan_temple, 162),
    ]
}
