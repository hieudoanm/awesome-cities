"""Bespoke landmark portraits for heze — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    church,
    mosque,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_heze_museum(c, x, base):
    """Heze Museum: modern civic galleries distinguished by a great peony
    blossom motif, honoring the city's peony identity."""
    stone = rgb(190, 178, 154)
    glass = rgb(88, 128, 148)
    pink = rgb(204, 92, 126)
    dark = rgb(92, 72, 76)
    ink = rgb(32, 28, 26)
    c.fill_rect(x - 13, base - 9, x + 13, base, stone)
    c.fill_rect(x - 11, base - 7, x + 11, base - 4, glass)
    c.fill_rect(x - 2, base - 4, x + 2, base, ink)
    # five simplified peony petals over the entrance facade
    for dx, dy in [(0, -12), (-3, -10), (3, -10), (-2, -8), (2, -8)]:
        c.fill_circle(x + dx, base + dy, 2, pink)
    c.set(x, base - 10, dark)

def draw_heze_stadium(c, x, base):
    """Heze Stadium: low silver bowl wrapped by a ribbon roof that rises and
    falls like a peony petal edge."""
    silver = rgb(186, 190, 184)
    white = rgb(232, 234, 226)
    red = rgb(164, 64, 54)
    green = rgb(58, 132, 72)
    c.fill_ellipse(x, base - 4, 15, 6, silver)
    c.fill_ellipse(x, base - 4, 11, 4, red)
    c.fill_ellipse(x, base - 4, 7, 2, green)
    c.fill_rect(x - 7, base - 4, x + 7, base - 2, green)
    pts = [(x - 15, base - 8), (x - 9, base - 12), (x - 3, base - 9), (x + 4, base - 13), (x + 10, base - 9), (x + 15, base - 11)]
    for i in range(len(pts) - 1):
        x1, y1 = pts[i]; x2, y2 = pts[i + 1]
        c.line(x1, y1, x2, y2, white)

def draw_heze_confucius_temple(c, x, base):
    """Heze Confucius Temple: ceremonial red gate before the grey-tiled hall,
    a temple of ritual symmetry rather than a lone box."""
    red = rgb(154, 58, 42)
    tile = rgb(76, 76, 72)
    gold = rgb(216, 178, 74)
    ink = rgb(32, 28, 26)
    # rear dacheng hall
    c.fill_rect(x - 6, base - 11, x + 6, base - 4, red)
    c.fill_poly([(x - 9, base - 11), (x, base - 15), (x + 9, base - 11)], tile)
    # foreground lingxing-style gate with three openings
    for px in (x - 10, x - 4, x + 3, x + 9):
        c.fill_rect(px, base - 7, px + 1, base, red)
    c.fill_rect(x - 11, base - 8, x + 10, base - 7, gold)
    c.fill_rect(x - 3, base - 5, x + 2, base, ink)
    c.fill_poly([(x - 6, base - 8), (x, base - 11), (x + 6, base - 8)], tile)

def draw_heze_mosque(c, x, base):
    """Heze Mosque: Chinese-Islamic prayer hall — green-tiled hip roofs and
    slender minaret shafts rather than a central onion dome."""
    green = rgb(72, 128, 86)
    wall = rgb(196, 178, 142)
    tile = rgb(64, 96, 72)
    gold = rgb(216, 178, 74)
    ink = rgb(32, 28, 26)
    c.fill_rect(x - 9, base - 8, x + 9, base, wall)
    c.fill_circle(x, base - 5, 2, ink)
    c.fill_poly([(x - 12, base - 8), (x, base - 13), (x + 12, base - 8)], tile)
    c.fill_rect(x - 4, base - 15, x + 4, base - 12, green)
    c.fill_poly([(x - 6, base - 15), (x, base - 18), (x + 6, base - 15)], tile)
    for tx in (x - 11, x + 11):
        c.line(tx, base, tx, base - 16, wall)
        c.fill_circle(tx, base - 17, 2, green)
        c.line(tx, base - 19, tx, base - 21, gold)

def draw_heze_church(c, x, base):
    """Heze Church: modest red-brick Gothic church with paired slim spires and
    a pointed central doorway."""
    brick = rgb(160, 74, 50)
    stone = rgb(220, 206, 176)
    slate = rgb(78, 82, 82)
    ink = rgb(32, 28, 26)
    c.fill_rect(x - 9, base - 9, x + 9, base, brick)
    c.fill_poly([(x - 10, base - 9), (x, base - 14), (x + 10, base - 9)], slate)
    c.fill_poly([(x - 3, base), (x, base - 7), (x + 3, base)], ink)
    for tx in (x - 8, x + 8):
        c.fill_rect(tx - 2, base - 17, tx + 2, base - 8, brick)
        c.fill_poly([(tx - 3, base - 17), (tx, base - 23), (tx + 3, base - 17)], slate)
        c.line(tx, base - 23, tx, base - 25, stone)
    c.fill_circle(x, base - 8, 2, stone)

BESPOKE = {
    "heze": [
        ("heze-museum", draw_heze_museum, 20),
        ("heze-stadium", draw_heze_stadium, 56),
        ("heze-confucius-temple", draw_heze_confucius_temple, 94),
        ("heze-mosque", draw_heze_mosque, 130),
        ("heze-church", draw_heze_church, 162),
    ]
}
