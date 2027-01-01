"""Bespoke landmark portraits for zunyi — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    INK,
    RED_WALL,
    city_wall,
    hip_roof,
    monument_column,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_zunyi_conference_hall(c, x, base):
    """Zunyi Conference Hall: the brick-and-timber house of the turning point —
    two-story grey-brick arcade with chinese roof."""
    brick = rgb(160, 148, 130)
    dark = rgb(122, 110, 94)
    c.fill_rect(x - 7, base - 6, x + 7, base, brick)
    for wx in range(x - 5, x + 6, 3):
        c.fill_rect(wx, base - 5, wx + 1, base - 3, INK)
        c.fill_rect(wx, base - 2, wx + 1, base, INK)
    c.line(x - 7, base - 3, x + 7, base - 3, dark)
    hip_roof(c, x - 8, x + 8, base - 6, 2, GREY_TILE)


def draw_xiangshan_temple_zunyi(c, x, base):
    """Xiangshan Temple Zunyi: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 13, RED_WALL, GREY_TILE)


def draw_zunyi_city_wall_gate(c, x, base):
    """Zunyi City Wall Gate: crenellated city wall section with arched gate tower."""
    city_wall(c, x, base, 17)


def draw_zunyi_stadium(c, x, base):
    """Zunyi Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 31, "partial")


def draw_phoenix_hill_monument_zunyi(c, x, base):
    """Phoenix Hill Monument Zunyi: memorial column on a stepped plinth."""
    monument_column(c, x, base, 11)


BESPOKE = {
    "zunyi": [
        ("zunyi-conference-hall", draw_zunyi_conference_hall, 20),
        ("xiangshan-temple-zunyi", draw_xiangshan_temple_zunyi, 56),
        ("zunyi-city-wall-gate", draw_zunyi_city_wall_gate, 94),
        ("zunyi-stadium", draw_zunyi_stadium, 130),
        ("phoenix-hill-monument-zunyi", draw_phoenix_hill_monument_zunyi, 162),
    ]
}
