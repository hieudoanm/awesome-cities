"""Bespoke landmark portraits for daegu — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE, church, city_wall, office_slab,
    rgb, stadium_bowl, tv_tower, GOLD,
    RED_WALL, WHITE_WALL, hip_roof, INK,
)


def draw_daegu_83_tower(c, x, base):
    """Daegu 83 Tower: the e-world needle — european bell-form observation crown
    over the slim shaft."""
    tv_tower(c, x, base, 16, rgb(196, 190, 180))


def draw_donghwasa(c, x, base):
    """Donghwasa: the Palgongsan temple is crowned by its colossal seated
    stone Buddha — broad shoulders, round head, small halls at its feet."""
    stone = rgb(190, 184, 166)
    dark = rgb(136, 130, 114)
    tile = rgb(78, 82, 78)
    # giant seated Buddha in meditation pose
    c.fill_circle(x, base - 11, 2, stone)
    c.fill_rect(x - 3, base - 9, x + 3, base - 5, stone)
    c.fill_rect(x - 6, base - 5, x + 6, base - 2, stone)
    c.line(x - 3, base - 7, x + 3, base - 7, dark)
    c.fill_rect(x - 7, base - 1, x + 7, base, dark)
    # small temple roofs tucked at either side
    for hx in (x - 9, x + 6):
        c.fill_rect(hx, base - 3, hx + 3, base, rgb(150, 72, 48))
        hip_roof(c, hx - 1, hx + 4, base - 3, 1, tile)


def draw_daegu_world_cup_stadium(c, x, base):
    """Daegu World Cup Stadium: two immense inclined steel arches carry
    the white membrane roof like hands cupping a globe."""
    concrete = rgb(196, 194, 186)
    steel = rgb(116, 124, 132)
    membrane = rgb(232, 232, 226)
    width = 29
    x0 = x - width // 2
    c.fill_rect(x0 + 3, base - 5, x0 + width - 3, base, concrete)
    c.line(x0 + 3, base - 2, x0 + width - 3, base - 2, rgb(148, 146, 138))
    # twin wing-roofs and their dramatically raked arches
    c.fill_poly([(x - 13, base - 7), (x - 2, base - 11), (x, base - 8), (x, base - 6)], membrane)
    c.fill_poly([(x, base - 8), (x, base - 6), (x + 2, base - 11), (x + 13, base - 7)], membrane)
    c.line(x - 13, base - 6, x - 1, base - 13, steel)
    c.line(x + 13, base - 6, x + 1, base - 13, steel)
    c.line(x - 1, base - 13, x + 1, base - 13, steel)


def draw_seomun_market_gate(c, x, base):
    """Seomun Market gate: Daegu's bustling traditional-market entrance —
    a modern tiled gatehouse with a broad signboard over the shopping lanes."""
    red = rgb(150, 58, 44)
    timber = rgb(112, 72, 44)
    tile = rgb(76, 82, 78)
    # squat market gate, not a city-wall bastion
    c.fill_rect(x - 6, base - 6, x - 4, base, red)
    c.fill_rect(x + 4, base - 6, x + 6, base, red)
    c.fill_rect(x - 5, base - 5, x + 5, base - 3, timber)
    c.fill_rect(x - 2, base - 5, x + 2, base - 4, rgb(226, 196, 92))
    c.fill_rect(x - 2, base - 2, x + 2, base, INK)
    hip_roof(c, x - 8, x + 8, base - 6, 2, tile)
    # tiny shop awnings spilling from both sides
    c.fill_rect(x - 10, base - 2, x - 7, base, rgb(210, 78, 48))
    c.fill_rect(x + 7, base - 2, x + 10, base, rgb(64, 126, 164))


def draw_daegu_cathedral(c, x, base):
    """Gyesan Cathedral: Daegu's red-brick Romanesque church, doubled in
    height in 1918 — twin dark needle spires flank a round rose window."""
    brick = rgb(164, 72, 52)
    dark = rgb(112, 48, 38)
    slate = rgb(70, 78, 86)
    c.fill_rect(x - 6, base - 6, x + 6, base, brick)
    c.fill_poly([(x - 6, base - 6), (x, base - 9), (x + 6, base - 6)], brick)
    c.fill_circle(x, base - 5, 1, INK)
    # the unmistakable twin tall towers
    for tx in (x - 5, x + 4):
        c.fill_rect(tx, base - 11, tx + 1, base - 5, brick)
        c.line(tx, base - 8, tx + 1, base - 8, dark)
        c.fill_poly([(tx - 1, base - 11), (tx, base - 16), (tx + 2, base - 11)], slate)
        c.line(tx, base - 16, tx, base - 17, GOLD)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)


BESPOKE = {
    "daegu": [
        ("daegu-83-tower", draw_daegu_83_tower, 20),
        ("donghwasa", draw_donghwasa, 56),
        ("daegu-world-cup-stadium", draw_daegu_world_cup_stadium, 94),
        ("seomun-market-gate", draw_seomun_market_gate, 130),
        ("daegu-cathedral", draw_daegu_cathedral, 162),
    ]
}
