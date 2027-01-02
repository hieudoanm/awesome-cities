"""Bespoke landmark portraits for shaoxing — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    rgb,    GREY_TILE,
    STONE,
    arch_bridge,
    monument_column,
    museum_box,
    stadium_bowl,
)


def draw_lu_xun_memorial_hall(c, x, base):
    """Lu Xun Memorial Hall: white-walled Shaoxing courtyard architecture —
    black tiles, timber doors and narrow lane-like openings."""
    white = rgb(238, 236, 226)
    tile = rgb(74, 72, 68)
    wood = rgb(106, 68, 42)
    ink = rgb(32, 28, 26)
    c.fill_rect(x - 13, base - 8, x + 13, base, white)
    # stepped black roofs of the traditional house complex
    c.fill_poly([(x - 14, base - 8), (x - 8, base - 12), (x - 1, base - 8)], tile)
    c.fill_poly([(x - 2, base - 8), (x + 4, base - 13), (x + 10, base - 8)], tile)
    c.fill_poly([(x + 7, base - 8), (x + 12, base - 11), (x + 15, base - 8)], tile)
    c.fill_rect(x - 2, base - 5, x + 2, base, wood)
    c.set(x - 8, base - 5, ink)
    c.set(x + 8, base - 5, ink)
    c.line(x - 13, base - 1, x + 13, base - 1, rgb(170, 164, 148))

def draw_dayu_mausoleum(c, x, base):
    """Dayu Mausoleum: Yu the Great's sacred burial precinct beneath Mount
    Huiji — stele, gate and forested hill mass."""
    green = rgb(62, 108, 58)
    stone = rgb(158, 150, 132)
    red = rgb(150, 58, 42)
    ink = rgb(32, 28, 26)
    c.fill_poly([(x - 15, base), (x - 7, base - 12), (x + 1, base - 7), (x + 9, base - 15), (x + 15, base)], green)
    # ceremonial gate posts
    for px in (x - 9, x + 8):
        c.fill_rect(px, base - 5, px + 1, base, red)
    c.line(x - 10, base - 6, x + 10, base - 6, red)
    # central upright memorial stele
    c.fill_rect(x - 2, base - 12, x + 2, base, stone)
    c.fill_rect(x - 3, base - 13, x + 3, base - 11, stone)
    c.set(x, base - 8, ink)
    c.fill_rect(x - 5, base - 1, x + 5, base, stone)

def draw_shaoxing_museum(c, x, base):
    """Shaoxing Museum: modern museum clothed in the region's white-wall and
    black-tile language around a recessed glass court."""
    white = rgb(232, 230, 218)
    tile = rgb(72, 72, 68)
    glass = rgb(76, 120, 144)
    ink = rgb(32, 28, 26)
    c.fill_rect(x - 13, base - 9, x + 13, base, white)
    c.fill_poly([(x - 14, base - 9), (x - 6, base - 13), (x + 1, base - 9)], tile)
    c.fill_poly([(x, base - 9), (x + 8, base - 14), (x + 14, base - 9)], tile)
    c.fill_rect(x - 4, base - 7, x + 4, base - 1, glass)
    c.fill_rect(x - 1, base - 4, x + 1, base, ink)
    c.set(x - 9, base - 5, ink)
    c.set(x + 9, base - 5, ink)

def draw_shaoxing_sports_center_stadium(c, x, base):
    """Shaoxing Sports Center Stadium: elliptical bowl with a continuous twisted
    ribbon roof, silver outside and blue over the stands."""
    silver = rgb(188, 190, 184)
    blue = rgb(78, 130, 168)
    green = rgb(58, 132, 72)
    white = rgb(232, 234, 226)
    c.fill_ellipse(x, base - 5, 14, 6, silver)
    c.fill_ellipse(x, base - 5, 10, 4, blue)
    c.fill_ellipse(x, base - 5, 7, 2, green)
    c.fill_rect(x - 7, base - 5, x + 7, base - 3, green)
    c.fill_poly([(x - 14, base - 8), (x - 4, base - 12), (x + 5, base - 8), (x + 14, base - 11), (x + 10, base - 7), (x - 8, base - 7)], white)

def draw_bazi_bridge(c, x, base):
    """Bazi Bridge: Shaoxing's eight-character bridge — high stone arch with
    diagonal ramps spreading like the strokes of the character 八."""
    stone = rgb(154, 148, 132)
    dark = rgb(92, 86, 76)
    water = rgb(70, 122, 158)
    moss = rgb(82, 118, 78)
    c.fill_rect(x - 15, base - 1, x + 15, base, water)
    # central arch
    c.line(x - 5, base - 1, x, base - 9, stone)
    c.line(x, base - 9, x + 5, base - 1, stone)
    c.line(x - 4, base - 1, x, base - 7, dark)
    c.line(x, base - 7, x + 4, base - 1, dark)
    # spreading side ramps, the bridge's namesake plan
    c.line(x - 2, base - 6, x - 13, base, stone)
    c.line(x + 2, base - 6, x + 13, base, stone)
    c.line(x - 2, base - 7, x - 13, base - 1, dark)
    c.line(x + 2, base - 7, x + 13, base - 1, dark)
    c.set(x - 5, base - 3, moss)
    c.set(x + 5, base - 2, moss)

BESPOKE = {
    "shaoxing": [
        ("lu-xun-memorial-hall", draw_lu_xun_memorial_hall, 20),
        ("dayu-mausoleum", draw_dayu_mausoleum, 56),
        ("shaoxing-museum", draw_shaoxing_museum, 94),
        ("shaoxing-sports-center-stadium", draw_shaoxing_sports_center_stadium, 130),
        ("bazi-bridge", draw_bazi_bridge, 162),
    ]
}
