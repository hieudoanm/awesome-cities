"""Bespoke landmark portraits for haikou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    cable_bridge,
    gate_tower,
    monument_column,
    stadium_bowl,
    temple_hall,
)


def draw_haikou_clock_tower(c, x, base):
    """Haikou Clock Tower: multi-tier tower on an arched brick base."""
    gate_tower(c, x, base, 8, 2)


def draw_five_officials_temple(c, x, base):
    """Five Officials Temple: chinese temple hall — columned body under a heavy hip
    roof with lifted eaves."""
    temple_hall(c, x, base, 14, RED_WALL, GREY_TILE)


def draw_hairui_tomb(c, x, base):
    """Hairui Tomb: memorial tumulus — stepped stone monument."""
    monument_column(c, x, base, 8, star=False)


def draw_hainan_stadium(c, x, base):
    """Hainan Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 28, "full")


def draw_haikou_century_bridge(c, x, base):
    """Haikou Century Bridge: modern cable-stayed bridge — towers, fan cables, low
    deck."""
    cable_bridge(c, x, base, 26, 12)


BESPOKE = {
    "haikou": [
        ("haikou-clock-tower", draw_haikou_clock_tower, 20),
        ("five-officials-temple", draw_five_officials_temple, 56),
        ("hairui-tomb", draw_hairui_tomb, 94),
        ("hainan-stadium", draw_hainan_stadium, 130),
        ("haikou-century-bridge", draw_haikou_century_bridge, 162),
    ]
}
