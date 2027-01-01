"""Bespoke landmark portraits for zhanjiang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    cable_bridge,
    church,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_zhanjiang_bay_bridge(c, x, base):
    """Zhanjiang Bay Bridge: modern cable-stayed bridge — towers, fan cables, low
    deck."""
    cable_bridge(c, x, base, 26, 12)


def draw_south_china_sea_fleet_military_history_museum(c, x, base):
    """South China Sea Fleet Military History Museum: civic museum — bold
    horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 17, STONE, GREY_TILE, "flat")


def draw_zhanjiang_stadium(c, x, base):
    """Zhanjiang Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 29, "partial")


def draw_zhanjiang_catholic_church(c, x, base):
    """Zhanjiang Catholic Church: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 10)


def draw_zhanjiang_confucius_temple(c, x, base):
    """Zhanjiang Confucius Temple: chinese temple hall — columned body under a
    heavy hip roof with lifted eaves."""
    temple_hall(c, x, base, 14, RED_WALL, GREY_TILE)


BESPOKE = {
    "zhanjiang": [
        ("zhanjiang-bay-bridge", draw_zhanjiang_bay_bridge, 20),
        (
            "south-china-sea-fleet-military-history-museum",
            draw_south_china_sea_fleet_military_history_museum,
            56,
        ),
        ("zhanjiang-stadium", draw_zhanjiang_stadium, 94),
        ("zhanjiang-catholic-church", draw_zhanjiang_catholic_church, 130),
        ("zhanjiang-confucius-temple", draw_zhanjiang_confucius_temple, 162),
    ]
}
