"""Bespoke landmark portraits for jilin — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    church,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_jilin_confucius_temple(c, x, base):
    """Jilin Confucius Temple: the great Qing ritual complex — golden glazed
    roofs stepping down the central axis above red walls and the spirit screen."""
    red = rgb(156, 56, 42)
    dark = rgb(104, 38, 30)
    yellow = rgb(204, 162, 54)
    ochre = rgb(154, 116, 40)
    ink = rgb(31, 42, 55)
    c.fill_rect(x - 10, base - 2, x + 10, base, red)
    for px in (x - 9, x + 9):
        c.fill_rect(px - 1, base - 5, px + 1, base - 2, red)
        c.fill_poly([(px - 2, base - 5), (px, base - 7), (px + 2, base - 5)], yellow)
    c.fill_rect(x - 6, base - 6, x + 6, base - 2, red)
    for px in range(x - 5, x + 6, 2):
        c.line(px, base - 5, px, base - 2, dark)
    c.fill_rect(x - 1, base - 4, x + 1, base - 2, ink)
    c.fill_poly([(x - 8, base - 6), (x, base - 10), (x + 8, base - 6), (x + 6, base - 5), (x - 6, base - 5)], yellow)
    c.line(x - 4, base - 8, x + 4, base - 8, ochre)
    c.fill_poly([(x - 4, base - 10), (x, base - 13), (x + 4, base - 10)], yellow)
    c.set(x, base - 14, rgb(228, 175, 55))


def draw_beishan_temple(c, x, base):
    """Beishan Temple: Buddhist, Taoist and Confucian halls climbing Jilin's
    North Hill — small tiled roofs ascending a dark green wooded slope."""
    hill = rgb(72, 112, 72)
    slope = rgb(52, 88, 56)
    red = rgb(154, 62, 46)
    tile = rgb(76, 82, 78)
    gold = rgb(228, 175, 55)
    c.fill_poly([(x - 12, base), (x + 3, base - 13), (x + 12, base)], hill)
    c.fill_poly([(x - 12, base), (x - 3, base - 8), (x + 12, base)], slope)
    for ox, oy, w in ((-6, 3, 5), (-1, 7, 6), (4, 10, 5)):
        yy = base - oy
        c.fill_rect(x + ox - w // 2, yy - 2, x + ox + w // 2, yy, red)
        c.fill_poly([(x + ox - w // 2 - 1, yy - 2), (x + ox, yy - 5), (x + ox + w // 2 + 1, yy - 2)], tile)
    c.line(x - 8, base - 1, x + 6, base - 11, rgb(190, 178, 150))
    c.set(x + 4, base - 15, gold)


def draw_jilin_museum(c, x, base):
    """Jilin City Museum: home of the 1976 meteorite shower — the dark modern
    exhibition mass with a circular impact-hall dome and a falling-meteor streak."""
    mass = rgb(142, 148, 148)
    dark = rgb(82, 88, 92)
    glass = rgb(64, 122, 156)
    crater = rgb(96, 82, 70)
    fire = rgb(226, 156, 54)
    c.fill_rect(x - 10, base - 8, x + 8, base, mass)
    c.fill_rect(x - 10, base - 3, x + 8, base, dark)
    for wx in range(x - 8, x + 7, 3):
        c.fill_rect(wx, base - 6, wx + 1, base - 4, glass)
    c.fill_circle(x + 5, base - 10, 3, crater)
    c.fill_circle(x + 5, base - 10, 1, rgb(54, 48, 44))
    c.line(x - 10, base - 15, x - 3, base - 10, fire)
    c.set(x - 2, base - 9, rgb(240, 220, 120))
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(31, 42, 55))


def draw_jilin_stadium(c, x, base):
    """Jilin Stadium: the northern concrete athletics bowl — heavy open stands,
    blue seating tiers and a long snow-white main-stand canopy."""
    concrete = rgb(170, 168, 158)
    dark = rgb(98, 102, 104)
    blue = rgb(62, 110, 166)
    roof = rgb(236, 236, 228)
    c.fill_rect(x - 13, base - 6, x + 13, base, concrete)
    c.line(x - 13, base - 2, x + 13, base - 2, dark)
    c.line(x - 12, base - 4, x + 12, base - 4, blue)
    c.fill_ellipse(x, base - 5, 9, 3, dark)
    c.fill_ellipse(x, base - 5, 6, 2, rgb(62, 132, 83))
    c.fill_poly([(x - 10, base - 7), (x + 5, base - 10), (x + 11, base - 8), (x + 7, base - 7)], roof)
    c.line(x - 10, base - 7, x + 5, base - 10, dark)
    for mx in (x - 15, x + 15):
        c.line(mx, base, mx, base - 11, dark)
        c.fill_rect(mx - 1, base - 12, mx + 1, base - 11, rgb(232, 230, 210))


def draw_jilin_catholic_church(c, x, base):
    """Jilin Catholic Church: the French Gothic Sacred Heart church on the
    Songhua — grey brick, three sharp spires, the tall central 45-metre bell tower."""
    brick = rgb(112, 116, 112)
    dark = rgb(72, 76, 76)
    slate = rgb(56, 62, 68)
    glass = rgb(72, 126, 164)
    water = rgb(62, 112, 154)
    gold = rgb(228, 175, 55)
    c.fill_rect(x - 10, base - 1, x + 10, base, water)
    c.fill_rect(x - 7, base - 7, x + 7, base - 1, brick)
    c.fill_poly([(x - 7, base - 7), (x, base - 10), (x + 7, base - 7)], slate)
    for tx, h in ((-5, 11), (0, 16), (5, 11)):
        c.fill_rect(x + tx - 1, base - h, x + tx + 1, base - 5, brick)
        c.fill_poly([(x + tx - 2, base - h), (x + tx, base - h - 4), (x + tx + 2, base - h)], slate)
        c.line(x + tx, base - h - 4, x + tx, base - h - 6, gold)
    c.fill_rect(x - 1, base - 4, x + 1, base - 1, dark)
    c.fill_circle(x, base - 8, 1, glass)
    for wx in (x - 4, x + 3):
        c.fill_rect(wx, base - 5, wx + 1, base - 3, glass)

BESPOKE = {
    "jilin": [
        ("jilin-confucius-temple", draw_jilin_confucius_temple, 20),
        ("beishan-temple", draw_beishan_temple, 56),
        ("jilin-museum", draw_jilin_museum, 94),
        ("jilin-stadium", draw_jilin_stadium, 130),
        ("jilin-catholic-church", draw_jilin_catholic_church, 162),
    ]
}
