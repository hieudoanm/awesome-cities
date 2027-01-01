"""Bespoke landmark portraits for urumqi — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    RED_WALL,
    TEMPLE_GREEN,
    monument_column,
    mosque,
    pagoda,
    rgb,
    stadium_bowl,
    tower_block,
)


def draw_grand_bazaar_urumqi_tower(c, x, base):
    """Grand Bazaar Urumqi Tower: modern high-rise — glass curtain tower with
    mullion rhythm."""
    tower_block(c, x, base, 6, 16, rgb(140, 170, 200), crown="spike")


def draw_red_hill_pagoda_urumqi(c, x, base):
    """Red Hill Pagoda Urumqi: multi-eaved pagoda — stacked storeys, flying roofs,
    finial mast."""
    pagoda(c, x, base, 4, 7, RED_WALL, TEMPLE_GREEN)


def draw_shaanxi_grand_mosque_urumqi(c, x, base):
    """Shaanxi Grand Mosque Urumqi: domed mosque with twin minarets."""
    mosque(c, x, base, TEMPLE_GREEN, 14)


def draw_xinjiang_sports_centre(c, x, base):
    """Xinjiang Sports Centre: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 30, "full")


def draw_peoples_monument_urumqi(c, x, base):
    """Peoples Monument Urumqi: memorial column on a stepped plinth."""
    monument_column(c, x, base, 14)


BESPOKE = {
    "urumqi": [
        ("grand-bazaar-urumqi-tower", draw_grand_bazaar_urumqi_tower, 20),
        ("red-hill-pagoda-urumqi", draw_red_hill_pagoda_urumqi, 56),
        ("shaanxi-grand-mosque-urumqi", draw_shaanxi_grand_mosque_urumqi, 94),
        ("xinjiang-sports-centre", draw_xinjiang_sports_centre, 130),
        ("peoples-monument-urumqi", draw_peoples_monument_urumqi, 162),
    ]
}
