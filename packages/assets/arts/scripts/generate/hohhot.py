"""Bespoke landmark portraits for hohhot — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE, IMPERIAL_YELLOW, INK, RED_WALL,
    STONE, museum_box, rgb, stadium_bowl,
    temple_hall, GOLD, WHITE_WALL, hip_roof,
    pagoda,
)


def draw_five_pagoda_temple(c, x, base):
    """Five Pagoda Temple: hohhot's diamond-throne pagoda — the square pedestal
    carrying five miniature stupas, glazed buddha tiles."""
    stone = rgb(210, 196, 168)
    dark = rgb(168, 152, 124)
    # diamond throne pedestal
    c.fill_rect(x - 5, base - 4, x + 5, base, stone)
    c.fill_rect(x - 1, base - 2, x + 1, base, INK)
    c.line(x - 5, base - 4, x + 5, base - 4, dark)
    # five mini stupas on top
    for dx in (-4, -2, 0, 2, 4):
        h = 3 if dx == 0 else 2
        c.fill_rect(x + dx, base - 4 - h, x + dx, base - 4, stone)
        c.fill_poly(
            [
                (x + dx - 1, base - 4 - h),
                (x + dx, base - 5 - h),
                (x + dx + 1, base - 4 - h),
            ],
            dark,
        )


def draw_dazhao_temple(c, x, base):
    """Dazhao Temple: Hohhot's Ming Buddhist lamasery — red walls, golden
    hip roofs and the silver-Buddha hall's broad central mass."""
    red = rgb(150, 52, 40)
    gold_roof = rgb(198, 154, 54)
    dark = rgb(104, 42, 32)
    # red monastic wall and central hall
    c.fill_rect(x - 8, base - 3, x + 8, base, red)
    c.fill_rect(x - 5, base - 8, x + 5, base - 3, red)
    for cx in range(x - 4, x + 5, 2):
        c.line(cx, base - 7, cx, base - 3, dark)
    hip_roof(c, x - 7, x + 7, base - 8, 2, gold_roof)
    hip_roof(c, x - 5, x + 5, base - 10, 2, gold_roof)
    # small side roof wings and silver Buddha hint in the portal
    hip_roof(c, x - 10, x - 6, base - 4, 1, gold_roof)
    hip_roof(c, x + 6, x + 10, base - 4, 1, gold_roof)
    c.fill_rect(x - 1, base - 5, x + 1, base - 3, rgb(210, 214, 210))
    c.set(x, base - 12, GOLD)


def draw_xilituzhao_temple(c, x, base):
    """Xilituzhao Temple: the Tibetan-Mongol lamasery — white plastered
    walls, red upper band, golden roof and a small white stupa."""
    white = rgb(232, 228, 212)
    red = rgb(146, 48, 38)
    gold_roof = rgb(202, 158, 56)
    dark = rgb(138, 128, 106)
    # stepped Tibetan-style white mass with red crown band
    c.fill_rect(x - 7, base - 6, x + 7, base, white)
    c.fill_rect(x - 5, base - 8, x + 5, base - 6, red)
    for wx in range(x - 5, x + 6, 3):
        c.fill_rect(wx, base - 4, wx, base - 2, INK)
    hip_roof(c, x - 6, x + 6, base - 8, 2, gold_roof)
    # white stupa at the side
    sx = x + 10
    c.fill_rect(sx - 1, base - 3, sx + 1, base, white)
    c.fill_ellipse(sx, base - 3, 2, 2, white)
    c.line(sx, base - 5, sx, base - 8, dark)
    c.set(sx, base - 9, GOLD)


def draw_hohhot_stadium(c, x, base):
    """Hohhot Stadium: a grassland-green bowl beneath a broad white ring,
    its rim lifted like a wind-bent felt canopy."""
    concrete = rgb(196, 192, 182)
    green = rgb(58, 126, 70)
    white = rgb(230, 230, 224)
    dark = rgb(142, 138, 130)
    width = 27
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 5, base - 4, x0 + width - 5, base - 2, green)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # felt-like canopy rising gently to one side
    c.fill_poly([(x0 + 1, base - 7), (x - 1, base - 9), (x0 + width - 1, base - 10), (x0 + width - 1, base - 8), (x0 + 1, base - 8)], white)
    c.line(x0 + 1, base - 7, x0 + width - 1, base - 10, dark)


def draw_inner_mongolia_museum(c, x, base):
    """Inner Mongolia Museum: the long steppe-modern slab whose sweeping
    wing-like roof carries the famous galloping horse silhouette."""
    stone = rgb(190, 178, 154)
    red = rgb(150, 58, 44)
    glass = rgb(72, 132, 164)
    dark = rgb(120, 110, 94)
    width = 20
    x0 = x - width // 2
    # elongated curved facade and red colonnade rhythm
    c.fill_rect(x0, base - 5, x0 + width, base, stone)
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base - 2, glass)
    for px in range(x0 + 1, x0 + width, 3):
        c.line(px, base - 5, px, base, red)
    # huge wing/sweep roof rising to the right
    c.fill_poly([(x0 - 1, base - 5), (x + 2, base - 9), (x0 + width + 1, base - 7), (x0 + width, base - 5)], rgb(206, 194, 166))
    c.line(x0 - 1, base - 5, x0 + width + 1, base - 7, dark)
    # tiny galloping horse crest: body, neck, legs
    c.line(x + 3, base - 10, x + 6, base - 9, dark)
    c.line(x + 6, base - 9, x + 7, base - 11, dark)
    c.line(x + 4, base - 9, x + 3, base - 8, dark)
    c.line(x + 5, base - 9, x + 6, base - 8, dark)


BESPOKE = {
    "hohhot": [
        ("five-pagoda-temple", draw_five_pagoda_temple, 20),
        ("dazhao-temple", draw_dazhao_temple, 56),
        ("xilituzhao-temple", draw_xilituzhao_temple, 94),
        ("hohhot-stadium", draw_hohhot_stadium, 130),
        ("inner-mongolia-museum", draw_inner_mongolia_museum, 162),
    ]
}
