"""Bespoke landmark portraits for baoding — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    museum_box,
    office_slab,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_ancient_lotus_pond(c, x, base):
    """Ancient Lotus Pond: civic slab block — regular window grid."""
    office_slab(c, x, base, 14, 8, rgb(210, 204, 194))


def draw_zhili_governor_office(c, x, base):
    """Zhili Governor Office: civic slab block — regular window grid."""
    office_slab(c, x, base, 14, 8, rgb(210, 204, 194))


def draw_baoding_people_s_stadium(c, x, base):
    """Baoding People's Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 25, "partial")


def draw_daci_temple(c, x, base):
    """Daci Temple: chinese temple hall — columned body under a heavy hip roof with
    lifted eaves."""
    temple_hall(c, x, base, 11, RED_WALL, IMPERIAL_YELLOW)


def draw_baoding_museum(c, x, base):
    """Baoding Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 16, STONE, GREY_TILE, "curve")


BESPOKE = {
    "baoding": [
        ("ancient-lotus-pond", draw_ancient_lotus_pond, 20),
        ("zhili-governor-office", draw_zhili_governor_office, 56),
        ("baoding-people-s-stadium", draw_baoding_people_s_stadium, 94),
        ("daci-temple", draw_daci_temple, 130),
        ("baoding-museum", draw_baoding_museum, 162),
    ]
}
