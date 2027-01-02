"""Bespoke landmark portraits for zhuhai — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    IMPERIAL_YELLOW,
    RED_WALL,
    cable_bridge,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_zhuhai_fisher_girl_statue(c, x, base):
    """Zhuhai Fisher Girl: the marble girl rising from the bay rocks, holding the
    bright pearl aloft in both hands."""
    marble = rgb(228, 226, 218)
    sea = rgb(72, 120, 158)
    rock = rgb(150, 142, 128)
    c.fill_rect(x - 8, base - 1, x + 8, base, sea)
    c.fill_rect(x - 2, base - 2, x + 2, base - 1, rock)
    # figure: flowing drape + torso + raised arms forming a V
    c.fill_poly(
        [(x - 1, base - 2), (x - 1, base - 8), (x + 1, base - 8), (x + 2, base - 2)],
        marble,
    )
    c.set(x, base - 9, marble)
    c.set(x - 1, base - 10, marble)
    c.set(x + 1, base - 10, marble)
    # the pearl
    c.fill_circle(x, base - 11, 1, GOLD)


def draw_jintai_temple(c, x, base):
    """Jintai Temple: the monastery climbing Huangyang Mountain — golden roofs
    stepping up a forested slope above the reservoir."""
    hill = rgb(72, 116, 74)
    red = rgb(158, 58, 42)
    yellow = rgb(204, 158, 52)
    dark = rgb(104, 74, 36)
    water = rgb(62, 116, 154)
    c.fill_rect(x - 12, base - 1, x + 12, base, water)
    c.fill_poly([(x - 12, base - 1), (x + 1, base - 14), (x + 12, base - 1)], hill)
    for ox, oy, w in ((-5, 3, 5), (-1, 7, 6), (4, 11, 5)):
        yy = base - oy
        c.fill_rect(x + ox - w // 2, yy - 2, x + ox + w // 2, yy, red)
        c.fill_poly([(x + ox - w // 2 - 1, yy - 2), (x + ox, yy - 5), (x + ox + w // 2 + 1, yy - 2)], yellow)
        c.line(x + ox - w // 2, yy - 2, x + ox + w // 2, yy - 2, dark)
    c.line(x - 8, base - 1, x + 5, base - 12, rgb(190, 178, 150))


def draw_zhuhai_grand_theatre(c, x, base):
    """Zhuhai Grand Theatre: the sun-and-moon shells on the island — two great
    curved white shell forms rising from the sea wall."""
    shell = rgb(238, 236, 230)
    dark = rgb(198, 196, 190)
    sea = rgb(72, 120, 158)
    c.fill_rect(x - 12, base - 1, x + 12, base, sea)
    c.fill_rect(x - 9, base - 2, x + 9, base - 1, rgb(180, 174, 164))
    # two shells — big and small, curved crescents
    for ox, h in ((-4, 10), (3, 7)):
        for dy in range(h):
            bend = ox + dy // 3
            c.fill_rect(x + bend, base - 2 - dy, x + bend + 1, base - 2 - dy, shell)
            c.set(x + bend + 2, base - 2 - dy, dark)


def draw_zhuhai_stadium(c, x, base):
    """Zhuhai Stadium: the seaside sports bowl — white shell-like roof arcs
    over blue seating, echoing the city's island shoreline."""
    concrete = rgb(176, 174, 164)
    dark = rgb(102, 106, 104)
    blue = rgb(58, 116, 168)
    white = rgb(232, 232, 224)
    grass = rgb(62, 132, 83)
    c.fill_ellipse(x, base - 4, 14, 5, concrete)
    c.fill_ellipse(x, base - 4, 11, 3, blue)
    c.fill_ellipse(x, base - 4, 8, 2, grass)
    for ox, h in ((-8, 2), (-4, 4), (0, 5), (4, 4), (8, 2)):
        c.fill_poly([(x + ox - 2, base - 7), (x + ox, base - 8 - h), (x + ox + 2, base - 7)], white)
    c.line(x - 12, base - 7, x + 12, base - 7, dark)
    c.line(x - 10, base - 8, x + 10, base - 8, rgb(178, 182, 178))


def draw_hong_kong_zhuhai_macau_bridge(c, x, base):
    """Hong Kong Zhuhai Macau Bridge: the sea crossing's signature navigation
    spans — white dolphin-loop towers, sail towers and fan cables above the bay."""
    steel = rgb(226, 228, 226)
    dark = rgb(146, 154, 158)
    sea = rgb(58, 116, 158)
    c.fill_rect(x - 16, base - 1, x + 16, base, sea)
    c.fill_rect(x - 15, base - 3, x + 15, base - 2, steel)
    for tx in (x - 8, x + 7):
        c.line(tx, base - 3, tx - 2, base - 12, steel)
        c.line(tx + 2, base - 3, tx + 3, base - 12, steel)
        c.fill_poly([(tx - 2, base - 12), (tx, base - 14), (tx + 3, base - 12)], steel)
        c.set(tx, base - 11, sea)
    for tx in (x - 8, x + 7):
        for dx in range(-5, 6, 2):
            c.line(tx, base - 10, tx + dx, base - 3, dark)
    c.line(x - 15, base - 3, x + 15, base - 3, dark)

BESPOKE = {
    "zhuhai": [
        ("zhuhai-fisher-girl-statue", draw_zhuhai_fisher_girl_statue, 20),
        ("jintai-temple", draw_jintai_temple, 56),
        ("zhuhai-grand-theatre", draw_zhuhai_grand_theatre, 94),
        ("zhuhai-stadium", draw_zhuhai_stadium, 130),
        ("hong-kong-zhuhai-macau-bridge", draw_hong_kong_zhuhai_macau_bridge, 162),
    ]
}
