"""Bespoke landmark portraits for puyang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    ancient_town,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
    tower_block,
)


def draw_puyang_dragon_museum(c, x, base):
    """Puyang Dragon Museum: civic museum — bold horizontal slab, slit windows,
    plinth."""
    museum_box(c, x, base, 19, STONE, GREY_TILE, "curve")


def draw_qicheng_ruins(c, x, base):
    """Qicheng Ruins: ancient-town skyline — whitewashed walls, stepping dark tile
    roofs."""
    ancient_town(c, x, base, 18)


def draw_puyang_stadium(c, x, base):
    """Puyang Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 25, "full")


def draw_puyang_confucius_temple(c, x, base):
    """Puyang Confucius Temple: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 13, RED_WALL, GREY_TILE)


def draw_puyang_tower(c, x, base):
    """Puyang Tower: modern high-rise — glass curtain tower with mullion rhythm."""
    tower_block(c, x, base, 5, 18, rgb(140, 170, 200), crown="spike")


BESPOKE = {
    "puyang": [
        ("puyang-dragon-museum", draw_puyang_dragon_museum, 20),
        ("qicheng-ruins", draw_qicheng_ruins, 56),
        ("puyang-stadium", draw_puyang_stadium, 94),
        ("puyang-confucius-temple", draw_puyang_confucius_temple, 130),
        ("puyang-tower", draw_puyang_tower, 162),
    ]
}
