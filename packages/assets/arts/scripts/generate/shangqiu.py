"""Bespoke landmark portraits for shangqiu — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    city_wall,
    hip_roof,
    museum_box,
    paifang,
    rgb,
    temple_hall,
)


def draw_gongchen_gate(c, x, base):
    """Gongchen Gate, Guidefu: the broad north gate of Shangqiu's Ming
    brick city — squat tower, deep central arch, long crenellated wall."""
    city_wall(c, x, base, 22, height=6)
    # the squat broadened roof mass characteristic of the rebuilt gatehouse
    c.fill_rect(x - 3, base - 11, x + 3, base - 9, RED_WALL)
    hip_roof(c, x - 5, x + 5, base - 11, 2, GREY_TILE)


def draw_guidefu_confucian_temple(c, x, base):
    """Guidefu Confucian Temple: Henan's great surviving wenmiao —
    the broad red Dacheng hall under a heavy double hip roof."""
    temple_hall(c, x, base, 15, RED_WALL, GREY_TILE, roof_rise=4)
    hip_roof(c, x - 5, x + 5, base - 9, 2, GREY_TILE)


def draw_yingtian_academy(c, x, base):
    """Yingtian Academy: the Song-dynasty academy — memorial arch before
    a quiet grey-tiled lecture hall."""
    paifang(c, x - 4, base, 8, RED_WALL, GREY_TILE)
    temple_hall(c, x + 5, base, 7, rgb(176, 92, 58), GREY_TILE, roof_rise=2, steps=False)


def draw_ebo_terrace(c, x, base):
    """Ebo Terrace: the ancient fire-star observatory — high rammed-earth
    terrace carrying a small brick shrine."""
    earth = rgb(174, 132, 88)
    c.fill_poly([(x - 8, base), (x - 5, base - 8), (x + 5, base - 8), (x + 8, base)], earth)
    c.line(x - 5, base - 8, x + 5, base - 8, rgb(132, 96, 62))
    temple_hall(c, x, base - 8, 5, RED_WALL, GREY_TILE, roof_rise=2, steps=False)


def draw_shangqiu_museum(c, x, base):
    """Shangqiu Museum: the China Shang Culture museum — broad modern
    mass with a shallow pitched bronze-dark roof."""
    museum_box(c, x, base, 18, rgb(188, 170, 140), rgb(104, 86, 64), "pitch")


BESPOKE = {
    "shangqiu": [
        ("gongchen-gate-shangqiu", draw_gongchen_gate, 20),
        ("guide-fu-confucian-temple", draw_guidefu_confucian_temple, 56),
        ("yingtian-academy", draw_yingtian_academy, 94),
        ("ebo-terrace", draw_ebo_terrace, 130),
        ("shangqiu-museum", draw_shangqiu_museum, 162),
    ]
}
