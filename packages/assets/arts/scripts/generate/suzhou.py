"""Bespoke landmark portraits for suzhou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    IMPERIAL_YELLOW,
    INK,
    RED_WALL,
    city_wall,
    hip_roof,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_humble_administrator_garden_pavilion(c, x, base):
    """Humble Administrator Garden Pavilion: open pavilion form — compact columned
    hall under a tiled hip roof."""
    temple_hall(c, x, base, 7, RED_WALL, IMPERIAL_YELLOW, roof_rise=2)


def draw_north_temple_pagoda(c, x, base):
    """North Temple Pagoda (Beisi Ta): suzhou's tallest — the nine-story octagonal
    brick pagoda with wooden eave galleries at every tier."""
    brick = rgb(190, 150, 108)
    timber = rgb(120, 88, 58)
    w = 6
    y = base
    for _ in range(7):
        c.fill_rect(x - w // 2, y - 2, x + w // 2, y, brick)
        c.set(x, y - 1, INK)
        hip_roof(c, x - w // 2 - 1, x + w // 2 + 1, y - 2, 1, timber, ridge=False)
        y -= 3
        w = max(2, w - 1)
    c.line(x, y, x, y - 2, INK)
    c.set(x, y - 3, GOLD)


def draw_panmen_gate_suzhou(c, x, base):
    """Panmen Gate Suzhou: crenellated city wall section with arched gate tower."""
    city_wall(c, x, base, 19)


def draw_tiger_hill_pagoda(c, x, base):
    """Tiger Hill Pagoda: suzhou's leaning yunyan pagoda — the brick tower tilting
    visibly off-vertical, worn song-dynasty masonry."""
    brick = rgb(176, 140, 100)
    dark = rgb(136, 104, 70)
    # lean: each tier shifts slightly right
    w = 5
    y = base
    for t in range(7):
        shift = t // 2
        c.fill_rect(x - w // 2 + shift, y - 1, x + w // 2 + shift, y, brick)
        c.fill_rect(x - w // 2 + shift - 1, y - 1, x + w // 2 + shift + 1, y - 1, dark)
        y -= 2
        w = max(2, w - 1)
    c.set(x + 3, y - 1, INK)


def draw_suzhou_olympic_sports_centre(c, x, base):
    """Suzhou Olympic Sports Centre: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 27, "partial")


BESPOKE = {
    "suzhou": [
        (
            "humble-administrator-garden-pavilion",
            draw_humble_administrator_garden_pavilion,
            20,
        ),
        ("north-temple-pagoda", draw_north_temple_pagoda, 56),
        ("panmen-gate-suzhou", draw_panmen_gate_suzhou, 94),
        ("tiger-hill-pagoda", draw_tiger_hill_pagoda, 130),
        ("suzhou-olympic-sports-centre", draw_suzhou_olympic_sports_centre, 162),
    ]
}
