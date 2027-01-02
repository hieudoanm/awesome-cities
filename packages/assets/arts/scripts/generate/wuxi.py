"""Bespoke landmark portraits for wuxi — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import GOLD, INK, RED_WALL, rgb, shade


def draw_grand_buddha_at_ling_shan(c, x, base):
    """Grand Buddha at Ling Shan: the colossal standing bronze — upright figure
    with raised hand on the lotus pedestal, mountain behind."""
    bronze = rgb(150, 116, 72)
    dark = rgb(116, 88, 54)
    stone = rgb(196, 188, 172)
    # lotus pedestal tiers
    c.fill_rect(x - 4, base - 1, x + 4, base, stone)
    c.fill_rect(x - 3, base - 2, x + 3, base - 1, shade(stone, 0.9))
    # robe mass
    c.fill_poly(
        [(x - 3, base - 2), (x - 1, base - 10), (x + 1, base - 10), (x + 3, base - 2)],
        bronze,
    )
    # head + ushnisha
    c.fill_rect(x - 1, base - 12, x + 1, base - 10, bronze)
    c.set(x, base - 13, bronze)
    # raised right hand — the abhaya mudra
    c.set(x + 2, base - 10, bronze)
    c.set(x + 3, base - 11, bronze)
    # robe fold lines
    c.line(x - 1, base - 8, x - 1, base - 3, dark)
    c.line(x + 1, base - 8, x + 1, base - 3, dark)


def draw_huishan_temple_pagoda(c, x, base):
    """Huishan Temple Pagoda: the longguang pagoda on xi hill — slim seven-tier
    brick tower crowning the green hilltop above the temple town, watching
    over the grand canal."""
    hill = rgb(96, 132, 84)
    dark = rgb(74, 104, 64)
    brick = rgb(172, 120, 84)
    tile = rgb(96, 94, 90)
    # the green hill shoulder
    c.fill_poly([(x - 14, base), (x - 4, base - 7), (x + 3, base - 6), (x + 12, base)], hill)
    c.fill_poly([(x - 8, base), (x - 2, base - 6), (x + 2, base)], dark)
    # the slim pagoda on the crest — seven tight tiers
    w = 5
    y = base - 6
    for _ in range(7):
        c.fill_rect(x - w // 2, y - 1, x + w // 2, y, brick)
        c.fill_rect(x - w // 2 - 1, y - 2, x + w // 2 + 1, y - 1, tile)
        y -= 2
        w = max(1, w - 1)
    c.line(x, y, x, y - 2, tile)
    c.set(x, y - 3, GOLD)


def draw_nanchan_temple(c, x, base):
    """Nanchan Temple: the canal-side monastery — jiangnan white walls and
    dark roofs of the hall cluster at the water bend, the temple gate
    opening onto the old canal."""
    white = rgb(238, 236, 228)
    dark = rgb(130, 124, 112)
    tile = rgb(88, 86, 82)
    red = rgb(168, 66, 46)
    water = rgb(96, 140, 170)
    # canal in front
    c.fill_rect(x - 14, base - 1, x + 14, base, water)
    # white-walled hall cluster — two masses stepped in height
    c.fill_rect(x - 10, base - 6, x - 1, base - 1, white)
    c.fill_rect(x + 1, base - 5, x + 10, base - 1, white)
    # dark hip roofs with gentle jiangnan lift
    c.fill_poly([(x - 11, base - 6), (x - 5, base - 9), (x, base - 6)], tile)
    c.fill_poly([(x, base - 5), (x + 5, base - 8), (x + 11, base - 5)], tile)
    c.set(x - 12, base - 7, tile)
    c.set(x + 12, base - 6, tile)
    # red gate and lattice windows
    c.fill_rect(x - 6, base - 3, x - 5, base - 1, red)
    for wx in (x + 3, x + 6):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, INK)
    # mooring post and canal boat bow
    c.set(x + 12, base - 2, dark)
    c.fill_poly([(x - 13, base - 1), (x - 10, base - 2), (x - 8, base - 1)], rgb(110, 84, 56))


def draw_wuxi_olympic_stadium(c, x, base):
    """Wuxi Olympic Stadium: the silver oval ribbon — continuous elliptical
    shell band tilting around the bowl like a dropped ribbon, open green
    center."""
    concrete = rgb(176, 172, 158)
    dark = rgb(96, 100, 96)
    shell = rgb(224, 222, 214)
    green = rgb(74, 140, 80)
    # bowl and field
    c.fill_ellipse(x, base - 4, 13, 4, concrete)
    c.fill_ellipse(x, base - 4, 10, 3, green)
    c.fill_rect(x - 9, base - 4, x + 9, base - 2, green)
    # the tilting ribbon band — high on one side, dipping low on the other
    c.fill_poly([(x - 14, base - 7), (x - 7, base - 11), (x + 5, base - 9), (x + 13, base - 6), (x + 12, base - 5), (x + 4, base - 8), (x - 7, base - 10), (x - 13, base - 6)], shell)
    c.line(x - 7, base - 11, x + 5, base - 9, dark)
    c.line(x - 14, base - 7, x - 7, base - 11, dark)
    # slim corner lights
    for fx in (x - 15, x + 15):
        c.line(fx, base - 4, fx, base - 9, dark)
        c.set(fx, base - 10, GOLD)


def draw_taihu_lake_pavilion(c, x, base):
    """Taihu Lake Pavilion: the waterside pavilion on stilts over taihu —
    upturned double eaves above open rails, a junk sail sliding past on
    the broad lake."""
    tile = rgb(88, 86, 82)
    red = rgb(168, 66, 46)
    water = rgb(88, 136, 168)
    dark = rgb(110, 84, 56)
    sail = rgb(226, 218, 196)
    # broad lake
    c.fill_rect(x - 15, base - 1, x + 15, base, water)
    c.set(x - 12, base - 1, rgb(120, 160, 188))
    c.set(x + 6, base - 1, rgb(120, 160, 188))
    # stilts and platform
    for sx in (x - 4, x, x + 4):
        c.line(sx, base - 2, sx, base - 1, dark)
    c.fill_rect(x - 6, base - 3, x + 6, base - 2, dark)
    # open columned pavilion
    for cx in (x - 4, x + 3):
        c.fill_rect(cx, base - 7, cx + 1, base - 3, red)
    # double swept eaves
    c.fill_poly([(x - 7, base - 7), (x, base - 10), (x + 7, base - 7)], tile)
    c.set(x - 8, base - 8, tile)
    c.set(x + 8, base - 8, tile)
    c.fill_poly([(x - 4, base - 10), (x, base - 13), (x + 4, base - 10)], tile)
    c.set(x, base - 13, GOLD)
    # distant junk sail on the lake
    c.fill_poly([(x - 12, base - 3), (x - 10, base - 7), (x - 10, base - 3)], sail)
    c.line(x - 10, base - 7, x - 10, base - 2, dark)


BESPOKE = {
    "wuxi": [
        ("grand-buddha-at-ling-shan", draw_grand_buddha_at_ling_shan, 20),
        ("huishan-temple-pagoda", draw_huishan_temple_pagoda, 56),
        ("nanchan-temple", draw_nanchan_temple, 94),
        ("wuxi-olympic-stadium", draw_wuxi_olympic_stadium, 130),
        ("taihu-lake-pavilion", draw_taihu_lake_pavilion, 162),
    ]
}
