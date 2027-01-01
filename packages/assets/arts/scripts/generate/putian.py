"""Bespoke landmark portraits for putian — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    gate_tower,
    museum_box,
    stadium_bowl,
    temple_hall,
)


def draw_meizhou_mazu_temple(c, x, base):
    """Meizhou Mazu Temple: chinese temple hall — columned body under a heavy hip
    roof with lifted eaves."""
    temple_hall(c, x, base, 11, RED_WALL, TEMPLE_GREEN)


def draw_putian_museum(c, x, base):
    """Putian Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 19, STONE, GREY_TILE, "curve")


def draw_putian_sports_center_stadium(c, x, base):
    """Putian Sports Center Stadium: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 28, "partial")


def draw_guanghua_temple(c, x, base):
    """Guanghua Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 12, RED_WALL, IMPERIAL_YELLOW)


def draw_putian_bell_tower(c, x, base):
    """Putian Bell Tower: multi-tier tower on an arched brick base."""
    gate_tower(c, x, base, 8, 2)


BESPOKE = {
    "putian": [
        ("meizhou-mazu-temple", draw_meizhou_mazu_temple, 20),
        ("putian-museum", draw_putian_museum, 56),
        ("putian-sports-center-stadium", draw_putian_sports_center_stadium, 94),
        ("guanghua-temple", draw_guanghua_temple, 130),
        ("putian-bell-tower", draw_putian_bell_tower, 162),
    ]
}
