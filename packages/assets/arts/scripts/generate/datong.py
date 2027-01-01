"""Bespoke landmark portraits for datong — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    city_wall,
    cliff_buddha,
    hip_roof,
    rgb,
    temple_hall,
)


def draw_yungang_grottoes_buddha(c, x, base):
    """Yungang Grottoes Buddha: the great seated buddha of cave 20 — massive figure
    in the open cliff niche, attendants in side cells."""
    cliff_buddha(c, x, base, 18)


def draw_hanging_temple(c, x, base):
    """Hanging Temple: the monastery clamped to the cliff — timber halls perched on
    long stilt beams halfway up the rock face."""
    cliff = rgb(158, 130, 96)
    dark = rgb(118, 94, 66)
    # the cliff face behind
    c.fill_rect(x + 2, base - 16, x + 9, base, cliff)
    for dx in range(2, 9, 3):
        c.set(x + dx, base - 17, cliff)
    # stilt beams angling out of the rock
    for sx in range(x - 6, x + 3, 3):
        c.line(sx, base - 4, sx + 2, base - 8, dark)
    # timber halls hanging off the beams
    c.fill_rect(x - 7, base - 8, x + 2, base - 5, rgb(146, 102, 66))
    hip_roof(c, x - 8, x + 3, base - 8, 2, GREY_TILE, ridge=False)
    c.fill_rect(x - 4, base - 11, x + 1, base - 8, rgb(146, 102, 66))
    hip_roof(c, x - 5, x + 2, base - 11, 2, GREY_TILE, ridge=False)


def draw_datong_city_wall_gate(c, x, base):
    """Datong City Wall Gate: crenellated city wall section with arched gate tower."""
    city_wall(c, x, base, 17)


def draw_nine_dragon_wall_datong(c, x, base):
    """Nine Dragon Wall Datong: crenellated city wall section with arched gate tower."""
    city_wall(c, x, base, 16)


def draw_huayan_temple(c, x, base):
    """Huayan Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 13, RED_WALL, IMPERIAL_YELLOW)


BESPOKE = {
    "datong": [
        ("yungang-grottoes-buddha", draw_yungang_grottoes_buddha, 20),
        ("hanging-temple", draw_hanging_temple, 56),
        ("datong-city-wall-gate", draw_datong_city_wall_gate, 94),
        ("nine-dragon-wall-datong", draw_nine_dragon_wall_datong, 130),
        ("huayan-temple", draw_huayan_temple, 162),
    ]
}
