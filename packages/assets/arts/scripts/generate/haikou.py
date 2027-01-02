"""Bespoke landmark portraits for haikou — registered into
BESPOKE_LANDMARKS by the loader at the end of generate_capitals.py.
"""

from _ealib import (
    GREY_TILE, RED_WALL, cable_bridge, gate_tower,
    monument_column, stadium_bowl, temple_hall, GOLD,
    IMPERIAL_YELLOW, INK, WHITE_WALL, hip_roof,
    rgb,
)


def draw_haikou_clock_tower(c, x, base):
    """Haikou Clock Tower: six storeys of red brick and white pointing in
    European Gothic dress, crowned by little arrow-like spires."""
    brick = rgb(174, 62, 46)
    cream = rgb(232, 224, 204)
    dark = rgb(118, 46, 36)
    c.fill_rect(x - 3, base - 12, x + 3, base, brick)
    # white stone horizontal courses and narrow gothic windows
    for yy in range(base - 10, base - 1, 3):
        c.line(x - 3, yy, x + 3, yy, cream)
        c.fill_rect(x - 1, yy + 1, x, yy + 1, INK)
    # clock stage and crenellated/spiked crown
    c.fill_circle(x, base - 11, 1, cream)
    c.set(x, base - 11, INK)
    c.fill_rect(x - 4, base - 13, x + 4, base - 12, cream)
    for sx in range(x - 4, x + 5, 2):
        c.line(sx, base - 13, sx, base - 15, dark)


def draw_five_officials_temple(c, x, base):
    """Five Officials Temple: Hainan's red timber memorial hall — broad
    double roofs, deep veranda columns and tropical green at its foot."""
    red = rgb(150, 52, 40)
    dark = rgb(100, 38, 30)
    tile = rgb(82, 84, 78)
    # two-storey red hall with a continuous lower veranda
    c.fill_rect(x - 7, base - 7, x + 7, base, red)
    for cx in range(x - 6, x + 7, 3):
        c.line(cx, base - 6, cx, base, rgb(220, 170, 108))
    c.fill_rect(x - 1, base - 3, x + 1, base, INK)
    hip_roof(c, x - 9, x + 9, base - 7, 2, tile)
    c.fill_rect(x - 4, base - 10, x + 4, base - 7, red)
    hip_roof(c, x - 6, x + 6, base - 10, 2, tile)
    c.set(x, base - 12, GOLD)
    for tx in (x - 10, x + 10):
        c.fill_circle(tx, base - 3, 2, rgb(46, 112, 62))


def draw_hairui_tomb(c, x, base):
    """Hairui Tomb: the Ming censor's austere tomb axis — stone memorial
    arch, spirit-way stele and rounded burial mound."""
    stone = rgb(190, 184, 166)
    dark = rgb(134, 128, 112)
    green = rgb(70, 118, 66)
    # small paifang-like stone gateway
    for px in (x - 6, x - 4):
        c.fill_rect(px, base - 6, px + 1, base, stone)
    c.fill_rect(x - 7, base - 7, x - 3, base - 6, stone)
    hip_roof(c, x - 8, x - 2, base - 7, 1, GREY_TILE)
    # central stele
    c.fill_rect(x - 1, base - 5, x + 1, base, stone)
    c.fill_rect(x - 2, base - 1, x + 2, base, dark)
    # grassed semicircular burial mound at right
    c.fill_ellipse(x + 6, base, 4, 3, green)
    c.line(x + 3, base, x + 9, base, dark)


def draw_hainan_stadium(c, x, base):
    """Wuyuanhe/Hainan Stadium: the white seashell of Haikou — asymmetric
    crescent membrane roof rising high over the ocean-facing west stand."""
    white = rgb(232, 234, 230)
    silver = rgb(172, 178, 180)
    dark = rgb(134, 140, 142)
    width = 29
    x0 = x - width // 2
    # louvred bowl, higher at the west side
    c.fill_poly([(x0 + 2, base), (x0 + 4, base - 8), (x0 + width - 3, base - 5), (x0 + width - 2, base)], silver)
    for lx in range(x0 + 4, x0 + width - 2, 3):
        c.line(lx, base - 6, lx, base - 1, dark)
    # sweeping crescent membrane visor
    c.fill_poly([(x0 + 1, base - 8), (x - 3, base - 12), (x0 + width - 3, base - 7), (x0 + width - 4, base - 6), (x - 2, base - 10), (x0 + 2, base - 7)], white)
    c.line(x0 + 1, base - 8, x0 + width - 3, base - 7, dark)


def draw_haikou_century_bridge(c, x, base):
    """Haikou Century Bridge: twin white cable-stayed pylons leaning into
    a shallow A, fans of stays over the blue Haidian water."""
    white = rgb(232, 232, 226)
    steel = rgb(120, 126, 132)
    water = rgb(56, 112, 158)
    width = 25
    x0 = x - width // 2
    c.fill_rect(x0 - 1, base - 1, x0 + width + 1, base, water)
    c.fill_rect(x0, base - 3, x0 + width, base - 2, rgb(150, 150, 144))
    for tx in (x - 6, x + 6):
        # slightly curved/A-like pylon rendered as converging legs
        c.line(tx - 1, base - 3, tx, base - 13, white)
        c.line(tx + 1, base - 3, tx, base - 13, white)
        for i in range(3):
            c.line(tx, base - 11 + i * 2, tx - 5 - i, base - 3, steel)
            c.line(tx, base - 11 + i * 2, tx + 5 + i, base - 3, steel)
    c.line(x0, base - 3, x0 + width, base - 3, steel)


BESPOKE = {
    "haikou": [
        ("haikou-clock-tower", draw_haikou_clock_tower, 20),
        ("five-officials-temple", draw_five_officials_temple, 56),
        ("hairui-tomb", draw_hairui_tomb, 94),
        ("hainan-stadium", draw_hainan_stadium, 130),
        ("haikou-century-bridge", draw_haikou_century_bridge, 162),
    ]
}
