"""Bespoke landmark portraits for gwangju — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    church,
    rgb,
    stadium_bowl,
    temple_hall,
    tower_block,
)


def draw_gwangju_world_cup_stadium(c, x, base):
    """Gwangju World Cup Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 24, "partial")


def draw_mudeungsan_tower(c, x, base):
    """Mudeungsan Tower: modern high-rise — glass curtain tower with mullion rhythm."""
    tower_block(c, x, base, 4, 17, rgb(140, 170, 200), crown="spike")


def draw_gwangju_cathedral(c, x, base):
    """Gwangju Cathedral: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 10)


def draw_may_18_memorial_tower(c, x, base):
    """May 18 Memorial Tower: modern high-rise — glass curtain tower with mullion
    rhythm."""
    tower_block(c, x, base, 6, 19, rgb(140, 170, 200), crown="spike")


def draw_wonhyosa_temple(c, x, base):
    """Wonhyosa Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 14, RED_WALL, GREY_TILE)


BESPOKE = {
    "gwangju": [
        ("gwangju-world-cup-stadium", draw_gwangju_world_cup_stadium, 20),
        ("mudeungsan-tower", draw_mudeungsan_tower, 56),
        ("gwangju-cathedral", draw_gwangju_cathedral, 94),
        ("may-18-memorial-tower", draw_may_18_memorial_tower, 130),
        ("wonhyosa-temple", draw_wonhyosa_temple, 162),
    ]
}
