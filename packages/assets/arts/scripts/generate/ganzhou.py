"""Bespoke landmark portraits for ganzhou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    rgb,    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    cable_bridge,
    museum_box,
    pagoda,
    stadium_bowl,
    temple_hall,
)


def draw_yugutai_pavilion(c, x, base):
    """Yugutai Pavilion: layered riverside pavilion on Ganzhou's old wall,
    historically overlooking the meeting of the Zhang and Gong rivers."""
    red = rgb(154, 58, 44)
    tile = rgb(76, 74, 70)
    stone = rgb(138, 128, 108)
    water = rgb(76, 126, 158)
    c.fill_rect(x - 12, base - 3, x + 12, base, stone)
    c.fill_rect(x - 14, base - 1, x - 3, base, water)
    c.fill_rect(x + 3, base - 1, x + 14, base, water)
    c.fill_rect(x - 7, base - 8, x + 7, base - 3, red)
    c.fill_poly([(x - 10, base - 8), (x, base - 12), (x + 10, base - 8)], tile)
    c.fill_rect(x - 4, base - 15, x + 4, base - 11, red)
    c.fill_poly([(x - 7, base - 15), (x, base - 19), (x + 7, base - 15)], tile)
    c.line(x, base - 19, x, base - 22, tile)

def draw_ganzhou_pontoon_bridge(c, x, base):
    """Ganzhou Pontoon Bridge: the ancient floating bridge — small wooden boats
    chained abreast with a plank roadway riding on them."""
    water = rgb(70, 122, 158)
    wood = rgb(122, 78, 42)
    dark = rgb(66, 46, 30)
    rope = rgb(32, 28, 26)
    c.fill_rect(x - 15, base - 1, x + 15, base, water)
    # repeated boat hulls are the whole identity
    for px in range(x - 13, x + 13, 5):
        c.fill_poly([(px, base - 2), (px + 4, base - 2), (px + 3, base), (px + 1, base)], wood)
        c.line(px, base - 2, px + 4, base - 2, dark)
    c.line(x - 15, base - 3, x + 15, base - 3, wood)
    c.line(x - 15, base - 4, x + 15, base - 4, rope)
    for px in range(x - 12, x + 13, 6):
        c.line(px, base - 4, px, base - 6, rope)

def draw_ganzhou_museum(c, x, base):
    """Ganzhou Museum: angular contemporary civic museum, its folded stone
    facade recalling unearthed bronze forms."""
    stone = rgb(176, 164, 138)
    bronze = rgb(116, 104, 76)
    glass = rgb(82, 122, 144)
    ink = rgb(32, 28, 26)
    c.fill_poly([(x - 13, base), (x - 11, base - 11), (x + 4, base - 14), (x + 13, base - 7), (x + 12, base)], stone)
    c.fill_poly([(x - 7, base - 2), (x - 4, base - 11), (x + 5, base - 12), (x + 8, base - 2)], glass)
    c.line(x - 11, base - 11, x + 12, base - 7, bronze)
    c.line(x - 4, base - 11, x - 7, base, bronze)
    c.fill_rect(x - 2, base - 4, x + 2, base, ink)

def draw_ganzhou_sports_center_stadium(c, x, base):
    """Ganzhou Sports Center Stadium: open oval bowl with warm orange seats and
    a ring of slim white roof petals."""
    white = rgb(232, 232, 224)
    orange = rgb(198, 104, 48)
    green = rgb(58, 132, 72)
    grey = rgb(154, 154, 146)
    c.fill_ellipse(x, base - 5, 14, 6, grey)
    c.fill_ellipse(x, base - 5, 11, 4, orange)
    c.fill_ellipse(x, base - 5, 7, 2, green)
    c.fill_rect(x - 7, base - 5, x + 7, base - 3, green)
    for px in range(x - 12, x + 13, 4):
        c.line(px, base - 8, px + 2, base - 12, white)
    c.line(x - 13, base - 8, x + 13, base - 8, white)

def draw_bajingtai_pagoda(c, x, base):
    """Bajingtai Pagoda: multi-eaved pagoda — stacked storeys, flying roofs, finial
    mast."""
    pagoda(c, x, base, 3, 7, RED_WALL, IMPERIAL_YELLOW)


BESPOKE = {
    "ganzhou": [
        ("yugutai-pavilion", draw_yugutai_pavilion, 20),
        ("ganzhou-pontoon-bridge", draw_ganzhou_pontoon_bridge, 56),
        ("ganzhou-museum", draw_ganzhou_museum, 94),
        ("ganzhou-sports-center-stadium", draw_ganzhou_sports_center_stadium, 130),
        ("bajingtai-pagoda", draw_bajingtai_pagoda, 162),
    ]
}
