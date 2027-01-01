"""Bespoke landmark portraits for changzhou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    GREY_TILE,
    IMPERIAL_YELLOW,
    INK,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    hip_roof,
    museum_box,
    stadium_bowl,
    temple_hall,
)


def draw_tianning_pagoda(c, x, base):
    """Tianning Pagoda: the world's tallest pagoda — thirteen dense tiers of ornate
    eaves tapering to the golden finial, red pillars between."""
    w = 8
    y = base
    for _ in range(9):
        c.fill_rect(x - w // 2, y - 1, x + w // 2, y, RED_WALL)
        hip_roof(
            c, x - w // 2 - 1, x + w // 2 + 1, y - 1, 1, IMPERIAL_YELLOW, ridge=False
        )
        y -= 2
        w = max(2, w - 1)
    c.line(x, y, x, y - 2, INK)
    c.set(x, y - 3, GOLD)


def draw_tianning_temple(c, x, base):
    """Tianning Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 11, RED_WALL, TEMPLE_GREEN)


def draw_changzhou_museum(c, x, base):
    """Changzhou Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 19, STONE, GREY_TILE, "curve")


def draw_changzhou_olympic_sports_centre(c, x, base):
    """Changzhou Olympic Sports Centre: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 28, "partial")


def draw_hongmei_pavilion(c, x, base):
    """Hongmei Pavilion: open pavilion form — compact columned hall under a tiled
    hip roof."""
    temple_hall(c, x, base, 7, RED_WALL, GREY_TILE, roof_rise=2)


BESPOKE = {
    "changzhou": [
        ("tianning-pagoda", draw_tianning_pagoda, 20),
        ("tianning-temple", draw_tianning_temple, 56),
        ("changzhou-museum", draw_changzhou_museum, 94),
        ("changzhou-olympic-sports-centre", draw_changzhou_olympic_sports_centre, 130),
        ("hongmei-pavilion", draw_hongmei_pavilion, 162),
    ]
}
