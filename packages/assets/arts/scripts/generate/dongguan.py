"""Bespoke landmark portraits for dongguan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    ancient_town,
    city_wall,
    museum_box,
    stadium_bowl,
    temple_hall,
)


def draw_keyuan_garden(c, x, base):
    """Keyuan Garden: heritage waterside scene — whitewashed walls, dark tiled roofs."""
    ancient_town(c, x, base, 16)


def draw_humen_fort(c, x, base):
    """Humen Fort: fortification — heavy crenellated rampart with gate."""
    city_wall(c, x, base, 15, 7)


def draw_opium_war_museum(c, x, base):
    """Opium War Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 15, STONE, GREY_TILE, "pitch")


def draw_dongguan_sports_centre(c, x, base):
    """Dongguan Sports Centre: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 26, "partial")


def draw_guanyin_temple(c, x, base):
    """Guanyin Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 11, RED_WALL, IMPERIAL_YELLOW)


BESPOKE = {
    "dongguan": [
        ("keyuan-garden", draw_keyuan_garden, 20),
        ("humen-fort", draw_humen_fort, 56),
        ("opium-war-museum", draw_opium_war_museum, 94),
        ("dongguan-sports-centre", draw_dongguan_sports_centre, 130),
        ("guanyin-temple", draw_guanyin_temple, 162),
    ]
}
