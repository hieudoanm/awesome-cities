"""Bespoke landmark portraits for nanchang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    GREY_TILE,
    RED_WALL,
    STONE,
    TEMPLE_GREEN,
    ferris_wheel,
    hip_roof,
    monument_column,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_tengwang_pavilion(c, x, base):
    """Tengwang Pavilion: the prince teng's riverside pavilion — grand green-tiled
    triple eaves over red columns, on its high stone platform by the Gan river."""
    c.fill_rect(x - 7, base - 2, x + 7, base, STONE)
    y = base - 2
    w = 11
    for _ in range(3):
        c.fill_rect(x - w // 2, y - 2, x + w // 2, y, RED_WALL)
        for cx in range(x - w // 2 + 1, x + w // 2, 3):
            c.set(cx, y - 1, rgb(238, 226, 200))
        hip_roof(c, x - w // 2 - 2, x + w // 2 + 2, y - 2, 2, TEMPLE_GREEN)
        y -= 4
        w -= 4
    c.set(x, y - 1, GOLD)


def draw_nanchang_star_wheel(c, x, base):
    """Nanchang Star: the giant ferris wheel on the gan river bank — once the
    world's tallest, rim lit like a second sun."""
    ferris_wheel(c, x, base, 10, rgb(210, 200, 160))


def draw_bayi_monument(c, x, base):
    """Bayi Monument: nanchang's uprising memorial — the tall granite obelisk of
    the people's army birthplace, rifle-and-flag crest."""
    monument_column(c, x, base, 14)


def draw_nanchang_stadium(c, x, base):
    """Nanchang Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 24, "partial")


def draw_youmin_temple(c, x, base):
    """Youmin Temple: chinese temple hall — columned body under a heavy hip roof
    with lifted eaves."""
    temple_hall(c, x, base, 11, RED_WALL, GREY_TILE)


BESPOKE = {
    "nanchang": [
        ("tengwang-pavilion", draw_tengwang_pavilion, 20),
        ("nanchang-star-wheel", draw_nanchang_star_wheel, 56),
        ("bayi-monument", draw_bayi_monument, 94),
        ("nanchang-stadium", draw_nanchang_stadium, 130),
        ("youmin-temple", draw_youmin_temple, 162),
    ]
}
