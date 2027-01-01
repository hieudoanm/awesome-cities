"""Bespoke landmark portraits for ordos — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    grand_theatre,
    monument_column,
    museum_box,
    stadium_bowl,
    temple_hall,
)


def draw_ordos_museum(c, x, base):
    """Ordos Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 15, STONE, GREY_TILE, "pitch")


def draw_genghis_khan_mausoleum(c, x, base):
    """Genghis Khan Mausoleum: memorial tumulus — stepped stone monument."""
    monument_column(c, x, base, 8, star=False)


def draw_ordos_sports_center_stadium(c, x, base):
    """Ordos Sports Center Stadium: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 27, "partial")


def draw_ordos_grand_theatre(c, x, base):
    """Ordos Grand Theatre: grand theatre — sweeping curved shell form."""
    grand_theatre(c, x, base, 18)


def draw_zhungeer_temple(c, x, base):
    """Zhungeer Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 15, RED_WALL, IMPERIAL_YELLOW)


BESPOKE = {
    "ordos": [
        ("ordos-museum", draw_ordos_museum, 20),
        ("genghis-khan-mausoleum", draw_genghis_khan_mausoleum, 56),
        ("ordos-sports-center-stadium", draw_ordos_sports_center_stadium, 94),
        ("ordos-grand-theatre", draw_ordos_grand_theatre, 130),
        ("zhungeer-temple", draw_zhungeer_temple, 162),
    ]
}
