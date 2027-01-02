"""Bespoke landmark portraits for zhanjiang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE, RED_WALL, STONE, cable_bridge,
    church, museum_box, rgb, stadium_bowl,
    temple_hall, GOLD, INK, WHITE_WALL,
    hip_roof,
)


def draw_zhanjiang_bay_bridge(c, x, base):
    """Zhanjiang Bay Bridge: twin curved torch-shaped pylons fanning cables
    over the broad 480-metre main span."""
    white = rgb(220, 224, 224)
    cable = rgb(150, 160, 164)
    deck = rgb(104, 112, 116)
    # deck and waterline
    c.fill_rect(x - 12, base - 2, x + 12, base - 1, deck)
    c.line(x - 12, base, x + 12, base, rgb(64, 118, 150))
    # two inward-curving torch pylons
    for tx in (x - 5, x + 5):
        c.line(tx - (1 if tx < x else -1), base - 2, tx, base - 11, white)
        c.line(tx + (1 if tx < x else -1), base - 2, tx, base - 11, white)
        c.fill_rect(tx - 1, base - 12, tx + 1, base - 10, white)
        # fan cables
        for k in range(1, 5):
            c.line(tx, base - 10, tx + (-1 if tx < x else 1) * k, base - 2, cable)
            c.line(tx, base - 10, tx + (1 if tx < x else -1) * (k + 1), base - 2, cable)


def draw_south_china_sea_fleet_military_history_museum(c, x, base):
    """South China Sea Fleet museum: a naval-grey harbourfront mass — angular
    hull-like facade, signal mast and museum windows."""
    navy = rgb(104, 122, 136)
    dark = rgb(68, 82, 94)
    glass = rgb(72, 132, 162)
    # faceted hull-like museum volume
    c.fill_poly([(x - 10, base), (x - 8, base - 6), (x + 4, base - 7), (x + 10, base - 3), (x + 8, base)], navy)
    c.line(x - 8, base - 6, x + 4, base - 7, dark)
    c.fill_rect(x - 6, base - 4, x + 2, base - 2, glass)
    # signal mast/radar
    c.line(x + 5, base - 5, x + 5, base - 12, dark)
    c.line(x + 3, base - 10, x + 7, base - 10, dark)
    c.set(x + 5, base - 13, rgb(180, 44, 40))
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)


def draw_zhanjiang_stadium(c, x, base):
    """Zhanjiang Olympic Sports Center: a seaside stadium whose white roof
    rolls like a wave above deep blue seating."""
    blue = rgb(54, 112, 172)
    white = rgb(228, 230, 228)
    concrete = rgb(194, 190, 182)
    dark = rgb(134, 136, 136)
    width = 27
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 4, base - 4, x0 + width - 4, base - 1, blue)
    # rising-and-falling sea-wave canopy
    c.fill_poly([(x0 + 2, base - 7), (x - 4, base - 10), (x + 2, base - 7), (x + 8, base - 9), (x0 + width - 2, base - 6), (x0 + width - 2, base - 5), (x0 + 2, base - 5)], white)
    c.line(x0 + 2, base - 7, x - 4, base - 10, dark)
    c.line(x + 2, base - 7, x + 8, base - 9, dark)


def draw_zhanjiang_catholic_church(c, x, base):
    """St Victor Cathedral: French colonial Gothic revival — pale stone
    nave with two tall pointed spires and a rose window."""
    stone = rgb(218, 210, 188)
    dark = rgb(146, 136, 116)
    slate = rgb(92, 96, 98)
    # nave and central gable
    c.fill_rect(x - 6, base - 6, x + 6, base, stone)
    c.fill_poly([(x - 6, base - 6), (x, base - 10), (x + 6, base - 6)], stone)
    c.fill_circle(x, base - 6, 1, rgb(96, 132, 160))
    # twin tall spires
    for tx in (x - 7, x + 7):
        c.fill_rect(tx - 1, base - 11, tx + 1, base, stone)
        c.fill_poly([(tx - 2, base - 11), (tx, base - 16), (tx + 2, base - 11)], slate)
        c.line(tx, base - 11, tx, base, dark)
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)


def draw_zhanjiang_confucius_temple(c, x, base):
    """Zhanjiang Confucius Temple: Lingnan-style red academy hall — green
    glazed roof, white balustrade and curved ceramic ridge ornaments."""
    red = rgb(152, 54, 40)
    green_tile = rgb(54, 112, 82)
    white = rgb(220, 216, 200)
    c.fill_rect(x - 8, base - 1, x + 8, base, white)
    c.fill_rect(x - 6, base - 6, x + 6, base - 1, red)
    for cx in range(x - 5, x + 6, 3):
        c.line(cx, base - 5, cx, base - 1, rgb(104, 40, 32))
    hip_roof(c, x - 8, x + 8, base - 6, 2, green_tile)
    # Lingnan ridge horns and pearl
    c.line(x - 5, base - 8, x - 7, base - 10, green_tile)
    c.line(x + 5, base - 8, x + 7, base - 10, green_tile)
    c.set(x, base - 9, GOLD)
    c.fill_rect(x - 1, base - 4, x + 1, base - 1, INK)


BESPOKE = {
    "zhanjiang": [
        ("zhanjiang-bay-bridge", draw_zhanjiang_bay_bridge, 20),
        (
            "south-china-sea-fleet-military-history-museum",
            draw_south_china_sea_fleet_military_history_museum,
            56,
        ),
        ("zhanjiang-stadium", draw_zhanjiang_stadium, 94),
        ("zhanjiang-catholic-church", draw_zhanjiang_catholic_church, 130),
        ("zhanjiang-confucius-temple", draw_zhanjiang_confucius_temple, 162),
    ]
}
