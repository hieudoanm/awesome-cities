"""Bespoke landmark portraits for changchun — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    rgb,
    INK,
    GOLD,
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    STONE,
    museum_box,
    stadium_bowl,
    temple_hall,
)


def draw_puppet_manchurian_palace_museum(c, x, base):
    """Puppet Manchurian Palace: puyi's 1930s imperial compound — plain brick
    modernist block crowned incongruously by imperial yellow glazed hip
    roofs, the last emperor's gilded cage."""
    brick = rgb(180, 150, 120)
    dark = rgb(140, 112, 86)
    yellow = rgb(206, 166, 62)
    yellow_d = rgb(160, 126, 40)
    width = 16
    x0 = x - width // 2
    # the plain 1930s brick block — grid windows, severe
    c.fill_rect(x0, base - 6, x0 + width, base, brick)
    for px in range(x0 + 1, x0 + width, 3):
        c.line(px, base - 5, px, base - 1, dark)
    c.line(x0, base - 3, x0 + width, base - 3, dark)
    # the imperial yellow hip roofs — glazed tiles on a modern block
    c.fill_poly([(x0 - 1, base - 6), (x0 + 2, base - 9), (x0 + width - 2, base - 9), (x0 + width + 1, base - 6)], yellow)
    c.line(x0 - 1, base - 6, x0 + 2, base - 9, yellow_d)
    c.line(x0 + width - 2, base - 9, x0 + width + 1, base - 6, yellow_d)
    # ridge line + small centre pediment
    c.line(x0 + 2, base - 9, x0 + width - 2, base - 9, yellow_d)
    c.fill_rect(x - 1, base - 10, x + 1, base - 9, yellow)
    c.line(x, base - 10, x, base - 11, yellow_d)


def draw_banruo_temple(c, x, base):
    """Banruo Temple: changchun's great buddhist monastery — the heavenly
    kings hall with red walls and dark sweeping roof, drum and bell towers
    flanking the forecourt."""
    red = rgb(160, 62, 46)
    dark = rgb(120, 44, 34)
    roof = rgb(80, 82, 88)
    # the hall — deep red walls, column bays
    c.fill_rect(x - 5, base - 5, x + 5, base, red)
    for px in range(x - 4, x + 5, 2):
        c.line(px, base - 5, px, base, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    # sweeping dark roof — wide eaves, centre ridge
    c.fill_poly([(x - 7, base - 5), (x - 5, base - 8), (x + 5, base - 8), (x + 7, base - 5)], roof)
    c.line(x - 7, base - 5, x - 5, base - 8, INK)
    c.line(x + 5, base - 8, x + 7, base - 5, INK)
    # flanking drum/bell towers — small two-tier pavilions
    for tx in (x - 8, x + 8):
        c.fill_rect(tx - 1, base - 3, tx + 1, base, red)
        c.fill_poly([(tx - 2, base - 3), (tx, base - 5), (tx + 2, base - 3)], roof)


def draw_nanling_stadium(c, x, base):
    """Nanling Stadium: changchun's winter-city bowl — exposed concrete ring
    with snow-grey cantilevered roof over the main stand, open north end."""
    concrete = rgb(188, 186, 182)
    dark = rgb(146, 144, 140)
    width = 24
    x0 = x - width // 2
    # exposed concrete ring
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.line(x0 + 2, base - 5, x0 + width - 2, base - 5, dark)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # snow-grey cantilever roof over the south (left) stand
    c.fill_poly([(x0 + 2, base - 5), (x0 + 4, base - 10), (x0 + 14, base - 8), (x0 + 13, base - 5)], rgb(226, 228, 230))
    c.line(x0 + 4, base - 10, x0 + 14, base - 8, dark)
    # two mast lights at the open north end
    c.line(x0 + width - 3, base - 5, x0 + width - 3, base - 12, dark)
    c.line(x0 + width - 4, base - 12, x0 + width - 2, base - 12, INK)


def draw_changchun_world_sculpture_park_museum(c, x, base):
    """World Sculpture Park Museum: the gallery of the sculpture garden —
    low white horizontal hall, great abstract bronze arc rising before it."""
    white = rgb(236, 236, 232)
    dark = rgb(184, 184, 180)
    bronze = rgb(140, 96, 56)
    width = 18
    x0 = x - width // 2
    # low horizontal hall — long flat mass
    c.fill_rect(x0 + 2, base - 4, x0 + width, base, white)
    c.line(x0 + 2, base - 4, x0 + width, base - 4, dark)
    # slit window band
    c.line(x0 + 3, base - 2, x0 + width - 1, base - 2, rgb(100, 130, 155))
    # the abstract bronze sculpture — great rising arc on the lawn
    c.fill_poly([(x0 - 1, base), (x0 + 1, base - 9), (x0 + 3, base - 9), (x0 + 3, base)], bronze)
    c.line(x0 + 1, base - 9, x0 + 3, base - 9, rgb(100, 66, 38))
    # arc tip flick
    c.line(x0 + 3, base - 9, x0 + 5, base - 7, bronze)


def draw_changchun_confucius_temple(c, x, base):
    """Changchun Confucius Temple: the dacheng hall — imperial yellow hip roof
    over deep red walls, marble balustrade terrace, scholarly austerity."""
    red = rgb(160, 62, 46)
    dark = rgb(120, 44, 34)
    yellow = rgb(206, 166, 62)
    yellow_d = rgb(160, 126, 40)
    stone = rgb(200, 196, 188)
    # marble terrace
    c.fill_rect(x - 7, base - 1, x + 7, base, stone)
    # deep red walls — column bays
    c.fill_rect(x - 5, base - 5, x + 5, base - 1, red)
    for px in range(x - 4, x + 5, 2):
        c.line(px, base - 5, px, base - 1, dark)
    # imperial yellow hip roof — confucian rank
    c.fill_poly([(x - 7, base - 5), (x - 5, base - 9), (x + 5, base - 9), (x + 7, base - 5)], yellow)
    c.line(x - 7, base - 5, x - 5, base - 9, yellow_d)
    c.line(x + 5, base - 9, x + 7, base - 5, yellow_d)
    c.line(x - 4, base - 9, x + 4, base - 9, yellow_d)



BESPOKE = {
    "changchun": [
        ("puppet-manchurian-palace-museum", draw_puppet_manchurian_palace_museum, 20),
        ("banruo-temple", draw_banruo_temple, 56),
        ("nanling-stadium", draw_nanling_stadium, 94),
        (
            "changchun-world-sculpture-park-museum",
            draw_changchun_world_sculpture_park_museum,
            130,
        ),
        ("changchun-confucius-temple", draw_changchun_confucius_temple, 162),
    ]
}
