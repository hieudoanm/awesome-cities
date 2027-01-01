"""Bespoke landmark portraits for xi-an — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    INK,
    RED_WALL,
    TEMPLE_GREEN,
    city_wall,
    hip_roof,
    rgb,
)


def draw_big_wild_goose_pagoda(c, x, base):
    """Big Wild Goose Pagoda: the square brick tang-dynasty pagoda — seven chunky
    tiers, shallow eaves, austere rammed-brick mass."""
    brick = rgb(186, 148, 104)
    dark = rgb(146, 112, 76)
    w = 9
    y = base
    for _ in range(7):
        c.fill_rect(x - w // 2, y - 2, x + w // 2, y, brick)
        # shallow eave line
        c.fill_rect(x - w // 2 - 1, y - 2, x + w // 2 + 1, y - 2, dark)
        c.set(x, y - 1, INK)
        y -= 3
        w = max(3, w - 1)
    c.line(x, y, x, y - 1, dark)
    c.set(x, y - 2, GOLD)


def draw_xi_an_city_wall_gate(c, x, base):
    """Xi'an City Wall Gate: the massive ming wall — crenellated rampart and the
    three-eaved gatehouse astride the arch."""
    city_wall(c, x, base, 18, 6)


def draw_bell_tower_of_xi_an(c, x, base):
    """Bell Tower of Xi'an: the triple-eaved wooden tower on its square brick base
    with cross-arched openings, green glaze and gold finial."""
    brick = rgb(150, 128, 102)
    c.fill_rect(x - 5, base - 3, x + 5, base, brick)
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)
    # two wooden tiers with green hip roofs
    y = base - 3
    for w in (7, 5):
        c.fill_rect(x - w // 2, y - 2, x + w // 2, y, RED_WALL)
        hip_roof(c, x - w // 2 - 2, x + w // 2 + 2, y - 2, 2, TEMPLE_GREEN)
        y -= 4
    hip_roof(c, x - 2, x + 2, y + 1, 2, TEMPLE_GREEN)
    c.line(x, y, x, y - 1, INK)
    c.set(x, y - 2, GOLD)


def draw_drum_tower_of_xi_an(c, x, base):
    """Drum Tower of Xi'an: the long rectangular brick base with wide arch, broad
    double-eaved hall above, dark green roofs."""
    brick = rgb(150, 128, 102)
    c.fill_rect(x - 8, base - 3, x + 8, base, brick)
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)
    y = base - 3
    c.fill_rect(x - 7, y - 2, x + 7, y, RED_WALL)
    for cx in range(x - 6, x + 7, 2):
        c.set(cx, y - 1, rgb(238, 226, 200))
    hip_roof(c, x - 8, x + 8, y - 2, 2, TEMPLE_GREEN)
    hip_roof(c, x - 6, x + 6, y - 4, 2, TEMPLE_GREEN)
    c.set(x, y - 6, GOLD)


def draw_small_wild_goose_pagoda(c, x, base):
    """Small Wild Goose Pagoda: the slimmer sister — dense stack of small tiers
    with tight eaves, worn brick."""
    brick = rgb(176, 138, 96)
    dark = rgb(136, 102, 68)
    w = 7
    y = base
    for _ in range(9):
        c.fill_rect(x - w // 2, y - 1, x + w // 2, y, brick)
        c.fill_rect(x - w // 2 - 1, y - 1, x + w // 2 + 1, y - 1, dark)
        y -= 2
        w = max(3, w - 1)
    c.set(x, y - 1, GOLD)


BESPOKE = {
    "xi-an": [
        ("big-wild-goose-pagoda", draw_big_wild_goose_pagoda, 20),
        ("xi-an-city-wall-gate", draw_xi_an_city_wall_gate, 56),
        ("bell-tower-of-xi-an", draw_bell_tower_of_xi_an, 94),
        ("drum-tower-of-xi-an", draw_drum_tower_of_xi_an, 130),
        ("small-wild-goose-pagoda", draw_small_wild_goose_pagoda, 162),
    ]
}
