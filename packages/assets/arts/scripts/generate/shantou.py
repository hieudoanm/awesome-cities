"""Bespoke landmark portraits for shantou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    rgb,    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    museum_box,
    pagoda,
    stadium_bowl,
    temple_hall,
)


def draw_shantou_mazu_temple(c, x, base):
    """Shantou Mazu Temple: Chaoshan sea-goddess temple with flamboyant curved
    roofs, ceramic dragons and bright ridge ornaments."""
    red = rgb(166, 52, 42)
    green = rgb(58, 130, 86)
    blue = rgb(58, 104, 170)
    gold = rgb(216, 178, 74)
    ink = rgb(32, 28, 26)
    c.fill_rect(x - 10, base - 7, x + 10, base, red)
    c.fill_rect(x - 3, base - 5, x + 3, base, ink)
    # double layered roofs with exaggerated swallow-tail ends
    c.fill_poly([(x - 13, base - 7), (x, base - 12), (x + 13, base - 7)], green)
    c.set(x - 14, base - 9, green)
    c.set(x + 14, base - 9, green)
    c.fill_poly([(x - 8, base - 11), (x, base - 16), (x + 8, base - 11)], blue)
    c.set(x - 9, base - 13, blue)
    c.set(x + 9, base - 13, blue)
    for px in range(x - 5, x + 6, 5):
        c.set(px, base - 13, gold)

def draw_shantou_museum(c, x, base):
    """Shantou Museum: harbor-city museum with a low wave roof and broad glass
    galleries facing the sea."""
    white = rgb(226, 226, 214)
    glass = rgb(76, 126, 152)
    blue = rgb(64, 116, 154)
    ink = rgb(32, 28, 26)
    c.fill_rect(x - 13, base - 7, x + 13, base, white)
    c.fill_rect(x - 11, base - 5, x + 11, base - 2, glass)
    pts = [(x - 14, base - 7), (x - 7, base - 11), (x, base - 8), (x + 7, base - 12), (x + 14, base - 7)]
    for i in range(len(pts) - 1):
        x1, y1 = pts[i]; x2, y2 = pts[i + 1]
        c.line(x1, y1, x2, y2, blue)
        c.line(x1, y1 + 1, x2, y2 + 1, blue)
    c.fill_rect(x - 2, base - 3, x + 2, base, ink)

def draw_shantou_sports_center_stadium(c, x, base):
    """Shantou Sports Center Stadium: maritime arena wrapped in blue-and-white
    sweeping roof bands."""
    white = rgb(232, 234, 226)
    blue = rgb(68, 128, 172)
    green = rgb(58, 132, 72)
    dark = rgb(52, 92, 124)
    c.fill_ellipse(x, base - 5, 14, 6, white)
    c.fill_ellipse(x, base - 5, 10, 4, blue)
    c.fill_ellipse(x, base - 5, 7, 2, green)
    c.fill_rect(x - 7, base - 5, x + 7, base - 3, green)
    c.line(x - 14, base - 8, x - 4, base - 12, white)
    c.line(x - 4, base - 12, x + 8, base - 10, white)
    c.line(x + 8, base - 10, x + 14, base - 7, white)
    c.line(x - 13, base - 7, x + 13, base - 6, dark)

def draw_sun_yat_sen_memorial_pavilion(c, x, base):
    """Sun Yat-sen Memorial Pavilion: open pavilion form — compact columned hall
    under a tiled hip roof."""
    temple_hall(c, x, base, 8, RED_WALL, GREY_TILE, roof_rise=2)


def draw_queshi_pagoda(c, x, base):
    """Queshi Pagoda: old stone pagoda on Shantou's rocky Queshi hill, looking
    across the harbor entrance."""
    rock = rgb(144, 132, 110)
    brick = rgb(154, 86, 54)
    tile = rgb(76, 72, 66)
    water = rgb(70, 124, 158)
    gold = rgb(216, 178, 74)
    c.fill_rect(x - 15, base - 1, x + 15, base, water)
    c.fill_poly([(x - 12, base), (x - 4, base - 7), (x + 11, base)], rock)
    y = base - 4
    w = 6
    for tier in range(6):
        c.fill_rect(x - w // 2, y - 2, x + w // 2, y, brick)
        c.fill_poly([(x - w // 2 - 1, y - 2), (x, y - 4), (x + w // 2 + 1, y - 2)], tile)
        y -= 4
        w = max(2, w - 1)
    c.line(x, y + 1, x, y - 2, gold)

BESPOKE = {
    "shantou": [
        ("shantou-mazu-temple", draw_shantou_mazu_temple, 20),
        ("shantou-museum", draw_shantou_museum, 56),
        ("shantou-sports-center-stadium", draw_shantou_sports_center_stadium, 94),
        ("sun-yat-sen-memorial-pavilion", draw_sun_yat_sen_memorial_pavilion, 130),
        ("queshi-pagoda", draw_queshi_pagoda, 162),
    ]
}
