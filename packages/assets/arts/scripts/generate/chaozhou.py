"""Bespoke landmark portraits for chaozhou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    city_wall,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_guangji_bridge(c, x, base):
    """Guangji Bridge: chaozhou's song-dynasty hybrid — stone pavilion pontoons at
    the banks joined by a floating boat section mid-stream."""
    stone = rgb(200, 190, 172)
    dark = rgb(158, 148, 130)
    water = rgb(72, 116, 150)
    c.fill_rect(x - 14, base - 1, x + 14, base, water)
    # bank-side covered arches with tiny pagoda-roof pavilions
    for bx in (-9, 9):
        c.fill_rect(x + bx - 3, base - 3, x + bx + 3, base - 1, stone)
        temple_hall(c, x + bx, base - 3, 4, RED_WALL, GREY_TILE, steps=False)
    # floating boat section — low barges mid-stream
    for fx in range(-4, 5, 2):
        c.fill_rect(x + fx - 1, base - 1, x + fx, base, dark)


def draw_kaiyuan_temple_chaozhou(c, x, base):
    """Kaiyuan Temple Chaozhou: chinese temple hall — columned body under a heavy
    hip roof with lifted eaves."""
    temple_hall(c, x, base, 15, RED_WALL, GREY_TILE)


def draw_chaozhou_museum(c, x, base):
    """Chaozhou Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 18, STONE, GREY_TILE, "pitch")


def draw_chaozhou_stadium(c, x, base):
    """Chaozhou Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 30, "partial")


def draw_chaozhou_paifang_gate(c, x, base):
    """Chaozhou Paifang Gate: crenellated city wall section with arched gate tower."""
    city_wall(c, x, base, 17)


BESPOKE = {
    "chaozhou": [
        ("guangji-bridge", draw_guangji_bridge, 20),
        ("kaiyuan-temple-chaozhou", draw_kaiyuan_temple_chaozhou, 56),
        ("chaozhou-museum", draw_chaozhou_museum, 94),
        ("chaozhou-stadium", draw_chaozhou_stadium, 130),
        ("chaozhou-paifang-gate", draw_chaozhou_paifang_gate, 162),
    ]
}
