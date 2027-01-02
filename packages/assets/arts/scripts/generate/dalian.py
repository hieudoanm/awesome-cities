"""Bespoke landmark portraits for dalian — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    city_wall,
    lighthouse,
    monument_column,
    rgb,
    stadium_bowl,
    tv_tower,
)


def draw_dalian_xinghai_square_monument(c, x, base):
    """Dalian Xinghai Square Monument: memorial column on a stepped plinth."""
    monument_column(c, x, base, 13)


def draw_dalian_stadium(c, x, base):
    """Dalian Stadium: the Sports Center's bent ellipse — thousands of ETFE cushions
    in white, grey and blue twisting into a coastal whirlpool."""
    white = rgb(226, 230, 228)
    grey = rgb(160, 172, 178)
    blue = rgb(62, 122, 174)
    dark = rgb(82, 100, 112)
    grass = rgb(62, 132, 83)
    c.fill_ellipse(x, base - 4, 14, 6, grey)
    c.fill_ellipse(x - 1, base - 5, 12, 5, white)
    c.fill_ellipse(x + 2, base - 4, 10, 4, blue)
    c.fill_ellipse(x - 2, base - 4, 8, 3, white)
    c.fill_ellipse(x + 1, base - 4, 5, 2, grass)
    for dx in range(-11, 12, 3):
        c.line(x + dx, base - 7, x + dx + 3, base - 3, dark)
    c.line(x - 12, base - 7, x + 10, base - 7, white)


def draw_bangchuidao_lighthouse(c, x, base):
    """Bangchuidao Lighthouse: banded lighthouse on rocks by the sea."""
    lighthouse(c, x, base, 12)


def draw_dalian_tv_tower(c, x, base):
    """Dalian TV Tower: the green-white needle above the city — slim tapering mast,
    small round observation pod and long antenna."""
    green = rgb(84, 142, 112)
    white = rgb(226, 228, 220)
    dark = rgb(62, 92, 78)
    red = rgb(178, 48, 42)
    c.line(x - 3, base, x, base - 16, green)
    c.line(x + 3, base, x, base - 16, green)
    c.line(x, base, x, base - 16, white)
    for yy in range(base - 4, base - 14, 4):
        c.line(x - 2, yy, x + 2, yy - 1, dark)
        c.line(x + 2, yy, x - 2, yy - 1, dark)
    c.fill_circle(x, base - 14, 3, white)
    c.fill_circle(x, base - 14, 2, green)
    c.line(x, base - 17, x, base - 23, dark)
    c.set(x, base - 20, red)


def draw_lushun_fort_russo_japanese(c, x, base):
    """Lushun Fort Russo-Japanese: the 203-metre-hill siege works — low concrete
    casemates and a gun embrasure sunk into the scarred hilltop."""
    hill = rgb(104, 106, 86)
    concrete = rgb(158, 154, 142)
    dark = rgb(82, 80, 72)
    rust = rgb(126, 78, 52)
    grass = rgb(82, 116, 70)
    c.fill_poly([(x - 12, base), (x - 4, base - 8), (x + 11, base)], hill)
    c.line(x - 8, base - 2, x + 7, base - 5, grass)
    c.fill_rect(x - 5, base - 7, x + 6, base - 3, concrete)
    c.fill_rect(x - 2, base - 6, x + 3, base - 4, dark)
    c.fill_rect(x - 1, base - 5, x + 6, base - 4, rust)
    c.line(x + 5, base - 5, x + 10, base - 7, dark)
    c.fill_rect(x - 7, base - 4, x - 5, base - 2, concrete)
    c.set(x - 6, base - 3, dark)
    for px in (x - 9, x + 8):
        c.set(px, base - 1, dark)

BESPOKE = {
    "dalian": [
        ("dalian-xinghai-square-monument", draw_dalian_xinghai_square_monument, 20),
        ("dalian-stadium", draw_dalian_stadium, 56),
        ("bangchuidao-lighthouse", draw_bangchuidao_lighthouse, 94),
        ("dalian-tv-tower", draw_dalian_tv_tower, 130),
        ("lushun-fort-russo-japanese", draw_lushun_fort_russo_japanese, 162),
    ]
}
