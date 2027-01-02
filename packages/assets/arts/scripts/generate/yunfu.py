"""Bespoke landmark portraits for yunfu — registered into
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


def draw_yunfu_museum(c, x, base):
    """Yunfu Museum: museum of the stone capital — faceted granite-like planes
    around a glass slit, with the bronze-drum roundel of the Han frog drum."""
    stone = rgb(164, 158, 146)
    dark = rgb(100, 96, 88)
    glass = rgb(70, 124, 158)
    bronze = rgb(126, 96, 56)
    c.fill_rect(x - 10, base - 1, x + 10, base, dark)
    c.fill_poly([(x - 9, base - 1), (x - 7, base - 8), (x - 1, base - 10), (x + 1, base - 1)], stone)
    c.fill_poly([(x + 1, base - 1), (x + 3, base - 9), (x + 9, base - 7), (x + 9, base - 1)], rgb(182, 176, 162))
    c.fill_rect(x - 1, base - 8, x + 1, base - 1, glass)
    c.fill_circle(x + 5, base - 5, 2, bronze)
    c.fill_circle(x + 5, base - 5, 1, rgb(182, 176, 162))
    for px in (x - 6, x - 4, x + 7):
        c.line(px, base - 6, px, base - 3, dark)
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(31, 42, 55))


def draw_yunfu_stadium(c, x, base):
    """Yunfu Stadium: the stone-city bowl — marble-white radial ribs around a
    grey concrete ring, echoing the karst stone forest outside town."""
    concrete = rgb(162, 160, 150)
    dark = rgb(94, 96, 92)
    seat = rgb(66, 112, 150)
    marble = rgb(226, 224, 214)
    c.fill_ellipse(x, base - 4, 13, 5, concrete)
    c.fill_ellipse(x, base - 4, 10, 3, seat)
    c.fill_ellipse(x, base - 4, 7, 2, rgb(62, 132, 83))
    for dx in range(-11, 12, 2):
        lift = 3 - abs(dx) // 4
        c.line(x + dx, base - 6, x + dx // 2, base - 8 - lift, marble)
    c.line(x - 11, base - 7, x + 11, base - 7, dark)
    c.fill_poly([(x - 15, base), (x - 12, base - 6), (x - 9, base)], rgb(112, 116, 102))


def draw_yunfu_confucius_temple(c, x, base):
    """Yunfu Confucius Temple: the Luoding Xuegong Lingnan academy — grey brick,
    red columns, green-edged roof and the lingxing gate before the hall."""
    brick = rgb(140, 118, 98)
    red = rgb(150, 60, 44)
    tile = rgb(78, 82, 74)
    green = rgb(66, 126, 82)
    stone = rgb(184, 176, 156)
    ink = rgb(31, 42, 55)
    c.fill_rect(x - 10, base - 1, x + 10, base, stone)
    for px in (x - 8, x + 8):
        c.fill_rect(px - 1, base - 5, px + 1, base - 1, red)
        c.fill_poly([(px - 2, base - 5), (px, base - 7), (px + 2, base - 5)], tile)
    c.fill_rect(x - 5, base - 6, x + 5, base - 1, brick)
    for px in range(x - 4, x + 5, 2):
        c.line(px, base - 5, px, base - 1, red)
    c.fill_rect(x - 1, base - 4, x + 1, base - 1, ink)
    c.fill_poly([(x - 8, base - 6), (x, base - 10), (x + 8, base - 6), (x + 6, base - 5), (x - 6, base - 5)], tile)
    c.line(x - 7, base - 7, x + 7, base - 7, green)
    c.set(x - 8, base - 7, green)
    c.set(x + 8, base - 7, green)


def draw_yunfu_mosque(c, x, base):
    """Yunfu Mosque: a small western-Guangdong prayer hall — pale stone walls,
    simple green dome and a squat square minaret trimmed with crescent gold."""
    stone = rgb(218, 208, 184)
    dark = rgb(158, 148, 126)
    green = rgb(58, 124, 88)
    deep = rgb(42, 90, 66)
    gold = rgb(228, 175, 55)
    ink = rgb(31, 42, 55)
    c.fill_rect(x - 8, base - 5, x + 6, base, stone)
    c.line(x - 8, base - 5, x + 6, base - 5, dark)
    for wx in range(x - 6, x + 5, 3):
        c.fill_rect(wx, base - 3, wx + 1, base - 1, ink)
        c.set(wx, base - 4, ink)
    c.fill_ellipse(x - 1, base - 7, 4, 3, green)
    c.line(x - 1, base - 10, x - 1, base - 12, gold)
    c.fill_rect(x + 7, base - 11, x + 10, base, stone)
    c.fill_rect(x + 6, base - 8, x + 11, base - 7, deep)
    c.fill_poly([(x + 6, base - 11), (x + 8, base - 14), (x + 11, base - 11)], green)
    c.set(x + 8, base - 15, gold)


def draw_yunfu_church(c, x, base):
    """Yunfu Church: a stone-country mission chapel — granite-toned nave, red
    tile gable, round window and a small square belfry."""
    stone = rgb(184, 174, 154)
    dark = rgb(124, 114, 98)
    tile = rgb(154, 78, 52)
    glass = rgb(72, 124, 158)
    gold = rgb(228, 175, 55)
    c.fill_rect(x - 6, base - 6, x + 5, base, stone)
    c.fill_poly([(x - 7, base - 6), (x, base - 9), (x + 6, base - 6)], tile)
    c.fill_circle(x, base - 5, 1, glass)
    for wx in (x - 3, x + 1):
        c.fill_rect(wx, base - 3, wx + 1, base - 1, glass)
    c.fill_rect(x + 5, base - 11, x + 8, base, stone)
    c.line(x + 8, base - 11, x + 8, base, dark)
    c.fill_rect(x + 6, base - 8, x + 7, base - 6, glass)
    c.fill_poly([(x + 4, base - 11), (x + 6, base - 14), (x + 9, base - 11)], tile)
    c.line(x + 6, base - 14, x + 6, base - 16, gold)
    c.line(x + 5, base - 15, x + 7, base - 15, gold)
    c.fill_rect(x - 1, base - 2, x + 1, base, dark)

BESPOKE = {
    "yunfu": [
        ("yunfu-museum", draw_yunfu_museum, 20),
        ("yunfu-stadium", draw_yunfu_stadium, 56),
        ("yunfu-confucius-temple", draw_yunfu_confucius_temple, 94),
        ("yunfu-mosque", draw_yunfu_mosque, 130),
        ("yunfu-church", draw_yunfu_church, 162),
    ]
}
