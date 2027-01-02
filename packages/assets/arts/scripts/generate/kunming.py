"""Bespoke landmark portraits for kunming — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    rgb,    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    TEMPLE_GREEN,
    pagoda,
    stadium_bowl,
    temple_hall,
)


def draw_golden_temple_kunming(c, x, base):
    """Golden Temple of Kunming: the heavy bronze hall on Mingfeng hill — warm
    copper walls, stone steps and deep green forest."""
    bronze = rgb(154, 104, 48)
    copper = rgb(198, 136, 58)
    roof = rgb(92, 70, 42)
    green = rgb(54, 104, 56)
    stone = rgb(148, 142, 128)
    for tx, ty in [(x - 12, base - 4), (x + 11, base - 5), (x + 4, base - 12)]:
        c.fill_circle(tx, ty, 4, green)
    for i in range(5):
        c.fill_rect(x - 2 - i, base - i, x + 2 + i, base - i, stone)
    c.fill_rect(x - 7, base - 11, x + 7, base - 4, bronze)
    c.fill_rect(x - 2, base - 8, x + 2, base - 4, rgb(32, 28, 26))
    c.fill_poly([(x - 10, base - 11), (x, base - 16), (x + 10, base - 11)], roof)
    c.fill_rect(x - 4, base - 12, x + 4, base - 10, copper)

def draw_yuantong_temple(c, x, base):
    """Yuantong Temple: Kunming's water-centered Buddhist temple — hall and
    octagonal pavilion reached by bridges across the pond."""
    water = rgb(70, 126, 158)
    red = rgb(158, 58, 44)
    tile = rgb(74, 78, 72)
    gold = rgb(216, 178, 74)
    ink = rgb(32, 28, 26)
    c.fill_rect(x - 15, base - 2, x + 15, base, water)
    # central bridge axes across the pond
    c.line(x - 13, base - 2, x + 13, base - 2, rgb(150, 118, 76))
    c.line(x, base - 2, x, base - 8, rgb(150, 118, 76))
    # island hall rising out of the water
    c.fill_rect(x - 6, base - 9, x + 6, base - 2, red)
    c.fill_rect(x - 2, base - 6, x + 2, base - 2, ink)
    c.fill_poly([(x - 9, base - 9), (x, base - 14), (x + 9, base - 9)], tile)
    c.fill_rect(x - 2, base - 11, x + 2, base - 9, gold)

def draw_east_and_west_pagodas_kunming(c, x, base):
    """East and West Pagodas of Kunming: a surviving pair of slim Tang-style
    brick pagodas, twin vertical accents rather than one tower."""
    brick = rgb(150, 82, 52)
    dark = rgb(92, 58, 40)
    gold = rgb(216, 178, 74)
    for cx in (x - 7, x + 7):
        y = base
        w = 6
        for tier in range(6):
            c.fill_rect(cx - w // 2, y - 2, cx + w // 2, y, brick)
            c.fill_poly([(cx - w // 2 - 1, y - 2), (cx, y - 4), (cx + w // 2 + 1, y - 2)], dark)
            y -= 4
            w = max(2, w - 1)
        c.line(cx, y + 1, cx, y - 2, gold)
    c.fill_rect(x - 12, base - 1, x + 12, base, rgb(100, 96, 84))

def draw_kunming_stadium(c, x, base):
    """Kunming Stadium: highland oval bowl with multicolor seats and a light
    floating roof open to the Spring City sky."""
    concrete = rgb(170, 172, 164)
    red = rgb(178, 64, 52)
    blue = rgb(72, 122, 170)
    green = rgb(58, 132, 72)
    white = rgb(232, 234, 226)
    c.fill_ellipse(x, base - 5, 14, 6, concrete)
    c.fill_ellipse(x - 3, base - 5, 8, 4, red)
    c.fill_ellipse(x + 4, base - 5, 8, 4, blue)
    c.fill_ellipse(x, base - 5, 7, 2, green)
    c.fill_rect(x - 7, base - 5, x + 7, base - 3, green)
    c.line(x - 13, base - 10, x + 13, base - 10, white)
    for px in range(x - 11, x + 12, 6):
        c.line(px, base - 10, px, base - 13, white)

def draw_daguan_pavilion(c, x, base):
    """Daguan Pavilion: Kunming's famous three-storey lakeside pavilion, long
    couplet home, reflected in Dianchi-side water."""
    red = rgb(160, 58, 44)
    yellow = rgb(204, 154, 62)
    tile = rgb(70, 74, 70)
    water = rgb(70, 124, 158)
    ink = rgb(32, 28, 26)
    c.fill_rect(x - 14, base - 1, x + 14, base, water)
    widths = [11, 8, 5]
    ytops = [base - 7, base - 13, base - 18]
    for i, (w, yy) in enumerate(zip(widths, ytops)):
        bottom = base - 1 if i == 0 else yy + 4
        c.fill_rect(x - w // 2, yy, x + w // 2, bottom, red if i != 1 else yellow)
        c.fill_poly([(x - w // 2 - 3, yy), (x, yy - 4), (x + w // 2 + 3, yy)], tile)
    c.fill_rect(x - 2, base - 5, x + 2, base - 1, ink)
    c.line(x, base - 22, x, base - 25, tile)

BESPOKE = {
    "kunming": [
        ("golden-temple-kunming", draw_golden_temple_kunming, 20),
        ("yuantong-temple", draw_yuantong_temple, 56),
        ("east-and-west-pagodas-kunming", draw_east_and_west_pagodas_kunming, 94),
        ("kunming-stadium", draw_kunming_stadium, 130),
        ("daguan-pavilion", draw_daguan_pavilion, 162),
    ]
}
