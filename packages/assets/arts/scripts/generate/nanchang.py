"""Bespoke landmark portraits for nanchang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    ferris_wheel,
    hip_roof,
    monument_column,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_tengwang_pavilion(c, x, base):
    """Tengwang Pavilion: the prince teng's riverside pavilion — grand green-tiled
    triple eaves over red columns, on its high stone platform by the Gan river."""
    c.fill_rect(x - 7, base - 2, x + 7, base, STONE)
    y = base - 2
    w = 11
    for _ in range(3):
        c.fill_rect(x - w // 2, y - 2, x + w // 2, y, RED_WALL)
        for cx in range(x - w // 2 + 1, x + w // 2, 3):
            c.set(cx, y - 1, rgb(238, 226, 200))
        hip_roof(c, x - w // 2 - 2, x + w // 2 + 2, y - 2, 2, TEMPLE_GREEN)
        y -= 4
        w -= 4
    c.set(x, y - 1, GOLD)


def draw_nanchang_star_wheel(c, x, base):
    """Nanchang Star: the giant ferris wheel on the gan river bank — once the
    world's tallest, rim lit like a second sun."""
    ferris_wheel(c, x, base, 10, rgb(210, 200, 160))


def draw_bayi_monument(c, x, base):
    """Bayi Monument: the 53.6-metre Nanchang Uprising tower — rectangular granite
    shaft topped by the upright Hanyang rifle and rippling red August-1 army flag."""
    granite = rgb(204, 198, 184)
    dark = rgb(142, 136, 124)
    red = rgb(176, 46, 38)
    gold = rgb(228, 175, 55)
    ink = rgb(31, 42, 55)
    c.fill_rect(x - 7, base - 1, x + 7, base, dark)
    c.fill_rect(x - 5, base - 3, x + 5, base - 1, granite)
    c.fill_rect(x - 3, base - 14, x + 3, base - 3, granite)
    c.line(x - 3, base - 9, x + 3, base - 9, dark)
    c.fill_rect(x - 2, base - 11, x + 2, base - 10, gold)
    c.line(x - 1, base - 14, x - 1, base - 19, ink)
    c.line(x - 1, base - 19, x + 1, base - 21, ink)
    c.fill_poly([(x + 1, base - 20), (x + 5, base - 19), (x + 4, base - 16), (x + 1, base - 17)], red)
    c.line(x + 1, base - 20, x + 5, base - 19, rgb(230, 220, 200))
    c.set(x + 2, base - 18, gold)


def draw_nanchang_stadium(c, x, base):
    """Nanchang Stadium: the International Sports Centre water-drop — asymmetrical
    silver shell rising from the lake, with the vivid red inner roof ring."""
    silver = rgb(206, 212, 210)
    shade = rgb(154, 164, 166)
    bluewater = rgb(58, 118, 158)
    red = rgb(178, 48, 42)
    grass = rgb(62, 132, 83)
    c.fill_rect(x - 15, base - 1, x + 15, base, bluewater)
    c.fill_ellipse(x - 1, base - 5, 13, 6, silver)
    c.fill_poly([(x - 13, base - 4), (x - 5, base - 11), (x + 10, base - 7), (x + 13, base - 4)], silver)
    c.line(x - 10, base - 6, x + 10, base - 6, shade)
    c.fill_ellipse(x, base - 4, 9, 3, red)
    c.fill_ellipse(x, base - 4, 6, 2, grass)
    for dx in range(-10, 11, 4):
        c.line(x + dx, base - 8, x + dx + 2, base - 4, shade)


def draw_youmin_temple(c, x, base):
    """Youmin Temple: Nanchang's ancient Buddhist monastery — yellow-walled halls
    in dark tiled roofs, with a small rear pagoda rising behind the main hall."""
    yellowwall = rgb(204, 158, 82)
    dark = rgb(92, 72, 48)
    tile = rgb(72, 76, 72)
    red = rgb(150, 58, 42)
    gold = rgb(228, 175, 55)
    ink = rgb(31, 42, 55)
    c.fill_rect(x - 9, base - 4, x + 6, base, yellowwall)
    for px in range(x - 7, x + 6, 3):
        c.line(px, base - 3, px, base, red)
    c.fill_rect(x - 1, base - 3, x + 1, base, ink)
    c.fill_poly([(x - 10, base - 4), (x - 1, base - 8), (x + 7, base - 4), (x + 5, base - 3), (x - 8, base - 3)], tile)
    c.line(x - 7, base - 5, x + 5, base - 5, dark)
    c.fill_rect(x + 6, base - 9, x + 8, base, red)
    for yy in (base - 10, base - 12):
        c.fill_poly([(x + 5, yy), (x + 7, yy - 2), (x + 9, yy)], tile)
    c.line(x + 7, base - 14, x + 7, base - 16, gold)

BESPOKE = {
    "nanchang": [
        ("tengwang-pavilion", draw_tengwang_pavilion, 20),
        ("nanchang-star-wheel", draw_nanchang_star_wheel, 56),
        ("bayi-monument", draw_bayi_monument, 94),
        ("nanchang-stadium", draw_nanchang_stadium, 130),
        ("youmin-temple", draw_youmin_temple, 162),
    ]
}
