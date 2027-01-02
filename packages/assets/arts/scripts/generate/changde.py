"""Bespoke landmark portraits for changde — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    INK,
    GOLD,
    GREY_TILE,
    RED_WALL,
    STONE,
    mosque,
    museum_box,
    office_slab,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_chengtoushan(c, x, base):
    """Chengtoushan: china's earliest city — the neolithic earthworks under a
    great protective white canopy shelter, grass-grown ancient ramparts."""
    earth = rgb(150, 120, 84)
    grass = rgb(104, 140, 92)
    white = rgb(236, 238, 240)
    dark = rgb(176, 178, 182)
    # the ancient ramparts — low grass-grown earth ring
    c.fill_poly([(x - 9, base), (x - 5, base - 3), (x + 5, base - 3), (x + 9, base)], grass)
    c.fill_poly([(x - 6, base), (x - 4, base - 2), (x + 4, base - 2), (x + 6, base)], earth)
    # the great protective canopy — modern white shell sheltering the dig
    c.fill_poly([(x - 5, base - 3), (x - 2, base - 8), (x + 4, base - 8), (x + 6, base - 3)], white)
    c.line(x - 2, base - 8, x + 4, base - 8, dark)
    c.line(x - 5, base - 3, x - 2, base - 8, dark)
    c.line(x + 4, base - 8, x + 6, base - 3, dark)
    # slender support legs
    c.line(x - 4, base - 3, x - 3, base - 6, dark)
    c.line(x + 4, base - 3, x + 4, base - 6, dark)


def draw_changde_museum(c, x, base):
    """Changde Museum: the dongting-lake city museum — white wave-form roof
    rolling over the block like lake water, horizontal slit windows."""
    white = rgb(234, 236, 238)
    dark = rgb(180, 182, 186)
    glass = rgb(100, 130, 155)
    width = 18
    x0 = x - width // 2
    # the block — horizontal slit windows
    c.fill_rect(x0, base - 5, x0 + width, base, white)
    c.line(x0, base - 2, x0 + width, base - 2, glass)
    c.line(x0, base - 4, x0 + width, base - 4, glass)
    # rolling wave roof — two dips and crests
    c.fill_ellipse(x0 + 5, base - 7, 5, 2, white)
    c.fill_ellipse(x0 + width - 5, base - 7, 5, 2, white)
    c.fill_rect(x0, base - 6, x0 + width, base - 5, white)
    c.line(x0, base - 8, x0 + width, base - 8, dark)


def draw_changde_stadium(c, x, base):
    """Changde Stadium: the willow-city arena — silver ring with leaf-like
    canopy panels radiating around the rim, open centre dark."""
    silver = rgb(214, 218, 222)
    dark = rgb(168, 172, 178)
    width = 24
    x0 = x - width // 2
    # dark open centre of the bowl
    c.fill_ellipse(x, base - 5, width // 2 - 4, 2, rgb(60, 66, 72))
    # silver ring mass
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, silver)
    c.line(x0 + 2, base - 4, x0 + width - 2, base - 4, dark)
    # radiating leaf canopy panels — alternating raised teeth
    for px in range(x0 + 2, x0 + width - 2, 3):
        c.fill_poly([(px, base - 4), (px + 1, base - 7), (px + 2, base - 4)], silver)
        c.line(px + 1, base - 7, px + 1, base - 6, dark)


def draw_changde_confucius_temple(c, x, base):
    """Changde Confucius Temple: the riverside wenmiao — vermilion gate wall,
    lingxing gate of stone before the hip-roofed hall."""
    red = rgb(160, 62, 46)
    dark = rgb(120, 44, 34)
    roof = rgb(80, 82, 88)
    stone = rgb(200, 196, 188)
    # stone lingxing gate — three posts two openings first
    c.line(x - 6, base, x - 6, base - 5, stone)
    c.line(x - 3, base, x - 3, base - 5, stone)
    c.line(x - 6, base - 5, x - 3, base - 5, stone)
    c.line(x - 7, base - 5, x - 2, base - 5, dark)
    # the vermilion hall behind — walls and hip roof
    c.fill_rect(x, base - 4, x + 6, base, red)
    c.fill_rect(x + 2, base - 3, x + 4, base, INK)
    c.fill_poly([(x - 1, base - 4), (x + 1, base - 8), (x + 5, base - 8), (x + 7, base - 4)], roof)
    c.line(x - 1, base - 4, x + 1, base - 8, INK)
    c.line(x + 5, base - 8, x + 7, base - 4, INK)


def draw_changde_mosque(c, x, base):
    """Changde Mosque: the historic hui mosque — grey-brick chinese courtyard
    hall, crescent finial rising over a tiled hip roof, moon-green trim."""
    brick = rgb(168, 166, 160)
    dark = rgb(128, 126, 120)
    green = rgb(78, 130, 88)
    roof = rgb(80, 82, 88)
    # grey-brick hall — chinese mass, arched entry
    c.fill_rect(x - 5, base - 4, x + 5, base, brick)
    c.line(x - 5, base - 4, x + 5, base - 4, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # tiled hip roof
    c.fill_poly([(x - 6, base - 4), (x - 4, base - 7), (x + 4, base - 7), (x + 6, base - 4)], roof)
    c.line(x - 6, base - 4, x - 4, base - 7, INK)
    c.line(x + 4, base - 7, x + 6, base - 4, INK)
    # the crescent finial — moon-green, rising over the ridge
    c.line(x, base - 7, x, base - 10, green)
    c.fill_circle(x + 1, base - 11, 1, green)
    c.fill_circle(x + 1, base - 11, 0, rgb(32, 34, 42))
    c.set(x, base - 11, rgb(32, 34, 42))
    # green trim line
    c.line(x - 5, base - 1, x + 5, base - 1, green)



BESPOKE = {
    "changde": [
        ("chengtoushan", draw_chengtoushan, 20),
        ("changde-museum", draw_changde_museum, 56),
        ("changde-stadium", draw_changde_stadium, 94),
        ("changde-confucius-temple", draw_changde_confucius_temple, 130),
        ("changde-mosque", draw_changde_mosque, 162),
    ]
}
