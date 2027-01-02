"""Bespoke landmark portraits for nanyang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
    tower_block,
)


def draw_nanyang_wuhou_temple(c, x, base):
    """Nanyang Wuhou Temple: Zhuge Liang's Wolong memorial — red ritual hall
    beside the thatched-hut memory of the sleeping dragon."""
    red = rgb(154, 58, 42)
    tile = rgb(72, 76, 70)
    thatch = rgb(150, 118, 62)
    cypress = rgb(46, 92, 50)
    ink = rgb(32, 28, 26)
    c.fill_circle(x - 11, base - 5, 3, cypress)
    c.fill_rect(x - 8, base - 8, x + 5, base, red)
    c.fill_rect(x - 2, base - 5, x + 1, base, ink)
    c.fill_poly([(x - 11, base - 8), (x - 2, base - 13), (x + 8, base - 8)], tile)
    # small thatched hut at the side — the Wolong association
    c.fill_rect(x + 7, base - 4, x + 13, base, rgb(126, 92, 48))
    c.fill_poly([(x + 5, base - 4), (x + 10, base - 9), (x + 15, base - 4)], thatch)

def draw_nanyang_museum(c, x, base):
    """Nanyang Museum: broad archaeological museum with a glowing circular
    jade-bi motif set into the facade."""
    stone = rgb(190, 178, 150)
    jade = rgb(88, 156, 118)
    glass = rgb(76, 120, 144)
    dark = rgb(64, 82, 68)
    ink = rgb(32, 28, 26)
    c.fill_rect(x - 13, base - 8, x + 13, base, stone)
    c.fill_rect(x - 11, base - 5, x - 5, base - 2, glass)
    c.fill_rect(x + 5, base - 5, x + 11, base - 2, glass)
    c.fill_circle(x, base - 8, 5, jade)
    c.fill_circle(x, base - 8, 2, stone)
    c.fill_rect(x - 2, base - 3, x + 2, base, ink)
    c.line(x - 12, base - 8, x + 12, base - 8, dark)

def draw_nanyang_stadium(c, x, base):
    """Nanyang Stadium: deep red oval bowl with staggered silver roof fins open
    over the pitch."""
    grey = rgb(160, 164, 158)
    red = rgb(164, 48, 54)
    green = rgb(58, 132, 72)
    silver = rgb(226, 228, 220)
    c.fill_ellipse(x, base - 5, 14, 6, grey)
    c.fill_ellipse(x, base - 5, 11, 4, red)
    c.fill_ellipse(x, base - 5, 7, 2, green)
    c.fill_rect(x - 7, base - 5, x + 7, base - 3, green)
    for px in range(x - 12, x + 13, 5):
        height = 3 if (px - x) % 10 == 0 else 5
        c.line(px, base - 8, px + 2, base - 8 - height, silver)

def draw_nanyang_confucius_temple(c, x, base):
    """Nanyang Confucius Temple: axial red gate, dark tiled Dacheng hall and
    ancient cypresses framing the quiet court."""
    red = rgb(154, 58, 42)
    tile = rgb(72, 72, 68)
    green = rgb(46, 94, 50)
    gold = rgb(216, 178, 74)
    ink = rgb(32, 28, 26)
    for tx in (x - 12, x + 12):
        c.fill_circle(tx, base - 3, 3, green)
    c.fill_rect(x - 8, base - 9, x + 8, base - 2, red)
    c.fill_rect(x - 2, base - 6, x + 2, base - 2, ink)
    c.fill_poly([(x - 11, base - 9), (x, base - 14), (x + 11, base - 9)], tile)
    c.fill_rect(x - 3, base - 11, x + 3, base - 9, gold)
    # low foreground gate posts keep the composition axial
    for px in (x - 9, x + 8):
        c.fill_rect(px, base - 3, px + 1, base, red)
    c.fill_rect(x - 10, base - 4, x + 10, base - 3, gold)

def draw_nanyang_tower(c, x, base):
    """Nanyang Tower: twin-stepped modern high-rise crown — narrow glass slab
    with a split illuminated cap."""
    glass = rgb(92, 142, 172)
    dark = rgb(52, 82, 104)
    pale = rgb(176, 206, 218)
    gold = rgb(216, 178, 74)
    c.fill_rect(x - 5, base - 20, x + 5, base, glass)
    for yy in range(base - 18, base - 1, 4):
        c.line(x - 5, yy, x + 5, yy, dark)
    for px in (x - 3, x, x + 3):
        c.line(px, base - 20, px, base, pale)
    # split crown silhouette
    c.fill_rect(x - 6, base - 23, x - 2, base - 20, dark)
    c.fill_rect(x + 2, base - 24, x + 6, base - 20, dark)
    c.set(x - 4, base - 24, gold)
    c.set(x + 4, base - 25, gold)

BESPOKE = {
    "nanyang": [
        ("nanyang-wuhou-temple", draw_nanyang_wuhou_temple, 20),
        ("nanyang-museum", draw_nanyang_museum, 56),
        ("nanyang-stadium", draw_nanyang_stadium, 94),
        ("nanyang-confucius-temple", draw_nanyang_confucius_temple, 130),
        ("nanyang-tower", draw_nanyang_tower, 162),
    ]
}
