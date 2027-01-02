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
    """Humble Administrator's Garden pavilion: a light open waterside
    ting — slim columns, low rail, broad flying tile roof over the pond."""
    water = rgb(72, 118, 150)
    wood = rgb(140, 82, 52)
    roof = rgb(82, 88, 84)
    c.fill_rect(x - 9, base - 1, x + 9, base, water)
    c.line(x - 6, base - 2, x + 6, base - 2, rgb(196, 188, 170))
    for px in (x - 4, x - 1, x + 2, x + 5):
        c.line(px, base - 2, px, base - 6, wood)
    c.line(x - 4, base - 4, x + 5, base - 4, rgb(178, 150, 112))
    c.fill_poly([(x - 7, base - 6), (x, base - 10), (x + 8, base - 6), (x + 6, base - 5), (x - 6, base - 5)], roof)
    c.set(x - 7, base - 7, roof)
    c.set(x + 8, base - 7, roof)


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
    """Panmen Gate: Suzhou's surviving water-and-land gate — brick wall
    and tower with a second low water arch opening onto the canal."""
    city_wall(c, x, base, 19, height=7)
    # the water gate: canal-blue arch beside the land passage
    water = rgb(72, 116, 150)
    c.fill_rect(x + 5, base - 2, x + 8, base, water)
    c.line(x + 5, base - 3, x + 8, base - 3, rgb(116, 98, 78))
    c.line(x - 10, base, x + 10, base, rgb(72, 116, 150))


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
    stadium_bowl(c, x, base, 29, "full", shell=rgb(214, 199, 209), band=rgb(190, 60, 50))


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
