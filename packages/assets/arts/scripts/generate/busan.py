"""Bespoke landmark portraits for busan — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    RED_WALL,
    office_slab,
    pagoda,
    rgb,
    stadium_bowl,
    temple_hall,
    tv_tower,
)


def draw_busan_tower(c, x, base):
    """Busan Tower: the needle atop yongdusan hill — slim white shaft, observation
    crown, flag mast."""
    hill = rgb(108, 130, 88)
    c.fill_poly(
        [(x - 7, base), (x, base - 3), (x + 7, base)],
        hill,
    )
    tv_tower(c, x, base - 2, 14, rgb(230, 228, 222))


def draw_haedong_yonggungsa(c, x, base):
    """Haedong Yonggungsa: the seaside temple of busan — pagoda and halls perched
    on the coastal rocks above the waves."""
    rock = rgb(150, 140, 122)
    sea = rgb(60, 110, 155)
    c.fill_rect(x - 9, base - 1, x + 9, base, sea)
    c.fill_rect(x - 4, base - 3, x + 5, base - 1, rock)
    c.set(x - 5, base - 2, rock)
    # small temple hall + pagoda on the rocks
    temple_hall(c, x + 2, base - 3, 7, RED_WALL, GREY_TILE, steps=False)
    pagoda(c, x - 3, base - 3, 2, 3, RED_WALL, GREY_TILE)


def draw_gwangan_bridge(c, x, base):
    """Gwangan Bridge: busan's double-deck suspension bridge over the beach bay —
    diamond towers, long luminous span."""
    steel = rgb(200, 202, 208)
    cable = rgb(150, 152, 160)
    water = rgb(60, 110, 155)
    c.fill_rect(x - 15, base - 1, x + 15, base, water)
    # double deck
    c.fill_rect(x - 14, base - 3, x + 14, base - 2, steel)
    c.fill_rect(x - 14, base - 5, x + 14, base - 4, steel)
    for tx in (x - 8, x + 8):
        c.line(tx, base - 5, tx, base - 13, steel)
        c.line(tx + 1, base - 5, tx + 1, base - 13, steel)
    for dx in range(-8, 9):
        sag = 3 - (dx * dx) * 2 // 64
        c.set(x + dx, base - 9 + sag, cable)


def draw_busan_asiad_stadium(c, x, base):
    """Busan Asiad Stadium: the marine-city cable dome — rolling white waves
    over a circular bowl ringed by the open Saturn-like deck."""
    white = rgb(232, 232, 226)
    dark = rgb(154, 160, 164)
    blue = rgb(64, 122, 166)
    grass = rgb(62, 132, 83)
    concrete = rgb(176, 176, 168)
    c.fill_ellipse(x, base - 4, 15, 5, concrete)
    c.fill_ellipse(x, base - 4, 12, 3, blue)
    c.fill_ellipse(x, base - 4, 8, 2, grass)
    c.fill_ellipse(x, base - 7, 16, 3, white)
    c.fill_ellipse(x, base - 7, 10, 2, rgb(198, 204, 204))
    for dx in range(-13, 14, 4):
        lift = 2 - abs(dx) // 5
        c.line(x + dx, base - 8 - lift, x + dx + 2, base - 7 - lift, dark)
    c.line(x - 16, base - 6, x + 16, base - 6, dark)
    for px in range(x - 14, x + 15, 7):
        c.line(px, base - 6, px, base - 1, dark)


def draw_jagalchi_market(c, x, base):
    """Jagalchi Market: the seven-storey waterfront fish market — long glass
    hall facing the harbor under the soaring seagull-wing roof."""
    glass = rgb(82, 138, 168)
    darkglass = rgb(52, 92, 118)
    white = rgb(232, 232, 226)
    dark = rgb(150, 156, 158)
    sea = rgb(58, 112, 154)
    c.fill_rect(x - 13, base - 1, x + 13, base, sea)
    c.fill_rect(x - 10, base - 7, x + 10, base - 1, glass)
    for yy in range(base - 6, base - 1, 2):
        c.line(x - 10, yy, x + 10, yy, darkglass)
    for px in range(x - 8, x + 9, 4):
        c.line(px, base - 7, px, base - 1, darkglass)
    c.fill_poly([(x - 12, base - 7), (x - 2, base - 12), (x + 10, base - 9), (x + 13, base - 7)], white)
    c.fill_poly([(x - 12, base - 7), (x - 6, base - 10), (x + 2, base - 7)], rgb(212, 214, 210))
    c.line(x - 11, base - 7, x + 12, base - 7, dark)
    c.fill_rect(x - 2, base - 3, x + 2, base - 1, darkglass)

BESPOKE = {
    "busan": [
        ("busan-tower", draw_busan_tower, 20),
        ("haedong-yonggungsa", draw_haedong_yonggungsa, 56),
        ("gwangan-bridge", draw_gwangan_bridge, 94),
        ("busan-asiad-stadium", draw_busan_asiad_stadium, 130),
        ("jagalchi-market", draw_jagalchi_market, 162),
    ]
}
