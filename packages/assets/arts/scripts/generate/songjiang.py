"""Bespoke landmark portraits for songjiang — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE, RED_WALL, STONE, ancient_town,
    mosque, museum_box, rgb, stadium_bowl,
    temple_hall, GOLD, INK, WHITE_WALL,
    hip_roof, pagoda,
)


def draw_zuibaichi_garden(c, x, base):
    """Zuibaichi Garden: Shanghai's classical Jiangnan garden — white
    walls, a dark undulating coping, moon gate and waterside pavilion."""
    white = rgb(228, 226, 214)
    tile = rgb(76, 80, 76)
    timber = rgb(126, 78, 48)
    water = rgb(76, 136, 160)
    # whitewashed garden wall with a wave-like black tile cap
    c.fill_rect(x - 10, base - 4, x + 9, base, white)
    for dx in range(-10, 10, 4):
        c.line(x + dx, base - 4, x + dx + 2, base - 6, tile)
        c.line(x + dx + 2, base - 6, x + dx + 4, base - 4, tile)
    # round moon gate in the wall
    c.fill_circle(x - 4, base - 2, 2, INK)
    c.fill_rect(x - 6, base - 1, x - 2, base, INK)
    # little tiled pavilion at the pond edge
    c.fill_rect(x + 3, base - 6, x + 8, base - 3, timber)
    hip_roof(c, x + 1, x + 10, base - 6, 2, tile)
    c.fill_rect(x - 1, base - 1, x + 10, base, water)


def draw_xilin_temple(c, x, base):
    """Xilin Temple: dominated by Yuanying Pagoda — seven storeys,
    eight-sided brick body, the tallest ancient pagoda in Shanghai."""
    brick = rgb(158, 106, 74)
    tile = rgb(70, 74, 72)
    dark = rgb(108, 74, 54)
    # seven narrow storeys, doors alternating direction
    w = 6
    y = base
    for t in range(7):
        c.fill_rect(x - w // 2, y - 2, x + w // 2, y, brick)
        door_x = x - 1 if t % 2 else x + 1
        c.set(door_x, y - 1, INK)
        hip_roof(c, x - w // 2 - 2, x + w // 2 + 2, y - 2, 1, tile)
        y -= 4
        w = max(3, w - 1)
    c.line(x, y + 1, x, y - 2, dark)
    c.set(x, y - 3, GOLD)
    # low temple hall footing
    c.fill_rect(x - 8, base - 1, x + 8, base, STONE)


def draw_songjiang_mosque(c, x, base):
    """Songjiang Mosque: Shanghai's oldest mosque — Arabic vaulting hidden
    beneath Chinese tiled roofs, with the brick bangke tower at the gate."""
    brick = rgb(158, 112, 82)
    white = rgb(224, 220, 204)
    tile = rgb(72, 78, 74)
    green = rgb(56, 126, 86)
    # Chinese-roofed prayer hall
    c.fill_rect(x - 8, base - 5, x + 2, base, white)
    hip_roof(c, x - 10, x + 4, base - 5, 2, tile)
    # rear Yuan kiln hall suggested by a green dome behind the ridge
    c.fill_ellipse(x - 2, base - 7, 3, 2, green)
    # brick bangke/minaret tower, outwardly Chinese but arched within
    c.fill_rect(x + 7, base - 9, x + 10, base, brick)
    hip_roof(c, x + 6, x + 11, base - 9, 1, tile)
    c.fill_rect(x + 8, base - 4, x + 9, base, INK)


def draw_songjiang_museum(c, x, base):
    """Songjiang Museum: quiet Jiangnan modernism — white plaster walls
    under long dark pitched roofs, opening onto a reflective water court."""
    white = rgb(226, 224, 212)
    tile = rgb(70, 74, 72)
    glass = rgb(72, 132, 162)
    water = rgb(70, 124, 154)
    # twin pitched wings in the regional museum language
    c.fill_rect(x - 9, base - 5, x - 1, base, white)
    c.fill_rect(x + 1, base - 5, x + 9, base, white)
    c.fill_poly([(x - 10, base - 5), (x - 5, base - 8), (x, base - 5)], tile)
    c.fill_poly([(x, base - 5), (x + 5, base - 8), (x + 10, base - 5)], tile)
    c.fill_rect(x - 2, base - 4, x + 2, base, glass)
    c.fill_rect(x - 8, base - 1, x + 8, base, water)


def draw_songjiang_stadium(c, x, base):
    """Songjiang Stadium: a compact athletics ground with blue seating and
    one light arched canopy over the main stand."""
    concrete = rgb(198, 194, 184)
    blue = rgb(58, 112, 172)
    white = rgb(228, 230, 228)
    dark = rgb(136, 134, 130)
    width = 25
    x0 = x - width // 2
    c.fill_rect(x0 + 2, base - 5, x0 + width - 2, base, concrete)
    c.fill_rect(x0 + 4, base - 4, x0 + width - 4, base - 2, blue)
    # asymmetric shallow arch canopy
    c.line(x0 + 3, base - 6, x, base - 11, white)
    c.line(x, base - 11, x0 + width - 4, base - 7, white)
    c.line(x0 + 3, base - 6, x0 + width - 4, base - 7, dark)
    c.fill_rect(x0 + 5, base - 2, x0 + width - 5, base - 1, rgb(70, 130, 74))


BESPOKE = {
    "songjiang": [
        ("zuibaichi-garden", draw_zuibaichi_garden, 20),
        ("xilin-temple", draw_xilin_temple, 56),
        ("songjiang-mosque", draw_songjiang_mosque, 94),
        ("songjiang-museum", draw_songjiang_museum, 130),
        ("songjiang-stadium", draw_songjiang_stadium, 162),
    ]
}
