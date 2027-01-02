"""Bespoke landmark portraits for jinzhou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GOLD,
    INK,
    GREY_TILE,
    hip_roof,
    IMPERIAL_YELLOW,
    RED_WALL,
    RUST_TILE,
    STONE,
    museum_box,
    pagoda,
    rgb,
    stadium_bowl,
    temple_hall,
)


def draw_guangji_temple_pagoda_jinzhou(c, x, base):
    """Guangji Temple Pagoda Jinzhou: multi-eaved pagoda — stacked storeys, flying
    roofs, finial mast."""
    pagoda(c, x, base, 3, 9, RED_WALL, RUST_TILE)


def draw_jinzhou_museum(c, x, base):
    """Jinzhou Museum: the modern civic museum by the nv'er river — sweeping
    curved roofline, deep entry canopy, banded stone facade."""
    stone = rgb(210, 204, 192)
    dark = rgb(152, 146, 134)
    glass = rgb(108, 142, 160)
    width = 18
    x0 = x - width // 2
    # banded stone base
    c.fill_rect(x0, base - 4, x0 + width, base, stone)
    for wy in range(base - 3, base, 2):
        c.line(x0, wy, x0 + width, wy, dark)
    # glazed central hall
    c.fill_rect(x - 4, base - 3, x + 4, base, glass)
    c.line(x - 2, base - 3, x - 2, base, dark)
    c.line(x + 2, base - 3, x + 2, base, dark)
    # sweeping curved roof — lifted ends over the whole block
    c.fill_poly([
        (x0 - 1, base - 6), (x0 + 2, base - 7), (x + 0, base - 8), (x0 + width - 2, base - 7), (x0 + width + 1, base - 6), (x0 + width - 1, base - 5), (x0 + 1, base - 5),
    ], rgb(120, 122, 118))
    c.line(x0 - 1, base - 6, x, base - 8, dark)
    c.line(x, base - 8, x0 + width + 1, base - 6, dark)


def draw_jinzhou_stadium(c, x, base):
    """Jinzhou Stadium: the coastal-city athletics bowl — blue seating tiers,
    white membrane canopy sweeping over the west grandstand, red track."""
    concrete = rgb(200, 196, 188)
    dark = rgb(140, 140, 136)
    blue = rgb(90, 120, 178)
    shell = rgb(238, 238, 232)
    rust = rgb(188, 106, 62)
    green = rgb(90, 148, 88)
    width = 26
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 4, x0 + width - 2, base, concrete)
    # blue seats band
    c.fill_rect(x0 + 3, base - 5, x0 + width - 3, base - 4, blue)
    # red track and green pitch
    c.fill_rect(x - 8, base - 4, x + 8, base - 1, rust)
    c.fill_rect(x - 5, base - 3, x + 5, base - 1, green)
    c.line(x0 + 2, base - 2, x0 + width - 2, base - 2, dark)
    # white membrane canopy sweeping over the west stand — one arcing wing
    c.fill_poly([(x - 10, base - 6), (x - 5, base - 10), (x + 2, base - 9), (x + 4, base - 6)], shell)
    c.line(x - 10, base - 6, x - 5, base - 10, dark)
    c.line(x - 5, base - 10, x + 2, base - 9, dark)
    # corner floodlights
    for fx in (x - 13, x + 13):
        c.line(fx, base - 4, fx, base - 11, dark)
        c.set(fx, base - 11, rgb(255, 240, 180))


def draw_fengguo_temple(c, x, base):
    """Fengguo Temple: the liao dynasty daxiongbao hall — china's greatest
    surviving timber hall, nine bays wide under one vast single-eaved hip
    roof, deep overhangs, high stone platform."""
    timber = rgb(150, 92, 58)
    dark = rgb(104, 66, 42)
    roof = rgb(96, 96, 92)
    stone = rgb(196, 190, 178)
    width = 24
    x0 = x - width // 2
    # the three-metre stone platform
    c.fill_rect(x0 + 1, base - 1, x0 + width - 1, base, stone)
    c.line(x0 + 1, base - 1, x0 + width - 1, base - 1, rgb(150, 144, 132))
    # nine bays of columns — the widest timber facade in china
    c.fill_rect(x0 + 2, base - 6, x0 + width - 2, base - 1, timber)
    for bx in range(x0 + 2, x0 + width - 2, 2):
        c.line(bx, base - 6, bx, base - 1, dark)
    # the vast single-eaved hip roof — one great sweep, deep overhang
    c.fill_poly([
        (x0 - 1, base - 7), (x0 + 3, base - 9), (x0 + width - 3, base - 9), (x0 + width + 1, base - 7),
    ], roof)
    c.line(x0 - 1, base - 7, x0 + 3, base - 9, rgb(70, 70, 66))
    c.line(x0 + width - 3, base - 9, x0 + width + 1, base - 7, rgb(70, 70, 66))
    # the long straight ridge with end ornaments — the liao hallmark
    c.line(x0 + 4, base - 10, x0 + width - 4, base - 10, roof)
    c.set(x0 + 3, base - 10, GOLD)
    c.set(x0 + width - 3, base - 10, GOLD)
    # shadow band of deep eaves
    c.line(x0 + 1, base - 7, x0 + width - 1, base - 7, dark)


def draw_jinzhou_confucius_temple(c, x, base):
    """Jinzhou Confucius Temple: dacheng hall of the wenmiao — red walls and
    lattice doors behind the white marble balustrade, double-eaved roof,
    the lingxing spirit gate before it."""
    red = rgb(178, 60, 42)
    dark = rgb(120, 42, 30)
    roof = rgb(96, 96, 92)
    marble = rgb(232, 228, 218)
    width = 16
    x0 = x - width // 2
    # marble balustrade terrace
    c.fill_rect(x0, base - 1, x0 + width, base, marble)
    for bx in range(x0 + 1, x0 + width, 3):
        c.set(bx, base - 2, marble)
    # red hall with lattice doors
    c.fill_rect(x0 + 2, base - 6, x0 + width - 2, base - 1, red)
    for wx in range(x0 + 3, x0 + width - 2, 3):
        c.fill_rect(wx, base - 5, wx + 1, base - 2, dark)
    # double-eaved roof — two stacked sweeps
    hip_roof(c, x0, x0 + width, base - 6, 2, roof)
    hip_roof(c, x0 + 3, x0 + width - 3, base - 9, 2, roof)
    c.line(x0 + 4, base - 11, x0 + width - 4, base - 11, rgb(70, 70, 66))
    c.set(x, base - 12, GOLD)
    # lingxing spirit gate — three slim pillars with cloud caps
    for gx in (x - 9, x + 8):
        c.line(gx, base, gx, base - 5, marble)
        c.set(gx, base - 6, GOLD)


BESPOKE = {
    "jinzhou": [
        ("guangji-temple-pagoda-jinzhou", draw_guangji_temple_pagoda_jinzhou, 20),
        ("jinzhou-museum", draw_jinzhou_museum, 56),
        ("jinzhou-stadium", draw_jinzhou_stadium, 94),
        ("fengguo-temple", draw_fengguo_temple, 130),
        ("jinzhou-confucius-temple", draw_jinzhou_confucius_temple, 162),
    ]
}
