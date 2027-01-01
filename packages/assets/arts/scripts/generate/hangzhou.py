"""Bespoke landmark portraits for hangzhou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    GREY_TILE,
    IMPERIAL_YELLOW,
    INK,
    RED_WALL,
    cable_bridge,
    hip_roof,
    pagoda,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_leifeng_pagoda(c, x, base):
    """Leifeng Pagoda: the rebuilt copper-roofed octagonal pagoda on the south
    shore of West Lake — five dark bronze tiers over the ancient ruin case."""
    bronze = rgb(120, 90, 64)
    copper = rgb(150, 96, 56)
    w = 7
    y = base
    for _ in range(5):
        c.fill_rect(x - w // 2, y - 2, x + w // 2, y, bronze)
        c.set(x, y - 1, rgb(238, 200, 120))
        hip_roof(c, x - w // 2 - 2, x + w // 2 + 2, y - 2, 2, copper)
        y -= 4
        w = max(3, w - 1)
    c.line(x, y + 1, x, y - 2, INK)
    c.set(x, y - 3, GOLD)


def draw_lingyin_temple(c, x, base):
    """Lingyin Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 12, RED_WALL, IMPERIAL_YELLOW)


def draw_liuhe_pagoda(c, x, base):
    """Liuhe Pagoda: multi-eaved pagoda — stacked storeys, flying roofs, finial mast."""
    pagoda(c, x, base, 4, 7, RED_WALL, GREY_TILE)


def draw_west_lake_causeway_bridge(c, x, base):
    """West Lake Causeway Bridge: modern cable-stayed bridge — towers, fan cables,
    low deck."""
    cable_bridge(c, x, base, 26, 12)


def draw_hangzhou_olympic_stadium(c, x, base):
    """Hangzhou Olympic Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 27, "partial")


BESPOKE = {
    "hangzhou": [
        ("leifeng-pagoda", draw_leifeng_pagoda, 20),
        ("lingyin-temple", draw_lingyin_temple, 56),
        ("liuhe-pagoda", draw_liuhe_pagoda, 94),
        ("west-lake-causeway-bridge", draw_west_lake_causeway_bridge, 130),
        ("hangzhou-olympic-stadium", draw_hangzhou_olympic_stadium, 162),
    ]
}
