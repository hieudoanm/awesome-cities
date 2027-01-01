"""Bespoke landmark portraits for daejeon — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    STONE,
    church,
    city_wall,
    museum_box,
    rgb,
    stadium_bowl,
    tower_block,
)


def draw_expo_tower(c, x, base):
    """Expo Tower: modern high-rise — glass curtain tower with mullion rhythm."""
    tower_block(c, x, base, 5, 18, rgb(140, 170, 200), crown="spike")


def draw_daejeon_world_cup_stadium(c, x, base):
    """Daejeon World Cup Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 27, "partial")


def draw_bomunsan_fortress(c, x, base):
    """Bomunsan Fortress: fortification — heavy crenellated rampart with gate."""
    city_wall(c, x, base, 15, 7)


def draw_daejeon_cathedral(c, x, base):
    """Daejeon Cathedral: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 13)


def draw_daejeon_museum_of_art(c, x, base):
    """Daejeon Museum of Art: civic museum — bold horizontal slab, slit windows,
    plinth."""
    museum_box(c, x, base, 17, STONE, GREY_TILE, "flat")


BESPOKE = {
    "daejeon": [
        ("expo-tower", draw_expo_tower, 20),
        ("daejeon-world-cup-stadium", draw_daejeon_world_cup_stadium, 56),
        ("bomunsan-fortress", draw_bomunsan_fortress, 94),
        ("daejeon-cathedral", draw_daejeon_cathedral, 130),
        ("daejeon-museum-of-art", draw_daejeon_museum_of_art, 162),
    ]
}
