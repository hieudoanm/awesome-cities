"""Bespoke landmark portraits for zhuhai — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    IMPERIAL_YELLOW,
    RED_WALL,
    cable_bridge,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_zhuhai_fisher_girl_statue(c, x, base):
    """Zhuhai Fisher Girl: the marble girl rising from the bay rocks, holding the
    bright pearl aloft in both hands."""
    marble = rgb(228, 226, 218)
    sea = rgb(72, 120, 158)
    rock = rgb(150, 142, 128)
    c.fill_rect(x - 8, base - 1, x + 8, base, sea)
    c.fill_rect(x - 2, base - 2, x + 2, base - 1, rock)
    # figure: flowing drape + torso + raised arms forming a V
    c.fill_poly(
        [(x - 1, base - 2), (x - 1, base - 8), (x + 1, base - 8), (x + 2, base - 2)],
        marble,
    )
    c.set(x, base - 9, marble)
    c.set(x - 1, base - 10, marble)
    c.set(x + 1, base - 10, marble)
    # the pearl
    c.fill_circle(x, base - 11, 1, GOLD)


def draw_jintai_temple(c, x, base):
    """Jintai Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 12, RED_WALL, IMPERIAL_YELLOW)


def draw_zhuhai_grand_theatre(c, x, base):
    """Zhuhai Grand Theatre: the sun-and-moon shells on the island — two great
    curved white shell forms rising from the sea wall."""
    shell = rgb(238, 236, 230)
    dark = rgb(198, 196, 190)
    sea = rgb(72, 120, 158)
    c.fill_rect(x - 12, base - 1, x + 12, base, sea)
    c.fill_rect(x - 9, base - 2, x + 9, base - 1, rgb(180, 174, 164))
    # two shells — big and small, curved crescents
    for ox, h in ((-4, 10), (3, 7)):
        for dy in range(h):
            bend = ox + dy // 3
            c.fill_rect(x + bend, base - 2 - dy, x + bend + 1, base - 2 - dy, shell)
            c.set(x + bend + 2, base - 2 - dy, dark)


def draw_zhuhai_stadium(c, x, base):
    """Zhuhai Stadium: modern stadium ring — concrete tiers, roof shell, floodlight
    pylons."""
    stadium_bowl(c, x, base, 30, "partial")


def draw_hong_kong_zhuhai_macau_bridge(c, x, base):
    """Hong Kong Zhuhai Macau Bridge: modern cable-stayed bridge — towers, fan
    cables, low deck."""
    cable_bridge(c, x, base, 26, 12)


BESPOKE = {
    "zhuhai": [
        ("zhuhai-fisher-girl-statue", draw_zhuhai_fisher_girl_statue, 20),
        ("jintai-temple", draw_jintai_temple, 56),
        ("zhuhai-grand-theatre", draw_zhuhai_grand_theatre, 94),
        ("zhuhai-stadium", draw_zhuhai_stadium, 130),
        ("hong-kong-zhuhai-macau-bridge", draw_hong_kong_zhuhai_macau_bridge, 162),
    ]
}
