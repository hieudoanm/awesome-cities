"""Bespoke landmark portraits for taian — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    rgb,
    STONE,
    museum_box,
    paifang,
    stadium_bowl,
    temple_hall,
)


def draw_dai_temple(c, x, base):
    """Dai Temple: the imperial walled palace of Mount Tai — long red enclosure
    and the double-eaved yellow Tiankuang Hall on its marble terrace."""
    red = rgb(150, 54, 40)
    darkred = rgb(102, 38, 30)
    yellow = rgb(202, 158, 52)
    ochre = rgb(146, 108, 40)
    marble = rgb(206, 200, 184)
    ink = rgb(31, 42, 55)
    c.fill_rect(x - 11, base - 2, x + 11, base, red)
    c.fill_rect(x - 7, base - 3, x + 7, base - 2, marble)
    c.fill_rect(x - 6, base - 7, x + 6, base - 3, red)
    for px in range(x - 5, x + 6, 2):
        c.line(px, base - 6, px, base - 3, darkred)
    c.fill_rect(x - 1, base - 5, x + 1, base - 3, ink)
    c.fill_rect(x - 7, base - 8, x + 7, base - 7, darkred)
    c.fill_poly([(x - 8, base - 8), (x, base - 11), (x + 8, base - 8), (x + 6, base - 7), (x - 6, base - 7)], yellow)
    c.fill_poly([(x - 5, base - 11), (x, base - 14), (x + 5, base - 11)], yellow)
    c.line(x - 4, base - 9, x + 4, base - 9, ochre)


def draw_taishan_red_gate_temple(c, x, base):
    """Taishan Red Gate: the mountain ascent gateway — red gatehouse spanning the
    pilgrim path, wall and arch."""
    paifang(c, x, base, 9)


def draw_taian_museum(c, x, base):
    """Taishan Museum: square stone-pavilion volumes stepping like the mountain
    contours, heavy pillars and rock-colored faces."""
    stone = rgb(162, 154, 138)
    dark = rgb(100, 96, 86)
    glass = rgb(70, 124, 156)
    granite = rgb(190, 184, 168)
    c.fill_rect(x - 10, base - 1, x + 10, base, dark)
    c.fill_rect(x - 9, base - 6, x - 2, base - 1, stone)
    c.fill_rect(x - 3, base - 8, x + 4, base - 1, granite)
    c.fill_rect(x + 4, base - 5, x + 9, base - 1, stone)
    c.fill_poly([(x - 3, base - 8), (x + 1, base - 11), (x + 4, base - 8)], stone)
    c.fill_rect(x - 1, base - 6, x + 2, base - 1, glass)
    for px in (x - 8, x - 5, x + 5, x + 8):
        c.line(px, base - 4, px, base - 1, dark)
    c.line(x - 9, base - 6, x - 2, base - 6, dark)
    c.line(x + 4, base - 5, x + 9, base - 5, dark)


def draw_taian_stadium(c, x, base):
    """Taian Stadium: the new asymmetric saddle-shaped bowl beneath Mount Tai —
    blue-and-yellow seats and a rim rising like the mountain ridge."""
    concrete = rgb(174, 172, 162)
    dark = rgb(100, 104, 102)
    blue = rgb(58, 112, 168)
    yellow = rgb(204, 158, 48)
    roof = rgb(228, 228, 220)
    c.fill_ellipse(x, base - 4, 14, 5, concrete)
    c.fill_ellipse(x, base - 4, 11, 3, blue)
    c.fill_ellipse(x - 3, base - 4, 5, 2, yellow)
    c.fill_ellipse(x, base - 4, 7, 2, rgb(62, 132, 83))
    c.fill_poly([(x - 13, base - 7), (x - 5, base - 11), (x + 2, base - 9), (x + 8, base - 12), (x + 13, base - 7), (x + 10, base - 6), (x - 10, base - 6)], roof)
    c.line(x - 13, base - 7, x - 5, base - 11, dark)
    c.line(x - 5, base - 11, x + 8, base - 12, dark)


def draw_taishan_azure_clouds_temple(c, x, base):
    """Taishan Azure Clouds Temple: Bixia's summit shrine — red walls and golden
    roofs perched on the dark stone crest above the pilgrim stair."""
    mountain = rgb(92, 96, 86)
    rock = rgb(122, 118, 104)
    red = rgb(154, 56, 40)
    yellow = rgb(202, 158, 52)
    ink = rgb(31, 42, 55)
    gold = rgb(228, 175, 55)
    c.fill_poly([(x - 12, base), (x - 2, base - 12), (x + 10, base)], mountain)
    c.fill_poly([(x - 5, base - 6), (x - 2, base - 12), (x + 5, base - 7)], rock)
    c.line(x - 8, base - 1, x - 1, base - 9, rgb(194, 184, 158))
    c.fill_rect(x - 3, base - 14, x + 5, base - 10, red)
    c.fill_rect(x, base - 12, x + 2, base - 10, ink)
    c.fill_poly([(x - 5, base - 14), (x + 1, base - 17), (x + 7, base - 14), (x + 5, base - 13), (x - 3, base - 13)], yellow)
    c.line(x - 3, base - 15, x + 5, base - 15, rgb(146, 108, 40))
    c.line(x + 1, base - 17, x + 1, base - 19, gold)

BESPOKE = {
    "taian": [
        ("dai-temple", draw_dai_temple, 20),
        ("taishan-red-gate-temple", draw_taishan_red_gate_temple, 56),
        ("taian-museum", draw_taian_museum, 94),
        ("taian-stadium", draw_taian_stadium, 130),
        ("taishan-azure-clouds-temple", draw_taishan_azure_clouds_temple, 162),
    ]
}
