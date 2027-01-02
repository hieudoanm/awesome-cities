"""Bespoke landmark portraits for baotou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    GREY_TILE,
    INK,
    RED_WALL,
    WHITE_WALL,
    hip_roof,
    museum_box,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_wudang_zhao_monastery(c, x, base):
    """Wudangzhao Lamasery: Inner Mongolia's great Tibetan monastery —
    white flat-roofed terraces climbing the valley, red central hall,
    small golden roof."""
    # stepped Tibetan terrace masses
    for tier, (w, y) in enumerate(((17, base), (13, base - 4), (9, base - 7))):
        c.fill_rect(x - w // 2, y - 3, x + w // 2, y, WHITE_WALL)
        c.line(x - w // 2, y - 3, x + w // 2, y - 3, rgb(172, 164, 148))
    # tiny square windows punched into the white walls
    for wx in range(x - 7, x + 8, 3):
        c.set(wx, base - 2, INK)
    for wx in range(x - 5, x + 6, 3):
        c.set(wx, base - 6, INK)
    # red central assembly hall and gilded chinese roof
    c.fill_rect(x - 4, base - 12, x + 4, base - 7, rgb(132, 52, 42))
    hip_roof(c, x - 5, x + 5, base - 12, 2, rgb(198, 154, 56))


def draw_meidaizhao_monastery(c, x, base):
    """Meidaizhao: the fortified monastery-city — crenellated walls
    around a Chinese-roofed Tibetan hall."""
    brick = rgb(164, 140, 108)
    c.fill_rect(x - 10, base - 5, x + 10, base, brick)
    for mx in range(x - 10, x + 11, 2):
        c.set(mx, base - 6, brick)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    c.fill_rect(x - 5, base - 9, x + 5, base - 5, WHITE_WALL)
    hip_roof(c, x - 6, x + 6, base - 9, 2, GREY_TILE)
    c.set(x, base - 11, GOLD)


def draw_baotou_museum(c, x, base):
    """Baotou Museum: the broad civic slab whose long shallow curved
    roof echoes the steppe horizon."""
    museum_box(c, x, base, 18, rgb(188, 178, 158), rgb(104, 112, 108), "curve")


def draw_kundulun_monastery(c, x, base):
    """Kundulun Monastery: Tibetan white assembly block with the red
    band and golden roof ornaments."""
    c.fill_rect(x - 8, base - 7, x + 8, base, WHITE_WALL)
    c.fill_rect(x - 8, base - 8, x + 8, base - 7, rgb(132, 52, 42))
    for wx in range(x - 6, x + 7, 3):
        c.fill_rect(wx, base - 4, wx + 1, base - 2, INK)
    hip_roof(c, x - 5, x + 5, base - 10, 2, rgb(198, 154, 56))
    for fx in (x - 7, x + 7):
        c.line(fx, base - 8, fx, base - 12, GOLD)


def draw_baotou_olympic_sports_center(c, x, base):
    """Baotou Olympic Sports Center: the 39,000-seat oval with a light
    steel shell and warm steppe-colored rim band."""
    stadium_bowl(c, x, base, 32, "full", shell=rgb(224, 218, 204), band=rgb(184, 104, 58))


BESPOKE = {
    "baotou": [
        ("wudang-zhao-monastery", draw_wudang_zhao_monastery, 20),
        ("meidaizhao-monastery", draw_meidaizhao_monastery, 56),
        ("baotou-museum", draw_baotou_museum, 94),
        ("kundulun-monastery", draw_kundulun_monastery, 130),
        ("baotou-olympic-sports-center", draw_baotou_olympic_sports_center, 162),
    ]
}
