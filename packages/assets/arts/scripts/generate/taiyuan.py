"""Bespoke landmark portraits for taiyuan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    GREY_TILE,
    RED_WALL,
    TEMPLE_GREEN,
    church,
    gate_tower,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_twin_pagoda_temple_taiyuan(c, x, base):
    """Twin Pagoda Temple: taiyuan's emblem — the paired thirteen-story ming brick
    pagodas rising side by side."""
    brick = rgb(176, 140, 100)
    dark = rgb(136, 104, 70)
    for ox in (-4, 4):
        y = base
        for _ in range(7):
            c.fill_rect(x + ox - 1, y - 1, x + ox + 1, y, brick)
            c.fill_rect(x + ox - 2, y - 1, x + ox + 2, y - 1, dark)
            y -= 2
        c.set(x + ox, y - 1, GOLD)


def draw_jinci_temple(c, x, base):
    """Jinci Temple: taiyuan's sage mother hall — broad double-eaved hall with the
    flying bridge fish-pond terrace before it."""
    temple_hall(c, x, base, 14, RED_WALL, TEMPLE_GREEN)
    water = rgb(72, 116, 150)
    c.fill_rect(x - 7, base, x + 7, base, water)


def draw_taiyuan_cathedral(c, x, base):
    """Taiyuan Cathedral: gabled church nave with spire."""
    church(c, x, base, rgb(217, 214, 171), rgb(118, 116, 115), 10)


def draw_shanxi_stadium(c, x, base):
    """Shanxi Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 30, "partial", shell=rgb(212, 214, 206), band=rgb(120, 118, 126))


def draw_drum_tower_taiyuan(c, x, base):
    """Drum Tower Taiyuan: multi-tier tower on an arched brick base."""
    gate_tower(c, x, base, 10, 3, body=rgb(165, 69, 51), roof=rgb(103, 112, 103))


BESPOKE = {
    "taiyuan": [
        ("twin-pagoda-temple-taiyuan", draw_twin_pagoda_temple_taiyuan, 20),
        ("jinci-temple", draw_jinci_temple, 56),
        ("taiyuan-cathedral", draw_taiyuan_cathedral, 94),
        ("shanxi-stadium", draw_shanxi_stadium, 130),
        ("drum-tower-taiyuan", draw_drum_tower_taiyuan, 162),
    ]
}
