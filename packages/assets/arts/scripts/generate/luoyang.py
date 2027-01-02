"""Bespoke landmark portraits for luoyang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    rgb,    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    cliff_buddha,
    museum_box,
    pagoda,
    stadium_bowl,
    temple_hall,
)


def draw_longmen_grottoes_buddha(c, x, base):
    """Longmen Grottoes Buddha: colossal seated Vairocana carved in the limestone
    cliff, with smaller attendant niches beside it."""
    cliff = rgb(168, 148, 118)
    shadow = rgb(90, 74, 58)
    buddha = rgb(196, 174, 132)
    dark = rgb(32, 28, 26)
    c.fill_poly([(x - 14, base), (x - 12, base - 15), (x - 4, base - 20), (x + 10, base - 17), (x + 14, base)], cliff)
    # dark central niche
    c.fill_poly([(x - 7, base), (x - 6, base - 13), (x, base - 16), (x + 7, base - 12), (x + 7, base)], shadow)
    # serene seated figure: ushnisha, head, shoulders, folded base
    c.fill_circle(x, base - 12, 3, buddha)
    c.set(x, base - 15, buddha)
    c.fill_poly([(x - 5, base - 3), (x - 3, base - 10), (x + 3, base - 10), (x + 5, base - 3)], buddha)
    c.fill_rect(x - 6, base - 3, x + 6, base - 1, buddha)
    for nx in (x - 10, x + 10):
        c.fill_rect(nx - 1, base - 8, nx + 1, base - 4, dark)

def draw_white_horse_temple(c, x, base):
    """White Horse Temple: china's first buddhist temple — red gate wall with the
    pair of stone horses, qiyun pagoda beyond."""
    temple_hall(c, x - 2, base, 9, RED_WALL, GREY_TILE)
    pagoda(c, x + 7, base, 3, 4, RED_WALL, GREY_TILE)


def draw_luoyang_museum(c, x, base):
    """Luoyang Museum: monumental contemporary form inspired by an ancient
    bronze ding — broad vessel body on a square ceremonial base."""
    stone = rgb(178, 166, 140)
    bronze = rgb(126, 108, 76)
    dark = rgb(72, 62, 48)
    glass = rgb(76, 116, 140)
    c.fill_rect(x - 12, base - 4, x + 12, base, stone)
    c.fill_ellipse(x, base - 7, 11, 5, bronze)
    c.fill_rect(x - 11, base - 7, x + 11, base - 4, bronze)
    c.fill_ellipse(x, base - 10, 6, 3, dark)
    for px in (x - 8, x + 8):
        c.line(px, base - 11, px, base - 14, bronze)
    c.fill_rect(x - 5, base - 4, x + 5, base - 1, glass)

def draw_guanlin_temple(c, x, base):
    """Guanlin Temple: Guan Yu memorial forest — red ceremonial gate, green
    glazed roofs and the burial mound among dark cypresses."""
    red = rgb(154, 58, 42)
    greenroof = rgb(64, 112, 76)
    cypress = rgb(42, 88, 48)
    mound = rgb(108, 126, 70)
    ink = rgb(32, 28, 26)
    for tx in (x - 12, x + 12):
        c.fill_circle(tx, base - 4, 3, cypress)
        c.line(tx, base - 1, tx, base, ink)
    # burial tumulus behind the gate
    c.fill_ellipse(x + 3, base - 5, 8, 5, mound)
    c.fill_rect(x - 9, base - 8, x + 7, base, red)
    c.fill_rect(x - 2, base - 5, x + 2, base, ink)
    c.fill_poly([(x - 12, base - 8), (x - 2, base - 13), (x + 9, base - 8)], greenroof)
    c.fill_rect(x - 4, base - 10, x + 2, base - 8, rgb(216, 178, 74))

def draw_luoyang_stadium(c, x, base):
    """Luoyang Stadium: peony-colored modern bowl for the ancient capital —
    red-pink seating beneath angular white roof panels."""
    grey = rgb(164, 166, 158)
    pink = rgb(190, 78, 94)
    green = rgb(58, 132, 72)
    white = rgb(232, 232, 224)
    c.fill_ellipse(x, base - 5, 14, 6, grey)
    c.fill_ellipse(x, base - 5, 11, 4, pink)
    c.fill_ellipse(x, base - 5, 7, 2, green)
    c.fill_rect(x - 7, base - 5, x + 7, base - 3, green)
    for px in range(x - 12, x + 13, 6):
        c.fill_poly([(px, base - 8), (px + 3, base - 13), (px + 6, base - 8)], white)

BESPOKE = {
    "luoyang": [
        ("longmen-grottoes-buddha", draw_longmen_grottoes_buddha, 20),
        ("white-horse-temple", draw_white_horse_temple, 56),
        ("luoyang-museum", draw_luoyang_museum, 94),
        ("guanlin-temple", draw_guanlin_temple, 130),
        ("luoyang-stadium", draw_luoyang_stadium, 162),
    ]
}
