"""Bespoke landmark portraits for pyongyang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    TEMPLE_GREEN,
    hip_roof,
    rgb,
    shade,
)


def draw_juche_tower(c, x, base):
    """Juche Tower: the granite torch tower on the Taedong — tapered stone column
    carrying the great red flame."""
    stone = rgb(216, 208, 194)
    flame = rgb(220, 70, 40)
    c.fill_rect(x - 3, base - 1, x + 3, base, shade(stone, 0.85))
    for dy in range(13):
        spread = 2 if dy < 5 else 1
        c.fill_rect(x - spread, base - 2 - dy, x + spread, base - 2 - dy, stone)
    # the torch flame
    c.fill_rect(x - 1, base - 16, x + 1, base - 15, flame)
    c.set(x, base - 17, flame)
    c.set(x - 1, base - 15, rgb(240, 150, 60))


def draw_ryugyong_hotel(c, x, base):
    """Ryugyong Hotel: pyongyang's 105-story pyramid — the vast triangular glass
    mass tapering to the broadcast tip."""
    glass = rgb(160, 186, 200)
    dark = rgb(118, 146, 162)
    for dy in range(16):
        spread = 7 - dy * 7 // 16
        c.fill_rect(x - spread, base - dy, x + spread, base - dy, glass)
        if dy % 4 == 0:
            c.line(x - spread, base - dy, x + spread, base - dy, dark)
    c.set(x, base - 16, dark)


def draw_arch_of_triumph_pyongyang(c, x, base):
    """Arch of Triumph Pyongyang: the monumental granite arch — wider than the
    parisian original, single vault, attic frieze."""
    stone = rgb(210, 202, 188)
    dark = rgb(168, 160, 146)
    c.fill_rect(x - 6, base - 10, x - 3, base, stone)
    c.fill_rect(x + 3, base - 10, x + 6, base, stone)
    c.fill_rect(x - 6, base - 12, x + 6, base - 10, stone)
    c.line(x - 6, base - 12, x + 6, base - 12, dark)
    c.fill_rect(x - 4, base - 14, x + 4, base - 12, stone)
    c.line(x - 2, base - 6, x + 2, base - 6, dark)
    c.fill_rect(x - 2, base - 5, x + 2, base, rgb(120, 112, 100))
    c.set(x - 2, base - 6, rgb(120, 112, 100))
    c.set(x + 2, base - 6, rgb(120, 112, 100))


def draw_grand_peoples_study_house(c, x, base):
    """Grand People's Study House: the national library — grand korean hip-and-
    gable roofs in green tile over the wide white facade."""
    white = rgb(236, 234, 226)
    y = base - 4
    c.fill_rect(x - 9, y - 4, x + 9, base, white)
    for wx in range(x - 7, x + 8, 3):
        c.fill_rect(wx, y - 2, wx + 1, base - 2, rgb(140, 170, 200))
    hip_roof(c, x - 10, x + 10, y - 4, 3, TEMPLE_GREEN)
    hip_roof(c, x - 5, x + 5, y - 7, 2, TEMPLE_GREEN)
    c.set(x, y - 9, GOLD)


def draw_rungrado_may_day_stadium(c, x, base):
    """Rungrado May Day Stadium: the world's largest — sixteen scalloped petal
    arches ringing the bowl like a magnolia blossom."""
    concrete = rgb(186, 180, 168)
    shell = rgb(224, 222, 214)
    dark = rgb(144, 138, 126)
    c.fill_rect(x - 14, base - 6, x + 14, base, concrete)
    c.line(x - 14, base - 2, x + 14, base - 2, dark)
    # the petal arches — repeated scallops over the rim
    for px in range(x - 13, x + 14, 4):
        c.fill_poly(
            [(px, base - 6), (px + 2, base - 11), (px + 4, base - 6)],
            shell,
        )
        c.line(px, base - 6, px + 2, base - 11, dark)
        c.line(px + 2, base - 11, px + 4, base - 6, dark)


BESPOKE = {
    "pyongyang": [
        ("juche-tower", draw_juche_tower, 20),
        ("ryugyong-hotel", draw_ryugyong_hotel, 56),
        ("arch-of-triumph-pyongyang", draw_arch_of_triumph_pyongyang, 94),
        ("grand-peoples-study-house", draw_grand_peoples_study_house, 130),
        ("rungrado-may-day-stadium", draw_rungrado_may_day_stadium, 162),
    ]
}
