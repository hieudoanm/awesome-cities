"""Bespoke landmark portraits for shiyan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    GREY_TILE,
    IMPERIAL_YELLOW,
    INK,
    RED_WALL,
    hip_roof,
    paifang,
    rgb,
    temple_hall,
)


def draw_wudang_golden_hall(c, x, base):
    """Wudang Golden Hall: the 1416 gilded bronze palace on Tianzhu
    Peak — miniature double-eaved metal hall on a stone summit terrace."""
    stone = rgb(154, 146, 132)
    bronze = rgb(196, 142, 48)
    darkgold = rgb(142, 98, 34)
    c.fill_rect(x - 7, base - 2, x + 7, base, stone)
    c.fill_rect(x - 3, base - 6, x + 3, base - 2, bronze)
    for px in range(x - 2, x + 3, 2):
        c.line(px, base - 6, px, base - 2, darkgold)
    hip_roof(c, x - 5, x + 5, base - 6, 2, bronze)
    hip_roof(c, x - 3, x + 3, base - 9, 1, bronze, ridge=False)
    c.line(x, base - 10, x, base - 12, GOLD)


def draw_zixiao_temple(c, x, base):
    """Zixiao Palace: Wudang's grand purple-cloud hall — wide red
    imperial hall on tiered terraces beneath a golden double roof."""
    c.fill_rect(x - 9, base - 1, x + 9, base, rgb(164, 150, 128))
    c.fill_rect(x - 7, base - 3, x + 7, base - 1, rgb(176, 162, 140))
    temple_hall(c, x, base - 3, 13, RED_WALL, IMPERIAL_YELLOW, roof_rise=4, steps=False)
    hip_roof(c, x - 4, x + 4, base - 11, 2, IMPERIAL_YELLOW, ridge=False)


def draw_nanyan_temple(c, x, base):
    """Nanyan Palace: the cliff-built stone hall with the dragon-head
    incense beam projecting over the void."""
    cliff = rgb(128, 112, 92)
    c.fill_poly([(x - 10, base), (x - 7, base - 13), (x - 2, base - 12), (x + 2, base),], cliff)
    # stone palace embedded in the cliff face
    c.fill_rect(x - 5, base - 9, x + 2, base - 3, rgb(180, 168, 146))
    hip_roof(c, x - 6, x + 3, base - 9, 2, GREY_TILE)
    c.fill_rect(x - 2, base - 5, x, base - 3, INK)
    # the famous projecting dragon-head incense spur
    c.line(x + 2, base - 6, x + 9, base - 6, rgb(168, 156, 136))
    c.set(x + 10, base - 7, GOLD)


def draw_yuxu_palace_gate(c, x, base):
    """Yuxu Palace gate: the great ruined Wudang complex's surviving
    red memorial gateway with imperial tiled roofs."""
    paifang(c, x, base, 13, RED_WALL, IMPERIAL_YELLOW)


def draw_danjiangkou_dam(c, x, base):
    """Danjiangkou Dam: the long concrete gravity dam — stepped spillway
    bays releasing the Han River."""
    concrete = rgb(178, 180, 174)
    dark = rgb(126, 130, 126)
    water = rgb(76, 130, 166)
    c.fill_rect(x - 13, base - 8, x + 13, base, concrete)
    for bx in range(x - 10, x + 11, 5):
        c.fill_rect(bx, base - 6, bx + 1, base, water)
        c.line(bx + 1, base - 6, bx + 1, base, rgb(160, 198, 214))
    c.fill_rect(x - 13, base - 9, x + 13, base - 8, dark)
    for px in range(x - 11, x + 12, 4):
        c.line(px, base - 8, px, base, dark)


BESPOKE = {
    "shiyan": [
        ("wudang-golden-hall", draw_wudang_golden_hall, 20),
        ("zixiao-temple", draw_zixiao_temple, 56),
        ("nanyan-temple", draw_nanyan_temple, 94),
        ("yuxu-palace-gate", draw_yuxu_palace_gate, 130),
        ("danjiangkou-dam", draw_danjiangkou_dam, 162),
    ]
}
