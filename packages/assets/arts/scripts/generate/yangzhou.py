"""Bespoke landmark portraits for yangzhou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
    tower_block,
)


def draw_daming_temple(c, x, base):
    """Daming Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 12, RED_WALL, GREY_TILE)


def draw_wuting_bridge(c, x, base):
    """Wuting Bridge: yangzhou's five-pavilion bridge — the lotus bridge of slender
    misty west lake carrying five tiled kiosks."""
    stone = rgb(210, 202, 186)
    water = rgb(72, 116, 150)
    c.fill_rect(x - 13, base - 1, x + 13, base, water)
    c.fill_rect(x - 12, base - 2, x + 12, base - 1, stone)
    for px in (-8, -4, 0, 4, 8):
        temple_hall(c, x + px, base - 2, 3, RED_WALL, IMPERIAL_YELLOW, steps=False)


def draw_yangzhou_museum(c, x, base):
    """Yangzhou Museum: civic museum — bold horizontal slab, slit windows, plinth."""
    museum_box(c, x, base, 16, STONE, GREY_TILE, "curve")


def draw_wenchang_tower(c, x, base):
    """Wenchang Tower: modern high-rise — glass curtain tower with mullion rhythm."""
    tower_block(c, x, base, 6, 16, rgb(140, 170, 200), crown="spike")


def draw_yangzhou_sports_park_stadium(c, x, base):
    """Yangzhou Sports Park Stadium: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 31, "full")


BESPOKE = {
    "yangzhou": [
        ("daming-temple", draw_daming_temple, 20),
        ("wuting-bridge", draw_wuting_bridge, 56),
        ("yangzhou-museum", draw_yangzhou_museum, 94),
        ("wenchang-tower", draw_wenchang_tower, 130),
        ("yangzhou-sports-park-stadium", draw_yangzhou_sports_park_stadium, 162),
    ]
}
