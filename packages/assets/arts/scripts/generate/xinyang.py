"""Bespoke landmark portraits for xinyang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    mosque,
    museum_box,
    office_slab,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_xiahewan_iron_works_site(c, x, base):
    """Xiahewan Iron Works Site: the excavated ancient smelting works — low
    furnace mounds, arched kiln mouths and slag-darkened earth rather than a civic block."""
    earth = rgb(150, 102, 66)
    dark = rgb(88, 58, 40)
    slag = rgb(64, 58, 52)
    brick = rgb(138, 72, 48)
    ash = rgb(116, 108, 96)
    c.fill_rect(x - 11, base - 1, x + 11, base, ash)
    for ox, w, h in ((-6, 7, 5), (1, 6, 7), (7, 5, 4)):
        c.fill_poly([(x + ox - w // 2, base - 1), (x + ox, base - h), (x + ox + w // 2, base - 1)], earth)
        c.fill_rect(x + ox - 1, base - 3, x + ox + 1, base - 1, dark)
        c.set(x + ox, base - 4, rgb(196, 116, 54))
    c.fill_rect(x - 10, base - 3, x - 8, base - 1, brick)
    c.line(x - 9, base - 3, x - 9, base - 7, brick)
    c.fill_rect(x - 10, base - 7, x - 8, base - 6, dark)
    for px in (x - 3, x + 4, x + 9):
        c.set(px, base - 1, slag)


def draw_xinyang_museum(c, x, base):
    """Xinyang Museum: the 'treasure box and antique shelf' cultural complex —
    stacked squared stone volumes around a recessed glass inner court."""
    stone = rgb(178, 170, 152)
    dark = rgb(110, 104, 92)
    glass = rgb(70, 124, 156)
    tea = rgb(84, 132, 84)
    c.fill_rect(x - 10, base - 1, x + 10, base, dark)
    c.fill_rect(x - 9, base - 7, x - 3, base - 1, stone)
    c.fill_rect(x + 3, base - 8, x + 9, base - 1, stone)
    c.fill_rect(x - 2, base - 6, x + 2, base - 1, glass)
    c.fill_rect(x - 8, base - 4, x - 4, base - 3, dark)
    c.fill_rect(x + 4, base - 5, x + 8, base - 4, dark)
    c.fill_rect(x - 1, base - 9, x + 5, base - 8, tea)
    c.line(x - 9, base - 7, x + 9, base - 7, dark)
    c.fill_rect(x - 1, base - 2, x + 1, base, rgb(31, 42, 55))


def draw_xinyang_stadium(c, x, base):
    """Xinyang Stadium: the tea-country sports bowl — sweeping green-white roof
    leaf over dark seats, like a maojian leaf floating above the ring."""
    concrete = rgb(176, 172, 160)
    dark = rgb(102, 106, 102)
    seat = rgb(58, 104, 142)
    leaf = rgb(92, 150, 94)
    roof = rgb(230, 232, 218)
    c.fill_ellipse(x, base - 4, 13, 5, concrete)
    c.fill_ellipse(x, base - 4, 10, 3, seat)
    c.fill_ellipse(x, base - 4, 7, 2, rgb(62, 132, 83))
    c.fill_poly([(x - 11, base - 7), (x - 3, base - 12), (x + 11, base - 8), (x + 7, base - 6), (x - 8, base - 6)], roof)
    c.line(x - 11, base - 7, x - 3, base - 12, leaf)
    c.line(x - 3, base - 12, x + 11, base - 8, leaf)
    for mx in (x - 14, x + 14):
        c.line(mx, base, mx, base - 10, dark)
        c.set(mx, base - 11, rgb(236, 232, 208))


def draw_xinyang_confucius_temple(c, x, base):
    """Xinyang Confucius Temple: a Chu-edge ritual hall — red walls, imperial-yellow
    roof and a small front lingxing gate on the stone axis."""
    red = rgb(154, 58, 42)
    darkred = rgb(106, 40, 30)
    yellow = rgb(198, 154, 54)
    ochre = rgb(146, 108, 40)
    stone = rgb(186, 176, 154)
    ink = rgb(31, 42, 55)
    c.fill_rect(x - 10, base - 1, x + 10, base, stone)
    for px in (x - 7, x + 7):
        c.fill_rect(px - 1, base - 5, px + 1, base - 1, red)
        c.fill_poly([(px - 2, base - 5), (px, base - 7), (px + 2, base - 5)], yellow)
    c.fill_rect(x - 5, base - 7, x + 5, base - 1, red)
    for px in range(x - 4, x + 5, 2):
        c.line(px, base - 6, px, base - 1, darkred)
    c.fill_rect(x - 1, base - 4, x + 1, base - 1, ink)
    c.fill_poly([(x - 8, base - 7), (x, base - 11), (x + 8, base - 7), (x + 6, base - 6), (x - 6, base - 6)], yellow)
    c.line(x - 4, base - 9, x + 4, base - 9, ochre)
    c.set(x, base - 12, rgb(228, 175, 55))


def draw_xinyang_mosque(c, x, base):
    """Xinyang Mosque: a southern-Henan Hui mosque — grey brick hall with green
    Chinese roof, arched doorway and a slender crescent-capped moon tower."""
    brick = rgb(158, 144, 122)
    timber = rgb(112, 76, 50)
    green = rgb(60, 124, 84)
    dark = rgb(44, 90, 60)
    gold = rgb(228, 175, 55)
    ink = rgb(31, 42, 55)
    c.fill_rect(x - 8, base - 5, x + 6, base, brick)
    for wx in range(x - 6, x + 5, 3):
        c.fill_rect(wx, base - 3, wx + 1, base - 1, timber)
    c.fill_rect(x - 1, base - 4, x + 1, base, ink)
    c.fill_poly([(x - 9, base - 5), (x - 1, base - 9), (x + 7, base - 5)], green)
    c.line(x - 8, base - 5, x + 7, base - 5, dark)
    c.fill_rect(x + 7, base - 12, x + 9, base, brick)
    c.fill_poly([(x + 6, base - 12), (x + 8, base - 15), (x + 10, base - 12)], green)
    c.line(x + 8, base - 15, x + 8, base - 17, gold)
    c.set(x + 8, base - 18, gold)

BESPOKE = {
    "xinyang": [
        ("xiahewan-iron-works-site", draw_xiahewan_iron_works_site, 20),
        ("xinyang-museum", draw_xinyang_museum, 56),
        ("xinyang-stadium", draw_xinyang_stadium, 94),
        ("xinyang-confucius-temple", draw_xinyang_confucius_temple, 130),
        ("xinyang-mosque", draw_xinyang_mosque, 162),
    ]
}
