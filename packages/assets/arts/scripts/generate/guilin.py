"""Bespoke landmark portraits for guilin — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    GREY_TILE,
    RED_WALL,
    TEMPLE_GREEN,
    city_wall,
    hip_roof,
    pagoda,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_sun_and_moon_pagodas(c, x, base):
    """Sun and Moon Pagodas: the twin pagodas rising from Shan lake — the golden
    sun tower and the silver moon tower on the water."""
    water = rgb(72, 116, 150)
    c.fill_rect(x - 11, base - 1, x + 11, base, water)
    # sun — golden, taller
    gold_body = rgb(190, 150, 72)
    y = base - 1
    for _ in range(4):
        c.fill_rect(x - 7, y - 1, x - 3, y, gold_body)
        hip_roof(c, x - 8, x - 2, y - 1, 1, rgb(214, 172, 60), ridge=False)
        y -= 3
    c.set(x - 5, y - 1, GOLD)
    # moon — silver, shorter
    silver = rgb(200, 204, 210)
    y = base - 1
    for _ in range(3):
        c.fill_rect(x + 2, y - 1, x + 5, y, silver)
        hip_roof(c, x + 1, x + 6, y - 1, 1, GREY_TILE, ridge=False)
        y -= 3
    c.set(x + 3, y - 1, GOLD)


def draw_elephant_trunk_hill(c, x, base):
    """Elephant Trunk Hill: the karst arch dipping into the Li river — the elephant
    drinking, trunk forming the moon-water arch, pagoda on its back."""
    karst = rgb(104, 130, 88)
    dark = rgb(76, 100, 64)
    water = rgb(72, 116, 150)
    c.fill_rect(x - 9, base - 1, x + 9, base, water)
    # elephant body mass
    c.fill_rect(x - 5, base - 6, x + 4, base - 1, karst)
    c.set(x - 5, base - 7, karst)
    c.set(x - 4, base - 7, karst)
    # trunk curving down to the water — the arch cutout
    c.fill_rect(x + 4, base - 4, x + 6, base - 1, karst)
    c.fill_rect(x + 4, base - 2, x + 4, base - 1, water)
    # foliage flecks + back pagoda
    for fx, fy in ((x - 3, base - 6), (x, base - 7), (x + 2, base - 6)):
        c.set(fx, fy, dark)
    pagoda(c, x - 2, base - 6, 2, 4, RED_WALL, GREY_TILE)


def draw_jingjiang_palace_gate(c, x, base):
    """Jingjiang Palace Gate: crenellated city wall section with arched gate tower."""
    city_wall(c, x, base, 17, height=7)


def draw_guilin_stadium(c, x, base):
    """Guilin Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 27, "partial", shell=rgb(203, 203, 213), band=rgb(55, 105, 170))


def draw_fubo_hill_pavilion(c, x, base):
    """Fubo Hill Pavilion: open pavilion form — compact columned hall under a tiled
    hip roof."""
    temple_hall(c, x, base, 7, RED_WALL, TEMPLE_GREEN, roof_rise=2)


BESPOKE = {
    "guilin": [
        ("sun-and-moon-pagodas", draw_sun_and_moon_pagodas, 20),
        ("elephant-trunk-hill", draw_elephant_trunk_hill, 56),
        ("jingjiang-palace-gate", draw_jingjiang_palace_gate, 94),
        ("guilin-stadium", draw_guilin_stadium, 130),
        ("fubo-hill-pavilion", draw_fubo_hill_pavilion, 162),
    ]
}
