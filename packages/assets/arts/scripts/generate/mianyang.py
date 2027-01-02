"""Bespoke landmark portraits for mianyang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE, IMPERIAL_YELLOW, RED_WALL, STONE,
    TEMPLE_GREEN, mosque, museum_box, stadium_bowl,
    temple_hall, GOLD, INK, WHITE_WALL,
    hip_roof, pagoda, rgb,
)


def draw_yuquan_temple(c, x, base):
    """Yuquan Temple: a hillside Buddhist temple above Mianyang — grey
    roofs stepping upward through the trees."""
    green = rgb(58, 108, 62)
    red = rgb(148, 54, 40)
    tile = rgb(78, 80, 76)
    # wooded slope
    c.fill_poly([(x - 11, base), (x - 2, base - 6), (x + 10, base)], green)
    # three small halls stepping up the slope
    for i, hx in enumerate((x - 7, x - 1, x + 5)):
        yy = base - i * 2
        c.fill_rect(hx - 2, yy - 3, hx + 2, yy, red)
        hip_roof(c, hx - 4, hx + 4, yy - 3, 1, tile)
    # tiny pagoda finial at the summit
    c.line(x + 5, base - 6, x + 5, base - 10, tile)
    c.set(x + 5, base - 11, GOLD)


def draw_beichuan_earthquake_museum(c, x, base):
    """Beichuan Earthquake Memorial: a ruptured landscape — green roofs
    split by a jagged weathering-steel fissure."""
    green = rgb(68, 122, 70)
    rust = rgb(156, 72, 42)
    dark = rgb(72, 48, 36)
    c.fill_poly([(x - 12, base), (x - 8, base - 5), (x - 2, base - 4), (x - 1, base)], green)
    c.fill_poly([(x + 1, base), (x + 3, base - 6), (x + 9, base - 4), (x + 12, base)], green)
    c.fill_poly([(x - 1, base), (x + 1, base - 5), (x + 2, base - 3), (x + 1, base)], rust)
    c.line(x, base, x + 1, base - 4, dark)
    c.fill_rect(x - 10, base - 6, x - 9, base, rust)


def draw_mianyang_museum(c, x, base):
    """Mianyang Museum: 'Big Dipper, crouching dragon' — stone and glass
    terraces zigzagging up the wooded Fule hillside."""
    stone = rgb(166, 154, 132)
    glass = rgb(76, 136, 168)
    green = rgb(72, 120, 70)
    dark = rgb(112, 102, 86)
    # hillside line
    c.fill_poly([(x - 11, base), (x - 1, base - 4), (x + 10, base)], green)
    # three terraced/zigzag museum blocks climbing the slope
    for i, hx in enumerate((x - 7, x - 1, x + 5)):
        yy = base - i * 2
        c.fill_rect(hx - 3, yy - 3, hx + 3, yy, stone)
        c.fill_rect(hx - 2, yy - 2, hx + 2, yy - 1, glass)
        c.line(hx - 3, yy - 3, hx + 3, yy - 3, dark)
    # dark abstracted sloping roof ribbon joining them
    c.line(x - 10, base - 3, x - 2, base - 6, dark)
    c.line(x - 2, base - 6, x + 8, base - 5, dark)


def draw_mianyang_stadium(c, x, base):
    """Mianyang Stadium: a compact modern bowl wrapped by alternating
    light panels, with a single high arched roof rib."""
    concrete = rgb(200, 196, 186)
    blue = rgb(70, 116, 174)
    white = rgb(228, 228, 224)
    dark = rgb(138, 136, 130)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.line(x0 + 4, base - 3, x0 + width - 4, base - 3, blue)
    for px in range(x0 + 3, x0 + width - 2, 4):
        c.line(px, base - 5, px + 1, base, rgb(166, 162, 154))
    # one sweeping arch rib over the roof
    c.line(x0 + 2, base - 6, x, base - 12, white)
    c.line(x, base - 12, x0 + width - 2, base - 6, white)
    c.line(x0 + 3, base - 7, x0 + width - 3, base - 7, dark)


def draw_mianyang_mosque(c, x, base):
    """Mianyang Mosque: a Hui Chinese mosque — tiled prayer hall and
    courtyard gate crowned by a small green dome and crescent."""
    white = rgb(226, 224, 210)
    green = rgb(48, 124, 82)
    tile = rgb(72, 82, 76)
    # Chinese-roofed prayer hall rather than a Middle-Eastern box
    c.fill_rect(x - 7, base - 5, x + 7, base, white)
    for wx in range(x - 5, x + 6, 3):
        c.fill_rect(wx, base - 3, wx, base - 1, INK)
    hip_roof(c, x - 8, x + 8, base - 5, 2, tile)
    # small green dome behind the roof ridge
    c.fill_ellipse(x, base - 7, 3, 2, green)
    c.line(x, base - 9, x, base - 11, GOLD)
    c.set(x + 1, base - 12, GOLD)


BESPOKE = {
    "mianyang": [
        ("yuquan-temple", draw_yuquan_temple, 20),
        ("beichuan-earthquake-museum", draw_beichuan_earthquake_museum, 56),
        ("mianyang-museum", draw_mianyang_museum, 94),
        ("mianyang-stadium", draw_mianyang_stadium, 130),
        ("mianyang-mosque", draw_mianyang_mosque, 162),
    ]
}
