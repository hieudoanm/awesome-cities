"""Bespoke landmark portraits for kunshan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    rgb,    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    ancient_town,
    museum_box,
    stadium_bowl,
    temple_hall,
)


def draw_tinglin_park_pavilion(c, x, base):
    """Tinglin Park Pavilion: small tiled lookout crowning Kunshan's Yufeng
    hill above trees and pond water."""
    green = rgb(66, 112, 64)
    red = rgb(158, 58, 44)
    tile = rgb(72, 72, 68)
    stone = rgb(146, 138, 118)
    water = rgb(72, 122, 154)
    c.fill_poly([(x - 14, base), (x - 6, base - 8), (x + 2, base - 10), (x + 13, base)], green)
    c.fill_rect(x - 14, base - 1, x + 14, base, water)
    # winding stone steps
    for i in range(4):
        c.set(x - 5 + i * 2, base - 2 - i, stone)
    c.fill_rect(x - 3, base - 14, x + 5, base - 9, red)
    c.fill_poly([(x - 6, base - 14), (x + 1, base - 18), (x + 8, base - 14)], tile)
    c.line(x + 1, base - 18, x + 1, base - 21, tile)

def draw_kunshan_museum(c, x, base):
    """Kunshan Museum: crisp white contemporary galleries with folded roof
    planes and a vertical glass court."""
    white = rgb(228, 226, 214)
    glass = rgb(82, 126, 148)
    grey = rgb(140, 142, 136)
    ink = rgb(32, 28, 26)
    c.fill_poly([(x - 13, base), (x - 13, base - 8), (x - 3, base - 12), (x + 12, base - 8), (x + 12, base)], white)
    c.fill_rect(x - 3, base - 11, x + 3, base - 2, glass)
    c.fill_rect(x - 10, base - 5, x - 5, base - 2, glass)
    c.fill_rect(x + 5, base - 5, x + 10, base - 2, glass)
    c.line(x - 13, base - 8, x - 3, base - 12, grey)
    c.line(x - 3, base - 12, x + 12, base - 8, grey)
    c.fill_rect(x - 1, base - 2, x + 1, base, ink)

def draw_kunshan_sports_center_stadium(c, x, base):
    """Kunshan Sports Center Stadium: compact oval with red seating and a
    crescent-shaped silver canopy over one side."""
    grey = rgb(164, 168, 162)
    red = rgb(176, 64, 50)
    green = rgb(58, 132, 72)
    silver = rgb(226, 230, 224)
    c.fill_ellipse(x, base - 5, 13, 6, grey)
    c.fill_ellipse(x, base - 5, 10, 4, red)
    c.fill_ellipse(x, base - 5, 7, 2, green)
    c.fill_rect(x - 7, base - 5, x + 7, base - 3, green)
    c.fill_poly([(x - 12, base - 8), (x - 2, base - 13), (x + 11, base - 10), (x + 4, base - 8), (x - 8, base - 7)], silver)

def draw_jinxi_ancient_town(c, x, base):
    """Jinxi Ancient Town: Kunshan water town — white houses along a canal with
    a high semicircular stone bridge."""
    white = rgb(238, 236, 226)
    tile = rgb(78, 76, 72)
    stone = rgb(150, 144, 128)
    water = rgb(70, 122, 158)
    ink = rgb(32, 28, 26)
    c.fill_rect(x - 15, base - 1, x + 15, base, water)
    for hx in (x - 12, x + 6):
        c.fill_rect(hx, base - 8, hx + 7, base - 1, white)
        c.fill_poly([(hx - 1, base - 8), (hx + 3, base - 11), (hx + 8, base - 8)], tile)
        c.set(hx + 3, base - 5, ink)
    # high moon bridge at the canal center
    c.line(x - 6, base - 1, x, base - 9, stone)
    c.line(x, base - 9, x + 6, base - 1, stone)
    c.line(x - 5, base - 1, x, base - 7, stone)
    c.line(x, base - 7, x + 5, base - 1, stone)
    c.line(x - 5, base - 5, x + 5, base - 5, stone)

def draw_huiju_temple(c, x, base):
    """Huiju Temple: Kunshan Buddhist complex — a low red worship hall backed
    by a narrow multi-eaved pagoda."""
    red = rgb(158, 58, 44)
    tile = rgb(72, 72, 68)
    brick = rgb(164, 88, 54)
    gold = rgb(216, 178, 74)
    ink = rgb(32, 28, 26)
    y = base - 2
    w = 5
    for tier in range(5):
        c.fill_rect(x + 7 - w // 2, y - 2, x + 7 + w // 2, y, brick)
        c.fill_poly([(x + 7 - w // 2 - 1, y - 2), (x + 7, y - 4), (x + 7 + w // 2 + 1, y - 2)], tile)
        y -= 4
        w = max(2, w - 1)
    c.line(x + 7, y + 1, x + 7, y - 1, gold)
    c.fill_rect(x - 12, base - 7, x + 2, base, red)
    c.fill_rect(x - 7, base - 5, x - 4, base, ink)
    c.fill_poly([(x - 14, base - 7), (x - 5, base - 12), (x + 4, base - 7)], tile)

BESPOKE = {
    "kunshan": [
        ("tinglin-park-pavilion", draw_tinglin_park_pavilion, 20),
        ("kunshan-museum", draw_kunshan_museum, 56),
        ("kunshan-sports-center-stadium", draw_kunshan_sports_center_stadium, 94),
        ("jinxi-ancient-town", draw_jinxi_ancient_town, 130),
        ("huiju-temple", draw_huiju_temple, 162),
    ]
}
