"""Bespoke landmark portraits for kaifeng — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    IMPERIAL_YELLOW,
    RED_WALL,
    TEMPLE_GREEN,
    city_wall,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_iron_pagoda_kaifeng(c, x, base):
    """Iron Pagoda: kaifeng's glazed brown-brick song pagoda — the 'iron' colored
    slim tower, thirteen dense tiers, glazed tile sheen."""
    iron = rgb(120, 84, 56)
    dark = rgb(88, 60, 38)
    w = 5
    y = base
    for t in range(11):
        c.fill_rect(x - w // 2, y - 1, x + w // 2, y, iron)
        c.fill_rect(x - w // 2 - 1, y - 1, x + w // 2 + 1, y - 1, dark)
        y -= 1
        if t % 2 == 0:
            y -= 1
    c.set(x, y - 1, GOLD)


def draw_dragon_pavilion_kaifeng(c, x, base):
    """Dragon Pavilion: kaifeng's palace pavilion on its tall marble terrace above
    pan and yang lakes — steep flanking stairs."""
    marble = rgb(228, 224, 214)
    # tall terrace with flanking stair hints
    c.fill_rect(x - 6, base - 4, x + 6, base, marble)
    c.line(x - 5, base - 1, x - 3, base - 4, rgb(190, 184, 172))
    c.line(x + 5, base - 1, x + 3, base - 4, rgb(190, 184, 172))
    temple_hall(c, x, base - 4, 8, RED_WALL, IMPERIAL_YELLOW, steps=False)


def draw_kaifeng_city_wall_gate(c, x, base):
    """Kaifeng City Wall Gate: crenellated city wall section with arched gate tower."""
    city_wall(c, x, base, 17)


def draw_xiangguo_temple(c, x, base):
    """Xiangguo Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 14, RED_WALL, TEMPLE_GREEN)


def draw_kaifeng_stadium(c, x, base):
    """Kaifeng Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 25, "full")


BESPOKE = {
    "kaifeng": [
        ("iron-pagoda-kaifeng", draw_iron_pagoda_kaifeng, 20),
        ("dragon-pavilion-kaifeng", draw_dragon_pavilion_kaifeng, 56),
        ("kaifeng-city-wall-gate", draw_kaifeng_city_wall_gate, 94),
        ("xiangguo-temple", draw_xiangguo_temple, 130),
        ("kaifeng-stadium", draw_kaifeng_stadium, 162),
    ]
}
