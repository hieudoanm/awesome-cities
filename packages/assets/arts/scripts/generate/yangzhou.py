"""Bespoke landmark portraits for yangzhou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    INK,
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
    temple_hall(c, x, base, 13, rgb(188, 157, 114), rgb(76, 128, 80), roof_rise=3)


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
    museum_box(c, x, base, 14, rgb(161, 147, 141), rgb(118, 104, 100), "flat")


def draw_wenchang_tower(c, x, base):
    """Wenchang Tower: Yangzhou's octagonal Ming kuixing pavilion —
    three shrinking round-eaved tiers, arched street-level base,
    Temple-of-Heaven-like conical roof with gourd finial."""
    brick = rgb(164, 92, 64)
    roof = rgb(78, 96, 104)
    # open arched octagonal base over the old bridge/site
    c.fill_rect(x - 4, base - 3, x + 4, base, brick)
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)
    # three contracting tiers with umbrella-like round eaves
    for tier in range(3):
        yy = base - 3 - tier * 4
        half = 4 - tier
        c.fill_rect(x - half, yy - 2, x + half, yy, brick)
        c.fill_ellipse(x, yy - 2, half + 1, 1, roof)
        c.line(x - half, yy - 1, x + half, yy - 1, rgb(112, 64, 46))
    # conical cap and the gourd finial
    c.fill_poly([(x - 2, base - 14), (x, base - 17), (x + 2, base - 14)], roof)
    c.line(x, base - 17, x, base - 19, rgb(198, 154, 56))
    c.set(x, base - 20, rgb(198, 154, 56))


def draw_yangzhou_sports_park_stadium(c, x, base):
    """Yangzhou Sports Park Stadium: modern stadium ring — concrete tiers, roof
    shell, floodlight pylons."""
    stadium_bowl(c, x, base, 28, "partial", shell=rgb(203, 218, 201), band=rgb(120, 118, 126))


BESPOKE = {
    "yangzhou": [
        ("daming-temple", draw_daming_temple, 20),
        ("wuting-bridge", draw_wuting_bridge, 56),
        ("yangzhou-museum", draw_yangzhou_museum, 94),
        ("wenchang-tower", draw_wenchang_tower, 130),
        ("yangzhou-sports-park-stadium", draw_yangzhou_sports_park_stadium, 162),
    ]
}
