"""Bespoke landmark portraits for shaoxing — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    STONE,
    arch_bridge,
    monument_column,
    museum_box,
    stadium_bowl,
)


def draw_lu_xun_memorial_hall(c, x, base):
    """Lu Xun Memorial Hall: civic museum — bold horizontal slab, slit windows,
    plinth."""
    museum_box(c, x, base, 16, STONE, GREY_TILE, "curve")


def draw_dayu_mausoleum(c, x, base):
    """Dayu Mausoleum: memorial tumulus — stepped stone monument."""
    monument_column(c, x, base, 8, star=False)


def draw_shaoxing_museum(c, x, base):
    """Shaoxing Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 19, STONE, GREY_TILE, "curve")


def draw_shaoxing_sports_center_stadium(c, x, base):
    """Shaoxing Sports Center Stadium: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 24, "partial")


def draw_bazi_bridge(c, x, base):
    """Bazi Bridge: multi-arched stone bridge over the water."""
    arch_bridge(c, x, base, 24, 3)


BESPOKE = {
    "shaoxing": [
        ("lu-xun-memorial-hall", draw_lu_xun_memorial_hall, 20),
        ("dayu-mausoleum", draw_dayu_mausoleum, 56),
        ("shaoxing-museum", draw_shaoxing_museum, 94),
        ("shaoxing-sports-center-stadium", draw_shaoxing_sports_center_stadium, 130),
        ("bazi-bridge", draw_bazi_bridge, 162),
    ]
}
