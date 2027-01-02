"""Bespoke landmark portraits for yokohama — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE,
    IMPERIAL_YELLOW,
    RED_WALL,
    rgb,
    stadium_bowl,
    temple_hall,
    tv_tower,
)


def draw_yokohama_landmark_tower(c, x, base):
    """Yokohama Landmark Tower: the minato-mirai supertall — wide shaft with flared
    setbacks at mid-height, the skyline anchor."""
    glass = rgb(150, 176, 200)
    dark = rgb(110, 138, 164)
    widths = [4, 4, 4, 4, 5, 4, 4, 4, 3, 3, 3, 2]
    y = base
    for i, w in enumerate(widths):
        c.fill_rect(x - w, y - 1, x + w, y - 1, glass)
        if i % 3 == 0:
            c.line(x - w, y - 1, x + w, y - 1, dark)
        y -= 1
    c.line(x, y, x, y - 2, dark)


def draw_yokohama_marine_tower(c, x, base):
    """Yokohama Marine Tower: lattice tv tower — tapering shaft, observation pod,
    antenna."""
    tv_tower(c, x, base, 16, GREY_TILE)


def draw_kanteibyo_temple_yokohama(c, x, base):
    """Kanteibyo Temple Yokohama: Chinatown's ornate Guan Yu shrine — layered
    green-and-gold roofs, red columns and dragon-like lifted ridges."""
    red = rgb(168, 52, 40)
    darkred = rgb(112, 36, 28)
    green = rgb(50, 118, 76)
    gold = rgb(220, 166, 54)
    ink = rgb(31, 42, 55)
    c.fill_rect(x - 8, base - 1, x + 8, base, gold)
    c.fill_rect(x - 6, base - 5, x + 6, base - 1, red)
    for px in range(x - 5, x + 6, 2):
        c.line(px, base - 4, px, base - 1, darkred)
    c.fill_rect(x - 1, base - 3, x + 1, base - 1, ink)
    c.fill_poly([(x - 8, base - 5), (x, base - 8), (x + 8, base - 5), (x + 6, base - 4), (x - 6, base - 4)], green)
    c.line(x - 8, base - 5, x - 10, base - 7, gold)
    c.line(x + 8, base - 5, x + 10, base - 7, gold)
    c.fill_poly([(x - 5, base - 8), (x, base - 11), (x + 5, base - 8)], green)
    c.line(x - 4, base - 9, x + 4, base - 9, gold)
    c.set(x, base - 12, gold)
    for px in (x - 7, x + 7):
        c.set(px, base - 2, gold)


def draw_nissan_stadium(c, x, base):
    """Nissan Stadium: Japan's 72,000-seat two-tier ground — straight side
    stands, steep upper ring and the broad stainless roof covering three quarters."""
    concrete = rgb(178, 178, 170)
    dark = rgb(104, 108, 108)
    blue = rgb(56, 104, 156)
    steel = rgb(224, 226, 222)
    grass = rgb(62, 132, 83)
    c.fill_rect(x - 14, base - 6, x + 14, base, concrete)
    c.fill_ellipse(x, base - 5, 11, 4, dark)
    c.fill_ellipse(x, base - 5, 9, 3, blue)
    c.fill_ellipse(x, base - 5, 6, 2, grass)
    c.fill_rect(x - 13, base - 7, x + 13, base - 6, dark)
    c.fill_poly([(x - 13, base - 8), (x - 5, base - 11), (x + 8, base - 10), (x + 13, base - 7), (x + 9, base - 7), (x - 9, base - 7)], steel)
    c.line(x - 13, base - 8, x - 5, base - 11, dark)
    c.line(x - 5, base - 11, x + 8, base - 10, dark)
    c.fill_rect(x - 4, base - 5, x + 4, base - 4, rgb(224, 224, 214))


def draw_yokohama_bay_bridge(c, x, base):
    """Yokohama Bay Bridge: the harbor suspension span — H-frame towers, double-
    deck carrying the bayshore route."""
    steel = rgb(210, 210, 214)
    cable = rgb(150, 152, 158)
    water = rgb(60, 110, 155)
    c.fill_rect(x - 15, base - 1, x + 15, base, water)
    c.fill_rect(x - 14, base - 3, x + 14, base - 2, steel)
    for tx in (x - 8, x + 8):
        c.line(tx, base - 3, tx, base - 12, steel)
        c.line(tx + 1, base - 3, tx + 1, base - 12, steel)
        c.line(tx - 1, base - 8, tx + 2, base - 8, steel)
    for dx in range(-8, 9):
        sag = 3 - (dx * dx) * 2 // 64
        c.set(x + dx, base - 8 + sag, cable)


BESPOKE = {
    "yokohama": [
        ("yokohama-landmark-tower", draw_yokohama_landmark_tower, 20),
        ("yokohama-marine-tower", draw_yokohama_marine_tower, 56),
        ("kanteibyo-temple-yokohama", draw_kanteibyo_temple_yokohama, 94),
        ("nissan-stadium", draw_nissan_stadium, 130),
        ("yokohama-bay-bridge", draw_yokohama_bay_bridge, 162),
    ]
}
