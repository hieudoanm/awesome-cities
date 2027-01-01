"""Bespoke landmark portraits for daegu — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    church,
    city_wall,
    office_slab,
    rgb,
    stadium_bowl,
    tv_tower,
)


def draw_daegu_83_tower(c, x, base):
    """Daegu 83 Tower: the e-world needle — european bell-form observation crown
    over the slim shaft."""
    tv_tower(c, x, base, 16, rgb(196, 190, 180))


def draw_donghwasa(c, x, base):
    """Donghwasa: civic slab block — regular window grid."""
    office_slab(c, x, base, 14, 8, rgb(210, 204, 194))


def draw_daegu_world_cup_stadium(c, x, base):
    """Daegu World Cup Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 29, "full")


def draw_seomun_market_gate(c, x, base):
    """Seomun Market Gate: crenellated city wall section with arched gate tower."""
    city_wall(c, x, base, 18)


def draw_daegu_cathedral(c, x, base):
    """Daegu Cathedral: gabled church nave with spire."""
    church(c, x, base, rgb(216, 200, 170), GREY_TILE, 13)


BESPOKE = {
    "daegu": [
        ("daegu-83-tower", draw_daegu_83_tower, 20),
        ("donghwasa", draw_donghwasa, 56),
        ("daegu-world-cup-stadium", draw_daegu_world_cup_stadium, 94),
        ("seomun-market-gate", draw_seomun_market_gate, 130),
        ("daegu-cathedral", draw_daegu_cathedral, 162),
    ]
}
