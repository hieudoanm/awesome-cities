"""Bespoke landmark portraits for hangzhou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    GREY_TILE,
    IMPERIAL_YELLOW,
    INK,
    RED_WALL,
    cable_bridge,
    hip_roof,
    pagoda,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_leifeng_pagoda(c, x, base):
    """Leifeng Pagoda: the rebuilt copper-roofed octagonal pagoda on the south
    shore of West Lake — five dark bronze tiers over the ancient ruin case."""
    bronze = rgb(120, 90, 64)
    copper = rgb(150, 96, 56)
    w = 7
    y = base
    for _ in range(5):
        c.fill_rect(x - w // 2, y - 2, x + w // 2, y, bronze)
        c.set(x, y - 1, rgb(238, 200, 120))
        hip_roof(c, x - w // 2 - 2, x + w // 2 + 2, y - 2, 2, copper)
        y -= 4
        w = max(3, w - 1)
    c.line(x, y + 1, x, y - 2, INK)
    c.set(x, y - 3, GOLD)


def draw_lingyin_temple(c, x, base):
    """Lingyin Temple: the grand double-eaved main hall deep in the forest —
    massive sweeping hip roofs in two tiers, red lantern row along the front,
    incense-grey stone steps."""
    timber = rgb(150, 84, 52)
    roof = rgb(88, 90, 96)
    dark = rgb(64, 66, 72)
    red = rgb(190, 50, 40)
    # stone steps — incense-grey forecourt
    c.fill_rect(x - 7, base - 1, x + 7, base, rgb(150, 152, 150))
    # the hall body — wide timber grid
    c.fill_rect(x - 6, base - 6, x + 6, base - 1, timber)
    for px in range(x - 5, x + 6, 2):
        c.line(px, base - 6, px, base - 1, dark)
    # lower eave sweep — first of the two roof tiers
    c.fill_poly([(x - 8, base - 6), (x - 6, base - 9), (x + 6, base - 9), (x + 8, base - 6)], roof)
    c.line(x - 8, base - 6, x - 6, base - 9, dark)
    c.line(x + 6, base - 9, x + 8, base - 6, dark)
    # upper tier — the second great hip roof
    c.fill_rect(x - 4, base - 11, x + 4, base - 9, timber)
    c.fill_poly([(x - 6, base - 11), (x - 4, base - 14), (x + 4, base - 14), (x + 6, base - 11)], roof)
    c.line(x - 6, base - 11, x - 4, base - 14, dark)
    c.line(x + 4, base - 14, x + 6, base - 11, dark)
    # upturned eave corners
    c.set(x - 8, base - 7, dark)
    c.set(x + 8, base - 7, dark)
    # red lantern row along the front
    for px in (x - 4, x - 1, x + 2):
        c.fill_circle(px, base - 5, 0, red)
        c.set(px, base - 4, red)


def draw_liuhe_pagoda(c, x, base):
    """Liuhe Pagoda: multi-eaved pagoda — stacked storeys, flying roofs, finial mast."""
    pagoda(c, x, base, 4, 7, RED_WALL, GREY_TILE)


def draw_west_lake_causeway_bridge(c, x, base):
    """West Lake Causeway: the long low stone embankment across the lake —
    willow-green banks, small arched moon bridge mid-span, still water."""
    stone = rgb(200, 196, 186)
    dark = rgb(158, 154, 146)
    water = rgb(96, 132, 164)
    willow = rgb(104, 140, 92)
    width = 24
    x0 = x - width // 2
    # the lake — water band
    c.fill_rect(x0, base - 1, x0 + width, base, water)
    # long low causeway — flat stone embankment line
    c.fill_rect(x0, base - 3, x0 + width, base - 2, stone)
    c.line(x0, base - 3, x0 + width, base - 3, dark)
    # the small arched moon bridge mid-span — one hump
    c.fill_ellipse(x, base - 3, 3, 2, stone)
    c.line(x - 3, base - 5, x + 3, base - 5, dark)
    # balustrade posts along the embankment
    for px in range(x0 + 1, x0 + width, 4):
        c.set(px, base - 4, dark)
    # willow tufts at either end
    for px in (x0 + 1, x0 + width - 2):
        c.fill_circle(px, base - 6, 1, willow)
        c.line(px, base - 4, px, base - 5, rgb(88, 70, 50))


def draw_hangzhou_olympic_stadium(c, x, base):
    """Hangzhou Olympic Stadium: the Big Lotus — white overlapping petals in
    two rings blooming around the bowl, the asian games cauldron flower."""
    white = rgb(238, 240, 242)
    dark = rgb(182, 186, 192)
    width = 26
    x0 = x - width // 2
    # dark inner bowl visible between petals
    c.fill_ellipse(x, base - 6, width // 2 - 3, 2, rgb(70, 76, 84))
    # outer petal ring — big overlapping white shells
    for px in range(x0 + 3, x0 + width - 2, 4):
        c.fill_ellipse(px, base - 7, 2, 3, white)
        c.line(px, base - 10, px, base - 4, dark)
    # inner petal ring — smaller shells offset between the outer
    for px in range(x0 + 5, x0 + width - 3, 4):
        c.fill_ellipse(px, base - 6, 1, 2, white)
    # bowl base
    c.fill_rect(x0 + 4, base - 3, x0 + width - 4, base, white)
    c.line(x0 + 4, base - 3, x0 + width - 4, base - 3, dark)



BESPOKE = {
    "hangzhou": [
        ("leifeng-pagoda", draw_leifeng_pagoda, 20),
        ("lingyin-temple", draw_lingyin_temple, 56),
        ("liuhe-pagoda", draw_liuhe_pagoda, 94),
        ("west-lake-causeway-bridge", draw_west_lake_causeway_bridge, 130),
        ("hangzhou-olympic-stadium", draw_hangzhou_olympic_stadium, 162),
    ]
}
