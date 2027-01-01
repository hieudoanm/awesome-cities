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
    """Busan Asiad Stadium: modern stadium ring — concrete tiers, roof shell,
    floodlight pylons."""
    stadium_bowl(c, x, base, 26, "full")


def draw_jagalchi_market(c, x, base):
    """Jagalchi Market: civic slab block — regular window grid."""
    office_slab(c, x, base, 14, 8, rgb(210, 204, 194))


BESPOKE = {
    "busan": [
        ("busan-tower", draw_busan_tower, 20),
        ("haedong-yonggungsa", draw_haedong_yonggungsa, 56),
        ("gwangan-bridge", draw_gwangan_bridge, 94),
        ("busan-asiad-stadium", draw_busan_asiad_stadium, 130),
        ("jagalchi-market", draw_jagalchi_market, 162),
    ]
}
