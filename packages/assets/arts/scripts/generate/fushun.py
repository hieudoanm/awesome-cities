"""Bespoke landmark portraits for fushun — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    STONE,
    TEMPLE_GREEN,
    mosque,
    museum_box,
    office_slab,
    rgb,
    stadium_bowl,
)


def draw_ring_of_life(c, x, base):
    """Ring of Life: civic slab block — regular window grid."""
    office_slab(c, x, base, 14, 8, rgb(210, 204, 194))


def draw_fushun_war_criminals_management_centre(c, x, base):
    """Fushun War Criminals Management Centre: civic slab block — regular window
    grid."""
    office_slab(c, x, base, 14, 8, rgb(210, 204, 194))


def draw_fushun_museum(c, x, base):
    """Fushun Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 18, STONE, GREY_TILE, "pitch")


def draw_fushun_stadium(c, x, base):
    """Fushun Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 25, "partial")


def draw_fushun_mosque(c, x, base):
    """Fushun Mosque: domed mosque with twin minarets."""
    mosque(c, x, base, TEMPLE_GREEN, 14)


BESPOKE = {
    "fushun": [
        ("ring-of-life", draw_ring_of_life, 20),
        (
            "fushun-war-criminals-management-centre",
            draw_fushun_war_criminals_management_centre,
            56,
        ),
        ("fushun-museum", draw_fushun_museum, 94),
        ("fushun-stadium", draw_fushun_stadium, 130),
        ("fushun-mosque", draw_fushun_mosque, 162),
    ]
}
