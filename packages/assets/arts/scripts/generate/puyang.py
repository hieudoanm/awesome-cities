"""Bespoke landmark portraits for puyang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    STONE,
    ancient_town,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
    tower_block,
)


def draw_puyang_dragon_museum(c, x, base):
    """Puyang Dragon Museum: the culture-center museum conceived as three
    overlapping jade bi discs — round pale rings lifted on a dark plinth."""
    plinth = rgb(108, 106, 96)
    stone = rgb(210, 204, 184)
    jade = rgb(156, 204, 178)
    dark = rgb(84, 86, 82)
    glass = rgb(78, 132, 158)
    c.fill_rect(x - 11, base - 2, x + 11, base, plinth)
    for ox, r, col in ((-5, 4, stone), (0, 5, jade), (5, 4, stone)):
        c.fill_circle(x + ox, base - 7, r, col)
        c.fill_circle(x + ox, base - 7, max(1, r - 2), dark)
        c.fill_circle(x + ox, base - 7, max(0, r - 4), col)
    c.line(x - 9, base - 4, x + 9, base - 4, dark)
    c.fill_rect(x - 1, base - 2, x + 1, base, glass)


def draw_qicheng_ruins(c, x, base):
    """Qicheng Ruins: the Spring-and-Autumn rammed-earth city of Wei — eroded
    ochre wall segments, the alliance-platform mound and a simple timber shelter."""
    earth = rgb(176, 132, 78)
    dark = rgb(126, 88, 52)
    grass = rgb(86, 126, 70)
    timber = rgb(112, 74, 44)
    tile = rgb(88, 84, 74)
    c.fill_rect(x - 12, base - 1, x + 12, base, grass)
    c.fill_poly([(x - 10, base - 1), (x - 7, base - 6), (x - 3, base - 5), (x, base - 1)], earth)
    c.fill_poly([(x + 1, base - 1), (x + 4, base - 7), (x + 9, base - 5), (x + 11, base - 1)], earth)
    for px in range(x - 8, x + 10, 4):
        c.set(px, base - 3, dark)
        c.set(px + 1, base - 2, dark)
    c.fill_rect(x - 1, base - 5, x + 5, base - 3, timber)
    c.fill_poly([(x - 2, base - 5), (x + 2, base - 8), (x + 6, base - 5)], tile)
    c.line(x - 2, base - 5, x + 6, base - 5, dark)


def draw_puyang_stadium(c, x, base):
    """Puyang Stadium: the dragon-city athletics bowl — open oval seating with
    a red track deliberately visible and a white cantilevered west canopy."""
    concrete = rgb(176, 168, 150)
    dark = rgb(104, 98, 88)
    track = rgb(176, 70, 48)
    grass = rgb(62, 132, 83)
    roof = rgb(230, 228, 218)
    c.fill_ellipse(x, base - 4, 14, 5, concrete)
    c.fill_ellipse(x, base - 4, 11, 3, dark)
    c.fill_ellipse(x, base - 4, 9, 2, track)
    c.fill_ellipse(x, base - 4, 6, 1, grass)
    c.fill_rect(x - 8, base - 9, x + 3, base - 7, roof)
    c.line(x - 8, base - 9, x + 3, base - 9, dark)
    c.fill_poly([(x + 3, base - 9), (x + 8, base - 8), (x + 3, base - 7)], roof)
    for mx in (x - 14, x + 14):
        c.line(mx, base, mx, base - 11, dark)
        c.fill_rect(mx - 1, base - 12, mx + 1, base - 11, rgb(236, 232, 208))


def draw_puyang_confucius_temple(c, x, base):
    """Puyang Confucius Temple: Central-Plains ritual hall — vermilion columns,
    grey hip roof, twin side walls stepping back around the quiet courtyard."""
    red = rgb(154, 58, 42)
    darkred = rgb(108, 42, 32)
    tile = rgb(82, 82, 76)
    stone = rgb(186, 178, 158)
    ink = rgb(31, 42, 55)
    c.fill_rect(x - 10, base - 1, x + 10, base, stone)
    c.fill_rect(x - 9, base - 4, x - 6, base - 1, red)
    c.fill_rect(x + 6, base - 4, x + 9, base - 1, red)
    c.fill_rect(x - 5, base - 7, x + 5, base - 1, red)
    for px in range(x - 4, x + 5, 2):
        c.line(px, base - 6, px, base - 1, darkred)
    c.fill_rect(x - 1, base - 4, x + 1, base - 1, ink)
    c.fill_poly([(x - 8, base - 7), (x, base - 11), (x + 8, base - 7), (x + 6, base - 6), (x - 6, base - 6)], tile)
    c.line(x - 4, base - 9, x + 4, base - 9, rgb(120, 118, 108))
    c.set(x - 8, base - 8, tile)
    c.set(x + 8, base - 8, tile)


def draw_puyang_tower(c, x, base):
    """Puyang Tower: the old-city Si Pailou / Zhongxin pavilion type — a compact
    three-tier timber tower with four-way roofs above the crossroads."""
    timber = rgb(140, 82, 50)
    red = rgb(154, 64, 44)
    tile = rgb(78, 80, 74)
    stone = rgb(184, 174, 154)
    gold = rgb(228, 175, 55)
    c.fill_rect(x - 5, base - 1, x + 5, base, stone)
    y = base - 1
    for tier, w in ((0, 8), (4, 6), (8, 4)):
        yy = y - tier
        c.fill_rect(x - w // 2, yy - 2, x + w // 2, yy, red if tier == 0 else timber)
        c.fill_poly([(x - w // 2 - 2, yy - 2), (x, yy - 5), (x + w // 2 + 2, yy - 2)], tile)
        c.set(x - w // 2 - 2, yy - 3, tile)
        c.set(x + w // 2 + 2, yy - 3, tile)
    c.line(x, base - 13, x, base - 16, gold)
    c.set(x, base - 17, gold)

BESPOKE = {
    "puyang": [
        ("puyang-dragon-museum", draw_puyang_dragon_museum, 20),
        ("qicheng-ruins", draw_qicheng_ruins, 56),
        ("puyang-stadium", draw_puyang_stadium, 94),
        ("puyang-confucius-temple", draw_puyang_confucius_temple, 130),
        ("puyang-tower", draw_puyang_tower, 162),
    ]
}
