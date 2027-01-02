"""Bespoke landmark portraits for nanning — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    rgb,
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    cable_bridge,
    mosque,
    museum_box,
    pagoda,
    stadium_bowl,
)


def draw_nanning_bridge(c, x, base):
    """Nanning Bridge: modern cable-stayed bridge — towers, fan cables, low deck."""
    cable_bridge(c, x, base, 24, 15, cable_color=rgb(235, 235, 235))


def draw_guangxi_museum_of_nationalities(c, x, base):
    """Guangxi Museum of Nationalities: civic museum — bold horizontal slab, slit
    windows, plinth."""
    museum_box(c, x, base, 17, rgb(168, 164, 124), rgb(105, 113, 111), "curve")


def draw_nanning_mosque(c, x, base):
    """Nanning Mosque: domed mosque with twin minarets."""
    mosque(c, x, base, rgb(204, 166, 58), 16)


def draw_guangxi_sports_centre(c, x, base):
    """Guangxi Sports Centre: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 31, "full", shell=rgb(219, 205, 212), band=rgb(55, 105, 170))


def draw_yongjiang_pagoda(c, x, base):
    """Yongjiang Pagoda: multi-eaved pagoda — stacked storeys, flying roofs, finial
    mast."""
    pagoda(c, x, base, 4, 8, RED_WALL, GREY_TILE)


BESPOKE = {
    "nanning": [
        ("nanning-bridge", draw_nanning_bridge, 20),
        ("guangxi-museum-of-nationalities", draw_guangxi_museum_of_nationalities, 56),
        ("nanning-mosque", draw_nanning_mosque, 94),
        ("guangxi-sports-centre", draw_guangxi_sports_centre, 130),
        ("yongjiang-pagoda", draw_yongjiang_pagoda, 162),
    ]
}
