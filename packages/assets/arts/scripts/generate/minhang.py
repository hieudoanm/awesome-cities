"""Bespoke landmark portraits for minhang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    ancient_town,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
    tower_block,
)


def draw_qibao_ancient_town(c, x, base):
    """Qibao Ancient Town: ancient-town skyline — whitewashed walls, stepping dark
    tile roofs."""
    ancient_town(c, x, base, 18)


def draw_minhang_museum(c, x, base):
    """Minhang Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 19, STONE, GREY_TILE, "curve")


def draw_minhang_sports_center_stadium(c, x, base):
    """Minhang Sports Center Stadium: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 29, "partial")


def draw_longhua_temple_minhang(c, x, base):
    """Longhua Temple Minhang: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 11, RED_WALL, TEMPLE_GREEN)


def draw_minhang_cultural_square_tower(c, x, base):
    """Minhang Cultural Square Tower: modern high-rise — glass curtain tower with
    mullion rhythm."""
    tower_block(c, x, base, 4, 14, rgb(140, 170, 200), crown="spike")


BESPOKE = {
    "minhang": [
        ("qibao-ancient-town", draw_qibao_ancient_town, 20),
        ("minhang-museum", draw_minhang_museum, 56),
        ("minhang-sports-center-stadium", draw_minhang_sports_center_stadium, 94),
        ("longhua-temple-minhang", draw_longhua_temple_minhang, 130),
        ("minhang-cultural-square-tower", draw_minhang_cultural_square_tower, 162),
    ]
}
