"""Bespoke landmark portraits for changshu — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    church,
    monument_column,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_xingfu_temple_changshu(c, x, base):
    """Xingfu Temple (Changshu): chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 15, RED_WALL, TEMPLE_GREEN)


def draw_changshu_museum(c, x, base):
    """Changshu Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 18, STONE, GREY_TILE, "pitch")


def draw_changshu_christian_church(c, x, base):
    """Changshu Christian Church: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 11)


def draw_tomb_of_yanzi(c, x, base):
    """Tomb of Yanzi: memorial tumulus — stepped stone monument."""
    monument_column(c, x, base, 8, star=False)


def draw_changshu_stadium(c, x, base):
    """Changshu Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 27, "full")


BESPOKE = {
    "changshu": [
        ("xingfu-temple-changshu", draw_xingfu_temple_changshu, 20),
        ("changshu-museum", draw_changshu_museum, 56),
        ("changshu-christian-church", draw_changshu_christian_church, 94),
        ("tomb-of-yanzi", draw_tomb_of_yanzi, 130),
        ("changshu-stadium", draw_changshu_stadium, 162),
    ]
}
