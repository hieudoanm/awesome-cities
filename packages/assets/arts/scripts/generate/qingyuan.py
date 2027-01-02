"""Bespoke landmark portraits for qingyuan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    rgb,
    TEMPLE_GREEN,
    city_wall,
    mosque,
    museum_box,
    stadium_bowl,
    temple_hall,
)


def draw_feilai_temple_qingyuan(c, x, base):
    """Feilai Temple: the riverside Chan temple of Feilai Gorge — red halls
    stepped against a grey karst cliff above the green Bei River."""
    water = rgb(58, 118, 142)
    cliff = rgb(128, 124, 110)
    darkcliff = rgb(88, 86, 78)
    red = rgb(154, 62, 44)
    tile = rgb(70, 88, 72)
    c.fill_rect(x - 12, base - 1, x + 12, base, water)
    c.fill_poly([(x - 8, base - 1), (x - 2, base - 13), (x + 7, base - 1)], cliff)
    c.line(x - 3, base - 10, x + 2, base - 4, darkcliff)
    c.line(x - 6, base - 4, x + 5, base - 4, rgb(178, 166, 140))
    for ox, oy, w in ((-4, 3, 5), (0, 6, 6), (4, 9, 4)):
        yy = base - oy
        c.fill_rect(x + ox - w // 2, yy - 2, x + ox + w // 2, yy, red)
        c.fill_poly([(x + ox - w // 2 - 1, yy - 2), (x + ox, yy - 5), (x + ox + w // 2 + 1, yy - 2)], tile)
    c.line(x - 8, base - 1, x + 9, base - 1, rgb(174, 166, 142))


def draw_qingyuan_city_wall(c, x, base):
    """Qingyuan City Wall: the old riverfront wall — weathered brick rampart,
    round arched water gate and a small green-tiled Lingnan gatehouse."""
    brick = rgb(142, 112, 84)
    dark = rgb(96, 74, 54)
    green = rgb(68, 118, 78)
    water = rgb(64, 116, 148)
    c.fill_rect(x - 11, base - 1, x + 11, base, water)
    c.fill_rect(x - 9, base - 6, x + 9, base - 1, brick)
    for mx in range(x - 9, x + 10, 2):
        c.set(mx, base - 7, brick)
    c.fill_rect(x - 2, base - 4, x + 2, base - 1, rgb(31, 42, 55))
    c.set(x - 1, base - 5, rgb(31, 42, 55))
    c.set(x + 1, base - 5, rgb(31, 42, 55))
    c.fill_rect(x - 3, base - 10, x + 3, base - 6, brick)
    c.fill_poly([(x - 5, base - 10), (x, base - 13), (x + 5, base - 10)], green)
    c.line(x - 5, base - 10, x + 5, base - 10, dark)
    for px in range(x - 7, x + 8, 4):
        c.set(px, base - 3, dark)


def draw_qingyuan_museum(c, x, base):
    """Qingyuan Museum: the city-culture building whose two side masses open
    like hands around a tall central glass wall."""
    stone = rgb(190, 184, 168)
    dark = rgb(126, 122, 110)
    glass = rgb(72, 134, 168)
    light = rgb(130, 188, 210)
    c.fill_rect(x - 10, base - 1, x + 10, base, dark)
    c.fill_poly([(x - 9, base - 1), (x - 8, base - 8), (x - 3, base - 9), (x - 2, base - 1)], stone)
    c.fill_poly([(x + 2, base - 1), (x + 3, base - 9), (x + 8, base - 8), (x + 9, base - 1)], stone)
    c.fill_rect(x - 2, base - 10, x + 2, base - 1, glass)
    c.line(x, base - 10, x, base - 1, light)
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(31, 42, 55))
    for px in (x - 7, x - 5, x + 4, x + 6):
        c.line(px, base - 7, px, base - 3, dark)


def draw_qingyuan_stadium(c, x, base):
    """Qingyuan Stadium: the karst-edge sports bowl — layered concrete seating
    with petal-like white roof ribs echoing the surrounding peaks."""
    concrete = rgb(176, 172, 158)
    dark = rgb(104, 104, 98)
    seat = rgb(66, 120, 154)
    roof = rgb(230, 228, 216)
    c.fill_ellipse(x, base - 4, 13, 5, concrete)
    c.fill_ellipse(x, base - 4, 10, 3, seat)
    c.fill_ellipse(x, base - 4, 7, 2, rgb(62, 132, 83))
    for ox, h in ((-9, 2), (-5, 4), (0, 5), (5, 4), (9, 2)):
        c.fill_poly([(x + ox - 2, base - 7), (x + ox, base - 8 - h), (x + ox + 2, base - 7)], roof)
    c.line(x - 11, base - 7, x + 11, base - 7, dark)
    c.fill_poly([(x - 15, base), (x - 11, base - 5), (x - 8, base)], rgb(86, 118, 84))


def draw_qingyuan_mosque(c, x, base):
    """Qingyuan Mosque: a small Cantonese Hui mosque — pale courtyard hall,
    green glazed roof and crescent finial rather than a Middle-Eastern dome."""
    wall = rgb(226, 218, 198)
    timber = rgb(126, 82, 54)
    green = rgb(62, 126, 82)
    dark = rgb(44, 92, 60)
    gold = rgb(228, 175, 55)
    c.fill_rect(x - 8, base - 5, x + 7, base, wall)
    for wx in range(x - 6, x + 5, 3):
        c.fill_rect(wx, base - 3, wx + 1, base - 1, timber)
    c.fill_poly([(x - 9, base - 5), (x, base - 9), (x + 8, base - 5)], green)
    c.line(x - 8, base - 5, x + 8, base - 5, dark)
    c.fill_rect(x - 1, base - 11, x + 2, base - 5, wall)
    c.fill_poly([(x - 3, base - 11), (x, base - 14), (x + 4, base - 11)], green)
    c.line(x, base - 14, x, base - 16, gold)
    c.set(x, base - 17, gold)
    c.fill_rect(x - 1, base - 3, x + 1, base, rgb(31, 42, 55))

BESPOKE = {
    "qingyuan": [
        ("feilai-temple", draw_feilai_temple_qingyuan, 20),
        ("qingyuan-city-wall", draw_qingyuan_city_wall, 56),
        ("qingyuan-museum", draw_qingyuan_museum, 94),
        ("qingyuan-stadium", draw_qingyuan_stadium, 130),
        ("qingyuan-mosque", draw_qingyuan_mosque, 162),
    ]
}
