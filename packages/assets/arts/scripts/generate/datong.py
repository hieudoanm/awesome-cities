"""Bespoke landmark portraits for datong — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    INK,
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    city_wall,
    cliff_buddha,
    hip_roof,
    rgb,
    temple_hall,
)


def draw_yungang_grottoes_buddha(c, x, base):
    """Yungang Grottoes Buddha: the great seated buddha of cave 20 — massive figure
    in the open cliff niche, attendants in side cells."""
    cliff_buddha(c, x, base, 18)


def draw_hanging_temple(c, x, base):
    """Hanging Temple: the monastery clamped to the cliff — timber halls perched on
    long stilt beams halfway up the rock face."""
    cliff = rgb(158, 130, 96)
    dark = rgb(118, 94, 66)
    # the cliff face behind
    c.fill_rect(x + 2, base - 16, x + 9, base, cliff)
    for dx in range(2, 9, 3):
        c.set(x + dx, base - 17, cliff)
    # stilt beams angling out of the rock
    for sx in range(x - 6, x + 3, 3):
        c.line(sx, base - 4, sx + 2, base - 8, dark)
    # timber halls hanging off the beams
    c.fill_rect(x - 7, base - 8, x + 2, base - 5, rgb(146, 102, 66))
    hip_roof(c, x - 8, x + 3, base - 8, 2, GREY_TILE, ridge=False)
    c.fill_rect(x - 4, base - 11, x + 1, base - 8, rgb(146, 102, 66))
    hip_roof(c, x - 5, x + 2, base - 11, 2, GREY_TILE, ridge=False)


def draw_datong_city_wall_gate(c, x, base):
    """Datong City Wall Gate: the rebuilt ming fortification — wide grey brick
    wall with battlements, massive two-tier gate tower with double hip roofs."""
    brick = rgb(150, 146, 140)
    dark = rgb(112, 108, 102)
    roof = rgb(84, 86, 92)
    width = 22
    x0 = x - width // 2
    # the great wall — brick mass with battlement teeth
    c.fill_rect(x0, base - 4, x0 + width, base, brick)
    for px in range(x0, x0 + width, 3):
        c.fill_rect(px, base - 5, px + 1, base - 4, brick)
    c.line(x0, base - 4, x0 + width, base - 4, dark)
    # arched gate passage
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)
    # the two-tier gate tower astride the wall
    c.fill_rect(x - 3, base - 7, x + 3, base - 5, rgb(150, 84, 52))
    c.fill_poly([(x - 4, base - 7), (x - 3, base - 9), (x + 3, base - 9), (x + 4, base - 7)], roof)
    c.fill_rect(x - 2, base - 11, x + 2, base - 9, rgb(150, 84, 52))
    c.fill_poly([(x - 3, base - 11), (x - 2, base - 13), (x + 2, base - 13), (x + 3, base - 11)], roof)
    c.line(x - 3, base - 11, x - 2, base - 13, INK)
    c.line(x + 2, base - 13, x + 3, base - 11, INK)


def draw_nine_dragon_wall_datong(c, x, base):
    """Nine-Dragon Wall: the ming-dynasty glazed screen — long freestanding
    wall of blue and gold tile reliefs on a stone base, tiled hip coping."""
    blue = rgb(70, 110, 170)
    gold = rgb(228, 175, 55)
    stone = rgb(190, 186, 176)
    roof = rgb(110, 120, 130)
    width = 20
    x0 = x - width // 2
    # stone base — long plinth
    c.fill_rect(x0, base - 2, x0 + width, base, stone)
    c.line(x0, base - 2, x0 + width, base - 2, rgb(150, 146, 138))
    # the glazed screen — blue field with gold dragon dashes
    c.fill_rect(x0 + 1, base - 7, x0 + width - 1, base - 2, blue)
    for px in range(x0 + 2, x0 + width - 1, 4):
        c.set(px, base - 5, gold)
        c.set(px + 1, base - 4, gold)
        c.set(px, base - 3, gold)
    # tiled hip coping — the little roof crowning the screen
    c.fill_poly([(x0, base - 7), (x0 + 1, base - 9), (x0 + width - 1, base - 9), (x0 + width, base - 7)], roof)
    c.line(x0 + 1, base - 9, x0 + width - 1, base - 9, INK)


def draw_huayan_temple(c, x, base):
    """Huayan Temple Mahavira Hall: the liao-dynasty giant — one of china's
    largest single-storey halls, vast hip roof dwarfing the timber front,
    high stone platform."""
    timber = rgb(150, 84, 52)
    roof = rgb(84, 86, 92)
    dark = rgb(60, 62, 68)
    stone = rgb(170, 166, 158)
    # high stone platform
    c.fill_rect(x - 9, base - 1, x + 9, base, stone)
    c.line(x - 9, base - 1, x + 9, base - 1, dark)
    # the timber front — wide column grid, low under the vast roof
    c.fill_rect(x - 7, base - 5, x + 7, base - 1, timber)
    for px in range(x - 6, x + 7, 2):
        c.line(px, base - 5, px, base - 1, dark)
    # the vast hip roof — dominating single sweep
    c.fill_poly([(x - 10, base - 5), (x - 7, base - 10), (x + 7, base - 10), (x + 10, base - 5)], roof)
    c.line(x - 10, base - 5, x - 7, base - 10, dark)
    c.line(x + 7, base - 10, x + 10, base - 5, dark)
    # ridge line + ornament horns
    c.line(x - 5, base - 10, x + 5, base - 10, dark)
    c.set(x - 6, base - 11, dark)
    c.set(x + 6, base - 11, dark)



BESPOKE = {
    "datong": [
        ("yungang-grottoes-buddha", draw_yungang_grottoes_buddha, 20),
        ("hanging-temple", draw_hanging_temple, 56),
        ("datong-city-wall-gate", draw_datong_city_wall_gate, 94),
        ("nine-dragon-wall-datong", draw_nine_dragon_wall_datong, 130),
        ("huayan-temple", draw_huayan_temple, 162),
    ]
}
