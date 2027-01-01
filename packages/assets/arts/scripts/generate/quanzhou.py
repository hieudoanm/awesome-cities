"""Bespoke landmark portraits for quanzhou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    arch_bridge,
    mosque,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_kaiyuan_temple_quanzhou(c, x, base):
    """Kaiyuan Temple Quanzhou: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 14, RED_WALL, GREY_TILE)


def draw_qingjing_mosque(c, x, base):
    """Qingjing Mosque: domed mosque with twin minarets."""
    mosque(c, x, base, rgb(80, 130, 170), 14)


def draw_luoyang_bridge(c, x, base):
    """Luoyang Bridge: multi-arched stone bridge over the water."""
    arch_bridge(c, x, base, 24, 3)


def draw_quanzhou_museum(c, x, base):
    """Quanzhou Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 17, STONE, GREY_TILE, "flat")


def draw_quanzhou_stadium(c, x, base):
    """Quanzhou Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 28, "partial")


BESPOKE = {
    "quanzhou": [
        ("kaiyuan-temple-quanzhou", draw_kaiyuan_temple_quanzhou, 20),
        ("qingjing-mosque", draw_qingjing_mosque, 56),
        ("luoyang-bridge", draw_luoyang_bridge, 94),
        ("quanzhou-museum", draw_quanzhou_museum, 130),
        ("quanzhou-stadium", draw_quanzhou_stadium, 162),
    ]
}
