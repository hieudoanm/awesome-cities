"""Bespoke landmark portraits for kaifeng — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    IMPERIAL_YELLOW,
    RED_WALL,
    TEMPLE_GREEN,
    city_wall,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_iron_pagoda_kaifeng(c, x, base):
    """Iron Pagoda: kaifeng's glazed brown-brick song pagoda — the 'iron' colored
    slim tower, thirteen dense tiers, glazed tile sheen."""
    iron = rgb(120, 84, 56)
    dark = rgb(88, 60, 38)
    w = 5
    y = base
    for t in range(11):
        c.fill_rect(x - w // 2, y - 1, x + w // 2, y, iron)
        c.fill_rect(x - w // 2 - 1, y - 1, x + w // 2 + 1, y - 1, dark)
        y -= 1
        if t % 2 == 0:
            y -= 1
    c.set(x, y - 1, GOLD)


def draw_dragon_pavilion_kaifeng(c, x, base):
    """Dragon Pavilion: kaifeng's palace pavilion on its tall marble terrace above
    pan and yang lakes — steep flanking stairs."""
    marble = rgb(228, 224, 214)
    # tall terrace with flanking stair hints
    c.fill_rect(x - 6, base - 4, x + 6, base, marble)
    c.line(x - 5, base - 1, x - 3, base - 4, rgb(190, 184, 172))
    c.line(x + 5, base - 1, x + 3, base - 4, rgb(190, 184, 172))
    temple_hall(c, x, base - 4, 8, RED_WALL, IMPERIAL_YELLOW, steps=False)


def draw_kaifeng_city_wall_gate(c, x, base):
    """Kaifeng City Wall Gate: the reconstructed Song-city rampart — heavy brick
    barbican, deep central arch and a grey tiled double-eaved gatehouse."""
    brick = rgb(148, 100, 68)
    dark = rgb(92, 62, 44)
    tile = rgb(72, 76, 72)
    red = rgb(142, 56, 40)
    ink = rgb(31, 42, 55)
    c.fill_rect(x - 10, base - 6, x + 10, base, brick)
    for mx in range(x - 10, x + 11, 2):
        c.set(mx, base - 7, brick)
    for px in range(x - 8, x + 9, 4):
        c.line(px, base - 5, px, base - 2, dark)
    c.fill_rect(x - 2, base - 4, x + 2, base, ink)
    c.set(x - 1, base - 5, ink)
    c.set(x + 1, base - 5, ink)
    c.fill_rect(x - 4, base - 10, x + 4, base - 6, red)
    c.fill_rect(x - 1, base - 9, x + 1, base - 7, ink)
    c.fill_poly([(x - 6, base - 10), (x, base - 13), (x + 6, base - 10), (x + 4, base - 9), (x - 4, base - 9)], tile)
    c.line(x - 4, base - 11, x + 4, base - 11, rgb(110, 112, 104))


def draw_xiangguo_temple(c, x, base):
    """Xiangguo Temple: the famous octagonal glazed Arhat Hall — a many-sided
    pavilion of red columns and green tiles ringed by lower roofs."""
    red = rgb(150, 58, 42)
    dark = rgb(104, 40, 30)
    green = rgb(62, 126, 86)
    deep = rgb(42, 88, 60)
    gold = rgb(228, 175, 55)
    stone = rgb(184, 176, 156)
    c.fill_rect(x - 9, base - 1, x + 9, base, stone)
    c.fill_rect(x - 7, base - 4, x - 4, base - 1, red)
    c.fill_rect(x + 4, base - 4, x + 7, base - 1, red)
    c.fill_poly([(x - 8, base - 4), (x - 5, base - 6), (x - 3, base - 4)], green)
    c.fill_poly([(x + 3, base - 4), (x + 5, base - 6), (x + 8, base - 4)], green)
    c.fill_poly([(x - 4, base - 6), (x - 5, base - 1), (x + 5, base - 1), (x + 4, base - 6)], red)
    for px in (x - 3, x, x + 3):
        c.line(px, base - 5, px, base - 1, dark)
    c.fill_poly([(x - 6, base - 6), (x, base - 10), (x + 6, base - 6), (x + 4, base - 5), (x - 4, base - 5)], green)
    c.fill_poly([(x - 4, base - 10), (x, base - 13), (x + 4, base - 10)], deep)
    c.line(x, base - 13, x, base - 15, gold)
    c.set(x, base - 16, gold)


def draw_kaifeng_stadium(c, x, base):
    """Kaifeng Stadium: the 'China's first bowl' sports centre — Song-porcelain
    bowl silhouette with downward white membrane strips like chrysanthemum petals."""
    white = rgb(232, 230, 220)
    shade = rgb(184, 184, 176)
    goldseat = rgb(206, 152, 48)
    redseat = rgb(178, 62, 44)
    grass = rgb(62, 132, 83)
    dark = rgb(96, 98, 94)
    c.fill_ellipse(x, base - 4, 14, 6, white)
    c.fill_ellipse(x, base - 5, 11, 4, shade)
    c.fill_ellipse(x, base - 5, 9, 3, redseat)
    c.fill_ellipse(x, base - 4, 6, 2, goldseat)
    c.fill_ellipse(x, base - 4, 4, 1, grass)
    for dx in range(-12, 13, 3):
        c.line(x + dx, base - 5, x + dx * 3 // 4, base, white)
    c.line(x - 13, base - 6, x + 13, base - 6, dark)

BESPOKE = {
    "kaifeng": [
        ("iron-pagoda-kaifeng", draw_iron_pagoda_kaifeng, 20),
        ("dragon-pavilion-kaifeng", draw_dragon_pavilion_kaifeng, 56),
        ("kaifeng-city-wall-gate", draw_kaifeng_city_wall_gate, 94),
        ("xiangguo-temple", draw_xiangguo_temple, 130),
        ("kaifeng-stadium", draw_kaifeng_stadium, 162),
    ]
}
